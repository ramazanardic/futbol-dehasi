from dataclasses import replace
import math

import pytest

from quantfoot.strategy.accumulator_policy import Leg, PolicyConfig, allocate_budget, evaluate_coupon, round_stake


@pytest.mark.parametrize("fill", [False, True])
def test_accumulator_rejects_invalid_risk_configuration_without_suggesting_stake(fill):
    c = evaluate_coupon([Leg("one", "MS 1", 1.5, .8)])
    assert allocate_budget([c], math.inf, fill_budget=fill) == [0]
    assert allocate_budget([c], 1000, PolicyConfig(stake_step=0), fill_budget=fill) == [0]
    assert allocate_budget([replace(c, prob=1.1)], 1000, fill_budget=fill) == [0]


def test_stake_rounding_cannot_exceed_actual_limit():
    assert round_stake(4.9999999999, 5, 0) == 0
    assert round_stake(.3, .1, 0) == pytest.approx(.3)
