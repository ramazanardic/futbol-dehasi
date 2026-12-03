"""arsiv_guncelle: ek lig (football-data "new leagues") ekleme, gün/ay ters tarih çift kaydı, form doldurma."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
COLS = ["Division", "MatchDate", "MatchTime", "HomeTeam", "AwayTeam", "HomeElo", "AwayElo", "Form3Home", "Form5Home",
        "Form3Away", "Form5Away", "FTHome", "FTAway", "FTResult", "OddHome", "OddDraw", "OddAway", "MaxHome", "MaxDraw",
        "MaxAway"]


def _load(name: str):
    spec = importlib.util.spec_from_file_location(f"t_{name}", ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _archive(path: Path, rows: list[dict]) -> None:
    pd.DataFrame(rows, columns=COLS).to_csv(path, index=False)


def test_new_league_rows_added_with_closing_odds_and_swapped_date_dedup(tmp_path):
    ag = _load("arsiv_guncelle")
    arch = tmp_path / "matches.csv"
    # eski satır: 12/08/2024 yanlışlıkla 2024-12-08 okunmuş
    _archive(arch, [{"Division": "ARG", "MatchDate": "2024-12-08", "MatchTime": "23:00:00", "HomeTeam": "Tigre",
                     "AwayTeam": "Godoy Cruz", "FTHome": 0, "FTAway": 2, "FTResult": "A"}])
    nl = tmp_path / "latest" / "new_leagues"
    nl.mkdir(parents=True)
    (nl / "ARG.csv").write_text(
        "Country,League,Season,Date,Time,Home,Away,HG,AG,Res,PSCH,PSCD,PSCA,MaxCH,MaxCD,MaxCA,AvgCH,AvgCD,AvgCA\n"
        "Argentina,Liga Profesional,2024,12/08/2024,23:00,Tigre,Godoy Cruz,0,2,A,2.43,2.87,3.59,2.45,3,3.64,2.38,2.84,3.46\n"
        "Argentina,Liga Profesional,2026,20/11/2026,20:00,Tigre,Lanus,2,1,H,,,,2.2,3.2,3.6,2.1,3.1,3.5\n"
        "Argentina,Liga Profesional,2026,26/11/2026,20:00,Lanus,Tigre,1,1,D,,,,x,3.2,3.6,x,3.1,3.5\n"
        "Argentina,Liga Profesional,2026,30/11/2026,20:00,Boca,River,,,,,,,,,,,,\n",
        encoding="utf-8")
    (nl / "XXX.csv").write_text("Country,League\n", encoding="utf-8")  # bilinmeyen kod yok sayılır
    n = ag.update(arch, tmp_path / "latest")
    assert n == 2  # çift kayıt ve oynanmamış maç eklenmez
    d = pd.read_csv(arch)
    new = d.iloc[1:]
    assert list(new["MatchDate"]) == ["2026-11-20", "2026-11-26"]
    assert new.iloc[0]["OddHome"] == 2.1 and new.iloc[0]["MaxHome"] == 2.2
    assert pd.isna(new.iloc[1]["OddHome"])  # bozuk 'x' hücresi boş kalır
    # form: Tigre önceki maç (0-2 kayıp) → 0 puan; ikinci maçta Tigre 1 galibiyet → 3
    assert new.iloc[0]["Form3Home"] == 0 and new.iloc[1]["Form3Away"] == 3
    assert pd.isna(new.iloc[0]["HomeElo"])
    assert n == 2 and ag.update(arch, tmp_path / "latest") == 0  # ikinci çalıştırma bir şey eklemez


def test_existing_rows_stay_byte_identical(tmp_path):
    ag = _load("arsiv_guncelle")
    arch = tmp_path / "matches.csv"
    _archive(arch, [{"Division": "E0", "MatchDate": "2026-11-01", "MatchTime": "15:00", "HomeTeam": "A", "AwayTeam": "B",
                     "FTHome": 1, "FTAway": 0, "FTResult": "H"}])
    before = arch.read_bytes()
    s = tmp_path / "latest" / "season_2627"
    s.mkdir(parents=True)
    (s / "E0.csv").write_text("Div,Date,Time,HomeTeam,AwayTeam,FTHG,FTAG,FTR,AvgH,AvgD,AvgA\n"
                              "E0,01/11/2026,15:00,A,B,1,0,H,2,3,4\nE0,22/11/2026,15:00,B,A,2,2,D,2.5,3.1,2.9\n",
                              encoding="utf-8")
    assert ag.update(arch, tmp_path / "latest") == 1
    after = arch.read_bytes()
    assert after.startswith(before)
    row = pd.read_csv(arch).iloc[-1]
    assert row["Form3Home"] == 0 and row["Form3Away"] == 3


def test_fetch_new_league_mapping_matches_archive_codes():
    fg = _load("fetch_global_odds")
    ag = _load("arsiv_guncelle")
    assert fg.NEW_LEAGUES == ag.NEW_LEAGUES


def test_banko_band_check_runs_on_tiny_archive(tmp_path):
    bb = _load("banko_bant_kontrol")
    arch = tmp_path / "m.csv"
    pd.DataFrame([{"Division": "E0", "MatchDate": "2026-11-01", "FTHome": 2, "FTAway": 0, "OddHome": 1.30,
                   "OddDraw": 5.0, "OddAway": 9.0, "Over25": 1.6, "Under25": 2.3}] * 3).to_csv(arch, index=False)
    rep = bb.market_check(arch, since="2026-07-01")
    tot = next(r for r in rep["ms_1_2"] if r["bant"].startswith("≥0.70"))
    assert tot["n"] == 3 and tot["isabet"] == 1.0


def test_resolve_espn_team_unique_core_and_no_guess():
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("ag_res", Path(__file__).resolve().parents[1] / "scripts" / "arsiv_guncelle.py")
    ag = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ag)
    known = {"Doncaster", "Huddersfield", "Chelsea", "Nott'm Forest", "Heidenheim", "Nurnberg", "Inter Miami"}
    assert ag.resolve_espn_team("Doncaster Rovers", known) == "Doncaster"
    assert ag.resolve_espn_team("Huddersfield Town", known) == "Huddersfield"
    assert ag.resolve_espn_team("1. FC Heidenheim 1846", known) == "Heidenheim"
    assert ag.resolve_espn_team("1. FC Nürnberg", known) == "Nurnberg"
    assert ag.resolve_espn_team("Inter Miami CF", known) == "Inter Miami"
    # alias still wins
    assert ag.resolve_espn_team("Zenit St Petersburg", {"Zenit", "Zenit-2"}, {"Zenit St Petersburg": "Zenit"}) == "Zenit"
    # ambiguous / unknown: no guess
    assert ag.resolve_espn_team("Unknown FC", known) is None
    assert ag.resolve_espn_team("United", {"Man United", "Newcastle United", "Sheffield United"}) is None


def test_espn_fill_expanded_leagues_from_recent_cache(tmp_path):
    import importlib.util
    import json
    from pathlib import Path
    import gzip
    import pandas as pd
    spec = importlib.util.spec_from_file_location("ag_fill", Path(__file__).resolve().parents[1] / "scripts" / "arsiv_guncelle.py")
    ag = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ag)
    cols = ["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "FTResult", "OddHome", "Source"]
    base = pd.DataFrame([
        {"Division": "E2", "MatchDate": "2026-11-24", "HomeTeam": "Doncaster", "AwayTeam": "Huddersfield",
         "FTHome": 1, "FTAway": 0, "FTResult": "H", "OddHome": 1.8, "Source": ""},
        {"Division": "E2", "MatchDate": "2026-11-20", "HomeTeam": "Barnsley", "AwayTeam": "Reading",
         "FTHome": 0, "FTAway": 0, "FTResult": "D", "OddHome": 2.0, "Source": ""},
    ], columns=cols)
    son = tmp_path / "espn_son.jsonl.gz"
    with gzip.open(son, "wt", encoding="utf-8") as g:
        g.write(json.dumps({"d": "2026-11-26", "l": "eng.3", "h": "Doncaster Rovers", "a": "Huddersfield Town",
                            "hg": 2, "ag": 1, "st": "FT"}) + "\n")
        g.write(json.dumps({"d": "2026-11-26", "l": "eng.3", "h": "Mystery United", "a": "Ghost FC",
                            "hg": 1, "ag": 1, "st": "FT"}) + "\n")
    filled = ag.espn_fill(base, cols, maclar=tmp_path / "yok.csv.gz", son=son)
    assert len(filled) == 1
    row = filled.iloc[0]
    assert (row.Division, row.MatchDate, row.HomeTeam, row.AwayTeam, int(row.FTHome), int(row.FTAway), row.Source) == (
        "E2", "2026-11-26", "Doncaster", "Huddersfield", 2, 1, "espn")
    assert pd.isna(row.OddHome)


def test_refresh_espn_days_mocked_and_dry_run_does_not_write(tmp_path):
    import importlib.util
    import json
    import gzip
    from pathlib import Path
    import pandas as pd
    spec = importlib.util.spec_from_file_location("ag_dry", Path(__file__).resolve().parents[1] / "scripts" / "arsiv_guncelle.py")
    ag = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ag)
    lig = tmp_path / "espn_ligler.csv"
    lig.write_text("id,slug,ad,kisa,turnuva\n3915,eng.3,League One,EFL,False\n", encoding="utf-8")
    calls = []

    def fake_fetch(day, session=None):
        calls.append(str(day))
        return [{"d": str(day), "l": "3915", "h": "Doncaster Rovers", "a": "Huddersfield Town", "hg": 2, "ag": 0, "st": "FT"}]

    son = tmp_path / "son.jsonl.gz"
    n = ag.refresh_espn_days(2, out=son, fetch_day=fake_fetch, ligler=lig)
    assert n == 2 and len(calls) == 2
    with gzip.open(son, "rt", encoding="utf-8") as g:
        rows = [json.loads(x) for x in g]
    assert rows[0]["l"] == "eng.3"  # id mapped to slug
    # dry-run: expanded fill would add, archive bytes unchanged
    arch = tmp_path / "matches.csv"
    cols = ["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "FTResult", "OddHome", "Source"]
    pd.DataFrame([{"Division": "E2", "MatchDate": "2026-11-20", "HomeTeam": "Doncaster", "AwayTeam": "Huddersfield",
                   "FTHome": 1, "FTAway": 0, "FTResult": "H", "OddHome": 1.8, "Source": ""}], columns=cols).to_csv(
        arch, index=False, lineterminator="\n")
    before = arch.read_text(encoding="utf-8")
    added = ag.update(arch, tmp_path / "latest", maclar=tmp_path / "yok.csv.gz", son=son, dry_run=True)
    assert added == 2  # two refreshed days, both after 11-20
    assert arch.read_text(encoding="utf-8") == before
    added2 = ag.update(arch, tmp_path / "latest", maclar=tmp_path / "yok.csv.gz", son=son, dry_run=False)
    assert added2 == 2 and arch.read_text(encoding="utf-8").startswith(before)
    assert "espn" in arch.read_text(encoding="utf-8")


def test_transposed_date_with_different_result_is_not_a_duplicate(tmp_path):
    ag = _load("arsiv_guncelle")
    arch = tmp_path / "matches.csv"
    _archive(arch, [{"Division":"ARG", "MatchDate":"2024-08-12", "MatchTime":"23:00",
                     "HomeTeam":"A", "AwayTeam":"B", "FTHome":2, "FTAway":0}])
    nl = tmp_path / "latest" / "new_leagues"
    nl.mkdir(parents=True)
    (nl / "ARG.csv").write_text("Date,Time,Home,Away,HG,AG,Res\n08/12/2024,23:00,A,B,1,1,D\n")
    assert ag.update(arch, nl.parent) == 1
    assert set(pd.read_csv(arch).MatchDate) == {"2024-08-12","2024-12-08"}


def test_provider_authoritative_dates_keep_both_fixtures_even_with_equal_score_and_minute(tmp_path):
    ag = _load("arsiv_guncelle")
    arch = tmp_path / "matches.csv"
    _archive(arch, [{"Division":"ARG", "MatchDate":"2024-08-12", "MatchTime":"23:00",
                     "HomeTeam":"A", "AwayTeam":"B", "FTHome":2, "FTAway":0}])
    nl = tmp_path / "latest" / "new_leagues"
    nl.mkdir(parents=True)
    (nl / "ARG.csv").write_text("Date,Time,Home,Away,HG,AG,Res\n"
                               "12/08/2024,23:00,A,B,2,0,H\n08/12/2024,23:00,A,B,2,0,H\n")
    assert ag.update(arch, nl.parent) == 1


def test_mexican_alias_is_not_reimported_and_prior_form_transfers(tmp_path):
    ag = _load("arsiv_guncelle")
    arch = tmp_path / "matches.csv"
    _archive(arch, [{"Division":"MEX", "MatchDate":"2024-09-02", "MatchTime":"01:30",
                     "HomeTeam":"U.N.A.M.- Pumas", "AwayTeam":"A", "FTHome":2, "FTAway":0}])
    nl = tmp_path / "latest" / "new_leagues"
    nl.mkdir(parents=True)
    (nl / "MEX.csv").write_text("Date,Time,Home,Away,HG,AG,Res\n"
                               "02/09/2024,01:30,UNAM Pumas,A,2,0,H\n"
                               "10/09/2024,01:30,UNAM Pumas,B,1,1,D\n")
    assert ag.update(arch, nl.parent) == 1
    d = pd.read_csv(arch)
    assert d.iloc[-1].Form3Home == 3 and d.iloc[0].HomeTeam == "U.N.A.M.- Pumas"
