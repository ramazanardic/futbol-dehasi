import math

import pytest

from quantfoot.coupons.system_builder import SystemLeg, build_capital_shield_plan
from quantfoot.strategy.kelly import adaptive_kelly_stake, baker_mchale_kelly_fraction, kelly_fraction


def _legs():
    return [SystemLeg(str(i), str(i), "sample", 1.40, .80) for i in range(3)]


@pytest.mark.parametrize("kwargs", [{"bankroll_tl": math.inf}, {"step_tl": 0}, {"drawdown_pct": math.nan}])
def test_capital_shield_bad_configuration_fails_closed(kwargs):
    assert build_capital_shield_plan(_legs(), **kwargs).tickets == ()


@pytest.mark.parametrize("value", [math.nan, math.inf, 1.01])
def test_capital_shield_drops_invalid_probability(value):
    legs = _legs()
    legs[-1] = SystemLeg("2", "2", "sample", 1.40, value)
    assert build_capital_shield_plan(legs).tickets == ()


def test_capital_shield_does_not_round_up_through_per_ticket_cap_or_offer_zero():
    amount = 333.20
    plan = build_capital_shield_plan(_legs(), bankroll_tl=amount)
    assert 0 < plan.tickets[0].stake_tl <= (.03 * amount)
    assert build_capital_shield_plan(_legs(), bankroll_tl=.10).tickets == ()


def test_kelly_invalid_inputs_are_zero_and_extreme_valid_inputs_remain_finite():
    assert kelly_fraction(1.1, 2) == 0
    assert kelly_fraction(.7, math.inf) == 0
    assert baker_mchale_kelly_fraction(.7, 2, prob_std=math.nan) == 0
    assert baker_mchale_kelly_fraction(.7, 1e300, prob_std=.02) == pytest.approx(.03)


def test_adaptive_invalid_risk_and_subcent_amount_are_not_allowed():
    assert not adaptive_kelly_stake(.9, 2, daily_pnl=math.nan)["allowed"]
    result = adaptive_kelly_stake(.9, 2, bankroll=.10)
    assert not result["allowed"]
    assert result["stake_amount"] == result["stake_fraction"] == 0
