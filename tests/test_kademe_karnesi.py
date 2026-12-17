import numpy as np

import kademe_karnesi as kk


def test_dilimler_en_emin_maclardan_baslar():
    p = np.linspace(0.01, 0.99, 1000)
    y = (p > 0.5).astype(float)
    rows = kk.tier_rows(p, y, odds={"o": np.full(1000, 2.0)}, rival=-p)
    ilk10 = rows[2]
    assert ilk10["dilim"] == 0.10 and ilk10["n"] == 100
    assert ilk10["esik"] > 0.89 and ilk10["gercek"] == 1.0
    assert ilk10["getiri_o"]["roi"] == 1.0  # hepsi tuttu, oran 2,0
    assert ilk10["rakip_gercek"] == 0.0  # ters sıralama en düşükleri seçer
    lo, hi = ilk10["aralik"]
    assert lo < 1.0 <= hi + 1e-9


def test_esikler_ve_tumleyen_pazar():
    p = np.arange(1, 101) / 100
    e = kk.thresholds(p)
    assert e[0.10] == 0.91 and e[0.40] == 0.61
    P = np.array([[0.3], [0.7]])
    Y = np.array([[1.0], [0.0]])
    q, y = kk.market_column(P, Y, ["KG Var"], "KG Yok")
    assert np.allclose(q, [0.7, 0.3]) and np.allclose(y, [0.0, 1.0])


def test_wilson_bos_ve_tam():
    assert all(np.isnan(kk.wilson(0, 0)))
    lo, hi = kk.wilson(50, 100)
    assert 0.40 < lo < 0.5 < hi < 0.60
