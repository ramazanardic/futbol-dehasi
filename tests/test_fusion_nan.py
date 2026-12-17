import math

import pytest

from quantfoot.models.probability_fusion import log_opinion_pool


def test_broken_source_is_dropped_not_turned_into_a_probability(caplog):
    good = [0.5, 0.3, 0.2]
    fused = log_opinion_pool([good, [math.nan, 0.5, 0.5]], [0.5, 0.5])
    assert fused == pytest.approx(good)  # eskiden NaN 1e-12 olup ev olasılığını sıfıra çekiyordu
    assert "bozuk" in caplog.text
    assert log_opinion_pool([[0.6, 0.4], [math.inf, 0.1], [0.4, -0.1]], [1, 1, 1]) == pytest.approx([0.6, 0.4])


def test_all_sources_broken_raises():
    with pytest.raises(ValueError):
        log_opinion_pool([[math.nan] * 3, [math.nan] * 3])
    with pytest.raises(ValueError):  # geçerli kaynağın ağırlığı sıfır
        log_opinion_pool([[0.5, 0.5], [math.nan, 0.5]], [0.0, 1.0])


def test_valid_pool_unchanged():
    a, b = [0.5, 0.3, 0.2], [0.4, 0.4, 0.2]
    fused = log_opinion_pool([a, b], [0.5, 0.5])
    raw = [math.sqrt(x * y) for x, y in zip(a, b)]
    assert fused == pytest.approx([r / sum(raw) for r in raw])
