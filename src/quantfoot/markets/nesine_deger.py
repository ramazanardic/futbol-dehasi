"""Nesine oranlarını keskin piyasanın (Pinnacle / borsa) marjsız adil olasılığıyla karşılaştırır.

Değerli bahis: ``Nesine oranı × adil olasılık − 1 ≥ eşik``. Adil olasılık, ``data/global_odds/latest/references.json``
içindeki keskin referanstan power devig ile alınır (Pinnacle varsa o, yoksa Betfair/Smarkets/Matchbook borsa orta
fiyatı). Nesine oranları giriş gerektirmeyen herkese açık bülten uç noktasından okunur.

Geçmiş ölçüm (``reports/research/nesine_deger.md``): ~%6 marjlı tek bir yumuşak büro (Bet365) Pinnacle'ın ön
kapanış adil oranını maçların ancak ~%0,1–0,5'inde geçiyor; bu seçimlerin getirisi istatistiksel olarak sıfırdan
ayırt edilemiyor ama kapanışa karşı (CLV) ortalaması eşik %2 ve üstünde pozitif. Bu liste garanti değildir; uzun
vadede ölçülecek tek şey kapanış oranına göre kazançtır.
"""

from __future__ import annotations

import datetime as dt
import json
import math
from pathlib import Path
from typing import Any, Iterable, Mapping

import numpy as np

NESINE_PREBULTEN_URL = "https://bulten.nesine.com/api/bulten/getprebultenfull"
NESINE_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Referer": "https://www.nesine.com/",
    "Accept": "application/json",
}
REFERENCES_PATH = Path(__file__).resolve().parents[3] / "data" / "global_odds" / "latest" / "references.json"

MIN_EV = 0.02            # geçmişte CLV'nin belirgin pozitif olduğu en düşük eşik
MAX_EV = 0.50            # bunun üstü çoğunlukla yanlış eşleşme / eski fiyat: listeye alınmaz
MIN_ODDS = 1.30          # sahibin kuralı: her seçim en az 1,30
MIN_NAME_SCORE = 0.80
MAX_KICKOFF_GAP_H = 3.0
MAX_SHARP_AGE_H = 12.0

PRE_MS, PRE_OU25 = 1, 12  # Nesine bülten pazar kimlikleri (MS, 2,5 Alt/Üst)


def _odd(x: Any) -> float | None:
    if isinstance(x, bool):
        return None
    try:
        o = float(x)
    except (TypeError, ValueError):
        return None
    return o if math.isfinite(o) and o > 1.01 else None


def devig_power(odds: Iterable[float]) -> list[float] | None:
    """Power devig: Σ (1/o)^k = 1. Uzun oranı sıfıra itmez (Goto'nun aksine)."""
    inv = np.array([1.0 / o for o in odds], dtype=float)
    if len(inv) < 2 or not np.all(np.isfinite(inv)) or np.any(inv <= 0):
        return None
    if abs(inv.sum() - 1.0) < 1e-9:
        return [float(v) for v in inv]
    lo, hi = 0.5, 3.0
    for _ in range(80):
        k = 0.5 * (lo + hi)
        if (inv ** k).sum() > 1.0:
            lo = k
        else:
            hi = k
    p = inv ** (0.5 * (lo + hi))
    return [float(v) for v in p / p.sum()]


def _parse_time(value: Any) -> dt.datetime | None:
    if value in (None, ""):
        return None
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        ts = float(value) / (1000.0 if value > 1e11 else 1.0)
        return dt.datetime.fromtimestamp(ts, tz=dt.timezone.utc)
    s = str(value).strip().replace("Z", "+00:00")
    try:
        t = dt.datetime.fromisoformat(s)
    except ValueError:
        return None
    if t.tzinfo is None:  # Nesine saatleri TSİ (UTC+3)
        t = t.replace(tzinfo=dt.timezone(dt.timedelta(hours=3)))
    return t.astimezone(dt.timezone.utc)


def parse_prebulten(payload: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Nesine maç öncesi bülteninden futbol maçlarının MS ve 2,5 Alt/Üst oranları."""
    out = []
    for e in ((payload or {}).get("sg") or {}).get("EA") or []:
        if e.get("TYPE") not in (1, None):
            continue
        odds: dict[str, float] = {}
        for m in e.get("MA") or []:
            if "MS" in m and str(m.get("MS")) not in ("1",):
                continue  # kapalı / askıda pazar
            oc = {o.get("N"): _odd(o.get("O")) for o in m.get("OCA") or []}
            if m.get("MTID") == PRE_MS and all(oc.get(n) for n in (1, 2, 3)):
                odds.update({"MS 1": oc[1], "MS X": oc[2], "MS 2": oc[3]})
            elif m.get("MTID") == PRE_OU25 and oc.get(1) and oc.get(2):
                odds.update({"2,5 Alt": oc[1], "2,5 Üst": oc[2]})
        if not odds:
            continue
        kickoff = _parse_time(e.get("ESD")) or _parse_time(f"{e.get('D', '')}T{e.get('T', '')}")
        out.append({"code": e.get("C"), "home": e.get("HN"), "away": e.get("AN"), "league": e.get("LN"),
                    "kickoff_utc": kickoff.isoformat() if kickoff else None, "odds": odds})
    return out


def fetch_prebulten(timeout: int = 30, session=None) -> dict[str, Any]:
    """Herkese açık bülten JSON'u. Hata olursa nedenini ``RuntimeError`` ile açıkça bildirir."""
    import requests

    s = session or requests
    try:
        r = s.get(NESINE_PREBULTEN_URL, headers=NESINE_HEADERS, timeout=timeout)
    except Exception as exc:  # ağ / proxy / DNS
        raise RuntimeError(f"Nesine bültenine bağlanılamadı: {exc}") from exc
    if r.status_code != 200:
        raise RuntimeError(f"Nesine bülteni HTTP {r.status_code} döndü (erişim engeli veya uç nokta değişti).")
    try:
        return r.json()
    except ValueError as exc:
        raise RuntimeError("Nesine bülteni JSON değil (uç nokta değişmiş olabilir).") from exc


def load_references(path: Path | str = REFERENCES_PATH) -> list[dict[str, Any]]:
    p = Path(path)
    if not p.exists():
        return []
    data = json.loads(p.read_text(encoding="utf-8"))
    return list(data.get("references") or []) if isinstance(data, dict) else list(data)


def sharp_fair(ref: Mapping[str, Any]) -> dict[str, float]:
    """Keskin referanstan marjsız olasılıklar (MS üçlüsü ve 2,5 Alt/Üst)."""
    out: dict[str, float] = {}
    x12 = ref.get("x12")
    if x12 and len(x12) == 3 and all(_odd(o) for o in x12):
        p = devig_power(x12)
        if p:
            out.update({"MS 1": p[0], "MS X": p[1], "MS 2": p[2]})
    ou = ref.get("ou")
    if ou and len(ou) == 2 and float(ou[0]) == 2.5 and ou[1] and all(_odd(o) for o in ou[1]):
        p = devig_power(ou[1])  # [Üst, Alt]
        if p:
            out.update({"2,5 Üst": p[0], "2,5 Alt": p[1]})
    return out


def _source_rank(source: str) -> int:
    s = (source or "").lower()
    return 0 if "pinnacle" in s else 1 if ("betfair" in s or "borsa" in s) else 2


def match_reference(match: Mapping[str, Any], refs: list[Mapping[str, Any]],
                    min_score: float = MIN_NAME_SCORE) -> Mapping[str, Any] | None:
    """Ad benzerliği + başlama saati ile en iyi keskin referans (Pinnacle önce)."""
    from quantfoot.data.match_dossier import name_similarity

    ko = _parse_time(match.get("kickoff_utc"))
    best, best_key = None, None
    for r in refs:
        sh = name_similarity(str(match.get("home") or ""), str(r.get("home") or ""))
        sa = name_similarity(str(match.get("away") or ""), str(r.get("away") or ""))
        if min(sh, sa) < min_score:
            continue
        rko = _parse_time(r.get("kickoff_utc"))
        if ko and rko and abs((ko - rko).total_seconds()) / 3600 > MAX_KICKOFF_GAP_H:
            continue
        if not sharp_fair(r):
            continue
        key = (-(sh + sa), _source_rank(str(r.get("source"))))
        if best_key is None or key < best_key:
            best, best_key = r, key
    return best


def value_bets(matches: list[Mapping[str, Any]], refs: list[Mapping[str, Any]], *, min_ev: float = MIN_EV,
               min_odds: float = MIN_ODDS, max_ev: float = MAX_EV, now: dt.datetime | None = None,
               max_age_h: float = MAX_SHARP_AGE_H) -> list[dict[str, Any]]:
    """Nesine oranı × keskin adil olasılık − 1 ≥ ``min_ev`` olan seçimler, EV'ye göre azalan.

    Her satırda ``miktar_pay``: kasanın önerilen oranı (``strategy/bahis_miktari.py``; 0 = Pas).
    """
    now = now or dt.datetime.now(dt.timezone.utc)
    rows = []
    for m in matches:
        ref = match_reference(m, refs)
        if ref is None:
            continue
        fetched = _parse_time(ref.get("fetched_utc"))
        age_h = (now - fetched).total_seconds() / 3600 if fetched else None
        if age_h is not None and age_h > max_age_h:
            continue
        fair = sharp_fair(ref)
        for sel, o in (m.get("odds") or {}).items():
            p = fair.get(sel)
            if p is None or o < min_odds:
                continue
            ev = o * p - 1.0
            if min_ev <= ev < max_ev:
                rows.append({"home": m.get("home"), "away": m.get("away"), "league": m.get("league"),
                             "kickoff_utc": m.get("kickoff_utc"), "selection": sel, "nesine_odds": o,
                             "fair_prob": round(p, 4), "fair_odds": round(1 / p, 3), "ev": round(ev, 4),
                             "sharp_source": ref.get("source"),
                             "sharp_age_h": round(age_h, 1) if age_h is not None else None})
    rows.sort(key=lambda r: -r["ev"])
    from quantfoot.strategy.bahis_miktari import miktar_ekle

    return miktar_ekle(rows)  # çeyrek Kelly, seçim/maç %2, gün %10 tavanı (strategy/bahis_miktari.py)


def nesine_margin(odds: Mapping[str, float]) -> dict[str, float]:
    """Nesine'nin pazar başına marjı (bilgi amaçlı)."""
    out = {}
    trio = [odds.get(k) for k in ("MS 1", "MS X", "MS 2")]
    if all(trio):
        out["MS"] = sum(1 / o for o in trio) - 1
    pair = [odds.get(k) for k in ("2,5 Alt", "2,5 Üst")]
    if all(pair):
        out["2,5"] = sum(1 / o for o in pair) - 1
    return out
