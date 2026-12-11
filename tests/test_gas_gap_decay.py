"""GAS modelleri: tahmin anında da maçlar arası sönümleme uygulanır (güncellemeyle aynı)."""

import datetime as dt

import pandas as pd

from quantfoot.models.dynamic_gas_poisson import DynamicGASPoissonModel
from quantfoot.models.gas_poisson import GASPoissonModel
from quantfoot.models.xg_dixon_coles import MatchObservation


def _season(start: dt.date) -> list[MatchObservation]:
    out = []
    for i in range(30):
        d = start + dt.timedelta(days=7 * i)
        out.append(MatchObservation(date=d, home="Strong", away="Weak", home_goals=3, away_goals=0))
        out.append(MatchObservation(date=d, home="Mid", away="Other", home_goals=1, away_goals=1))
    return out


def test_dynamic_forecast_uses_the_same_decay_as_update():
    obs = _season(dt.date(2025, 8, 1))
    gas = DynamicGASPoissonModel().fit(obs)
    later = obs[-1].date + dt.timedelta(days=21)
    predicted = gas.predict_match("Strong", "Weak", match_date=later)
    pre = gas.update(MatchObservation(date=later, home="Strong", away="Weak", home_goals=1, away_goals=1))
    assert (predicted["lambda_home"], predicted["lambda_away"]) == pre


def test_dynamic_long_break_pulls_ratings_toward_average():
    gas = DynamicGASPoissonModel().fit(_season(dt.date(2025, 8, 1)))
    stale = gas.expected_goals("Strong", "Weak")
    next_season = gas.expected_goals("Strong", "Weak", match_date=dt.date(2026, 8, 1))
    assert next_season[0] < stale[0] and next_season[1] > stale[1]
    # Tarih verilmezse eski davranış korunur.
    assert gas.expected_goals("Strong", "Weak", match_date=None) == stale


def test_static_gas_forecast_matches_update_after_break():
    gas = GASPoissonModel(offseason_days=60, offseason_reversion=0.8)
    day = pd.Timestamp("2025-08-01")
    for i in range(20):
        gas.update("Strong", "Weak", 3, 0, match_date=day + pd.Timedelta(days=7 * i))
    later = day + pd.Timedelta(days=7 * 19 + 120)
    with_date = gas.expected_goals("Strong", "Weak", match_date=later)
    assert with_date[0] < gas.expected_goals("Strong", "Weak")[0]
    gas._apply_offseason_reversion("Strong", later)
    gas._apply_offseason_reversion("Weak", later)
    assert gas.expected_goals("Strong", "Weak") == with_date
