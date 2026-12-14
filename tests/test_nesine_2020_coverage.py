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
