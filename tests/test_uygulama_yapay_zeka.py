"""Haber araştırması: kaynaksız bilgi atılır, kadın futbolu girmez, günün bütün maçları okunur, anahtar hiçbir yere yazılmaz."""

from __future__ import annotations

import datetime as dt
import json
import threading

import pytest
import requests

from quantfoot.uygulama import kopru, otomatik, yapay_zeka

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


@pytest.mark.parametrize("metin", ["Bu maç için atanan hakem bilgisi yok.", "Elgin City'nin sakat oyuncu bilgisi bulunmamaktadır.",
                                   "Elgin City ilk 11'i açıklamamıştır.", "Elgin City kaptanı Danny Mitchell cezalı.",
                                   "Danny Devine 3 maç cezalı."])
def test_bos_cumle_ve_haberde_gecmeyen_ad_sayi_atilir(metin):
    assert yapay_zeka.ayikla(_yanit(metin=metin), [_haber()]) == []


def test_bos_bolum_atilir_bilgi_kalir():
    [b] = yapay_zeka.ayikla(_yanit(metin="Danny Devine cezalı; hakem hakkında bilgi yok."), [_haber()])
    assert b["metin"] == "Danny Devine cezalı"
    assert yapay_zeka._bos_ifadesiz("Forfar için yeni bir sakatlık bildirilmemiştir.")  # gerçek bilgi: kalır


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


def test_haberi_olmayan_mac_icin_modele_gidilmez():
    assert yapay_zeka.arastir(_mac(), NOW, topla=lambda *a: [], sor=None)
    assert yapay_zeka.oku("m1")["bilgiler"] == []


def test_gunun_butun_maclari_okunur_hazirlik_kendi_haberini_bekler(monkeypatch):
    api = kopru.Api(simdi=lambda: NOW, ag=False)
    plan = [_mac(n) for n in range(60)]
    okunan, hazir = [], []

    def oku(s):
        if s["anahtar"] == "m3":
            raise RuntimeError("bir maç düşse de öbürleri sürer")
        okunan.append(s["anahtar"])

    def hazirla(s):
        assert s["anahtar"] == "m3" or s["anahtar"] in okunan
        hazir.append(s["anahtar"])
        return True

    monkeypatch.setattr(threading, "excepthook", lambda a: None)
    monkeypatch.setattr(api, "_hazirlik_plani", lambda: plan)
    monkeypatch.setattr(api, "_yapay_zeka", oku)
    monkeypatch.setattr(api, "_hazirla", hazirla)
    assert api._hazirlik_turu(bekleme=0) == 60 and len(okunan) == 59


def test_cok_istek_yaniti_beklenip_yeniden_denenir(monkeypatch):
    def yanit(kod, govde=b"{}"):
        r = requests.Response()
        r.status_code, r._content = kod, govde
        return r

    sira = [yanit(429), yanit(200, b'{"choices": [{"message": {"content": "tamam"}}]}')]
    uyku = []
    monkeypatch.setattr(requests, "post", lambda *a, **k: sira.pop(0))
    monkeypatch.setattr(yapay_zeka.time, "sleep", uyku.append)
    assert yapay_zeka._sor("x", GIZLI) == "tamam" and uyku == [20]
    sira += [yanit(429)] * 3
    with pytest.raises(requests.HTTPError):
        yapay_zeka._sor("x", GIZLI)


def test_maca_yakin_bir_kez_yenilenir():
    def calis(saat):
        return yapay_zeka.arastir(_mac(), NOW + dt.timedelta(hours=saat), topla=lambda *a: [_haber()], sor=lambda m, k: _yanit())

    assert [calis(s) for s in (0, 2, 7.5, 8, 11)] == [True, False, True, False, False]


def test_internet_yoksa_kayit_yazilmaz():
    def ara(q):
        raise requests.ConnectionError

    assert yapay_zeka.haber_topla("A", "B", NOW, ara=ara) is None
    assert not yapay_zeka.arastir(_mac(), NOW, topla=lambda *a: None, sor=None)
    assert yapay_zeka.oku("m1") is None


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


@pytest.mark.parametrize("metin, kalan", [
    ("La Viena hakkında bilgi yok.", ""),
    ("Al-Nasr Dubai oyuncu bilgisi bulunmamaktadır.", ""),
    ("Alajuelense için mali sorun haberi yok.", ""),
    ("Sakatlıklarla ilgili herhangi bir bilgi verilmediği için durum belirsizdir.", ""),
    ("Maç Arab Contractors Stadium'da oynanacak; hava ve zemin hakkında bilgi yok.",
     "Maç Arab Contractors Stadium'da oynanacak"),
    ("Gaziantep için Trivante Stewart sakat; Balıkesirspor için vaka yok", "Gaziantep için Trivante Stewart sakat; Balıkesirspor için vaka yok"),
    ("Hakem detayı paylaşılmamıştır.", ""),
    ("Arbroath ilk 11'ini henüz açıklamadı.", ""),
    ("Arbroath ilk 11'i açıklandı.", "Arbroath ilk 11'i açıklandı."),
    ("Kaptan kadroda yok; bu maçta oynamayacak.", "Kaptan kadroda yok; bu maçta oynamayacak."),
    ("Kulüp sitesinde kadro bilgisi bulunmaktadır.", "Kulüp sitesinde kadro bilgisi bulunmaktadır."),
])
def test_bilgi_yok_cumlesi_bulgu_sayilmaz_gercek_bilgi_kalir(metin, kalan):
    haber = _haber(f"{_haber()['metin']} {metin}")  # adlar haberde geçsin: burada yalnız boş cümle süzgeci sınanır
    assert [b["metin"] for b in yapay_zeka.ayikla(_yanit(metin=metin), [haber])] == ([kalan] if kalan else [])


def test_eski_kayittaki_bilgi_yok_cumlesi_de_gosterilmez():
    assert yapay_zeka.arastir(_mac(), NOW, topla=lambda *a: [_haber()], sor=lambda m, k: _yanit())
    yol = yapay_zeka._yol("m1")
    kayit = json.loads(yol.read_text(encoding="utf-8"))
    kayit["bilgiler"].append({**kayit["bilgiler"][0], "baslik": "hava_zemin", "metin": "Hava durumu hakkında bilgi yok."})
    yol.write_text(json.dumps(kayit), encoding="utf-8")
    assert list(yapay_zeka.basliklar("m1")[0]) == ["sakat_cezali"]
