"""Eksik liglerde yalnız son 2 sezon toplanır; daha eski ve tarihsiz satır elenir."""

from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from quantfoot.data.son_2_sezon import (
    izinli_sezon_yillari,
    sezon_etiketi_izinli,
    son_2_sezon_baslangic,
    tarih_izinli,
)

BUGUN = dt.date(2026, 11, 29)


def test_takvim_ligi_2025_ve_2026():
    assert son_2_sezon_baslangic(BUGUN, takvim_ligi=True) == dt.date(2025, 1, 1)
    assert izinli_sezon_yillari(BUGUN, takvim_ligi=True) == (2025, 2026)
    assert tarih_izinli("2025-01-01", BUGUN, takvim_ligi=True)
    assert not tarih_izinli("2024-12-31", BUGUN, takvim_ligi=True)
    assert tarih_izinli("2026-11-29", BUGUN, takvim_ligi=True)
    assert not tarih_izinli("2026-11-30", BUGUN, takvim_ligi=True)  # gelecek
    assert not tarih_izinli("", BUGUN, takvim_ligi=True)
    assert not tarih_izinli(None, BUGUN, takvim_ligi=True)


def test_sezonluk_lig_2025_26_ve_2026_27():
    assert son_2_sezon_baslangic(BUGUN, takvim_ligi=False) == dt.date(2025, 7, 1)
    assert izinli_sezon_yillari(BUGUN, takvim_ligi=False) == (2025, 2026)
    assert tarih_izinli("2025-07-01", BUGUN, takvim_ligi=False)
    assert not tarih_izinli("2025-06-30", BUGUN, takvim_ligi=False)  # 2024/25
    assert sezon_etiketi_izinli("2025/26", BUGUN, takvim_ligi=False)
    assert sezon_etiketi_izinli("2026-27", BUGUN, takvim_ligi=False)
    assert not sezon_etiketi_izinli("2024/25", BUGUN, takvim_ligi=False)
    assert not sezon_etiketi_izinli("2024", BUGUN, takvim_ligi=True)
    assert sezon_etiketi_izinli("2025", BUGUN, takvim_ligi=True)
    assert sezon_etiketi_izinli("2026", BUGUN, takvim_ligi=True)


def test_benioku_states_two_season_cap():
    txt = (Path(__file__).resolve().parents[1] / "data" / "arsiv" / "BENIOKU.md").read_text(encoding="utf-8").lower()
    assert "yalnız son 2 sezon" in txt or "yalniz son 2 sezon" in txt
    assert "2025" in txt and "2026" in txt
