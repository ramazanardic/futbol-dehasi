"""Prospective research only: timestamped forecasts, then separate verified result scoring.

No picks, odds advice, production model changes or retroactive forecasts.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from dataclasses import replace
import hashlib
import json
import os
from pathlib import Path
from statistics import fmean
import subprocess

from quantfoot.data.fixture_scope import excluded
from quantfoot.evaluation.ileri_kayit import Ledger
from quantfoot.models.bivariate_poisson import BivariatePoissonModel
from quantfoot.models.dynamic_gas_poisson import DynamicGASPoissonModel
from quantfoot.models.pi_ratings import PiRatingsModel
from quantfoot.models.timesfm_signal import CHECKPOINT, REVISION, TimesFMBackend, forecast_signal, histories
from quantfoot.models.xg_dixon_coles import HybridXGDixonColes
from quantfoot.predictor import MatchForecastInput, predict_match
from timesfm_fd_xg_audit import load_snapshot, series_before
from timesfm_shadow import LEAGUES, blend, block_intervals, candidate, events, load, losses, nonnegative_int

PROTOCOL = "timesfm-forward-v1"
MIN_LEAD = timedelta(hours=2)
HORIZON = timedelta(hours=36)
MIN_START = datetime(2026,12,14,tzinfo=timezone.utc)
FIXED_WEIGHT = .15


def utc(s):
    value = datetime.fromisoformat(str(s).replace("Z","+00:00"))
    if value.tzinfo is None:
        raise ValueError("Missing timezone")
    return value.astimezone(timezone.utc)


def key(r):
    return (r["league"],r["home"],r["away"],utc(r["kickoff_utc"]).isoformat())


def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""):
            h.update(b)
    return h.hexdigest()


def fixtures(refs, now):
    """Only exact men's league keys and unambiguous current fixture identity."""
    out={}
    conflict=set()
    for r in refs:
        if r.get("league") not in LEAGUES or excluded(r):
            continue
        if not all(isinstance(r.get(k),str) and r[k].strip() for k in ("home","away","kickoff_utc","fetched_utc")):
            continue
        try:
            ko, seen = utc(r["kickoff_utc"]),utc(r["fetched_utc"])
        except ValueError:
            continue
        if not now+MIN_LEAD <= ko <= now+HORIZON or not now-timedelta(hours=24) <= seen <= now:
            continue
        ident=(r["league"],r["home"],r["away"],ko.date())
        if r["home"]==r["away"]:
            continue
        if ident in out and utc(out[ident]["kickoff_utc"])!=ko:
            conflict.add(ident)
        if ident not in out or utc(out[ident]["fetched_utc"])<seen:
            out[ident]={k:r[k] for k in ("league","home","away","kickoff_utc","fetched_utc")}
    return [r for k,r in sorted(out.items()) if k not in conflict]


def fit_models(obs):
    clean=[replace(m,home_xg=None,away_xg=None) for m in obs]
    asof=clean[-1].date
    return (HybridXGDixonColes().fit(clean,as_of=asof),
            BivariatePoissonModel().fit(clean,as_of=asof,iterations=22),
            DynamicGASPoissonModel().fit(clean,as_of=asof),
            PiRatingsModel().fit(clean,as_of=asof))


def extra(series, backend, target):
    signal=forecast_signal(series,backend,target=target)
    mean=candidate(fmean([fmean(series[0]),fmean(series[1])]),
                   fmean([fmean(series[2]),fmean(series[3])]))
    return candidate(signal.home_rate,signal.away_rate),mean


def record(data, output, *, clock=lambda:datetime.now(timezone.utc)):
    now=clock()
    if now<MIN_START:
        raise ValueError("Protocol not started")
    refs_path=data/"global_odds/latest/references.json"
    csv=data/"matches.csv"
    planned=fixtures(json.loads(refs_path.read_text())["references"],now)
    # Strictly before the recording day, not the future fixture date.
    cutoff=now.date()
    backend=TimesFMBackend(context=64)
    cache={}
    # Local snapshot only, no source downloads or training on xG.
    xg,conflicts,provenance=load_snapshot(data/"global_odds/latest",cutoff=cutoff.isoformat())
    counts=defaultdict(int)
    rows=[]
    for r in planned:
        lg,home,away=r["league"],r["home"],r["away"]
        ko=utc(r["kickoff_utc"])
        if clock()+MIN_LEAD>ko:
            counts["too_late"]+=1
            continue
        if lg not in cache:
            obs=load(csv,lg,date(2019,7,1),cutoff,target="goals")
            cache[lg]=(obs,None)
        obs,models=cache[lg]
        series=histories(obs,home,away,cutoff,context=64,minimum=24,target="goals")
        if series is None:
            counts["missing_goal_history"]+=1
            continue
        if models is None:
            models=fit_models(obs)
            cache[lg]=(obs,models)
        dc,bp,gas,pi=models
        base=events(predict_match(MatchForecastInput(home,away,lg,match_date=ko.date()),
                    dc_model=dc,bp_model=bp,gas_model=gas,pi_model=pi)["markets"])
        fm,mean=extra(series,backend,"goals")
        preds={"baseline":base,"goal_timesfm":blend(base,fm),"goal_mean":blend(base,mean)}
        # Source-specific xG arm; evaluate only when both comparisons have identical coverage.
        xs=series_before(xg[lg],home,away,cutoff.isoformat())
        if xs is not None:
            fm,mean=extra(xs,backend,"xg")
            preds.update(xg_timesfm=blend(base,fm),xg_mean=blend(base,mean))
            counts["xg_ready"]+=1
        else:
            counts["missing_xg_history"]+=1
        stamp=clock()
        if stamp+MIN_LEAD>ko:
            counts["too_late"]+=1
            continue
        rows.append(dict(r,recorded_utc=stamp.isoformat(),history_before=cutoff.isoformat(),
                         probabilities=preds))
    report={"protocol":PROTOCOL,"checkpoint":CHECKPOINT,"revision":REVISION,
            "weight":FIXED_WEIGHT,"code_sha":os.environ.get("GITHUB_SHA"),
            "data_sha":subprocess.check_output(["git","-C",str(data.parent),"rev-parse","HEAD"],text=True).strip(),
            "input_sha256":{"archive":digest(csv),"fixtures":digest(refs_path)},
            "xg_inputs":provenance,"xg_conflicts":conflicts,"run_id":os.environ.get("GITHUB_RUN_ID"),
            "run_attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),
            "started_utc":now.isoformat(),"finished_utc":clock().isoformat(),
            "eligible":len(planned),"counts":dict(counts),"predictions":rows}
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(report,allow_nan=False,indent=2)+"\n")
    print(json.dumps({"eligible":len(planned),"recorded":len(rows),"counts":dict(counts)},indent=2))


def approved_rows(report, created, artifact_id):
    """Server-side artifact creation time is required; local timestamps alone are not proof."""
    if report.get("protocol")!=PROTOCOL or report.get("revision")!=REVISION or report.get("weight")!=FIXED_WEIGHT:
        raise ValueError("Wrong prospective protocol")
    for r in report["predictions"]:
        if excluded(r) or r["league"] not in LEAGUES:
            continue
        ko, recorded=utc(r["kickoff_utc"]),utc(r["recorded_utc"])
        if not MIN_START <= recorded <= created <= ko-MIN_LEAD:
            continue
        if date.fromisoformat(r["history_before"])>recorded.date():
            continue
        yield dict(r,artifact_id=artifact_id,artifact_created_utc=created.isoformat())


def verified_scores(ledger):
    """Exact league, names and kickoff; do not settle a changed/ambiguous fixture."""
    preds,results=ledger.read_canonical("tahminler","sonuclar")
    by_id={r["id"]:r for r in preds}
    out=defaultdict(set)
    for r in results:
        t=by_id.get(r["id"])
        if not t or excluded(t) or r.get("result_conflict"):
            continue
        if not (r.get("espn_event") or r.get("livescore_event")):
            continue
        try:
            k=key(dict(t,league=t["lig"]))
            if utc(r["kickoff_utc"])!=utc(t["kickoff_utc"]) or utc(r["kayit_utc"])<=utc(t["kickoff_utc"]):
                continue
            ft=r["ft"]
            if len(ft)!=2 or any(nonnegative_int(v) is None for v in ft):
                continue
            out[k].add(tuple(map(int,ft)))
        except (KeyError,TypeError,ValueError):
            continue
    return {k:next(iter(v)) for k,v in out.items() if len(v)==1}


def settle(reports, scores):
    earliest={}
    for report,created,artifact_id in reports:
        for r in approved_rows(report,created,artifact_id):
            k=key(r)
            old=earliest.get(k)
            if old is None or (r["artifact_created_utc"],r["artifact_id"])<(old["artifact_created_utc"],old["artifact_id"]):
                earliest[k]=r
    groups=defaultdict(list)
    for k,r in earliest.items():
        if k not in scores:
            continue
        h,a=scores[k]
        for target in ("goal","xg"):
            p=r["probabilities"]
            if target+"_timesfm" not in p or target+"_mean" not in p:
                continue
            groups[target].append((r,h,a,{m:losses(p[n],h,a) for m,n in
                                        (("baseline","baseline"),("timesfm",target+"_timesfm"),("mean",target+"_mean"))}))
    summary={}
    for target,rows in groups.items():
        vals=defaultdict(lambda:defaultdict(list))
        blocks=defaultdict(lambda:defaultdict(list))
        positives=defaultdict(int)
        for r,h,a,scored in rows:
            week=utc(r["kickoff_utc"]).date().isocalendar()[:2]
            positives["btts"]+=int(h>0 and a>0)
            positives["over_5.5"]+=int(h+a>5.5)
            for model,metrics in scored.items():
                for metric,value in metrics.items():
                    vals[model][metric].append(value)
            for cmp in ("baseline","mean"):
                for metric,value in scored["timesfm"].items():
                    blocks[cmp][week,metric].append(value-scored[cmp][metric])
        summary[target]={"n":len(rows),"events":dict(positives),
                         "metrics":{m:{k:fmean(v) for k,v in d.items()} for m,d in vals.items()},
                         "paired_ci":{m:block_intervals(d) for m,d in blocks.items()}}
    return {"protocol":PROTOCOL,"unique_pre_match":len(earliest),"settled":sum(k in scores for k in earliest),
            "unsettled":sum(k not in scores for k in earliest),"summary":summary,
            "approval":"research_only; no production approval"}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    record(a.data,a.output)


if __name__=="__main__":
    main()
