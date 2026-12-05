"""Kupon modları — her kupon kurma yolunun ortak kapısı (21 Kasım 2026 denetimi, kullanıcı kuralı t69u/t70u/t73u).

* ``banko`` (VARSAYILAN): her bacak düzeltilmiş P ≥ %70 (ön süzgeç BANKO_MIN_PROB = %65), Nesine oranı ≥ 1.20
  (kurarken ≥ 1.25 tercih, 1.22 altı uyarı), keskin referans zorunlu, kupon 2–5 maç (gerekçeliyse 6),
  P(kupon) < %5 ise ret; kurulamazsa dürüst ret.
* ``yuksek_oran``: İY/MS, İY/2Y sonucu, iki yarıda KG, skor (t100u). Keskin fiyat varsa model uyumu (≤ %15), EV
  ikisinin küçüğüyle ≥ %6; keskin yoksa yalnız arşivde sınanmış pazar ve P × 0.90. En çok 2 maç.
* ``risk``: YALNIZ kullanıcı banko ile ulaşılamayan bir hedefi açıkça isterse (ör. "300 TL'den en az 2.000 TL").
  Bacak oranı ≤ 2.10, keskin referans zorunlu, 3–6 maç; P(kupon) ne kadar düşükse dürüstçe yazılır (ret değil).

Ek kontroller (her iki modda):
* seçim Nesine bülteninde birebir açık olmalı (``offered``) — Pécs "Dep 0,5 Alt" bültende yoktu;
* banko'da aynı maç en çok ``BANKO_MAX_COUPONS_PER_MATCH`` (1) açık kupona girer — oynanan kuponlar
  ``oynanan_kuponlar.json`` kaydından okunur (``scripts/sonuc_defteri.py kaydet``). Risk modu varsayılanı 2'dir.
"""

from __future__ import annotations

import datetime as dt
import json
import math
import os
import re
import tempfile
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

from filelock import FileLock

from quantfoot import settings as S
from quantfoot.evaluation.leg_grading import recorded_leg_result
from quantfoot.strategy.banko_guard import (BankoLeg, GuardConfig, GuardResult, check_coupon,
                                            effective_prob, max_banko_total, selection_family)

MODES = ("banko", "risk", "yuksek_oran")
DEFAULT_MODE = "banko"
REGISTRY_NAME = "oynanan_kuponlar.json"
OPEN_STATES = ("açık", "acik", "bekliyor", None, "")


@dataclass(frozen=True)
class ModePolicy:
    name: str
    min_prob: float
    prefer_min_odds: float   # kurulum anında aday tabanı (oran kayması tamponu)
    max_leg_odds: float | None
    min_legs: int
    max_legs: int
    sharp_only: bool
    guard: GuardConfig


def policy(mode: str = DEFAULT_MODE) -> ModePolicy:
    if mode not in MODES:
        raise ValueError(f"bilinmeyen kupon modu {mode!r} (geçerli: {', '.join(MODES)})")
    if mode == "banko":
        g = GuardConfig(min_prob=S.BANKO_MIN_PROB, max_leg_odds=S.BANKO_MAX_LEG_ODDS, min_legs=S.BANKO_MIN_LEGS,
                        max_legs=S.BANKO_HARD_MAX_LEGS, lottery_is_error=True, name="banko")
        return ModePolicy("banko", S.BANKO_MIN_PROB, S.BANKO_PREFER_MIN_ODDS, S.BANKO_MAX_LEG_ODDS,
                          S.BANKO_MIN_LEGS, S.BANKO_MAX_LEGS, True, g)
    if mode == "yuksek_oran":
        # İY/MS, İY/2Y sonucu, skor: P doğal olarak düşük — taban P yerine keskin uyumu + EV süzgeci (high_odds_pick_ok)
        g = GuardConfig(min_prob=0.0, max_leg_odds=S.HIGH_ODDS_MAX_ODDS, min_legs=1, max_legs=S.HIGH_ODDS_MAX_LEGS,
                        lottery_is_error=False, name="yuksek_oran", weak_families=(), draw_risk_max=None,
                        draw_risk_warn=None, high_odds_filter=True)
        return ModePolicy("yuksek_oran", 0.0, S.MIN_LEG_ODDS, S.HIGH_ODDS_MAX_ODDS, 1, S.HIGH_ODDS_MAX_LEGS, True, g)
    g = GuardConfig(min_prob=S.RISK_MIN_PROB, max_leg_odds=S.RISK_MAX_LEG_ODDS, min_legs=S.RISK_MIN_LEGS,
                    max_legs=S.RISK_MAX_LEGS, lottery_is_error=False, name="risk",
                    weak_families=(), draw_risk_max=None, draw_risk_warn=S.BANKO_DRAW_RISK_MAX, draw_pick_filter=True)
    return ModePolicy("risk", S.RISK_MIN_PROB, S.BANKO_PREFER_MIN_ODDS, S.RISK_MAX_LEG_ODDS,
                      S.RISK_MIN_LEGS, S.RISK_MAX_LEGS, True, g)


# ---------------------------------------------------------------- bacak dönüştürme (dict / dataclass)

def _get(obj: Any, *names: str, default: Any = None) -> Any:
    for n in names:
        v = obj.get(n) if isinstance(obj, Mapping) else getattr(obj, n, None)
        if v is not None:
            return v
    return default


Offered = Callable[..., bool | None]


def _parse_opt_bool(val: Any) -> bool | None:
    if val is None:
        return None
    if isinstance(val, bool) or type(val).__name__ == "bool_":
        return bool(val)
    if isinstance(val, (int, float)):
        if isinstance(val, float) and math.isnan(val):
            return None
        if val == 0:
            return False
        if val == 1:
            return True
        return None
    s = str(val).strip().lower()
    if not s:
        return None
    if s in {"1", "1.0", "true", "evet", "yes"}:
        return True
    if s in {"0", "0.0", "false", "hayir", "hayır", "no"}:
        return False
    return None


def _safe_float(val: Any, default: float) -> float:
    if val is None:
        return default
    if isinstance(val, bool) or type(val).__name__ == "bool_":
        return math.nan
    try:
        s = str(val).strip().replace(",", ".") if isinstance(val, str) else val
        if s == "":
            return default
        return float(s)
    except (TypeError, ValueError):
        return math.nan


def _opt_finite_float(val: Any) -> float | None:
    if val is None:
        return None
    f = _safe_float(val, math.nan)
    return f if math.isfinite(f) else None


def bulletin_offered(bulletin: Mapping[Any, Mapping[str, float]] | None) -> Offered:
    """Nesine bülten okuması ({kod: {seçim anahtarı: oran}}) → (kod, anahtar) açık mı? Bülten yoksa None (bilinmiyor)."""
    if bulletin is None:
        def unknown(code: Any, key: Any, name: str | None = None) -> bool | None:
            return None

        unknown.odds_of = lambda code, key, name=None: None  # type: ignore[attr-defined]
        return unknown
    norm = {str(k): v for k, v in bulletin.items()} if isinstance(bulletin, Mapping) else {}

    def _lookup(code: Any, key: Any, name: str | None = None) -> tuple[bool | None, float | None]:
        sel = norm.get(str(code))
        if sel is None:
            return False, None    # maç bültende yok (başlamış / kaldırılmış)
        if not isinstance(sel, Mapping) or not sel:
            return False, None
        # An explicit selection ID is authoritative; names are for older, keyless records.
        lookup_key = key if key is not None else (f"name:{name}" if name else None)
        if lookup_key is None:
            return False, None
        o = sel.get(lookup_key)
        if o is None or isinstance(o, bool):
            return False, None
        val = _safe_float(o, math.nan)
        if math.isfinite(val) and val > 1.01:
            return True, val
        return False, None

    def f(code: Any, key: Any, name: str | None = None) -> bool | None:
        ok, _ = _lookup(code, key, name)
        return ok

    def odds_of(code: Any, key: Any, name: str | None = None) -> float | None:
        ok, val = _lookup(code, key, name)
        return val if ok else None

    f.odds_of = odds_of  # type: ignore[attr-defined]
    return f


def bulletin_book(events: Iterable[Any], key_fn: Callable[[Any], str] | None = None) -> dict[str, dict[str, float]]:
    """``parse_bulletin`` olayları → {kod: {"name:<kısa ad>": oran, [anahtar]: oran}} (bültende olmayan seçim reddi için)."""
    out: dict[str, dict[str, float]] = {}
    for e in events:
        book = out.setdefault(str(e.code), {})
        for s in e.selections:
            val = _safe_float(getattr(s, "odds", None), math.nan)
            if not (math.isfinite(val) and val > 1.01):
                book.setdefault(f"name:{s.name}", 0.0)
                if key_fn is not None:
                    book.setdefault(key_fn(s), 0.0)
                continue
            prev = book.get(f"name:{s.name}")
            book[f"name:{s.name}"] = val if (prev is None or prev <= 1.01) else min(prev, val)
            if key_fn is not None:
                book[key_fn(s)] = val
    return out


_SHARP_BASE_NAMES = frozenset({
    "pinnacle",
    "smarkets",
    "matchbook",
    "betfair",
    "betfair exchange",
    "betfair borsası",
    "betfair borsasi",
    "betinasia",
})
_SHARP_EXACT_SOURCES = _SHARP_BASE_NAMES | frozenset({
    "oddsmath (betinasia/pinnacle)",
    "oddsmath (betinasia)",
    "oddsmath (borsa)",
})
_SHARP_ALLOWED_TAGS = frozenset({
    "borsa",
    "football-data",
    "theoddsapi",
    "api-football",
    "exchange",
    "keskin konsensüs",
    "keskin konsensus",
})


def _single_sharp(part: str) -> bool:
    p = part.strip().lower()
    if p in _SHARP_EXACT_SOURCES:
        return True
    om = re.fullmatch(r"oddsmath\s*\(([^()]+)\)", p)
    if om:
        inner = om.group(1).strip()
        if inner in {"betinasia", "borsa"}:
            return True
        if inner.startswith("betinasia/"):
            return inner.split("/", 1)[1].strip() in _SHARP_BASE_NAMES
        if inner.startswith("borsa:"):
            return inner.split(":", 1)[1].strip() in _SHARP_BASE_NAMES
        return False
    m = re.fullmatch(r"(.+?)\s*\(([^()]+)\)", p)
    if m:
        head, tag = m.group(1).strip(), m.group(2).strip()
        return head in _SHARP_BASE_NAMES and tag in _SHARP_ALLOWED_TAGS
    return False


def is_known_sharp_ref(ref: str) -> bool:
    """Classify the complete provider label, not a display abbreviation."""
    s = " ".join((ref or "").split())
    if not s:
        return False
    low = s.lower()
    if "[orta]" in low:
        return False
    if _single_sharp(low):
        return True
    if "+" in low:
        m = re.fullmatch(r"(.+?)\s*\(([^()]+)\)", low)
        if m and m.group(2).strip() in _SHARP_ALLOWED_TAGS:
            tag = m.group(2).strip()
            tokens = [t.strip() for t in m.group(1).split("+")]
            if len(tokens) >= 2 and all(tokens):
                if tag in {"keskin konsensüs", "keskin konsensus"}:
                    return all(t in (_SHARP_BASE_NAMES | {"oddsmath"}) for t in tokens) and any(
                        t in _SHARP_BASE_NAMES for t in tokens
                    )
                return all(t in _SHARP_BASE_NAMES for t in tokens)
        parts = [t.strip() for t in low.split("+")]
        return len(parts) >= 2 and all(_single_sharp(p) for p in parts)
    return False


def to_leg(obj: Any, offered: Offered | None = None) -> BankoLeg:
    """Kupon kurucularının bacak sözlüğü (nesine_kupon, banko seçiciler, defter) ya da MarketRecommendation/Leg nesnesi."""
    code = _get(obj, "code", "match_id", "event_id", default="?")
    name = _get(obj, "name", "selection", "sel", default="")
    match = _get(obj, "match", default=None)
    if match is None and _get(obj, "home") is not None:
        match = f"{_get(obj, 'home')} - {_get(obj, 'away')}"
    label = f"{match or code} {name}".strip()
    odds = _safe_float(_get(obj, "odds", "offered_odds", "nesine_odds", default=0.0), 0.0)
    p = _safe_float(_get(obj, "p", "probability", "prob", "fair_prob", "P", default=0.0), 0.0)
    live = bool(_parse_opt_bool(_get(obj, "live", default=None)))
    p_sharp = _opt_finite_float(_get(obj, "p_sharp", default=None))
    p_model = _opt_finite_float(_get(obj, "p_model", "model_p", default=None))
    if p_sharp is not None and p_model is not None and not live:
        # model ile keskin fiyat ayrı verilmişse aile ağırlığıyla karıştır (çoğu ailede w = 0 → piyasa) ve
        # bacağın kendi P'sinden iyimser olanını değil, düşüğünü kullan
        from quantfoot.markets.blend import blend_probability, family_of
        pb = blend_probability(family_of(str(name)), p_model, p_sharp)
        if pb is not None:
            p = min(p, pb) if (math.isfinite(p) and p > 0) else pb
    ref = str(_get(obj, "reference", default="") or "").strip()
    tier = _get(obj, "tier", default=None)
    raw_sharp = _get(obj, "sharp_ref", default=None)
    if raw_sharp is not None:
        parsed_sharp = _parse_opt_bool(raw_sharp)
        sharp = parsed_sharp is True and (not ref or is_known_sharp_ref(ref))
    else:
        # nesine_kupon: tier "keskin"/"orta"; doğrulama alanı boş ya da tanınmayan kaynaksa fail-closed (False)
        if tier is not None:
            sharp = str(tier).strip().lower() == "keskin"
            if sharp and ref and not is_known_sharp_ref(ref):
                sharp = False
        elif ref:
            sharp = is_known_sharp_ref(ref)
        else:
            sharp = False
    raw_off = _get(obj, "offered", default=None)
    if raw_off is not None:
        parsed_off = _parse_opt_bool(raw_off)
        off: bool | None = False if parsed_off is None else parsed_off
    else:
        off = None
    if offered is not None:
        code_key = _get(obj, "key", default=None)
        sel_name = str(name) if name else None
        o2 = offered(code, code_key, sel_name)
        if o2 is not None:
            off = o2
        odds_fn = getattr(offered, "odds_of", None)
        if callable(odds_fn):
            live_odds = odds_fn(code, code_key, sel_name)
            if live_odds is not None and math.isfinite(float(live_odds)) and float(live_odds) > 1.01:
                odds = float(live_odds)
    flags = tuple(_get(obj, "red_flags", default=()) or ())
    est = _parse_opt_bool(_get(obj, "odds_is_estimated", default=None))
    if est is True:
        off = False
    elif off is None and est is False:
        off = True
    direct = _parse_opt_bool(_get(obj, "direct", default=None))
    league = _get(obj, "league", "lig", default=None)
    p_draw = _opt_finite_float(_get(obj, "p_draw", default=None))
    f1x2 = _get(obj, "fair_1x2", default=None)
    if p_draw is None and isinstance(f1x2, (list, tuple)) and len(f1x2) == 3:
        p_draw = _opt_finite_float(f1x2[1])
    p_over25 = _opt_finite_float(_get(obj, "p_over25", default=None))
    p_market = _opt_finite_float(_get(obj, "p_market", "market_prob", default=None))
    return BankoLeg(match_id=str(code), label=label, odds=odds, p=p, offered=bool(off),
                    sharp_ref=bool(sharp), live=live,
                    p_market=p_market, red_flags=flags,
                    direct=direct, league=str(league) if league else None,
                    family=selection_family(str(name)) if name else None, name=str(name) if name else None,
                    p_draw=p_draw, p_over25=p_over25,
                    p_model=p_model, p_sharp=p_sharp,
                    rehabilitated=bool(_parse_opt_bool(_get(obj, "rehabilitated", default=None))))


def guard_legs(legs: Iterable[Any], mode: str = DEFAULT_MODE, *, open_exposure: Mapping[Any, int] | None = None,
               offered: Offered | None = None, at_selection: bool = True) -> GuardResult:
    pol = policy(mode)
    bl = [to_leg(x, offered) for x in legs]
    exp = {str(k): v for k, v in (open_exposure or {}).items()}
    res = check_coupon(bl, exp, pol.guard, at_selection=at_selection)
    from quantfoot.coupons.pazar_politikasi import policy_reason
    for leg in bl:
        strict_p = effective_prob(leg, pol.guard.shrink)
        if (not math.isfinite(leg.odds) or not math.isfinite(leg.p) or not 0.0 <= leg.p <= 1.0
                or not math.isfinite(strict_p) or not 0.0 <= strict_p <= 1.0):
            res.errors.append(f"{leg.label}: son fiyat veya olasılık doğrulanamadı")
            continue
        # Market policy is calibrated on the leg's model probability, not a
        # second shrink of that probability. check_coupon enforces its own floor.
        why = policy_reason(leg.name, leg.p, leg.league, banko=(pol.name == "banko"))
        if why:
            res.errors.append(f"{leg.label}: {why}")
    if res.errors:
        res.ok = False
    return res


def leg_effective_prob(obj: Any, mode: str = DEFAULT_MODE) -> float:
    """Kurucuların aday havuzunda kullanacağı P: denetim büzmesi uygulanmış (banko tabanı bununla karşılaştırılır)."""
    return effective_prob(to_leg(obj), policy(mode).guard.shrink)


def leg_mode_ok(obj: Any, mode: str = DEFAULT_MODE) -> bool:
    """Tek bacak modun P/aile kuralını (büzme sonrası) geçiyor mu — kupon kurmadan önce havuz filtresi için."""
    from quantfoot.strategy.banko_guard import check_leg
    pol = policy(mode)
    leg = to_leg(obj)
    err, _ = check_leg(leg, pol.guard, at_selection=False)
    keys = ("P %", "ailesi", "süzgeci", "beraberlik riski", "yüksek oran modunda")  # 21 Kas gece: beraberlik/yüksek oran
    return not any(any(k in e for k in keys) for e in err)


def honest_line(res: GuardResult, stake: float | None = None) -> str:
    """Kullanıcıya her kuponla birlikte yazılacak dürüst özet."""
    if res.total_odds == 0.0 and res.p_win == 0.0:
        return "Kupon kurulamadı."
    p = res.p_win
    one_in = (1.0 / p) if p > 0 else math.inf
    s = f"toplam oran {res.total_odds:.2f}, tutma ihtimali %{100 * p:.1f} (yaklaşık {one_in:.0f}'de 1)"
    if stake:
        s += f"; {stake:.0f} TL → kazanç {stake * res.total_odds:.2f} TL, beklenen değer {stake * (p * res.total_odds - 1):+.0f} TL"
    return s


def target_reachable(target: float, mode: str = DEFAULT_MODE, leg_margin: float = 0.12,
                     *, max_legs: int | None = None) -> bool:
    """Apply hard limits in banko mode; keep the legacy estimate in other modes."""
    pol = policy(mode)
    n = pol.max_legs if max_legs is None else min(max_legs, pol.guard.max_legs)
    if not math.isfinite(target) or target <= 1.0 or n < pol.min_legs:
        return False
    if mode == "banko":
        return pol.max_leg_odds is None or target <= pol.max_leg_odds ** n + 1e-9
    return max_banko_total(n, pol.guard, leg_margin) >= target - 1e-9


# ---------------------------------------------------------------- oynanan kupon kaydı ve açık maruziyet

def registry_path(area: Path) -> Path:
    return Path(area) / REGISTRY_NAME


class PlacedRegistryError(RuntimeError):
    """The registry is unavailable, not an empty list of open slips."""


def placed_registry_lock(area: Path) -> FileLock:
    f = registry_path(area)
    f.parent.mkdir(parents=True, exist_ok=True)
    return FileLock(str(f) + ".lock", timeout=30)


def load_placed(area: Path) -> list[dict]:
    f = registry_path(area)
    try:
        # Do not confuse a broken symlink or unreadable existing file with a first run.
        payload = json.loads(f.read_text(encoding="utf-8"))
    except FileNotFoundError:
        if not f.is_symlink():
            return []
        raise PlacedRegistryError("Oynanan kupon kaydı bulunamadı; açık kuponlar doğrulanamadı.") from None
    except (OSError, ValueError) as exc:
        raise PlacedRegistryError("Oynanan kupon kaydı okunamadı; kayıt korunuyor, açık kuponlar doğrulanamadı.") from exc
    rows = payload.get("coupons") if isinstance(payload, dict) else None
    if not isinstance(rows, list) or any(
        not isinstance(c, dict) or not isinstance(c.get("id"), str) or not c["id"].strip()
        or not isinstance(c.get("legs"), list) or any(not isinstance(leg, dict) for leg in c["legs"])
        for c in rows
    ) or len({c["id"] for c in rows}) != len(rows):
        raise PlacedRegistryError("Oynanan kupon kaydının biçimi bozuk; kayıt korunuyor, açık kuponlar doğrulanamadı.")
    return rows


def save_placed(area: Path, coupons: Sequence[dict]) -> Path:
    """Atomically replace a registry snapshot. Hold placed_registry_lock for read/modify/write."""
    f = registry_path(area)
    f.parent.mkdir(parents=True, exist_ok=True)
    tmp = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=f.parent, delete=False) as handle:
            tmp = Path(handle.name)
            json.dump({"coupons": list(coupons)}, handle, ensure_ascii=False, indent=2)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, f)
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)
    return f


def register_placed(area: Path, coupon: dict) -> dict:
    """Oynanan kuponu kayda ekle (aynı id varsa günceller). Zorunlu: id, stake, legs[code, odds, p, name]."""
    for k in ("id", "stake", "legs"):
        if k not in coupon:
            raise ValueError(f"kupon kaydında '{k}' yok")
    c = {"status": "açık", **coupon}
    c.setdefault("odds", round(math.prod(float(x["odds"]) for x in c["legs"]), 2))
    if not isinstance(c["id"], str) or not c["id"].strip():
        raise ValueError("Kupon kimliği boş olamaz.")
    with placed_registry_lock(area):
        rows = [row for row in load_placed(area) if row["id"] != c["id"]]
        rows.append(c)
        save_placed(area, rows)
    return c


def open_exposure(area: Path | None = None, coupons: Sequence[dict] | None = None,
                  now: dt.datetime | None = None, horizon_h: float = 2.5) -> dict[str, int]:
    """Maç kodu → bu maçı içeren AÇIK (sonuçlanmamış) oynanmış kupon sayısı. Maçı çoktan bitmiş bacaklar sayılmaz."""
    rows = coupons if coupons is not None else (load_placed(area) if area is not None else [])
    now = now or dt.datetime.now(S.TSI)
    if now.utcoffset() is None:
        now = now.replace(tzinfo=S.TSI)
    out: dict[str, int] = {}
    for c in rows:
        if c.get("status") not in OPEN_STATES:
            continue
        current_matches = set()
        for leg in c.get("legs") or []:
            if recorded_leg_result(leg) is not None:
                continue
            times = []
            for field in ("kickoff_iso", "kickoff_utc", "ko", "kickoff"):
                stamp = str(leg.get(field) or "").strip()
                if len(stamp) < 16 or stamp[10] not in (" ", "T"):
                    continue  # date-only and missing kickoff stay unknown
                try:
                    t = dt.datetime.fromisoformat(stamp)
                except (ValueError, TypeError):
                    continue
                times.append(t if t.utcoffset() is not None else t.replace(tzinfo=S.TSI))
            if times and max(times) + dt.timedelta(hours=horizon_h) < now:
                continue
            code = str(leg.get("code") or "").strip()
            if code:
                current_matches.add(code)
        for code in current_matches:
            out[code] = out.get(code, 0) + 1
    return out


def with_mode(cfg: GuardConfig, **kw: Any) -> GuardConfig:
    return replace(cfg, **kw)
