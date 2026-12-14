"""Tests for 2025/26 and 2026/27 archive completion and HxG/BFE/ESPN/OpenLigaDB integration."""

from __future__ import annotations

import csv
import gzip
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

import arsiv_2526_2627_tamamla as a2527  # noqa: E402
from quantfoot.data import xg_arsiv  # noqa: E402
from quantfoot.data.arsiv import COLS as ARCHIVE_COLS  # noqa: E402

MATCHES_HDR = [
    "Division", "MatchDate", "MatchTime", "HomeTeam", "AwayTeam",
    "HomeElo", "AwayElo", "Form3Home", "Form5Home", "Form3Away", "Form5Away",
    "FTHome", "FTAway", "FTResult", "HTHome", "HTAway", "HTResult",
    "HomeShots", "AwayShots", "HomeTarget", "AwayTarget", "HomeFouls", "AwayFouls",
    "HomeCorners", "AwayCorners", "HomeYellow", "AwayYellow", "HomeRed", "AwayRed",
    "OddHome", "OddDraw", "OddAway", "MaxHome", "MaxDraw", "MaxAway",
    "Over25", "Under25", "MaxOver25", "MaxUnder25", "HandiSize", "HandiHome", "HandiAway",
    "C_LTH", "C_LTA", "C_VHD", "C_VAD", "C_HTB", "C_PHB",
    "PSHome", "PSDraw", "PSAway", "PSCHome", "PSCDraw", "PSCAway",
    "PSOver25", "PSUnder25", "PSCOver25", "PSCUnder25", "Source",
]


def _write_matches(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=MATCHES_HDR, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in MATCHES_HDR})


def _write_maclar(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=ARCHIVE_COLS, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in ARCHIVE_COLS})


def test_sync_global_odds_2527_extracts_xg_bfe_and_fills_missing_cells(tmp_path: Path):
    matches = tmp_path / "matches.csv"
    _write_matches(matches, [
        {"Division": "T1", "MatchDate": "2026-12-06", "HomeTeam": "Genclerbirligi", "AwayTeam": "Eyupspor",
         "FTHome": "2", "FTAway": "0", "FTResult": "H"},
    ])
    seasons = tmp_path / "global_odds" / "latest"
    (seasons / "season_2627").mkdir(parents=True)
    (seasons / "season_2627" / "T1.csv").write_text(
        "Div,Date,Time,HomeTeam,AwayTeam,FTHG,FTAG,FTR,HTHG,HTAG,HTR,Referee,HxG,AxG,HS,AS,HC,AC,BFEH,BFED,BFEA,BFECH,BFECD,BFECA,BFEC>2.5,BFEC<2.5\n"
        "T1,06/12/2026,16:00,Genclerbirligi,Eyupspor,2,0,H,1,0,H,Ali Ref,1.51,0.62,14,7,6,3,1.85,3.6,4.5,1.80,3.7,4.7,1.95,1.90\n",
        encoding="utf-8",
    )
    (seasons / "new_leagues").mkdir(parents=True)
    (seasons / "new_leagues" / "USA.csv").write_text(
        "Country,League,Season,Date,Time,Home,Away,HG,AG,Res,BFECH,BFECD,BFECA\n"
        "USA,MLS,2026,06/12/2026,20:00,Inter Miami,LAFC,3,1,H,1.72,4.1,4.6\n",
        encoding="utf-8",
    )
    fd_xg = tmp_path / "fd_xg.csv.gz"
    keskin = tmp_path / "keskin.csv.gz"
    res = a2527.sync_global_odds_2527(matches, seasons, fd_xg, keskin, since="2025-07-01")
    assert res["fd_xg_rows"] == 1
    assert res["keskin_borsa_rows"] == 2
    assert res["matches_ht_filled"] == 1

    with matches.open(encoding="utf-8") as fh:
        row = next(csv.DictReader(fh))
    assert (row["HTHome"], row["HTAway"], row["HomeShots"], row["HomeCorners"]) == ("1", "0", "14", "6")
    # Pinnacle columns stay untouched when source only has Betfair Exchange
    assert row["PSCHome"] == ""

    fd_rows = xg_arsiv.read_fd_xg(fd_xg)
    assert len(fd_rows) == 1 and fd_rows[0]["ev_xg"] == pytest.approx(1.51)

    lookup = xg_arsiv.real_xg_lookup(
        "T1",
        [{"date": "2026-12-06", "home": "Genclerbirligi", "away": "Eyupspor", "ft_home": 2, "ft_away": 0}],
        path=tmp_path / "missing_us.csv.gz",
        fd_xg_path=fd_xg,
    )
    assert lookup[("2026-12-06", "Genclerbirligi", "Eyupspor")] == pytest.approx((1.51, 0.62))


def test_fill_missing_form_rows_is_strictly_past_only(tmp_path: Path):
    matches = tmp_path / "matches.csv"
    _write_matches(matches, [
        {"Division": "E0", "MatchDate": "2026-08-15", "HomeTeam": "Arsenal", "AwayTeam": "Leeds", "FTHome": "2", "FTAway": "0", "Form3Home": "0.0", "Form5Home": "0.0", "Form3Away": "0.0", "Form5Away": "0.0"},
        {"Division": "E0", "MatchDate": "2026-08-22", "HomeTeam": "Arsenal", "AwayTeam": "Burnley", "FTHome": "1", "FTAway": "1"},
    ])
    res = a2527.fill_missing_form_rows(matches, since="2026-01-01")
    assert res["rows_filled"] == 1
    with matches.open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    assert (rows[1]["Form3Home"], rows[1]["Form5Home"], rows[1]["Form3Away"]) == ("3.0", "3.0", "0.0")


def test_fill_missing_elo_2527_enforces_gate_and_preserves_existing(tmp_path: Path):
    matches = tmp_path / "matches.csv"
    rows = []
    # 25 validation rows where HomeElo tracks chronological updates closely
    elo = 1600.0
    for i in range(1, 28):
        day = f"2026-08-{i:02d}"
        rows.append({
            "Division": "E0", "MatchDate": day, "HomeTeam": "Alpha", "AwayTeam": "Beta",
            "FTHome": "2", "FTAway": "0",
            "HomeElo": f"{elo:.1f}" if i != 27 else "",
            "AwayElo": "1400.0" if i != 27 else "",
        })
        elo += 8.0
    _write_matches(matches, rows)
    res = a2527.fill_missing_elo_2527(matches, history_since="2026-01-01", target_since="2026-08-01", val_since="2026-08-02", min_corr=0.80)
    assert res["elo_rows_filled"] == 1
    assert res["elo_val_corr"] >= 0.80
    with matches.open(encoding="utf-8") as fh:
        loaded = list(csv.DictReader(fh))
    assert float(loaded[-1]["HomeElo"]) > 1700.0
    assert loaded[0]["HomeElo"] == "1600.0"


def test_sync_openligadb_and_espn_summary_exclude_women_and_fill_all_targets(tmp_path: Path):
    matches = tmp_path / "matches.csv"
    maclar = tmp_path / "arsiv" / "maclar.csv.gz"
    goals = tmp_path / "arsiv" / "gol_dakikalari.csv.gz"
    players = tmp_path / "arsiv" / "oyuncu_mac_2527.csv.gz"
    cache = tmp_path / "cache.jsonl.gz"

    _write_matches(matches, [
        {"Division": "RUS", "MatchDate": "2026-11-28", "HomeTeam": "Zenit", "AwayTeam": "Spartak Moscow",
         "FTHome": "2", "FTAway": "1", "FTResult": "H", "Source": "espn"},
    ])
    _write_maclar(maclar, [
        {"tarih": "2026-08-28", "sezon": "2026/27", "yarisma": "deutschland/1-bundesliga", "tur": "lig",
         "ev": "Bayern München", "dep": "VfB Stuttgart", "hg": "3", "ag": "1", "durum": "FT", "kaynak": "openligadb"},
        {"tarih": "2026-11-28", "sezon": "2026/27", "yarisma": "espn/rus.1", "tur": "lig",
         "ev": "Zenit St Petersburg", "dep": "Spartak Moscow", "hg": "2", "ag": "1", "durum": "FT", "kaynak": "espn"},
    ])

    openliga_payload = [
        {
            "matchIsFinished": True,
            "matchDateTimeUTC": "2026-08-28T18:30:00Z",
            "team1": {"teamId": 1, "teamName": "FC Bayern München"},
            "team2": {"teamId": 2, "teamName": "VfB Stuttgart"},
            "matchResults": [
                {"resultTypeID": 1, "pointsTeam1": 1, "pointsTeam2": 0},
                {"resultTypeID": 2, "pointsTeam1": 3, "pointsTeam2": 1},
            ],
            "goals": [
                {"goalID": 10, "matchMinute": 18, "goalGetterName": "H. Kane", "scoreTeam1": 1, "scoreTeam2": 0, "scoringTeamId": 1, "isOwnGoal": False, "isOvertime": False},
            ],
        },
        {
            "matchIsFinished": True,
            "matchDateTimeUTC": "2026-08-28T18:30:00Z",
            "team1": {"teamId": 9, "teamName": "Bayern München Frauen"},
            "team2": {"teamId": 10, "teamName": "Wolfsburg Women"},
            "matchResults": [{"resultTypeID": 2, "pointsTeam1": 1, "pointsTeam2": 1}],
            "goals": [{"goalID": 11, "matchMinute": 50, "goalGetterName": "X", "scoreTeam1": 1, "scoreTeam2": 0, "scoringTeamId": 9}],
        },
    ]
    r_ol = a2527.sync_openligadb_2527(maclar, goals, leagues=("bl1",), seasons=("2026",), fetch_json=lambda _u: openliga_payload)
    assert r_ol["openliga_maclar_ht_filled"] == 1
    assert r_ol["openliga_goals_added"] == 1

    def fake_espn_get(url: str, params: dict) -> dict | None:
        if "scoreboard" in url:
            return {
                "events": [
                    {
                        "id": "99901",
                        "competitions": [{
                            "status": {"type": {"state": "post", "completed": True, "name": "STATUS_FULL_TIME"}},
                            "competitors": [
                                {"homeAway": "home", "score": "2", "team": {"displayName": "Zenit St Petersburg"}},
                                {"homeAway": "away", "score": "1", "team": {"displayName": "Spartak Moscow"}},
                            ],
                        }],
                    },
                    {
                        "id": "99902",
                        "competitions": [{
                            "status": {"type": {"state": "post", "completed": True, "name": "STATUS_FULL_TIME"}},
                            "competitors": [
                                {"homeAway": "home", "score": "1", "team": {"displayName": "Zenit Women"}},
                                {"homeAway": "away", "score": "0", "team": {"displayName": "CSKA Women"}},
                            ],
                        }],
                    },
                ],
            }
        return {
            "header": {"competitions": [{
                "status": {"type": {"state": "post", "completed": True, "name": "STATUS_FULL_TIME"}},
                "competitors": [
                    {"homeAway": "home", "score": "2", "linescores": [{"displayValue": "1"}, {"displayValue": "1"}]},
                    {"homeAway": "away", "score": "1", "linescores": [{"displayValue": "0"}, {"displayValue": "1"}]},
                ],
            }]},
            "boxscore": {"teams": [
                {"homeAway": "home", "statistics": [{"name": "totalShots", "displayValue": "15"}, {"name": "wonCorners", "displayValue": "7"}, {"name": "yellowCards", "displayValue": "2"}]},
                {"homeAway": "away", "statistics": [{"name": "totalShots", "displayValue": "8"}, {"name": "wonCorners", "displayValue": "3"}, {"name": "yellowCards", "displayValue": "4"}]},
            ]},
            "keyEvents": [
                {"period": {"number": 1}, "clock": {"displayValue": "23'"}, "type": {"text": "Goal"}, "scoringPlay": True, "team": {"displayName": "Zenit St Petersburg"}, "participants": [{"athlete": {"displayName": "Glushenkov"}}]},
            ],
            "rosters": [
                {"homeAway": "home", "roster": [
                    {"starter": True, "athlete": {"displayName": "Glushenkov"}, "position": {"abbreviation": "FW"}, "stats": [{"name": "appearances", "displayValue": "1"}, {"name": "totalGoals", "displayValue": "1"}, {"name": "totalShots", "displayValue": "4"}]},
                ]},
            ],
        }

    r_espn = a2527.sync_espn_summary_2527(
        matches, maclar, goals, players, cache,
        since="2026-07-01", priority_slugs=("rus.1",), max_events=10, pause_s=0.0, http_get=fake_espn_get,
    )
    assert r_espn["espn_new_events"] == 1
    assert r_espn["espn_maclar_ht_filled"] == 1
    assert r_espn["espn_matches_ht_filled"] == 1
    assert r_espn["espn_goals_added"] == 1
    assert r_espn["espn_player_rows"] == 1

    with matches.open(encoding="utf-8") as fh:
        mrow = next(csv.DictReader(fh))
    assert (mrow["HTHome"], mrow["HTAway"], mrow["HomeShots"], mrow["HomeCorners"], mrow["AwayYellow"]) == ("1", "0", "15", "7", "4")
