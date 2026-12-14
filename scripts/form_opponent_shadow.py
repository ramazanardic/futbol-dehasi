"""Venue- and opponent-adjusted form-rate research, independent of frozen V1.

No odds, new sources, or production changes. Select only on seasons beginning
2022/2023. Later seasons are retrospective diagnostics, not fresh blind evidence.
"""
from __future__ import annotations

import argparse
from collections import defaultdict, deque
import json
from pathlib import Path

import numpy as np

from form_model_shadow import form_rates, load, measure, weekly_interval


MODELS = ("shrink_12", "venue_only", "opponent_half", "opponent_full")
FAMILIES = ("MS", "O2.5", "BTTS")


def strength(history, day):
    """Weighted relative attack and concession rates, shrunk to league mean."""
    recent = [g for g in history if g[0] < day][-25:]
    if len(recent) < 4:
        return None
    weights = np.exp([-((day - g[0]).days) / 180 for g in recent])
    attack, defense = np.average([g[1:] for g in recent], axis=0, weights=weights)
    n = len(recent)
    return ((n * attack + 12) / (n + 12), (n * defense + 12) / (n + 12))


def observations(home_goals, away_goals, home_mean, away_mean, home_strength, away_strength, weight):
    """Normalize venue and opponent context using only pre-match ratings.

    Higher concession rating means weaker defense. A goal against weaker
    opposition carries less weight. Unknown opponent strength is neutral.
    """
    ha, hd = np.clip(home_strength or (1., 1.), .5, 2.) ** weight
    aa, ad = np.clip(away_strength or (1., 1.), .5, 2.) ** weight
    return ((home_goals / (home_mean * ad), away_goals / (away_mean * aa)),
            (away_goals / (away_mean * hd), home_goals / (home_mean * ha)))


def adjusted_rates(h, a, league_means):
    if h is None or a is None:
        return None
    hm, am = league_means
    return (float(np.clip(hm * h[0] * a[1], .2, 4.2)),
            float(np.clip(am * a[0] * h[1], .2, 4.2)))


def replay(df):
    rows = []
    for _, part in df.groupby("Division"):
        league = deque(maxlen=400)
        raw = defaultdict(lambda: deque(maxlen=25))
        histories = {k: defaultdict(lambda: deque(maxlen=25)) for k in MODELS[1:]}
        for stamp, games in part.groupby("MatchDate", sort=True):
            day = stamp.date()
            if league:
                means = tuple(np.maximum(.2, np.mean([g[1:] for g in league], axis=0)))
                pre = {team: strength(histories["venue_only"][team], day)
                       for team in set(games.HomeTeam) | set(games.AwayTeam)}
            else:
                means, pre = None, {}
            # Every prediction and historical correction uses the same frozen day-start state.
            updates = []
            for x in games.itertuples():
                h, a = x.HomeTeam, x.AwayTeam
                if means is not None:
                    predictions = {"shrink_12": form_rates(raw[h], raw[a], league, day, (25, 180, 12))}
                    for k in MODELS[1:]:
                        predictions[k] = adjusted_rates(strength(histories[k][h], day),
                                                         strength(histories[k][a], day), means)
                    if x.season >= 2022 and all(v is not None for v in predictions.values()):
                        rows.append((x.Index, predictions))
                    for k, weight in zip(MODELS[1:], (0., .5, 1.)):
                        hp, ap = observations(x.FTHome, x.FTAway, *means, pre[h], pre[a], weight)
                        updates.append((k, h, a, hp, ap))
            for k, h, a, hp, ap in updates:
                histories[k][h].append((day, *hp))
                histories[k][a].append((day, *ap))
            for x in games.itertuples():
                league.append((day, x.FTHome, x.FTAway))
                raw[x.HomeTeam].append((day, x.FTHome, x.FTAway))
                raw[x.AwayTeam].append((day, x.FTAway, x.FTHome))
    return rows


def run():
    df, raw_n = load()
    rows = replay(df)
    d = df.loc[[i for i, _ in rows]].reset_index(drop=True)
    val = d.season.isin([2022, 2023]).to_numpy()
    assert val.sum() > 1000
    scores = {k: measure(d, np.asarray([p[k] for _, p in rows])) for k in MODELS}
    def objective(k, mask):
        return float(np.mean([scores[k][f][0][mask].mean() for f in FAMILIES]))
    validation = {k: objective(k, val) for k in MODELS}
    selected = min(MODELS, key=lambda k: (validation[k], k))
    diagnostics = {}
    for season in (2024, 2025, 2026):
        mask = (d.season == season).to_numpy()
        assert mask.sum() > 500
        per_family = {}
        for family, (ll, br) in scores["shrink_12"].items():
            cll, cbr = scores[selected][family]
            delta = (cll - ll)[mask]
            per_family[family] = {
                "baseline_logloss": float(ll[mask].mean()), "candidate_logloss": float(cll[mask].mean()),
                "delta_logloss": float(delta.mean()), "baseline_brier": float(br[mask].mean()),
                "candidate_brier": float(cbr[mask].mean()),
                "weekly_ci95_delta": weekly_interval(delta, d.loc[mask, "MatchDate"]),
            }
        diagnostics[str(season)] = {
            "matches": int(mask.sum()), "league_count": int(d.loc[mask, "Division"].nunique()),
            "baseline_objective": objective("shrink_12", mask),
            "candidate_objective": objective(selected, mask), "families": per_family,
        }
    return {"raw_rows": raw_n, "clean_rows": len(df), "validation_matches": int(val.sum()),
            "validation_seasons": [2022, 2023], "validation_objective": validation,
            "selected": selected, "diagnostics": diagnostics,
            "scope": "Existing price-free form component; 22 allowed male leagues; same fixtures across candidates.",
            "limitations": "All later seasons are retrospective diagnostics, including the previously examined 2026/27 sample. No independent confirmation, no production promotion, no automatic tuning after evaluation. Exploratory intervals."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    result = run()
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print("FORM_OPPONENT_RESULT " + json.dumps(result, ensure_ascii=False))
