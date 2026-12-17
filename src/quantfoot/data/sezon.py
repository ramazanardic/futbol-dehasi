"""Kulüp futbolu sezon kodu (denetim Y26): tek yerde, tarihe göre.

Sezon 1 Temmuz'da başlar; 2026-12-17 → "2627", 2027-07-01 → "2728".
"""

from __future__ import annotations

import datetime as dt
from collections.abc import Iterable


def season_start(day: dt.date) -> dt.date:
    year = day.year if day.month >= 7 else day.year - 1
    return dt.date(year, 7, 1)


def season_code(day: dt.date | None = None) -> str:
    s = season_start(day or dt.date.today())
    return f"{s.year % 100:02d}{(s.year + 1) % 100:02d}"


def season_codes(days: Iterable[dt.date]) -> list[str]:
    """Bir gün aralığının dokunduğu sezon kodları, eskiden yeniye."""
    return sorted({season_code(d) for d in days}, key=lambda c: season_start_from_code(c))


def season_start_from_code(code: str) -> dt.date:
    yy = int(code[:2])
    return dt.date(2000 + yy if yy < 90 else 1900 + yy, 7, 1)
