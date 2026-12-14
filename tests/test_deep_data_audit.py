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
