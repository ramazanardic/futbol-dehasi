"""Market-implied ratings model, its walk-forward integration and the log-pool weight learner."""

from __future__ import annotations

import dataclasses
import datetime as dt

import numpy as np
import pytest
from scipy.stats import poisson

from quantfoot.evaluation import walk_forward as wf
from quantfoot.models.market_ratings import (
    MarketRatingsModel,
    attach_market_rates,
    implied_goal_rates,
    implied_rates_from_odds,
    market_coverage,
)
from quantfoot.models.probability_fusion import fit_log_pool_weights
from quantfoot.models.xg_dixon_coles import MatchObservation


def _probs(lh: float, la: float) -> tuple[float, float, float]:
    m = np.outer(poisson.pmf(np.arange(11), lh), poisson.pmf(np.arange(11), la))
    over = 1.0 - sum(m[i, j] for i in range(3) for j in range(3) if i + j <= 2)
    return float(np.tril(m, -1).sum()), float(np.triu(m, 1).sum()), float(over)


@pytest.mark.parametrize("lh,la", [(1.7, 1.1), (0.6, 2.4), (1.3, 1.3), (3.2, 0.4)])
def test_implied_goal_rates_invert_poisson_prices(lh, la):
    ph, pa, po = _probs(lh, la)
    h, a = implied_goal_rates([ph], [pa], [po])
    assert h[0] == pytest.approx(lh, abs=1e-4) and a[0] == pytest.approx(la, abs=1e-4)


def test_implied_rates_from_odds_rejects_bad_prices():
    assert implied_rates_from_odds([1.9, 3.5, 4.2], [1.9, 1.95]) is not None
    assert implied_rates_from_odds([1.9, 3.5, 4.2], None) is None
    assert implied_rates_from_odds([0.9, 3.5, 4.2], [1.9, 1.95]) is None


def _season(n_rounds: int = 6, with_market: bool = True) -> list[MatchObservation]:
    """Strong team S, weak W and mid teams; goals are deliberately uninformative (always 1-1)."""
    teams = ["S", "W", "M1", "M2"]
    strength = {"S": 0.5, "W": -0.5, "M1": 0.0, "M2": 0.0}
    out, day = [], dt.date(2025, 8, 1)
    for _ in range(n_rounds):
        for h in teams:
            for a in teams:
                if h == a:
                    continue
                lh = float(np.exp(0.25 + strength[h] - strength[a]))
                la = float(np.exp(strength[a] - strength[h]))
                m = MatchObservation(h, a, 1.0, 1.0, day)
                out.append(dataclasses.replace(m, market_home_rate=lh, market_away_rate=la) if with_market else m)
                day += dt.timedelta(days=3)
    return out


def test_market_ratings_learn_strength_goals_cannot_show():
    season = _season()
    model = MarketRatingsModel().fit(season, as_of=season[-1].date)
    p = model.predict_match("S", "W")["1x2"]
    assert model.coverage == 1.0
    assert p["home"] > 0.6 > p["away"]


def test_market_coverage_ignores_matches_after_as_of():
    """O14: fiyat kapsaması modelin gördüğü döneme (as_of dahil öncesi) bakar."""
    past = _season(n_rounds=2, with_market=False)
    future = [dataclasses.replace(m, date=m.date + dt.timedelta(days=400), market_home_rate=1.4, market_away_rate=1.0)
              for m in _season(n_rounds=2, with_market=False)]
    model = MarketRatingsModel().fit(past + future, as_of=past[-1].date)
    assert model.coverage == 0.0


def test_attach_market_rates_and_coverage():
    base = _season(with_market=False)[:4]
    out = attach_market_rates(base, [(1.5, 1.0), None, (float("nan"), 1.0), (1.2, 0.9)])
    assert market_coverage(out) == 0.5 and out[0].market_home_rate == 1.5 and out[1].market_home_rate is None
    with pytest.raises(ValueError):
        attach_market_rates(base, [(1.5, 1.0)])


def test_walk_forward_adds_market_model_only_with_coverage():
    assert wf.MARKET_MODEL in wf.active_models(_season())
    assert wf.MARKET_MODEL not in wf.active_models(_season(with_market=False))
    weights = wf.prior_weights(wf.active_models(_season()))
    assert sum(weights.values()) == pytest.approx(1.0)


def test_walk_forward_never_uses_the_predicted_match_price():
    season = sorted(_season(), key=lambda m: m.date)
    preds, _ = wf._collect_oos_predictions(season, min_train=24, refit_every=5)
    tampered = season[:-1] + [dataclasses.replace(season[-1], market_home_rate=9.0, market_away_rate=0.1)]
    preds2, _ = wf._collect_oos_predictions(tampered, min_train=24, refit_every=5)
    assert preds[wf.MARKET_MODEL][-1] == preds2[wf.MARKET_MODEL][-1]


def test_walk_forward_warm_up_never_sees_the_first_forecast_day():
    # A warm-up match played on the first forecast day is a same-day result: it must not move that day's forecasts.
    season = sorted(_season(with_market=False), key=lambda m: m.date)
    season[23] = dataclasses.replace(season[23], date=season[24].date)
    preds, outcomes = wf._collect_oos_predictions(season, min_train=24, refit_every=5)
    tampered = list(season)
    tampered[23] = dataclasses.replace(season[23], home_goals=7.0, away_goals=0.0)
    preds2, _ = wf._collect_oos_predictions(tampered, min_train=24, refit_every=5)
    assert len(outcomes) == len(season) - 24
    for model in wf.active_models(season):
        assert preds[model][0] == preds2[model][0], model


def test_pool_learner_finds_dominant_model_and_accepts_mappings():
    rng = np.random.default_rng(0)
    n = 1500
    logit = rng.normal(0, 0.7, (n, 3))
    truth = np.exp(logit) / np.exp(logit).sum(1, keepdims=True)
    y = [int(rng.choice(3, p=p)) for p in truth]
    flat = [[1 / 3] * 3] * n
    w = fit_log_pool_weights([truth.tolist(), flat, flat], y, metric="rps", l2=0.0)
    assert w[0] > 0.85  # a flat model only tempers; it never earns real weight
    d = fit_log_pool_weights({"good": truth.tolist(), "flat": flat}, y, l2=0.0)
    assert set(d) == {"good", "flat"} and d["good"] > 0.85
    # A strong ridge keeps the weights at the prior, not at uniform.
    w = fit_log_pool_weights([truth.tolist(), flat], y, l2=100.0, prior=[0.2, 0.8])
    assert w == pytest.approx([0.2, 0.8], abs=0.02)


def test_sharp_price_weight_is_not_diluted_by_elo():
    from quantfoot.config import DEFAULT_CONFIG
    from quantfoot.predictor import MatchForecastInput, predict_match

    res = predict_match(MatchForecastInput(home="A", away="B", home_xg=1.9, away_xg=0.8, home_elo=1950,
                                           away_elo=1650, elo_weight=0.15, sharp_1x2_odds=(2.6, 3.3, 2.8)))
    used = res["ensemble_weights_used"]
    assert used["sharp_market"] == pytest.approx(DEFAULT_CONFIG.fusion.market_weight, abs=1e-3)
    assert sum(used.values()) == pytest.approx(1.0, abs=1e-3)
    # The model is far more bullish on the home side than the price; the forecast stays near the price.
    assert abs(res["calibrated_1x2"]["home"] - res["market_1x2"]["home"]) < 0.06


def test_open_matchday_uses_played_match_prices_for_unpriced_fixtures():
    from quantfoot.data import open_matchday as om

    played = _season(with_market=False)  # goals are always 1-1: only the prices reveal S > W

    def price(m):
        if m.home == "S" or m.away == "W":
            return (1.9, 3.6, 4.2)
        if m.away == "S" or m.home == "W":
            return (4.2, 3.6, 1.9)
        return (2.5, 3.2, 3.0)

    odds_map = {(m.date.isoformat(), m.home, m.away): {"sharp_1x2_odds": price(m)} for m in played}
    obs = om.attach_played_match_prices(played, odds_map, 2.6)
    assert market_coverage(obs) == 1.0
    fx = om.OpenMatchdayFixture(gw=None, date="2026-01-10", time="15:00", home="S", away="W")
    out = om.forecast_from_league_data("TST", "Test", "2526", obs, {}, {"goals_per_match": 2.6}, [fx],
                                       auto_calibrate=False)
    forecast = next(v for v in out["fixtures"][0].values() if isinstance(v, dict) and "sources" in v)
    assert "market_ratings" in forecast["sources"]
    assert forecast["1x2"]["home"] > forecast["1x2"]["away"]


def test_score_grid_keeps_the_fused_1x2_and_over25():
    """Two goal rates cannot hit three outcome probabilities; the raked grid must reproduce them exactly."""
    from quantfoot.models.probability_fusion import devig_power
    from quantfoot.predictor import MatchForecastInput, _rake_matrix, predict_match

    odds, ou = (2.10, 3.40, 3.80), (1.90, 1.95)
    res = predict_match(MatchForecastInput(home="H", away="A", home_xg=1.5, away_xg=1.1,
                                           sharp_1x2_odds=odds, sharp_ou25_odds=ou, market_weight=0.97))
    mkt = devig_power(odds)
    final = res["markets"]["1x2"]
    assert abs(final["draw"] - mkt[1]) < 0.002          # the price's draw survives (was 0.274 against 0.283)
    assert abs(final["home"] - mkt[0]) < 0.005
    assert abs(res["markets"]["over_under"]["2.5"]["over"] - devig_power(ou)[0]) < 0.01

    grid = [[0.1, 0.05, 0.02], [0.1, 0.2, 0.05], [0.1, 0.2, 0.18]]
    raked = _rake_matrix(grid, (0.5, 0.3, 0.2), 0.4)
    home = sum(raked[h][a] for h in range(3) for a in range(3) if h > a)
    draw = sum(raked[h][a] for h in range(3) for a in range(3) if h == a)
    over = sum(raked[h][a] for h in range(3) for a in range(3) if h + a >= 3)
    assert abs(home - 0.5) < 1e-6 and abs(draw - 0.3) < 1e-6 and abs(over - 0.4) < 1e-6


def test_half_time_grid_has_no_low_score_correction():
    from quantfoot.models.xg_dixon_coles import derive_match_markets

    with_rho = derive_match_markets(1.4, 1.1, rho=-0.10)["first_half"]["1x2"]["draw"]
    without = derive_match_markets(1.4, 1.1, rho=0.0)["first_half"]["1x2"]["draw"]
    assert abs(with_rho - without) < 1e-12          # half-time ignores the full-time rho
