#!/usr/bin/env python3
"""Nesine–Pinnacle değer mantığının geçmiş ölçümü (vekil veriyle).

Geçmiş Nesine oranı yok; aynı mantık football-data.co.uk arşivinde ölçülür:
  * adil olasılık: Pinnacle ön kapanış fiyatı (PS*), power devig
  * yumuşak oran: Bet365 (Nesine'ye en yakın tek büro, ~%6 marj) ve piyasa en yüksek oranı (üst sınır)
  * seçim: oran × adil P − 1 ≥ eşik, oran ≥ MIN_ODDS; sonuç: düz getiri, isabet ve Pinnacle kapanışına göre CLV.
Dönemler sabit: 2019-07..2022 (eşik seçimi) ve 2023+ (test). Rapor: reports/research/nesine_deger.{md,json}.
"""

from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.models.kapanis_motoru import MIN_ODDS, devig_power_batch  # noqa: E402

THRESHOLDS = (0.0, 0.02, 0.04, 0.06)
MARKETS = {
    "MS": (["PSHome", "PSDraw", "PSAway"], ["PSCHome", "PSCDraw", "PSCAway"],
           {"Bet365": ["OddHome", "OddDraw", "OddAway"], "En yüksek": ["MaxHome", "MaxDraw", "MaxAway"]}),
    "2,5 Alt/Üst": (["PSOver25", "PSUnder25"], ["PSCOver25", "PSCUnder25"],
                    {"Bet365": ["Over25", "Under25"], "En yüksek": ["MaxOver25", "MaxUnder25"]}),
}


def outcome(d: pd.DataFrame, market: str) -> np.ndarray:
    if market == "MS":
        return np.select([d.FTHome > d.FTAway, d.FTHome == d.FTAway], [0, 1], 2)
    return np.where(d.FTHome + d.FTAway > 2.5, 0, 1)


def evaluate(d: pd.DataFrame, market: str, soft_cols: list[str], ps_cols: list[str], psc_cols: list[str],
             thr: float) -> dict:
    y = outcome(d, market)
    ps = devig_power_batch(d[ps_cols].to_numpy(float))
    psc = devig_power_batch(d[psc_cols].to_numpy(float))
    o = d[soft_cols].to_numpy(float)
    ev = o * ps - 1
    idx = np.argwhere((ev >= thr) & (ev < 0.5) & (o >= MIN_ODDS))
    n = len(idx)
    if n == 0:
        return {"n": 0}
    win = y[idx[:, 0]] == idx[:, 1]
    oo = o[idx[:, 0], idx[:, 1]]
    prof = np.where(win, oo - 1, -1.0)
    clv = oo * psc[idx[:, 0], idx[:, 1]] - 1
    return {"n": int(n), "mac_payi": round(n / len(d), 5), "roi": round(float(prof.mean()), 4),
            "roi_95": round(float(1.96 * prof.std() / np.sqrt(n)), 4), "clv": round(float(clv.mean()), 4),
            "clv_95": round(float(1.96 * clv.std() / np.sqrt(n)), 4), "isabet": round(float(win.mean()), 3),
            "ort_oran": round(float(oo.mean()), 2),
            "soft_marj": round(float(np.nanmedian((1 / o).sum(1) - 1)), 4)}


def main() -> int:
    d = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"])
    d = d[d.MatchDate >= "2019-07-01"].dropna(subset=["FTHome", "FTAway"])
    out: dict = {}
    for market, (ps_cols, psc_cols, softs) in MARKETS.items():
        for book, soft_cols in softs.items():
            sub = d.dropna(subset=ps_cols + psc_cols + soft_cols)
            for period, mask in (("2019-22", sub.MatchDate < "2023-01-01"), ("2023+", sub.MatchDate >= "2023-01-01")):
                for thr in THRESHOLDS:
                    res = evaluate(sub[mask], market, soft_cols, ps_cols, psc_cols, thr)
                    out.setdefault(market, {}).setdefault(book, {}).setdefault(period, {})[f"{thr:.2f}"] = res
                    print(market, book, period, thr, res)
    path = ROOT / "reports" / "research" / "nesine_deger.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"yazıldı: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
