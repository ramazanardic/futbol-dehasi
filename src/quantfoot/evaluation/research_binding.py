"""Bind pre-match research to the fixture and actual model/market inputs it evaluated."""
from __future__ import annotations

import hashlib
import json

from quantfoot.evaluation.forecast_timing import aware_timestamp

_CONTEXT = (
    "home", "away", "league", "reference", "ref_fetched_utc", "reference_members",
    "status", "research", "research_block", "fair_1x2", "mu_home", "mu_away",
    "ref_ou", "ref_ah", "ref_ou_members", "ref_ah_members", "clv_ref_source",
    "steam_1x2", "consensus_dispersion",
)
_SELECTION = (
    "key", "name", "market", "selection", "odds", "fair_prob", "direct",
    "clv_ref_source", "reference_members", "ref_fetched_utc", "mbs",
)


def _context(match: dict):
    ko = aware_timestamp(match.get("kickoff_iso"))
    if (ko is None or match.get("code") is None
            or not all(isinstance(match.get(k), str) and match[k].strip() for k in ("home", "away", "league"))):
        return None
    return [str(match["code"]), ko.isoformat(), [match.get(k) for k in _CONTEXT]]


def _digest(value) -> str | None:
    try:
        payload = json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False, separators=(",", ":"))
    except (TypeError, ValueError):
        return None
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def match_basis(match: dict) -> str | None:
    """A fresh export only inherits picks when the complete input/offer set is unchanged."""
    context = _context(match)
    if context is None:
        return None
    choices = [[s.get(k) for k in _SELECTION] for s in match.get("selections") or [] if isinstance(s, dict)]
    return _digest([context, choices])


def selection_basis(match: dict, key: str | None) -> str | None:
    """Bind a simulation veto to the exact market key, current quote and fixture."""
    context = _context(match)
    if context is None or not isinstance(key, str) or not key:
        return None
    choices = [s for s in match.get("selections") or [] if isinstance(s, dict) and s.get("key") == key]
    return _digest([context, [choices[0].get(k) for k in _SELECTION]]) if len(choices) == 1 else None
