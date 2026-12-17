"""İlk motor: tek gol sınırı (O2), sabit öncül bayrağı (O3), yalnız Üst fiyatının iletimi (O5)."""

from __future__ import annotations

import math

from quantfoot.data.open_matchday import _ou25_pair
from quantfoot.models.probability_fusion import devig_power
from quantfoot.models.xg_dixon_coles import DEFAULT_MAX_GOALS
from quantfoot.predictor import GRID_MAX_GOALS, MatchForecastInput, predict_match


def test_reconciliation_uses_the_final_grid_goal_limit():
    assert GRID_MAX_GOALS == DEFAULT_MAX_GOALS


def test_model_less_run_is_flagged_as_fallback_prior():
    res = predict_match(MatchForecastInput(home="A", away="B"))
    assert res["fallback_prior"] is True
    assert "league_neutral_prior" in res["sources"]
    xg = predict_match(MatchForecastInput(home="A", away="B", home_xg=1.4, away_xg=1.1))
    assert xg["fallback_prior"] is False


def test_over_only_price_becomes_a_margin_free_pair():
    o, u = _ou25_pair(1.80)
    assert math.isclose(devig_power((o, u))[0], 1 / 1.80, rel_tol=1e-9)
    assert _ou25_pair(None) is None and _ou25_pair(1.0) is None
    assert math.isclose(1 / _ou25_pair(1.01)[0], 0.97)


def test_over_price_without_1x2_moves_the_goal_rate():
    base = MatchForecastInput(home="A", away="B", home_xg=1.4, away_xg=1.1)
    p_no = predict_match(base)["markets"]["over_under"]["2.5"]["over"]
    priced = predict_match(MatchForecastInput(home="A", away="B", home_xg=1.4, away_xg=1.1, market_weight=0.9,
                                              sharp_ou25_odds=_ou25_pair(1.40)))
    p_yes = priced["markets"]["over_under"]["2.5"]["over"]
    assert p_yes > p_no + 0.05  # 1/1,40 = %71 Üst fiyatı, model ~%45 civarında


def test_gas_offseason_shrink_is_continuous():
    import datetime as dt

    from quantfoot.models.dynamic_gas_poisson import DynamicGASPoissonModel

    m = DynamicGASPoissonModel()
    d0 = dt.date(2026, 1, 1)
    m.last_played["T"] = d0
    f = [m._gap_factor("T", d0 + dt.timedelta(days=g)) for g in range(0, 60)]
    assert max(abs(a - b) for a, b in zip(f, f[1:])) < 0.04  # önceden 44→45. gün 0,91→0,65
    assert f[m.offseason_days] == m.offseason_reversion and f[20] == m.phi ** (20 / 7)
    assert all(b <= a + 1e-12 for a, b in zip(f, f[1:]))


def test_tempo_covariance_keeps_low_observed_values():
    import datetime as dt

    from quantfoot.models.bivariate_poisson import estimate_tempo_covariance
    from quantfoot.models.xg_dixon_coles import MatchObservation

    obs = [MatchObservation(home="A", away="B", home_goals=h, away_goals=a, date=dt.date(2026, 1, 1 + i))
           for i, (h, a) in enumerate([(0, 0), (1, 1), (2, 0), (0, 2), (1, 0), (0, 1), (2, 2), (1, 1), (3, 0), (0, 3)])]
    hs = [o.home_goals for o in obs]
    as_ = [o.away_goals for o in obs]
    mh, ma = sum(hs) / len(hs), sum(as_) / len(as_)
    sample = sum((h - mh) * (a - ma) for h, a in zip(hs, as_)) / (len(obs) - 1)
    assert estimate_tempo_covariance(obs) == round(max(0.0, min(0.30, sample)), 4)  # artık 0,10'a çekilmiyor


def test_temperature_fit_uses_the_shared_bounds():
    from quantfoot.models.probability_fusion import TEMPERATURE_BOUNDS, TemperatureCalibrator

    # Çok kendinden emin ve sık yanılan olasılıklar: en iyi sıcaklık eski üst sınır 2,5'in üstünde.
    probs = [[0.98, 0.01, 0.01]] * 50 + [[0.01, 0.98, 0.01]] * 50
    outcomes = [1] * 50 + [0] * 50
    t = TemperatureCalibrator().fit(probs, outcomes).temperature
    assert 2.5 < t <= TEMPERATURE_BOUNDS[1]


def test_terfi_eden_takim_ust_ligde_isaretlenir():
    """O4: en üst ligde geçen sezon olmayan takım terfi sayılır; alt ligde ve geçen sezon verisi yokken sayılmaz."""
    import datetime as dt

    from quantfoot.data.open_matchday import is_top_tier, promoted_teams
    from quantfoot.models.xg_dixon_coles import MatchObservation

    d = dt.date(2026, 9, 1)
    prev = [MatchObservation(f"T{i}", f"T{i + 1}", 1, 1, d) for i in range(0, 10)]
    cur = [MatchObservation("T1", "Yeni", 1, 0, d), MatchObservation("T2", "T3", 0, 0, d)]
    assert promoted_teams(cur, prev) == {"Yeni"}
    assert promoted_teams(cur, prev[:2]) == set()
    assert is_top_tier("TUR_1_super-lig") and is_top_tier("ENG_1_premier-league")
    assert not is_top_tier("TUR_2_1-lig") and not is_top_tier("TST")


def test_terfi_isareti_tahmine_ve_ciktiya_gecer():
    """O4/O11: işaretli takım terfi öncülünü alır; modelde olmayan takım çıktıda ve logda görünür."""
    import datetime as dt

    from quantfoot.models.xg_dixon_coles import HybridXGDixonColes, MatchObservation
    from quantfoot.predictor import MatchForecastInput, predict_match

    base = dt.date(2026, 8, 1)
    teams = ["A", "B", "C", "D", "Yeni"]
    obs = [MatchObservation(h, a, (i % 3), ((i + 1) % 2), base + dt.timedelta(days=i))
           for i, (h, a) in enumerate((h, a) for h in teams for a in teams if h != a)]
    dc = HybridXGDixonColes(xg_weight=0.0).fit(obs, as_of=base + dt.timedelta(days=40))
    duz = predict_match(MatchForecastInput(home="Yeni", away="A", league="Test"), dc_model=dc)
    terfi = predict_match(MatchForecastInput(home="Yeni", away="A", league="Test", home_promoted=True), dc_model=dc)
    assert terfi["base_xg"]["home"] < duz["base_xg"]["home"]
    assert terfi["base_xg"]["away"] > duz["base_xg"]["away"]
    assert duz["unknown_teams"] == []
    yok = predict_match(MatchForecastInput(home="Bilinmeyen", away="A", league="Test"), dc_model=dc)
    assert yok["unknown_teams"] == ["Bilinmeyen"]
