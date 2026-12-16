"""Katı şema (Pydantic) ve sıfır gürültü: bozuk, eksik, mükerrer maç kaydı sisteme giremez."""

from __future__ import annotations

import csv
import gzip
from pathlib import Path

import pandas as pd
import pytest

from quantfoot.data.sema import ArsivMaci, MacSatiri, gecersiz_mac_maskesi, satir_hatasi, tablo_hatalari

ROOT = Path(__file__).resolve().parents[1]
IYI = {"Division": "E0", "MatchDate": "2024-08-17", "HomeTeam": "Arsenal", "AwayTeam": "Wolves",
       "FTHome": "2", "FTAway": "0", "FTResult": "H", "HTHome": "1", "HTAway": "0",
       "HomeShots": "18", "HomeTarget": "6", "AwayShots": "9", "AwayTarget": "3",
       "OddHome": "1.25", "OddDraw": "6.5", "OddAway": "12"}


@pytest.mark.parametrize("degisiklik, beklenen", [
    ({}, None),
    ({"FTResult": "D"}, "çelişiyor"),
    ({"HTHome": "3"}, "maç sonundan büyük"),
    ({"HTAway": ""}, "yarım"),
    ({"FTHome": ""}, "eksik"),
    ({"FTHome": "-1"}, "geçersiz"),
    ({"FTHome": "16", "FTResult": "H"}, "geçersiz"),
    ({"MatchDate": "2019-12-31"}, "başlangıcından"),
    ({"AwayTeam": "nan"}, "boş"),
    ({"AwayTeam": "ARSENAL"}, "aynı"),
    ({"HomeTarget": "19"}, "isabetli"),
    ({"OddAway": "1.09", "OddHome": "3.25", "OddDraw": "4.06"}, "marjı"),
    ({"OddHome": "1.0"}, "1,01"),
])
def test_mac_satiri_kurallari(degisiklik, beklenen):
    hata = satir_hatasi(MacSatiri, {**IYI, **degisiklik})
    if beklenen is None:
        assert hata is None
    else:
        assert hata is not None and beklenen in hata


def test_arsiv_maci_kurallari():
    iyi = {"tarih": "2024-05-01", "sezon": "2023/24", "yarisma": "x", "ev": "A", "dep": "B", "hg": "1", "ag": "1",
           "iy_ev": "", "iy_dep": "", "durum": "FT", "kaynak": "espn"}
    assert satir_hatasi(ArsivMaci, iyi) is None
    assert satir_hatasi(ArsivMaci, {**iyi, "tarih": "", "sezon": "2021/22"}) is None
    assert "eksik" in satir_hatasi(ArsivMaci, {**iyi, "hg": "", "durum": "PEN"})
    assert satir_hatasi(ArsivMaci, {**iyi, "tarih": "", "sezon": "2019/20"}) is not None
    assert satir_hatasi(ArsivMaci, {**iyi, "durum": "ABD"}) is not None


def test_tablo_mukerrer_bulur():
    r = tablo_hatalari(MacSatiri, [IYI, dict(IYI), {**IYI, "FTResult": "A"}])
    assert (r["satir"], r["bozuk"], r["mukerrer"]) == (3, 1, 1)


def test_izlenen_tablolar_semadan_gecer():
    with open(ROOT / "data" / "matches.csv", encoding="utf-8-sig", newline="") as fh:
        r = tablo_hatalari(MacSatiri, csv.DictReader(fh))
    assert r["bozuk"] == 0 and r["mukerrer"] == 0, r
    with gzip.open(ROOT / "data" / "arsiv" / "maclar.csv.gz", "rt", encoding="utf-8", newline="") as fh:
        r = tablo_hatalari(ArsivMaci, csv.DictReader(fh))
    assert r["bozuk"] == 0 and r["mukerrer"] == 0, r


def test_vektorel_maske_pydantic_ile_ayni():
    satirlar = [{**IYI, **d} for d in ({}, {"FTResult": "D"}, {"HTHome": "3"}, {"HTAway": ""}, {"FTHome": ""},
                                      {"MatchDate": "2019-12-31"}, {"AwayTeam": "nan"}, {"HomeTarget": "19"},
                                      {"OddAway": "1.09", "OddHome": "3.25", "OddDraw": "4.06"},
                                      {"FTHome": "16"}, {"AwayTeam": "arsenal"}, {"HomeCorners": "-2"})]
    beklenen = [satir_hatasi(MacSatiri, s) is not None for s in satirlar]
    assert list(gecersiz_mac_maskesi(pd.DataFrame(satirlar))) == beklenen


def test_load_matches_bozuk_ve_mukerreri_atar(tmp_path):
    from quantfoot.data.loader import load_matches

    rows = [IYI, dict(IYI), {**IYI, "MatchDate": "2024-08-24", "HomeTarget": "40"},
            {**IYI, "MatchDate": "2024-08-31", "HomeTeam": "Chelsea"}]
    pd.DataFrame(rows).to_csv(tmp_path / "matches.csv", index=False)
    df = load_matches(data_dir=tmp_path, require_odds=False)
    assert list(df["HomeTeam"]) == ["Arsenal", "Chelsea"]
