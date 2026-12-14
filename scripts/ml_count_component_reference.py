"""Current count model components on the exact historical ML evaluation cohort.

Static current parameters may have been calibrated after historical dates.
This is a retrospective component diagnostic, NOT an untouched blind test.
"""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
from time import perf_counter

import numpy as np
import pandas as pd

from advanced_ml_shadow import KEY, SCORES, clean, features, losses, paired_ci
from advanced_ml_count_markets import CORNER, CARD, prepare, options, event
from quantfoot.markets.corners_cards import (
    CardDistribution, CornerCardRatings, CornerDistribution, league_baseline,
)


def dist_for(kind, div, expected=None):
    b = league_baseline(div)
    if kind == "corners":
        h, a = (b[0], b[1]) if expected is None else (expected["corners_home"], expected["corners_away"])
        return CornerDistribution.from_expectations(h, a, div)
    if expected is None:
        return CardDistribution.for_division(div)
    return CardDistribution.from_expectations(expected["yellow_home"], expected["yellow_away"],
                                              expected["red_home"], expected["red_away"], b[6])


def mask_matrix(dist, opts):
    return np.column_stack([dist.event_mask(opt).ravel() for opt in opts]).astype(float)


def replay(valid, eligible, kind, cols):
    opts = options(kind)
    keys = set(eligible[KEY].itertuples(index=False, name=None))
    raters = defaultdict(CornerCardRatings)
    masks = {}
    static = {}
    rows = []
    for day, games in valid.groupby("MatchDate", sort=True):
        for m in games.itertuples(index=False):
            key = (m.Division, day, m.HomeTeam, m.AwayTeam)
            if key not in keys or day.year < 2024:
                continue
            if m.Division not in static:
                dist = dist_for(kind,m.Division)
                masks[m.Division] = mask_matrix(dist, opts)
                static[m.Division] = dist.pmf.ravel() @ masks[m.Division]
            e = raters[m.Division].expected(m.HomeTeam,m.AwayTeam,m.Division)
            dist = dist_for(kind,m.Division,e)
            p = dist.pmf.ravel() @ masks[m.Division]
            rows.append((key, static[m.Division], p, [getattr(m,c) for c in cols]))
        # Update after all predictions for the day. Only observed counts, never future data.
        for m in games.itertuples(index=False):
            hc, ac, hy, ay = (m.HomeCorners,m.AwayCorners,np.nan,np.nan) if kind == "corners" else (
                np.nan,np.nan,m.HomeYellow,m.AwayYellow)
            raters[m.Division].update(m.HomeTeam,m.AwayTeam,m.Division,hc,ac,hy,ay)
    return rows


def summarize(rows, kind):
    opts = options(kind)
    results = []
    for year in (2024,2025,2026):
        subset = [r for r in rows if r[0][1].year == year]
        if not subset:
            continue
        states = np.asarray([r[3] for r in subset], int)
        dates = pd.Series([r[0][1] for r in subset])
        p = {name:np.clip(np.stack([r[i] for r in subset]),0,1)
             for name,i in (("current_static",1),("current_ratings",2))}
        for name, prob in p.items():
            per_match = []
            baseline = []
            metrics = []
            for j,opt in enumerate(opts):
                y = event(opt,states,kind).astype(int)
                ll,br = losses(np.column_stack((1-prob[:,j],prob[:,j])),y)
                ref = p["current_static"][:,j]
                base,_ = losses(np.column_stack((1-ref,ref)),y)
                per_match.append(ll)
                baseline.append(base)
                metrics.append(dict(option=opt,logloss=float(ll.mean()),brier_sum=float(br.mean())))
            avg = np.mean(per_match,axis=0)
            delta = avg-np.mean(baseline,axis=0)
            results.append(dict(year=year,family=kind,model=name,test_n=len(subset),
                                mean_option_logloss=float(avg.mean()),delta_vs_static=float(delta.mean()),
                                paired_week_ci=paired_ci(delta,dates),options=metrics))
            print(year,kind,name,len(subset),round(float(avg.mean()),6),flush=True)
    return results


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    raw=pd.read_csv(a.input,usecols=lambda c:c in KEY+SCORES+CORNER+CARD,low_memory=False)
    d=clean(raw)
    eligible=features(d)
    results=[]
    elapsed={}
    for kind,cols in (("corners",CORNER),("cards",CARD)):
        start=perf_counter()
        valid=prepare(raw,d,cols)
        rows=replay(valid,eligible,kind,cols)
        results.extend(summarize(rows,kind))
        elapsed[kind]=perf_counter()-start
    report=dict(status="retrospective_component_diagnostic_not_blind",
                input_sha256=hashlib.sha256(a.input.read_bytes()).hexdigest(),
                results=results,elapsed_seconds=elapsed,
                limitations=["Same full-time option and fixture scope as count-history ablation.",
                             "Current fixed league parameters and alpha may reflect later data; no historical parameter snapshots.",
                             "Ratings are league-isolated and rebuilt from 2020, not live state snapshots.",
                             "No odds, referee inputs, provider settlement, or production parity assertion.",
                             "No promotion decision from this diagnostic."])
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False),encoding="utf-8")


if __name__=="__main__":
    main()
