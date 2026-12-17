import numpy as np
import pytest

from quantfoot.markets import tail_goals, yuksek_oran_modeli
from quantfoot.markets.goal_markets import asian_total, goal_probability
from quantfoot.markets.omni_markets import compute_omni_markets


@pytest.mark.parametrize("line,correct", [(2.25, .25/.70), (2.75, .125/.875)])
def test_asian_total_uses_pooled_stake_not_average_conditional_share(line, correct):
    ft = np.zeros((4, 4))
    ft[0, 0], ft[1, 1], ft[2, 1] = .15, .60, .25
    joint = np.zeros((4, 4, 4, 4))
    joint[0, 0] = ft
    assert 1 / asian_total(joint, line).fair_odds == pytest.approx(correct)
    assert tail_goals.matrix_over_probability(ft, line) == pytest.approx(correct)


def test_strict_score_rake_rejects_incompatible_anchors():
    prior = np.ones((8, 8))
    with pytest.raises(ValueError, match="residual"):
        tail_goals.rake_score_matrix_to_markets(prior, ou_lines=[(1.5, .4), (2.5, .7)], strict=True)


def test_strict_score_rake_accepts_compatible_anchors():
    prior = np.ones((8, 8))
    result = tail_goals.rake_score_matrix_to_markets(prior, ou_lines=[(1.5, .7), (2.5, .4)], strict=True)
    assert tail_goals.matrix_over_probability(result, 1.5) == pytest.approx(.7, abs=1e-8)
    assert tail_goals.matrix_over_probability(result, 2.5) == pytest.approx(.4, abs=1e-8)


def test_omni_joint_keeps_the_given_full_time_matrix_and_reads_markets_from_it():
    ft = np.zeros((15, 15))
    ft[0, 0], ft[1, 0] = .8, .2
    market = compute_omni_markets(1.6, 1.1, ft_matrix=ft, strict=True)
    assert market.ft_1x2["1"] == pytest.approx(.2, abs=1e-4)
    assert market.ft_1x2["1"] == pytest.approx(goal_probability("MS 1", market.joint), abs=.00005)
    assert market.ht_ou["İY 0.5 Üst"] == pytest.approx(goal_probability("İY 0.5 Üst", market.joint), abs=.00005)
    # A 1-0 can only be 0-0 or 1-0 at half time, so İY 0.5 Üst <= MS 1.
    assert 0.0 < market.ht_ou["İY 0.5 Üst"] < .2


def test_omni_strict_rejects_mass_the_half_table_cannot_hold():
    ft = np.zeros((15, 15))
    ft[0, 0], ft[12, 0] = .9, .1
    with pytest.raises(ValueError, match="residual"):
        compute_omni_markets(1.6, 1.1, ft_matrix=ft, strict=True)


def test_special_calibration_cannot_make_exact_draws_more_likely_than_any_draw():
    out = yuksek_oran_modeli.predict_markets(1.0, 2.5, division="E0")
    ft_draw = sum(out["İY/MS"][f"İY/MS {r}/0"] for r in (0,1,2))
    listed_ft_draws = sum(out["Skor"][f"Skor {n}-{n}"] for n in range(5))
    assert listed_ft_draws <= ft_draw + .00005
    ht_draw = sum(out["İY/MS"][f"İY/MS 0/{r}"] for r in (0,1,2))
    listed_ht_draws = sum(out["İY Skor"][f"İY Skor {n}-{n}"] for n in range(3))
    assert listed_ht_draws <= ht_draw + .00005


@pytest.mark.parametrize("rate", [float("nan"), float("inf"), 0.0])
def test_special_prediction_does_not_return_nan_or_use_zero_rates(rate):
    with pytest.raises(ValueError, match="rates"):
        yuksek_oran_modeli.predict_markets(rate, 1.4)
