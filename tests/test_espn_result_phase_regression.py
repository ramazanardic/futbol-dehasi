from unittest.mock import Mock

import pytest

from quantfoot.evaluation import settlement as s


def _side(side, parts, score=None):
    return {"homeAway": side, "linescores": parts, "score": score}


def _result(monkeypatch, name, home, away, *, detail="Arbitrary ESPN detail", **status):
    comp = {"status": {"type": {"name": name, "detail": detail, "completed": True, **status}},
            "competitors": [home, away]}
    teams = [{"homeAway": side, "statistics": [{"name": "wonCorners", "displayValue": "6"}]}
             for side in ("home", "away")]
    response = Mock(status_code=200)
    response.json.return_value = {"header": {"competitions": [comp]}, "boxscore": {"teams": teams}}
    monkeypatch.setattr(s.requests, "get", Mock(return_value=response))
    return s.fetch_espn_result("123")


def _parts(*scores):
    return [{"displayValue": str(score)} for score in scores]


@pytest.mark.parametrize("phase", ["STATUS_ABANDONED", "STATUS_FORFEIT", "STATUS_POSTPONED", None])
def test_completed_flag_without_settleable_phase_remains_pending(monkeypatch, phase):
    result = _result(monkeypatch, phase, _side("home", _parts(0, 1)), _side("away", _parts(0, 1)))
    assert result["completed"] is False
    assert s.settle_result("İY Skor 0-0 & Skor 1-1", result) is None


def test_missing_first_half_never_fabricates_zero_but_explicit_ft_survives(monkeypatch):
    result = _result(monkeypatch, "STATUS_FULL_TIME",
                     _side("home", [{}, *_parts(1)], "1"), _side("away", _parts(0, 1), "1"))
    assert result["ft90"] == [1, 1] and result.get("ht") is None
    assert s.settle_result("İY Skor 0-0 & Skor 1-1", result) is None
    assert s.settle_result("Skor 1-1", result) is s.BetResult.WIN


@pytest.mark.parametrize("phase", ["STATUS_FINAL_AET", "STATUS_FINAL_PEN"])
def test_extra_time_uses_labelled_regulation_periods_not_match_totals(monkeypatch, phase):
    home = _side("home", [{"period": 3, "value": 2.0}, {"period": 2, "value": 1.0},
                          {"period": 1, "value": 0.0}], "3")
    away = _side("away", [{"period": 1, "value": 1.0}, {"period": 2, "value": 0.0},
                          {"period": 3, "value": 0.0}], "1")
    result = _result(monkeypatch, phase, home, away, detail="After Extra Time")
    assert (result["ht"], result["ft90"]) == ([0, 1], [1, 1])
    assert s.settle_result("İY Skor 0-1 & Skor 1-1", result) is s.BetResult.WIN
    assert s.settle_result("Korner 10.5 Üst", result) is None
    assert "corners" not in result


def test_conflicting_observed_totals_leave_result_pending(monkeypatch):
    result = _result(monkeypatch, "STATUS_FULL_TIME",
                     _side("home", _parts(1, 1), "1"), _side("away", _parts(0, 1), "1"))
    assert result["completed"] is False
    assert result["result_conflict"] is True


def test_historical_void_and_extra_time_display_aliases_do_not_grade_bad_inputs():
    assert s.settle_result("Skor 1-1", {"status": "Abandoned", "completed": True, "ft90": [1, 1]}) is None
    for alias in ("After Extra Time", "After Penalties", "STATUS_FINAL_PEN"):
        result = {"status": alias, "completed": True, "ft90": [1, 1], "corners": [6, 6]}
        assert s.settle_result("Korner 10.5 Üst", result) is None


def test_invalid_boxscore_count_is_not_rounded():
    data = {"boxscore": {"teams": [
        {"homeAway": "home", "statistics": [{"name": "wonCorners", "displayValue": "6.5"}]},
        {"homeAway": "away", "statistics": [{"name": "wonCorners", "displayValue": "6"}]},
    ]}}
    assert s.parse_espn_boxscore(data) == {}

def test_team_count_archive_requires_both_sides_and_consistency():
    teams = [
        {"homeAway": "home", "statistics": [
            {"name": "totalShots", "displayValue": "17"},
            {"name": "shotsOnTarget", "value": 3.0},
            {"name": "totalPasses", "displayValue": "535"},
        ]},
        {"homeAway": "away", "statistics": [
            {"name": "totalShots", "displayValue": "9"},
            {"name": "shotsOnTarget", "value": 3.0},
            {"name": "totalShots", "displayValue": "10"},
        ]},
    ]
    stats = s.parse_espn_boxscore({"boxscore": {"teams": teams}})
    assert stats == {"shots_on_target": [3, 3], "stats_source": "espn"}
