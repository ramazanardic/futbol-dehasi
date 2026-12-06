"""Offline comparison of the three core markets: league prior, team Poisson, and available pre-close fields.

This is a retrospective archive benchmark, not a test of the live combined model.
For each match, both football models see only earlier calendar dates. Pinnacle
archive fields have no verified observation times; closing fields are not used.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
from datetime import date
from itertools import groupby
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.special import pdtr
from scipy.stats import skellam

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.archive_team_aliases import archive_team_identity  # noqa: E402

COLUMNS = ("Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway",
           "PSHome", "PSDraw", "PSAway", "PSOver25", "PSUnder25")
MARKETS = ("1X2", "2.5 Alt/Üst", "KG Var/Yok")
HISTORY = 365
MIN_LEAGUE, MIN_VENUE, PRIOR = 80, 5, 6


def read_archive(path, cutoff):
    a = pd.read_csv(path, usecols=list(COLUMNS), low_memory=False)
    d = pd.to_datetime(a.MatchDate, format="%Y-%m-%d", errors="coerce")
    valid = (d >= pd.Timestamp("2019-01-01")) & (d < pd.Timestamp(cutoff))
    valid &= a[list(COLUMNS[:6])].notna().all(axis=1)
    for col in ("FTHome", "FTAway"):
        valid &= a[col].between(0, 30) & a[col].mod(1).eq(0)
    a = a.loc[valid].copy()
    a["MatchDate"] = d.loc[valid].dt.date.map(date.toordinal)
    for col in ("HomeTeam", "AwayTeam"):
        a[col] = [archive_team_identity(lg, team) for lg, team in zip(a.Division, a[col])]
    a = a[a.HomeTeam.ne(a.AwayTeam) & a.HomeTeam.ne("") & a.AwayTeam.ne("")]
    key = list(COLUMNS[:4])
    conflicting_or_duplicate = a.duplicated(key, keep=False)
    dropped = int(conflicting_or_duplicate.sum())
    return a.loc[~conflicting_or_duplicate].sort_values("MatchDate")[list(COLUMNS)], dropped


def replay(rows, start):
    """Yield paired rates; batch updates by date to prohibit same-day leakage."""
    hist, league, sides = defaultdict(deque), defaultdict(Counter), defaultdict(Counter)

    def apply(row, sign):
        day, lg, h, a, gh, ga = row
        lgc = league[lg]
        lgc["n"] += sign
        lgc["h"] += sign * gh
        lgc["a"] += sign * ga
        for key, gf, gx in (((lg, h, "h"), gh, ga), ((lg, a, "a"), ga, gh)):
            sc = sides[key]
            sc["n"] += sign
            sc["gf"] += sign * gf
            sc["ga"] += sign * gx

    for day, group in groupby(rows, key=lambda r: r[1]):
        today = list(group)
        for lg, _, h, a, gh, ga, *odds in today:
            q = hist[lg]
            while q and q[0][0] < day - HISTORY:
                apply(q.popleft(), -1)
            c, hc, ac = league[lg], sides[lg, h, "h"], sides[lg, a, "a"]
            if day < start or c["n"] < MIN_LEAGUE or min(hc["n"], ac["n"]) < MIN_VENUE:
                continue
            lh, la = c["h"] / c["n"], c["a"] / c["n"]
            if min(lh, la) <= 0:
                continue

            def rate(q, side, prior):
                return (q[side] + PRIOR * prior) / (q["n"] + PRIOR)

            mh = rate(hc, "gf", lh) * rate(ac, "ga", lh) / lh
            ma = rate(ac, "gf", la) * rate(hc, "ga", la) / la
            yield day, int(gh), int(ga), lh, la, np.clip(mh, .1, 6), np.clip(ma, .1, 6), *odds
        for lg, _, h, a, gh, ga, *_ in today:
            settled = (day, lg, h, a, gh, ga)
            hist[lg].append(settled)
            apply(settled, 1)


def probs(h, a):
    draw = skellam.pmf(0, h, a)
    away = skellam.cdf(-1, h, a)
    over = 1 - pdtr(2, h + a)
    kg = np.expm1(-h) * np.expm1(-a)
    return np.column_stack((1 - draw - away, draw, away)), np.column_stack((over, 1 - over)), np.column_stack((kg, 1 - kg))


def metrics(p, y):
    if not len(y):
        return {"n": 0}
    hot = np.eye(p.shape[1])[y]
    return {"n": len(y), "accuracy": round(float(np.mean(p.argmax(axis=1) == y)), 6),
            "brier": round(float(np.mean(np.sum((p - hot) ** 2, axis=1))), 6),
            "log_loss": round(float(-np.log(np.clip(p[np.arange(len(y)), y], 1e-12, 1)).mean()), 6)}


def compare(samples):
    if not samples:
        return {k: {"football": {"league": {"n": 0}, "team": {"n": 0}}, "paired_pinnacle": {"n": 0}} for k in MARKETS}
    z = np.asarray(samples, dtype=float)
    h, a = z[:, 1], z[:, 2]
    outcomes = (np.where(h > a, 0, np.where(h == a, 1, 2)), (h + a <= 2).astype(int),
                ((h == 0) | (a == 0)).astype(int))
    baseline, team = probs(z[:, 3], z[:, 4]), probs(z[:, 5], z[:, 6])
    result = {}
    for i, name in enumerate(MARKETS):
        y = outcomes[i]
        info = {"football": {"league": metrics(baseline[i], y), "team": metrics(team[i], y)},
                "paired_pinnacle": {"n": 0, "reason": "no direct BTTS odds field"} if i == 2 else {"n": 0}}
        if i < 2:
            odds = z[:, 7:10] if i == 0 else z[:, 10:12]
            valid = (np.isfinite(odds) & (odds > 1)).all(axis=1)
            inv = 1 / odds[valid]
            p = inv / inv.sum(axis=1, keepdims=True)
            info["paired_pinnacle"] = {"n": int(valid.sum()), "market": metrics(p, y[valid]),
                                      "team": metrics(team[i][valid], y[valid]),
                                      "league": metrics(baseline[i][valid], y[valid])}
        result[name] = info
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path, default=ROOT / "data/matches.csv")
    p.add_argument("--cutoff", type=date.fromisoformat, required=True, help="Exclusive date boundary")
    p.add_argument("--out", type=Path)
    ar = p.parse_args()
    a, dup = read_archive(ar.archive, ar.cutoff)
    samples = list(replay(a.itertuples(index=False, name=None), date(2020, 1, 1).toordinal()))
    by_year = defaultdict(list)
    for row in samples:
        by_year[date.fromordinal(row[0]).year].append(row)
    rep = {"scope": "2020+ offline settled archive, same matches per comparison",
           "cutoff_exclusive": ar.cutoff.isoformat(), "duplicate_fixture_rows_excluded": dup,
           "eligible_fixtures": len(samples),
           "market_note": "Archive Pinnacle price fields without verified quote observation time; no closing fields; no direct KG price.",
           "brier_convention": "sum across mutually exclusive outcomes", "promotion_allowed": False,
           "overall": compare(samples), "by_year": {year: compare(rows) for year, rows in by_year.items()}}
    text = json.dumps(rep, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if ar.out:
        ar.out.write_text(text, encoding="utf-8")
    print(json.dumps({k: v for k, v in rep.items() if k != "by_year"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
