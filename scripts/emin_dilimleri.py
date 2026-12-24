#!/usr/bin/env python3
"""Uygulamadaki "En emin" sıralamasının dayanağı: her maçın en emin tek tahmini geçmişte ne kadar tuttu.

Fiyatlı maçlarda (Kapanış Motoru) MS 1/X/2, 2.5 Alt/Üst ve KG Var/Yok içinden olasılığı en yüksek seçim alınır,
olasılık dilimine göre söylenen ve gerçekleşen oran yazılır. KG düzeltmesi her sezon yalnız önceki sezonlardan
uydurulur (canlı katsayı tüm sezonları gördüğü için burada kullanılmaz). Yaklaşık bir dakika sürer.

    python scripts/emin_dilimleri.py      # data/calibration/emin_dilimleri.json
"""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from quantfoot.evaluation.metrics import wilson_interval  # noqa: E402

OUT = ROOT / "data" / "calibration" / "emin_dilimleri.json"
ILK_SEZON = 2020
SINIRLAR = (0.5, 0.6, 0.7, 0.8, 1.0)
GUN_EN_AZ_MAC = 30  # "günün ilk 5'i" yalnız bu kadar maç olan günlerde anlamlı


def en_emin(ms: np.ndarray, ust25: np.ndarray, kg: np.ndarray, ev: np.ndarray, dep: np.ndarray
            ) -> tuple[np.ndarray, np.ndarray]:
    """Maç başına en yüksek olasılıklı seçimin olasılığı ve tutup tutmadığı (uygulama.js ``enEmin`` ile aynı kural)."""
    p = np.column_stack([ms, ust25, 1 - ust25, kg, 1 - kg])
    ust, var = ev + dep > 2, (ev > 0) & (dep > 0)
    y = np.column_stack([ev > dep, ev == dep, ev < dep, ust, ~ust, var, ~var])
    satir, i = np.arange(len(p)), p.argmax(axis=1)
    return p[satir, i], y[satir, i]


def ozet(p: np.ndarray, y: np.ndarray, gun: np.ndarray) -> dict:
    dilimler = []
    for alt, ust in zip(SINIRLAR, SINIRLAR[1:]):
        k = (p >= alt) & ((p < ust) | (ust == 1.0))
        n = int(k.sum())
        if n:
            dilimler.append({"alt": alt, "ust": ust, "n": n, "tahmin": round(float(p[k].mean()), 4),
                             "gercek": round(float(y[k].mean()), 4),
                             "aralik": [round(v, 4) for v in wilson_interval(int(y[k].sum()), n)]})
    d = pd.DataFrame({"gun": gun, "p": p, "y": y.astype(int)}).sort_values(["gun", "p"], ascending=[True, False],
                                                                       kind="stable")
    g = d.groupby("gun")
    ilk5 = d[(g.cumcount() < 5) & (g.p.transform("size") >= GUN_EN_AZ_MAC)].groupby("gun").y.sum()
    return {"mac": len(p), "donem": [str(min(gun)), str(max(gun))], "dilimler": dilimler,
            "gunun_ilk5": {"gun": len(ilk5), "ortalama_dogru": round(float(ilk5.mean()), 2),
                           "besi_birden": round(float((ilk5 == 5).mean()), 4)} if len(ilk5) else None}


def main() -> None:
    import pazar_karnesi as pk
    from quantfoot.models.kapanis_motoru import calibrate_btts, market_probabilities
    from yari_motoru_backtest import priced_grids

    d, tablo = priced_grids(pk.load_archive())
    m = market_probabilities(tablo)
    sezon, ev, dep = d.season.to_numpy(), d.FTHome.to_numpy(), d.FTAway.to_numpy()
    var = ((ev > 0) & (dep > 0)).astype(float)
    kg = np.full(len(d), np.nan)
    for s in range(ILK_SEZON, int(sezon.max()) + 1):
        kg[sezon == s] = calibrate_btts(m["KG Var"][sezon == s],
                                        pk.fit_btts_calibration(m["KG Var"][sezon < s], var[sezon < s]))
    k = sezon >= ILK_SEZON
    p, y = en_emin(np.column_stack([m["MS 1"], m["MS X"], m["MS 2"]])[k], m["2.5 Üst"][k], kg[k], ev[k], dep[k])
    veri = {"aciklama": "Fiyatlı maçlarda maç başına en emin tek tahminin geçmiş isabeti (scripts/emin_dilimleri.py). "
                        "Uygulama gösterim için okur; olasılığı değiştirmez.",
            "uretim": dt.date.today().isoformat(), "lig": int(d.Division[k].nunique()),
            **ozet(p, y, d.MatchDate.dt.strftime("%Y-%m-%d").to_numpy()[k])}
    OUT.write_text(json.dumps(veri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(veri, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
