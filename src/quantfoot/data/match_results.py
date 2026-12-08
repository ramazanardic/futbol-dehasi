"""Bookmaker-agnostic match result validation, score parsing, and timezone helpers."""

from __future__ import annotations

import datetime as dt
import re

FINISHED = {"MS", "UZT", "PEN", "FT", "AET"}
TSI = dt.timezone(dt.timedelta(hours=3))
MATCH_DAY_START = dt.time(7)


def match_day(now: dt.datetime | None = None) -> str:
    """Return the Istanbul calendar date at the start of the active 07:00–07:00 match day."""
    now = now or dt.datetime.now(TSI)
    local = now.replace(tzinfo=TSI) if now.tzinfo is None else now.astimezone(TSI)
    return (local.date() - dt.timedelta(days=local.time() < MATCH_DAY_START)).isoformat()


def _score_integer(value: object) -> int | None:
    """Accept explicit nonnegative integers, not nulls, booleans, or rounded values."""
    if type(value) is int:
        return value if value >= 0 else None
    if isinstance(value, str) and re.fullmatch(r"[0-9]+", value.strip()):
        try:
            return int(value)
        except ValueError:
            pass
    return None


def finished_score_pairs(match: dict) -> tuple[tuple[int, int] | None, tuple[int, int] | None]:
    """Return independent explicit HT and regulation scores from a finished fixture payload."""
    status, scores = match.get("ST"), match.get("ES")
    if not isinstance(status, str) or status not in FINISHED or not isinstance(scores, (list, tuple)):
        return None, None
    sc: dict[int, tuple[int, int] | None] = {}
    for entry in scores:
        if not isinstance(entry, dict) or (kind := _score_integer(entry.get("T"))) not in (1, 2, 3):
            continue
        home, away = _score_integer(entry.get("H")), _score_integer(entry.get("A"))
        pair = (home, away) if home is not None and away is not None else None
        sc[kind] = None if kind in sc and sc[kind] != pair else pair
    if status in ("MS", "FT") and sc.get(3) is not None and sc.get(1) is not None and sc[1] != sc[3]:
        return sc.get(2), None
    return sc.get(2), sc.get(3, sc.get(1) if status in ("MS", "FT") else None)


def confirmed_result_scores(result: dict | None) -> tuple[tuple[int, int], tuple[int, int]] | None:
    """Validate a canonical completed match result before using it in any evaluation metric."""
    if not isinstance(result, dict) or result.get("completed") is not True or result.get("result_conflict"):
        return None
    status = result.get("status")
    if status is not None and (not isinstance(status, str) or status not in FINISHED):
        return None
    ht, ft = result.get("ht"), result.get("ft90")
    if (
        not all(isinstance(x, (list, tuple)) and len(x) == 2 for x in (ht, ft))
        or not all(type(g) is int and g >= 0 for g in (*ht, *ft))
        or any(h > f for h, f in zip(ht, ft))
    ):
        return None
    return tuple(ht), tuple(ft)
