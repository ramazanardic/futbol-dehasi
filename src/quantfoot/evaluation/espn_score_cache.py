"""Read legacy ESPN results safely, without changing regulation scores or receipts."""
from __future__ import annotations

from quantfoot.data.arsiv import espn_score_status
from quantfoot.evaluation.settlement import _pair

PENDING = "legacy_unverified_zero"
CONFLICT = "legacy_refresh_score_conflict"
PHASES = {"FT", "AET", "PEN"}


def _phase(record: dict) -> str | None:
    return espn_score_status(record.get("status"))


def _pending_half(record: dict | None) -> bool:
    if (not isinstance(record, dict) or record.get("completed") is not True
            or record.get("result_conflict") or _phase(record) not in PHASES):
        return False
    ft = _pair(record.get("ft90"))
    if ft is None:
        return False
    evidence = record.get("ht_evidence")
    return (evidence in (PENDING, CONFLICT, "unverified_zero", "ht_conflict")
            or (ft != (0, 0) and _pair(record.get("ht")) == (0, 0) and evidence != "timeline"))


def safe_cached_espn_score(record: dict | None) -> dict:
    """Hide an unsupported legacy 0–0 half before weighing any market."""
    if not isinstance(record, dict):
        return {}
    if not _pending_half(record):
        return record
    evidence = record.get("ht_evidence")
    return {**record, "ht": None, "ht_evidence": evidence if evidence in (CONFLICT, "ht_conflict", "unverified_zero") else PENDING}


def espn_cache_needs_refresh(record: dict | None) -> bool:
    return not isinstance(record, dict) or record.get("completed") is not True or _pending_half(record)


def refresh_cached_espn_score(record: dict | None, fresh: dict | None) -> dict:
    """A suspect half may be updated only by evidence that agrees on 90-minute totals."""
    if not _pending_half(record):
        return record if not espn_cache_needs_refresh(record) else safe_cached_espn_score(fresh)
    result = safe_cached_espn_score(record)
    if not isinstance(fresh, dict) or fresh.get("completed") is not True or fresh.get("result_conflict"):
        return result
    old_ft, new_ft = _pair(result.get("ft90")), _pair(fresh.get("ft90"))
    if new_ft is None:
        return result
    if old_ft != new_ft or _phase(fresh) != _phase(record):
        return {**result, "ht_evidence": CONFLICT}
    new_ht = _pair(fresh.get("ht"))
    if (fresh.get("ht_evidence") == "timeline" and new_ht is not None
            and all(a <= b for a, b in zip(new_ht, old_ft, strict=True))):
        return {**result, "ht": list(new_ht), "ht_evidence": "timeline"}
    return result
