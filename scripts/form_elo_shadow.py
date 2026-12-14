"""Chronological within-league Elo sensitivity on frozen form rates.

Reconstruct ratings from prior completed days, not present-day ClubElo.
Selection uses 2024/25 and 2025/26; 2026/27 is an inspected diagnostic.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path

import numpy as np

from form_model_shadow import load, replay, weekly_interval
from form_calibration_shadow import evaluate, objective


CONFIGS = {
    "no_elo": (20., 0.),
    "k10_weak": (10., .5),
    "k20_weak": (20., .5),
    "k40_weak": (40., .5),
    "k10_full": (10., 1.),
    "k20_full": (20., 1.),
    "k40_full": (40., 1.),
    "k20_quarter": (20., .25),
}


def chronological_diffs(df, k):
    """Ratings are league-specific; all same-day updates are delayed."""
    diffs = {}
    for _, part in df.groupby("Division"):
        rating = defaultdict(lambda: 1500.)
        for _, games in part.groupby("MatchDate", sort=True):
            updates = defaultdict(float)
            for x in games.itertuples():
                h, a = x.HomeTeam, x.AwayTeam
                diff = rating[h] - rating[a]
                diffs[x.Index] = diff
                expected = 1. / (1. + 10. ** (-(diff + 60.) / 400.))
                actual = 1. if x.FTHome > x.FTAway else (0. if x.FTHome < x.FTAway else .5)
                delta = k * (actual - expected)
                updates[h] += delta
                updates[a] -= delta
            for team, delta in updates.items():
                rating[team] += delta
    return diffs


def tilted(means, diffs, weight):
    tilt = np.exp(np.clip(weight * diffs / 800., -.35, .35))
    return means * np.column_stack([tilt, 1. / tilt])


def run():
    df, _ = load()
    rows = replay(df)
    idx = [i for i, _ in rows]
    d = df.loc[idx].reset_index(drop=True)
    means = np.asarray([p["shrink_12"] for _, p in rows])
    ratings = {k: chronological_diffs(df, k) for k in (10.,20.,40.)}
    va = d.season.isin([2024,2025]).to_numpy()
    te = (d.season == 2026).to_numpy()
    assert va.sum() > 1000 and te.sum() > 500
    assert d.loc[va,"MatchDate"].max() < d.loc[te,"MatchDate"].min()
    inputs = {}
    for name,(k,w) in CONFIGS.items():
        diffs = np.array([ratings[k][i] for i in idx])
        inputs[name] = tilted(means,diffs,w)
    validation = {name:objective(evaluate(d.loc[va],rates[va],"raw",[]))
                  for name,rates in inputs.items()}
    selected = min(CONFIGS,key=lambda n:(validation[n],n))
    old = evaluate(d.loc[te],inputs["no_elo"][te],"raw",[])
    new = evaluate(d.loc[te],inputs[selected][te],"raw",[])
    families = {}
    for family,(ll,b,ece) in old.items():
        nl,nb,ne = new[family]
        delta = nl-ll
        families[family] = {"baseline_logloss":float(ll.mean()),"candidate_logloss":float(nl.mean()),
                            "delta_logloss":float(delta.mean()),"baseline_brier":float(b.mean()),
                            "candidate_brier":float(nb.mean()),"baseline_ece":ece,"candidate_ece":ne,
                            "weekly_ci95_delta":weekly_interval(delta,d.loc[te,"MatchDate"])}
    return {"scope":"Reconstructed within-league Elo on fixed form component, not production ClubElo.",
            "configs":CONFIGS,"validation_matches":int(va.sum()),"test_matches":int(te.sum()),
            "validation_objective":validation,"selected":selected,
            "baseline_objective":objective(old),"candidate_objective":objective(new),
            "families":families,
            "limitations":"Previously inspected retrospective seasons. Fixed home advantage 60 Elo points. No cross-league transfer, current Elo snapshots, xG, odds or production promotion."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output",required=True,type=Path)
    args = parser.parse_args()
    result = run()
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print("FORM_ELO_RESULT "+json.dumps(result,ensure_ascii=False))
