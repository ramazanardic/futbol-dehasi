import numpy as np
import pytest

from quantfoot.evaluation import joint_score_experiment as js


def test_one_week_keeps_point_estimate_without_inference():
    assert js.week_block_delta([-.1, -.4], ["same", "same"]) == {
        "delta": -.25, "low95": None, "high95": None, "weeks": 1,
    }


def test_sampling_floor_counts_weeks_not_rows():
    report = js.week_block_delta(np.tile([-.1, .3], 500), np.arange(1000) % 7)
    assert report["weeks"] == 7
    assert report["low95"] is report["high95"] is None


def test_equal_block_means_do_not_invent_certainty():
    # Each week has within-block variation, but resampling whole weeks cannot express it.
    widths = range(1, 9)
    report = js.week_block_delta(
        [x for n in widths for x in [-1., 1.] * n],
        [i for i, n in enumerate(widths) for _ in range(2 * n)],
    )
    assert report == {"delta": 0., "low95": None, "high95": None, "weeks": 8}


def test_varying_eight_weeks_get_weighted_reproducible_interval():
    estimates = np.arange(8, dtype=float)
    sizes = np.arange(1, 9)
    deltas, weeks = np.repeat(estimates, sizes), np.repeat(np.arange(8), sizes)
    report = js.week_block_delta(deltas, weeks, seed=1)
    assert report == js.week_block_delta(deltas, weeks, seed=1)
    assert report["delta"] == pytest.approx(np.average(estimates, weights=sizes))
    assert report["low95"] < report["delta"] < report["high95"]


@pytest.mark.parametrize("delta,weeks", [
    ([], []),
    ([1, 2], [1]),
    ([[1], [2]], [[1], [2]]),
    ([1, float("nan")], [1, 2]),
    ([1, float("inf")], [1, 2]),
    ([1, 2], [1, float("nan")]),
    ([1, 2], [1, None]),
    ([1, 2], ["", "2026-01"]),
    ([1, 2], [np.datetime64("2026-01-01"), np.datetime64("NaT", "D")]),
])
def test_invalid_inputs_fail_explicitly(delta, weeks):
    with pytest.raises(ValueError):
        js.week_block_delta(delta, weeks)


@pytest.mark.parametrize("draws", [0, -1, 2.5, True])
def test_invalid_draw_count_fails_explicitly(draws):
    with pytest.raises(ValueError):
        js.week_block_delta([.3], ["one"], draws=draws)
