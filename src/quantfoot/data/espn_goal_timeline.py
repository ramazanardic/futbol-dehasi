"""Cross-check ESPN regulation half scores against observed goal events."""
from __future__ import annotations

import re

_MINUTE = re.compile(r"([0-9]{1,3})'?(?:\+([0-9]{1,2})'?)?")


def _id(value: object) -> str:
    return str(value) if type(value) in (int, str) and str(value).isdigit() else ""


def _goal_counts(rows: object, teams: tuple[str, str]):
    """Return observed regulation counts, never treating an empty feed as evidence."""
    if not isinstance(rows, list) or not rows or not all(isinstance(row, dict) for row in rows):
        return None
    seen = set()
    counts = [[0, 0], [0, 0]]
    for row in rows:
        if row.get("scoringPlay") is not True:
            continue
        side = row.get("team")
        team_id = _id(side.get("id")) if isinstance(side, dict) else ""
        if row.get("shootout") is True:
            continue
        # The goal may be recorded against the player rather than the scoring side.
        if team_id not in teams or row.get("ownGoal") is True or row.get("scoreValue", 1) != 1:
            return None
        clock = row.get("clock")
        label = clock.get("displayValue") if isinstance(clock, dict) else None
        parsed = _MINUTE.fullmatch(label.strip()) if isinstance(label, str) else None
        if not parsed:
            return None
        minute = int(parsed[1])
        extra = int(parsed[2]) if parsed[2] else None
        period = row.get("period")
        if isinstance(period, dict):
            period = period.get("number")
        if period is not None and (type(period) is not int or period not in (1, 2, 3, 4, 5)):
            return None
        if not 1 <= minute <= 120:
            return None
        if period is not None and period > 2:
            continue
        if minute > 90:
            if period is not None:
                return None
            continue
        if not minute or (extra is not None and (not extra or minute not in (45, 90))):
            return None
        half = 0 if minute <= 45 else 1
        if period is not None and period != half + 1:
            return None
        participants = row.get("participants", row.get("athletesInvolved", []))
        if not isinstance(participants, list) or not all(isinstance(p, dict) for p in participants):
            return None
        athlete_ids = []
        for participant in participants:
            athlete = participant.get("athlete", participant)
            if isinstance(athlete, dict) and (aid := _id(athlete.get("id"))):
                athlete_ids.append(aid)
        fingerprint = (team_id, minute, extra, tuple(athlete_ids))
        event_id = _id(row.get("id"))
        if fingerprint in seen or (event_id and event_id in seen):
            return None  # no false contradiction from duplicate plays
        seen.add(fingerprint)
        if event_id:
            seen.add(event_id)
        counts[half][teams.index(team_id)] += 1
    if not seen:
        return None
    return tuple(counts[0]), tuple(counts[1])


def check_half_score(payload: dict, competition: dict, sides: dict, half: tuple | None, ft: tuple) -> str:
    """Identify conflicts or lack of evidence without supplying a replacement result."""
    team_ids = []
    for side in ("home", "away"):
        entry = sides[side]
        team = entry.get("team")
        team_ids.append(_id(team.get("id")) if isinstance(team, dict) else _id(entry.get("id")))
    complete_agreement = ht_conflict = False
    if all(team_ids) and len(set(team_ids)) == 2:
        # These two feeds are alternative views of the same plays; never sum them.
        for feed in (competition.get("details"), payload.get("keyEvents")):
            counts = _goal_counts(feed, tuple(team_ids))
            if counts is None:
                continue
            first, second = counts
            total = tuple(a + b for a, b in zip(first, second))
            if any(a > b for a, b in zip(total, ft)):
                return "ft_conflict"
            ht_conflict |= half is not None and (
                any(a > b for a, b in zip(first, half))
                or any(a > b - c for a, b, c in zip(second, ft, half))
            )
            complete_agreement |= total == ft and first == half
    if ht_conflict:
        return "ht_conflict"
    if half is None:
        return "missing"
    if complete_agreement:
        return "timeline"
    if half == ft == (0, 0):
        return "ft_goalless"
    if half == (0, 0):
        # A known ESPN placeholder is 0–0 at HT with all goals in period 2.
        return "unverified_zero"
    return "period_scores"
