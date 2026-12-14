"""Diagnostic coherent weekly router using frozen season joint-distribution loss records.

One model (or one fixed mixture of joint distributions) for the entire goal family.
No fitting to the current week. Not an independent prospective validation.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

import numpy as np

from season2627_meta_replay import aggregate, route_weeks, STAT
from timesfm_shadow import LEAGUES

# Equal weight to three-way result, goal total, BTTS, half results and HT/FT.
# Each loss is normalized by the log of its number of outcomes.
OBJECTIVE={"1:1x2":3,"4:over_2.5":2,"7:btts":2,
           "11:1x2":3,"12:1x2":3,"13:htft":9}
BASE={"stat":"Yari Motoru (stat)","price":"Yari Motoru (piyasa)"}
NAMES={"stat":STAT,"price":("Yari Motoru (piyasa)",)}


def common_options(rows,route):
    names=NAMES[route];base=BASE[route]
    refs={r["reference"]:r for r in rows}
    required=list(names)+[n+" + TimesFM15" for n in names]
    if base not in refs:
        return {}
    if not all(n in refs for n in required):
        raise ValueError("Missing predetermined candidate")
    bw=refs[base]["weeks"]
    for name in required:
        if set(refs[name]["weeks"])!=set(bw):
            raise ValueError("Week mismatch")
    out={}
    for week,v in bw.items():
        n=int(v[0])
        if n<=0: raise ValueError("Empty week")
        candidates={"TimesFM history hybrid":np.asarray(v[1:4],float)}
        for name in names:
            raw=refs[name]["weeks"][week]
            mix=refs[name+" + TimesFM15"]["weeks"][week]
            if raw[0]!=n or mix[0]!=n:
                raise ValueError("Sample count mismatch")
            if not np.allclose(raw[1:4],v[1:4],rtol=0,atol=1e-8):
                raise ValueError("History candidate mismatch")
            if not np.allclose(raw[4:7],mix[4:7],rtol=0,atol=1e-8):
                raise ValueError("Mixture baseline mismatch")
            candidates[name]=np.asarray(raw[4:7],float)
            candidates[name+" + TimesFM15"]=np.asarray(mix[1:4],float)
        out[week]=(n,candidates)
    return out


def joint_decisions(markets,route):
    """Use the same selection on every market in the same league/week/route."""
    all_weeks={m:common_options(rows,route) for m,rows in markets.items()}
    all_weeks={m:w for m,w in all_weeks.items() if w}
    if not all_weeks:
        return [],{}
    if not set(OBJECTIVE)<=set(all_weeks):
        raise ValueError("Missing objective market")
    anchor=all_weeks["1:1x2"]
    for m,weeks in all_weeks.items():
        if set(weeks)!=set(anchor):
            raise ValueError(f"Cross-market week mismatch {m}")
        for w,(n,c) in weeks.items():
            if n!=anchor[w][0] or set(c)!=set(anchor[w][1]):
                raise ValueError(f"Cross-market sample or candidate mismatch {m}")
    objective={}
    for w,(n,c) in anchor.items():
        totals={}
        for name in c:
            # Only loss component is used for selection. The other two are unused.
            ll=np.mean([all_weeks[m][w][1][name][0]/np.log(k)
                        for m,k in OBJECTIVE.items()])
            totals[name]=np.array([ll,0.,0.])
        objective[w]=(n,totals)
    base=BASE[route]
    decisions=route_weeks(base,objective)
    detail={}
    for m,weeks in all_weeks.items():
        detail[m]=[dict(week=r["week"],n=r["n"],selected=r["selected"],
                         history_n=r["history_n"],history_weeks=r["history_weeks"],
                         candidate=weeks[r["week"]][1][r["selected"]].tolist(),
                         baseline=weeks[r["week"]][1][base].tolist())
                   for r in decisions]
    return decisions,detail


def run(files):
    pooled=defaultdict(list);objectives=defaultdict(list)
    switches=defaultdict(Counter);detail=[];seen=set()
    for d in files:
        lg=d["league"]
        if d["status"]!="historical_replay_only" or lg not in LEAGUES or lg in seen:
            raise ValueError("Unexpected or duplicate goal report")
        seen.add(lg)
        markets=defaultdict(list)
        for r in d["detail"]:
            markets[r["market"]].append(r)
        for route in ("stat","price"):
            decisions,rows=joint_decisions(markets,route)
            objectives[route].extend(decisions)
            for r in decisions:
                switches[route][r["selected"]]+=r["n"]
            for m,entries in rows.items():
                pooled[m,route].extend(entries)
            detail.append(dict(league=lg,route=route,decisions=decisions))
    if seen!=set(LEAGUES) or not pooled:
        raise ValueError("Incomplete goal replay")
    results=[dict(market=m,route=route,baseline=BASE[route],
                  switched_matches=sum(r["n"] for r in rows if r["selected"]!=BASE[route]),
                  **aggregate(rows))
             for (m,route),rows in sorted(pooled.items())]
    summary={}
    for route,rows in objectives.items():
        if rows:
            a=aggregate(rows)
            # Objective is composite normalized log loss, not a single market Brier/accuracy.
            summary[route]={k:v for k,v in a.items() if k not in
                            ("meta_brier","baseline_brier","meta_accuracy","baseline_accuracy")}
            summary[route]["selected_matches"]=dict(switches[route])
    return dict(status="coherent_joint_weekly_diagnostic",objective=OBJECTIVE,
                objective_summary=summary,leagues=sorted(seen),markets=results,detail=detail,
                limitations=["Whole-joint selection; every goal/half market uses one common joint candidate.",
                             "Stat and price routes are distinct and have different coverage.",
                             "Frozen historical records; policy created after evaluation period; no deployment approval.",
                             "Weekly common-sample checks rely on original replay's paired-fixture provenance.",
                             "No player, minute-specific or count-distribution routing in this experiment."])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    r=run([json.loads(p.read_text()) for p in sorted(a.input.glob("*-goals.json"))])
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(r,ensure_ascii=False,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in r.items() if k not in ("detail","markets")},ensure_ascii=False))
    print(json.dumps({"market_count":len(r["markets"]),
                      "core":[x for x in r["markets"] if x["market"] in OBJECTIVE or x["market"]=="4:over_5.5"]},ensure_ascii=False))


if __name__=="__main__":
    main()
