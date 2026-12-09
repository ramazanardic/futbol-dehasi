"""Standalone CLI for chronological walk-forward comparison of QuantFoot Pro models.

Compares Hybrid Goals+xG Dixon-Coles, Diagonal-Inflated Bivariate Poisson,
Home/Away Pi-Ratings, and the Logarithmic Opinion Pool Ensemble using RPS,
Log-Loss, Brier Score, ECE, and 1X2 hit rate.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation.walk_forward import walk_forward_benchmark  # noqa: E402
from quantfoot.models.xg_dixon_coles import MatchObservation  # noqa: E402


def _opt_xg(raw: object) -> float | None:
    if raw in (None, ""):
        return None
    try:
        val = float(raw)
    except (TypeError, ValueError):
        return None
    return val if math.isfinite(val) and val >= 0.0 else None


def _load_csv(path: Path, limit: int | None = None) -> list[MatchObservation]:
    rows: list[MatchObservation] = []
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for r in reader:
            try:
                d = dt.date.fromisoformat(str(r.get("date") or r.get("Date") or "")[:10])
                home = str(r.get("home") or r.get("HomeTeam") or "").strip()
                away = str(r.get("away") or r.get("AwayTeam") or "").strip()
                hg = float(r.get("home_goals") if r.get("home_goals") not in (None, "") else r["FTHG"])
                ag = float(r.get("away_goals") if r.get("away_goals") not in (None, "") else r["FTAG"])
            except (KeyError, TypeError, ValueError):
                continue
            if not home or not away or not (math.isfinite(hg) and math.isfinite(ag)):
                continue
            h_xg = _opt_xg(r.get("home_xg"))
            a_xg = _opt_xg(r.get("away_xg"))
            rows.append(MatchObservation(home=home, away=away, home_goals=hg, away_goals=ag, date=d, home_xg=h_xg, away_xg=a_xg))
    rows.sort(key=lambda m: m.date)
    return rows[-limit:] if limit and len(rows) > limit else rows


def _demo_season() -> list[MatchObservation]:
    base = dt.date(2026, 8, 15)
    teams = ["Arsenal", "ManCity", "Liverpool", "Chelsea", "Newcastle", "Everton"]
    strength = {"Arsenal": 2.1, "ManCity": 2.0, "Liverpool": 1.85, "Chelsea": 1.5, "Newcastle": 1.35, "Everton": 0.95}
    rows: list[MatchObservation] = []
    day = 0
    for rnd in range(2):
        for i, h in enumerate(teams):
            for j, a in enumerate(teams):
                if i == j:
                    continue
                lh = max(0.35, strength[h] + 0.30 - 0.32 * strength[a])
                la = max(0.30, strength[a] - 0.32 * strength[h] + 0.24)
                hg = max(0, int(round(lh + (0.35 if (i + j + rnd) % 3 == 0 else -0.15))))
                ag = max(0, int(round(la + (0.25 if (i * 2 + j) % 4 == 0 else -0.10))))
                rows.append(MatchObservation(home=h, away=a, home_goals=hg, away_goals=ag, date=base + dt.timedelta(days=day), home_xg=round(lh, 2), away_xg=round(la, 2)))
                day += 2
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Walk-forward football forecasting model benchmark.")
    parser.add_argument("--csv", type=Path, default=None, help="CSV with date,home,away,home_goals,away_goals[,home_xg,away_xg]")
    parser.add_argument("--min-train", type=int, default=24, help="Minimum initial training matches")
    parser.add_argument("--refit-every", type=int, default=12, help="Refit cadence in matches")
    parser.add_argument("--limit", type=int, default=None, help="Use only the last N matches from CSV")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args(argv)

    matches = _load_csv(args.csv, limit=args.limit) if args.csv else _demo_season()
    report = walk_forward_benchmark(matches, min_train=args.min_train, refit_every=args.refit_every)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False))
        return 0

    print(f"Walk-Forward Benchmark ({report['evaluated_matches']} maç, min_train={report['min_train']})")
    print(f"En iyi model (RPS): {report['best_model_by_rps']}\n")
    print(f"{'Model':<22} {'RPS':>8} {'LogLoss':>9} {'Brier':>8} {'ECE':>8} {'İsabet':>8}")
    print("-" * 68)
    for name, m in report["models"].items():
        print(f"{name:<22} {m['rps']:>8.5f} {m['log_loss']:>9.5f} {m['brier']:>8.5f} {m['ece']:>8.5f} {m['accuracy']*100:>7.1f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
