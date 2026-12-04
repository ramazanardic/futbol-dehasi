"""Common readers for archived evaluations (not evidence of played wagers)."""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

LEGACY_LAST_DAY = "2026-11-19"


def coupon_is_published(path: Path, payload: dict) -> bool:
    """An old packet is standalone; a batch packet is invisible until its commit exists."""
    token = payload.get("publication_batch")
    if token is None:
        return True
    if not isinstance(token, str) or not re.fullmatch(r"[a-f0-9]{32}", token):
        return False
    try:
        marker = json.loads((path.parent / "kupon_yayinlari" / (token + ".json")).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    packets = marker.get("packets") if isinstance(marker, dict) and marker.get("id") == token else None
    return (isinstance(packets, list) and path.name in packets and all(
        isinstance(name, str) and re.fullmatch(r"kupon_[a-zA-Z0-9_.+\-]+\.json", name)
        and (path.parent / name).is_file() for name in packets
    ))


def valid_number(value):
    if isinstance(value, bool):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return number if math.isfinite(number) else None


def recorded_outcomes(result: dict | None) -> dict[str, bool]:
    """Missing, conflicted or non-boolean outcomes must not become losses."""
    if not isinstance(result, dict) or result.get("completed") is not True or result.get("result_conflict"):
        return {}
    won = result.get("won")
    if not isinstance(won, dict):
        return {}
    return {n: w for n, w in won.items() if isinstance(n, str) and n and type(w) is bool}


def settled_coupon_history(result_dir: Path, own_dir: Path, results: dict) -> list[dict]:
    """Own files win over same-named shared files. Count identical quoted tickets only once per day."""
    sources = [result_dir] if result_dir.resolve() == own_dir.resolve() else [result_dir, own_dir]
    files = {}
    for folder in sources:
        for path in folder.glob("kupon_*.json"):
            if path.is_file() and path.resolve().parent == folder.resolve():
                files[path.name] = path
    seen = set()
    out = []
    for filename, path in sorted(files.items()):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        coupons = data.get("coupons") if isinstance(data, dict) and coupon_is_published(path, data) else None
        for coupon in coupons if isinstance(coupons, list) else []:
            if not isinstance(coupon, dict) or not isinstance(coupon.get("legs"), list):
                continue
            odds, p = (valid_number(coupon.get(key)) for key in ("nesine_odds", "probability"))
            if odds is None or odds <= 1 or p is None or not 0 <= p <= 1:
                continue
            legs, statuses = [], []
            for leg in coupon["legs"]:
                if not isinstance(leg, dict):
                    break
                code = str(leg.get("code") or "").strip()
                key = str(leg.get("key") or "").split("|")
                name = str(leg.get("name") or (key[1] if len(key) > 1 else "")).strip()
                status = recorded_outcomes(results.get(code)).get(name)
                if not code or not name or status is None:
                    break
                # Legacy coupon files can have total prices but no prices on each leg.
                leg_odds = valid_number(leg.get("odds"))
                legs.append((code, name, "" if leg_odds is None else repr(leg_odds)))
                statuses.append(status)
            else:
                identity = (tuple(sorted(legs)), odds, p)
                if not legs or identity in seen:
                    continue
                seen.add(identity)
                out.append({"file": filename, "odds": odds, "prob": p, "won": all(statuses),
                            "legs_won": sum(statuses), "legs_total": len(legs)})
    return out
