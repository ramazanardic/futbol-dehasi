"""Market-output invariants shared by publication and selection consumers."""
from __future__ import annotations

import math

BOTH_HALVES_BTTS = "İki Yarıda KG Var"
_BTTS_ALIASES = {
    "KGKG": BOTH_HALVES_BTTS, "1Y ve 2Y KG Var": BOTH_HALVES_BTTS,
    "İY KG Var & 2Y KG Var": BOTH_HALVES_BTTS, "2Y KG Var & İY KG Var": BOTH_HALVES_BTTS,
    "1. Yarı KG Var": "İY KG Var", "2. Yarı KG Var": "2Y KG Var",
    "İY KG Yok": "DEĞİL(İY KG Var)", "2Y KG Yok": "DEĞİL(2Y KG Var)",
    "1. Yarı KG Yok": "DEĞİL(İY KG Var)", "2. Yarı KG Yok": "DEĞİL(2Y KG Var)",
    "KG Yok": "DEĞİL(KG Var)",
}
# A child outcome cannot be more probable than any of its necessary parents.
NECESSARY_PARENTS = {
    BOTH_HALVES_BTTS: ("İY KG Var", "2Y KG Var", "KG Var"),
    "İY KG Var": ("KG Var",),
    "2Y KG Var": ("KG Var",),
}
BTTS_EVENTS = frozenset(NECESSARY_PARENTS) | {"KG Var"}
ROUNDING_TOLERANCE = 2e-5  # published probabilities are rounded to five decimals


def canonical_btts(raw: str) -> tuple[str, bool]:
    text = " ".join((raw or "").split())
    negative = text.startswith("DEĞİL(") and text.endswith(")")
    if negative:
        text = text[6:-1]
    text = _BTTS_ALIASES.get(text, text)
    if text.startswith("DEĞİL(") and text.endswith(")"):
        negative = not negative
        text = text[6:-1]
    return text, negative


def btts_conflicts(rows, *, field: str = "fair_prob") -> dict[str, list[str]]:
    """Detect a contradiction only when both values exist; never impute a missing probability."""
    values: dict[str, list[float]] = {}
    for row in rows:
        name, negative = canonical_btts(row.get("name", ""))
        p = row.get(field)
        if name not in BTTS_EVENTS or type(p) not in (int, float) or not math.isfinite(p) or not 0 <= p <= 1:
            continue
        values.setdefault(name, []).append(1 - p if negative else p)
    bad = {name: [name] for name, probs in values.items() if max(probs) - min(probs) > ROUNDING_TOLERANCE}
    # A conflicting parent itself is unavailable, not a sound comparator.
    for child, parents in NECESSARY_PARENTS.items():
        if child not in values:
            continue
        for parent in parents:
            if parent in values and max(values[child]) > min(values[parent]) + ROUNDING_TOLERANCE:
                bad.setdefault(child, []).append(parent)
    return bad
