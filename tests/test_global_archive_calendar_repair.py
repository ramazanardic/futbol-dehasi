from global_arsiv_tarih_onar import LEAGUES, plan_division


def record(day, home, away, h, a, *, division="MEX", source="", time="01:30:00"):
    return dict(Division=division, Source=source, MatchDate=day, MatchTime=time,
                HomeTeam=home, AwayTeam=away, FTHome=str(h), FTAway=str(a),
                Form3Home="0.0", Form3Away="0.0", Form5Home="0.0", Form5Away="0.0")


def observed(day, home, away, h, a, *, country="Mexico", competition="Liga MX", time="01:30"):
    return dict(Country=country, League=competition, Date=day, Time=time, Home=home, Away=away,
                HG=str(h), AG=str(a))


def test_aliases_preserve_names_but_share_proven_chronological_form():
    rows = [record("2019-02-09", "A", "U.N.A.M.- Pumas", 1, 2),
            record("2019-09-06", "UNAM Pumas", "B", 0, 0)]
    source = [observed("02/09/2019", "A", "UNAM Pumas", 1, 2),
              observed("06/09/2019", "UNAM Pumas", "B", 0, 0)]
    plan = plan_division("MEX", rows, source)
    assert plan.edits[0] == {"MatchDate": "2019-09-02"}
    assert plan.edits[1]["Form3Home"] == "3.0"
    assert plan.dates[0].isoformat() == "2019-09-02" and not plan.unresolved
    assert all("HomeTeam" not in diff and "AwayTeam" not in diff for diff in plan.edits.values())


def test_wrong_competition_cannot_reconcile_and_failure_is_isolated():
    row = record("2019-02-09", "A", "B", 1, 2)
    misleading = [observed("02/09/2019", "A", "B", 1, 2, competition="Friendly")]
    plan = plan_division("MEX", [row], misleading)
    assert plan.unresolved == [0] and not plan.edits


def test_bad_archive_date_does_not_get_moved_without_exact_or_transposed_identity():
    rows = [record("2019-02-09", "A", "B", 1, 2),
            record("2019-09-06", "B", "C", 1, 2)]
    source = [observed("02/09/2019", "A", "B", 1, 2),
              observed("06/09/2019", "B", "C", 2, 2)]
    plan = plan_division("MEX", rows, source)
    assert plan.unresolved == [1] and not plan.edits


def test_downstream_espn_tail_is_untouched_only_after_primary_source_coverage():
    def o(day, h, a, x, y):
        return observed(day, h, a, x, y, country="Russia", competition="Premier League")
    rows = [record("2019-02-09", "A", "B", 1, 2, division="RUS"),
            record("2019-09-07", "B", "A", 0, 0, division="RUS", source="espn", time="")]
    plan = plan_division("RUS", rows, [o("02/09/2019", "A", "B", 1, 2)])
    assert plan.edits[0]["MatchDate"] == "2019-09-02"
    assert 1 not in plan.edits and plan.outside_coverage == [1] and not plan.unresolved
    # An independent result in the middle of the series can't be skipped for a full form rebuild.
    earlier = [rows[0], {**rows[1], "MatchDate":"2019-08-31"}]
    plan = plan_division("RUS", earlier, [o("02/09/2019", "A", "B", 1, 2)])
    assert plan.unresolved == [1] and not plan.edits


def test_missing_score_row_is_not_inserted_in_causal_history():
    rows = [record("2019-02-09", "A", "B", 1, 2),
            record("2019-09-03", "A", "C", "", ""),
            record("2019-09-06", "A", "D", 0, 0)]
    source = [observed("02/09/2019", "A", "B", 1, 2),
              observed("06/09/2019", "A", "D", 0, 0)]
    plan = plan_division("MEX", rows, source)
    assert not plan.unresolved and plan.no_score == [1] and 1 not in plan.edits
    assert set(LEAGUES) >= {"MEX", "JAP", "SUI", "DEN", "RUS"}


def test_verified_mex_alias_duplicate_prefers_original_and_counts_it_once():
    rows = [
        record("2024-02-09", "U.N.A.M.- Pumas", "A", 3, 1),
        record("2024-09-02", "UNAM Pumas", "A", 3, 1),
        record("2024-09-05", "UNAM Pumas", "B", 0, 0),
    ]
    source = [observed("02/09/2024", "UNAM Pumas", "A", 3, 1),
              observed("05/09/2024", "UNAM Pumas", "B", 0, 0)]
    plan = plan_division("MEX", rows, source)
    assert plan.quarantine == {1: 0}
    assert plan.edits[0]["MatchDate"] == "2024-09-02"
    assert plan.edits[2]["Form3Home"] == "3.0"
    assert not plan.unresolved


def test_exact_same_name_duplicate_is_not_automatically_quarantined():
    row = record("2024-09-02", "UNAM Pumas", "A", 3, 1)
    plan = plan_division("MEX", [row, dict(row)], [observed("02/09/2024", "UNAM Pumas", "A", 3, 1)])
    assert plan.unresolved == [0, 1] and not plan.quarantine and not plan.edits


def test_only_explicitly_verified_swiss_playoff_is_a_permitted_label_exception():
    row = record("2021-05-27", "Thun", "Sion", 1, 4, division="SUI", time="19:30:00")
    source = observed("27/05/2021", "Thun", "Sion", 1, 4,
                      country="Switzerland", competition="Challenge League", time="19:30")
    assert not plan_division("SUI", [row], [source]).unresolved
    wrong = {**source, "Date": "28/05/2021"}
    assert plan_division("SUI", [{**row, "MatchDate":"2021-05-28"}], [wrong]).unresolved == [0]
