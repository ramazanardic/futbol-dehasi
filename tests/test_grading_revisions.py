import json

import pytest

import sonuc_defteri as sd
from quantfoot.evaluation.leg_grading import early_decide, grade_outcome
from quantfoot.evaluation.settlement import BetResult


@pytest.mark.parametrize("phase", ["After Extra Time", "STATUS_FINAL_PEN", "After Penalties", None])
def test_never_use_unmarked_total_as_regulation_for_score_or_dnb(phase):
    result = {"state": "bitti", "status": phase, "ht": [0, 0], "ft": [2, 1]}
    assert grade_outcome({"name": "Skor 2-1"}, result) is None
    assert grade_outcome({"name": "DNB 1"}, result) is None


def test_unsupported_live_stat_market_does_not_read_goal_counter():
    p = {"market": "Ev Sahibi 3,5 Korner Alt/Üst", "name": "Ev Korner 3.5 Alt", "sel": "3,5 Alt"}
    r = {"state": "canlı", "score": [4, 0], "minute": 65, "corners": [2, 1]}
    assert early_decide(p, r) is None


def test_conflicting_line_does_not_grade_final_or_live():
    p = {"market": "Alt/Üst", "name": "2.5 Üst", "sel": "3.5 Üst"}
    assert grade_outcome(p, {"state": "bitti", "status": "FT", "ht": [1, 0], "ft90": [2, 1]}) is None
    assert early_decide(p, {"state": "canlı", "score": [2, 1], "minute": 65}) is None


def _official(ft, *, corners=None):
    result = {"state": "bitti", "completed": True, "status": "MS", "ht": [1, 0], "ft90": ft,
              "result_source": "Nesine", "home": "A", "away": "B", "kickoff_iso": "2026-12-04T12:00:00+00:00"}
    if corners is not None:
        result["corners"] = corners
    return result


def test_unknown_auxiliary_phase_does_not_certify_regulation_stats():
    official = _official([1, 1])
    observed = {"state": "bitti", "status": None, "ft90": [1, 1], "ht": [1, 0], "corners": [9, 9]}
    assert "corners" not in sd.merge_tracking_result(observed, official)
    assert sd.merge_tracking_result({**observed, "status": "FT"}, official)["corners"] == [9, 9]


def test_verified_revision_without_stats_retracts_and_later_regrades(tmp_path):
    leg = {"name": "Korner 10.5 Üst", "code": 12, "home": "A", "away": "B", "odds": 2.0,
           "ko": "2026-12-04T12:00:00+00:00"}
    slip = {"id": "x", "legs": [leg]}
    first = sd.grade_coupons([slip], {12: _official([2, 1], corners=[6, 6])})
    assert sd.append_ledger(tmp_path, first) == 1
    assert len(sd.read_ledger(tmp_path)) == 1
    assert leg["settlement"] == "win"

    retraction = sd.grade_coupons([slip], {12: _official([1, 1])})
    assert slip["status"] == "açık" and "settlement" not in leg
    assert sd.append_ledger(tmp_path, retraction) == 1
    assert sd.append_ledger(tmp_path, retraction) == 0
    assert sd.read_ledger(tmp_path) == []
    assert sd.append_ledger(tmp_path, first) == 0  # no stale replay after retraction
    audit_path = sd.ledger_path(tmp_path).with_name("bacak_duzeltmeleri.jsonl")
    audit = json.loads(audit_path.read_text().splitlines()[0])
    assert audit["previous"]["settlement"] == "win"

    refreshed = sd.grade_coupons([slip], {12: _official([1, 1], corners=[5, 5])})
    assert sd.append_ledger(tmp_path, refreshed) == 1
    assert sd.read_ledger(tmp_path)[0]["settlement"] == BetResult.LOSS.value


def _parsed_regulation_only(home, away):
    from quantfoot.data.nesine import parse_results

    match = parse_results({"d": [{"C": 12, "HT": "A", "AT": "B",
                                 "MD": "2026-12-04T12:00:00+00:00", "ST": "MS",
                                 "ES": [{"T": 3, "H": home, "A": away}]}]})[12]
    assert match["completed"] is False and match["regulation_verified"] is True
    return sd.merge_tracking_result({}, match)


def test_nesine_regulation_only_grades_match_winner_but_not_halftime():
    common = {"code": 12, "home": "A", "away": "B", "odds": 2.0,
              "ko": "2026-12-04T12:00:00+00:00"}
    winner = dict(common, name="MS 1")
    halftime = dict(common, name="İY 1")
    slip = {"id": "x", "legs": [winner, halftime]}
    rows = sd.grade_coupons([slip], {12: _parsed_regulation_only(2, 1)})
    assert len(rows) == 1 and winner["settlement"] == "win"
    assert "settlement" not in halftime


def test_nesine_partial_feed_preserves_halftime_grade_until_score_actually_changes():
    leg = {"name": "İY 1", "code": 12, "home": "A", "away": "B", "odds": 2.0,
           "ko": "2026-12-04T12:00:00+00:00"}
    slip = {"id": "x", "legs": [leg]}
    assert sd.grade_coupons([slip], {12: _official([2, 1])})
    assert leg["settlement"] == "win"
    assert sd.grade_coupons([slip], {12: _parsed_regulation_only(2, 1)}) == []
    assert leg["settlement"] == "win" and leg["ht"] == [1, 0]
    rows = sd.grade_coupons([slip], {12: _parsed_regulation_only(0, 1)})
    assert len(rows) == 1 and rows[0]["official_correction"]
    assert slip["status"] == "açık" and "settlement" not in leg
