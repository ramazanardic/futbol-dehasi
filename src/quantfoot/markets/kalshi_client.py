"""Kalshi ücretsiz açık REST API istemcisi ve Polymarket çapraz doğrulama.

Kalshi Trade API v2 herkese açık piyasa uç noktaları (``GET /markets``, ``/events``,
``/series``) anahtar veya hesap gerektirmez. 2026 şemasındaki string dolar alanları
(``yes_bid_dollars``, ``yes_ask_dollars``) ile eski cent alanlarını birlikte destekler.
"""

from __future__ import annotations

import datetime as dt
import math
from typing import Any, Iterable, Mapping

import requests

from quantfoot.data.fixture_identity import fixture_similarity

KALSHI_BASE_URLS = (
    "https://external-api.kalshi.com/trade-api/v2",
    "https://api.elections.kalshi.com/trade-api/v2",
)
KALSHI_HEADERS = {
    "User-Agent": "QuantFoot/0.2 (+https://github.com/ramazanardic/futbol-dehasi)",
    "Accept": "application/json",
}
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
    "super lig",
    "epl",
    "ucl",
)


def _parse_prob(market: Mapping[str, Any], dollar_key: str, cent_key: str) -> float | None:
    """Kalshi fiyat alanını [0, 1] olasılığa çevirir (önce string dolar, yoksa cent)."""
    raw_d = market.get(dollar_key)
    if raw_d not in (None, ""):
        try:
            v = float(raw_d)
            if math.isfinite(v) and 0.0 <= v <= 1.0:
                return v
        except (TypeError, ValueError):
            pass
    raw_c = market.get(cent_key)
    if raw_c not in (None, ""):
        try:
            v = float(raw_c)
            if math.isfinite(v):
                p = v / 100.0 if v > 1.0 else v
                if 0.0 <= p <= 1.0:
                    return p
        except (TypeError, ValueError):
            pass
    return None


def parse_kalshi_market(market: Mapping[str, Any]) -> dict[str, Any] | None:
    """Tek bir Kalshi pazar nesnesini standart olasılık kaydına çevirir."""
    ticker = str(market.get("ticker") or "").strip()
    title = str(market.get("title") or market.get("subtitle") or "").strip()
    if not ticker or not title:
        return None
    bid = _parse_prob(market, "yes_bid_dollars", "yes_bid")
    ask = _parse_prob(market, "yes_ask_dollars", "yes_ask")
    last = _parse_prob(market, "last_price_dollars", "last_price")
    if bid is not None and ask is not None and ask >= bid and (bid > 0.0 or ask > 0.0):
        mid = 0.5 * (bid + ask)
        spread = ask - bid
    elif last is not None and 0.0 < last < 1.0:
        mid = last
        spread = None
    else:
        return None
    if not (0.01 <= mid <= 0.99):
        return None
    vol_raw = market.get("volume_24h") if market.get("volume_24h") is not None else market.get("volume")
    try:
        volume = float(vol_raw) if vol_raw is not None else 0.0
    except (TypeError, ValueError):
        volume = 0.0
    return {
        "source": "kalshi",
        "ticker": ticker,
        "event_ticker": str(market.get("event_ticker") or ""),
        "title": title,
        "yes_bid": round(bid, 4) if bid is not None else None,
        "yes_ask": round(ask, 4) if ask is not None else None,
        "prob": round(mid, 4),
        "spread": round(spread, 4) if spread is not None else None,
        "volume": round(volume, 2),
        "close_time": market.get("close_time") or market.get("expiration_time"),
        "kickoff_utc": market.get("game_start_time"),
    }


def is_soccer_market(market: Mapping[str, Any]) -> bool:
    """Pazarın futbol (soccer) kategorisine ait olup olmadığını kontrol eder."""
    blob = " ".join(
        str(market.get(k) or "")
        for k in ("ticker", "event_ticker", "series_ticker", "title", "subtitle", "category")
    ).lower()
    if any(w in blob for w in ("women", "wsl", "nwsl", "femen", "kadin")):
        return False
    return any(kw in blob for kw in SOCCER_KEYWORDS)


class KalshiSourceError(RuntimeError):
    """No Kalshi endpoint provided a usable scan."""


def fetch_kalshi_soccer_markets(
    limit: int = 200,
    max_pages: int = 5,
    timeout: float = 15.0,
    session: requests.Session | None = None,
    *,
    strict: bool = False,
) -> list[dict[str, Any]]:
    """Scan a bounded number of pages, optionally refusing partial responses."""
    sess = session or requests.Session()
    for base in KALSHI_BASE_URLS:
        out: list[dict[str, Any]] = []
        cursor: str | None = None
        ok = False
        for _ in range(max_pages):
            params: dict[str, Any] = {"status": "open", "limit": limit}
            if cursor:
                params["cursor"] = cursor
            try:
                resp = sess.get(f"{base}/markets", params=params, headers=KALSHI_HEADERS, timeout=timeout)
                resp.raise_for_status()
                data = resp.json()
                if not isinstance(data, dict) or not isinstance(data.get("markets"), list):
                    raise ValueError("Invalid Kalshi page")
                page = data["markets"]
                cursor = data.get("cursor")
                if cursor and not isinstance(cursor, str):
                    raise ValueError("Invalid Kalshi cursor")
                ok = True
            except (requests.RequestException, ValueError):
                if strict:
                    ok = False
                break
            for raw in page:
                if not isinstance(raw, dict) or not is_soccer_market(raw):
                    continue
                parsed = parse_kalshi_market(raw)
                if parsed is not None:
                    out.append(parsed)
            if not cursor:
                break
        if ok:
            return out
    if strict:
        raise KalshiSourceError("Kalshi: kaynak hatasi, tarama eksik.")
    return []


def cross_confirm_polymarket(
    kalshi_markets: Iterable[Mapping[str, Any]],
    polymarket_rows: Iterable[Mapping[str, Any]],
    min_name_score: float = 0.78,
    max_prob_diff: float = 0.04,
    min_kalshi_volume: float = 100.0,
) -> list[dict[str, Any]]:
    """Polymarket ve Kalshi sinyallerini eşleştirip çift-borsa onaylı listeyi döndürür."""
    k_list = [k for k in kalshi_markets if float(k.get("volume") or 0.0) >= min_kalshi_volume]
    confirmed: list[dict[str, Any]] = []
    for pm in polymarket_rows:
        pm_title = str(pm.get("title") or pm.get("question") or pm.get("match") or "").strip()
        try:
            pm_prob = float(pm.get("prob") if pm.get("prob") is not None else pm.get("yes_prob"))
        except (TypeError, ValueError):
            continue
        if not pm_title or not (0.01 <= pm_prob <= 0.99):
            continue
        best_k: Mapping[str, Any] | None = None
        best_score = 0.0
        for k in k_list:
            score = fixture_similarity(pm_title, str(k.get("title") or ""))
            if score > best_score:
                best_score = score
                best_k = k
        if best_k is None or best_score < min_name_score:
            continue
        k_prob = float(best_k["prob"])
        diff = abs(pm_prob - k_prob)
        if diff <= max_prob_diff:
            confirmed.append(
                {
                    "title": pm_title,
                    "kalshi_ticker": best_k["ticker"],
                    "polymarket_prob": round(pm_prob, 4),
                    "kalshi_prob": round(k_prob, 4),
                    "consensus_prob": round(0.5 * (pm_prob + k_prob), 4),
                    "prob_diff": round(diff, 4),
                    "name_score": round(best_score, 3),
                    "kalshi_volume": best_k.get("volume", 0.0),
                    "confirmed_at": dt.datetime.now(dt.timezone.utc).isoformat(),
                }
            )
    confirmed.sort(key=lambda r: (r["prob_diff"], -float(r.get("kalshi_volume") or 0.0)))
    return confirmed
