"""Kalshi ücretsiz açık REST API istemcisi ve Polymarket çapraz doğrulama.

Kalshi Trade API v2 herkese açık piyasa uç noktaları (``GET /markets``, ``/events``,
``/series``) anahtar veya hesap gerektirmez. 2026 şemasındaki string dolar alanları
(``yes_bid_dollars``, ``yes_ask_dollars``) ile eski cent alanlarını birlikte destekler.
"""

from __future__ import annotations

import datetime as dt
import math
import re
import unicodedata
from collections import Counter
from typing import Any, Iterable, Mapping

import requests

from quantfoot.data.fixture_scope import excluded
from quantfoot.data.fixture_time import fixture_time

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

_SOCCER_TEXT = re.compile(r"\b(?:" + "|".join(map(re.escape, SOCCER_KEYWORDS)) + r")\b", re.I)
_SOCCER_SERIES = re.compile(r"^(?:KX)?(?:EPL|UCL|UEL|MLS|LALIGA|BUNDESLIGA|LIGUE1|SERIEA)"
                            r"(?:GAME|SPREAD|TOTAL|TEAMTOTAL|BTTS)?(?:-|$)", re.I)
_OTHER_SPORT = re.compile(r"\b(?:nfl|nba|wnba|ncaa|nhl|mlb|ncaaf|ncaab|american football|"
                          r"college football|pro football|ucla|basketball|baseball|hockey|"
                          r"rugby|cricket|tennis|esports)\b", re.I)
_MAX_SPREAD = 0.15


def _number(value: Any) -> float | None:
    try:
        out = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return out if math.isfinite(out) else None


def _parse_prob(market: Mapping[str, Any], dollar_key: str, cent_key: str) -> float | None:
    """Kalshi fiyat alanını [0, 1] olasılığa çevirir (önce string dolar, yoksa cent)."""
    dollars = market.get(dollar_key)
    if dollars not in (None, ""):
        price = _number(dollars)
    else:
        cents = _number(market.get(cent_key))
        price = None if cents is None else cents / 100
    return price if price is not None and 0 <= price <= 1 else None


def parse_kalshi_market(market: Mapping[str, Any]) -> dict[str, Any] | None:
    """Only accept a liquid two-sided quote, never a last trade in place of a quote."""
    ticker = str(market.get("ticker") or "").strip()
    title = str(market.get("title") or market.get("subtitle") or "").strip()
    if not ticker or not title or not is_soccer_market(market):
        return None
    bid = _parse_prob(market, "yes_bid_dollars", "yes_bid")
    ask = _parse_prob(market, "yes_ask_dollars", "yes_ask")
    if bid is None or ask is None or not 0 < bid <= ask < 1 or ask - bid > _MAX_SPREAD + 1e-9:
        return None
    vol_raw = next((market.get(key) for key in ("volume_24h_fp", "volume_24h", "volume_fp", "volume")
                    if market.get(key) not in (None, "")), None)
    volume = _number(vol_raw)
    if volume is None or volume <= 0:
        return None
    mid = (bid + ask) / 2
    if not .01 <= mid <= .99:
        return None
    kickoff = market.get("game_start_time")
    return {
        "source": "kalshi",
        "ticker": ticker,
        "event_ticker": str(market.get("event_ticker") or ""),
        "title": title,
        "yes_bid": round(bid, 4),
        "yes_ask": round(ask, 4),
        "prob": round(mid, 4),
        "spread": round(ask - bid, 4),
        "volume": round(volume, 2),
        "close_time": market.get("close_time") or market.get("expiration_time"),
        "kickoff_utc": kickoff if fixture_time(kickoff) is not None else None,
    }


def is_soccer_market(market: Mapping[str, Any]) -> bool:
    ids = tuple(str(market.get(k) or "") for k in ("ticker", "event_ticker", "series_ticker"))
    if (any(v.upper().startswith("KXMVE") for v in ids)
            or market.get("mve_collection_ticker") or market.get("mve_selected_legs")):
        return False
    raw = " ".join(str(market.get(k) or "") for k in ("title", "subtitle", "category"))
    blob = " ".join((*ids, raw)).replace("_", " ")
    if excluded({**market, "name": blob}) or _OTHER_SPORT.search(blob):
        return False
    return bool(_SOCCER_TEXT.search(blob) or any(_SOCCER_SERIES.match(v) for v in ids))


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
                if not isinstance(raw, dict):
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
    """Only compare a unique, identical affirmative proposition at the same verified kickoff."""
    def key(row, title):
        text = " ".join(unicodedata.normalize("NFKC", title).casefold().split()).rstrip("?")
        kickoff = fixture_time(row.get("kickoff_utc"))
        proposition = re.search(r"\b(?:win|wins|draw|tie|over|under|score|scores|qualify|advance)\b", text)
        return (text, kickoff) if proposition and kickoff is not None else None

    by_key: dict[tuple, list[Mapping[str, Any]]] = {}
    tickers: Counter[str] = Counter()
    for k in kalshi_markets:
        ticker = str(k.get("ticker") or "")
        if ticker:
            tickers[ticker] += 1
        identity = key(k, str(k.get("title") or ""))
        if ticker and identity is not None:
            by_key.setdefault(identity, []).append(k)
    pm_entries = [(pm, str(pm.get("question") or pm.get("title") or pm.get("match") or "").strip())
                  for pm in polymarket_rows]
    def affirmative(pm):
        side = str(pm.get("outcome") or "").strip().casefold()
        return side == "yes" or (not side and pm.get("yes_prob") is not None)

    pm_entries = [(pm, title) for pm, title in pm_entries if affirmative(pm)]
    pm_counts = Counter(key(pm, title) for pm, title in pm_entries)
    confirmed: list[dict[str, Any]] = []
    for pm, title in pm_entries:
        identity = key(pm, title)
        if identity is None or pm_counts[identity] != 1:
            continue
        candidates = by_key.get(identity, [])
        if len(candidates) != 1 or min_name_score > 1.0:
            continue
        k = candidates[0]
        volume, spread = _number(k.get("volume")), _number(k.get("spread"))
        pm_prob = _number(pm.get("yes_prob") if pm.get("yes_prob") is not None else pm.get("prob"))
        k_prob = _number(k.get("prob"))
        if (tickers[str(k["ticker"])] != 1 or not is_soccer_market(k)
                or volume is None or volume < min_kalshi_volume or spread is None or not 0 <= spread <= _MAX_SPREAD
                or pm_prob is None or k_prob is None or not (.01 <= pm_prob <= .99 and .01 <= k_prob <= .99)):
            continue
        diff = abs(pm_prob - k_prob)
        if diff <= max_prob_diff:
            confirmed.append({
                "title": title,
                "kickoff_utc": identity[1].isoformat(),
                "kalshi_ticker": k["ticker"],
                "polymarket_prob": round(pm_prob, 4),
                "kalshi_prob": round(k_prob, 4),
                "consensus_prob": round((pm_prob + k_prob) / 2, 4),
                "prob_diff": round(diff, 4),
                "name_score": 1.0,
                "kalshi_volume": volume,
                "confirmed_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            })
    return sorted(confirmed, key=lambda r: (r["prob_diff"], -r["kalshi_volume"]))
