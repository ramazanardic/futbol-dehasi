"""Eksik liglerde yalnız son 2 sezon toplanır; daha eski ve tarihsiz satır elenir."""

from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

BUGUN = dt.date(2026, 11, 29)


def test_benioku_states_two_season_cap():
    txt = (Path(__file__).resolve().parents[1] / "data" / "arsiv" / "BENIOKU.md").read_text(encoding="utf-8").lower()
    assert "yalnız son 2 sezon" in txt or "yalniz son 2 sezon" in txt
    assert "2025" in txt and "2026" in txt
