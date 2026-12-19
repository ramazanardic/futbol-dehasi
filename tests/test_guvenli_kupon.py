
import numpy as np
import pandas as pd

import guvenli_kupon as gk


def test_tumleyen_pazarlar_ve_ad_eslemesi():
    names = list(gk.DOGRUDAN) + ["İY/MS 1/1", "Gol aralığı 2-3", "MS 1 + KG Var"]
    P = np.full((2, len(names)), 0.3)
    Y = np.zeros((2, len(names)))
    col = {n: i for i, n in enumerate(names)}
    P[0, col["MS 2"]], Y[0, col["MS 2"]] = 0.2, 1.0
    labs, cp, cy = gk.adaylar(P, Y, names)
    i = labs.index("ÇŞ 1X")
    assert np.isclose(cp[0, i], 0.8) and cy[0, i] == 0.0
    assert "2-3 Gol" in labs and "İY/MS 1/1" in labs and "MS 1 + KG Var" in labs
    assert len(labs) == len(set(labs))


def _d():
    return pd.DataFrame({
        "id": ["a", "a", "b", "b", "c", "d"],
        "gun": ["1", "1", "1", "1", "1", "2"],
        "pazar": ["X", "Y", "X", "Y", "X", "X"],
        "p": [0.95, 0.80, 0.85, 0.70, 0.60, 0.90],
        "oran": [1.01, 1.08, 1.06, 1.20, 1.50, 1.07],
        "y": [1, 1, 0, 1, 1, 1],
    })


def test_mac_basina_tek_secim_ve_taban():
    best = gk.mac_basi_en_iyi(_d(), 1.05)
    assert sorted(best.id) == ["a", "b", "c", "d"]
    assert best.set_index("id").loc["a", "pazar"] == "Y"  # 1,01 oranlı %95 Nesine'de yok
    best2 = gk.mac_basi_en_iyi(_d(), 1.15)
    assert best2.set_index("id").loc["b", "pazar"] == "Y"


def test_gunun_ilkleri_ve_kupon():
    best = gk.mac_basi_en_iyi(_d(), 1.05)
    t = gk.gunun_ilkleri(best, 2)
    assert list(t[t.gun == "1"].id) == ["b", "a"]
    r = gk.kupon_ozeti(best, 2)
    # 1. gün: b (tutmadı) + a; 2. günde tek maç olduğundan kupon sayılmaz
    assert r["kupon_gun"] == 1 and r["kupon_tuttu"] == 0 and r["kupon_getiri"] == -1.0
    assert r["secim"] == 3


def test_wilson():
    assert all(np.isnan(gk.wilson(0, 0)))
    lo, hi = gk.wilson(80, 100)
    assert lo < 0.8 < hi


def test_dilim_tablosu():
    d = pd.DataFrame({"p": np.r_[np.full(50, 0.72), np.full(50, 0.83)], "y": np.r_[np.ones(36), np.zeros(14), np.ones(50)]})
    rows = gk.dilim_tablosu(d)
    assert [r["alt"] for r in rows] == [0.70, 0.80]
    assert rows[0]["gercek"] == 0.72 and rows[1]["n"] == 50


def test_nesine_egrisi_tahmini_oran_azalan():
    o = gk.tahmini_oran(np.array([0.6, 0.7, 0.8, 0.85]), {"a": 0.467, "b": 1.517})
    assert np.all(np.diff(o) < 0) and 1.0 < o[-1] < 1.07
