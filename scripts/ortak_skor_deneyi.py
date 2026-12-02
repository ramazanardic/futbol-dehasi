#!/usr/bin/env python3
"""Repeatable matched, rolling HT/FT experiment. No production writes."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation import joint_score_experiment as js, yuksek_oran_backtest as bt
from quantfoot.markets import yuksek_oran_modeli as ym

CLASS_LABELS = {"htft": ym.HTFT_LABELS, "ms_result": ("1", "0", "2")}


def unique_history(df):
    key = ["Division", "MatchDate", "HomeTeam", "AwayTeam"]
    score = ["FTHome", "FTAway", "HTHome", "HTAway"]
    complete = df[score].notna().all(axis=1)
    valid = complete & (df[score].ge(0) & df[score].mod(1).eq(0)).all(axis=1)
    df = df[valid].copy()
    # Exclude conflicting-score duplicates; choose the most complete market input for exact duplicates.
    conflict = df.groupby(key, dropna=False)[score].transform("nunique").gt(1).any(axis=1)
    df = df[~conflict].copy()
    df["_odds_complete"] = df[["p1", "p2", "po"]].notna().all(axis=1)
    return df.sort_values("_odds_complete", ascending=False, kind="stable").drop_duplicates(key).sort_values(
        ["MatchDate", "Division", "HomeTeam", "AwayTeam"]).drop(columns="_odds_complete").reset_index(drop=True)


def experiment(path: Path, start: str, end: str | None, divisions: list[str] | None):
    df = bt.load_matches(path)
    if divisions:
        df = df[df.Division.isin(divisions)]
    if end:
        df = df[df.MatchDate < end]
    df = unique_history(df)
    if df.empty:
        raise ValueError("No valid completed HT/FT matches.")
    f = bt.add_market_lambdas(bt.build_features(df))
    valid = f[["lam_p", "mu_p", "lam_m", "mu_m", "p1", "p2", "po"]].notna().all(axis=1)
    f = f[valid].reset_index(drop=True)
    take = f.MatchDate.ge(start).to_numpy()
    if not take.any() or (~take).sum() < 500:
        raise ValueError("Need aligned test matches and at least 500 earlier calibration matches.")
    y = bt.outcomes(f)
    fh, fa, hh, ha = (f[k].to_numpy(int) for k in ("FTHome", "FTAway", "HTHome", "HTAway"))
    y["ms_result"] = y["htft"] % 3
    y["both_kg"] = ((hh > 0) & (ha > 0) & (fh > hh) & (fa > ha)).astype(int)
    y["six"] = ((fh + fa) >= 6).astype(int)
    # Match the documented incumbent specification, not its post-holdout trained parameter file.
    cfg = bt.ProbConfig(w_market=1., gamma_team=0., rho_iy=0., rho_2y=0., rho_ms=0.)
    mh, ma, _ = bt.game_state_multipliers(f, cfg)
    raw = bt.raw_probs(f, cfg, "sonra", (mh, ma), ft_from_halves=True)
    previous, _ = bt.walk_forward_calibrate(f, raw, y, "2022-07")
    del raw
    tested = f.loc[take].reset_index(drop=True)
    weeks = tested.MatchDate.dt.to_period("W-SUN").astype(str).to_numpy()
    ones = np.ones((len(tested), 3))
    out = {"ayri_kalibrasyon": {k: p[take] for k, p in previous.items()},
           "dogrudan_piyasa_1x2": {"ms_result": tested[["p1", "px", "p2"]].to_numpy()}}
    out["ayri_kalibrasyon"]["ms_result"] = out["ayri_kalibrasyon"]["htft"].reshape(-1, 3, 3).sum(axis=1)
    out["ortak_durum"] = js.aligned_classes(js.joint_score(
        *bt.blended_lambdas(tested, cfg), *bt.half_shares(tested, cfg), mh[take], ma[take]))
    fixed = np.full(len(tested), bt.OLD_SHARE)
    for name, columns in (("piyasa_turevi", ("lam_p", "mu_p")), ("basit_takim", ("lam_m", "mu_m"))):
        out[name] = js.aligned_classes(js.joint_score(
            *(tested[col] for col in columns), fixed, fixed, ones, ones))
    report = {"n": len(tested), "start": str(tested.MatchDate.min().date()), "end": str(tested.MatchDate.max().date()),
              "divisions": sorted(tested.Division.unique()), "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
              "notes": ["Arşiv 1X2/2.5 alt-üst fiyatları: karar saatinde alınmış canlı fiyatlar değildir.",
                        "Ayrı kalibrasyon araştırma hattının kronolojik benzetimidir, tüm canlı boru hattı değildir.",
                        "Skor isabeti: ortak tam-skor kod listesi; diğer kategorisi isabet sayılmaz.",
                        "6+ ve iki yarıda KG için ayrı kalibrasyon kıyası yok. Bu deney ROI veya canlı üstünlük göstermez."],
              "metrics": {}}
    for target in ("ms_result", "ht", "ft", "htft", "kg2", "both_kg", "six"):
        result = report["metrics"][target] = {}
        truth = y[target][take]
        challenger = bt.per_row_ll(out["ortak_durum"][target], truth)
        for name, forecasts in out.items():
            if target not in forecasts:
                continue
            p = forecasts[target]
            stats = bt.multi_metrics(p, truth) if p.ndim == 2 else bt.binary_metrics(p, truth)
            if target in ("ht", "ft"):
                stats.update(top1=js.exact_top_k(p, truth, 1), top3=js.exact_top_k(p, truth, 3))
            if target == "ms_result":
                stats["top1"] = float((p.argmax(axis=1) == truth).mean())
            if target in CLASS_LABELS:
                stats["event_rates"] = bt.class_freq(p, truth, list(CLASS_LABELS[target]))
            if p.ndim == 1:
                stats["positive_matches"] = int(truth.sum())
            if name != "ortak_durum":
                stats["joint_minus_this_logloss"] = js.week_block_delta(
                    challenger - bt.per_row_ll(p, truth), weeks)
            result[name] = stats
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--csv", type=Path, default=ROOT / "data/matches.csv")
    p.add_argument("--start", default="2024-07-01")
    p.add_argument("--end", help="Exclusive date")
    p.add_argument("--division", action="append")
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    report = experiment(a.csv, a.start, a.end, a.division)
    a.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f'{report["n"]} matches, {report["start"]} to {report["end"]} -> {a.out}')


if __name__ == "__main__":
    main()
