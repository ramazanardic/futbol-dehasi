import csv
import datetime as dt
import gzip
import json

from quantfoot.data.elo_context import advance_local_elo, build_local_elo_from_archive
from quantfoot.data.loader import load_matches
from quantfoot.data.oto_arastirma import load_archive_history


def test_incomplete_or_undated_rows_are_not_training_or_research_results(tmp_path):
    archive = tmp_path / "matches.csv"
    archive.write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,FTResult\n"
        "E0,2026-11-25,Chelsea,Arsenal,,1,A\n"
        "E0,2026-11-26,Arsenal,Chelsea,2,,H\n"
        "E0,,Chelsea,Arsenal,2,1,H\n"
        "E0,2026-11-30,Arsenal,Chelsea,2,0,H\n",
        encoding="utf8",
    )
    train = load_matches(data_dir=tmp_path, require_odds=False)
    research = load_archive_history(tmp_path, before_day=dt.date(2026, 12, 1))
    for rows in (train, research):
        assert rows[["HomeTeam", "AwayTeam", "FTHome", "FTAway"]].values.tolist() == [
            ["Arsenal", "Chelsea", 2, 0]
        ]


def test_elo_rebuild_and_increment_require_valid_day_and_complete_score(tmp_path):
    archive, output = tmp_path / "maclar.csv.gz", tmp_path / "elo.json"
    rows = [
        dict(tarih=day, ev="Arsenal", dep="Chelsea", hg=hg, ag=ag, yarisma="espn/eng.1", durum="FT")
        for day, hg, ag in [
            ("", 9, 0),
            ("2026-11-29", "", 0),
            ("2026-12-32", 9, 0),
            ("2026-11-28 junk", 9, 0),
            ("2026-11-27", -1, 0),
            ("2026-11-30", 2, 0),
        ]
    ]
    with gzip.open(archive, "wt", encoding="utf8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    ratings = build_local_elo_from_archive(archive, min_matches=1, output_path=output)
    rebuilt = json.loads(output.read_text(encoding="utf8"))
    assert rebuilt["matches_processed"] == 1
    assert rebuilt["through_date"] == "2026-11-30"
    fresh = {"ratings": dict.fromkeys(ratings, 1500.0)}
    assert advance_local_elo(fresh, rows) == 1
    assert fresh["ratings"] == ratings
