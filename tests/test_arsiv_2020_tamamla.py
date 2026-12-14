import csv
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("arsiv_2020_tamamla", ROOT / "scripts" / "arsiv_2020_tamamla.py")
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


def test_clean_and_fill_matches_csv_only_fills_2020_plus_zero_zero(tmp_path):
    assert mod._to_int(float("nan")) is None
    assert mod._to_int(0) == 0
    matches = tmp_path / "matches.csv"
    matches.write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway,HTResult\n"
        "T1,2019-12-31,OldHome,OldAway,0,0,,,\n"
        "T1,2024-01-01,Alpha,Beta,0,0,,,\n"
        "T1,2024-01-02,Gamma,Delta,0,0,0.0,0.0,D\n"
        "T1,2024-01-03,Eta,Theta,1,0,,,\n",
        encoding="utf-8",
    )
    dry = mod.clean_and_fill_matches_csv(matches, dry_run=True)
    assert dry == {"rows_read": 4, "zero_zero_filled": 1}
    # dry_run must not mutate disk
    with matches.open("rt", encoding="utf-8", newline="") as f:
        rows_before = list(csv.DictReader(f))
    assert rows_before[1]["HTHome"] == ""

    applied = mod.clean_and_fill_matches_csv(matches, dry_run=False)
    assert applied == {"rows_read": 4, "zero_zero_filled": 1}
    with matches.open("rt", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["HTHome"] == ""  # pre-2020 untouched
    assert (rows[1]["HTHome"], rows[1]["HTAway"], rows[1]["HTResult"]) == ("0", "0", "D")
    assert (rows[2]["HTHome"], rows[2]["HTAway"]) == ("0.0", "0.0")  # existing half untouched
    assert rows[3]["HTHome"] == ""


def test_repair_maclar_cleans_women_bad_of_fills_zero_zero_fc_and_espn(tmp_path):
    arsiv_dir = tmp_path / "arsiv"
    arsiv_dir.mkdir()
    matches = tmp_path / "matches.csv"
    matches.write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway,HTResult\n"
        "E0,2025-10-01,Arsenal,Chelsea,1,0,0,0,D\n",
        encoding="utf-8",
    )
    maclar = arsiv_dir / "maclar.csv.gz"
    header = ["tarih", "sezon", "yarisma", "tur", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep", "durum", "ham_skor", "kaynak"]
    _write_gz(
        maclar,
        header,
        [
            ["2019-06-20", "2019", "milli/2019 FIFA Women's World Cup", "milli", "France W", "Norway W", "2", "1", "", "", "FT", "", "jfjelstul"],
            ["2025-03-01", "2024/25", "espn/esp.copa_de_la_reina", "kupa", "Barca", "Real", "3", "0", "", "", "FT", "", "espn"],
            ["2025-09-01", "2025/26", "belgium/liege/IV_Provinciale_F", "lig", "K.FC.G.W. Amel B", "Goé", "2", "0", "", "", "FT", "", "espn"],
            ["2024-01-01", "2024", "espn/arg.copa", "kupa", "Sol de América (F)", "Fontana (Formosa)", "1", "0", "", "", "FT", "", "espn"],
            ["2025-11-05", "2025/26", "england/5-nationalleague", "lig", "York City", "Gateshead FC", "2", "1", "1", "0", "FT", "", "openfootball"],
            ["2025-11-05", "2025/26", "england/5-nationalleague", "lig", "York City", "Gateshead", "4", "0", "", "", "FT", "", "espn"],
            ["2025-05-09", "2024/25", "espn/ned.2", "lig", "Telstar", "FC Emmen", "3", "0", "", "", "FT", "", "espn"],
            ["2024-05-20", "2023/24", "austria/2-liga2", "lig", "Floridsdorfer AC", "Grazer AK", "0", "0", "", "", "FT", "", "espn"],
            ["2024-05-21", "2023/24", "austria/cup", "kupa", "Test A", "Test B", "0", "0", "", "", "AET", "", "espn"],
        ],
    )
    fc_rows = [
        {"league": "national", "date": "2025-11-05", "home": "York City", "away": "Gateshead", "ft": (4, 0), "ht": (3, 0)},
        {"league": "holland2", "date": "2025-05-09", "home": "Telstar", "away": "FC Emmen", "ft": (3, 0), "ht": (2, 0)},
        {"league": "japan2", "date": "2025-06-01", "home": "Omiya Ardija", "away": "JEF United", "ft": (2, 1), "ht": (1, 0)},
        # Duplicate of Arsenal vs Chelsea in matches.csv (±1 day) must NOT be added
        {"league": "premier", "date": "2025-10-02", "home": "Arsenal", "away": "Chelsea", "ft": (1, 0), "ht": (0, 0)},
    ]
    espn_rows = [
        {"tarih": "2026-12-05", "sezon": "2026/27", "yarisma": "espn/tur.1", "ev": "Fenerbahce", "dep": "Besiktas", "hg": 2, "ag": 1, "durum": "FT"},
        # Duplicate with FC row (±1 day) must NOT be added twice
        {"tarih": "2025-06-01", "sezon": "2025", "yarisma": "espn/jpn.2", "ev": "Omiya Ardija", "dep": "JEF United", "hg": 2, "ag": 1, "durum": "FT"},
        # Preserves existing tur="kupa" for existing yarisma
        {"tarih": "2026-12-06", "sezon": "2026", "yarisma": "espn/arg.copa", "ev": "River Plate", "dep": "Boca Juniors", "hg": 1, "ag": 0, "durum": "FT"},
    ]

    res = mod.repair_and_extend_maclar(
        maclar,
        matches,
        fc_rows=fc_rows,
        espn_ft_rows=espn_rows,
        dry_run=False,
    )
    assert res["removed_women_tournaments"] == 2
    assert res["removed_bad_openfootball"] == 1
    assert res["zero_zero_filled"] == 1  # AET 0-0 untouched!
    assert res["fc_ht_filled"] == 2  # York City 4-0 + Telstar 3-0
    assert res["fc_added"] == 1
    assert res["fc_added_leagues"] == ["fc/japan2"]
    assert res["espn_added"] == 2

    rows = _read_gz(maclar)
    by_pair = {(r["tarih"], r["ev"], r["dep"]): r for r in rows}
    assert ("2019-06-20", "France W", "Norway W") not in by_pair
    assert ("2025-03-01", "Barca", "Real") not in by_pair
    assert ("2025-09-01", "K.FC.G.W. Amel B", "Goé") in by_pair
    assert ("2024-01-01", "Sol de América (F)", "Fontana (Formosa)") in by_pair
    assert by_pair[("2025-11-05", "York City", "Gateshead")]["hg"] == "4"
    assert by_pair[("2025-11-05", "York City", "Gateshead")]["iy_ev"] == "3"
    assert by_pair[("2025-05-09", "Telstar", "FC Emmen")]["iy_ev"] == "2"
    assert by_pair[("2024-05-20", "Floridsdorfer AC", "Grazer AK")]["iy_ev"] == "0"
    assert by_pair[("2024-05-21", "Test A", "Test B")]["iy_ev"] == ""  # AET untouched
    assert by_pair[("2026-12-06", "River Plate", "Boca Juniors")]["tur"] == "kupa"
    assert (arsiv_dir / "ozet.json").is_file()
    summary = json.loads((arsiv_dir / "ozet.json").read_text(encoding="utf-8"))
    assert summary["mac"] == len(rows)


def test_download_and_parse_fc_filters_women_and_checks_sha(tmp_path):
    csv_bytes = (
        "league,country,match_date,home_team,away_team,home_goals,away_goals,ft_result,ht_result\n"
        "wfrance1,France,2025-01-10,PSG,Lyon,1,2,1:2,0:1\n"
        "japan2,Japan,2025-01-11,Albirex,Blaublitz,2,0,2:0,1:0\n"
        "japan2,Japan,2025-01-12,Tokyo,Osaka,1,0,1:0,2:0\n"
    ).encode("utf-8")
    cache = tmp_path / "fc.csv"
    cache.write_bytes(csv_bytes)
    orig_sha = mod.FC_SHA256
    try:
        mod.FC_SHA256 = hashlib.sha256(csv_bytes).hexdigest()
        parsed = mod.download_and_parse_fc(cache_path=cache)
        assert parsed["leagues"] == ["japan2"]
        assert len(parsed["rows"]) == 2
        assert parsed["rows"][0]["ht"] == (1, 0)
        assert parsed["rows"][1]["ht"] is None  # invalid ht 2:0 for 1:0 FT is nulled

        mod.FC_SHA256 = "0" * 64
        with pytest.raises(Exception):
            mod.download_and_parse_fc(cache_path=cache, session=_FailingSession())
    finally:
        mod.FC_SHA256 = orig_sha


class _FailingSession:
    def get(self, *args, **kwargs):
        raise AssertionError("Network must not be used when SHA mismatch test avoids live download")


class _StaticResponse:
    def __init__(self, content: bytes):
        self.content = content

    def raise_for_status(self) -> None:
        return None


class _StaticSession:
    def __init__(self, payload: bytes):
        self.payload = payload

    def get(self, *args, **kwargs):
        return _StaticResponse(self.payload)


def test_fill_matches_csv_halftime_from_sources_fills_unambiguous_and_skips_conflicts(tmp_path):
    arsiv_dir = tmp_path / "arsiv"
    arsiv_dir.mkdir()
    matches = tmp_path / "matches.csv"
    matches.write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway,HTResult\n"
        "JAP,2024-03-01,Vissel Kobe,Kashima Antlers,2,1,,,\n"
        "POL,2024-03-02,Legia Warsaw,Lech Poznan,1,0,,,\n"
        "ROM,2024-03-03,FCSB,Rapid Bucuresti,2,2,,,\n"
        "JAP,2024-03-04,Urawa,Tokyo,1,1,0,1,A\n",
        encoding="utf-8",
    )
    maclar = arsiv_dir / "maclar.csv.gz"
    _write_gz(
        maclar,
        ["tarih", "sezon", "yarisma", "tur", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep", "durum", "ham_skor", "kaynak"],
        [
            ["2024-03-01", "2024", "espn/jpn.1", "lig", "Vissel Kobe", "Kashima Antlers", "2", "1", "1", "0", "FT", "", "openfootball"],
            # Conflicts with fc_rows on HT (1-1 vs 0-1)
            ["2024-03-03", "2023/24", "europe/romania/ro1", "lig", "FCSB", "Rapid Bucuresti", "2", "2", "1", "1", "FT", "", "openfootball"],
        ],
    )
    fc_rows = [
        {"league": "poland1", "date": "2024-03-02", "home": "Legia Warsaw", "away": "Lech Poznan", "ft": (1, 0), "ht": (0, 0)},
        {"league": "romania1", "date": "2024-03-03", "home": "FCSB", "away": "Rapid Bucuresti", "ft": (2, 2), "ht": (0, 1)},
    ]
    res = mod.fill_matches_csv_halftime_from_sources(matches, maclar, fc_rows=fc_rows, dry_run=False)
    assert res == {"rows_read": 4, "filled": 2, "conflicts": 1}
    with matches.open("rt", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert (rows[0]["HTHome"], rows[0]["HTAway"], rows[0]["HTResult"]) == ("1", "0", "H")
    assert (rows[1]["HTHome"], rows[1]["HTAway"], rows[1]["HTResult"]) == ("0", "0", "D")
    assert (rows[2]["HTHome"], rows[2]["HTAway"]) == ("", "")  # conflict untouched
    assert (rows[3]["HTHome"], rows[3]["HTAway"]) == ("0", "1")  # already filled untouched


def test_repair_maclar_appends_odc_rows_without_duplicates_or_women(tmp_path):
    arsiv_dir = tmp_path / "arsiv"
    arsiv_dir.mkdir()
    matches = tmp_path / "matches.csv"
    matches.write_text("Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway\n", encoding="utf-8")
    intl = tmp_path / "international_results.csv"
    intl.write_text(
        "date,home_team,away_team,home_score,away_score,tournament,city,country,neutral\n"
        "2024-06-14,Germany,Scotland,5,1,UEFA Euro,Munich,Germany,FALSE\n",
        encoding="utf-8",
    )
    maclar = arsiv_dir / "maclar.csv.gz"
    _write_gz(
        maclar,
        ["tarih", "sezon", "yarisma", "tur", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep", "durum", "ham_skor", "kaynak"],
        [["2024-05-01", "2023/24", "odc/bahrain", "lig", "Al-Muharraq", "Riffa", "1", "1", "0", "0", "FT", "", "espn"]],
    )
    odc_rows = [
        # Duplicate of Bahrain row already in maclar.csv.gz (±1 day)
        {"date": "2024-05-02", "yarisma": "odc/bahrain", "tur": "lig", "home": "Al-Muharraq", "away": "Riffa", "ft": (1, 1)},
        # Duplicate of Germany vs Scotland in international_results.csv
        {"date": "2024-06-14", "yarisma": "odc/uefa-euro", "tur": "kita_kulup", "home": "Germany", "away": "Scotland", "ft": (5, 1)},
        # Genuine missing UAE league match
        {"date": "2024-05-03", "yarisma": "odc/united-arab-emirates", "tur": "lig", "home": "Al Ain", "away": "Shabab Al Ahli", "ft": (2, 1)},
    ]
    res = mod.repair_and_extend_maclar(
        maclar, matches, odc_rows=odc_rows, intl_path=intl, dry_run=False,
    )
    assert res["odc_added"] == 1
    assert res["odc_added_leagues"] == ["odc/united-arab-emirates"]
    rows = _read_gz(maclar)
    assert any(r["yarisma"] == "odc/united-arab-emirates" and r["kaynak"] == "schochastics" for r in rows)


def test_sync_international_results_appends_only_new_men_matches(tmp_path):
    intl = tmp_path / "international_results.csv"
    intl.write_text(
        "date,home_team,away_team,home_score,away_score,tournament,city,country,neutral\n"
        "2026-10-06,Turkey,Bulgaria,2,0,UEFA Nations League,Istanbul,Turkey,FALSE\n",
        encoding="utf-8",
    )
    upstream = (
        "date,home_team,away_team,home_score,away_score,tournament,city,country,neutral\n"
        "2026-10-06,Turkey,Bulgaria,2,0,UEFA Nations League,Istanbul,Turkey,FALSE\n"
        "2026-11-17,Iraq,Iran,1,1,Basra International Tournament,Basra,Iraq,FALSE\n"
        "2026-11-18,France W,Germany W,1,0,Women's Friendly,Paris,France,FALSE\n"
    ).encode("utf-8")
    res = mod.sync_international_results(intl, session=_StaticSession(upstream), dry_run=False)
    assert res == {"before": 1, "after": 2, "added": 1, "max_date": "2026-11-17"}
    with intl.open("rt", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert [r["home_team"] for r in rows] == ["Turkey", "Iraq"]
