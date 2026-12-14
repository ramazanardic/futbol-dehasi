"""Prospective Meta V3 scoring contract. Research only; no forecast generation here.

Accepts server-timestamped artifacts verified by the existing forward artifact reader.
The policy digest must be pinned before the first eligible forecast. No historical
replay record is eligible. A complete artifact scan is mandatory for any claim.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
import math
import re

import numpy as np

from quantfoot.data.fixture_scope import excluded
from timesfm_forward import key, utc
from timesfm_shadow import LEAGUES
from season2627_weighted_meta import OBJECTIVE, BASE, loss

PROTOCOL="meta-v3-prospective-v1"
MIN_START=datetime(2026,12,15,tzinfo=timezone.utc)
LEAD=timedelta(hours=2)
AGE=timedelta(hours=24)
N_MIN=500
WEEKS_MIN=12
RARE_MIN=50
MODELS=("baseline","candidate","control")
MARKETS={**OBJECTIVE,"4:over_5.5":2}
# Four predeclared primary comparisons: two routes, candidate vs baseline and control.
# Bonferroni familywise 95% interval; all other outcomes are diagnostics.
ALPHA=.05/4
FIXED_END=datetime(2027,6,30,23,59,59,tzinfo=timezone.utc)


def valid_digest(value):
    return isinstance(value,str) and re.fullmatch(r"[0-9a-f]{64}",value) is not None


def validate_row(r,created,start):
    ko,recorded,fetched=(utc(r[k]) for k in ("kickoff_utc","recorded_utc","fetched_utc"))
    if not start<=recorded<=created<=ko-LEAD or ko>FIXED_END:
        raise ValueError("Not a prospective two-hour record")
    if not recorded-AGE<=fetched<=recorded:
        raise ValueError("Stale fixture")
    if r.get("league") not in LEAGUES or excluded(r):
        raise ValueError("Excluded competition")
    if r.get("route") not in BASE or not r.get("ledger_id"):
        raise ValueError("Missing route or canonical identity")
    if r["home"]==r["away"] or not r["home"] or not r["away"]:
        raise ValueError("Invalid teams")
    if datetime.fromisoformat(r["history_before"]).date()>recorded.date():
        raise ValueError("Future history")
    probs=r["probabilities"]
    if set(probs)!=set(MODELS):
        raise ValueError("Missing matched comparator")
    for model in MODELS:
        if set(probs[model])!=set(MARKETS):
            raise ValueError("Market coverage differs")
        for m,k in MARKETS.items():
            a=np.asarray(probs[model][m],float)
            if a.shape!=(k,) or not np.isfinite(a).all() or (a<0).any() or not np.isclose(a.sum(),1,atol=1e-7):
                raise ValueError("Invalid probability vector")
    return key(r),r["route"]


def interval(ws):
    a=np.array([ws[w] for w in sorted(ws)],float)
    n=int(a[:,0].sum())
    delta=float(a[:,1].sum()/n)
    ci=None
    if len(a)>=WEEKS_MIN:
        rng=np.random.default_rng(2627)
        draws=a[rng.integers(len(a),size=(20000,len(a)))].sum(axis=1)
        ci=np.quantile(draws[:,1]/draws[:,0],[ALPHA/2,1-ALPHA/2]).tolist()
    return dict(n=n,weeks=len(a),mean_loss_difference=delta,ci_familywise95=ci)


def settle(reports,outcomes,*,policy_digest,policy_published_utc,complete_artifact_scan,as_of,
           protocol=PROTOCOL, routes=tuple(BASE)):
    if not routes or not set(routes)<=set(BASE):
        raise ValueError("Unknown study routes")
    if not valid_digest(policy_digest):
        raise ValueError("Pin policy digest before first forecast")
    published=utc(policy_published_utc)
    start=max(MIN_START,published)
    if start>=FIXED_END:
        raise ValueError("Policy publication after study end")
    now=utc(as_of)
    first={}
    identities=defaultdict(set)
    rejects=Counter()
    for report,created,aid in reports:
        if report.get("protocol")!=protocol:
            continue
        if report.get("policy_sha256")!=policy_digest:
            rejects["different_policy"]+=1
            continue
        for r in report["predictions"]:
            try:
                if created>now:
                    raise ValueError("Future artifact")
                ident=validate_row(r,created,start)
                if r["route"] not in routes:
                    raise ValueError("Unregistered route")
            except (ValueError,KeyError,TypeError,OverflowError):
                rejects["invalid_record"]+=1
                continue
            identities[r["ledger_id"],r["route"]].add(ident)
            if ident not in first or (created,aid)<first[ident][:2]:
                first[ident]=(created,aid,r)
    conflicts={ident for ids in identities.values() if len(ids)>1 for ident in ids}
    for ident in conflicts:
        first.pop(ident,None)
    rejects["conflicting_canonical_id"]=len(conflicts)
    metrics=defaultdict(lambda:defaultdict(lambda:np.zeros(2)))
    matched=Counter();rare=Counter();primary=defaultdict(lambda:defaultdict(lambda:np.zeros(2)))
    total=Counter()
    for (k,route),(_,_,r) in first.items():
        total[route]+=1
        # Only fully verified FT/HT labels accepted by the regulation-score ledger.
        if utc(r["kickoff_utc"])>=now:
            continue
        facts=(outcomes.get(k) or {}).get("goals",{})
        if any(type(facts.get(m)) is not int or not 0<=facts[m]<n for m,n in MARKETS.items()):
            continue
        matched[route]+=1
        rare[route]+=int(facts["4:over_5.5"]==1)
        w=utc(r["kickoff_utc"]).isocalendar()[:2]
        p=r["probabilities"]
        losses={model:{m:loss(np.asarray(p[model][m],float),facts[m])[0] for m in MARKETS}
                for model in MODELS}
        for ref in ("baseline","control"):
            delta=np.mean([(losses["candidate"][m]-losses[ref][m])/math.log(n)
                           for m,n in OBJECTIVE.items()])
            primary[route,ref][w]+=np.array([1,delta])
            for m in MARKETS:
                metrics[route,m,ref][w]+=np.array([1,losses["candidate"][m]-losses[ref][m]])
    summary={}
    for route in routes:
        comparisons={ref:interval(primary[route,ref]) if primary[route,ref] else None
                     for ref in ("baseline","control")}
        enough=(matched[route]>=N_MIN and rare[route]>=RARE_MIN and
                all(v is not None and v["weeks"]>=WEEKS_MIN for v in comparisons.values()))
        passed=(complete_artifact_scan and not any(rejects.values()) and now>=FIXED_END and enough and
                all(v["ci_familywise95"] is not None and v["ci_familywise95"][1]<0
                    for v in comparisons.values()))
        summary[route]=dict(recorded=total[route],matched=matched[route],rare_positive=rare[route],
                            sample_ready=enough,comparisons=comparisons,
                            eligible_for_independent_review=bool(passed))
    return dict(protocol=protocol,policy_sha256=policy_digest,policy_published_utc=published.isoformat(),
                start=start.isoformat(),end=FIXED_END.isoformat(),as_of=now.isoformat(),
                complete_artifact_scan=bool(complete_artifact_scan),rejections=dict(rejects),
                routes=summary,diagnostics=[dict(route=r,market=m,reference=b,**interval(ws))
                                             for (r,m,b),ws in sorted(metrics.items())],
                note="No automatic approval. Fixed-end inference only; interim values descriptive.")
