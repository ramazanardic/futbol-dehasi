"""Veri kesimi (2020-01-01): depoda ve yükleyicilerde eski satır kalmaz."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pandas as pd

from quantfoot.data.veri_kesimi import VERI_BASLANGIC, min_tarih, satir_tutulur, sezon_baslangic_yili, tarihi_oku

ROOT = Path(__file__).resolve().parents[1]


def test_satir_karari():
    assert VERI_BASLANGIC == "2020-01-01"
    assert satir_tutulur("2020-01-01")
    assert not satir_tutulur("2019-12-31")
    assert satir_tutulur("2020-03-01T19:00:00Z")
    assert not satir_tutulur("31/12/19")
    assert satir_tutulur("01/01/2020")
    assert satir_tutulur("2019-05-01", "2020/21") is False  # tarih sezondan önce gelir
    assert satir_tutulur("", "2020/21")
    assert not satir_tutulur("", "2019/20")  # tarihsiz 2019/20 satırı 2020 öncesi olabilir
    assert not satir_tutulur(None, None)
    assert sezon_baslangic_yili("2019-2020") == 2019 and sezon_baslangic_yili("x") is None
    assert tarihi_oku("bozuk") is None


def test_min_tarih_sinira_sikisir():
    assert min_tarih(None) == "2020-01-01"
    assert min_tarih("2014-01-01") == "2020-01-01"
    assert min_tarih("2023-07-01") == "2023-07-01"


def test_izlenen_veri_dosyalarinda_eski_satir_yok():
    spec = importlib.util.spec_from_file_location("veri_kesimi_betik", ROOT / "scripts" / "veri_kesimi.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for rel, tarih, sezon, takim in mod.DOSYALAR:
        if (ROOT / rel).exists():
            sonuc = mod.isle(rel, tarih, sezon, takim)
            assert sonuc["silinen"] == 0, f"{rel}: {sonuc['silinen']} satır 2020 öncesi ya da takımsız"


def test_load_matches_eski_satiri_almaz(tmp_path):
    from quantfoot.data.loader import load_matches

    rows = [
        {"Division": "E0", "MatchDate": "2019-08-10", "HomeTeam": "A", "AwayTeam": "B", "FTHome": 1, "FTAway": 0,
         "FTResult": "H"},
        {"Division": "E0", "MatchDate": "2021-08-10", "HomeTeam": "A", "AwayTeam": "B", "FTHome": 0, "FTAway": 0,
         "FTResult": "D"},
    ]
    pd.DataFrame(rows).to_csv(tmp_path / "matches.csv", index=False)
    df = load_matches(data_dir=tmp_path, require_odds=False, min_date="2010-01-01")
    assert list(df["MatchDate"].dt.year) == [2021]


def test_schochastics_nan_takim_adi_bos_sayilir():
    spec = importlib.util.spec_from_file_location("arsiv_2020_tamamla", ROOT / "scripts" / "arsiv_2020_tamamla.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod._metin(float("nan")) == "" and mod._metin(None) == "" and mod._metin(" nan ") == ""
    assert mod._metin(" Aziza ") == "Aziza"
