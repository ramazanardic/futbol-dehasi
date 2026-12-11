#!/usr/bin/env python3
"""Oran kayması modeli: ölçüm (2019-22 eğitim, 2023+ test) ve canlı model dosyalarını yazma.

    python scripts/oran_kaymasi.py              # ölç + raporu yaz (reports/research/oran_kaymasi.json)
    python scripts/oran_kaymasi.py --kaydet     # tüm geçmişle eğitip data/calibration/oran_kaymasi/ yaz
    python scripts/oran_kaymasi.py --mac 2.10 3.40 3.60 --b365 2.05 3.30 3.50 --max 2.20 3.55 3.75 --elo 120

Sinyal: "erken al" = tahmini kayma eğitim döneminin üst çeyreği (oran düşecek), "bekle" = alt çeyrek.
Garanti değildir; ölçüt kapanış oranına göre kazançtır.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.markets import oran_kaymasi as ok  # noqa: E402

SPLIT = "2023-01-01"


def _ci(x: np.ndarray) -> list[float]:
    return [round(float(x.mean()), 4), round(float(1.96 * x.std() / np.sqrt(max(len(x), 1))), 4)]


def measure(df: pd.DataFrame, market: str) -> dict:
    spec = ok.MARKETS[market]
    model = ok.train(df, market, SPLIT)
    te = ok.usable(df[df.MatchDate >= SPLIT], market)
    X = ok.frame_features(te, market)
    y = ok.frame_target(te, market)
    pred = model.predict(X)
    early = te[spec["early"]].to_numpy(float)
    close = te[spec["close"]].to_numpy(float)
    best = te[spec["best"]].to_numpy(float)
    gain = np.log(early) - np.log(close)  # >0: erken Pinnacle oranı kapanıştan iyi
    p_close = ok._devig_power(close)
    p_early = ok._devig_power(early)
    out = {"n_test": int(len(te)), "sonuclar": {}}
    for j, lab in enumerate(spec["labels"]):
        yt, p = y[:, j], pred[:, j]
        okm = np.isfinite(yt)
        yt, p, g = yt[okm], p[okm], gain[okm, j]
        hi, lo = p >= model.cut_high[j], p <= model.cut_low[j]
        rule = np.where(hi, g, np.where(lo, 0.0, g))  # "bekle" → kapanışta al (kazanç 0); diğerleri erken
        # değer seçimleri (en yüksek oran ≥ adil×1,02): erken al sinyali olanlarla olmayanların CLV'si
        ev = best[okm, j] * p_early[okm, j] - 1
        clv = best[okm, j] * p_close[okm, j] - 1
        val = ev >= 0.02
        out["sonuclar"][lab] = {
            "r2": round(float(1 - ((yt - p) ** 2).sum() / ((yt - yt.mean()) ** 2).sum()), 4),
            "korelasyon": round(float(np.corrcoef(p, yt)[0, 1]), 3),
            "gercek_kayma_erken_al": _ci(yt[hi]), "gercek_kayma_bekle": _ci(yt[lo]), "gercek_kayma_hepsi": _ci(yt),
            "n_erken_al": int(hi.sum()), "n_bekle": int(lo.sum()),
            "log_oran_kazanci_hep_erken": _ci(g), "log_oran_kazanci_kural": _ci(rule),
            "deger_clv_erken_al": _ci(clv[val & hi]), "deger_clv_diger": _ci(clv[val & ~hi]),
            "n_deger_erken_al": int((val & hi).sum()), "n_deger_diger": int((val & ~hi).sum()),
        }
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kaydet", action="store_true")
    ap.add_argument("--mac", nargs=3, type=float, metavar=("EV", "BER", "DEP"), help="erken keskin MS oranı")
    ap.add_argument("--b365", nargs=3, type=float)
    ap.add_argument("--max", nargs=3, type=float, help="piyasanın en yüksek MS oranları (tüm bürolar)")
    ap.add_argument("--elo", type=float, help="ev − deplasman Elo")
    args = ap.parse_args(argv)

    if args.mac:
        model = ok.load("MS")
        books = {"B365": args.b365} if args.b365 else {}
        X = ok.live_features(args.mac, books, args.elo, None, dt.date.today().month, best=args.max)
        print(json.dumps(model.signals(X)[0], ensure_ascii=False, indent=1))
        return 0

    df = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"])
    df = df[df.MatchDate >= "2019-07-01"].copy()
    if args.kaydet:
        until = (pd.Timestamp.today() + pd.Timedelta(days=1)).strftime("%Y-%m-%d")
        for market in ok.MARKETS:
            ok.train(df, market, until).save()
        print(f"model yazıldı: {ok.MODEL_DIR}")
        return 0
    res = {m: measure(df, m) for m in ok.MARKETS}
    path = ROOT / "reports" / "research" / "oran_kaymasi.json"
    path.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
