"""Sunucudaki haber araştırması: bulgular repoya eklenir, uygulama onları görüp aynı maçı yeniden araştırmaz."""
from __future__ import annotations

import datetime as dt
import importlib.util
import json
from pathlib import Path

import pytest

from quantfoot.uygulama import yapay_zeka

ROOT = Path(__file__).resolve().parents[1]
NOW = dt.datetime(2026, 12, 23, 9, tzinfo=dt.timezone.utc)
_spec = importlib.util.spec_from_file_location("haber_arastir", ROOT / "scripts" / "haber_arastir.py")
H = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(H)


def _mac(n, saat=10):
    return {"anahtar": f"m{n}", "ev": f"Ev {n}", "dep": f"Dep {n}", "lig": "Lig",
            "baslama_utc": (NOW + dt.timedelta(hours=saat)).isoformat()}


@pytest.fixture(autouse=True)
def _ortam(tmp_path, monkeypatch):
    monkeypatch.setenv("FUTBOL_DEHASI_VERI", str(tmp_path / "sunucu"))
    monkeypatch.setattr(yapay_zeka, "SUNUCU", tmp_path / "haber")
    monkeypatch.setattr(yapay_zeka, "anahtar", lambda: "deneme")


def test_bulgu_alintisiz_eklenir_ve_uygulama_yeniden_arastirmaz(tmp_path, monkeypatch):
    haber = {"baslik": "b", "ozet": "", "url": "https://ornek.com/a", "tarih": NOW, "metin": "Ev 1 forveti sakat, oynamayacak."}
    yanit = {"bilgiler": [{"baslik": "sakat_cezali", "metin": "Forvet sakat", "haber": 1,
                           "alinti": "Ev 1 forveti sakat, oynamayacak.", "takim": "ev", "yon": -1}]}
    asil = yapay_zeka.arastir

    def arastir(s, now):
        if s["anahtar"] == "m2":
            raise RuntimeError("kota")
        return asil(s, now, topla=lambda *a: [haber], sor=lambda *a: json.dumps(yanit))

    monkeypatch.setattr(yapay_zeka, "arastir", arastir)
    assert H.calistir([_mac(1), _mac(2)], NOW) == (1, 1)
    (satir,) = (tmp_path / "haber" / "2026-12-23.jsonl").read_text(encoding="utf-8").splitlines()
    assert "alinti" not in satir and "https://ornek.com/a" in satir

    monkeypatch.setenv("FUTBOL_DEHASI_VERI", str(tmp_path / "uygulama"))  # başka bilgisayar: yerel kayıt yok
    assert not asil(_mac(1), NOW, topla=None, sor=None)
    assert "Forvet sakat" in yapay_zeka.basliklar("m1")[0]["sakat_cezali"]


def test_yalniz_24_saatin_maclari_yakin_once(monkeypatch):
    gunler = iter([[_mac(1, 12), _mac(2, 2)], [_mac(3, 23), _mac(4, 30)]])
    monkeypatch.setattr(H.motor, "gun_listesi", lambda *a: {"maclar": next(gunler)})
    assert [s["anahtar"] for s in H.maclar(NOW)] == ["m2", "m1", "m3"]


def test_anahtar_yoksa_is_bos_gecer(monkeypatch):
    monkeypatch.setattr(yapay_zeka, "anahtar", lambda: "")
    monkeypatch.setattr(H, "maclar", None)
    assert H.main() == 0
