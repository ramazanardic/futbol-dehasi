"""Engine audit: run the full forecast engine on archived matches with Pinnacle closing prices.

Each match gets the closing 1X2 and over/under 2.5 prices (as in live use) and goal rates implied by
them; the engine's markets are compared with what happened. Output: calibration per market, the
engine's 1X2 against the price it was given, and the full-time / half-time goal distributions.

    python scripts/motor_denetimi.py                 # all matches with closing prices
    python scripts/motor_denetimi.py --since 2023-07-01
    python scripts/motor_denetimi.py --goal-dispersion 0   # total-goal tail correction off
    python scripts/motor_denetimi.py --fiyat erken   # earlier Pinnacle price (PS*), closer to live timing

Live forecasts are made hours before kickoff, so the closing price is information they never see.
``--fiyat erken`` feeds the earlier Pinnacle snapshot instead (scored on the same matches) and writes
motor_denetimi_erken.json. Writes reports/research/motor_denetimi.json (see motor_denetimi.md).
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
import json
import os
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.models.market_ratings import implied_goal_rates  # noqa: E402
from quantfoot.predictor import MatchForecastInput, predict_match  # noqa: E402

OUT = ROOT / "reports" / "research" / "motor_denetimi.json"
PRICES = {  # (1X2, 2.5 alt/üst) sütunları
    "kapanis": (["PSCHome", "PSCDraw", "PSCAway"], ["PSCOver25", "PSCUnder25"]),
    "erken": (["PSHome", "PSDraw", "PSAway"], ["PSOver25", "PSUnder25"]),
}
X12, OU = PRICES["kapanis"]
_ROWS: pd.DataFrame | None = None
_EXTRA: dict = {}


def eligible(m: pd.DataFrame, since: str = "") -> pd.DataFrame:
    """Both Pinnacle snapshots present and valid, so closing and early runs score the same matches."""
    cols = [c for x12, ou in PRICES.values() for c in x12 + ou]
    d = m.dropna(subset=cols + ["FTHome", "FTAway"])
    return d[(d[cols] > 1.0).all(axis=1) & (d.MatchDate >= since)].sort_values("MatchDate").reset_index(drop=True)


def _fair(odds: np.ndarray) -> np.ndarray:
    p = 1.0 / odds
    return p / p.sum(axis=1, keepdims=True)


def _one(i: int) -> list[float]:
    r = _ROWS.iloc[i]
    res = predict_match(MatchForecastInput(home="H", away="A", home_xg=float(r.lh), away_xg=float(r.la),
                                           sharp_1x2_odds=tuple(r[X12]), sharp_ou25_odds=tuple(r[OU]), **_EXTRA))
    mk = res["markets"]
    ou = [mk["over_under"][k]["over"] for k in ("0.5", "1.5", "2.5", "3.5", "4.5", "5.5")]
    return [*(mk["1x2"][k] for k in ("home", "draw", "away")), *ou, mk["btts"]["yes"],
            mk["team_totals"]["home"]["0.5"]["over"], mk["team_totals"]["away"]["0.5"]["over"],
            mk["first_half"]["1x2"]["draw"]]


def _logloss(p: np.ndarray, y: np.ndarray) -> float:
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return float(-(y * np.log(p) + (1 - y) * np.log(1 - p)).mean())


def main() -> None:
    global _ROWS, _EXTRA, X12, OU
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--since", default="")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 2)
    ap.add_argument("--fiyat", choices=sorted(PRICES), default="kapanis",
                    help="motora verilen Pinnacle fiyatı; iki seçenek de aynı maçlarda (iki fiyatı da olan) puanlanır")
    ap.add_argument("--goal-dispersion", type=float, default=None,
                    help="MatchForecastInput.goal_dispersion (default: the engine's own value)")
    args = ap.parse_args()
    if args.goal_dispersion is not None:
        _EXTRA = {"goal_dispersion": args.goal_dispersion}
    m = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False)
    d = eligible(m, args.since)
    X12, OU = PRICES[args.fiyat]
    price, pou = _fair(d[X12].to_numpy(float)), _fair(d[OU].to_numpy(float))
    d["lh"], d["la"] = implied_goal_rates(price[:, 0], price[:, 2], pou[:, 0])
    _ROWS = d
    # Workers inherit _ROWS only under fork; ask for it explicitly (spawn/forkserver would see None).
    with ProcessPoolExecutor(args.workers, mp_context=mp.get_context("fork")) as ex:
        out = np.array(list(ex.map(_one, range(len(d)), chunksize=300)))

    hg, ag = d.FTHome.to_numpy(int), d.FTAway.to_numpy(int)
    tg = hg + ag
    y = np.select([hg > ag, hg == ag], [0, 1], 2)
    eng = out[:, :3]
    idx = np.arange(len(d))
    disp = _EXTRA.get("goal_dispersion", MatchForecastInput(home="H", away="A").goal_dispersion)
    result: dict = {"matches": len(d), "from": d.MatchDate.iloc[0], "to": d.MatchDate.iloc[-1], "goal_dispersion": disp,
                    "fiyat": args.fiyat}
    result["1x2"] = {
        "engine_logloss": round(float(-np.log(eng[idx, y]).mean()), 5),
        "price_proportional_devig_logloss": round(float(-np.log(price[idx, y]).mean()), 5),
        "engine_mean": eng.mean(0).round(4).tolist(), "price_proportional_mean": price.mean(0).round(4).tolist(),
        "actual": (np.bincount(y, minlength=3) / len(y)).round(4).tolist(),
    }
    binary = {f"over_{k}": (out[:, 3 + i], tg > i + 0.5) for i, k in enumerate(("0.5", "1.5", "2.5", "3.5", "4.5", "5.5"))}
    binary |= {"btts": (out[:, 9], (hg > 0) & (ag > 0)), "home_scores": (out[:, 10], hg > 0), "away_scores": (out[:, 11], ag > 0)}
    ht = d.HTHome.notna().to_numpy()
    binary["half_time_draw"] = (out[ht, 12], (d.HTHome[ht] == d.HTAway[ht]).to_numpy())
    result["markets"] = {k: {"predicted": round(float(p.mean()), 4), "actual": round(float(v.mean()), 4),
                             "logloss": round(_logloss(p, v.astype(float)), 5)} for k, (p, v) in binary.items()}
    gt = np.concatenate([np.ones((len(out), 1)), out[:, 3:9]], axis=1)
    pmf = -np.diff(np.concatenate([gt, np.zeros((len(out), 1))], axis=1), axis=1)
    result["total_goals_0_to_6plus"] = {"predicted": pmf.mean(0).round(4).tolist(),
                                       "actual": (np.bincount(np.minimum(tg, 6), minlength=7) / len(tg)).round(4).tolist()}
    out_path = OUT if args.fiyat == "kapanis" else OUT.with_name(f"motor_denetimi_{args.fiyat}.json")
    out_path.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
