"""Polymarket akıllı para sinyali ve sezon motivasyonu."""

from __future__ import annotations

import datetime as dt

import pytest

from quantfoot.markets.akilli_para import capraz_sapma, likidite_agirligi, momentum, olasilik, sinyal
from quantfoot.markets.motivasyon import hedef_cozumle, motivasyon_skorlari, uzun_vade_sozlesmeleri


def test_likidite_agirligi_kapilar_ve_tekdüzelik():
    assert likidite_agirligi(0.05, 1e6, 1e6) == 0.0          # spread %4'ü aşıyor
    assert likidite_agirligi(0.01, 1_000, 1e6) == 0.0        # derinlik taban altında
    assert likidite_agirligi(0.01, 1e6, 4_000) == 0.0        # hacim taban altında
    assert likidite_agirligi(None, 1e6, 1e6) == 0.0
    sig = likidite_agirligi(0.03, 2_000, 6_000)
    derin = likidite_agirligi(0.01, 200_000, 500_000)
    assert 0.0 < sig < derin <= 1.0
    assert likidite_agirligi(0.0, 1e9, 1e9) == pytest.approx(1.0, abs=1e-3)


def test_capraz_sapma_yarim_spread_esigi():
    poly, keskin, model = [0.50, 0.27, 0.23], [0.46, 0.28, 0.26], [0.48, 0.27, 0.25]
    s = capraz_sapma(poly, keskin, model, spread=0.02)
    assert s["poly_keskin"]["HOME"] == pytest.approx(4.0)
    assert s["model_keskin"]["AWAY"] == pytest.approx(-1.0)
    assert s["akilli_para_yonu"]["sonuc"] == "HOME"
    assert capraz_sapma(poly, keskin, None, spread=0.10)["akilli_para_yonu"] is None  # fark < yarım spread
    assert capraz_sapma(None, keskin, None) == {"akilli_para_yonu": None}


def test_momentum_tutarlilik_ve_olasilik():
    assert momentum({"delta_24h": .03, "delta_6h": .02, "delta_1h": .01})["tutarli"] is True
    m = momentum({"delta_24h": .03, "delta_6h": -.02, "delta_1h": .01, "stale_history": 1.0})
    assert m["tutarli"] is False and m["bayat"] is True and m["24h"] == 3.0
    assert momentum(None)["24h"] is None
    assert olasilik([2.0, 4.0, 4.0]) == pytest.approx([0.5, 0.25, 0.25])
    assert olasilik([2.0, 4.0]) is None and olasilik([0.5, 4, 4]) is None


def test_sinyal_kayit_ozellikleri():
    ref = {"x12": [2.0, 4.0, 4.0], "x12_spread": 0.01,
           "polymarket_meta": {"bid_depth_usd": 30_000, "ask_depth_usd": 30_000, "volume_usd": 200_000,
                               "steam": {"HOME": {"delta_1h": .01, "delta_6h": .02, "delta_24h": .04}}}}
    s = sinyal(ref, keskin_x12=[2.1, 3.6, 3.8])
    assert s["likidite_agirligi"] > 0.5 and s["derinlik_usd"] == 60_000
    assert s["momentum"]["HOME"]["tutarli"] is True
    assert set(s["sapma"]["poly_keskin"]) == {"HOME", "DRAW", "AWAY"}


@pytest.mark.parametrize("soru, beklenen", [
    ("Will Arsenal win the 2025–26 English Premier League?", ("sampiyonluk", "Arsenal")),
    ("Will Burnley be relegated from the Premier League?", ("kume_dusme", "Burnley")),
    ("Will Chelsea finish in the top 4 of the EPL?", ("ilk4", "Chelsea")),
    ("Will Galatasaray advance to the Champions League Round of 16?", ("tur_atlama", "Galatasaray")),
    ("Will Arsenal Women win the WSL?", None),
    ("Will Arsenal win on 2026-12-20?", None),
    ("Arsenal vs Chelsea: O/U 2.5", None),
])
def test_hedef_cozumle(soru, beklenen):
    sonuc = hedef_cozumle(soru)
    assert (sonuc[:2] if sonuc else None) == beklenen


def test_motivasyon_belirsizlikten_gelir():
    ev = {"title": "EPL", "markets": [
        {"question": "Will Arsenal win the Premier League?", "outcomes": '["Yes", "No"]',
         "outcomePrices": '["0.55", "0.45"]', "volumeNum": 50_000,
         "bestBid": 0.54, "bestAsk": 0.56},
        {"question": "Will Arsenal be relegated from the Premier League?", "outcomes": ["Yes", "No"],
         "outcomePrices": ["0.001", "0.999"], "volumeNum": 9_000, "bestAsk": 0.002},
        {"question": "Will Burnley be relegated from the Premier League?", "outcomes": ["Yes", "No"],
         "outcomePrices": ["0.97", "0.03"], "volumeNum": 9_000,
         "bestBid": 0.96, "bestAsk": 0.98},
        {"question": "Will Everton be relegated from the Premier League?", "outcomes": ["Yes", "No"],
         "outcomePrices": ["0.4975", "0.5025"], "volumeNum": 9_000,
         "bestBid": 0.005, "bestAsk": 0.99},                            # boş defter orta noktası: alınmaz
        {"question": "Will Leeds be relegated from the Premier League?", "outcomes": ["Yes", "No"],
         "outcomePrices": ["0.5", "0.5"], "volumeNum": 500},           # hacim taban altında
        {"question": "Will Spurs win the Premier League?", "outcomes": ["Yes", "No"],
         "outcomePrices": ["0.02", "0.98"], "volumeNum": 9_000, "closed": True},
    ]}
    soz = uzun_vade_sozlesmeleri([ev], simdi=dt.datetime(2026, 12, 16, tzinfo=dt.timezone.utc))
    assert {s["takim"] for s in soz} == {"Arsenal", "Burnley"}
    skor = motivasyon_skorlari(soz)
    assert skor["Arsenal"]["hedef"] == "sampiyonluk" and skor["Arsenal"]["skor"] == pytest.approx(0.99)
    assert skor["Burnley"]["skor"] == pytest.approx(4 * 0.97 * 0.03, abs=1e-4)  # neredeyse kesin: düşük
