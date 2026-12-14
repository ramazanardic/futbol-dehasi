from datetime import date, timedelta
import math

import pytest

from quantfoot.models.timesfm_signal import forecast_signal, histories
from quantfoot.models.xg_dixon_coles import MatchObservation
from timesfm_shadow import blend, candidate, losses


def sample():
    day = date(2025, 1, 1)
    return [MatchObservation("A", "B", float(i % 3), 1., day + timedelta(days=i))
            for i in range(30)]


def test_history_cutoff_and_order():
    rows = sample()
    day = rows[25].date
    s = histories(rows[::-1], "A", "B", day, context=24, minimum=24)
    assert s[0] == [m.home_goals for m in rows[1:25]]
    assert s[1] == s[0]
    assert s[2] == s[3] == [1.] * 24
    assert histories(rows, "A", "B", rows[23].date, minimum=24) is None


def test_missing_xg_and_neutral_and_duplicates():
    rows = sample()
    cutoff = date(2026, 1, 1)
    assert histories(rows, "A", "B", cutoff, target="xg") is None
    assert histories(rows, "B", "A", cutoff) is None
    with pytest.raises(ValueError, match="Duplicate"):
        histories(rows + [rows[0]], "A", "B", cutoff)


class FakeBackend:
    def forecast(self, series):
        return [2., 4., 1., 3.], [0.] * 4, [5.] * 4


def test_signal_and_probability_consistency():
    s = forecast_signal([[1.]] * 4, FakeBackend())
    assert (s.home_rate, s.away_rate) == (3., 2.)
    p = candidate(s.home_rate, s.away_rate)
    q = blend(p, candidate(1., 1.))
    assert math.isclose(sum(q["1x2"]), 1.)
    assert 0 <= q["over_5.5"] <= q["over_2.5"] <= 1
    assert all(math.isfinite(v) for v in losses(q, 4, 2).values())


def test_invalid_backend():
    class Invalid:
        def forecast(self, series):
            return [float("nan")] * 4, [0.] * 4, [1.] * 4
    with pytest.raises(ValueError, match="Nonfinite"):
        forecast_signal([[1.]] * 4, Invalid())
