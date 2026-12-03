"""Pazar politikası (29 Kas 2026, Ramazan t277u): kaldırılan pazarlar + ölçüme dayalı pazar eşikleri.

1. **Kalıcı kaldırma** (``user_removed_reason``): çifte şans (ÇŞ 1X/12/X2, İY ÇŞ, ``DEĞİL(MS x)``), **0.5 Alt** ve
   **1.5 Alt** — maç toplamı, İY/2Y, Ev/Dep takım golü ve kombine parça olarak da. Hiçbir modda (ana seçim, banko,
   hedef oranlı kupon, risk) çıktıya girmez. Kalibrasyon ya da politika dosyası bunları AÇAMAZ.
2. **Ölçüme dayalı eşik** (``data/calibration/pazar_politikasi.json``, ``scripts/pazar_politikasi_olcum.py``): son 2
   sezonda ileri-yürüyen ölçümle her seçim için banko ve hedef-oran P eşiği, kapalı ligler. Ölçülmeyen seçim mevcut
   kurallarla (banko P ≥ 0,70, hedef P ≥ 0,60) devam eder. Politika yalnız SIKILAŞTIRIR; KURALLAR yasaklarını açamaz.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
POLICY_PATH = ROOT / "data" / "calibration" / "pazar_politikasi.json"

_TR_ASCII = str.maketrans("çğıöşüÇĞİIÖŞÜ", "cgiosucgiiosu")
_REMOVED_ALT = re.compile(r"(?<![\d.,])[01][.,]5\s*Alt\b", re.IGNORECASE)
_REMOVED_DC = re.compile(r"çifte\s*şans|cifte\s*sans|(^|[\s&(])(İY\s*|IY\s*|2Y\s*)?(ÇŞ|CS|CŞ)\b|^CS\s", re.IGNORECASE)
_NEG_MS = re.compile(r"^(DEĞİL|DEGIL|NOT)\s*\(\s*(İY\s+|IY\s+|2Y\s+)?(MS\s*)?(0|X|1|2)\s*\)$", re.IGNORECASE)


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
    """Ramazan'ın 29 Kas kararıyla sistemden tamamen kaldırılan seçim mi? (kombine parçalar dahil)"""
    n = " ".join((name or "").split())
    if not n:
        return None
    for part in [x.strip() for x in re.split(r"\s*&\s*|\s+ve\s+", n) if x.strip()]:
        cp = _canon(part)
        for cand in (part, cp, _fold_key(part), _fold_key(cp)):
            if not cand:
                continue
            if _REMOVED_DC.search(cand) or _NEG_MS.match(cand):
                return f"çifte şans sistemden kaldırıldı (Ramazan, 29 Kas): {part}"
            m = _REMOVED_ALT.search(cand)
            if m and not re.match(r"^(Korner|Kart)\b", cand, re.IGNORECASE):  # gol çizgileri; korner/kart ayrı aile
                return f"{m.group(0)} sistemden kaldırıldı (Ramazan, 29 Kas): {part}"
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


def _division(league: str | None) -> str | None:
    if not league:
        return None
    try:
        from quantfoot.markets.market_calibration import nesine_league_to_division
        return nesine_league_to_division(league)
    except Exception:  # noqa: BLE001
        return None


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
    """Seçim bu modda politika gereği elenir mi? (kaldırılan → her zaman; ölçülen → eşik/lig; bilinmeyen → None)"""
    why = user_removed_reason(name)
    if why:
        return why
    from quantfoot.coupons.coupon_rules import TEAM_OVER_MIN_P, team_over_allowed
    if team_over_allowed(name) and p is not None and float(p) + 1e-12 < TEAM_OVER_MIN_P:
        return f"takım golü Üst: her modda P ≥ %{100 * TEAM_OVER_MIN_P:.0f} (P %{100 * float(p):.1f})"
    if banko and re.fullmatch(r"korner\s+\d+(?:\.\d+)?\s+alt", _fold_key(name)):
        return "pazar politikası: toplam korner Alt banko havuzunda kapalı"
    e = policy_entry(name, policy)
    if not e:
        return None
    key = "banko_min_p" if banko else "hedef_min_p"
    thr = e.get(key)
    mode = "banko" if banko else "hedef oranlı kupon"
    if thr is None:
        return f"pazar politikası: {name} {mode} havuzunda kapalı ({e.get('karar', 'ölçümde zayıf')})"
    if p is not None and float(p) + 1e-12 < float(thr):
        return f"pazar politikası: {name} için {mode} eşiği P ≥ %{100 * float(thr):.0f} (P %{100 * float(p):.1f})"
    closed = e.get("kapali_ligler") or []
    div = _division(league)
    if div is not None and div in closed:
        return f"pazar politikası: {name} {div} liginde ölçümde zayıf (kapalı)"
    if e.get("yalniz_olculen_lig") and banko:
        if div is None:
            return f"pazar politikası: {name} banko'da yalnız arşivde ölçülen liglerde"
        measured = e.get("olculen_ligler")
        if not isinstance(measured, list) or div not in measured:
            return f"pazar politikası: {name} banko'da yalnız arşivde ölçülen liglerde ({div} ölçülmedi)"
    return None


def min_p_for(name: str | None, *, banko: bool, policy: dict[str, Any] | None = None) -> float | None:
    """Politika eşiği (yoksa None = mevcut kural)."""
    e = policy_entry(name, policy)
    if not e:
        return None
    return e.get("banko_min_p" if banko else "hedef_min_p")
