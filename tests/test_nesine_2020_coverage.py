import datetime as dt
import gzip
import json

from nesine_2020_coverage import inventory


def test_inventory_counts_observed_labels_and_separates_archive_sources(tmp_path):
    root = tmp_path / "nesine_kayit"
    root.mkdir()
    row = {"lig": "Türkiye Süper Lig", "home": "Home", "away": "Away", "kod": 1,
           "ko": "2026-12-14T18:00:00Z", "t": "2026-12-14T10:00:00Z"}
    rows = [row, dict(row, t="2026-12-14T11:00:00Z"),
            dict(row, lig="Türkiye Kadınlar Ligi", kod=2),
            dict(row, lig="Unknown League", kod=3), dict(row, kod=4, t=row["ko"])]
    (root / "day.jsonl").write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
    (tmp_path / "matches.csv").write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway\n"
        "T1,2019-12-31,Home,Away,2,1,1,0\n"
        "T1,2020-01-01,Home,Away,2,1,1,0\n"
        "T1,2020-01-02,Home,Away,2,1,3,0\n", encoding="utf-8")
    (tmp_path / "arsiv").mkdir()
    with gzip.open(tmp_path / "arsiv/maclar.csv.gz", "wt", encoding="utf-8") as stream:
        stream.write("yarisma,tarih,durum,ev,dep,hg,ag,iy_ev,iy_dep\n"
                     "espn/tur.1,2020-01-01,FT,Home,Away,2,1,,\n"
                     "espn/tur.1,2020-01-02,AET,Home,Away,2,1,1,0\n")
    result = inventory(tmp_path, dt.date(2020, 1, 1))
    assert result["observed_league_labels"] == 2
    assert result["observed_unmapped"] == 1
    item = next(e for e in result["leagues"] if "Türkiye Süper Lig" in e["labels"])
    assert item["observed_fixture_count"] == 1
    assert item["primary_year_counts"]["2020"]["score_rows"] == 2
    assert item["primary_year_counts"]["2020"]["half_rows"] == 1
    assert item["extended_year_counts_by_key"]["espn/tur.1"]["2020"]["score_rows"] == 1
    assert item["extended_year_counts_by_key"]["espn/tur.1"]["2020"]["half_rows"] == 0


def test_league_groups_and_stages_remain_separate():
    from nesine_2020_coverage import KEYS, league_key
    assert league_key("Türkiye Nesine  2. Lig, Beyaz Grup") != league_key("Türkiye Nesine 2. Lig, Kırmızı Grup")
    assert league_key("İngiltere Ulusal Lig") != league_key("İngiltere Ulusal Lig, Kuzey")
    assert KEYS[league_key("Almanya Böl. Lig, Batı")] != KEYS[league_key("Almanya Böl. Lig, Kuzey")]
    assert league_key("Tayland 1.Lig") == league_key("Tayland 1. Lig")


def test_snapshot_rejections_are_separately_counted(tmp_path):
    from nesine_2020_coverage import read_snapshots

    row = {"lig": "Türkiye Süper Lig", "home": "Home", "away": "Away", "kod": 1,
           "ko": "2026-12-14T18:00:00Z", "t": "2026-12-14T10:00:00Z"}
    rows = [row, dict(row, ko=None), dict(row, t=None), dict(row, ko="bad"),
            dict(row, t="bad"), dict(row, t="2026-12-14T10:00:00"),
            dict(row, t=row["ko"]), dict(row, lig="Türkiye Süper Lig Haftalık Bahisler")]
    (tmp_path / "day.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\nnot-json\n", encoding="utf-8")
    _, _, diagnostics = read_snapshots(tmp_path)
    for name in ("accepted_observations", "missing_kickoff", "missing_snapshot_time",
                 "invalid_kickoff", "invalid_snapshot_time", "naive_timestamp",
                 "at_or_after_kickoff", "weekly_market", "invalid_json"):
        assert diagnostics[name] == 1
    assert sum(diagnostics.values()) == 9


def test_delta_snapshot_restores_metadata_only_for_same_fixture(tmp_path):
    from nesine_2020_coverage import read_snapshots

    row = {"lig": "Türkiye Süper Lig", "home": "Home", "away": "Away", "kod": 1,
           "ko": "2026-12-14T18:00:00Z", "t": "2026-12-14T10:00:00Z"}
    delta = {"kod": 1, "ko": row["ko"], "t": "2026-12-14T11:00:00Z", "x12": [2, 3, 4]}
    rows = [row, delta, dict(delta, ko="2026-12-15T18:00:00Z"),
            dict(row, kod=2, lig="Türkiye Kadınlar Ligi"), dict(delta, kod=2),
            dict(delta, kod=3), dict(row, kod=3)]
    (tmp_path / "day.jsonl").write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
    leagues, _, diagnostics = read_snapshots(tmp_path)
    assert diagnostics["accepted_observations"] == 3
    assert diagnostics["missing_identity"] == 2
    assert diagnostics["excluded_scope"] == 2
    assert sum(len(v["fixtures"]) for v in leagues.values()) == 2


def test_charts_lower_scope_deduplicates_and_rejects_conflicts(tmp_path):
    from nesine_2020_coverage import charts_lower_coverage
    path = tmp_path / "charts.csv"
    path.write_text(
        "league,country,match_date,home_team,away_team,home_goals,away_goals,ft_result,ht_result\n"
        "north,England,2024-01-01,A,B,2,1,2:1,1:0\n"
        "north,England,2024-01-01,A,B,2,1,2:1,1:0\n"
        "north,England,2024-01-02,C,D,2,1,2:1,1:0\n"
        "north,England,2024-01-02,C,D,1,1,1:1,0:0\n"
        "north,England,2024-01-03,E,F,1,0,1:0,2:0\n"
        "north,Other,2024-01-04,E,F,1,0,1:0,0:0\n"
        "north,England,2019-01-01,E,F,1,0,1:0,0:0\n"
        "unknown,England,2024-01-01,A,B,1,0,1:0,0:0\n",
        encoding="utf-8",
    )
    result = charts_lower_coverage(path)["competitions"]
    assert result["north"]["years"]["2024"] == {
        "consistent_score_fixtures": 2, "valid_half_fixtures": 1, "conflicting_score_or_half_fixtures": 1}
    assert result["north"]["rejected_rows"] == 1
    assert "unknown" not in result


def test_lower_archive_review_does_not_treat_alias_or_absence_as_new_match(tmp_path):
    from nesine_2020_coverage import lower_archive_review
    (tmp_path / "arsiv").mkdir()
    (tmp_path / "matches.csv").write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway\n"
        "E2,2024-01-01,Home,Away,2,1,,\n"
        "E2,2024-01-02,Other,Visitor,2,1,1,0\n"
        "E2,2024-01-03,Third,Fourth,1,0,0,0\n", encoding="utf-8")
    with gzip.open(tmp_path / "arsiv/maclar.csv.gz", "wt", encoding="utf-8") as stream:
        stream.write("yarisma,tarih,durum,ev,dep,hg,ag,iy_ev,iy_dep\n")
    records = {"eng1": {
        ("2024-01-01", "home", "away"): {((2, 1), (1, 0))},
        ("2024-01-02", "other", "visitor"): {((2, 1), (1, 0))},
        ("2024-01-03", "third", "fourth"): {((2, 0), (1, 0))},
        ("2024-01-04", "third", "fourth"): {((2, 0), (1, 0))},
        ("2024-01-05", "new", "opponent"): {((1, 0), (1, 0))},
    }}
    candidates = []
    result = lower_archive_review(records, tmp_path, candidates)["eng1"]
    assert len(candidates) == 1
    assert candidates[0]["source_date"] == "2024-01-01"
    assert candidates[0]["ht_home"] == 1
    assert candidates[0]["ht_away"] == 0
    assert "CC BY 4.0" in candidates[0]["source"]
    assert result["source_consistent"] == 5
    assert result["exact_full_time_agrees"] == 2
    assert result["exact_both_scores_agree"] == 1
    assert result["exact_missing_archive_half"] == 1
    assert result["exact_full_time_conflict"] == 1
    assert result["normalized_identity_candidate"] == 1
    assert result["no_identity_candidate"] == 1


def test_global_unmatched_review_uses_identity_not_score(tmp_path):
    from nesine_2020_coverage import review_unmatched_globally

    (tmp_path / "arsiv").mkdir()
    (tmp_path / "matches.csv").write_text(
        "Division,MatchDate,HomeTeam,AwayTeam\n"
        "other,2024-01-02,Alpha,Beta\n"
        "other,2024-01-06,Gamma,Delta\n"
        "other,2024-04-01,Theta,Lambda\n", encoding="utf-8")
    with gzip.open(tmp_path / "arsiv/maclar.csv.gz", "wt", encoding="utf-8") as stream:
        stream.write("yarisma,tarih,ev,dep\nunknown,,Epsilon,Zeta\n")
    pairs = [("alpha", "beta"), ("gamma", "delta"), ("epsilon", "zeta"),
             ("theta", "lambda"), ("unseen", "opponent")]
    rows = [{"source_competition": "eng1", "source_date": "2024-01-01",
             "home_normalized": h, "away_normalized": a} for h, a in pairs]
    result = review_unmatched_globally(rows, tmp_path)
    assert [x["review_status"] for x in result["rows"]] == [
        "global_pair_within_one_day", "global_pair_within_seven_days",
        "undated_pair_candidate", "pair_seen_other_dates", "pair_not_found_by_normalizer"]
    assert sum(result["counts"]["eng1"].values()) == len(rows)


def test_dutch_known_alias_does_not_count_existing_half_as_gap(tmp_path):
    from nesine_2020_coverage import lower_archive_review

    (tmp_path / "arsiv").mkdir()
    (tmp_path / "matches.csv").write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway\n", encoding="utf-8")
    with gzip.open(tmp_path / "arsiv/maclar.csv.gz", "wt", encoding="utf-8") as stream:
        stream.write("yarisma,tarih,durum,ev,dep,hg,ag,iy_ev,iy_dep\n"
                     "espn/ned.2,2024-01-01,FT,Jong AZ,Telstar,2,1,,\n"
                     "europe/netherlands/nl2,2024-01-01,FT,AZ Alkmaar J,Telstar,2,1,1,0\n"
                     "espn/ned.2,2024-01-02,FT,Excelsior,Telstar,2,1,,\n"
                     "europe/netherlands/nl2,2024-01-02,FT,SBV Excelsior,Telstar,2,2,1,0\n"
                     "espn/ned.2,2024-01-03,FT,Jong AZ,Telstar,2,1,,\n"
                     "europe/netherlands/nl2,2024-01-03,FT,AZ Alkmaar,Telstar,2,1,1,0\n")
    records = {"holland2": {
        ("2024-01-01", "jong az", "telstar"): {((2, 1), (1, 0))},
        ("2024-01-02", "excelsior", "telstar"): {((2, 1), (1, 0))},
        ("2024-01-03", "jong az", "telstar"): {((2, 1), (1, 0))},
    }}
    candidates = []
    result = lower_archive_review(records, tmp_path, candidates)["holland2"]
    assert result["known_alias_half_already_present"] == 1
    assert result["exact_full_time_conflict"] == 1
    assert result["exact_missing_archive_half"] == 1
    assert len(candidates) == 1 and candidates[0]["source_date"] == "2024-01-03"
