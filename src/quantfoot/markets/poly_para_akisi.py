"""Nesine'den tamamen bağımsız Polymarket + Kalshi Maç Pazarları Para Akışı Radarı (v2).

Özellikler (0 TL / anahtarsız):
- Yalnız önümüzdeki 72 saatteki erkek futbol maçlarını tarar (şampiyonluk/sezonluk pazarlar hariç).
- Polymarket'teki tüm maç pazar ailelerini ([MS], [GOL], [KG], [SKOR], [IY], [2Y], [HANDIKAP],
  [KART], [KORNER], [OYUNCU], [DIGER]) kapsar; Çifte Şans ve Tek/Çift elenir.
- Gerçek para filtresi (varsayılan 24s hacim >= 5.000 USD) ile ölü pazarları ayıklar.
- Aynı maçın alt pazarlarını tek blokta gruplar, TAZE PARA etiketi ve 3 saatlik cooldown uygular.
- Kalshi açık API eşleşmelerinde ÇİFT BORSA ONAYI (+10 güven) ve haftalık CLV karnesi tutar.
"""

from __future__ import annotations

import datetime as dt
import json
import math
import re
import unicodedata
from collections import Counter
from typing import Any, Iterable, Mapping

import requests

GAMMA_EVENTS_URL = "https://gamma-api.polymarket.com/events"
GAMMA_HEADERS = {
    "User-Agent": "QuantFoot/0.2 (+https://github.com/ramazanardic/futbol-dehasi)",
    "Accept": "application/json",
}
KALSHI_BASE_URLS = (
    "https://external-api.kalshi.com/trade-api/v2",
    "https://api.elections.kalshi.com/trade-api/v2",
)
SOCCER_KEYWORDS = (
    "soccer",
    "football",
    "premier league",
    "la liga",
    "serie a",
    "bundesliga",
    "ligue 1",
    "champions league",
    "europa league",
    "conference league",
    "super lig",
    "süper lig",
    "fa cup",
    "copa del rey",
    "coppa italia",
    "efl",
    "eredivisie",
    "primeira liga",
    "world cup",
    "ucl",
    "uel",
)
EXCLUDED_KEYWORDS = (
    "women",
    "wsl",
    "nwsl",
    "femen",
    "kadin",
    "kadın",
    "nfl",
    "ncaa",
    "super bowl",
    "american football",
    "double chance",
    "odd/even",
    "odd or even",
)
FUTURES_KEYWORDS = (
    "champion",
    "relegat",
    "top 4",
    "top four",
    "top 6",
    "golden boot",
    "ballon d'or",
    "mvp",
    "win the 202",
    "win premier league",
    "win champions league",
    "win la liga",
    "win serie a",
    "win bundesliga",
    "win ligue 1",
    "win world cup",
    "win europa league",
    "season",
    "manager",
    "transfer",
    "next club",
    "sacked",
    "promoted",
    "qualify for",
)
_SCORE_RE = re.compile(r"\b\d+\s*-\s*\d+\b")


def _parse_json_list(val: Any) -> list[Any]:
    if isinstance(val, list):
        return val
    if isinstance(val, str):
        try:
            parsed = json.loads(val)
            return parsed if isinstance(parsed, list) else []
        except Exception:
            return []
    return []


def _to_float(val: Any, default: float = 0.0) -> float:
    try:
        return float(val)
    except (TypeError, ValueError):
        return default


def _parse_iso_utc(raw: Any) -> dt.datetime | None:
    if not raw or not isinstance(raw, str):
        return None
    text = raw.strip()
    if not text:
        return None
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = dt.datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.utcoffset() is None:
        return None
    return parsed.astimezone(dt.timezone.utc)


def _confidence_label(score: int) -> str:
    if score >= 75:
        return "Yuksek"
    if score >= 50:
        return "Orta"
    return "Dusuk"


def compute_confidence(
    volume_24h: float,
    liquidity: float = 0.0,
    delta_prob: float = 0.0,
    volume_total: float = 0.0,
    kalshi_confirmed: bool = False,
) -> tuple[int, str]:
    """Hacim, likidite, kayma şiddeti ve çift borsa onayından güven skoru (%10-%99) üretir."""
    vol_ref = max(0.0, volume_24h, 0.25 * volume_total)
    vol_pts = min(45.0, 10.0 * math.log10(1.0 + vol_ref / 500.0) * 1.9) if vol_ref > 0 else 0.0
    liq_pts = min(25.0, 10.0 * math.log10(1.0 + max(0.0, liquidity) / 500.0) * 1.1) if liquidity > 0 else 0.0
    move_pts = min(30.0, abs(delta_prob) * 300.0)
    bonus = 10.0 if kalshi_confirmed else 0.0
    score = max(10, min(99, int(round(vol_pts + liq_pts + move_pts + bonus))))
    return score, _confidence_label(score)


def classify_market_horizon(
    title: str,
    question: str,
    end_date: Any,
    now: dt.datetime | None = None,
    match_window_hours: float = 72.0,
) -> str:
    """Pazarı yaklaşan tek maç (MAC) veya uzun vadeli sezon pazarı (UZUN_VADELI) olarak ayırır."""
    blob = f"{title} {question}".lower()
    if any(kw in blob for kw in FUTURES_KEYWORDS):
        return "UZUN_VADELI"
    end_dt = _parse_iso_utc(end_date)
    if end_dt is not None:
        ref = now or dt.datetime.now(dt.timezone.utc)
        diff_h = (end_dt - ref).total_seconds() / 3600.0
        if -6.0 <= diff_h <= match_window_hours:
            return "MAC"
        if diff_h > match_window_hours:
            return "UZUN_VADELI"
    if " vs " in blob or " vs. " in blob or " v " in blob:
        return "MAC"
    return "UZUN_VADELI"


def classify_market_family(question: str, outcome: str = "") -> str:
    """Polymarket maç alt pazarını pazar ailesine etiketler (hiçbir maç pazarını dışlamaz)."""
    text = f"{question} {outcome}".lower()
    if any(k in text for k in ("correct score", "exact score")) or _SCORE_RE.search(text):
        return "SKOR"
    if any(k in text for k in ("both teams to score", "both teams score", "btts")):
        return "KG"
    if any(k in text for k in ("first half", "1st half", "halftime", "half time", "ht/ft", "1h ")):
        return "IY"
    if any(k in text for k in ("second half", "2nd half", "2h ")):
        return "2Y"
    if any(k in text for k in ("yellow card", "red card", "booking", "cards")):
        return "KART"
    if "corner" in text:
        return "KORNER"
    if any(k in text for k in ("handicap", "spread", "-0.5", "+0.5", "-1.5", "+1.5", "-2.5", "+2.5")):
        return "HANDIKAP"
    if any(k in text for k in ("over ", "under ", "o/u", "total goals", "goals", "clean sheet", "score at least")):
        return "GOL"
    if any(k in text for k in ("goalscorer", "anytime scorer", "first scorer", "to score", "assist", "shots on target")):
        return "OYUNCU"
    if any(k in text for k in ("win", "draw", "tie", "moneyline", "advance")):
        return "MS"
    return "DIGER"


def is_soccer_event(event: Mapping[str, Any]) -> bool:
    """Etkinliğin erkek futbolu olup olmadığını kontrol eder (NFL ve kadın maçları hariç)."""
    tags = " ".join(str((t or {}).get("label") or (t or {}).get("slug") or "") for t in (event.get("tags") or []))
    blob = " ".join(
        [
            str(event.get("title") or ""),
            str(event.get("slug") or ""),
            str(event.get("category") or ""),
            tags,
        ]
    ).lower()
    if any(bad in blob for bad in EXCLUDED_KEYWORDS):
        return False
    return any(kw in blob for kw in SOCCER_KEYWORDS)


def parse_gamma_events(
    events: Iterable[Mapping[str, Any]],
    now: dt.datetime | None = None,
    match_window_hours: float = 72.0,
    min_volume_24h: float = 5000.0,
    only_matches: bool = True,
) -> list[dict[str, Any]]:
    """Gamma API etkinliklerini yalnız gerçek para akan maç pazarlarına çevirir."""
    ref = now or dt.datetime.now(dt.timezone.utc)
    out: list[dict[str, Any]] = []
    for ev in events:
        if not is_soccer_event(ev):
            continue
        ev_title = str(ev.get("title") or "").strip()
        ev_slug = str(ev.get("slug") or "").strip()
        for m in ev.get("markets") or []:
            if m.get("closed") is True or m.get("active") is False:
                continue
            mid = str(m.get("id") or m.get("conditionId") or "").strip()
            question = str(m.get("question") or m.get("groupItemTitle") or ev_title).strip()
            if not mid or not question:
                continue
            q_low = question.lower()
            if any(bad in q_low for bad in EXCLUDED_KEYWORDS):
                continue
            end_date = m.get("endDate") or ev.get("endDate")
            horizon = classify_market_horizon(ev_title, question, end_date, now=ref, match_window_hours=match_window_hours)
            kickoff_stamps = [
                _parse_iso_utc(raw) for raw in (m.get("gameStartTime"), ev.get("gameStartTime")) if raw
            ]
            kickoff = kickoff_stamps[0] if kickoff_stamps else None
            if any(stamp != kickoff for stamp in kickoff_stamps):
                kickoff = None
            if only_matches:
                event_text = f" {ev_title.casefold()} "
                if (any(kw in q_low for kw in FUTURES_KEYWORDS)
                        or not any(mark in event_text for mark in (" vs ", " vs. ", " v "))
                        or kickoff is None or not ref < kickoff <= ref + dt.timedelta(hours=match_window_hours)):
                    continue
                horizon = "MAC"
            outcomes = _parse_json_list(m.get("outcomes"))
            prices = _parse_json_list(m.get("outcomePrices"))
            if not prices:
                continue
            yes_prob = _to_float(prices[0], -1.0)
            if not (0.02 <= yes_prob <= 0.98):
                continue
            yes_label = str(outcomes[0]) if outcomes else ""
            vol24 = _to_float(m.get("volume24hr"), 0.0)
            vol_total = _to_float(m.get("volumeNum") if m.get("volumeNum") is not None else m.get("volume"), 0.0)
            liq = _to_float(m.get("liquidityNum") if m.get("liquidityNum") is not None else m.get("liquidity"), 0.0)
            if not math.isfinite(vol24) or vol24 < min_volume_24h:
                continue
            fresh_ratio = round(min(1.0, vol24 / vol_total), 2) if vol_total > 0 else 0.0
            is_fresh = vol24 >= min_volume_24h and fresh_ratio >= 0.50
            family = classify_market_family(question, yes_label)
            conf_score, conf_label = compute_confidence(vol24, liq, 0.0, vol_total)
            out.append(
                {
                    "id": mid,
                    "event_title": ev_title or question,
                    "question": question,
                    "short_label": str(m.get("groupItemTitle") or "").strip() or question,
                    "outcome": yes_label,
                    "market_family": family,
                    "prob": round(yes_prob, 4),
                    "volume_24h": round(vol24, 2),
                    "volume_total": round(vol_total, 2),
                    "liquidity": round(liq, 2),
                    "fresh_ratio": fresh_ratio,
                    "is_fresh_money": is_fresh,
                    "confidence": conf_score,
                    "confidence_label": conf_label,
                    "horizon": horizon,
                    "kalshi_confirmed": False,
                    "kalshi_prob": None,
                    "kalshi_ticker": None,
                    "end_date": end_date,
                    "kickoff_utc": kickoff.isoformat() if kickoff else None,
                    "observed_utc": ref.isoformat(),
                    "url": f"https://polymarket.com/event/{ev_slug}" if ev_slug else "",
                }
            )
    out.sort(key=lambda r: (r["horizon"] != "MAC", -int(r["confidence"]), -float(r["volume_24h"]), -float(r["volume_total"])))
    return out


class RadarSourceError(RuntimeError):
    """The upstream radar snapshot could not be collected safely."""


def fetch_polymarket_soccer(
    limit: int = 100,
    max_pages: int = 4,
    min_volume_24h: float = 5000.0,
    match_window_hours: float = 72.0,
    timeout: float = 15.0,
    session: requests.Session | None = None,
) -> list[dict[str, Any]]:
    """Polymarket Gamma API'den aktif ve gerçek para akan futbol maç pazarlarını çeker."""
    sess = session or requests.Session()
    raw_events: list[dict[str, Any]] = []
    for page in range(max_pages):
        params = {
            "active": "true",
            "closed": "false",
            "order": "volume24hr",
            "ascending": "false",
            "limit": limit,
            "offset": page * limit,
        }
        try:
            resp = sess.get(GAMMA_EVENTS_URL, params=params, headers=GAMMA_HEADERS, timeout=timeout)
            resp.raise_for_status()
            batch = resp.json()
        except (requests.RequestException, ValueError):
            raise RadarSourceError(f"Polymarket: kaynak hatasi (sayfa {page + 1}).") from None
        if not isinstance(batch, list):
            raise RadarSourceError(f"Polymarket: kaynak hatasi (sayfa {page + 1}, gecersiz yanit).")
        if not batch:
            break
        raw_events.extend(batch)
        if len(batch) < limit:
            break
    return parse_gamma_events(
        raw_events,
        match_window_hours=match_window_hours,
        min_volume_24h=min_volume_24h,
        only_matches=True,
    )


def _proposition(text: Any) -> str:
    # Preserve team tokens, numbers, punctuation within lines and contract direction.
    return " ".join(unicodedata.normalize("NFKC", str(text or "")).casefold().split()).rstrip("?")


def fetch_kalshi_for_radar(timeout: float = 12.0, session: requests.Session | None = None) -> list[dict[str, Any]]:
    """Kalshi açık futbol pazarlarını çeker (kalshi_client varsa onu, yoksa doğrudan açık API'yi kullanır)."""
    try:
        from quantfoot.markets.kalshi_client import fetch_kalshi_soccer_markets

        rows = fetch_kalshi_soccer_markets(limit=200, max_pages=3, timeout=timeout, session=session)
        if any(row.get("kickoff_utc") for row in rows):
            return rows
    except Exception:
        pass
    sess = session or requests.Session()
    out: list[dict[str, Any]] = []
    for base in KALSHI_BASE_URLS:
        try:
            resp = sess.get(f"{base}/markets", params={"status": "open", "limit": 200}, headers=GAMMA_HEADERS, timeout=timeout)
            resp.raise_for_status()
            data = resp.json()
        except Exception:
            continue
        for raw in data.get("markets") or []:
            blob = " ".join(str(raw.get(k) or "") for k in ("ticker", "title", "subtitle", "category")).lower()
            if any(bad in blob for bad in EXCLUDED_KEYWORDS):
                continue
            if not any(kw in blob for kw in SOCCER_KEYWORDS):
                continue
            bid = _to_float(raw.get("yes_bid_dollars"), -1.0)
            ask = _to_float(raw.get("yes_ask_dollars"), -1.0)
            last = _to_float(raw.get("last_price_dollars"), -1.0)
            prob = 0.5 * (bid + ask) if (0.0 <= bid <= ask <= 1.0 and ask > 0.0) else last
            if not (0.02 <= prob <= 0.98):
                continue
            out.append(
                {
                    "ticker": str(raw.get("ticker") or ""),
                    "title": str(raw.get("title") or raw.get("subtitle") or ""),
                    # Trading open/close and expiry are not sports kickoff times.
                    "kickoff_utc": raw.get("game_start_time"),
                    "prob": round(prob, 4),
                    "volume": _to_float(raw.get("volume_24h") or raw.get("volume"), 0.0),
                }
            )
        break
    return out


def enrich_with_kalshi(
    items: list[dict[str, Any]],
    kalshi_markets: Iterable[Mapping[str, Any]],
    max_prob_diff: float = 0.05,
    min_kalshi_volume: float = 50.0,
) -> int:
    """Only confirm a unique, identical affirmative contract at the same kickoff."""
    def key(row, text_field):
        text = _proposition(row.get(text_field))
        kickoff = _parse_iso_utc(row.get("kickoff_utc"))
        return (text, kickoff) if text.startswith("will ") and " vs " in text and kickoff is not None else None

    quotes: dict[tuple, list[Mapping[str, Any]]] = {}
    seen_tickers: Counter[str] = Counter()
    for quote in kalshi_markets:
        ticker = str(quote.get("ticker") or "")
        if ticker:
            seen_tickers[ticker] += 1
        if ticker and (identity := key(quote, "title")) is not None:
            quotes.setdefault(identity, []).append(quote)
    identities = [key(row, "question") for row in items]
    counts = Counter(identities)
    matched = 0
    for row, identity in zip(items, identities):
        if (identity is None or counts[identity] != 1 or row.get("horizon") != "MAC"
                or _proposition(row.get("outcome")) != "yes"):
            continue
        candidates = quotes.get(identity, [])
        if len(candidates) != 1:
            continue
        quote = candidates[0]
        ticker = str(quote["ticker"])
        pm_prob, k_prob = (_to_float(row.get("prob"), -1), _to_float(quote.get("prob"), -1))
        if (seen_tickers[ticker] != 1 or _to_float(quote.get("volume"), 0) < min_kalshi_volume
                or not (0.01 <= pm_prob <= 0.99 and 0.01 <= k_prob <= 0.99)
                or abs(pm_prob - k_prob) > max_prob_diff):
            continue
        row["kalshi_confirmed"] = True
        row["kalshi_prob"] = round(k_prob, 4)
        row["kalshi_ticker"] = ticker
        score = min(99, int(row.get("confidence") or 50) + 10)
        row["confidence"] = score
        row["confidence_label"] = _confidence_label(score)
        matched += 1
    return matched


def detect_money_flow(
    current_markets: Iterable[Mapping[str, Any]],
    prev_state: Mapping[str, Mapping[str, Any]],
    min_delta_prob: float = 0.03,
    min_volume_24h: float = 5000.0,
    volume_spike_usd: float = 5000.0,
    cooldown_hours: float = 3.0,
    re_alert_extra_delta: float = 0.02,
    now: dt.datetime | None = None,
    *,
    max_comparison_minutes: float = 90.0,
) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    """Yalnız yakın, zaman damgalı gözlemden hareket ölçer; aynı yön için tekrar kilidi uygular."""
    ref = now or dt.datetime.now(dt.timezone.utc)
    now_iso = ref.isoformat()
    alerts: list[dict[str, Any]] = []
    new_state: dict[str, dict[str, Any]] = {}

    for m in current_markets:
        mid = str(m["id"])
        prob = float(m["prob"])
        vol24 = float(m.get("volume_24h") or 0.0)
        vol_tot = float(m.get("volume_total") or 0.0)
        liq = float(m.get("liquidity") or 0.0)
        k_conf = bool(m.get("kalshi_confirmed"))
        prev = prev_state.get(mid) or {}

        state_row: dict[str, Any] = {
            "prob": prob,
            "volume_24h": vol24,
            "volume_total": vol_tot,
            "seen_at": now_iso,
            "last_alert_at": prev.get("last_alert_at"),
            "last_alert_prob": prev.get("last_alert_prob"),
            "last_alert_dir": prev.get("last_alert_dir"),
        }
        new_state[mid] = state_row
        if not prev or prev.get("prob") is None:
            continue

        previous_at = _parse_iso_utc(prev.get("seen_at"))
        if previous_at is None:
            continue
        elapsed_minutes = (ref - previous_at).total_seconds() / 60.0
        if not 0 < elapsed_minutes <= max_comparison_minutes:
            continue
        prev_prob = _to_float(prev.get("prob"), -1.0)
        prev_vol = _to_float(prev.get("volume_total"), -1.0)
        if not 0.0 < prev_prob < 1.0:
            continue
        delta_p = prob - prev_prob
        delta_v = max(0.0, vol_tot - prev_vol) if math.isfinite(prev_vol) and prev_vol >= 0 else 0.0
        direction = 1 if delta_p >= 0.0 else -1

        is_steam = abs(delta_p) >= min_delta_prob and vol24 >= min_volume_24h
        is_spike = delta_v >= volume_spike_usd and abs(delta_p) >= 0.015 and vol24 >= min_volume_24h
        if not (is_steam or is_spike):
            continue

        last_dt = _parse_iso_utc(prev.get("last_alert_at"))
        last_dir = prev.get("last_alert_dir")
        last_prob = prev.get("last_alert_prob")
        if last_dt is not None and last_dir == direction and last_prob is not None:
            elapsed_h = (ref - last_dt).total_seconds() / 3600.0
            further_move = (prob - float(last_prob)) * direction
            if elapsed_h < cooldown_hours and further_move < re_alert_extra_delta:
                continue

        state_row["last_alert_at"] = now_iso
        state_row["last_alert_prob"] = round(prob, 4)
        state_row["last_alert_dir"] = direction
        conf_score, conf_label = compute_confidence(vol24, liq, delta_p, vol_tot, kalshi_confirmed=k_conf)
        alerts.append(
            {
                "id": mid,
                "event_title": m.get("event_title"),
                "question": m.get("question"),
                "short_label": m.get("short_label") or m.get("question"),
                "outcome": m.get("outcome"),
                "market_family": m.get("market_family") or "DIGER",
                "horizon": "MAC",
                "prev_prob": round(prev_prob, 4),
                "prob": round(prob, 4),
                "delta_prob": round(delta_p, 4),
                "comparison_minutes": round(elapsed_minutes, 1),
                "delta_vol_usd": round(delta_v, 2),
                "volume_24h": vol24,
                "is_fresh_money": bool(m.get("is_fresh_money")),
                "confidence": conf_score,
                "confidence_label": conf_label,
                "kalshi_confirmed": k_conf,
                "kalshi_prob": m.get("kalshi_prob"),
                "kalshi_ticker": m.get("kalshi_ticker"),
                "end_date": m.get("end_date"),
                "kickoff_utc": m.get("kickoff_utc"),
                "observed_utc": m.get("observed_utc"),
                "reason": "SERT_KAYMA" if is_steam else "HACIM_PATLAMASI",
                "url": m.get("url") or "",
            }
        )

    alerts.sort(
        key=lambda a: (
            0 if a.get("kalshi_confirmed") else 1,
            -int(a["confidence"]),
            -abs(float(a["delta_prob"])),
        )
    )
    return alerts, new_state


def update_clv_ledger(
    ledger: list[dict[str, Any]],
    alerts: Iterable[Mapping[str, Any]],
    current_markets: Iterable[Mapping[str, Any]],
    now: dt.datetime | None = None,
    close_window_minutes: float = 15.0,
) -> list[dict[str, Any]]:
    """Use only an observed pre-kickoff snapshot, never an absent or live quote."""
    ref = now or dt.datetime.now(dt.timezone.utc)
    by_id = {str(m["id"]): m for m in current_markets}
    out = [dict(row) for row in ledger]
    recorded = {(str(r["id"]), r.get("kickoff_utc")) for r in out}
    for a in alerts:
        mid = str(a["id"])
        kickoff = _parse_iso_utc(a.get("kickoff_utc"))
        stamp = _parse_iso_utc(a.get("observed_utc")) if a.get("observed_utc") else ref
        p = _to_float(a.get("prob"), -1)
        move = _to_float(a.get("delta_prob"), 0)
        if (kickoff is None or stamp is None or not stamp <= ref < kickoff
                or not 0 < p < 1 or not math.isfinite(move) or move == 0
                or a.get("horizon", "MAC") != "MAC"):
            continue
        identity = (mid, kickoff.isoformat())
        if identity in recorded:
            continue
        out.append({"id": mid, "question": a.get("question") or mid, "horizon": "MAC",
                    "signal_prob": p, "direction": 1 if move > 0 else -1,
                    "confidence": int(a.get("confidence") or 50),
                    "confidence_label": str(a.get("confidence_label") or "Orta"),
                    "kalshi_confirmed": bool(a.get("kalshi_confirmed")),
                    "kickoff_utc": kickoff.isoformat(), "recorded_at": stamp.isoformat(),
                    "closing_prob": None, "clv": None, "closed_at": None})
        recorded.add(identity)

    window = dt.timedelta(minutes=close_window_minutes)
    for row in out:
        if row.get("clv") is not None or row.get("closing_status") == "unverified":
            continue
        kickoff = _parse_iso_utc(row.get("kickoff_utc"))
        signal_at = _parse_iso_utc(row.get("recorded_at"))
        cur = by_id.get(str(row["id"]))
        if kickoff is None or signal_at is None:
            continue
        if cur:
            stamp = _parse_iso_utc(cur.get("observed_utc")) if cur.get("observed_utc") else ref
            p = _to_float(cur.get("prob"), -1)
            last = _parse_iso_utc(row.get("closing_observed_utc"))
            if (_parse_iso_utc(cur.get("kickoff_utc")) == kickoff and stamp is not None
                    and signal_at < stamp <= ref and kickoff - window <= stamp < kickoff
                    and (last is None or last < stamp) and 0 < p < 1):
                row["closing_candidate"] = p
                row["closing_observed_utc"] = stamp.isoformat()
        if ref >= kickoff:
            last = _parse_iso_utc(row.get("closing_observed_utc"))
            p = _to_float(row.get("closing_candidate"), -1)
            if last is not None and signal_at < last < kickoff and 0 < p < 1:
                row["closing_prob"] = round(p, 4)
                row["clv"] = round((p - float(row["signal_prob"])) * int(row["direction"]), 4)
                row["closed_at"] = ref.isoformat()
                row["closing_status"] = "prematch_snapshot"
            else:
                row["closing_status"] = "unverified"

    return out[-1000:]


def summarize_clv_report(
    ledger: Iterable[Mapping[str, Any]],
    days: int = 7,
    now: dt.datetime | None = None,
) -> str | None:
    """Son N günde kapanan sinyallerin CLV (kapanış çizgisini yenme) karnesini üretir."""
    ref = now or dt.datetime.now(dt.timezone.utc)
    cutoff = ref - dt.timedelta(days=days)
    closed: list[Mapping[str, Any]] = []
    for row in ledger:
        if row.get("clv") is None or row.get("closing_status") != "prematch_snapshot":
            continue
        closed_dt = _parse_iso_utc(row.get("closed_at"))
        if closed_dt is None or not cutoff <= closed_dt <= ref:
            continue
        closed.append(row)
    if not closed:
        return None

    total = len(closed)
    beats = sum(1 for r in closed if float(r["clv"]) > 0.0)
    avg_clv_pts = (sum(float(r["clv"]) for r in closed) / total) * 100.0
    lines = [
        f"Polymarket Haftalik CLV Karnesi (Son {days} gun | {total} kapanan sinyal):",
        f"- Kapanisi yenen: {beats}/{total} (%{(beats / total) * 100:.1f}) | Ort. CLV: {avg_clv_pts:+.2f} puan",
    ]
    for label in ("Yuksek", "Orta", "Dusuk"):
        sub = [r for r in closed if r.get("confidence_label") == label]
        if sub:
            sub_beats = sum(1 for r in sub if float(r["clv"]) > 0.0)
            sub_avg = (sum(float(r["clv"]) for r in sub) / len(sub)) * 100.0
            lines.append(f"- Guven {label}: {sub_beats}/{len(sub)} | Ort. CLV: {sub_avg:+.2f} puan")
    dual = [r for r in closed if r.get("kalshi_confirmed")]
    if dual:
        d_beats = sum(1 for r in dual if float(r["clv"]) > 0.0)
        d_avg = (sum(float(r["clv"]) for r in dual) / len(dual)) * 100.0
        lines.append(f"- Cift Borsa Onayli (Poly+Kalshi): {d_beats}/{len(dual)} | Ort. CLV: {d_avg:+.2f} puan")
    return "\n".join(lines)


def split_telegram_chunks(text: str, max_len: int = 3900) -> list[str]:
    """Uzun Telegram mesajlarını satır bütünlüğünü bozmadan 4096 karakter sınırı altında böler."""
    if not text:
        return []
    chunks: list[str] = []
    buf: list[str] = []
    cur = 0
    for line in text.splitlines():
        add_len = len(line) + (1 if buf else 0)
        if buf and cur + add_len > max_len:
            chunks.append("\n".join(buf))
            buf = [line]
            cur = len(line)
        else:
            buf.append(line)
            cur += add_len
    if buf:
        chunks.append("\n".join(buf))
    return chunks


def _badges(row: Mapping[str, Any]) -> str:
    parts: list[str] = []
    if row.get("is_fresh_money"):
        parts.append("TAZE PARA")
    if row.get("kalshi_confirmed"):
        kp = row.get("kalshi_prob")
        parts.append(f"CIFT BORSA ONAYI (Kalshi %{float(kp)*100:.1f})" if kp is not None else "CIFT BORSA ONAYI")
    return (" | " + " | ".join(parts)) if parts else ""


def _row_label(row: Mapping[str, Any], *, short: bool) -> str:
    raw = (row.get("short_label") if short else None) or row["question"]
    label = " ".join(str(raw).split())
    outcome = " ".join(str(row.get("outcome") or "").split())
    if outcome and outcome.casefold() != "yes" and outcome.casefold() != label.casefold():
        translated = "Hayır" if outcome.casefold() == "no" else outcome
        label += f" ({translated})"
    return f"[{row.get('market_family') or 'DIGER'}] {label}"


def _match_groups(rows: Iterable[dict[str, Any]]) -> dict[tuple[str, str], list[dict[str, Any]]]:
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for row in rows:
        title = " ".join(str(row.get("event_title") or row.get("question") or "Maç").split())
        kickoff = str(row.get("kickoff_utc") or "")
        grouped.setdefault((title, kickoff), []).append(row)
    return grouped


def _tr_number(value: float) -> str:
    return f"{value:.1f}".replace(".", ",")


def format_telegram_message(
    alerts: list[dict[str, Any]],
    all_markets: list[dict[str, Any]],
    include_digest: bool = False,
    clv_report: str | None = None,
) -> str | None:
    """Telegram'da her maçı başlık, her pazarı ayrı satır olarak gösterir."""
    sections: list[str] = []
    if alerts:
        blocks = [f"Polymarket • Anlık hareketler ({len(alerts)} pazar)"]
        for (title, _), rows in _match_groups(alerts).items():
            lines = [title]
            for row in rows:
                before = _tr_number(row["prev_prob"] * 100)
                after = _tr_number(row["prob"] * 100)
                change = f"{row['delta_prob'] * 100:+.1f}".replace(".", ",")
                volume = f"{row['volume_24h']:,.0f}".replace(",", ".")
                elapsed = row.get("comparison_minutes")
                timing = f" · {elapsed:g} dk" if elapsed is not None else ""
                lines.append(
                    f"• {_row_label(row, short=False)}: %{before} → %{after} ({change} puan)"
                    f"{timing} · Hacim: ${volume} · Güven: %{row['confidence']}{_badges(row)}"
                )
            blocks.append("\n".join(lines))
        sections.append("\n\n".join(blocks))

    if include_digest and not all_markets:
        sections.append("Polymarket: Eşikleri karşılayan doğrulanmış maç pazarı bulunamadı.")

    if include_digest and all_markets:
        grouped = _match_groups(all_markets)
        ordered = sorted(
            grouped.items(),
            key=lambda kv: (
                -max(int(x["confidence"]) for x in kv[1]),
                -sum(float(x["volume_24h"]) for x in kv[1]),
            ),
        )
        blocks = [f"Polymarket • Maç özeti ({len(ordered)} maç, {len(all_markets)} pazar)"]
        for (title, _), rows in ordered:
            lines = [title]
            for row in rows:
                prob = _tr_number(row["prob"] * 100)
                lines.append(f"• {_row_label(row, short=True)}: %{prob}{_badges(row)}")
            blocks.append("\n".join(lines))
        sections.append("\n\n".join(blocks))

    if clv_report:
        sections.append(clv_report)
    return "\n\n".join(sections) if sections else None
