import math

import pytest

from quantfoot.strategy.kelly import adaptive_kelly_stake, baker_mchale_kelly_fraction, kelly_fraction


def test_kelly_invalid_inputs_are_zero_and_extreme_valid_inputs_remain_finite():
    assert kelly_fraction(1.1, 2) == 0
    assert kelly_fraction(.7, math.inf) == 0
    assert baker_mchale_kelly_fraction(.7, 2, prob_std=math.nan) == 0
    assert baker_mchale_kelly_fraction(.7, 1e300, prob_std=.02, max_stake=.02) == pytest.approx(.02)
    assert 0 < baker_mchale_kelly_fraction(.7, 1e300, prob_std=.02) <= 1


def test_adaptive_invalid_risk_and_subcent_amount_are_not_allowed():
    assert not adaptive_kelly_stake(.9, 2, daily_pnl=math.nan)["allowed"]
    result = adaptive_kelly_stake(.9, 2, bankroll=.04)
    assert not result["allowed"]
    assert result["stake_amount"] == result["stake_fraction"] == 0
