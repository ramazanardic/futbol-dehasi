"""Shared eligibility rule for football research, predictions and reporting."""
from collections.abc import Mapping
from functools import lru_cache
import re
import unicodedata

_MARKER = re.compile(
    r"\b(?:kadin(?:lar)?|bayan(?:lar)?|women(?:['’]?s)?|woman|ladies|girls?|female|"
    r"frauen(?:liga|bundesliga|fussball)?|damen\w*|vrouwen\w*|femenin\w*|feminin\w*|femminil\w*|femeni|femenil|liga f|fem|"
    r"damallsvenskan|nwsl|wsl2?|uwcl|wwc|wleague|wfc|superligafemenina|"
    r"copa de la reina|shebelieves|arnold[\s.]+clark|pinatar[\s.]+cup)\b"
    r"|[\[(]\s*(?:k|w|f|kad|fem)\s*[\])]|\.w\.|\bfc\.w[a-z]+\d+\b"
)
_TEAM_SUFFIX = re.compile(r"\s+w(?:\s+u-?\d{2})?$", re.I)


@lru_cache(maxsize=8192)
def _marked(value: str, team: bool) -> bool:
    text = unicodedata.normalize("NFKD", value.casefold().replace("ı", "i").replace("_", " "))
    text = "".join(c for c in text if not unicodedata.combining(c)).strip()
    return bool(_MARKER.search(text) or (team and _TEAM_SUFFIX.search(text)))


def is_women_match(league: str, home: str, away: str) -> bool:
    return (_marked(str(league or ""), False) or _marked(str(home or ""), True)
            or _marked(str(away or ""), True))


def excluded(row: Mapping) -> bool:
    """Check provider metadata before names are shortened or detached from a fixture."""
    if not isinstance(row, Mapping):
        return _marked(str(row or ""), False)
    if row.get("isWomen") is True or row.get("women") is True:
        return True
    if str(row.get("gender") or row.get("sex") or "").casefold() in {"f", "w", "female", "women"}:
        return True
    for key in ("league", "league_name", "league_slug", "league_code", "lig", "lig_adi", "competition", "yarisma",
                "tournament", "sport_key", "sport_title", "LN", "Div", "Division", "mac", "name", "slug"):
        if row.get(key) and _marked(str(row[key]), False):
            return True
    for key in ("home", "away", "ev", "dep", "HN", "AN", "HomeTeam", "AwayTeam", "home_team", "away_team",
                "displayName", "shortDisplayName"):
        if row.get(key) and _marked(str(row[key]), True):
            return True
    return False
