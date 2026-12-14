"""Chronological shadow benchmark; never changes production forecasts."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import replace
from datetime import date, timedelta
from importlib.metadata import version
from itertools import groupby
import json
import hashlib
import math
from pathlib import Path
from statistics import fmean
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from quantfoot.data.fixture_scope import excluded
from quantfoot.data.open_matchday import estimate_shot_proxy_xg
from quantfoot.data.xg_arsiv import LEAGUES as XG_LEAGUES, XG_FILE, read_xg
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
LINES = (0.5, 1.5, 2.5, 3.5, 4.5, 5.5)
WEIGHT = 0.15  # predeclared, not selected on the evaluation period
TARGETS = ("goals", "xg", "shot_proxy", "first_half", "second_half")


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


def verified_xg(rows):
    """Unique matched team/date/score; ambiguous or invalid xG is never used."""
    index = defaultdict(set)
    for r in rows:
        if not all(r.get(k) for k in ("div", "ev_fd", "dep_fd")):
            continue
        values = (float(r["ev_xg"]), float(r["dep_xg"]))
        if any(not math.isfinite(x) or x < 0 for x in values):
            continue
        d = date.fromisoformat(r["tarih"])
        for shift in (-1, 0, 1):
            key = (r["div"], d + timedelta(days=shift), r["ev_fd"], r["dep_fd"], r["hg"], r["ag"])
            index[key].add(values)
    return {k: next(iter(v)) for k, v in index.items() if len(v) == 1}


def nonnegative_int(x):
    try:
        value = float(x)
    except (TypeError, ValueError):
        return None
    return int(value) if math.isfinite(value) and value >= 0 and value.is_integer() else None


def load(path, league, start, end, *, target="goals", audit=None, xg_path=None):
    frame = pd.read_csv(path, low_memory=False)
    frame = frame.loc[frame.Division == league].dropna(subset=["HomeTeam", "AwayTeam", "FTHome", "FTAway", "MatchDate"])
    obs = []
    keys = set()
    missing_half = []
    source_dates = []
    raw_xg = [r for r in read_xg(xg_path) if XG_LEAGUES.get(r["lig"]) == league] if target == "xg" else []
    xg = verified_xg(raw_xg)
    matched_dates = []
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
        source_dates.append(d)
        hx = ax = None
        if target == "xg":
            hx, ax = xg.get((league, d, key[1], key[2], h, a), (None, None))
            if hx is not None and ax is not None:
                matched_dates.append(d)
        elif target == "shot_proxy":
            hs, ht = nonnegative_int(r.get("HomeShots")), nonnegative_int(r.get("HomeTarget"))
            aws, at = nonnegative_int(r.get("AwayShots")), nonnegative_int(r.get("AwayTarget"))
            if hs is not None and ht is not None and ht <= hs:
                hx = estimate_shot_proxy_xg(hs, ht)
            if aws is not None and at is not None and at <= aws:
                ax = estimate_shot_proxy_xg(aws, at)
        elif target in {"first_half", "second_half"}:
            hh, ha = nonnegative_int(r.get("HTHome")), nonnegative_int(r.get("HTAway"))
            if hh is None or ha is None or hh > h or ha > a:
                missing_half.append(d)
                continue
            h, a = (hh, ha) if target == "first_half" else (h-hh, a-ha)
        obs.append(MatchObservation(key[1], key[2], h, a, d, home_xg=hx, away_xg=ax))
    if audit is not None:
        audit.update({"source_dates": source_dates, "missing_half_dates": missing_half,
                      "xg_source_rows": len(raw_xg), "xg_source_last": max((r["tarih"] for r in raw_xg), default=None),
                      "xg_matched_dates": matched_dates, "xg_mapped_rows": sum(bool(r.get("div") and r.get("ev_fd") and r.get("dep_fd")) for r in raw_xg)})
    return sorted(obs, key=lambda m: m.date)


def benchmark(obs, league, start, backend, *, context=64, minimum=24, target="goals"):
    history = []
    baseline_history = []
    rows = defaultdict(lambda: defaultdict(list))
    evaluated = eligible = 0
    positives = defaultdict(int)
    paired_by_week = defaultdict(lambda: defaultdict(list))
    predictions = []
    models = None
    month = None
    for day, group in groupby(sorted(obs, key=lambda m: m.date), key=lambda m: m.date):
        today = list(group)
        if day >= start:
            eligible += len(today)
            ready = [(m, histories(history, m.home, m.away, day, context=context, minimum=minimum,
                                     target="xg" if target in {"xg", "shot_proxy"} else "goals"))
                     for m in today]
            ready = [(m, s) for m, s in ready if s is not None]
            if ready and (models is None or month != (day.year, day.month)):
                asof = baseline_history[-1].date
                models = (HybridXGDixonColes().fit(baseline_history, as_of=asof),
                          BivariatePoissonModel().fit(baseline_history, as_of=asof, iterations=22),
                          DynamicGASPoissonModel().fit(baseline_history, as_of=asof),
                          PiRatingsModel().fit(baseline_history, as_of=asof))
                month = (day.year, day.month)
            for m, series in ready:
                dc, bp, gas, pi = models
                base_result = predict_match(MatchForecastInput(m.home, m.away, league, match_date=day),
                                            dc_model=dc, bp_model=bp, gas_model=gas, pi_model=pi)
                base = events(base_result["markets"])
                signal = forecast_signal(series, backend, target=target)
                fm = candidate(signal.home_rate, signal.away_rate)
                # Equal series weights, matching TimesFM's attack/defence combination.
                mh = fmean([fmean(series[0]), fmean(series[1])])
                ma = fmean([fmean(series[2]), fmean(series[3])])
                mean = candidate(mh, ma)
                # Preserve opponent-aware baseline strength; add bounded time-series form ratios.
                # A recent-five average is the matched cheap control for the same ratio method.
                bh, ba = (base_result["final_xg"][k] for k in ("home", "away"))
                adjusted = candidate(bh * form_ratio(signal.home_rate, mh), ba * form_ratio(signal.away_rate, ma))
                recent_h = fmean([fmean(series[0][-5:]), fmean(series[1][-5:])])
                recent_a = fmean([fmean(series[2][-5:]), fmean(series[3][-5:])])
                adjusted_mean = candidate(bh * form_ratio(recent_h, mh), ba * form_ratio(recent_a, ma))
                outcomes = {"btts": int(m.home_goals > 0 and m.away_goals > 0),
                            **{f"over_{line}": int(m.home_goals + m.away_goals > line) for line in LINES}}
                for k, v in outcomes.items():
                    positives[k] += v
                base_loss = losses(base, m.home_goals, m.away_goals)
                week = day.isocalendar()[:2]
                candidates = dict((("baseline", base), ("timesfm", fm), ("rolling_mean", mean),
                                   ("baseline_plus_timesfm", blend(base, fm)),
                                   ("baseline_plus_mean", blend(base, mean)),
                                   ("baseline_plus_adjusted_timesfm", blend(base, adjusted)),
                                   ("baseline_plus_adjusted_recent5", blend(base, adjusted_mean))))
                predictions.append({"date": str(day), "home": m.home, "away": m.away,
                                    "goals": [m.home_goals, m.away_goals], "probabilities": candidates})
                for name, pred in candidates.items():
                    for metric, value in losses(pred, m.home_goals, m.away_goals).items():
                        rows[name][metric].append(value)
                        if name.startswith("baseline_plus_"):
                            paired_by_week[name][week, metric].append(value - base_loss[metric])
                for a, b in (("baseline_plus_timesfm", "baseline_plus_mean"),
                             ("baseline_plus_adjusted_timesfm", "baseline_plus_adjusted_recent5")):
                    la, lb = losses(candidates[a], m.home_goals, m.away_goals), losses(candidates[b], m.home_goals, m.away_goals)
                    for metric in la:
                        paired_by_week[a+"_vs_"+b][week, metric].append(la[metric]-lb[metric])
                evaluated += 1
        # No result from the current day can enter another forecast of the same day.
        clean = [replace(m, home_xg=None, away_xg=None) for m in today]
        if models is not None:
            for m in clean:
                _online_update(models[2], models[3], m)
        baseline_history.extend(clean)
        history.extend(today)
    summary = {name: {metric: fmean(vals) for metric, vals in metrics.items()} for name, metrics in rows.items()}
    intervals = {name: block_intervals(values) for name, values in paired_by_week.items()}
    return {"eligible": eligible, "evaluated": evaluated, "missing_history": eligible-evaluated,
            "coverage": evaluated/eligible if eligible else None, "metrics": summary,
            "event_counts": {k: positives[k] for k in ("btts", *(f"over_{line}" for line in LINES))},
            "paired_week_bootstrap": intervals, "predictions": predictions}


def form_ratio(pred, average):
    """Predeclared bounded adjustment, no optimization on evaluation results."""
    return max(0.7, min(1.3, (pred + 0.25) / (average + 0.25)))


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
    parser.add_argument("--target", choices=TARGETS, default="goals")
    parser.add_argument("--xg-path", type=Path, default=XG_FILE)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not args.history_start < args.eval_start < args.eval_end or not 1 <= args.minimum <= args.context <= 128:
        parser.error("Invalid dates or context")
    if len(args.revision) != 40 or any(c not in "0123456789abcdef" for c in args.revision):
        parser.error("Use a full lowercase model commit SHA")
    audit = {}
    obs = load(args.csv, args.league, args.history_start, args.eval_end, target=args.target, audit=audit, xg_path=args.xg_path)
    result = benchmark(obs, args.league, args.eval_start,
                       TimesFMBackend(context=args.context, revision=args.revision),
                       context=args.context, minimum=args.minimum, target=args.target)
    source_days = [d for d in audit["source_dates"] if d >= args.eval_start]
    result["archive_eval_matches"] = len(source_days)
    result["archive_last_match"] = str(max(source_days)) if source_days else None
    result["missing_half_results"] = sum(d >= args.eval_start for d in audit["missing_half_dates"])
    if args.target == "xg":
        matched = audit["xg_matched_dates"]
        result["xg_audit"] = {"source_rows": audit["xg_source_rows"], "mapped_rows": audit["xg_mapped_rows"],
                              "source_last": audit["xg_source_last"], "matched_history": sum(d < args.eval_start for d in matched),
                              "matched_eval": sum(d >= args.eval_start for d in matched),
                              "matched_last": str(max(matched)) if matched else None,
                              "sha256": hashlib.sha256(args.xg_path.read_bytes()).hexdigest() if args.xg_path.exists() else None}
    result["archive_sha256"] = hashlib.sha256(Path(args.csv).read_bytes()).hexdigest()
    result.update({"status": "research_only", "checkpoint": CHECKPOINT, "revision": args.revision,
                   "timesfm_version": version("timesfm"), "league": args.league,
                   "history_start": str(args.history_start), "eval_start": str(args.eval_start),
                   "eval_end_exclusive": str(args.eval_end), "context": args.context,
                   "minimum": args.minimum, "weight": WEIGHT, "target": args.target,
                   "baseline": "four fundamental models, monthly refit, daily GAS/Pi updates, no market/Elo/lineup; half variants fitted to half scores"})
    if not result["evaluated"]:
        result["status"] = "no_evaluable_matches"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    predictions = result.pop("predictions")
    prediction_file = args.output.with_suffix(".jsonl")
    prediction_file.write_text("".join(json.dumps(x, allow_nan=False)+"\n" for x in predictions), encoding="utf-8")
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2, allow_nan=False))
    if not result["evaluated"]:
        raise RuntimeError("No matched forecasts; extend history or verify archive coverage")


if __name__ == "__main__":
    main()
