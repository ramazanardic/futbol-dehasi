"""No network, engine, or prediction ledger is involved in this check."""
import gzip

import pytest

from quantfoot.evaluation.psl_archive_research import audit, git_blob_hash

BASE = gzip.compress(
    b"tarih,yarisma,ev,dep,hg,ag,durum\n"
    b"2026-12-01,espn/rsa.1,Home FC,Away,1,0,FT\n"
    b"2026-12-01,espn/rsa.2,Other,Another,0,0,FT\n"
    b"2026-12-02,espn/rsa.1,Po,St,0,0,POSTPONED\n",
    mtime=0,
)


def report():
    return {
        "schema": 1, "purpose": "research_only_not_an_engine_input",
        "competition": "Betway Premiership", "season": "2026/27",
        "official_results": "https://psl.co.za/matchcentre?type=results",
        "frozen_archive_blob": git_blob_hash(BASE),
        "frozen_archive_published_utc": "2026-12-15T22:24:48Z", "observed_utc": "2026-12-16T14:04:30Z",
        "counts": {"official_unique": 2, "existing_matching": 1,
                   "missing_in_frozen_archive": 1, "score_conflicts": 0},
        "missing": [{"date": "2026-12-15", "home": "North", "away": "South", "ft": [2, 0],
                     "status": "FT", "event_id": "123", "source": "https://psl.co.za/matchcentre/detail/123-north"}],
    }


def test_research_cutoff_distinguishes_publication_and_new_observation():
    early = audit(report(), BASE, "2026-12-16T13:42:35Z")
    equal = audit(report(), BASE, "2026-12-16T14:04:30Z")
    late = audit(report(), BASE, "2026-12-16T14:04:31Z")
    assert (early["eligible_scores"], early["withheld_after_cutoff"]) == (1, 1)
    assert (equal["eligible_scores"], equal["withheld_after_cutoff"]) == (1, 1)
    assert (late["eligible_scores"], late["withheld_after_cutoff"]) == (2, 0)
    with pytest.raises(ValueError, match="archive_not_yet_published"):
        audit(report(), BASE, "2026-12-15T22:24:47Z")
    with pytest.raises(ValueError, match="archive_blob_mismatch"):
        audit(report(), BASE + b"x", "2026-12-16T15:00:00Z")


@pytest.mark.parametrize(("changes", "reason"), [
    ({"source": "https://psl.co.za.example/matchcentre/detail/123-north"}, "official_event_mismatch"),
    ({"source": "https://psl.co.za/matchcentre/detail/124-north"}, "official_event_mismatch"),
    ({"status": "POSTPONED"}, "invalid_official_result"),
    ({"ft": [True, 0]}, "invalid_official_result"),
    ({"date": "2026-12-17"}, "invalid_official_result"),
    ({"date": "2026-12-01", "home": "Home", "away": "Away"}, "official_score_conflict"),
    ({"date": "2026-12-01", "home": "Home", "away": "Away", "ft": [1, 0]}, "not_missing_in_archive"),
])
def test_only_verified_distinct_final_results_enter_research_count(changes, reason):
    v = report()
    v["missing"][0].update(changes)
    with pytest.raises(ValueError, match=reason):
        audit(v, BASE, "2026-12-16T15:00:00Z")


def test_same_official_id_cannot_represent_two_fixtures():
    v = report()
    v["missing"].append({**v["missing"][0], "home": "Another"})
    with pytest.raises(ValueError, match="duplicate_official_event"):
        audit(v, BASE, "2026-12-16T15:00:00Z")
