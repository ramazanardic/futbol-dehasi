"""Exact aliases for high-risk team-name collisions across model inputs."""
from __future__ import annotations

import re
import unicodedata

_MADRID = re.compile(r"^(atletico|atl|ath|real|r) madrid(?: (.+))?$")
_SQUADS = {
    "": "first", "b": "b", "ii": "b", "reserves": "b", "castilla": "b",
    "c": "c", "iii": "c", "k": "women", "w": "women", "women": "women",
    "femenino": "women", "femenina": "women",
}


def madrid_team_identity(name: str) -> tuple[str, str] | None:
    """Canonical Madrid club and squad for verified provider spellings.

    Unknown suffixes are kept distinct rather than discarded.
    """
    folded = unicodedata.normalize("NFKD", (name or "").casefold())
    ascii_name = folded.encode("ascii", "ignore").decode()
    normalized = re.sub(r"[^a-z0-9]+", " ", ascii_name)
    tokens = [t for t in normalized.split() if t not in {"club", "cf", "fc", "de", "sad"}]
    key = " ".join(tokens)
    if key == "real madrid castilla" or key == "castilla":
        return "real madrid", "b"
    m = _MADRID.fullmatch(key)
    if not m:
        return None
    suffix = re.sub(r"^u (\d{2})$", r"u\1", m[2] or "")
    return ("real madrid" if m[1] in {"real", "r"} else "atletico madrid",
            _SQUADS.get(suffix, suffix))


def protected_team_score(query: str, candidate: str) -> float | None:
    """None leaves existing fuzzy logic intact; a protected mismatch is final."""
    a, b = madrid_team_identity(query), madrid_team_identity(candidate)
    if a is None and b is None:
        return None
    return float(a is not None and a == b)
