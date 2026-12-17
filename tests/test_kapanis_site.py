"""Panel lig tahmini: 1X2 ve 2.5 Üst fiyatı olan maç Kapanış Motoru'ndan, fiyatsız maç ilk motordan."""

from __future__ import annotations

import datetime as dt

import numpy as np
import pytest

from quantfoot.data import open_matchday as om
from quantfoot.models.kapanis_motoru import calibrate_1x2, devig_power_batch
from quantfoot.models.kapanis_site import ENGINE_NAME, kapanis_site_forecast, over25_probability
from quantfoot.models.xg_dixon_coles import MatchObservation


def test_needs_both_a_1x2_and_a_goals_price():
    assert kapanis_site_forecast(None, 1.9) is None
    assert kapanis_site_forecast((2.1, 3.4, 3.6), None) is None
    assert kapanis_site_forecast((2.1, 3.4), 1.9) is None
    assert kapanis_site_forecast((2.1, "x", 3.6), 1.9) is None
    assert kapanis_site_forecast((2.1, 3.4, 0.9), 1.9) is None
    assert kapanis_site_forecast((2.1, 3.4, 3.6), float("nan")) is None


def test_over_probability_one_or_two_sided():
    assert over25_probability(2.0) == pytest.approx(0.5)
    assert over25_probability(1.01) == pytest.approx(0.97)
    two = over25_probability(1.90, 1.95)
    assert 0.5 < two < 0.52  # marj atılmış, iki taraf toplamı 1
    assert over25_probability(None, 1.9) is None


def test_forecast_matches_the_price_and_has_coherent_markets():
    out = kapanis_site_forecast((2.10, 3.40, 3.60), 1.95, 1.90)
    assert out["engine"] == ENGINE_NAME
    fair = calibrate_1x2(devig_power_batch(np.array([[2.10, 3.40, 3.60]])))[0]
    assert [out["1x2"][k] for k in ("home", "draw", "away")] == pytest.approx(list(fair), abs=1e-9)
    mk = out["markets"]
    assert mk["1x2"]["home"] == pytest.approx(fair[0], abs=1e-6)
    assert mk["over_under"]["2.5"]["over"] == pytest.approx(out["over25_probability"], abs=1e-4)
    assert set(mk["ht_ft"]) == {"1/1", "1/X", "1/2", "X/1", "X/X", "X/2", "2/1", "2/X", "2/2"}
    assert sum(mk["ht_ft"].values()) == pytest.approx(1.0, abs=1e-6)
    assert sum(mk["first_half"]["1x2"].values()) == pytest.approx(1.0, abs=1e-6)
    # İY/MS ile tam maç sonucu tutarlı: */1 toplamı MS 1
    assert sum(v for k, v in mk["ht_ft"].items() if k.endswith("/1")) == pytest.approx(fair[0], abs=1e-3)
    assert 0.9 < out["final_xg"]["home"] + out["final_xg"]["away"] < 4.5
    assert "matrix" not in mk


def _league() -> list[MatchObservation]:
    teams = ["A", "B", "C", "D", "E", "F"]
    base = dt.date(2025, 8, 1)
    obs = []
    day = 0
    for rnd in range(4):
        for i, h in enumerate(teams):
            a = teams[(i + rnd + 1) % len(teams)]
            if a == h:
                continue
            obs.append(MatchObservation(h, a, (i + rnd) % 3, (i * 2 + rnd) % 2, base + dt.timedelta(days=day)))
            day += 3
    return obs


def test_league_forecast_routes_priced_fixtures_to_kapanis():
    obs = _league()
    priced = om.OpenMatchdayFixture(gw=None, date="2026-01-10", time="15:00", home="A", away="B",
                                    sharp_1x2_odds=(1.80, 3.70, 4.60), over25_odds=1.85)
    only_1x2 = om.OpenMatchdayFixture(gw=None, date="2026-01-10", time="18:00", home="C", away="D",
                                      sharp_1x2_odds=(2.40, 3.30, 3.00))
    unpriced = om.OpenMatchdayFixture(gw=None, date="2026-01-11", time="15:00", home="E", away="F")
    out = om.forecast_from_league_data("TST", "Test", "2526", obs, {}, {"goals_per_match": 2.6},
                                       [priced, only_1x2, unpriced], auto_calibrate=False)
    by_home = {f["home_team"]: f["forecast"] for f in out["fixtures"]}
    assert out["kapanis_count"] == 1
    kap = by_home["A"]
    assert kap["engine"] == ENGINE_NAME
    assert kap["engine_sources"]["ht_ft"] == "Yarı Motoru"
    assert kap["engine_sources"]["uncertainty"] == om.FIRST_ENGINE_NAME
    # Fiyatı eksik maçta da İY/MS Yarı Motoru'ndan, İlk Motor'un skor tablosuyla.
    assert by_home["C"]["engine_sources"]["ht_ft"] == "Yarı Motoru"
    assert by_home["C"]["ht_ft"] and by_home["C"]["first_half"]
    fair = calibrate_1x2(devig_power_batch(np.array([[1.80, 3.70, 4.60]])))[0]
    assert kap["1x2"]["home"] == pytest.approx(fair[0], abs=1e-9)
    assert kap["over_under"]["2.5"]["over"] == pytest.approx(1 / 1.85, abs=1e-3)
    assert kap["market_edge_1x2"] is None
    assert set(kap["first_engine_1x2"]) == {"home", "draw", "away"}
    assert kap["ht_ft"] and kap["first_half"]
    for home in ("C", "E"):
        assert by_home[home]["engine"] == om.FIRST_ENGINE_NAME
        assert "first_engine_1x2" not in by_home[home]
    off = om.forecast_from_league_data("TST", "Test", "2526", obs, {}, {"goals_per_match": 2.6}, [priced],
                                       auto_calibrate=False, use_kapanis=False)
    assert off["kapanis_count"] == 0
    assert off["fixtures"][0]["forecast"]["engine"] == om.FIRST_ENGINE_NAME
