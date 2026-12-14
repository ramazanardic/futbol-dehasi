import sqlite3

import pytest

from deep_data_audit import audit


def test_read_only_scoped_coverage(tmp_path):
    path = tmp_path / "sample.db"
    with sqlite3.connect(path) as db:
        db.executescript("""
        CREATE TABLE format_version(version, dataset, built_at, licence);
        INSERT INTO format_version VALUES ('VDF 1','11footy','2026-12-14','CC BY-NC 4.0');
        CREATE TABLE matches(match_id, competition_code, status, local_date,
            home_team_id, away_team_id, home_goals_half_time, away_goals_half_time);
        INSERT INTO matches VALUES
            (1,'MEN','played','2026-12-01',10,20,0,0),
            (2,'MEN','played','2026-12-02',10,20,NULL,0),
            (3,'OTHER','played','2026-12-02',30,40,1,0),
            (4,'MEN','scheduled','2026-12-20',10,20,NULL,NULL);
        CREATE TABLE shots(match_id, team_id, xg, layer);
        INSERT INTO shots VALUES
            (1,10,0.5,'tracked'),(1,20,0.2,'tracked'),
            (2,10,0.2,'tracked'),(2,20,NULL,'tracked'),
            (2,20,0.1,'tracked');
        CREATE TABLE match_team_sheets(match_id,team_id,starters_count);
        INSERT INTO match_team_sheets VALUES (1,10,11),(1,20,11),(2,10,11);
        CREATE TABLE match_team_statistics(match_id,team_id,shots);
        INSERT INTO match_team_statistics VALUES (1,10,0),(1,20,3),(2,10,7);
        """)
    before = path.read_bytes()
    result = audit(path, {"MEN", "MISSING"})
    assert result["codes_without_played_matches"] == ["MISSING"]
    assert len(result["competitions"]) == 1
    row = result["competitions"][0]
    assert row["played_matches"] == 2
    assert row["both_half_time_scores_present"] == 1
    assert row["both_teams_observed_shots_valid_xg"] == 1
    assert row["both_teams_reported_11_starters"] == 1
    assert row["both_teams_reported_shots"] == 1
    assert path.read_bytes() == before
    with pytest.raises(ValueError):
        audit(path, set())


def test_unknown_schema_rejected(tmp_path):
    path = tmp_path / "unknown.db"
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE matches(id)")
    with pytest.raises(ValueError, match="missing columns"):
        audit(path, {"MEN"})


def test_archive_overlap_keeps_conflicts_and_unmatched_separate(tmp_path):
    import gzip

    from deep_data_audit import archive_overlap

    (tmp_path / "arsiv").mkdir()
    (tmp_path / "matches.csv").write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway\n"
        "E0,2026-01-01,Home,Away,2.0,1.0,,\n"
        "E0,2026-01-02,Home,Away,0,0,0,0\n"
        "E1,2026-01-03,Home,Away,1,0,0,0\n",
        encoding="utf-8",
    )
    with gzip.open(tmp_path / "arsiv/maclar.csv.gz", "wt", encoding="utf-8") as stream:
        stream.write("yarisma,durum,tarih,ev,dep,hg,ag,iy_ev,iy_dep\n"
                     "espn/eng.1,FT,2026-01-01,Home,Away,2,1,,\n"
                     "espn/eng.1,FT,2026-01-02,Home,Away,1,0,0,0\n")
    path = tmp_path / "sample.db"
    with sqlite3.connect(path) as db:
        db.executescript("""
        CREATE TABLE teams(team_id, name);
        INSERT INTO teams VALUES (1,'HOME'), (2,'Away');
        CREATE TABLE matches(local_date,home_team_id,away_team_id,
            home_goals_regular_time,away_goals_regular_time,
            home_goals_half_time,away_goals_half_time,competition_code,status,
            home_goals,away_goals,extra_time_played,shootout_home_goals,shootout_away_goals);
        INSERT INTO matches VALUES
            ('2026-01-01',1,2,NULL,NULL,1,0,'PL','played',2,1,0,NULL,NULL),
            ('2026-01-02',1,2,0,0,0,0,'PL','played',0,0,0,NULL,NULL),
            ('2026-01-03',1,2,NULL,NULL,0,0,'PL','played',1,0,NULL,NULL,NULL),
            ('2026-01-04',1,2,NULL,0,0,0,'PL','played',1,0,0,NULL,NULL),
            ('2026-01-06',1,2,NULL,NULL,0,0,'PL','played',2,1,1,NULL,NULL),
            ('2026-01-07',1,2,NULL,NULL,0,0,'PL','played',1,1,0,5,4),
            ('2026-01-05',1,2,1,0,0,0,'OTHER','played',1,0,0,NULL,NULL);
        """)
    result = archive_overlap(path, "PL", tmp_path)
    assert result["source_played"] == 6
    assert result["matching_full_time"] == 1
    assert result["matching_full_time_missing_archive_half_time"] == 1
    assert result["conflicting_full_time"] == 1
    assert result["unmatched_strict_key"] == 1
    assert result["source_invalid"] == 3
    assert result["regular_score_from_final"] == 2
    assert result["conflicting_full_time_archive_internal"] == 1
    assert result["conflicting_full_time_source_disagrees"] == 0
    assert result["conflicting_full_time_extended_archive_disagrees"] == 1
    assert result["conflicting_full_time_matches_csv_disagrees"] == 0
    assert result["matching_full_time_missing_valid_archive_half_time"] == 1
    assert result["missing_valid_half_matches_both_archive_files"] == 1
    assert result["missing_valid_archive_half_by_season"] == {"2025": 1}


def test_normalized_candidates_are_diagnostic_only(tmp_path):
    import gzip

    from deep_data_audit import archive_overlap

    (tmp_path / "arsiv").mkdir()
    (tmp_path / "matches.csv").write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway\n"
        "E0,2026-01-01,Koln FC,Away,2,1,1,0\n"
        "E0,2026-02-01,Koln FC,Away,2,1,1,0\n"
        "E0,2026-02-02,Koln,Away,2,1,1,0\n",
        encoding="utf-8",
    )
    with gzip.open(tmp_path / "arsiv/maclar.csv.gz", "wt", encoding="utf-8") as stream:
        stream.write("yarisma,durum,tarih,ev,dep,hg,ag,iy_ev,iy_dep\n")
    path = tmp_path / "sample.db"
    with sqlite3.connect(path) as db:
        db.executescript("""
        CREATE TABLE teams(team_id, name);
        INSERT INTO teams VALUES (1,'Köln'), (2,'Away');
        CREATE TABLE matches(local_date,home_team_id,away_team_id,
            home_goals_regular_time,away_goals_regular_time,
            home_goals_half_time,away_goals_half_time,competition_code,status,
            home_goals,away_goals,extra_time_played,shootout_home_goals,shootout_away_goals);
        INSERT INTO matches VALUES
            ('2026-01-02',1,2,NULL,NULL,1,0,'PL','played',2,1,0,NULL,NULL),
            ('2026-02-01',1,2,NULL,NULL,1,0,'PL','played',2,1,0,NULL,NULL),
            ('2026-03-01',1,2,NULL,NULL,1,0,'PL','played',2,1,0,NULL,NULL);
        """)
    result = archive_overlap(path, "PL", tmp_path)
    assert result["matching_full_time"] == 0
    assert result["unmatched_strict_key"] == 3
    assert result["unmatched_unique_normalized_candidate"] == 1
    assert result["unmatched_ambiguous_normalized_candidates"] == 1
    assert result["unmatched_no_normalized_candidate"] == 1


def test_halftime_bounds():
    from deep_data_audit import _valid_half

    assert _valid_half((0, 0), (0, 0))
    assert _valid_half((1, 0), (2, 1))
    assert not _valid_half(None, (2, 1))
    assert not _valid_half((3, 0), (2, 1))
    assert not _valid_half((0, 2), (2, 1))


def test_fjelstul_reference_is_unique_and_not_score_matched(tmp_path):
    from deep_data_audit import _reference_index, _reference_verdict

    path = tmp_path / "reference.csv"
    path.write_text(
        "division,tier,season,home_team_name,away_team_name,home_team_score,away_team_score\n"
        "Premier League,1,2023,Home,Away,2,1\n"
        "Championship,2,2023,Home,Away,9,0\n"
        "Premier League,1,2022,Home,Away,0,0\n"
        "Premier League,1,2022,Home,Away,2,1\n",
        encoding="utf-8",
    )
    reference = _reference_index(path)
    assert _reference_verdict(reference, "2024-01-01", "Home", "Away", (2, 1), {(0, 0)}) == "supports_11footy"
    assert _reference_verdict(reference, "2024-01-01", "Home", "Away", (1, 0), {(2, 1)}) == "supports_archive_alternative"
    assert _reference_verdict(reference, "2024-01-01", "Home", "Away", (1, 0), {(0, 0)}) == "supports_neither"
    assert _reference_verdict(reference, "2023-01-01", "Home", "Away", (2, 1), {(0, 0)}) == "ambiguous"
    assert _reference_verdict(reference, "2024-01-01", "Away", "Home", (2, 1), {(0, 0)}) == "unavailable"


def test_wyscout_reference_uses_local_date_and_unique_identity(tmp_path):
    import json
    import zipfile

    from deep_data_audit import _wyscout_index, _wyscout_verdict

    teams = [
        {"wyId": 1, "type": "club", "name": "Home", "officialName": "Home FC"},
        {"wyId": 2, "type": "club", "name": "Away", "officialName": "Away FC"},
    ]
    (tmp_path / "teams.json").write_text(json.dumps(teams), encoding="utf-8")
    row = {"wyId": 3, "status": "Played", "duration": "Regular", "dateutc": "2017-08-12 23:30:00",
           "teamsData": {"1": {"side": "home", "teamId": 1, "score": 2, "scoreHT": 1},
                         "2": {"side": "away", "teamId": 2, "score": 1, "scoreHT": 0}}}
    with zipfile.ZipFile(tmp_path / "matches.zip", "w") as archive:
        archive.writestr("matches_England.json", json.dumps([row]))
    index = _wyscout_index(tmp_path, "PL")
    key = ("2017-08-13", "home fc", "away")
    assert _wyscout_verdict(index, key, (2, 1), (1, 0)) == "both_scores_agree"
    assert _wyscout_verdict(index, key, (2, 1), (0, 0)) == "half_time_disagrees"
    assert _wyscout_verdict(index, key, (0, 0), (0, 0)) == "full_time_disagrees"
    assert _wyscout_verdict(index, ("2017-08-12", "home", "away"), (2, 1), (1, 0)) == "unavailable"
    index[key][4] = ((2, 1), (1, 0))
    assert _wyscout_verdict(index, key, (2, 1), (1, 0)) == "ambiguous"


def test_wyscout_normalized_candidates_preserve_ambiguity():
    from deep_data_audit import _wyscout_candidate_index, _wyscout_candidate_verdict

    key = ("2017-08-13", "köln", "away")
    strict = {("2017-08-13", "koln fc", "away"): {1: ((2, 1), (1, 0))}}
    index = _wyscout_candidate_index(strict)
    assert _wyscout_candidate_verdict(index, key, (2, 1), (1, 0)) == "both_scores_agree"
    assert _wyscout_candidate_verdict(index, key, (1, 0), (1, 0)) == "full_time_disagrees"
    strict[("2017-08-13", "koln", "away")] = {2: ((1, 0), (0, 0))}
    index = _wyscout_candidate_index(strict)
    assert _wyscout_candidate_verdict(index, key, (2, 1), (1, 0)) == "ambiguous"


def test_football_charts_scope_date_and_score_consistency(tmp_path):
    from deep_data_audit import _football_charts_index, _wyscout_verdict

    path = tmp_path / "charts.csv"
    path.write_text(
        "league,country,season,kickoff_utc,home_team,away_team,home_goals,away_goals,ft_result,ht_result\n"
        "premier,England,2023-2024,2023-08-12T23:30:00Z,Home,Away,2,1,2:1,1:0\n"
        "wengland1,England,2023-2024,2023-08-12T23:30:00Z,Home,Away,9,0,9:0,9:0\n"
        "premier,England,2023-2024,2023-08-15T15:00:00Z,Home,Away,2,1,1:1,1:0\n"
        "premier,England,2023-2024,2023-08-16T15:00:00Z,Home,Away,2,1,2:1,3:0\n",
        encoding="utf-8",
    )
    index = _football_charts_index(path, "PL")
    assert _wyscout_verdict(index, ("2023-08-13", "home", "away"), (2, 1), (1, 0)) == "both_scores_agree"
    assert _wyscout_verdict(index, ("2023-08-15", "home", "away"), (2, 1), (1, 0)) == "unavailable"
    assert _wyscout_verdict(index, ("2023-08-16", "home", "away"), (2, 1), (1, 0)) == "half_time_unavailable"


def test_shadow_frequency_uses_only_prior_seasons():
    from deep_data_audit import _half_events, _shadow_measure

    zero = _half_events((0, 0), (0, 0))
    one = _half_events((2, 2), (1, 1))
    baseline = [(2018, zero)] * 100 + [(2020, one)] * 30
    result = _shadow_measure(baseline, [(2019, one)] * 20 + [(2020, one)] * 50 + [(2021, one)])
    assert result["test_matches"] == 30
    assert result["seasons"]["2020"]["train_baseline"] == 100
    assert result["seasons"]["2020"]["train_added"] == 20
    assert result["augmented_minus_baseline"]["first_half_btts"]["log_loss"] < 0
    assert result["augmented_minus_baseline"]["both_halves_btts"]["brier"] < 0
    future = _shadow_measure(baseline, [(2020, one)] * 100)
    assert future["augmented_minus_baseline"]["first_half_btts"]["log_loss"] == 0


def test_motor_candidate_veto_uses_primary_even_without_halftime(tmp_path):
    from deep_data_audit import _motor_candidates

    path = tmp_path / "matches.csv"
    path.write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway\n"
        "E0,2017-08-10,Other Home,Other Away,2,1,,\n"
        "E0,2017-09-10,Koln FC,Away,3,1,,\n"
        "I1,2017-10-10,Home,Away,2,1,,\n",
        encoding="utf-8",
    )
    rows = [
        (("2017-08-11", "home", "away"), (2, 1), (1, 0)),
        (("2017-09-10", "köln", "away"), (2, 1), (1, 0)),
        (("2017-10-10", "home", "away"), (2, 1), (1, 0)),
        (("2017-11-10", "home", "away"), (2, 1), (1, 0)),
        (("2017-12-10", "köln", "away"), (2, 1), (1, 0)),
        (("2017-12-11", "koln fc", "away"), (2, 1), (1, 0)),
    ]
    counts = {key: 1 for key, _, _ in rows}
    counts[rows[3][0]] = 2
    accepted, rejected = _motor_candidates(path, "E0", rows, counts)
    assert accepted == [rows[2]]
    assert rejected == {"source_identity_not_unique": 1, "candidate_identity_collision": 2,
                        "possible_primary_duplicate": 2}


def test_motor_measure_uses_same_test_and_only_prior_additions(tmp_path):
    import csv
    import datetime as dt

    from deep_data_audit import _motor_measure

    path = tmp_path / "matches.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway",
                         "HTHome", "HTAway", "PSHome", "PSDraw", "PSAway", "PSOver25", "PSUnder25"])
        for start, n in ((dt.date(2018, 8, 1), 100), (dt.date(2020, 8, 1), 30)):
            for i in range(n):
                date = start + dt.timedelta(days=i)
                writer.writerow(["E0", date.isoformat(), "Home", "Away", 2, 1, 1, 0,
                                 2.0, 3.5, 4.0, 1.95, 1.95])
    rows = [(("2019-08-01", "home 2", "away 2"), (1, 1), (1, 1)),
            (("2020-12-01", "home 3", "away 3"), (1, 1), (0, 0))]
    result = _motor_measure(path, "E0", rows, {key: 1 for key, _, _ in rows})
    assert result["eligible_additions"] == 2
    assert result["test_matches"] == 30
    assert result["seasons"]["2020"]["train_baseline"] == 100
    assert result["seasons"]["2020"]["train_added"] == 1
    assert set(result["augmented_minus_baseline"]) >= {"iyms", "first_half_btts", "6.5_ust"}


def test_primary_candidate_review_distinguishes_identity_from_score(tmp_path):
    from deep_data_audit import _primary_candidate_review

    path = tmp_path / "matches.csv"
    path.write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway\n"
        "E0,2017-08-10,Home FC,Away,2,1,1,0\n"
        "E0,2017-09-10,Home FC,Away,2,1,,\n"
        "E0,2017-10-10,Home FC,Away,2,1,0,1\n"
        "E0,2017-11-10,Other Home,Other Away,2,1,1,0\n"
        "E0,2017-12-10,Home FC,Away,3,1,1,0\n",
        encoding="utf-8",
    )
    rows = [((date, "home", "away"), (2, 1), (1, 0)) for date in
            ("2017-08-10", "2017-09-10", "2017-10-10", "2017-11-10", "2017-12-10", "2018-01-10")]
    counts = _primary_candidate_review(path, "E0", rows)
    assert counts == {"same_identity_both_scores_agree": 1, "same_identity_missing_half": 1,
                      "same_identity_half_disagrees": 1, "same_identity_full_disagrees": 1,
                      "ambiguous_identity": 0, "score_only_candidate": 1, "no_candidate": 1}


def test_quarantine_simulation_retains_only_supported_alternatives():
    from deep_data_audit import _quarantine_review

    origin = ("espn", "espn/eng.1", "2013/14")
    other = ("openfootball", "england/1-premierleague", "2013/14")
    a = ("2013-08-17", "home", "away")
    b = ("2013-08-18", "home", "away")
    c = ("2013-08-19", "home", "away")
    d = ("2013-08-20", "home", "away")
    wrong = ((0, 1), None)
    right = ((2, 1), (1, 0))
    extended = {a: {origin: {wrong}, other: {right}}, b: {origin: {wrong}},
                c: {origin: {right}}, d: {origin: {wrong}}}
    provenance = {key: {} for key in extended}
    scores = {a: [(2, 1)], b: [(2, 1)], c: [(2, 1)]}
    reference = {("2013", "home", "away"): [(2, 1)]}
    result = _quarantine_review(provenance, extended, origin, scores, reference)
    assert result["cohort_fixtures"] == 4
    assert result["cohort_conflicts_with_source"] == 2
    assert result["conflict_supported_by_reference"] == 2
    assert result["other_exact_record_matches_source"] == 1
    assert result["no_other_exact_record"] == 1
    assert result["cohort_matches_source"] == 1
    assert result["source_unavailable_or_ambiguous"] == 1


def test_recent_coverage_calendar_cutoff_and_unknown_fields(tmp_path):
    import sqlite3

    from deep_data_audit import recent_coverage

    path = tmp_path / "recent.db"
    with sqlite3.connect(path) as db:
        db.executescript("""
            CREATE TABLE matches (match_id INTEGER, competition_code TEXT, status TEXT,
                local_date TEXT, home_team_id INTEGER, away_team_id INTEGER,
                home_goals_half_time INTEGER, away_goals_half_time INTEGER);
            INSERT INTO matches VALUES (1,'PL','played','2019-12-31',10,20,0,0),
                (2,'PL','played','2020-01-01',10,20,0,0),
                (3,'PL','played','2020-01-02',10,20,NULL,0),
                (4,'PL','scheduled','2020-01-03',10,20,NULL,NULL),
                (5,'other','played','2020-01-01',10,20,0,0);
            CREATE TABLE match_team_statistics(match_id INTEGER,team_id INTEGER,
                layer TEXT,shots INTEGER,corners INTEGER,fouls INTEGER);
            INSERT INTO match_team_statistics VALUES
                (2,10,'report',5,0,1),(2,20,'report',2,0,2),
                (3,10,'feed',0,0,0),(3,20,'feed',0,0,0);
        """)
    result = recent_coverage(path, {"PL"})
    row, = result["calendar_years"]
    assert row["year"] == "2020"
    assert row["observed_played"] == 2
    assert row["observed"]["half_scores_present"] == 1
    assert row["observed"]["both_teams_observed_shots"] == 2
    assert row["observed"]["both_teams_observed_corners"] == 1
    assert row["not_observed"]["both_teams_observed_fouls"] == 1
    assert "both_teams_any_player_statistics" in result["schema_unavailable"]
    assert "odds_history" in result["not_measured"]
