from datetime import date

from archive_youth_staging_audit import audit


def test_staging_counts_independent_finals_and_rejects_conflicts_and_future():
    match = dict(league="PT_U23", home="Alpha U23", away="Beta U23")
    providers = ("https://433portugal.com/a", "https://diadejogo.pt/a")
    rows = [dict(**match, day=f"2026-12-{d:02d}", status="FT", home_goals=1, away_goals=0,
                 source_url=url, source_event_id=str(d)) for d in range(1, 5) for url in providers]
    extras = [
        dict(rows[0], source_url="https://this.is.football/a"),
        dict(rows[0], day="2026-12-15", source_event_id="future"),
        dict(rows[0], day="2026-12-06", source_event_id="conflict", away_goals=2),
        dict(rows[1], day="2026-12-06", source_event_id="conflict"),
        dict(rows[0], day="2026-12-07", source_event_id="uncorroborated"),
    ]
    report = audit(rows + extras, [match, match], date(2026, 12, 15))
    assert report["accepted_fixture_counts"] == {"PT_U23": 4}
    assert report["upcoming_at_sample_floor"] == {"PT_U23": 1}
    assert report["reasons"] == {"cutoff_or_scope": 1, "date_identity_or_score_conflict": 1,
                                 "no_independent_corroboration": 1}
