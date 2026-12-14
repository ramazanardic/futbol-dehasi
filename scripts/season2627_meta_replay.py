"""Diagnostic weekly model routing on fixed common-fixture groups.

Uses only archived paired weekly sums from the frozen 2026/27 replay.
Not probability fusion, not independently blind, and never a production policy.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path

import numpy as np

from season2627_all_motor_replay import full_only
from timesfm_family_research import FAMILIES
from timesfm_shadow import LEAGUES

MIN_OBS=60
MIN_WEEKS=6
SHRINK_N=100
MIN_GAIN=.01

STAT=("Ilk Motor (replay)","Dixon-Coles","Bivariate Poisson","GAS-Poisson","Pi Ratings",
      "Yari Motoru (stat)")
PRICE=("Kapanis Motoru (preclose)","Yari Motoru (piyasa)")
COUNTS=("Korner/Kart LightGBM (refit)",)


def options(rows,market,route):
    """These reference groups are known to be evaluated on identical fixtures by the source code.

    Price references never compete against unpriced references on different samples.
    Extra candidates with uncertain coverage (Market Ratings, local Elo) are excluded here.
    """
    by_ref={r["reference"]:r for r in rows}
    if route=="stat":
        base=STAT[0] if full_only(market) else STAT[-1]
        names=STAT
    elif route=="price":
        base=PRICE[0] if full_only(market) else PRICE[1]
        names=PRICE if full_only(market) else (PRICE[1],)
    elif route=="counts":
        base=COUNTS[0]
        names=COUNTS
    else:
        raise ValueError("Unknown route")
    if base not in by_ref:
        return None
    required=list(names)+[n+" + TimesFM15" for n in names]
    if not all(n in by_ref for n in required):
        raise ValueError("Missing required reference or hybrid")
    base_weeks=by_ref[base]["weeks"]
    if not base_weeks:
        return None
    out={}
    for w,v in base_weeks.items():
        n=int(v[0])
        if n<=0:
            raise ValueError("Invalid week count")
        candidates={"TimesFM history hybrid":np.asarray(v[1:4],float)}
        for ref in names:
            raw=by_ref[ref]["weeks"].get(w)
            hybrid=by_ref[ref+" + TimesFM15"]["weeks"].get(w)
            if raw is None or hybrid is None or raw[0]!=n or hybrid[0]!=n:
                raise ValueError("Non-common weekly sample")
            # Source computes the same history hybrid on all refs in this route.
            if not np.allclose(raw[1:4],v[1:4],rtol=0,atol=1e-8):
                raise ValueError("Non-common history-hybrid losses")
            if not np.allclose(raw[4:7],hybrid[4:7],rtol=0,atol=1e-8):
                raise ValueError("Hybrid reference mismatch")
            candidates[ref]=np.asarray(raw[4:7],float)
            candidates[ref+" + TimesFM15"]=np.asarray(hybrid[1:4],float)
        out[w]=(n,candidates)
    if any(set(by_ref[r]["weeks"])!=set(base_weeks) for r in required):
        raise ValueError("Non-common weekly dates")
    return base,out


def route_weeks(base,weeks):
    """Choose before the week begins; no current-week result can affect its decision."""
    totals=defaultdict(float)
    n=0;elapsed=0;out=[]
    for week,(count,candidates) in sorted(weeks.items()):
        chosen=base
        if n>=MIN_OBS and elapsed>=MIN_WEEKS:
            # Shrink historical gain toward zero; fixed threshold avoids chasing tiny noise.
            base_loss=totals[base]/n
            gain={k:(totals[base]-totals[k])/(n+SHRINK_N) for k in candidates}
            best=max(sorted(gain),key=gain.get)
            if gain[best]>MIN_GAIN*base_loss:
                chosen=best
        out.append(dict(week=week,n=count,selected=chosen,history_n=n,history_weeks=elapsed,
                        candidate=candidates[chosen].tolist(),baseline=candidates[base].tolist()))
        for name,metric in candidates.items():
            totals[name]+=float(metric[0])
        n+=count;elapsed+=1
    return out


def aggregate(rows):
    if not rows:
        return None
    n=sum(r["n"] for r in rows)
    a=np.sum([r["candidate"] for r in rows],axis=0)/n
    b=np.sum([r["baseline"] for r in rows],axis=0)/n
    by_week=defaultdict(lambda:np.zeros(2))
    for r in rows:
        by_week[r["week"]]+=np.array([r["candidate"][0]-r["baseline"][0],r["n"]])
    blocks=np.asarray(list(by_week.values()))
    ci=None
    if len(blocks)>=10:
        rng=np.random.default_rng(2627)
        sampled=blocks[rng.integers(len(blocks),size=(4000,len(blocks)))].sum(axis=1)
        ci=np.quantile(sampled[:,0]/sampled[:,1],[.025,.975]).tolist()
    return dict(n=n,weeks=len(blocks),meta_logloss=float(a[0]),baseline_logloss=float(b[0]),
                meta_brier=float(a[1]),baseline_brier=float(b[1]),
                meta_accuracy=float(a[2]),baseline_accuracy=float(b[2]),
                relative_logloss_gain_pct=float(100*(b[0]-a[0])/b[0]) if b[0]>0 else None,
                paired_ci95=ci)


def run(files):
    detail=[];pooled=defaultdict(list);seen=set();skipped=[]
    for d in files:
        lg=d["league"]
        if lg not in LEAGUES or (lg,d["status"]) in seen:
            raise ValueError("Unexpected/duplicate report")
        seen.add((lg,d["status"]))
        markets=defaultdict(list)
        for r in d["detail"]: markets[r["market"]].append(r)
        routes=("stat","price") if d["status"]=="historical_replay_only" else ("counts",)
        for m,rows in sorted(markets.items()):
            for route in routes:
                try:
                    group=options(rows,m,route)
                except ValueError as e:
                    skipped.append(dict(league=lg,market=m,route=route,reason=str(e)))
                    continue
                if group is None: continue
                base,weekly=group
                decisions=route_weeks(base,weekly)
                pooled[m,route,base].extend(decisions)
                detail.append(dict(league=lg,market=m,route=route,baseline=base,
                                   metrics=aggregate(decisions),decisions=decisions))
    result=[]
    for (m,route,base),rows in sorted(pooled.items()):
        result.append(dict(market=m,family=FAMILIES[int(m.split(":")[0])],route=route,baseline=base,
                           switched_matches=sum(r["n"] for r in rows if r["selected"]!=base),
                           **aggregate(rows)))
    return dict(status="diagnostic_weekly_replay_only",policy=dict(min_obs=MIN_OBS,min_weeks=MIN_WEEKS,
                  shrink_n=SHRINK_N,min_relative_gain=MIN_GAIN),
                goal_leagues=sorted(lg for lg,s in seen if s=="historical_replay_only"),
                count_leagues=sorted(lg for lg,s in seen if s=="count_replay_only"),
                skipped=skipped,pooled=result,detail=detail,
                caveats=["No current-week information used in decisions; policy designed after period was seen.",
                         "Only exact common-fixture reference groups from frozen source run; no comparison across routes.",
                         "Independent market selection can violate probability coherence; no production use.",
                         "No automatic model approval; unadjusted confidence intervals are descriptive."])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    files=[json.loads(f.read_text()) for f in sorted(a.input.glob("*.json"))]
    r=run(files)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(r,ensure_ascii=False,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in r.items() if k not in ("detail","pooled","skipped")},ensure_ascii=False))
    print(json.dumps({"skipped_groups":len(r["skipped"]),"pooled_groups":len(r["pooled"]),
                      "switched_groups":sum(x["switched_matches"]>0 for x in r["pooled"]),
                      "core":[x for x in r["pooled"] if x["market"] in ("1:1x2","4:over_2.5","4:over_5.5","7:btts","11:1x2","12:1x2","13:htft","18:total_over_9.5","19:total_over_4.5")]},ensure_ascii=False))
    if set(r["goal_leagues"])!=set(LEAGUES) or set(r["count_leagues"])!=set(LEAGUES) or not r["pooled"] or r["skipped"]:
        raise RuntimeError("Missing leagues, empty replay or rejected common samples")


if __name__=="__main__":
    main()
