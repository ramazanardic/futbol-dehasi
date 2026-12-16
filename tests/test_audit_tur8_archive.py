import csv
import gzip

from scripts import arsiv_2526_2627_tamamla as archive
from scripts import arsiv_ek_kaynak as extra
from scripts import arsiv_espn_tara as espn
from quantfoot.data.elo_context import advance_local_elo


def openliga(ft, ht, goals):
    return archive.parse_openligadb_matches([{
        "matchIsFinished": True,
        "matchDateTimeUTC": "2026-08-28T18:30:00Z",
        "team1": {"teamName": "Home"},
        "team2": {"teamName": "Away"},
        "matchResults": [
            {"resultTypeID": i, "pointsTeam1": h, "pointsTeam2": a}
            for i, (h, a) in enumerate((ht, ft), 1)
        ],
        "goals": goals,
    }], "bl1")


def goal(minute, score):
    return {"matchMinute": minute, "scoreTeam1": score[0], "scoreTeam2": score[1]}


def test_openliga_halftime_requires_timeline_evidence_and_preserves_orientation():
    games, goals = openliga((1, 1), (0, 0), [goal(53, (1, 1)), goal(15, (0, 1))])
    assert games[0]["ht"] == (0, 1)
    assert [(g["gol_takim"], g["ilk_yari"]) for g in goals] == [("Away", "1"), ("Home", "0")]
    games, goals = openliga((2, 1), (0, 0), [goal(15, (0, 1))])
    assert games[0]["ht"] is None and goals[0]["ilk_yari"] == "1"
    games, goals = openliga((1, 0), (0, 0), [goal(65, (1, 0))])
    assert games[0]["ht"] == (0, 0) and goals[0]["ilk_yari"] == "0"
    games, goals = openliga((2, 0), (0, 0), [goal(32, (2, 0))])
    assert games[0]["ht"] is None and not goals


def test_espn_own_goal_without_beneficiary_evidence_is_not_guessed():
    ev = {"scoringPlay": True, "clock": {"displayValue": "17"}, "team": {"displayName": "Home"}}
    own = {**ev, "type": {"text": "Own Goal"}}
    regular = {**ev, "type": {"text": "Goal"}}
    rows = archive._extract_espn_goal_events(
        {"keyEvents": [own, regular]}, day="2026-08-28", comp="eng.1", home="Home",
        away="Away", ft=(1, 1), ht=(1, 1),
    )
    assert [r["gol_takim"] for r in rows] == ["Home"]


def test_espn_archive_keeps_male_youth_but_not_women_or_gender_metadata():
    def event(team, **extra_fields):
        return {
            "uid": "s:600~l:1~e:3", "date": "2026-08-28", "season": {"slug": "league"},
            "competitions": [{"status": {"type": {"state": "post", "completed": True, "name": "STATUS_FULL_TIME"}},
                              "competitors": [{"homeAway": "home", "score": 1, "team": {"displayName": team}},
                                              {"homeAway": "away", "score": 0, "team": {"displayName": "Away"}}]}],
            **extra_fields,
        }
    assert [r["h"] for r in espn.compact({"events": [event("Team U19"), event("Team Women"),
                                                    event("Team", gender="female")]})] == ["Team U19"]


def test_senior_elo_cannot_apply_womens_or_age_group_league_with_senior_names():
    row = {"tarih": "2026-08-28", "durum": "FT", "ev": "Arsenal", "dep": "Chelsea", "hg": 2, "ag": 0}
    payload = {"ratings": {"arsenal": 1800, "chelsea": 1780}, "through_date": "2026-08-27"}
    assert advance_local_elo(payload, [{**row, "yarisma": "Women League"},
                                       {**row, "yarisma": "under-19 league"}]) == 0
    assert advance_local_elo(payload, [{**row, "yarisma": "Premier League"}]) == 1


def test_all_extra_archive_sources_filtered_before_append(tmp_path, monkeypatch):
    archive_path = tmp_path / "archive.csv.gz"
    with gzip.open(archive_path, "wt", encoding="utf8", newline="") as out:
        csv.writer(out).writerow(extra.COLS)
    base = {"tarih": "2026-08-28", "sezon": "2026/27", "ev": "Home",
            "dep": "Away", "hg": 1, "ag": 0, "durum": "FT"}
    for fn, item in (
        ("espn_rows", {"yarisma": "espn/women"}),
        ("openligadb_rows", {"yarisma": "openligadb/bl1", "ev": "Team Frauen"}),
        ("wiki_rows", {"yarisma": "example women cup"}),
    ):
        monkeypatch.setattr(extra, fn, lambda _, item=item: [{**base, **item},
                            {**base, "yarisma": "Youth Cup", "ev": "Home U19"}])
    monkeypatch.setattr(extra, "refresh_summary", lambda _: None)
    assert extra.merge(archive_path, tmp_path)["eklenen"] == 1
    with gzip.open(archive_path, "rt", encoding="utf8") as inp:
        assert [r["ev"] for r in csv.DictReader(inp)] == ["Home U19"]
