from datetime import date, timedelta
import math

import pytest

from quantfoot.models.timesfm_signal import forecast_signal, histories
from quantfoot.models.xg_dixon_coles import MatchObservation
from timesfm_shadow import blend, candidate, losses, form_ratio, load, verified_xg, block_intervals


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


def test_verified_xg_requires_same_score_and_unambiguous_values():
    row = dict(div="E0", ev_fd="A", dep_fd="B", tarih="2026-01-02", hg=2, ag=1, ev_xg=1.5, dep_xg=0.7)
    idx = verified_xg([row])
    assert idx[("E0", date(2026, 1, 1), "A", "B", 2, 1)] == (1.5, 0.7)
    assert ("E0", date(2026, 1, 1), "A", "B", 0, 1) not in idx
    assert not verified_xg([row, dict(row, ev_xg=3.0)])


def test_half_data_and_scope(tmp_path):
    csv = tmp_path / "matches.csv"
    csv.write_text("Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway\n"
                   "E0,2026-01-01,A,B,3,2,1,2\n"
                   "E0,2026-01-02,A,B,1,0,2,0\n"
                   "E0,2026-01-03,A Women,B Women,1,0,0,0\n")
    start, end = date(2026, 1, 1), date(2026, 2, 1)
    audit = {}
    a = load(csv, "E0", start, end, target="first_half", audit=audit)
    b = load(csv, "E0", start, end, target="second_half")
    assert len(a) == len(b) == 1
    assert (a[0].home_goals, a[0].away_goals) == (1, 2)
    assert (b[0].home_goals, b[0].away_goals) == (2, 0)
    assert audit["missing_half_dates"] == [date(2026, 1, 2)]


def test_form_control_and_bootstrap():
    assert form_ratio(2, 2) == 1
    assert form_ratio(10, 1) == 1.3
    assert form_ratio(0, 3) == 0.7
    blocks = {((2026, i), "metric"): [-0.1, -0.1] for i in range(1, 11)}
    assert block_intervals(blocks)["metric"]["ci95"] == pytest.approx([-0.1, -0.1])
    assert block_intervals({((2026, 1), "metric"): [-1]})["metric"]["ci95"] is None
