import csv
import gzip
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("arsiv_derin_tamamla", ROOT / "scripts" / "arsiv_derin_tamamla.py")
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)


def _write_gz(path: Path, header: list[str], rows: list[list[str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\r\n")
        writer.writerow(header)
        writer.writerows(rows)


def _read_gz(path: Path) -> list[dict[str, str]]:
    with gzip.open(path, "rt", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def test_fill_matches_elo_respects_no_future_leak_and_validation_gate(tmp_path):
    matches = tmp_path / "matches.csv"
    matches.write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HomeElo,AwayElo\n"
        "JAP,2024-03-01,Alpha FC,Beta FC,1,0,1500,1450\n"
        "JAP,2024-03-10,Alpha FC,Beta FC,2,1,,\n"
        "JAP,2026-01-01,Alpha FC,Beta FC,0,0,,\n"  # > 180 days stale, must stay blank
        "E0,2024-03-10,Future Club,Beta FC,1,1,,\n",  # only future Elo -> must stay blank
        encoding="utf-8",
    )
    elo_bytes = (
        "date,club,country,elo\n"
        "2024-02-28,Alpha FC,JPN,1500.5\n"
        "2024-02-28,Beta FC,JPN,1450.0\n"
        "2024-03-08,Alpha FC,JPN,1512.25\n"
        "2024-03-20,Alpha FC,JPN,1999.0\n"  # future leak date must NOT be used on 2024-03-10
        "2025-01-01,Future Club,ENG,1600.0\n"
    ).encode("utf-8")

    res = mod.fill_matches_elo_from_xgabora(matches, elo_bytes=elo_bytes, dry_run=False)
    assert res == {"rows_read": 4, "filled": 1, "verified_n": 1, "median_abs_diff": 0.5}
    with matches.open("rt", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert (rows[0]["HomeElo"], rows[0]["AwayElo"]) == ("1500", "1450")  # untouched
    assert (rows[1]["HomeElo"], rows[1]["AwayElo"]) == ("1512.25", "1450.0")  # uses <= 2024-03-10
    assert rows[2]["HomeElo"] == ""  # stale (>180 days)
    assert rows[3]["HomeElo"] == ""  # only future Elo available

    # Validation gate must reject corrupted Elo series (median diff > 5.0)
    bad_elo = "date,club,country,elo\n2024-02-28,Alpha FC,JPN,1700.0\n".encode("utf-8")
    with pytest.raises(ValueError, match="doğrulama"):
        mod.fill_matches_elo_from_xgabora(matches, elo_bytes=bad_elo, dry_run=False)


def test_goal_events_derive_halftime_and_build_gol_dakikalari(tmp_path):
    csv_text = (
        "scoring_player,scoring_team,time,GH,GA,game,date,season\n"
        "Player A,Home FC,12,1,0,Home FC vs. Away FC 2:1,2024-04-01,2023-2024\n"
        "Player B,Away FC,45+2,1,1,Home FC vs. Away FC 2:1,2024-04-01,2023-2024\n"
        "Player C,Home FC,78,2,1,Home FC vs. Away FC 2:1,2024-04-01,2023-2024\n"
        # Women match must be excluded
        "W Player,Home Women,10,1,0,Home Women vs. Away Women 1:0,2024-04-01,2023-2024\n"
    )
    gt2_payload = [
        {
            "league": "tur-sueperlig-2023-2024",
            "home": "Home FC",
            "away": "Away FC",
            "GH": 2,
            "GA": 1,
            "date": "2024-04-01",
            "incident": {
                "incidents": [
                    {"team": "home", "minute": "12'", "incident_type": "Goal",
                     "player_name": "Player A", "assist_player_name": "Assist X"},
                    {"team": "away", "minute": "45+2'", "incident_type": "Goal",
                     "player_name": "Player B", "assist_player_name": ""},
                    {"team": "home", "minute": "78'", "incident_type": "Goal",
                     "player_name": "Player C", "assist_player_name": "Assist Y"},
                ],
            },
        },
        {
            "league": "danemark_superliga-2023-2024",
            "home": "Randers FC",
            "away": "Silkeborg IF",
            "GH": 1,
            "GA": 0,
            "date": "2024-04-02",
            "incident": {
                "incidents": [
                    {"team": "home", "minute": "30'", "incident_type": "Goal",
                     "player_name": "Striker D", "assist_player_name": "Maker Z"},
                ],
            },
        },
    ]
    b1 = mod.parse_goals_time_csv(csv_text, "tur-sueperlig")
    b2 = mod.parse_goals_time2_json(gt2_payload)
    events, derived_ht = mod._merge_goal_events_and_ht([b1, b2])

    assert len(events) == 4  # 3 deduplicated Home vs Away + 1 Randers vs Silkeborg (women excluded)
    assert any(e["oyuncu"] == "Player A" and e["asist"] == "Assist X" for e in events)  # assist preserved!
    assert derived_ht[("2024-04-01", "home", "away", (2, 1))] == (1, 1)  # 45+2 counted as first half!
    assert derived_ht[("2024-04-02", "randers", "silkeborg", (1, 0))] == (1, 0)

    goals_gz = tmp_path / "gol_dakikalari.csv.gz"
    assert mod.write_gol_dakikalari(goals_gz, events, dry_run=False) == 4
    assert len(_read_gz(goals_gz)) == 4

    matches = tmp_path / "matches.csv"
    matches.write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway,HTResult\n"
        "T1,2024-04-01,Home FC,Away FC,2,1,1,1,D\n"
        "DEN,2024-04-02,Randers FC,Silkeborg IF,1,0,,,\n",
        encoding="utf-8",
    )
    maclar = tmp_path / "maclar.csv.gz"
    _write_gz(
        maclar,
        ["tarih", "sezon", "yarisma", "tur", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep", "durum", "ham_skor", "kaynak"],
        [["2024-04-02", "2023/24", "espn/den.1", "lig", "Randers FC", "Silkeborg IF", "1", "0", "", "", "FT", "", "espn"]],
    )
    ht_res = mod.apply_derived_ht_with_gate(matches, maclar, derived_ht, dry_run=False)
    assert ht_res == {
        "matches_checked": 1,
        "matches_agree": 1,
        "matches_diff": 0,
        "accuracy": 1.0,
        "matches_filled": 1,
        "maclar_filled": 1,
    }
    assert _read_gz(maclar)[0]["iy_ev"] == "1"

    # Validation gate must abort if accuracy < 99%
    bad_ht = {("2024-04-01", "home", "away", (2, 1)): (0, 0)}
    with pytest.raises(ValueError, match="doğrulama kapısı"):
        mod.apply_derived_ht_with_gate(matches, maclar, bad_ht, dry_run=False)


def test_openfootball_updates_skip_bad_york_rows_and_deduplicate(tmp_path):
    matches = tmp_path / "matches.csv"
    matches.write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway,HTResult\n"
        "E0,2026-08-20,Arsenal,Chelsea,2,0,,,\n",
        encoding="utf-8",
    )
    maclar = tmp_path / "maclar.csv.gz"
    _write_gz(
        maclar,
        ["tarih", "sezon", "yarisma", "tur", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep", "durum", "ham_skor", "kaynak"],
        [
            ["2025-11-05", "2025/26", "espn/eng.5", "lig", "York City", "Gateshead", "4", "0", "3", "0", "FT", "", "espn"],
            ["2026-08-21", "2026/27", "england/1-premierleague", "lig", "Liverpool", "Everton", "3", "1", "", "", "FT", "", "espn"],
        ],
    )
    of_rows = [
        # Bad York score conflicting with archive ESPN (4-0) -> must be skipped
        {"tarih": "2025-11-05", "sezon": "2025/26", "yarisma": "england/5-nationalleague",
         "ev": "York City", "dep": "Gateshead FC", "hg": 2, "ag": 1, "iy_ev": 1, "iy_dep": 0, "durum": "FT"},
        # Duplicate of Arsenal vs Chelsea in matches.csv -> only fills HT in matches.csv, not duplicated in maclar
        {"tarih": "2026-08-20", "sezon": "2026/27", "yarisma": "england/1-premierleague",
         "ev": "Arsenal", "dep": "Chelsea", "hg": 2, "ag": 0, "iy_ev": 1, "iy_dep": 0, "durum": "FT"},
        # Fills blank HT in maclar.csv.gz
        {"tarih": "2026-08-21", "sezon": "2026/27", "yarisma": "england/1-premierleague",
         "ev": "Liverpool", "dep": "Everton", "hg": 3, "ag": 1, "iy_ev": 2, "iy_dep": 0, "durum": "FT"},
        # Genuinely new fixture -> appended
        {"tarih": "2026-08-22", "sezon": "2026/27", "yarisma": "england/1-premierleague",
         "ev": "Brighton", "dep": "Fulham", "hg": 1, "ag": 1, "iy_ev": 0, "iy_dep": 1, "durum": "FT"},
    ]
    res = mod.apply_openfootball_updates(maclar, matches, of_rows, dry_run=False)
    assert res == {
        "of_rows_parsed": 4,
        "maclar_ht_filled": 1,
        "matches_ht_filled": 1,
        "maclar_added": 1,
        "conflict_skipped": 1,
    }
    rows = _read_gz(maclar)
    assert len(rows) == 3
    by_pair = {(r["tarih"], r["ev"]): r for r in rows}
    assert by_pair[("2025-11-05", "York City")]["hg"] == "4"  # bad 2-1 NOT added
    assert by_pair[("2026-08-21", "Liverpool")]["iy_ev"] == "2"
    assert by_pair[("2026-08-22", "Brighton")]["iy_dep"] == "1"
    with matches.open("rt", encoding="utf-8", newline="") as f:
        m_rows = list(csv.DictReader(f))
    assert (m_rows[0]["HTHome"], m_rows[0]["HTAway"], m_rows[0]["HTResult"]) == ("1", "0", "H")
