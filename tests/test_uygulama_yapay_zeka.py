"""Haber araştırması: kaynaksız bilgi atılır, kadın futbolu girmez, günlük sınır aşılmaz, anahtar hiçbir yere yazılmaz."""

from __future__ import annotations

import datetime as dt
import json

import pytest
import requests

from quantfoot.uygulama import kopru, otomatik, yapay_zeka, yollar

NOW = dt.datetime(2026, 12, 19, 9, 0, tzinfo=dt.timezone.utc)
GIZLI = "test-gizli-deger"


@pytest.fixture(autouse=True)
def ortam(tmp_path, monkeypatch):
    monkeypatch.setenv("FUTBOL_DEHASI_VERI", str(tmp_path))
    monkeypatch.delenv("QF_WEB_RESEARCH", raising=False)
    monkeypatch.setattr(yapay_zeka, "anahtar", lambda: GIZLI)


def _mac(n: int = 1, saat: int = 10, **ek) -> dict:
    return {"anahtar": f"m{n}", "ev": "Arbroath", "dep": "Elgin City", "lig": "İskoçya",
            "baslama_utc": (NOW + dt.timedelta(hours=saat)).isoformat()} | ek


def _haber(metin: str = "Captain Danny Devine is suspended for the trip to Arbroath.", **ek) -> dict:
    return {"baslik": "Arbroath v Elgin City", "ozet": "", "url": "https://www.ornek.com/a", "tarih": NOW - dt.timedelta(days=1),
            "metin": metin} | ek


def _yanit(**ek) -> str:
    return json.dumps({"bilgiler": [{"baslik": "sakat_cezali", "metin": "Elgin City kaptanı Danny Devine cezalı.", "haber": 1,
                                     "alinti": "Danny Devine is suspended for the trip", "takim": "dep", "yon": -1} | ek]})


def test_alintisi_haberde_gecen_bilgi_kaynagiyla_kaydedilir_anahtar_yazilmaz(tmp_path):
    assert yapay_zeka.arastir(_mac(), NOW, topla=lambda *a: [_haber()], sor=lambda m, k: _yanit())
    metin, kaynak = yapay_zeka.basliklar("m1")
    assert metin == {"sakat_cezali": "Elgin City kaptanı Danny Devine cezalı (ornek.com, 18.12)"}
    assert kaynak["sakat_cezali"][0].startswith("https://www.ornek.com/a - 2026-12-18")
    assert all(GIZLI not in p.read_text(encoding="utf-8") for p in tmp_path.rglob("*") if p.is_file())


@pytest.mark.parametrize("ek", [{"alinti": "Danny Devine broke his leg in training"}, {"alinti": "Devine"}, {"haber": 2},
                                {"haber": True}, {"baslik": "uydurma"}, {"metin": ""}, {"metin": "Kadınlar ligi maçı ertelendi"}])
def test_dayanaksiz_bilgi_atilir(ek):
    assert yapay_zeka.ayikla(_yanit(**ek), [_haber()]) == []


def test_bozuk_yanit_hata_verir_kayit_yazilmaz():
    with pytest.raises(ValueError):
        yapay_zeka.arastir(_mac(), NOW, topla=lambda *a: [_haber()], sor=lambda m, k: "")
    assert yapay_zeka.oku("m1") is None


def test_kadin_maci_aranmaz_kadin_haberi_okunmaz():
    def yasak(*a):
        raise AssertionError("kadın maçı araştırılmamalı")

    assert not yapay_zeka.arastir(_mac(lig="Women's Super League"), NOW, topla=yasak, sor=yasak)
    haberler = [_haber(baslik="Arbroath Women beat Elgin City", url="https://a.com/1"), _haber(url="https://a.com/2")]
    kalan = yapay_zeka.haber_topla("Arbroath", "Elgin City", NOW, ara=lambda q: haberler, govde=lambda u: "")
    assert [h["url"] for h in kalan] == ["https://a.com/2"]


def test_ilgisiz_eski_ve_oran_sayfalari_elenir():
    haberler = [_haber(url="https://a.com/1", baslik="City council meets"), _haber(url="https://a.com/2", tarih=NOW - dt.timedelta(days=9)),
                _haber(url="https://a.com/3", baslik="Arbroath v Elgin City betting tips"), _haber(url="https://a.com/4")]
    kalan = yapay_zeka.haber_topla("Arbroath FC", "Elgin City", NOW, ara=lambda q: haberler, govde=lambda u: "")
    assert [h["url"] for h in kalan] == ["https://a.com/4"]
    assert not yapay_zeka._gecer("Forfar Athletic", "Wigan Athletic sign striker")
    assert yapay_zeka._gecer("Portimonense SAD", "Portimonense perde o capitão")


def test_gunluk_sinir_yalniz_modele_sorulan_maclari_sayar():
    sorulan = []

    def sor(m, k):
        sorulan.append(m)
        return _yanit()

    assert yapay_zeka.arastir(_mac(0), NOW, topla=lambda *a: [], sor=sor) and not sorulan
    for n in range(1, yapay_zeka.GUNLUK_MAC + 3):
        yapay_zeka.arastir(_mac(n), NOW, topla=lambda *a: [_haber()], sor=sor)
    assert len(sorulan) == yapay_zeka.GUNLUK_MAC


def test_maca_yakin_bir_kez_yenilenir():
    def calis(saat):
        return yapay_zeka.arastir(_mac(), NOW + dt.timedelta(hours=saat), topla=lambda *a: [_haber()], sor=lambda m, k: _yanit())

    assert [calis(s) for s in (0, 2, 7.5, 8, 11)] == [True, False, True, False, False]


def test_internet_yoksa_hak_harcanmaz():
    def ara(q):
        raise requests.ConnectionError

    assert yapay_zeka.haber_topla("A", "B", NOW, ara=ara) is None
    assert not yapay_zeka.arastir(_mac(), NOW, topla=lambda *a: None, sor=None)
    assert not (yollar.alt_klasor("yapay_zeka") / "sayac.json").exists()


def test_koprude_ayar_kapaliysa_calismaz_hata_gunluge_yazilir(monkeypatch):
    cagri = []

    def patla(s, now):
        cagri.append(s)
        raise requests.Timeout("yavaş")

    monkeypatch.setattr(yapay_zeka, "arastir", patla)
    kopru.Api(simdi=lambda: NOW, ag=False)._yapay_zeka(_mac())
    api = kopru.Api(simdi=lambda: NOW, ag=False)
    api._ag = True
    api.ayar_degistir("yapay_zeka", False)
    api._yapay_zeka(_mac())
    assert not cagri and not otomatik.ayar("yapay_zeka")
    api.ayar_degistir("yapay_zeka", True)
    api._yapay_zeka(_mac())
    assert len(cagri) == 1
