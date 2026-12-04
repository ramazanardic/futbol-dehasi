import gzip
import importlib.util
import json
from pathlib import Path

import pytest

from quantfoot.evaluation.settlement import BetResult, parse_espn_score_evidence, settle_result

ROOT = Path(__file__).resolve().parents[1]


def _script(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _fixture(ht=(0, 0), ft=(2, 0), *, goals=None, key_events=None, extra=None):
    comp = {"id": "123", "status": {"type": {"completed": True, "name": "STATUS_FULL_TIME"}},
            "competitors": [{"homeAway": side, "team": {"id": str(i + 1), "displayName": side},
                             "score": str(ft[i]), "linescores": [{"displayValue": str(ht[i])},
                                                                {"displayValue": str(ft[i] - ht[i])}]}
                            for i, side in enumerate(("home", "away"))]}
    if goals is not None:
        comp["details"] = goals
    if extra:
        comp.update(extra)
    payload = {"header": {"id": "123", "competitions": [comp]}}
    if key_events is not None:
        payload["keyEvents"] = key_events
    return payload


def _goal(minute, team="1", **kw):
    return {"clock": {"displayValue": minute}, "scoringPlay": True, "team": {"id": team}, **kw}


def test_conflict_removes_ht_not_independently_reported_ft():
    result = parse_espn_score_evidence(_fixture(goals=[_goal("45'+6'"), _goal("90'+4'")]))
    assert result["ht"] is None and result["ht_evidence"] == "ht_conflict"
    assert result["ft90"] == [2, 0]
    assert settle_result("İY Skor 0-0 & Skor 2-0", result) is None
    assert settle_result("Skor 2-0", result) is BetResult.WIN


def test_incomplete_timeline_can_disprove_ht_but_not_certify_zero():
    assert parse_espn_score_evidence(_fixture(goals=[_goal("44'")]))["ht_evidence"] == "ht_conflict"
    assert parse_espn_score_evidence(_fixture(goals=[_goal("65'")]))["ht_evidence"] == "unverified_zero"


@pytest.mark.parametrize("events", [None, [], [{"scoringPlay": False}], [_goal("67'"), _goal("67'")],
                                     [_goal("67'"), _goal("76'", ownGoal=True)],
                                     [_goal("67'"), _goal("76'", "9")]])
def test_suspicious_zero_with_goals_is_unknown_without_reconciling_timeline(events):
    result = parse_espn_score_evidence(_fixture(goals=events))
    assert result["ht"] is None and result["ht_evidence"] == "unverified_zero"


def test_genuine_zero_with_second_half_goals_kept_and_feeds_not_added():
    events = [_goal("46'", period={"number": 2}), _goal("90+3'", period={"number": 2})]
    result = parse_espn_score_evidence(_fixture(goals=events, key_events=events))
    assert result["ht"] == [0, 0] and result["ht_evidence"] == "timeline"


def test_full_time_goalless_kept_without_timeline():
    result = parse_espn_score_evidence(_fixture(ft=(0, 0)))
    assert result["ht"] == [0, 0] and result["ht_evidence"] == "ft_goalless"


def test_timeline_exceeding_ft_priority_over_half_conflict():
    result = parse_espn_score_evidence(_fixture(ft=(1, 0), goals=[_goal("39'")],
                                               key_events=[_goal("36'"), _goal("51'")]))
    assert result["completed"] is False and result["result_conflict"] is True


def test_finished_zero_cannot_hide_a_goal():
    result = parse_espn_score_evidence(_fixture(ft=(0, 0), key_events=[_goal("39'", "2")]))
    assert result["completed"] is False and result["result_conflict"] is True


def test_wrong_fixture_suspended_and_missing_periods_are_not_guessed():
    assert parse_espn_score_evidence(_fixture(), "456")["completed"] is False
    assert parse_espn_score_evidence(_fixture(extra={"wasSuspended": True}))["completed"] is False
    data = _fixture(ft=(0, 0))
    del data["header"]["competitions"][0]["competitors"][0]["linescores"]
    assert parse_espn_score_evidence(data)["ht"] is None


def test_shootout_and_extra_time_do_not_count_as_regulation_goals():
    events = [_goal("55'"), _goal("61'"), _goal("102'", period={"number": 3}),
              _goal("120'", shootout=True)]
    result = parse_espn_score_evidence(_fixture(goals=events))
    assert result["ht"] == [0, 0] and result["ht_evidence"] == "timeline"


def test_nonzero_half_still_passes_when_timeline_not_available():
    result = parse_espn_score_evidence(_fixture(ht=(1, 0)))
    assert result["ht"] == [1, 0] and result["ht_evidence"] == "period_scores"


def test_archive_and_deep_research_paths_use_same_guard(monkeypatch):
    archive = _script("espn_detay_tara")
    deep = _script("derin_arastirma")
    sample = _fixture(goals=[_goal("42'"), _goal("81'")])
    monkeypatch.setattr(deep, "espn", lambda *a, **k: sample)
    assert deep.half_scores("eng.5", "123") is None
    assert archive.detail(sample, "123", (2, 0)) == {"ht_evidence": "ht_conflict"}
    assert archive.detail(sample, "123", (1, 0)) == {"result_conflict": True}
    sample = _fixture(ft=(0, 0))
    assert archive.detail(sample, "123") == {"ht_evidence": "ft_goalless", "ht_h": 0, "ht_a": 0}
    assert deep.half_scores("eng.5", "123")["1"] == (0, 0, "home", "home")


def test_import_does_not_reintroduce_legacy_unverified_zero(tmp_path):
    importer = _script("mac_detay_doldur")
    common = dict(d="2025-01-01", h="A", a="B", hg=1, ag=0, ht_h=0, ht_a=0, c_h=5)
    rows = [common, dict(common, ht_evidence="timeline"), dict(common, hg=0),
            dict(common, result_conflict=True)]
    with gzip.open(tmp_path / "test.jsonl.gz", "wt", encoding="utf-8") as f:
        for row in rows:
            print(json.dumps(row), file=f)
    got = [row["alanlar"] for row in importer.load_source("espn", tmp_path, {"test": "E0"})]
    verified = {"HTHome": 0, "HTAway": 0, "HomeCorners": 5}
    assert got == [{"HomeCorners": 5}, verified, verified]
