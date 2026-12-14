"""Aggregate weekly paired loss totals for the 2026/27 replay."""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path
import numpy as np

from timesfm_family_research import FAMILIES
from timesfm_shadow import LEAGUES


def summarize(rows):
    groups=defaultdict(lambda:defaultdict(lambda:np.zeros(7)))
    for r in rows:
        for week,v in r["weeks"].items():
            groups[r["market"],r["reference"]][week]+=np.asarray(v)
    out=[]
    rng=np.random.default_rng(2627)
    for (m,ref),ws in sorted(groups.items()):
        w=np.asarray(list(ws.values()))
        totals=w.sum(axis=0);n=int(totals[0])
        a,b=totals[1:4]/n,totals[4:7]/n
        ci=None
        if len(w)>=10:
            ix=rng.integers(len(w),size=(2000,len(w)))
            vals=w[ix].sum(axis=1)
            ci=np.quantile((vals[:,1]-vals[:,4])/vals[:,0],[.025,.975]).tolist()
        out.append(dict(market=m,family=FAMILIES[int(m.split(":")[0])],reference=ref,n=n,
                        weeks=len(w),candidate_logloss=float(a[0]),reference_logloss=float(b[0]),
                        candidate_brier=float(a[1]),reference_brier=float(b[1]),
                        candidate_accuracy=float(a[2]),reference_accuracy=float(b[2]),
                        relative_logloss_improvement_pct=float(100*(b[0]-a[0])/b[0]) if b[0]>0 else None,
                        paired_ci95=ci))
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    files=[json.loads(f.read_text()) for f in sorted(a.input.glob("*.json"))]
    goals={d["league"]:d for d in files if d["status"]=="historical_replay_only"}
    counts={d["league"]:d for d in files if d["status"]=="count_replay_only"}
    if len(files)!=len(goals)+len(counts):
        raise ValueError("Unexpected or duplicate input report")
    detail=[r for d in files for r in d["detail"]]
    pooled=summarize(detail)
    ranks=defaultdict(lambda:dict(better=0,worse=0,tied=0,ci_better=0,ci_worse=0,markets=0))
    for r in pooled:
        g=ranks[r["reference"]];g["markets"]+=1
        d=r["candidate_logloss"]-r["reference_logloss"]
        g["better" if d< -1e-10 else "worse" if d>1e-10 else "tied"]+=1
        ci=r["paired_ci95"]
        if ci is not None:
            if ci[1]<0: g["ci_better"]+=1
            elif ci[0]>0: g["ci_worse"]+=1
    report=dict(status="historical_replay_only",start="2026-07-01",end_exclusive="2026-12-14",
                missing_goal_leagues=sorted(set(LEAGUES)-set(goals)),
                missing_count_leagues=sorted(set(LEAGUES)-set(counts)),
                goal_coverage={lg:d["counts"] for lg,d in goals.items()},
                count_coverage={lg:d["counts"] for lg,d in counts.items()},
                market_comparisons=pooled,reference_summary=ranks,
                blocked_families={16:"No archived pre-match player availability/history and verified settlement",
                                  17:"No sufficient current player-specific data"},
                caveats=["Metrics use pair-specific matched fixtures. Different n cannot be ranked directly.",
                         "Default candidate is 15% TimesFM + 85% long history; 'vs pure TimesFM' is pure; '+ TimesFM15' adds to the named motor.",
                         "CIs are descriptive, uncorrected for multiple testing, not deployment evidence.",
                         "All projected half markets use pre-season conditional tables except explicitly named native first half.",
                         "Actual independently recorded forward evaluation remains separate."])
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k!="market_comparisons"},indent=2,ensure_ascii=False))
    core={"1:1x2","4:over_2.5","4:over_5.5","7:btts","11:1x2","12:1x2","13:htft",
          "18:total_over_9.5","19:total_over_4.5"}
    print(json.dumps([x for x in pooled if x["market"] in core],indent=2))
    if report["missing_goal_leagues"] or report["missing_count_leagues"] or not pooled:
        raise RuntimeError("Incomplete season replay; inspect coverage report")


if __name__=="__main__":
    main()
