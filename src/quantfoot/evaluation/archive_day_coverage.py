"""Read-only coverage diagnostic based on explicitly supplied daily source evidence."""

from collections import Counter, defaultdict
from datetime import date, datetime, timezone


def _score(value):
    if not isinstance(value, (tuple, list)) or len(value) != 2 or any(type(n) is not int or n < 0 for n in value):
        raise ValueError("invalid full-time score")
    return tuple(value)


def _index(day, rows):
    indexed = defaultdict(list)
    for home, away, kickoff, status, ft in rows:
        if not all(isinstance(team, str) and team.strip() for team in (home, away)) or home == away:
            raise ValueError("invalid ordered teams")
        instant = datetime.fromisoformat(kickoff)
        if instant.utcoffset() is None:
            raise ValueError("naive kickoff time")
        instant = instant.astimezone(timezone.utc)
        if instant.date() != day:
            raise ValueError("fixture is not on requested UTC date")
        if status not in {"FT", "PST", "CANC", "SCHEDULED", "LIVE"}:
            raise ValueError("unsupported fixture status")
        if status != "FT" and ft is not None:
            raise ValueError("full-time score on non-final fixture")
        indexed[home, away, instant].append((status, _score(ft) if status == "FT" else None))
    return indexed


def classify_day(day, *, official, provider, archive):
    """Compare one closed UTC date; inputs are pre-scoped to a single competition.

    Each source row is (ordered home, away, ISO kickoff, normalized status, FT or None).
    None means unavailable/incomplete source evidence; [] means a verified empty day.
    Use externally verified names, not fuzzy aliases. The legacy archive has no kickoff:
    pass date-scoped, unique ordered pair -> score entries, never collapsed conflicts.
    This function makes no claim about how or when a source was originally fetched.
    """
    day = date.fromisoformat(day)
    if official is None or provider is None:
        return {"day_status": "source_unavailable", "counts": {}, "fixtures": []}
    official, provider = _index(day, official), _index(day, provider)
    archive = {pair: _score(score) for pair, score in archive.items()}
    both = (official.keys() & provider.keys())
    pair_counts = Counter(key[:2] for key in official.keys() | provider.keys())
    evidence = []
    for key in sorted(official.keys() | provider.keys(), key=lambda k: (k[2], k[:2])):
        left, right = official.get(key, []), provider.get(key, [])
        if len(left) > 1 or len(right) > 1:
            reason = "duplicate_source_fixture"
        elif not left:
            reason = "provider_only"
        elif key not in both and left[0][0] == "FT":
            reason = "missing_provider_result"
        elif right and left[0][0] != right[0][0]:
            reason = "status_conflict"
        elif left[0][0] != "FT":
            reason = {"PST": "postponed", "CANC": "cancelled"}.get(left[0][0], "not_final")
        elif left[0][1] != right[0][1]:
            reason = "score_conflict"
        elif pair_counts[key[:2]] != 1:
            reason = "ambiguous_archive_fixture"
        else:
            score = archive.get(key[:2])
            reason = ("missing_archive_result" if score is None else
                      "present" if score == left[0][1] else "archive_score_conflict")
        evidence.append({"home": key[0], "away": key[1], "kickoff_utc": key[2].isoformat(), "status": reason})
    for home, away in sorted(archive.keys() - pair_counts.keys()):
        evidence.append({"home": home, "away": away, "kickoff_utc": None, "status": "archive_only"})
    counts = dict(Counter(row["status"] for row in evidence))
    verified_or_not_due = {"present", "missing_archive_result", "postponed", "cancelled"}
    if not counts:
        status = "no_scheduled_fixtures"
    elif counts.keys() - verified_or_not_due:
        status = "has_unresolved_evidence"
    elif "missing_archive_result" in counts:
        status = "verified_archive_gap"
    elif "present" in counts:
        status = "complete"
    else:
        status = "no_verified_final"
    return {"day_status": status, "counts": counts, "fixtures": evidence}
