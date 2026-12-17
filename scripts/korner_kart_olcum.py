#!/usr/bin/env python3
"""Piyasa bilgili korner/kart modeli: ölçüm, canlı model dosyaları ve tek maç.

    python scripts/korner_kart_olcum.py             # 2023-07+ test log-loss ve kalibrasyon -> reports/research/korner_kart.json
    python scripts/korner_kart_olcum.py --kaydet    # tüm geçmişle eğit, data/calibration/korner_kart/ yaz
    python scripts/korner_kart_olcum.py --mac "Arsenal" "Chelsea" E0 --x12 1.80 3.90 4.60 --ou25 1.75 2.15

Mevcut takım rating'i (corners_cards.CornerCardRatings) ile karşılaştırma: scripts/evaluate_corner_card_models.py.
Korner/kart oranı arşivde olmadığı için kâr ölçülmez; çıktılar "Model tahmini"dir.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.markets import korner_kart_piyasa as kk  # noqa: E402

TEST_FROM, VALID_FROM = "2023-07-01", "2022-07-01"
LINES = {"Korner 8.5 Üst": lambda d: d.hc + d.ac > 8.5, "Korner 9.5 Üst": lambda d: d.hc + d.ac > 9.5,
         "Korner 10.5 Üst": lambda d: d.hc + d.ac > 10.5, "Ev Korner 4.5 Üst": lambda d: d.hc > 4.5,
         "Dep Korner 4.5 Üst": lambda d: d.ac > 4.5, "Korner 1": lambda d: d.hc > d.ac,
         "Korner X": lambda d: d.hc == d.ac, "Korner 2": lambda d: d.hc < d.ac,
         "Kart 3.5 Üst": lambda d: d.hk + d.ak > 3.5, "Kart 4.5 Üst": lambda d: d.hk + d.ak > 4.5,
         "Ev Kart 1.5 Üst": lambda d: d.hk > 1.5}


def _ll(p: np.ndarray, y: np.ndarray) -> float:
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return float(-np.mean(np.where(y, np.log(p), np.log(1 - p))))


def _load() -> pd.DataFrame:
    df = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"])
    return kk.prepare(df[df.MatchDate >= "2018-07-01"].dropna(subset=["FTHome"]))


def league_baseline(train: pd.DataFrame, test: pd.DataFrame, outcome) -> np.ndarray:
    """Use frozen training outcomes for both league and unseen-league rates."""
    if train.empty:
        raise ValueError("Lig tabanı için geçmiş eğitim verisi yok.")
    y = outcome(train)
    rates = y.groupby(train.Division).mean()
    return test.Division.map(rates).fillna(float(y.mean())).to_numpy()


def measure(d: pd.DataFrame) -> dict:
    # her sezon başında o güne kadarki veriyle yeniden eğit (canlı kullanım gibi)
    starts = ["2023-07-01", "2024-07-01", "2025-07-01", "2099-01-01"]
    parts, ratios = [], []
    for a, b in zip(starts, starts[1:]):
        model = kk.train(d, a, str((pd.Timestamp(a) - pd.DateOffset(years=1)).date()))
        part = d[(d.MatchDate >= a) & (d.MatchDate < b)]
        if len(part):
            parts.append(model.line_probs(part))
            ratios.append([model.corner_ratio, model.total_corner_ratio])
    te = d[d.MatchDate >= TEST_FROM]
    probs = pd.concat(parts).loc[te.index]
    train = d[d.MatchDate < TEST_FROM]
    out = {"n_test": int(len(te)), "yayilim_sezonlar": ratios,
           "log_loss": {}, "kalibrasyon": {}}
    for name, f in LINES.items():
        y = f(te).to_numpy()
        p = probs[name].to_numpy()
        base = league_baseline(train, te, f)
        out["log_loss"][name] = {"model": round(_ll(p, y), 5), "lig_orani": round(_ll(base, y), 5)}
        bins = pd.qcut(p, 5, duplicates="drop")
        cal = pd.DataFrame({"p": p, "y": y}).groupby(bins, observed=True).agg(tahmin=("p", "mean"), gercek=("y", "mean"),
                                                                              n=("y", "size"))
        out["kalibrasyon"][name] = [[round(r.tahmin, 3), round(r.gercek, 3), int(r.n)] for r in cal.itertuples()]
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kaydet", action="store_true")
    ap.add_argument("--mac", nargs=3, metavar=("EV", "DEP", "LIG"))
    ap.add_argument("--x12", nargs=3, type=float)
    ap.add_argument("--ou25", nargs=2, type=float, metavar=("UST", "ALT"))
    args = ap.parse_args(argv)

    d = _load()
    if args.mac:
        if not args.x12:
            ap.error("--mac için --x12 gerekli")
        model = kk.load()
        row = kk.live_row(kk.team_state(d), args.mac[0], args.mac[1], args.mac[2], args.x12, args.ou25)
        res = model.line_probs(row).iloc[0]
        for k, v in res.items():
            print(f"{k}: {v:.3f}" if "Beklenen" not in k else f"{k}: {v:.2f}")
        print("Model tahmini (korner/kart için piyasa doğrulaması yok); garanti değildir.")
        return 0
    if args.kaydet:
        until = (pd.Timestamp.today() + pd.Timedelta(days=1)).strftime("%Y-%m-%d")
        valid = (pd.Timestamp.today() - pd.DateOffset(years=1)).strftime("%Y-%m-%d")
        kk.train(d, until, valid).save()
        print(f"model yazıldı: {kk.MODEL_DIR}")
        return 0
    res = measure(d)
    path = ROOT / "reports" / "research" / "korner_kart.json"
    path.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res["log_loss"], ensure_ascii=False, indent=1), res["yayilim_sezonlar"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
