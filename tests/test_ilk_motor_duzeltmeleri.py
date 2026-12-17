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
