"""Takım araştırması: devreler, seri, hedef, oyuncu; sızıntı ve eski veri korumaları."""

from __future__ import annotations

import datetime as dt

import pytest

from quantfoot.data import espn_istatistik as E
from quantfoot.data import takim_arastirmasi as T

GUN = dt.date(2026, 12, 23)


def _mac(olay, gun_once, ev, dep, skor, iy, lig="tur.1"):
    return {"olay": str(olay), "tarih": (GUN - dt.timedelta(days=gun_once)).isoformat(), "lig_kodu": lig, "lig": lig,
            "ev": ev, "dep": dep, "ev_gol": str(skor[0]), "dep_gol": str(skor[1]), "iy_ev": str(iy[0]), "iy_dep": str(iy[1])}


@pytest.fixture
def arsiv():
    s = [_mac(i, 7 * i, "Alfa", "Rakip", (2, 1), (0, 1)) for i in range(1, 6)]
    s += [_mac(20, 0, "Alfa", "Rakip", (9, 9), (9, 9))]  # maç günü: kullanılmaz
    s += [_mac(30 + i, 100 + i, "Beta", "Rakip", (0, 0), (0, 0)) for i in range(5)]  # aylardır arşivde yok
    s += [_mac(40, 150, "Beta", "Alfa", (3, 0), (1, 0))]
    return E.Arsiv(s)


def test_devre_form_seri_ve_mac_gunu_sizintisi_yok(arsiv):
    b = T.yerel_basliklar(arsiv, "Alfa", "Beta", GUN)
    assert "ilk yarı attığı 0.0, yediği 1.0 (gol attığı maç 0/6" in b["devre_performansi"]
    assert "ikinci yarı attığı" in b["devre_performansi"]
    assert "9-9" not in " ".join(b.values())
    assert "Alfa 5 maçtır kazanıyor" in b["motivasyon"]
    assert "Alfa evinde son 5 maç: 5G 0B 0M, maç başı attığı 2.0, yediği 1.0" in b["ic_dis"]


def test_arsivde_eski_kalan_takim_guncel_gosterilmez(arsiv):
    b = T.yerel_basliklar(arsiv, "Alfa", "Beta", GUN)
    for k in ("form", "devre_performansi", "fikstur", "motivasyon"):
        assert "Beta" not in b[k]
    assert "Beta 3-0 Alfa" in b["aralarindaki"]  # geçmiş karşılaşma tarihiyle yazılır


def test_ag_puan_hedef_oyuncu_ve_muhtemel_eksik(arsiv, monkeypatch):
    def oyuncu(ad, **k):
        return {"name": ad, "pos": "F", "starter": True, "red": 0, "goals": 0, "assists": 0, **k}

    ozet = {"header": {"competitions": [{"competitors": [{"team": {"id": "7", "displayName": "Alfa"}}]}]},
            "standings": {"groups": [{"standings": {"entries": [
                {"id": "7" if i == 1 else str(100 + i), "stats": [{"name": "rank", "value": i}, {"name": "points", "value": 40 - i},
                 {"name": "gamesPlayed", "value": 16}, {"name": "pointDifferential", "value": 9}]} for i in range(1, 19)]}}]}}
    monkeypatch.setattr(T.MR, "_get", lambda *a, **k: pytest.fail("test ağa çıkmamalı"))

    class Sahte:
        def __init__(self, f):
            self.f = f

        def __call__(self, *a):
            return self.f(*a)

        def cache_clear(self):
            pass

    monkeypatch.setattr(T.MR, "_summary", Sahte(lambda olay: {**ozet, "olay": olay}))
    monkeypatch.setattr(T.MR, "team_profile", Sahte(lambda slug, tid: {
        "top_scorers": [{"name": "Golcü", "goals": 8, "assists": 1, "apps": 13}],
        "goalkeeper": {"name": "Kaleci", "conceded_per_game": 0.9, "apps": 14}}))
    monkeypatch.setattr(T.MR, "_squad", lambda s, tid: {
        "1": oyuncu("Golcü", goals=1), **({} if s["olay"] == "1" else {"2": oyuncu("Yok")})})
    b = T.ag_basliklari(arsiv, "Alfa", "Beta", GUN)
    assert b["lig_durumu"] == "Alfa 1./18, 39 puan, 16 maç, averaj +9"
    assert "zirve yarışı" in b["motivasyon"]
    assert "Golcü 8 gol 1 asist (13 maç)" in b["oyuncu_istatistik"] and "Kaleci" in b["oyuncu_istatistik"]
    assert "Yok" in b["sakat_cezali"] and "muhtemel" in b["sakat_cezali"]


def test_lig_biliniyorsa_baska_ulkenin_takimi_kullanilmaz(arsiv):
    from quantfoot.data.espn_lig import mac_kapsami

    assert T.yerel_basliklar(arsiv, "Alfa", "Beta", GUN, mac_kapsami("Mısır Premier Lig")) == {}
    assert T.yerel_basliklar(arsiv, "Alfa", "Beta", GUN, mac_kapsami("T1")) == T.yerel_basliklar(arsiv, "Alfa", "Beta", GUN)


def test_kadin_maci_arastirilmaz(monkeypatch):
    monkeypatch.setattr(T, "arsiv", lambda: pytest.fail("kadın maçı için arşive bakılmamalı"))
    assert T.basliklar("Arsenal Women", "Chelsea Women", GUN) == {}
