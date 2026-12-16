import datetime as dt

import pytest

from quantfoot.evaluation import archive_day_coverage as coverage

DAY = "2026-11-28"


def row(home="Al Hazem", away="Al Nassr", kickoff=f"{DAY}T12:15Z", status="FT", ft=(0, 1)):
    return (home, away, kickoff, status, ft)


@pytest.mark.parametrize(("official", "provider", "archive", "day_status", "expected"), [
    (None, [], {}, "source_unavailable", {}),
    ([], None, {}, "source_unavailable", {}),
    ([], [], {}, "no_scheduled_fixtures", {}),
    ([], [row()], {}, "has_unresolved_evidence", {"provider_only": 1}),
    ([], [], {("Al Hazem", "Al Nassr"): (0, 1)}, "has_unresolved_evidence", {"archive_only": 1}),
    ([row(status="PST", ft=None)], [], {}, "no_verified_final", {"postponed": 1}),
    ([row(status="PST", ft=None)], [row()], {}, "has_unresolved_evidence", {"status_conflict": 1}),
    ([row()], [], {}, "has_unresolved_evidence", {"missing_provider_result": 1}),
    ([row()], [row(ft=(1, 0))], {}, "has_unresolved_evidence", {"score_conflict": 1}),
    ([row()], [row(kickoff=f"{DAY}T13:15Z")], {}, "has_unresolved_evidence",
     {"missing_provider_result": 1, "provider_only": 1}),
    ([row()], [row(), row()], {}, "has_unresolved_evidence", {"duplicate_source_fixture": 1}),
    ([row()], [row()], {}, "verified_archive_gap", {"missing_archive_result": 1}),
    ([row()], [row()], {("Al Hazem", "Al Nassr"): (1, 0)}, "has_unresolved_evidence",
     {"archive_score_conflict": 1}),
    ([row()], [row()], {("Al Hazem", "Al Nassr"): (0, 1)}, "complete", {"present": 1}),
])
def test_day_distinguishes_missing_results_from_insufficient_evidence(
    official, provider, archive, day_status, expected
):
    result = coverage.classify_day(DAY, official=official, provider=provider, archive=archive)
    assert result["day_status"] == day_status
    assert result["counts"] == expected


def test_rejects_future_day_and_day_mismatch():
    with pytest.raises(ValueError, match="fixture is not on requested UTC date"):
        coverage.classify_day(DAY, official=[row(kickoff="2026-11-29T00:00Z")], provider=[], archive={})
    with pytest.raises(ValueError, match="naive kickoff time"):
        coverage.classify_day(DAY, official=[row(kickoff=f"{DAY}T12:15")], provider=[], archive={})


def test_same_utc_time_with_different_offset_and_same_order_matches():
    time = dt.datetime.fromisoformat(f"{DAY}T15:15+03:00").isoformat()
    result = coverage.classify_day(DAY, official=[row()], provider=[row(kickoff=time)], archive={})
    assert result["counts"] == {"missing_archive_result": 1}
