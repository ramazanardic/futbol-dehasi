import copy
import json
from pathlib import Path

import pytest

from quantfoot.evaluation.fixture_count_audit import audit

DATA = Path(__file__).resolve().parents[1] / "reports/research/pro-league-coverage-2026-12-16T1442Z.json"


def fixture():
    report = json.loads(DATA.read_text())
    ids = {k for match in report["confirmed_duplicate_id_examples"] for k in match["fixture_rows"]}
    rows = [dict(r, kayit_utc="2026-12-16T14:42:45Z") for r in report["matches"] if r["id"] in ids]
    return report, rows


def test_three_verified_pairs_count_as_three_without_mutating_rows():
    proof, rows = fixture()
    original = copy.deepcopy(rows)
    out = audit(rows, proof, as_of="2026-12-16T15:00:00Z")
    assert out["raw_fixture_ids"] == 6 and out["count_after_verified_dedup"] == 3
    assert out["verified_duplicates"] == 3 and rows == original


def test_observation_boundary_preserves_all_six():
    proof, rows = fixture()
    out = audit(rows, proof, as_of=proof["public_fixture_evidence_read_utc"])
    assert out["count_after_verified_dedup"] == 6 and out["verified_duplicates"] == 0


@pytest.mark.parametrize("change", [
    {"kickoff_utc": "2026-12-16T16:01:00Z"},
    {"home": "Al-Fayha U21"},
    {"home": "Al-Nassr Riyadh", "away": "Al-Fayha FC"},
    {"lig_adi": "İspanya Kral Kupası"},
])
def test_declines_conflicting_identity(change):
    proof, rows = fixture()
    row = next(r for r in rows if r["id"].endswith("-al-fayha-fc-al-nassr-riyadh"))
    row.update(change)
    out = audit(rows, proof, as_of="2026-12-16T15:00:00Z")
    assert out["count_after_verified_dedup"] == 4
    assert out["blocked_groups"] == 1


@pytest.mark.parametrize(("second", "expected"), [([0, 1], "score_conflict"), ([1, 0], "agree")])
def test_same_espn_event_is_compared_before_it_can_disappear(second, expected):
    proof, rows = fixture()
    one, two = proof["confirmed_duplicate_id_examples"][0]["fixture_rows"]
    common = {"kickoff_utc": "2026-12-16T16:00:00Z", "espn_kickoff_utc": "2026-12-16T16:00:00Z",
              "kayit_utc": "2026-12-16T18:00:00Z", "espn_event": "12345", "durum": "FT"}
    evidence = [dict(common, id=one, ft=[1, 0]), dict(common, id=two, ft=second)]
    result = audit(rows, proof, results=evidence, as_of="2026-12-16T18:10:00Z")
    assert result["reviewed_results"][one]["status"] == expected
    assert result["reviewed_results"][one]["score"] == (None if expected == "score_conflict" else [1, 0])
    assert result == audit(rows, proof, results=evidence[::-1], as_of="2026-12-16T18:10:00Z")


def test_late_conflicting_score_cannot_block_earlier_cutoff():
    proof, rows = fixture()
    one, two = proof["confirmed_duplicate_id_examples"][0]["fixture_rows"]
    common = {"kickoff_utc": "2026-12-16T16:00:00Z", "espn_kickoff_utc": "2026-12-16T16:00:00Z",
              "espn_event": "12345", "durum": "FT"}
    evidence = [dict(common, id=one, ft=[1, 0], kayit_utc="2026-12-16T18:00:00Z"),
                dict(common, id=two, ft=[0, 1], kayit_utc="2026-12-16T18:11:00Z")]
    result = audit(rows, proof, results=evidence, as_of="2026-12-16T18:10:00Z")
    assert result["reviewed_results"][one] == {"status": "one_record_only", "score": None}


@pytest.mark.parametrize("overrides", [
    {"espn_ev": "Al Nassr", "espn_dep": "Al Fayha"},
    {"espn_event": "67890"},
    {"espn_kickoff_utc": "2026-12-16T16:01:00Z"},
    {"kickoff_utc": "2026-12-16T16:01:00Z"},
])
def test_equal_scores_do_not_resolve_provider_identity_mismatch(overrides):
    proof, rows = fixture()
    one, two = proof["confirmed_duplicate_id_examples"][0]["fixture_rows"]
    common = {"kickoff_utc": "2026-12-16T16:00:00Z", "espn_kickoff_utc": "2026-12-16T16:00:00Z",
              "kayit_utc": "2026-12-16T18:00:00Z", "espn_event": "12345", "durum": "FT", "ft": [1, 0],
              "espn_ev": "Al Fayha", "espn_dep": "Al Nassr"}
    a, b = dict(common, id=one), dict(common, id=two)
    b.update(overrides)
    out = audit(rows, proof, results=[a, b], as_of="2026-12-16T18:10:00Z")
    assert out["reviewed_results"][one] == {"status": "provider_identity_conflict", "score": None}
