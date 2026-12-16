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


_MILAN_SQUADS = {
    **_SQUADS,
    "u19": "u19", "u20": "u20", "u21": "u21", "u23": "u23",
    "primavera": "reserve", "futuro": "b", "femminile": "women", "next gen": "b",
}


def milan_team_identity(name: str) -> tuple[str, str] | None:
    """Inter Milan, AC Milan ve Brezilya SC Internacional kimliklerini ayırır."""
    folded = unicodedata.normalize("NFKD", (name or "").casefold())
    ascii_name = folded.encode("ascii", "ignore").decode()
    normalized = re.sub(r"[^a-z0-9]+", " ", ascii_name)
    tokens = [t for t in normalized.split() if t not in {"club", "cf", "fc", "ac", "sc", "sport", "de", "sad", "calcio", "associazione"}]
    if not tokens:
        return None
    if len(tokens) >= 2 and tokens[-2] == "next" and tokens[-1] == "gen":
        squad = "b"
        base = " ".join(tokens[:-2])
    elif len(tokens) >= 2 and tokens[-2] == "u" and tokens[-1].isdigit():
        squad = f"u{tokens[-1]}"
        base = " ".join(tokens[:-2])
    elif tokens[-1] in _MILAN_SQUADS and len(tokens) > 1:
        squad = _MILAN_SQUADS[tokens[-1]]
        base = " ".join(tokens[:-1])
    else:
        squad = "first"
        base = " ".join(tokens)
    # The Finnish club also officially uses "FC Inter"; the prefix alone
    # cannot identify a country. Require a city or unambiguous longer name.
    if normalized.strip() == "fc inter":
        return "inter ambiguous", squad
    if base in {"inter turku", "international turku"}:
        return "inter turku", squad
    if base in {"inter", "inter milan", "internazionale", "internazionale milano"}:
        return "inter milan", squad
    if base in {"milan"}:
        return "ac milan", squad
    if base in {"internacional", "internacional porto alegre"}:
        return "internacional", squad
    return None


def _has_cross_region_collision(a: str, b: str) -> bool:
    """Farklı ülkelerin/şehirlerin adaş kulüpleri için çarpışma engeli."""
    la, lb = (a or "").casefold(), (b or "").casefold()
    na = unicodedata.normalize("NFKD", la).encode("ascii", "ignore").decode()
    nb = unicodedata.normalize("NFKD", lb).encode("ascii", "ignore").decode()
    ta = set(re.sub(r"[^a-z0-9]+", " ", na).split())
    tb = set(re.sub(r"[^a-z0-9]+", " ", nb).split())

    # Kıtasal / şehir ekiyle ayrılan kulüpler
    for marker in ("sarandi", "wels", "limassol", "nicosia"):
        if (marker in ta) != (marker in tb):
            return True
    if ("valle" in ta and "del" in ta) != ("valle" in tb and "del" in tb):
        return True
    # Barcelona SC (Ekvador) vs FC Barcelona (İspanya)
    barca_sc_a = bool(re.search(r"\bbarcelona\s+(?:s\.?c\.?|guayaquil)\b", na))
    barca_sc_b = bool(re.search(r"\bbarcelona\s+(?:s\.?c\.?|guayaquil)\b", nb))
    if barca_sc_a != barca_sc_b:
        return True
    # Hibernians (Malta) vs Hibernian (İskoçya)
    if (("hibernians" in ta and "hibernian" in tb) or ("hibernian" in ta and "hibernians" in tb)):
        return True
    # Köln kulüpleri (1. FC Köln vs Fortuna Köln vs Viktoria Köln)
    if "koln" in (ta & tb):
        for prefix in ("fortuna", "viktoria"):
            if (prefix in ta) != (prefix in tb):
                return True
    return False


def protected_team_score(query: str, candidate: str) -> float | None:
    """None leaves existing fuzzy logic intact; a protected mismatch is final."""
    a, b = madrid_team_identity(query), madrid_team_identity(candidate)
    if a is not None or b is not None:
        return float(a is not None and a == b)
    ma, mb = milan_team_identity(query), milan_team_identity(candidate)
    if ma is not None or mb is not None:
        return float(ma is not None and ma == mb)
    if _has_cross_region_collision(query, candidate):
        return 0.0
    return None
