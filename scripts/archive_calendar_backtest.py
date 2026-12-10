"""Offline, paired 1X2 replay before/after the archive-calendar repair.

Start with the same matches and odds in both arms. Use repaired dates for the
holdout boundary and as the availability clock in both arms. Change only the
calendar that selects/orders past matches for rolling form. Run without writing
or promoting production model artifacts.
"""
from __future__ import annotations

import argparse
from bisect import bisect_left, insort
from collections import defaultdict
import csv
from datetime import date
import gzip
import hashlib
from itertools import groupby
import json
from pathlib import Path
import sys
import math

import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.models.sklearn_compat import logistic_regression  # noqa: E402
from quantfoot.data.archive_team_aliases import archive_team_identity
from global_arsiv_tarih_onar import LEAGUES

DIVISIONS = frozenset(LEAGUES) | {"USA"}
LOCKED_FIELDS = ("Division", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "FTResult",
                 "OddHome", "OddDraw", "OddAway")
TRAIN_START = date(2018, 1, 1).toordinal()


def _stable_digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def _consecutive(path: Path):
    opener = gzip.open if path.suffix == ".gz" else open
    return opener(path, "rt", encoding="utf-8-sig", newline="")


def read_paired(before: Path, after: Path):
    """The repair preserved physical positions, including holes for quarantined duplicates."""
    matches, quarantine = [], 0
    with _consecutive(before) as fr, _consecutive(after) as to:
        names = next(csv.reader([next(fr)]))
        if names != next(csv.reader([next(to)])):
            raise ValueError("archive headers differ")
        indexes = {k: names.index(k) for k in (*LOCKED_FIELDS, "MatchDate")}
        for number, (raw_old, raw_new) in enumerate(zip(fr, to, strict=True), 2):
            code = raw_old.split(",", 1)[0]
            if code not in DIVISIONS:
                continue
            if not raw_new.strip():
                quarantine += 1
                continue
            old = next(csv.reader([raw_old], strict=True))
            new = next(csv.reader([raw_new], strict=True))
            if any(old[indexes[k]] != new[indexes[k]] for k in LOCKED_FIELDS):
                raise ValueError(f"pair identity, result, or odds changed at physical line {number}")
            try:
                h, a = (float(new[indexes[k]]) for k in ("FTHome", "FTAway"))
                if not all(math.isfinite(x) and x.is_integer() and x >= 0 for x in (h, a)):
                    continue
                y = 0 if h > a else 1 if h == a else 2
                ft = new[indexes["FTResult"]]
                if ft and ft != "HDA"[y]:
                    continue
                true_date = date.fromisoformat(new[indexes["MatchDate"]]).toordinal()
                old_date = date.fromisoformat(old[indexes["MatchDate"]]).toordinal()
            except ValueError:
                continue
            teams = tuple(archive_team_identity(code, new[indexes[k]]) for k in ("HomeTeam", "AwayTeam"))
            if not all(teams) or teams[0] == teams[1]:
                continue
            try:
                odds = tuple(float(new[indexes[k]]) for k in ("OddHome", "OddDraw", "OddAway"))
                if not all(math.isfinite(x) and x > 1.0 for x in odds):
                    odds = None
            except ValueError:
                odds = None
            matches.append((true_date, number, old_date, code, teams, int(h), int(a), y, odds))
    return sorted(matches), quarantine


def _form(history, actual_day):
    stop = bisect_left(history, (actual_day,))
    known = history[max(0, stop - 5):stop]
    n = len(known)
    # Shrink the first few appearances toward a neutral 1.3 pts, 1.3 goals.
    def means(samples):
        return tuple((sum(x[i] for x in samples) + 2.6) / (len(samples) + 2) for i in (2, 3, 4))
    return (*means(known), means(known[-3:])[0], float(n))


def replay(matches):
    answer = []
    old_history, new_history = defaultdict(list), defaultdict(list)
    for day, stream in groupby(matches, key=lambda x: x[0]):
        block = list(stream)
        for _, number, old_day, code, (home, away), h, a, outcome, odds in block:
            if day < TRAIN_START or odds is None:
                continue
            both = [
                tuple(x - y for x, y in zip(_form(hhm[code, home], day), _form(hhm[code, away], day)))
                for hhm in (old_history, new_history)
            ]
            market = 1 / np.asarray(odds)
            market /= market.sum()
            answer.append((day, number, old_day != day, code, outcome, both[0], both[1], market))
        # Release results only after the entire common calendar day closes.
        for _, number, old_day, code, (home, away), h, a, _, _ in block:
            hp, ap = (3, 0) if h > a else (1, 1) if h == a else (0, 3)
            for history, observed_day in ((old_history, old_day), (new_history, day)):
                insort(history[code, home], (observed_day, number, hp, h, a))
                insort(history[code, away], (observed_day, number, ap, a, h))
    return answer


def _learn(train_x, target, test_x):
    predictor = make_pipeline(StandardScaler(), logistic_regression(C=1.0, max_iter=600))
    predictor.fit(train_x, target)
    assert np.array_equal(predictor[-1].classes_, np.array([0, 1, 2]))
    return predictor.predict_proba(test_x)


def _losses(probs, ys):
    oh = np.eye(3)[ys]
    return np.column_stack(((probs.argmax(axis=1) == ys).astype(float),
                            ((probs - oh) ** 2).sum(axis=1),
                            -np.log(probs[np.arange(len(ys)), ys].clip(1e-15, 1))))


def _metrics(l):
    accuracy, brier, logloss = l.mean(axis=0)
    return dict(accuracy=round(float(accuracy), 7), brier=round(float(brier), 7), log_loss=round(float(logloss), 7))


def _paired_weeks(loss, days):
    groups = (days - 1) // 7  # dates 0001-01-01 starts Monday
    _, inv = np.unique(groups, return_inverse=True)
    counts = np.bincount(inv)
    sums = np.column_stack([np.bincount(inv, weights=loss[:, j]) for j in range(loss.shape[1])])
    rng = np.random.default_rng(82)
    draw = rng.integers(len(counts), size=(2000, len(counts)))
    weighted = sums[draw].sum(axis=1) / counts[draw].sum(axis=1)[:, None]
    ci = np.quantile(weighted, [0.025, .975], axis=0)
    return {key: list(map(float, ci[:, j])) for j, key in enumerate(("accuracy", "brier", "log_loss"))}


def measure(records):
    days, nums, fixed, codes, ys, old, new, market = map(np.array, zip(*records))
    days, ys = days.astype(int), ys.astype(int)
    mkt_log = np.log(market[:, :2] / market[:, 2:])
    mats = {"form_old": old, "form_new": new, "market_form_old": np.c_[mkt_log, old],
            "market_form_new": np.c_[mkt_log, new]}
    out, all_days, fixed_masks = defaultdict(list), [], []
    years = {}
    for year in range(2022, 2027):
        start, stop = (date(y, 1, 1).toordinal() for y in (year, year+1))
        train, test = days < start, (days >= start) & (days < stop)
        if not train.any() or not test.any():
            continue
        predicted = {k: _learn(x[train], ys[train], x[test]) for k, x in mats.items()}
        predicted["market"] = market[test]
        loss = {k: _losses(p, ys[test]) for k, p in predicted.items()}
        for k, values in loss.items():
            out[k].append(values)
        years[str(year)] = {"train": int(train.sum()), "test": int(test.sum()), "repaired_dates_in_test": int(fixed[test].sum()),
                            "first": date.fromordinal(int(days[test].min())).isoformat(),
                            "last": date.fromordinal(int(days[test].max())).isoformat(),
                            "metrics": {k: _metrics(values) for k, values in loss.items()}}
        all_days.extend(days[test])
        fixed_masks.extend(fixed[test])
    all_days = np.array(all_days)
    fixed_masks = np.array(fixed_masks)
    loss_all = {k: np.vstack(values) for k, values in out.items()}

    def compare(mask):
        paths = {k: l[mask] for k, l in loss_all.items()}
        if not mask.any():
            return {"n": 0}
        pairs = {arm: paths[f"{arm}new"] - paths[f"{arm}old"] for arm in ("form_", "market_form_")}
        return {"n": int(mask.sum()), "metrics": {k: _metrics(l) for k, l in paths.items()},
                "delta_new_minus_old": {k.rstrip("_"): _metrics(d) for k, d in pairs.items()},
                "paired_calendar_week_bootstrap_95": {k.rstrip("_"): _paired_weeks(d, all_days[mask]) for k, d in pairs.items()}}

    return {"seasons": years, "pooled": compare(np.ones(len(all_days), dtype=bool)),
            "date_repaired_only": compare(fixed_masks)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--before", type=Path, required=True)
    p.add_argument("--after", type=Path, default=ROOT / "data/matches.csv")
    p.add_argument("--out", type=Path)
    a = p.parse_args()
    if a.out and a.out.resolve() in {a.before.resolve(), a.after.resolve()}:
        p.error('report path cannot overwrite an input')
    matches, quarantined = read_paired(a.before, a.after)
    report = {"before_sha256": _stable_digest(a.before), "after_sha256": _stable_digest(a.after),
              "feeds": sorted(DIVISIONS), "common_result_matches": len(matches), "excluded_duplicate_rows": quarantined,
              **measure(replay(matches))}
    payload = json.dumps(report, ensure_ascii=False, indent=2)
    if a.out:
        a.out.write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)


if __name__ == "__main__":
    main()
