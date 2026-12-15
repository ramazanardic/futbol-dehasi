import csv
import datetime as dt

from quantfoot.data import engine_archive as archive

DAY = dt.date(2026, 12, 15)
STAMP = dt.datetime(2026, 12, 15, 7, 35, tzinfo=dt.timezone.utc)
DIV = "verified/pt.u23"
CSV = ("day", "home", "away", "home_goals", "away_goals", "observed_utc", "source_a", "source_b")


def rows():
    for day in range(7, 11):
        yield (f"2026-12-{day:02d}", "Farense U23", "Felgueiras U23", "1", "0", STAMP.isoformat(),
               f"https://433portugal.com/en/match/{day}/", f"https://bet.kodataltd.org/results/{day}")


def write(root, entries):
    out = root / "arsiv" / "pt_u23_verified_sample.csv"
    out.parent.mkdir(exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(CSV)
        w.writerows(entries)


def test_sample_is_not_visible_before_verification_time(tmp_path):
    write(tmp_path, list(rows()))
    assert DIV not in archive.history(tmp_path, DAY)
    assert DIV not in archive.history(tmp_path, DAY, STAMP - dt.timedelta(seconds=1))
    groups = archive.history(tmp_path, DAY, STAMP)
    b = dict(league="Portekiz U23 Next Gen Ligi", home="Farense U23", away="Felgueiras 1932 U23")
    pair, why = archive.resolve(b, groups)
    assert not why and pair == (DIV, "Farense U23", "Felgueiras U23")
    assert len(groups[DIV]) == 4


def test_bad_provenance_wrong_age_and_conflicting_score_dont_add_history(tmp_path):
    valid = list(rows())
    row = list(valid[0])
    conflict = row.copy()
    conflict[3] = "2"
    wrong_age = row.copy()
    wrong_age[1] = "Farense U21"
    bad_source = row.copy()
    bad_source[7] = "https://433portugal.com/en/match/900/"
    women = row.copy()
    women[1] = "Farense Women U23"
    wrong_date = row.copy()
    wrong_date[0] = "2026-12-15"
    write(tmp_path, [*valid, conflict, wrong_age, bad_source, women, wrong_date])
    assert len(archive.history(tmp_path, DAY, STAMP)[DIV]) == 3


def test_pdl_u21_archive_keeps_u21_separate_from_senior_and_u23(tmp_path):
    write(tmp_path, [])
    out = tmp_path / "arsiv" / "pdl_u21_verified_sample.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(CSV)
        for day in range(7, 11):
            writer.writerow([f"2026-12-{day:02d}", "Millwall U21", "Charlton Athletic U21", "1", "0",
                             STAMP.isoformat(), "https://stadiro.com/leagues/england/example/results/",
                             f"https://xgoalspro.com/football/example/{day}/"])
        writer.writerow(["2026-12-10", "Millwall U23", "Charlton Athletic U21", "1", "0",
                         STAMP.isoformat(), "https://stadiro.com/leagues/england/example/results/",
                         "https://www.scoretable.live/football/league/example"])
    groups = archive.history(tmp_path, DAY, STAMP)
    assert len(groups["verified/eng.pdl.u21"]) == 4
    pair, why = archive.resolve(
        dict(league="İngiltere Profesyonel Gelişim Ligi", home="Millwall U21", away="Charlton Athletic U21"), groups
    )
    assert not why and pair == ("verified/eng.pdl.u21", "Millwall U21", "Charlton Athletic U21")
