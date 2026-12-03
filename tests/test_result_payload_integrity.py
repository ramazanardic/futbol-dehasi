"""Incomplete provider scores must not be fabricated or block valid matches."""

import pytest

from quantfoot.data.nesine import parse_results


def _result(code, scores, status="MS"):
    return {"C": code, "ST": status, "ES": scores}


VALID = _result(2, [{"T": 2, "H": 0, "A": 0}, {"T": 3, "H": 1, "A": 0}])


@pytest.mark.parametrize("bad_half", [
    {"T": 2, "H": 0},
    {"T": 2, "A": 0},
    {"T": 2, "H": None, "A": 0},
    {"T": 2, "H": "?", "A": 0},
    {"T": 2, "H": -1, "A": 0},
    {"T": 2, "H": 0.5, "A": 0},
    {"T": 2, "H": False, "A": 0},
])
def test_bad_half_remains_ungraded_without_losing_next_match(bad_half):
    first = _result(1, [bad_half, {"T": 3, "H": 1, "A": 0}])
    out = parse_results({"d": [first, VALID]})
    assert out[1] == {"completed": False, "status": "MS"}
    assert out[2] == {"completed": True, "status": "MS", "ht": [0, 0], "ft90": [1, 0]}


@pytest.mark.parametrize("scores", [42, {"T": 2, "H": 0, "A": 0}, [None, "unparseable"]])
def test_malformed_score_collection_does_not_abort_day(scores):
    assert parse_results({"d": [_result(1, scores), VALID]})[2]["completed"]


def test_malformed_explicit_regulation_record_does_not_use_fallback():
    item = _result(1, [{"T": 2, "H": 0, "A": 0}, {"T": 3, "H": 2}, {"T": 1, "H": 2, "A": 1}])
    assert not parse_results({"d": [item]})[1]["completed"]


def test_halftime_cannot_exceed_regulation_and_conflicting_scores_stay_ungraded():
    impossible = _result(1, [{"T": 2, "H": 2, "A": 0}, {"T": 3, "H": 0, "A": 0}])
    conflict = _result(3, [{"T": 2, "H": 0, "A": 0}, {"T": 2, "H": 1, "A": 0},
                           {"T": 3, "H": 2, "A": 0}])
    out = parse_results({"d": [impossible, VALID, conflict]})
    assert not out[1]["completed"] and out[2]["completed"] and not out[3]["completed"]


@pytest.mark.parametrize("status", ["MS", "UZT", "PEN"])
def test_final_score_only_is_a_fallback_for_ordinary_full_time(status):
    item = _result(1, [{"T": 2, "H": "0", "A": "0"}, {"T": 1, "H": "2", "A": "1"}], status=status)
    assert parse_results({"d": [item]})[1]["completed"] == (status == "MS")


@pytest.mark.parametrize("duplicate_in_one_day", [False, True])
def test_conflicting_nesine_results_stay_ungraded_across_calendar_days(monkeypatch, duplicate_in_one_day):
    from quantfoot.data import nesine

    late = _result(2, [{"T": 2, "H": 0, "A": 0}, {"T": 3, "H": 0, "A": 1}])
    payloads = ([{"d": [VALID, late]}, {"d": [VALID]}] if duplicate_in_one_day
                else [{"d": [VALID]}, {"d": [late]}])
    values = iter(payloads)

    class Response:
        def raise_for_status(self):
            pass

        def json(self):
            return next(values)

    monkeypatch.setattr(nesine.requests, "get", lambda *args, **kwargs: Response())
    result = nesine.fetch_results(["2026-12-02", "2026-12-03"], strict=True)[2]
    assert not result["completed"]
    assert result["result_conflict"] is True


def test_ordinary_finish_cannot_have_two_different_full_time_scores():
    fixture = _result(1, [{"T": 2, "H": 0, "A": 0}, {"T": 3, "H": 0, "A": 1}, {"T": 1, "H": 1, "A": 0}])
    assert not parse_results({"d": [fixture]})[1]["completed"]
