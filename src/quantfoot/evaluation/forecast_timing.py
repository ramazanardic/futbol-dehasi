"""Classify reported publication timing without treating missing metadata as evidence."""
from __future__ import annotations

import datetime as dt
from collections.abc import Mapping

TSI = dt.timezone(dt.timedelta(hours=3))


def _timestamp(value) -> dt.datetime | None:
    if value is None or isinstance(value, dt.date) and not isinstance(value, dt.datetime):
        return None
    s = str(value).strip()
    if len(s) <= 10:
        return None
    try:
        stamp = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
        return stamp if stamp.tzinfo is not None else stamp.replace(tzinfo=TSI)
    except ValueError:
        return None


def aware_timestamp(value) -> dt.datetime | None:
    """Parse evidence timestamps only when the timezone is explicit."""
    try:
        stamp = value if isinstance(value, dt.datetime) else dt.datetime.fromisoformat(str(value))
        return stamp.astimezone(dt.timezone.utc) if stamp.utcoffset() is not None else None
    except (ValueError, TypeError, OverflowError):
        return None


def forecast_timing(row: Mapping, day: str) -> str:
    kickoff = next((t for key in ("kickoff_iso", "kickoff_utc", "kickoff", "baslama_zamani", "ko")
                    if (t := _timestamp(row.get(key))) is not None), None)
    if kickoff is None:
        clock = row.get("saat") or row.get("saat_tsi")
        kickoff = _timestamp(f"{str(row.get('tarih') or day)[:10]}T{clock}") if clock else None
    dates = [_timestamp(row.get(key)) for key in ("tahmin_zamani", "predicted_at", "decision_utc", "published_at",
                                                 "placed_at", "created_at", "recorded_at") if row.get(key)]
    if kickoff is None or not dates:
        return "unknown"
    if any(t is not None and t >= kickoff for t in dates):
        return "late"
    return "unknown" if any(t is None for t in dates) else "prematch"
