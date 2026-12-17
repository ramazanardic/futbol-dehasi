"""Hava/hakem ölçüm betiği: hakem ve takım kart ortalamaları yalnız önceki günlerden gelir."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def _mod():
    spec = importlib.util.spec_from_file_location("hava_hakem_olcum", ROOT / "scripts" / "hava_hakem_olcum.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _maclar(n_gun: int = 40) -> pd.DataFrame:
    rows = []
    takimlar = [f"T{i}" for i in range(8)]
    for g in range(n_gun):
        t = pd.Timestamp("2023-08-01") + pd.Timedelta(days=g)
        for i in range(0, 8, 2):
            rows.append({"t": t, "Division": "E0", "HomeTeam": takimlar[(i + g) % 8], "AwayTeam": takimlar[(i + g + 1) % 8],
                         "HY": 2.0, "AY": 2.0, "Referee": "Sert" if i == 0 else "Yumusak"})
    d = pd.DataFrame(rows)
    d.loc[d.Referee == "Sert", ["HY", "AY"]] = 4.0
    return d


def test_hakem_ozelligi_ayni_gunun_ve_sonrasinin_kartlarini_gormez():
    m = _mod()
    d = _maclar()
    oz = m.zaman_ici_ozellik(d)
    ilk_gun = d.t == d.t.min()
    assert oz.loc[ilk_gun, "hakem_n"].eq(0).all()
    # Son günün kartlarını değiştirmek o günün özelliklerini değiştirmez.
    d2 = d.copy()
    son = d2.t == d2.t.max()
    d2.loc[son, ["HY", "AY"]] = 50.0
    oz2 = m.zaman_ici_ozellik(d2)
    pd.testing.assert_frame_equal(oz[son], oz2[son])


def test_sert_hakemin_ortalamasi_lig_ortalamasinin_ustunde_ve_buzulmus():
    m = _mod()
    d = _maclar()
    oz = m.zaman_ici_ozellik(d)
    son = d.t == d.t.max()
    sert = oz[son & (d.Referee == "Sert")].iloc[0]
    yumusak = oz[son & (d.Referee == "Yumusak")].iloc[0]
    assert sert.hakem_ort > sert.lig_ort > yumusak.hakem_ort
    assert sert.hakem_ort < 8.0  # 8 maçlık önsel lig ortalamasına doğru çeker
    assert np.isfinite(sert.ev_al)


def test_walk_forward_test_sezonunu_egitime_almaz():
    m = _mod()
    sezon = np.repeat([2020, 2021, 2022], 600)
    X = np.zeros((len(sezon), 1))
    y = np.r_[np.full(600, 1.0), np.full(600, 1.0), np.full(600, 9.0)]
    p = m.walk_forward(sezon, X, y, m._poisson_fit, m._poisson_pred, 2022)
    assert np.allclose(p[sezon == 2022], 1.0, atol=0.05)  # 2022'nin 9'ları tahmine sızmaz
    assert np.isnan(p[sezon < 2022]).all()
