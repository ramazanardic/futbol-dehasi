"""Source exclusions for current analysis; historical files are left intact."""
from urllib.parse import urlsplit


def is_fotmob(value: object) -> bool:
    if not isinstance(value, str):
        return False
    text = value.strip().casefold()
    if text.startswith(("http://", "https://", "//")):
        try:
            host = (urlsplit(text).hostname or "").rstrip(".")
        except ValueError:
            return False
        return host == "fotmob.com" or host.endswith(".fotmob.com")
    return text.startswith("fotmob") or text == "www.fotmob.com"


def discard_fotmob_research(match: dict) -> dict:
    """Remove old FotMob evidence from a match in memory, not from disk."""
    old = match.get("research")
    if not isinstance(old, dict):
        return match
    if "fotmob" not in old and not any(is_fotmob(f) for f in old.get("flags") or []):
        return match
    research = dict(old)
    research.pop("fotmob", None)
    research["flags"] = [f for f in old.get("flags") or [] if not is_fotmob(f)]
    teams = {}
    for side, value in (old.get("teams") or {}).items():
        if isinstance(value, dict):
            team = dict(value)
            team.pop("fotmob_unavailable", None)
            # Old snapshots copied the provider's confirmation into the ESPN slot.
            # Actual ESPN lineups carry their own data rather than just this flag.
            if not (team.get("lineup_evidence") or {}).get("current_xi_complete"):
                team.pop("lineup_announced", None)
            if set(team) == {"name"}:
                continue
            teams[side] = team
    research["teams"] = teams
    return {**match, "research": research}


def discard_fotmob_snapshot(doc: dict) -> dict:
    if not isinstance(doc, dict) or not isinstance(doc.get("matches"), list):
        return doc
    return {**doc, "matches": [discard_fotmob_research(m) if isinstance(m, dict) else m
                                  for m in doc["matches"]]}



def without_fotmob_note(value):
    """Ignore explicitly attributed rows when using research notes, without rewriting archives."""
    if isinstance(value, dict):
        if any(is_fotmob(value.get(key)) for key in ("source", "kaynak", "url", "baslik")):
            return {}
        return {k: without_fotmob_note(v) for k, v in value.items()}
    if isinstance(value, list):
        return [clean for item in value if (clean := without_fotmob_note(item)) or not isinstance(item, dict)]
    return value


def note_has_fotmob_source(value) -> bool:
    if isinstance(value, dict):
        return any(is_fotmob(value.get(key)) for key in ("source", "kaynak", "url", "baslik")) or any(
            note_has_fotmob_source(v) for v in value.values()
        )
    if isinstance(value, list):
        return any(note_has_fotmob_source(v) for v in value)
    return False
