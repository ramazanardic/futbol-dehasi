import datetime as dt
import json

import numpy as np
import pandas as pd

import guvenli_kupon as gk
from quantfoot.evaluation.ileri_kayit import Ledger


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


def test_dilim_ve_gecmis_isabet():
    d = pd.DataFrame({"p": np.r_[np.full(50, 0.72), np.full(50, 0.83)], "y": np.r_[np.ones(36), np.zeros(14), np.ones(50)]})
    rows = gk.dilim_tablosu(d)
    assert [r["alt"] for r in rows] == [0.70, 0.80]
    assert gk.gecmis_isabet(0.71, rows)["gercek"] == 0.72
    assert gk.gecmis_isabet(0.84, rows)["n"] == 50
    assert gk.gecmis_isabet(0.55, rows) is None


def test_nesine_egrisi_tahmini_oran_azalan():
    o = gk.tahmini_oran(np.array([0.6, 0.7, 0.8, 0.85]), {"a": 0.467, "b": 1.517})
    assert np.all(np.diff(o) < 0) and 1.0 < o[-1] < 1.07


def _yaz(root, kind, rows):
    p = root / "2026-12" / f"{kind}.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


def test_gunluk_liste_kadin_futbolu_ve_baslamis_mac_disarida(tmp_path):
    simdi = dt.datetime(2026, 12, 18, 8, tzinfo=dt.timezone.utc)
    ko = "2026-12-18T15:00:00+00:00"

    def nes(mid, kayit, p, oran, k=ko):
        return {"id": mid, "kayit_utc": kayit, "kickoff_utc": k, "motor_p": {"MS 1": p, "KG Var": 0.5},
                "oranlar": {"MS 1": oran, "KG Var": 1.9}}

    _yaz(tmp_path, "tahminler", [
        {"id": "202612181500-a-b", "home": "A", "away": "B", "lig": "TUR"},
        {"id": "202612181500-c-d", "home": "C Kadın", "away": "D Kadın", "lig": "TUR"},
        {"id": "202612180700-e-f", "home": "E", "away": "F", "lig": "TUR"},
    ])
    _yaz(tmp_path, "nesine", [
        nes("202612181500-a-b", "2026-12-18T06:00:00+00:00", 0.70, 1.15),
        nes("202612181500-a-b", "2026-12-18T07:30:00+00:00", 0.75, 1.10),  # en son kayıt kullanılır
        nes("202612181500-c-d", "2026-12-18T07:30:00+00:00", 0.82, 1.06),
        nes("202612180700-e-f", "2026-12-18T06:00:00+00:00", 0.80, 1.07, k="2026-12-18T07:00:00+00:00"),
    ])
    d = gk.bekleyen_secimler(simdi, ledger=Ledger(tmp_path))
    assert set(d.id) == {"202612181500-a-b"}
    liste = gk.gunluk_liste(d, [{"alt": 0.7, "ust": 0.75, "n": 10, "gercek": 0.7},
                                {"alt": 0.75, "ust": 0.8, "n": 10, "gercek": 0.77}])
    assert len(liste) == 1 and liste[0]["pazar"] == "MS 1" and liste[0]["oran"] == 1.10
    assert liste[0]["gecmis_dilim"]["gercek"] == 0.77
    md = gk.gunluk_md(liste, simdi, 1.05)
    assert "A - B" in md and "Kadın" not in md
    assert "Şu an listelenecek maç yok" in gk.gunluk_md([], simdi, 1.05)
