"""Wyscout CC BY 4.0 historical player diagnostic, conditional on recorded starting lineups.

Pappalardo et al. (2019), Scientific Data 6:236, doi:10.1038/s41597-019-0247-7;
Pappalardo et al. (2019), PlayeRank, doi:10.1145/3343172.
Data: doi:10.6084/m9.figshare.c.4415000.v5. No odds or live player predictions.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import date
import hashlib
from itertools import groupby
import json
from pathlib import Path
from statistics import fmean
import zipfile

import numpy as np
from scipy.stats import poisson

from quantfoot.models.timesfm_signal import CHECKPOINT, REVISION, TimesFMBackend
from timesfm_shadow import block_intervals, nonnegative_int

COUNTRIES=("England","Spain","Italy","Germany","France")
LINES={"goals":(.5,1.5,2.5),"shots":(.5,1.5,2.5,3.5),
       "passes":(19.5,29.5,39.5,49.5,59.5)}
MINIMUM=8
CONTEXT=24
WEIGHT=.15


def read_member(path, filename):
    with zipfile.ZipFile(path) as z:
        hits=[i for i in z.infolist() if Path(i.filename).name==filename]
        if len(hits)!=1 or hits[0].file_size>750_000_000:
            raise ValueError(f"Missing/ambiguous/oversize member {filename}")
        with z.open(hits[0]) as f:
            return json.load(f)


def extract_match(m, events):
    """Verify starting identities and goal reconciliation before admitting a match."""
    if m.get("status")!="Played" or m.get("duration")!="Regular" or not events:
        return None
    teams=m.get("teamsData") or {}
    if len(teams)!=2:
        return None
    starters={}
    scores={}
    for tid,t in teams.items():
        tid=int(tid)
        if t.get("side") not in ("home","away") or t.get("hasFormation")!=1:
            return None
        score=nonnegative_int(t.get("score"))
        lineup=(t.get("formation") or {}).get("lineup")
        if score is None or not isinstance(lineup,list) or len(lineup)!=11:
            return None
        scores[tid]=score
        for p in lineup:
            pid=nonnegative_int(p.get("playerId"))
            if not pid or pid in starters:
                return None
            starters[pid]=tid
    if len(starters)!=22:
        return None
    goal_counts=Counter()
    player_counts=defaultdict(Counter)
    seen=set()
    goals=[]
    for e in events:
        if e.get("matchPeriod") not in ("1H","2H"):
            continue
        eid=e.get("id")
        if eid is None or eid in seen or e.get("matchId")!=m["wyId"]:
            return None
        seen.add(eid)
        tid=e.get("teamId")
        pid=e.get("playerId")
        if tid not in scores:
            return None
        tags={t.get("id") for t in e.get("tags",[])}
        name=e.get("eventName")
        sub=e.get("subEventName")
        # Wyscout event definitions, not official provider boxscore totals.
        shot=name=="Shot" or sub in ("Penalty","Free kick shot")
        own=102 in tags
        if own or (shot and 101 in tags):
            scoring=next(t for t in scores if t!=tid) if own else tid
            goal_counts[scoring]+=1
            sec=e.get("eventSec")
            if type(sec) not in (int,float) or not np.isfinite(sec) or sec<0:
                return None
            goals.append((e["matchPeriod"],float(sec),scoring))
            if not own and pid in starters and starters[pid]==tid:
                player_counts[pid]["goals"]+=1
        if pid not in starters:
            continue
        if starters[pid]!=tid:
            return None
        if shot:
            player_counts[pid]["shots"]+=1
        if name=="Pass":
            player_counts[pid]["passes"]+=1
    if any(goal_counts[t]!=n for t,n in scores.items()):
        return None
    return {"starters":{pid:{f:player_counts[pid][f] for f in LINES} for pid in starters},
            "goals":sorted(goals),"date":str(m["dateutc"])[:10]}


def probabilities(rate,lines):
    return [float(poisson.sf(line, max(.001,rate))) for line in lines]


def score(matches, backend):
    history=defaultdict(list)
    losses=defaultdict(lambda:defaultdict(list))
    blocks=defaultdict(lambda:defaultdict(list))
    event_counts=Counter()
    eligible=evaluated=0
    cache={}
    model_series=0
    for day,group in groupby(sorted(matches,key=lambda m:m["date"]),key=lambda m:m["date"]):
        today=list(group)
        pending=[]
        for m in today:
            for pid,values in m["starters"].items():
                eligible+=1
                for field,actual in values.items():
                    seq=history[pid,field][-CONTEXT:]
                    if len(seq)>=MINIMUM:
                        pending.append((field,actual,seq))
        for i in range(0,len(pending),64):
            batch=pending[i:i+64]
            # Equal histories have identical model inputs; cache exact sequences only.
            # No outcome or future observation enters the key or the prediction.
            missing=list(dict.fromkeys(tuple(v[2]) for v in batch if tuple(v[2]) not in cache))
            if missing:
                forecasts=backend.forecast(missing)[0]
                if len(forecasts)!=len(missing):
                    raise ValueError("Forecast count mismatch")
                cache.update(zip(missing,map(float,forecasts)))
                model_series+=len(missing)
            means=[cache[tuple(v[2])] for v in batch]
            for (field,actual,seq),fm in zip(batch,means):
                long=fmean(seq)
                recent=fmean(seq[-5:])
                p=probabilities(long,LINES[field])
                t=probabilities(float(np.clip(fm,.001,200)),LINES[field])
                c=probabilities(recent,LINES[field])
                evaluated+=1
                for j,line in enumerate(LINES[field]):
                    name=f"{field}:{line}"
                    y=int(actual>line)
                    event_counts[name,y]+=1
                    v={"baseline":p[j],"timesfm":(1-WEIGHT)*p[j]+WEIGHT*t[j],
                       "recent5":(1-WEIGHT)*p[j]+WEIGHT*c[j]}
                    ll={}
                    for model,q in v.items():
                        q=float(np.clip(q,1e-12,1-1e-12))
                        ll[model]=-float(np.log(q if y else 1-q))
                        losses[name][model,"logloss"].append(ll[model])
                        losses[name][model,"brier"].append((q-y)**2)
                    for control in ("baseline","recent5"):
                        blocks[name][date.fromisoformat(day).isocalendar()[:2],control].append(ll["timesfm"]-ll[control])
        # Never let same-day results enter another forecast.
        for m in today:
            for pid,values in m["starters"].items():
                for f,v in values.items():
                    history[pid,f].append(v)
    return {"eligible_starter_rows":eligible,"evaluated_player_field_rows":evaluated,"unique_model_series":model_series,
            "markets":{k:{"n":len(v["baseline","logloss"]),
                          "positives":event_counts[k,1],
                          "metrics":{m:{s:fmean(x) for (a,s),x in v.items() if a==m}
                                     for m in ("baseline","timesfm","recent5")},
                          "paired_ci":block_intervals(blocks[k])} for k,v in losses.items()}}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--matches",type=Path,required=True)
    p.add_argument("--events",type=Path,required=True)
    p.add_argument("--country",choices=COUNTRIES,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    matches=read_member(a.matches,f"matches_{a.country}.json")
    events=read_member(a.events,f"events_{a.country}.json")
    grouped=defaultdict(list)
    for e in events:
        grouped[e["matchId"]].append(e)
    del events
    clean=[]
    seen=set()
    for m in matches:
        if m["wyId"] in seen:
            raise ValueError("Duplicate match")
        seen.add(m["wyId"])
        row=extract_match(m,grouped.get(m["wyId"]))
        if row:
            clean.append(row)
    if not clean:
        raise RuntimeError("No reconciled matches")
    result=score(clean,TimesFMBackend(context=64))
    report={"status":"historical_conditional_only","country":a.country,
            "source":"Wyscout via Pappalardo & Massucco, CC BY 4.0",
            "citation":"https://doi.org/10.1038/s41597-019-0247-7; https://doi.org/10.1145/3343172; https://doi.org/10.6084/m9.figshare.c.4415000.v5",
            "input_sha256":{k:hashlib.sha256(v.read_bytes()).hexdigest() for k,v in (("matches",a.matches),("events",a.events))},
            "checkpoint":CHECKPOINT,"revision":REVISION,"weight":WEIGHT,
            "total_matches":len(matches),"verified_matches":len(clean),
            "goal_timing_rows":sum(len(m["goals"]) for m in clean),
            "caveats":["2017/18 data, potential foundation model pretraining overlap.",
                       "Historical starting XI is a conditional assumption, not an authenticated prematch snapshot.",
                       "Counts are Wyscout event definitions, not settled bookmaker player props.",
                       "Only recorded starts, not minutes-adjusted or substitute predictions.",
                       "No current-season forecasts, odds, profitability or approval."],**result}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps(report,indent=2,allow_nan=False))
    if not report["markets"]:
        raise RuntimeError("No player histories meet threshold")


if __name__=="__main__":
    main()
