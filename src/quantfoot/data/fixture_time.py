"""Fixture clocks: source timezone is not the calendar used for user-facing days."""

from __future__ import annotations

import datetime as dt
from collections.abc import Iterable, Mapping
from zoneinfo import ZoneInfo

UTC = dt.timezone.utc
ISTANBUL = ZoneInfo("Europe/Istanbul")
LONDON = ZoneInfo("Europe/London")
EASTERN = ZoneInfo("America/New_York")
KICKOFF_FIELDS = ("kickoff_iso", "kickoff_utc", "ko", "kickoff")


def wall_clock_utc(stamp: dt.datetime, zone: dt.tzinfo) -> dt.datetime | None:
    """Translate a unique civil time. Do not guess which instant a DST overlap denotes."""
    options = {stamp.replace(tzinfo=zone, fold=fold).astimezone(UTC) for fold in (0, 1)}
    valid = {t for t in options if t.astimezone(zone).replace(tzinfo=None) == stamp}
    return next(iter(valid)) if len(valid) == 1 else None


def fixture_time(value, *, legacy_istanbul: bool = False) -> dt.datetime | None:
    if value is None or (not isinstance(value, dt.datetime) and len(str(value).strip()) <= 10):
        return None
    try:
        stamp = value if isinstance(value, dt.datetime) else dt.datetime.fromisoformat(str(value).strip())
        if stamp.utcoffset() is None:
            return wall_clock_utc(stamp, ISTANBUL) if legacy_istanbul else None
        return stamp.astimezone(UTC)
    except (ValueError, TypeError, OverflowError):
        return None


def recorded_kickoff(item: Mapping) -> dt.datetime | None:
    """Explicit ISO/UTC columns never fall back to a legacy display time when invalid."""
    for key in KICKOFF_FIELDS:
        if item.get(key) not in (None, ""):
            return fixture_time(item[key], legacy_istanbul=key in ("ko", "kickoff"))
    return None


def provider_dates(times: Iterable, zones: tuple[dt.tzinfo, ...],
                   *, tolerance_min: int = 0) -> list[dt.date]:
    days = set()
    margin = dt.timedelta(minutes=tolerance_min)
    for value in times:
        stamp = fixture_time(value)
        if stamp is not None:
            for zone in zones:
                for instant in (stamp - margin, stamp, stamp + margin):
                    days.add(instant.astimezone(zone).date())
    return sorted(days)
