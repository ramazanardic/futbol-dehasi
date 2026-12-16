"""Fixture clocks: source timezone is not the calendar used for user-facing days."""

from __future__ import annotations

import datetime as dt
import unicodedata
from collections.abc import Iterable, Mapping
from zoneinfo import ZoneInfo

UTC = dt.timezone.utc
ISTANBUL = ZoneInfo("Europe/Istanbul")
LONDON = ZoneInfo("Europe/London")
EASTERN = ZoneInfo("America/New_York")
KICKOFF_FIELDS = ("kickoff_iso", "kickoff_utc", "ko", "kickoff")


def _team_name(value) -> str:
    return " ".join(unicodedata.normalize("NFKC", value).casefold().split()) if isinstance(value, str) else ""


def fixture_teams(home: str | None, away: str | None) -> tuple[str, str] | None:
    """Retain squad/age tokens; compare names, not fuzzy aliases or team prefixes."""
    h, a = _team_name(home), _team_name(away)
    return (h, a) if h and a else None


def teams_from_match(match: str | None) -> tuple[str, str] | None:
    if not isinstance(match, str) or match.count(" - ") != 1:
        return None
    return fixture_teams(*match.split(" - ", 1))


def wall_clock_utc(stamp: dt.datetime, zone: dt.tzinfo) -> dt.datetime | None:
    """Translate a unique civil time. Do not guess which instant a DST overlap denotes."""
    options = {stamp.replace(tzinfo=zone, fold=fold).astimezone(UTC) for fold in (0, 1)}
    valid = {t for t in options if t.astimezone(zone).replace(tzinfo=None) == stamp}
    return next(iter(valid)) if len(valid) == 1 else None


def football_data_kickoff(date_s: str, time_s: str) -> dt.datetime | None:
    """Parse documented UK wall time without guessing a missing or ambiguous clock."""
    ds, ts = (date_s or "").strip(), (time_s or "").strip()
    if not ds or not ts:
        return None
    # Football-Data's archived English and Spanish fixtures both use UK wall time.
    for fmt in ("%d/%m/%Y %H:%M", "%d/%m/%y %H:%M", "%Y-%m-%d %H:%M"):
        try:
            naive = dt.datetime.strptime(f"{ds} {ts}", fmt)
        except ValueError:
            continue
        return wall_clock_utc(naive, LONDON)
    return None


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


def fixture_result_names(record: Mapping, side: str) -> tuple[str, ...]:
    """Only accept the provider's explicit alternatives for this same event and side."""
    aliases = record.get(f"{side}_aliases")
    if not isinstance(aliases, (tuple, list)):
        aliases = []
    return tuple(dict.fromkeys(v.strip() for v in [record.get(side), *aliases]
                               if isinstance(v, str) and v.strip()))


def result_matches_fixture(row: Mapping, result: Mapping, *, require_evidence: bool = False) -> bool:
    """Refuse known mismatches; certified reports/corrections require independent fixture evidence."""
    if not isinstance(result, Mapping):
        return False
    teams = fixture_teams(row.get("home"), row.get("away")) or teams_from_match(row.get("match") or row.get("mac"))
    h_names, a_names = ({_team_name(v) for v in fixture_result_names(result, side)} for side in ("home", "away"))
    if teams and ((h_names and teams[0] not in h_names) or (a_names and teams[1] not in a_names)):
        return False
    ko = recorded_kickoff(row)
    result_ko = recorded_kickoff(result)
    if any(result.get(key) not in (None, "") for key in KICKOFF_FIELDS) and result_ko is None:
        return False
    if ko and result_ko:
        same_clock = ko == result_ko
        if not same_clock:
            return False
    else:
        match_date = ko.astimezone(ISTANBUL).date().isoformat() if ko else row.get("tarih")
        dates = result.get("fixture_dates")
        same_clock = bool(match_date and isinstance(dates, (list, tuple)) and match_date in dates)
        if match_date and dates and not same_clock:
            return False
    return not require_evidence or bool(teams and teams[0] in h_names and teams[1] in a_names and same_clock)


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
