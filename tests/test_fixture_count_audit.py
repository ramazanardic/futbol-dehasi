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
