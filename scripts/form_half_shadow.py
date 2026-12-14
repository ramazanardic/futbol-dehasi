"""Measure the fixed form candidate's impact on half-time score markets.

Only existing local results; no prices or current calibration parameters.
No new tuning against the already inspected historical seasons.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import json

import numpy as np
import pandas as pd

from form_model_shadow import COLS, KEYS, ROOT, load, replay, weekly_interval
from quantfoot.models import yari_motoru as ym
from quantfoot.models.kapanis_motoru import _grid, DEFAULT_RHO


HALF_COLS = ["HTHome", "HTAway"]


def half_labels(df):
    """Use a unique consistent exact-date, team and FT identity only."""
    parts = []
    source = pd.read_csv(ROOT / "data/matches.csv", usecols=COLS + HALF_COLS, low_memory=False)
    source["MatchDate"] = pd.to_datetime(source.MatchDate, errors="coerce")
    parts.append(source[(source.MatchDate >= "2020-01-01") & (source.MatchDate < "2026-07-01")])
    rename = dict(Div="Division", Date="MatchDate", FTHG="FTHome", FTAG="FTAway",
                  HTHG="HTHome", HTAG="HTAway")
    for path in sorted((ROOT / "data/global_odds/latest/season_2627").glob("*.csv")):
        source = pd.read_csv(path, encoding_errors="replace", low_memory=False).rename(columns=rename)
        if not set(COLS + HALF_COLS).issubset(source):
            continue
        source = source[COLS + HALF_COLS].copy()
        source["MatchDate"] = pd.to_datetime(source.MatchDate, dayfirst=True, format="mixed", errors="coerce")
        parts.append(source[(source.MatchDate >= "2026-07-01") & (source.MatchDate < "2026-12-14")])
    raw = pd.concat(parts, ignore_index=True)
    for col in COLS[4:] + HALF_COLS:
        raw[col] = pd.to_numeric(raw[col], errors="coerce")
    raw = raw.dropna(subset=COLS + HALF_COLS)
    for col in COLS[4:] + HALF_COLS:
        raw = raw[np.isfinite(raw[col]) & (raw[col] >= 0) & (raw[col] % 1 == 0)]
    raw = raw[(raw.HTHome <= raw.FTHome) & (raw.HTAway <= raw.FTAway)]
    raw = raw.drop_duplicates(COLS + HALF_COLS)
    raw = raw[~raw.duplicated(KEYS, keep=False)]
    raw = raw.merge(df[COLS + ["season"]], on=COLS, validate="one_to_one")
    return raw


def events_and_targets(d):
    fh, fa, hh, ha = (d[c].to_numpy(dtype=int) for c in COLS[4:] + HALF_COLS)
    h, a, x, y = np.indices((ym.N,) * 4)
    x2, y2 = h - x, a - y
    sh, sa = fh - hh, fa - ha
    masks, targets = {}, {}
    def categorical(name, grid, actual, classes):
        masks[name] = np.stack([grid == k for k in range(classes)]) & ym._VALID
        targets[name] = np.asarray(actual, dtype=int)
    def binary(name, grid, actual):
        categorical(name, grid.astype(int), actual, 2)
    def result(hg, ag):
        return 1 - np.sign(hg - ag)
    def score_class(hg, ag):
        return np.where((hg <= 2) & (ag <= 2), hg * 3 + ag, 9)
    for name, hg, ag, g1, g2 in (("HT", x, y, hh, ha), ("2H", x2, y2, sh, sa)):
        categorical(name+"_1X2", result(hg, ag), result(g1, g2), 3)
        categorical(name+"_score", score_class(hg, ag), score_class(g1, g2), 10)
        for line in (1, 2, 3):
            binary(name+f"_over_{line-.5}", hg+ag >= line, g1+g2 >= line)
        binary(name+"_BTTS", (hg>0)&(ag>0), (g1>0)&(g2>0))
        binary(name+"_home_scores", hg>0, g1>0)
        binary(name+"_away_scores", ag>0, g2>0)
    categorical("HTFT", result(x,y)*3+result(h,a), result(hh,ha)*3+result(fh,fa), 9)
    categorical("most_goals_half", result(x+y,x2+y2), result(hh+ha,sh+sa), 3)
    binary("both_halves_BTTS", (x>0)&(y>0)&(x2>0)&(y2>0), (hh>0)&(ha>0)&(sh>0)&(sa>0))
    binary("both_halves_over_1.5", (x+y>=2)&(x2+y2>=2), (hh+ha>=2)&(sh+sa>=2))
    return masks, targets


def losses(probs, target):
    assert np.isfinite(probs).all() and (probs >= -1e-12).all()
    assert np.allclose(probs.sum(1), 1, atol=1e-8)
    y = np.eye(probs.shape[1])[target]
    return (-np.log(np.clip(probs[np.arange(len(target)),target],1e-12,1)), ((probs-y)**2).sum(1))


def run():
    df, raw_count = load()
    labels = half_labels(df)
    rows = replay(df)
    d = df.loc[[i for i,_ in rows]].copy()
    for model in ("baseline","shrink_12"):
        d[model+"_h"] = [p[model][0] for _,p in rows]
        d[model+"_a"] = [p[model][1] for _,p in rows]
    d = d.merge(labels[COLS+HALF_COLS], on=COLS, validate="one_to_one")
    seasons = {}
    for season in (2024,2025,2026):
        train = labels[labels.season < season]
        test = d[d.season == season].reset_index(drop=True)
        assert len(train)>1000 and len(test)>500
        assert train.MatchDate.max() < test.MatchDate.min()
        params = ym.fit_params(*(train[c].to_numpy(dtype=int) for c in COLS[4:]+HALF_COLS),
                               train.season.to_numpy(),train.Division.to_numpy())
        masks, targets = events_and_targets(test)
        g0 = _grid(test.baseline_h.to_numpy(),test.baseline_a.to_numpy(),DEFAULT_RHO)
        g1 = _grid(test.shrink_12_h.to_numpy(),test.shrink_12_a.to_numpy(),DEFAULT_RHO)
        # All variants share identical test fixtures and earlier-season half labels.
        models = ("baseline_empirical","shrink12_empirical","shrink12_binomial")
        p = {k:{f:np.zeros((len(test),len(mask))) for f,mask in masks.items()} for k in models}
        for div, group in test.groupby("Division"):
            idx = group.index.to_numpy()
            empirical = params.table(div)
            binomial = ym.binomial_table(params.recent_share)
            for family,mask in masks.items():
                for name,grid,table in ((models[0],g0,empirical),(models[1],g1,empirical),(models[2],g1,binomial)):
                    kernel = np.einsum("khaxy,haxy->kha",mask,table)
                    p[name][family][idx] = np.einsum("nha,kha->nk",grid[idx],kernel)
        report = {}
        for family,target in targets.items():
            ll = {k:losses(p[k][family],target) for k in models}
            delta = ll[models[1]][0]-ll[models[0]][0]
            report[family] = {"logloss":{k:float(v[0].mean()) for k,v in ll.items()},
                              "multiclass_brier":{k:float(v[1].mean()) for k,v in ll.items()},
                              "shrink12_minus_baseline_logloss":float(delta.mean()),
                              "weekly_ci95_delta":weekly_interval(delta,test.MatchDate)}
        seasons[str(season)] = {"matches":len(test),"train_half_matches":len(train),"families":report}
    return {"raw_rows":raw_count,"clean_ft_rows":len(df),"unique_consistent_half_rows":len(labels),
            "seasons":seasons,"scope":"Fixed form model versus original form; historical empirical half table fit on earlier seasons only.",
            "limitations":"Retrospective diagnostics, not an independent prospective test. No odds, no prices for ROI, no player or corner/card outcomes. No promotion; exploratory intervals, no multiplicity correction."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True,type=Path)
    args = parser.parse_args()
    result = run()
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print("FORM_HALF_RESULT "+json.dumps(result,ensure_ascii=False))
