from datetime import date


from mls_arsiv_tarih_onar import plan_repairs


def main_row(day, home, away, h, a, time="00:30:00", division="USA"):
    return dict(Division=division, MatchDate=day, MatchTime=time, HomeTeam=home, AwayTeam=away,
                FTHome=str(h), FTAway=str(a), Form3Home="0.0", Form5Home="0.0",
                Form3Away="0.0", Form5Away="0.0")


def source_row(day, home, away, h, a, time="00:30"):
    return dict(Country="USA", League="MLS", Date=day, Time=time, Home=home, Away=away, HG=str(h), AG=str(a))


def test_only_verified_match_date_moves_and_forms_follow_corrected_calendar():
    rows = [
        main_row("2012-01-07", "A", "B", 2, 1),
        main_row("2012-06-25", "A", "C", 1, 0),
        main_row("2012-07-07", "B", "A", 0, 0),
        main_row("2012-01-07", "A", "B", 2, 1, division="BRA"),
    ]
    upstream = [source_row("01/07/2012", "A", "B", 2, 1), source_row("25/06/2012", "A", "C", 1, 0),
                source_row("07/07/2012", "B", "A", 0, 0)]
    edits, dates, unresolved = plan_repairs(rows, upstream)
    assert dates == {0: date(2012, 7, 1)} and not unresolved
    assert edits[0]["Form3Home"] == "3.0"
    assert edits[2]["Form5Away"] == "6.0"
    assert 3 not in edits


def test_partial_source_refuses_mass_form_rebuild_and_does_not_guess():
    rows = [main_row("2012-01-07", "A", "B", 2, 1), main_row("2012-07-07", "C", "A", 0, 0)]
    source = [source_row("02/07/2012", "A", "B", 2, 1)]
    edits, dates, unresolved = plan_repairs(rows, source)
    assert not edits and not dates and set(unresolved) == {0, 1}


def test_two_archive_rows_cannot_be_reconciled_to_same_fixture():
    rows = [main_row("2012-01-07", "A", "B", 2, 1), main_row("2012-07-01", "A", "B", 2, 1)]
    source = [source_row("01/07/2012", "A", "B", 2, 1)]
    edits, dates, unresolved = plan_repairs(rows, source)
    assert not edits and not dates and set(unresolved) == {0, 1}


def test_source_calendar_is_not_stamped_utc():
    rows = [main_row("2012-01-07", "A", "B", 2, 1)]
    edits, dates, unresolved = plan_repairs(rows, [source_row("01/07/2012", "A", "B", 2, 1)])
    assert edits == {0: {"MatchDate": "2012-07-01"}}
    assert not unresolved


def test_missing_clock_is_taken_only_from_a_unique_valid_provider_candidate():
    rows = [main_row("2019-07-06", "A", "B", 2, 1, time="")]
    supplier = [source_row("07/06/2019", "A", "B", 2, 1, time=" 00:00")]
    edits, dates, unresolved = plan_repairs(rows, supplier)
    assert not unresolved and dates == {0: date(2019, 6, 7)}
    assert edits == {0: {"MatchDate": "2019-06-07", "MatchTime": "00:00:00"}}
