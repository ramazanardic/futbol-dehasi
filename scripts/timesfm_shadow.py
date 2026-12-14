"""Chronological shadow benchmark; never changes production forecasts."""
from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import date
from importlib.metadata import version
from itertools import groupby
import json
import math
from pathlib import Path
from statistics import fmean
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from quantfoot.data.fixture_scope import excluded
from quantfoot.evaluation.walk_forward import _online_update
from quantfoot.models.bivariate_poisson import BivariatePoissonModel
from quantfoot.models.dynamic_gas_poisson import DynamicGASPoissonModel
from quantfoot.models.pi_ratings import PiRatingsModel
from quantfoot.models.timesfm_signal import CHECKPOINT, TimesFMBackend, forecast_signal, histories
from quantfoot.models.xg_dixon_coles import HybridXGDixonColes, MatchObservation, derive_markets_from_matrix, score_matrix
from quantfoot.predictor import MatchForecastInput, predict_match

# Confirmed men's competition codes used by the repository's market benchmark.
LEAGUES = ("E0", "E1", "E2", "E3", "EC", "SC0", "SC1", "SC2", "SC3", "D1", "D2",
           "SP1", "SP2", "I1", "I2", "F1", "F2", "N1", "B1", "P1", "T1", "G1")
LINES = (1.5, 2.5, 3.5, 4.5, 5.5)
WEIGHT = 0.15  # predeclared, not selected on the evaluation period


def events(markets):
    return {"1x2": [markets["1x2"][k] for k in ("home", "draw", "away")],
            "btts": markets["btts"]["yes"],
            **{f"over_{line}": markets["over_under"][str(line)]["over"] for line in LINES}}


def candidate(h, a):
    h, a = (max(0.05, min(8.0, x)) for x in (h, a))
    return events(derive_markets_from_matrix(score_matrix(h, a, rho=0), h, a, rho=0))


def blend(base, extra):
    return {k: [(1-WEIGHT)*x + WEIGHT*y for x, y in zip(base[k], extra[k])]
            if k == "1x2" else (1-WEIGHT)*base[k] + WEIGHT*extra[k] for k in base}


def losses(p, h, a):
    y = 0 if h > a else 1 if h == a else 2
    one = [int(i == y) for i in range(3)]
    out = {"1x2_logloss": -math.log(max(1e-12, p["1x2"][y])),
           "1x2_brier": sum((x-z)**2 for x, z in zip(p["1x2"], one)),
           "1x2_rps": sum((sum(p["1x2"][:i])-sum(one[:i]))**2 for i in (1, 2))/2}
    outcomes = {"btts": int(h > 0 and a > 0), **{f"over_{line}": int(h+a > line) for line in LINES}}
    for k, z in outcomes.items():
        q = min(1-1e-12, max(1e-12, p[k]))
        out[k+"_brier"] = (q-z)**2
        out[k+"_logloss"] = -math.log(q if z else 1-q)
    return out


def load(path, league, start, end):
    frame = pd.read_csv(path, low_memory=False)
    frame = frame.loc[frame.Division == league].dropna(subset=["HomeTeam", "AwayTeam", "FTHome", "FTAway", "MatchDate"])
    obs = []
    keys = set()
    for r in frame.to_dict("records"):
        d = date.fromisoformat(str(r["MatchDate"])[:10])
        if not start <= d < end or excluded(r):
            continue
        h, a = float(r["FTHome"]), float(r["FTAway"])
        if any(not math.isfinite(v) or v < 0 or not v.is_integer() for v in (h, a)):
            raise ValueError("Invalid result")
        key = (d, str(r["HomeTeam"]), str(r["AwayTeam"]))
        if key in keys:
            raise ValueError(f"Duplicate fixture: {key}")
        keys.add(key)
        obs.append(MatchObservation(key[1], key[2], h, a, d))
    return sorted(obs, key=lambda m: m.date)


def benchmark(obs, league, start, backend, *, context=64, minimum=24):
    history = []
    rows = defaultdict(lambda: defaultdict(list))
    evaluated = eligible = 0
    positives = defaultdict(int)
    paired_by_week = defaultdict(lambda: defaultdict(list))
    models = None
    month = None
    for day, group in groupby(obs, key=lambda m: m.date):
        today = list(group)
        if day >= start:
            eligible += len(today)
            ready = [(m, histories(history, m.home, m.away, day, context=context, minimum=minimum))
                     for m in today]
            ready = [(m, s) for m, s in ready if s is not None]
            if ready and (models is None or month != (day.year, day.month)):
                asof = history[-1].date
                models = (HybridXGDixonColes().fit(history, as_of=asof),
                          BivariatePoissonModel().fit(history, as_of=asof, iterations=22),
                          DynamicGASPoissonModel().fit(history, as_of=asof),
                          PiRatingsModel().fit(history, as_of=asof))
                month = (day.year, day.month)
            for m, series in ready:
                dc, bp, gas, pi = models
                base = events(predict_match(MatchForecastInput(m.home, m.away, league, match_date=day),
                                            dc_model=dc, bp_model=bp, gas_model=gas, pi_model=pi)["markets"])
                signal = forecast_signal(series, backend)
                fm = candidate(signal.home_rate, signal.away_rate)
                # Equal series weights, matching TimesFM's attack/defence combination.
                mean = candidate(fmean([fmean(series[0]), fmean(series[1])]),
                                 fmean([fmean(series[2]), fmean(series[3])]))
                outcomes = {"btts": int(m.home_goals > 0 and m.away_goals > 0),
                            **{f"over_{line}": int(m.home_goals + m.away_goals > line) for line in LINES}}
                for k, v in outcomes.items():
                    positives[k] += v
                base_loss = losses(base, m.home_goals, m.away_goals)
                week = day.isocalendar()[:2]
                for name, pred in (("baseline", base), ("timesfm", fm), ("rolling_mean", mean),
                                   ("baseline_plus_timesfm", blend(base, fm)),
                                   ("baseline_plus_mean", blend(base, mean))):
                    for metric, value in losses(pred, m.home_goals, m.away_goals).items():
                        rows[name][metric].append(value)
                        if name in {"baseline_plus_timesfm", "baseline_plus_mean"}:
                            paired_by_week[name][week, metric].append(value - base_loss[metric])
                evaluated += 1
        # No result from the current day can enter another forecast of the same day.
        if models is not None:
            for m in today:
                _online_update(models[2], models[3], m)
        history.extend(today)
    summary = {name: {metric: fmean(vals) for metric, vals in metrics.items()} for name, metrics in rows.items()}
    intervals = {name: block_intervals(values) for name, values in paired_by_week.items()}
    return {"eligible": eligible, "evaluated": evaluated, "missing_history": eligible-evaluated,
            "coverage": evaluated/eligible if eligible else None, "metrics": summary,
            "event_counts": {k: positives[k] for k in ("btts", *(f"over_{line}" for line in LINES))},
            "paired_week_bootstrap": intervals}


def block_intervals(values, *, seed=42):
    """Paired weekly blocks preserve same-week dependence. No CI below 10 weeks."""
    import numpy as np
    rng = np.random.default_rng(seed)
    out = {}
    for metric in sorted({k[1] for k in values}):
        blocks = [v for (week, name), v in sorted(values.items()) if name == metric]
        n = len(blocks)
        if n < 10:
            out[metric] = {"weeks": n, "ci95": None}
            continue
        totals = np.asarray([sum(b) for b in blocks])
        counts = np.asarray([len(b) for b in blocks])
        idx = rng.integers(0, n, size=(2000, n))
        boot = totals[idx].sum(axis=1) / counts[idx].sum(axis=1)
        out[metric] = {"weeks": n, "mean_delta": float(totals.sum()/counts.sum()),
                       "ci95": np.quantile(boot, [0.025, 0.975]).tolist()}
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", default="data/matches.csv")
    parser.add_argument("--league", choices=LEAGUES, required=True)
    parser.add_argument("--history-start", type=date.fromisoformat, required=True)
    parser.add_argument("--eval-start", type=date.fromisoformat, required=True)
    parser.add_argument("--eval-end", type=date.fromisoformat, required=True)
    parser.add_argument("--revision", required=True, help="Hugging Face checkpoint commit SHA")
    parser.add_argument("--context", type=int, default=64)
    parser.add_argument("--minimum", type=int, default=24)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not args.history_start < args.eval_start < args.eval_end or not 1 <= args.minimum <= args.context <= 128:
        parser.error("Invalid dates or context")
    if len(args.revision) != 40 or any(c not in "0123456789abcdef" for c in args.revision):
        parser.error("Use a full lowercase model commit SHA")
    obs = load(args.csv, args.league, args.history_start, args.eval_end)
    result = benchmark(obs, args.league, args.eval_start,
                       TimesFMBackend(context=args.context, revision=args.revision),
                       context=args.context, minimum=args.minimum)
    result.update({"status": "research_only", "checkpoint": CHECKPOINT, "revision": args.revision,
                   "timesfm_version": version("timesfm"), "league": args.league,
                   "history_start": str(args.history_start), "eval_start": str(args.eval_start),
                   "eval_end_exclusive": str(args.eval_end), "context": args.context,
                   "minimum": args.minimum, "weight": WEIGHT, "target": "goals",
                   "baseline": "four fundamental models, monthly refit, daily GAS/Pi updates, no market/Elo/lineup"})
    if not result["evaluated"]:
        raise RuntimeError("No matched forecasts; extend history")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
