import numpy as np
import pandas as pd
import pytest

from quantfoot.models.kalman import KalmanPoissonModel


@pytest.mark.parametrize("floor", [.01, .025, .04])
def test_light_match_does_not_inflate_posterior_at_configured_floor(floor):
    model = KalmanPoissonModel(p0=floor, p_min=floor, q_match=0)
    model.update("A", "B", 1, 1, comp_weight=.25)
    assert (model.p_att["A"], model.p_def["A"], model.p_att["B"], model.p_def["B"]) == (floor,) * 4


def test_match_weight_changes_information_not_units():
    def fit(weight):
        m = KalmanPoissonModel()
        before = m.expected_goals("A", "B")[0]
        m.update("A", "B", 3, 0, comp_weight=weight, neutral=True)
        assert m.p_min <= m.p_att["A"] < m.p0
        return m.att["A"], m.p_att["A"], before

    low, var_low, _ = fit(.25)
    high, var_high, _ = fit(1)
    assert -.08 < low < high
    assert var_high < var_low


@pytest.mark.parametrize("neutral", [True, False])
def test_cross_league_update_uses_the_forecast_intensity(neutral):
    m = KalmanPoissonModel(q_match=0)
    m.update("Home", "H2", 1, 1, div="E0")
    m.update("Away", "A2", 1, 1, div="E2")
    m.div_mu0.update(E0=.45, E2=-.2)
    m.div_hfa["E0"] = .40
    lam, mu = m.expected_goals("Home", "Away", neutral=neutral)
    before = m.att.copy(), m.defn.copy(), m.div_mu0.copy(), m.div_hfa.copy()
    m.update("Home", "Away", lam, mu, neutral=neutral)
    assert m.att == pytest.approx(before[0])
    assert m.defn == pytest.approx(before[1])
    assert m.div_mu0 == pytest.approx(before[2])
    assert m.div_hfa == pytest.approx(before[3])
    assert m.last_div["Home"] == "E0" and m.last_div["Away"] == "E2"


def test_default_environment_is_learned_without_league_labels():
    m = KalmanPoissonModel(k_mu0=.02)
    x0 = m.expected_goals("A", "B", neutral=True)
    m.update("C", "D", 3, 3, neutral=True)
    x1 = m.expected_goals("A", "B", neutral=True)
    assert x1[0] > x0[0] and x1[1] > x0[1]
    assert "_default" not in m.div_hfa


def test_bad_optional_stats_are_missing_and_bad_goals_do_not_change_state():
    m, control = KalmanPoissonModel(), KalmanPoissonModel()
    with pytest.raises(ValueError):
        m.update("A", "B", np.nan, 0)
    with pytest.raises(ValueError):
        m.update("A", "B", 1, 1, comp_weight=np.inf)
    with pytest.raises(ValueError):
        m.update("A", "A", 1, 1)
    assert not m.att and not m.div_mu0
    m.update("A", "B", 2, 1, hxg=np.nan, axg=-.1, hsot=np.inf, asot=-1)
    control.update("A", "B", 2, 1)
    assert m.att == pytest.approx(control.att)
    assert m.defn == pytest.approx(control.defn)
    assert np.isfinite(m.predict_1x2("A", "B")).all()


def test_zero_goal_grid_and_stale_update_do_not_break_state():
    m = KalmanPoissonModel()
    assert np.array_equal(m.score_matrix("A", "B", max_goals=0), [[1.]])
    d = pd.Timestamp("2026-01-02")
    m.update("A", "B", 1, 1, match_date=d)
    before = m.att.copy()
    with pytest.raises(ValueError):
        m.update("A", "C", 3, 0, match_date=d - pd.Timedelta(days=1))
    assert m.att == before and "C" not in m.last_date
