"""Uygulamadaki "En emin" sıralamasının ölçümü: seçim kuralı, dilim özeti ve uygulamaya giden dosya."""

from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import emin_dilimleri as ed  # noqa: E402
from quantfoot.uygulama import motor  # noqa: E402


def test_en_emin_en_yuksek_olasiligi_ve_sonucunu_alir():
    ms = np.array([[.70, .20, .10], [.40, .30, .30], [.40, .30, .30], [.10, .20, .70]])
    ust, kg = np.array([.55, .35, .50, .50]), np.array([.50, .45, .72, .50])
    p, y = ed.en_emin(ms, ust, kg, np.array([2, 1, 1, 1]), np.array([0, 1, 1, 0]))
    assert np.allclose(p, [.70, .65, .72, .70])  # MS 1, 2.5 Alt, KG Var, MS 2
    assert y.tolist() == [True, True, True, False]


def test_ozet_dilim_sinirlari_ve_gunun_ilk5i():
    p = np.r_[np.full(5, .80), np.full(25, .60)]
    y = np.r_[np.ones(4, bool), np.zeros(26, bool)]
    o = ed.ozet(p, y, np.repeat("2026-01-01", 30))
    assert [(d["alt"], d["ust"], d["n"], d["gercek"]) for d in o["dilimler"]] == [(.6, .7, 25, 0.0), (.8, 1.0, 5, .8)]
    assert o["gunun_ilk5"] == {"gun": 1, "ortalama_dogru": 4.0, "besi_birden": 0.0}
    assert ed.ozet(p[:10], y[:10], np.repeat("2026-01-01", 10))["gunun_ilk5"] is None  # az maçlı gün sayılmaz


def test_uygulama_dosyayi_okur_yoksa_none(tmp_path, monkeypatch):
    veri = motor.emin_dilimleri()
    d = veri["dilimler"]
    assert veri["mac"] == sum(x["n"] for x in d)
    assert all(a["ust"] == b["alt"] for a, b in zip(d, d[1:])) and d[-1]["ust"] == 1.0
    assert all(x["aralik"][0] <= x["gercek"] <= x["aralik"][1] for x in d)
    json.dumps(veri, allow_nan=False)
    monkeypatch.setattr(motor, "ROOT", tmp_path)
    assert motor.emin_dilimleri() is None
