"""Ölçüme dayalı sayısal pazar eşikleri; aile veya lig/pazar çifti için kesin yasak yok."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
POLICY_PATH = ROOT / "data" / "calibration" / "pazar_politikasi.json"

_TR_ASCII = str.maketrans("çğıöşüÇĞİIÖŞÜ", "cgiosucgiiosu")


def _canon(name: str | None) -> str:
    raw = " ".join((name or "").split())
    if not raw:
        return ""
    try:
        from quantfoot.coupons.coupon_rules import canonical_name, normalize_leg_name
        return canonical_name(normalize_leg_name(raw)) or raw
    except Exception:  # noqa: BLE001
        return raw


def user_removed_reason(name: str | None) -> str | None:
    """Eski çağrılarla uyumluluk: kullanıcı tarafından kaldırılan bahis pazarı yok."""
    return None


_CACHE: dict[str, tuple[int, dict[str, Any]]] = {}


def load_policy(path: Path | str | None = None) -> dict[str, Any]:
    p = Path(path) if path else POLICY_PATH
    key = str(p)
    try:
        mtime_ns = p.stat().st_mtime_ns
    except OSError:
        mtime_ns = -1
    cached = _CACHE.get(key)
    if cached is not None and cached[0] == mtime_ns:
        return cached[1]
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    _CACHE[key] = (mtime_ns, data)
    return data


_DECIMAL_LINE = re.compile(r"(?<![\d.,])([0-9]+)[.,]([0-9]+)(?![\d.,])")
_ATTACHED_SIDE = re.compile(r"(?<=[0-9])(?=(?:Alt|Üst|Ust)\b)", re.IGNORECASE)


def _normalize_line_spelling(name: str) -> str:
    # Use decimal text, not float rounding: 9.50 == 9.5, but 9.501 stays distinct.
    normalized = _DECIMAL_LINE.sub(
        lambda m: f"{m[1].lstrip('0') or '0'}.{m[2].rstrip('0') or '0'}", name
    )
    return _ATTACHED_SIDE.sub(" ", normalized)


def _fold_key(name: str | None) -> str:
    raw = " ".join((name or "").split())
    return _normalize_line_spelling(raw).translate(_TR_ASCII).lower()


def _policy_keys(name: str | None) -> tuple[str, ...]:
    raw = " ".join((name or "").split())
    if not raw:
        return ()
    normalized = _normalize_line_spelling(raw)
    canon = _canon(normalized)
    return tuple(dict.fromkeys(k for k in (raw, normalized, canon, _normalize_line_spelling(canon)) if k))


def policy_entry(name: str | None, policy: dict[str, Any] | None = None) -> dict[str, Any] | None:
    pol = load_policy() if policy is None else policy
    sec = pol.get("secimler") or {}
    keys = _policy_keys(name)
    for k in keys:
        if k in sec:
            return sec[k]
    folded_sec = {_fold_key(sk): sv for sk, sv in sec.items()}
    for k in keys:
        fk = _fold_key(k)
        if fk in folded_sec:
            return folded_sec[fk]
    return None


def policy_reason(name: str | None, p: float | None, league: str | None = None, *, banko: bool,
                  policy: dict[str, Any] | None = None) -> str | None:
    """Yalnız mevcut sayısal kalite eşiklerini uygula."""
    from quantfoot.coupons.coupon_rules import TEAM_OVER_MIN_P, team_over_allowed
    if team_over_allowed(name) and p is not None and float(p) + 1e-12 < TEAM_OVER_MIN_P:
        return f"takım golü Üst: her modda P ≥ %{100 * TEAM_OVER_MIN_P:.0f} (P %{100 * float(p):.1f})"
    e = policy_entry(name, policy)
    if not e:
        return None
    thr = e.get("banko_min_p") if banko else e.get("hedef_min_p")
    if banko and thr is None:
        thr = e.get("hedef_min_p")  # banko modu hedef modundan daha gevşek olamaz (örn. Korner 12.5/13.5 Alt)
    mode = "banko" if banko else "hedef oranlı kupon"
    # Historical null values and closed-league metadata are not eligibility bans.
    if thr is not None and p is not None and float(p) + 1e-12 < float(thr):
        return f"pazar politikası: {name} için {mode} eşiği P ≥ %{100 * float(thr):.0f} (P %{100 * float(p):.1f})"
    return None


def min_p_for(name: str | None, *, banko: bool, policy: dict[str, Any] | None = None) -> float | None:
    """Politika eşiği (yoksa None = mevcut kural)."""
    e = policy_entry(name, policy)
    if not e:
        return None
    thr = e.get("banko_min_p") if banko else e.get("hedef_min_p")
    return e.get("hedef_min_p") if (banko and thr is None) else thr
