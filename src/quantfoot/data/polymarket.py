"""Polymarket futbol piyasaları çekici (Gamma API + CLOB emir defteri + Data API).

Ücretsiz, anahtarsız ve kotasız herkese açık uç noktalar:
  * Gamma API (gamma-api.polymarket.com): aktif futbol ligleri (/sports) ve sayfalı maç etkinlikleri (/events)
  * CLOB API  (clob.polymarket.com): toplu alış/satış emir defteri (/books)
  * Data API  (data-api.polymarket.com): açık pozisyon (/oi), işlemler ve fiyat geçmişi (/v2/prices-history)

Çıktı, ``fetch_global_odds.py`` (``references.json``) ve ``nesine_uyari.py`` (``direct_fair``) ile birebir
uyumlu referans satırları üretir. Kupa "turu geçer (To Advance / Qualify)" ve kadın futbolu piyasaları
kesin olarak elenir; yalnızca likit (hacim ve spread kapısını geçen) 90 dakikalık pazarlar alınır.
"""

from __future__ import annotations

import datetime as dt
import json
import math
import re
import time
from pathlib import Path
from typing import Any, Mapping, Sequence

import requests
from requests.adapters import HTTPAdapter

from quantfoot.data.fixture_scope import excluded
from quantfoot.data.fixture_time import fixture_time

GAMMA_API = "https://gamma-api.polymarket.com"
CLOB_API = "https://clob.polymarket.com"
DATA_API = "https://data-api.polymarket.com"
SOURCE_LABEL = "Polymarket (borsa)"
UA = {"User-Agent": "Mozilla/5.0 (QuantFoot research; contact via repository)"}

MAX_SPREAD = 0.04            # alış-satış aralığı en çok %4 (Smarkets/Matchbook ile aynı kapı)
MIN_VOLUME_USD = 5_000.0     # sığ/yanıltıcı piyasaları elemek için taban toplam hacim (USD)
MIN_LIQUIDITY_USD = 1_500.0  # emir defteri taban likiditesi (USD)
MAX_PAGES_PER_TAG = 5        # lig etiketi başına sayfa sınırı (eski ad; geriye uyumluluk)
MAX_PAGES_SOCCER = 40        # genel futbol etiketi: maç başına ~7 alt etkinlik olduğundan 7 günlük pencere ~2.000 etkinlik
DEFAULT_FALLBACK_TAGS: tuple[str, ...] = (
    "soccer", "epl", "ucl", "laliga", "serie-a", "bundesliga", "ligue-1",
    "mls", "europa-league", "conference-league", "fa-cup", "copa-del-rey",
)

_NON_90M_RE = re.compile(
    r"\b(?:to advance|advance to|qualify|lift the trophy|win the (?:cup|title|league|tournament|championship)|"
    r"(?:league|cup|tournament|championship)\s+winner|champion|relegat\w*|top\s*4|golden boot|penalty shootout|extra time|aggregate|next manager|transfer)\b",
    re.I,
)
_VS_RE = re.compile(r"\s+(?:vs\.?|v\.?)\s+", re.I)
_DRAW_RE = re.compile(r"\b(?:draw|tie|end in a draw)\b", re.I)
_BTTS_RE = re.compile(r"\b(?:both teams to score|btts)\b", re.I)
_FIRST_HALF_RE = re.compile(r"\b(?:1st half|first half|1h|half[- ]?time)\b", re.I)
_SECOND_HALF_RE = re.compile(r"\b(?:2nd half|second half|2h)\b", re.I)
_OU_RE = re.compile(r"\b(?:o/u|over/under|total goals?)\s*(\d+(?:\.\d+)?)\b", re.I)
_HALF_WORDS_RE = re.compile(r"\b(?:1st|2nd|first|second)\s+half\b|\b(?:1h|2h|half[- ]?time)\b", re.I)


def _is_team_total(qtext: str, ou_match: re.Match[str]) -> bool:
    """``Maç: Takım O/U 2.5`` takım toplamıdır; maç toplamı ``Maç: O/U 2.5`` ya da ``1st Half O/U 1.5`` olur.

    O/U ifadesinden önceki parçada (son ``:``'dan sonrası) yarı adları çıkınca kelime kalıyorsa ve bu parça
    ``A vs B`` başlığı değilse satır tek takımın golleridir; maç toplamı yerine yazılmamalıdır.
    """
    head = qtext[: ou_match.start()]
    seg = head.rsplit(":", 1)[-1]
    if re.search(r"\bvs\.?\b|\bv\b", seg, re.I):
        return False
    seg = _HALF_WORDS_RE.sub(" ", seg)
    seg = re.sub(r"\b(?:will|the|be|match|game|total|goals?|in)\b", " ", seg, flags=re.I)
    return bool(re.search(r"[^\W\d_]", seg))


_CORNER_CARD_RE = re.compile(r"\b(?:corner|card|booking|yellow|red|shot|assist|scorer|goalscorer)\b", re.I)
_SOCCER_SPORT_HINTS = (
    "soccer", "football", "epl", "premier", "ucl", "champions", "europa", "conference",
    "laliga", "la-liga", "serie", "bundesliga", "ligue", "mls", "eredivisie", "liga",
    "copa", "cup", "efl", "championship", "brasileir", "libertadores", "sudamericana",
)


def _build_session(pool_size: int = 12) -> requests.Session:
    sess = requests.Session()
    sess.headers.update(UA)
    adapter = HTTPAdapter(pool_connections=pool_size, pool_maxsize=pool_size)
    sess.mount("https://", adapter)
    sess.mount("http://", adapter)
    return sess


def _request_json(
    session: requests.Session,
    method: str,
    url: str,
    *,
    params: Mapping[str, Any] | None = None,
    json_body: Any = None,
    timeout: tuple[float, float] | float = (6.0, 12.0),
    retries: int = 2,
    deadline: float | None = None,
) -> Any:
    """429/5xx için sınırlı yeniden denemeli güvenli JSON istemcisi."""
    for attempt in range(retries + 1):
        if deadline is not None and time.monotonic() >= deadline:
            return None
        try:
            if method == "POST":
                r = session.post(url, params=params, json=json_body, timeout=timeout)
            else:
                r = session.get(url, params=params, timeout=timeout)
            if r.status_code == 200:
                return r.json()
            if r.status_code in {429, 500, 502, 503, 504} and attempt < retries:
                wait = min(2.0 * (attempt + 1), 5.0)
                if deadline is None or time.monotonic() + wait < deadline:
                    time.sleep(wait)
                    continue
            return None
        except (requests.RequestException, ValueError):
            if attempt < retries and (deadline is None or time.monotonic() + 1.5 < deadline):
                time.sleep(1.0)
                continue
            return None
    return None


def _as_float(val: Any) -> float | None:
    if val is None or isinstance(val, bool):
        return None
    try:
        x = float(val)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def _as_list(val: Any) -> list[Any]:
    if isinstance(val, list):
        return val
    if isinstance(val, str):
        s = val.strip()
        if s.startswith("["):
            try:
                parsed = json.loads(s)
                if isinstance(parsed, list):
                    return parsed
            except ValueError:
                return []
    return []


def _event_kickoff(event: Mapping[str, Any]) -> dt.datetime | None:
    # Use sports kickoff evidence, not the generic event/listing clock.
    # Never promote eventDate or settlement endDate to a kickoff.
    values = [event.get("gameStartTime")]
    values.extend(m.get("gameStartTime") for m in (event.get("markets") or [])
                  if isinstance(m, Mapping) and not m.get("closed"))
    supplied = [fixture_time(v) for v in values if v not in (None, "")]
    if supplied:
        known = set(supplied)
        return supplied[0] if len(known) == 1 else None
    return None


def is_non_90m_market(text: str) -> bool:
    """Kupa tur geçer, şampiyonluk, uzatma veya sezonluk uzun vadeli pazar mı?"""
    return bool(_NON_90M_RE.search(text or ""))


def parse_match_teams(title: str) -> tuple[str, str] | None:
    """Etkinlik başlığından (ev, deplasman) takım adlarını çıkarır."""
    clean = re.sub(r"\s*[-:|]\s*(?:more markets|exact score|props|player props).*$", "", (title or "").strip(), flags=re.I)
    clean = re.sub(r"^(?:[A-Z0-9]{2,6}\s*:\s*)", "", clean).strip()
    parts = _VS_RE.split(clean, maxsplit=1)
    if len(parts) != 2:
        return None
    home = re.sub(r"\s*\([^)]*\)\s*$", "", parts[0]).strip(" -:|?")
    away = re.sub(r"\s*\([^)]*\)\s*$", "", parts[1]).strip(" -:|?")
    if not home or not away or len(home) > 60 or len(away) > 60:
        return None
    return home, away


def _eligible_teams(event: Mapping[str, Any]) -> tuple[str, str] | None:
    title = str(event.get("title") or "").strip()
    raw_teams = _VS_RE.split(title, maxsplit=1)
    league = str(event.get("seriesSlug") or event.get("league") or event.get("ticker") or "")
    if len(raw_teams) != 2 or is_non_90m_market(title):
        return None
    if excluded({**event, "league": league, "home": raw_teams[0], "away": raw_teams[1]}):
        return None
    return parse_match_teams(title)


def _norm_tok(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (text or "").casefold()).strip()


_TEAM_STOP = {"fc", "sc", "cf", "ac", "afc", "club", "will", "win", "the", "on", "de", "of"}


def _team_tokens(text: str) -> set[str]:
    return {t for t in _norm_tok(text).split() if len(t) >= 3 and t not in _TEAM_STOP and not t.isdigit()}


def _team_matches(label: str, team: str) -> bool:
    a, b = _norm_tok(label), _norm_tok(team)
    if not a or not b:
        return False
    if b in a or a in b:
        return True
    ta, tb = _team_tokens(a), _team_tokens(b)
    return bool(ta and tb and len(ta & tb) >= max(1, min(len(ta), len(tb)) - 1))


def _side_for_label(label: str, home: str, away: str) -> str | None:
    """Bir YES etiketinin ev mi deplasman mı olduğunu bulur; iki takımın ortak kelimeleri karar vermez.

    "Real Ávila CF - Real Madrid CF" ya da "Manchester United - Manchester City" gibi maçlarda ortak kelime
    ("real", "manchester") etiketi iki takıma birden eşleştirip 1X2 tahtasını düşürüyordu.
    """
    a = _norm_tok(re.sub(r"\bwin\b.*$", "", label, flags=re.I).removeprefix("Will ").removeprefix("will "))
    nh, na = _norm_tok(home), _norm_tok(away)
    if a and a == nh and a != na:
        return "HOME"
    if a and a == na and a != nh:
        return "AWAY"
    ta = _team_tokens(a)
    th, tw = _team_tokens(home), _team_tokens(away)
    common = th & tw
    uh, uw = (ta & th) - common, (ta & tw) - common
    if uh and not uw:
        return "HOME"
    if uw and not uh:
        return "AWAY"
    if not common:
        hm, am = _team_matches(label, home), _team_matches(label, away)
        if hm != am:
            return "HOME" if hm else "AWAY"
    return None


def _book_quote(
    market: Mapping[str, Any],
    books_by_token: Mapping[str, Mapping[str, Any]],
    outcome_index: int = 0,
) -> tuple[float, float, float, float, str | None] | None:
    """Bir sonucun (orta olasılık, spread, alış derinliği USD, satış derinliği USD, token_id) bilgisini döner."""
    token_ids = [str(t) for t in _as_list(market.get("clobTokenIds"))]
    tok = token_ids[outcome_index] if outcome_index < len(token_ids) else None
    bid: float | None = None
    ask: float | None = None
    bid_depth = 0.0
    ask_depth = 0.0

    if tok and tok in books_by_token:
        book = books_by_token[tok]
        bids = book.get("bids") or []
        asks = book.get("asks") or []
        valid_bids = [
            (p, s or 0.0)
            for b in bids if isinstance(b, Mapping)
            for p, s in [(_as_float(b.get("price")), _as_float(b.get("size")))]
            if p is not None and 0.0 < p < 1.0
        ]
        valid_asks = [
            (p, s or 0.0)
            for a in asks if isinstance(a, Mapping)
            for p, s in [(_as_float(a.get("price")), _as_float(a.get("size")))]
            if p is not None and 0.0 < p < 1.0
        ]
        if valid_bids:
            bid = max(p for p, _ in valid_bids)
            bid_depth = sum(p * s for p, s in valid_bids if p >= bid - 0.03)
        if valid_asks:
            ask = min(p for p, _ in valid_asks)
            ask_depth = sum(p * s for p, s in valid_asks if p <= ask + 0.03)

    if (bid is None or ask is None) and outcome_index == 0:
        gb = _as_float(market.get("bestBid"))
        ga = _as_float(market.get("bestAsk"))
        if gb is not None and ga is not None and 0.0 < gb <= ga < 1.0:
            bid, ask = gb, ga

    if bid is None or ask is None or not (0.0 < bid <= ask < 1.0):
        return None
    spread = ask - bid
    mid = 0.5 * (bid + ask)
    if not (0.01 < mid < 0.99):
        return None
    return mid, spread, round(bid_depth, 2), round(ask_depth, 2), tok


def _parse_binary_quote(
    market: Mapping[str, Any],
    books_by_token: Mapping[str, Mapping[str, Any]],
    max_spread: float,
    labels: tuple[str, str] = ("yes", "no"),
) -> tuple[float, float, float, float, float, str | None] | None:
    """Return a binary quote with probability, depth and token ordered by the requested labels."""
    outcomes = [str(o).strip().casefold() for o in _as_list(market.get("outcomes"))]
    if len(outcomes) != 2 or set(outcomes) != set(labels):
        return None
    first, second = (outcomes.index(label) for label in labels)
    q0 = _book_quote(market, books_by_token, first)
    if q0 is None or q0[1] > max_spread:
        return None
    mid0, sp0, bd0, ad0, tok0 = q0
    q1 = _book_quote(market, books_by_token, second)
    if q1 is not None and q1[1] <= max_spread:
        tot = mid0 + q1[0]
        if not (0.95 <= tot <= 1.05):
            return None
        return mid0 / tot, q1[0] / tot, max(sp0, q1[1]), bd0, ad0, tok0
    return mid0, 1.0 - mid0, sp0, bd0, ad0, tok0


SOCCER_TAG_ID = "100350"          # Gamma "Soccer" etiketi; lig etiketleri /sports satırlarında bunun yanında gelir
_GENERIC_TAG_IDS = {"1", "100639"}  # "Sports" ve "Games": tüm sporlar, futbol değil
# Ana maçla birleşen alt etkinlikler (slug sonekleri). "First Team to Score" ve "Exact Score" gibi alt etkinlikler
# 1X2'ye benzeyen evet/hayır soruları taşır ve ayrı maç sanılmamalıdır; okunmazlar.
_MERGE_SUFFIXES = ("-more-markets", "-halftime-result")
_SKIP_SUFFIXES = ("-total-corners", "-player-props", "-exact-score", "-first-team-to-score", "-second-half-result")


def tag_params(tag: str) -> dict[str, str]:
    """Gamma /events filtresi: sayısal etiket kimliği ``tag_id``, metin etiket ``tag_slug`` ile sorgulanır."""
    tag = str(tag).strip()
    return {"tag_id": tag} if tag.isdigit() else {"tag_slug": tag}


def fetch_sports_tags(session: requests.Session, *, deadline: float | None = None) -> list[str]:
    """Gamma /sports satırlarından futbol liglerinin etiketlerini bulur (önce genel futbol etiketi).

    /sports her ligi ``tags="1,100639,<spor>,<lig>"`` biçiminde sayısal kimliklerle verir. Futbol satırı
    ``100350`` (Soccer) etiketini taşır; ad ipucuyla seçmek kriket "Cup" liglerini de alıyordu.
    Sayısal kimlikler :func:`tag_params` ile ``tag_id`` olarak sorgulanmalıdır.
    """
    tags: list[str] = [SOCCER_TAG_ID]
    payload = _request_json(session, "GET", f"{GAMMA_API}/sports", timeout=(6.0, 12.0), retries=1, deadline=deadline)
    rows = payload if isinstance(payload, list) else payload.get("data", []) if isinstance(payload, dict) else []
    for row in rows:
        if not isinstance(row, Mapping):
            continue
        raw_tags = row.get("tags")
        ids = [t.strip() for t in raw_tags.split(",")] if isinstance(raw_tags, str) else \
            [str(t).strip() for t in raw_tags] if isinstance(raw_tags, list) else []
        if SOCCER_TAG_ID not in ids:
            continue
        tags.extend(t for t in ids if t and t not in _GENERIC_TAG_IDS and t != SOCCER_TAG_ID)
        if row.get("primaryTagId") is not None:
            tags.append(str(row["primaryTagId"]))
    seen: set[str] = set()
    out: list[str] = []
    for t in (*tags, *DEFAULT_FALLBACK_TAGS):
        low = t.casefold()
        if low and low not in seen:
            seen.add(low)
            out.append(t)
    return out


def _fetch_clob_books(
    session: requests.Session,
    token_ids: Sequence[str],
    *,
    deadline: float | None = None,
) -> dict[str, dict[str, Any]]:
    """CLOB /books uç noktasından toplu emir defteri (bid/ask derinliği) çeker."""
    books: dict[str, dict[str, Any]] = {}
    uniq = [t for t in dict.fromkeys(token_ids) if t]
    for start in range(0, len(uniq), 50):
        if deadline is not None and time.monotonic() >= deadline:
            break
        chunk = uniq[start : start + 50]
        data = _request_json(
            session, "POST", f"{CLOB_API}/books",
            json_body=[{"token_id": t} for t in chunk],
            timeout=(6.0, 12.0), retries=1, deadline=deadline,
        )
        if isinstance(data, list):
            for item in data:
                if isinstance(item, Mapping) and item.get("asset_id"):
                    books[str(item["asset_id"])] = dict(item)
    return books


def fetch_open_interest(
    session: requests.Session,
    condition_ids: Sequence[str],
    *,
    deadline: float | None = None,
) -> float | None:
    """Data API /oi üzerinden bir maçın kilitli toplam açık pozisyonunu (USD) döner."""
    total = 0.0
    found = False
    for cid in dict.fromkeys(c for c in condition_ids if c):
        if deadline is not None and time.monotonic() >= deadline:
            break
        data = _request_json(session, "GET", f"{DATA_API}/oi", params={"market": cid}, timeout=(5.0, 8.0), retries=0, deadline=deadline)
        items = data if isinstance(data, list) else [data] if isinstance(data, Mapping) else []
        for it in items:
            if isinstance(it, Mapping):
                val = _as_float(it.get("value") or it.get("open_interest") or it.get("oi"))
                if val is not None and val >= 0:
                    total += val
                    found = True
    return round(total, 2) if found else None


def fetch_whale_trades(
    session: requests.Session,
    condition_id: str,
    yes_token: str,
    *,
    min_cash_usd: float = 2_500.0,
    lookback_minutes: float = 60.0,
    now: dt.datetime | None = None,
    deadline: float | None = None,
) -> dict[str, Any]:
    """Data API /trades üzerinden son N dakikadaki balina işlemlerini (nakit USD) özetler."""
    ref_now = now or dt.datetime.now(dt.timezone.utc)
    cutoff_ts = ref_now.timestamp() - max(1.0, float(lookback_minutes)) * 60.0
    net_buy = 0.0
    total_cash = 0.0
    max_trade = 0.0
    count = 0
    if not condition_id or not yes_token or (deadline is not None and time.monotonic() >= deadline):
        return {}
    data = _request_json(
        session, "GET", f"{DATA_API}/v2/trades",
        params={"condition": condition_id, "filter_type": "CASH", "filter_amount": int(min_cash_usd),
                "taker_only": "true", "limit": 25},
        timeout=(5.0, 8.0), retries=0, deadline=deadline,
    )
    v2 = isinstance(data, Mapping)
    rows = data.get("data") if v2 else data
    if not isinstance(rows, list):
        return {}
    for tr in rows:
        if not isinstance(tr, Mapping) or str(tr.get("token_id") or tr.get("asset") or "") != yes_token:
            continue
        market = tr.get("condition_id") or tr.get("conditionId")
        if (v2 or market) and str(market or "") != condition_id:
            continue
        outcome = str(tr.get("outcome") or "").strip().casefold()
        if outcome and outcome != "yes":
            continue
        ts = _as_float(tr.get("timestamp"))
        if ts is not None and ts > 1e12:
            ts /= 1000.0
        if ts is None or not cutoff_ts <= ts <= ref_now.timestamp():
            continue
        price = _as_float(tr.get("price"))
        size = _as_float(tr.get("size"))
        cash = _as_float(tr.get("usdc_size") or tr.get("usdcSize"))
        if cash is None and price is not None and size is not None:
            cash = price * size
        if cash is None or cash < min_cash_usd:
            continue
        side = str(tr.get("side") or "").upper()
        if side not in {"BUY", "SELL"}:
            continue
        total_cash += cash
        net_buy += cash if side == "BUY" else -cash
        max_trade = max(max_trade, cash)
        count += 1
    return {
        "count": count,
        "total_usd": round(total_cash, 2),
        "net_buy_usd": round(net_buy, 2),
        "max_trade_usd": round(max_trade, 2),
    }


def parse_price_history(data: Any, *, start_ts: float | None = None, end_ts: float | None = None) -> list[tuple[float, float]]:
    """/v2/prices-history yanıtını (zaman, fiyat) listesine çevirir; uzlaşma noktası (0/1) ve pencere dışı atılır."""
    rows = data.get("data") if isinstance(data, Mapping) else None
    pts: list[tuple[float, float]] = []
    for pt in rows if isinstance(rows, list) else []:
        if not isinstance(pt, Mapping):
            continue
        ts, pr = _as_float(pt.get("timestamp")), _as_float(pt.get("price"))
        if ts is None or pr is None or not 0.0 < pr < 1.0:
            continue
        if (start_ts is not None and ts < start_ts) or (end_ts is not None and ts > end_ts):
            continue
        pts.append((ts, pr))
    pts.sort(key=lambda x: x[0])
    return pts


def fetch_price_history_deltas(
    session: requests.Session,
    token_id: str,
    *,
    now: dt.datetime | None = None,
    deadline: float | None = None,
    live: bool = False,
) -> dict[str, float]:
    """Data API /v2/prices-history üzerinden olasılık kaymasını (canlıda 5/15/60 dk, maç önünde 1/6/24 saat) hesaplar.

    CLOB ``/prices-history`` 410 ile emekliye ayrıldı; yeni uç ``token_id``/``start``/``end`` alır ve
    ``{"data": [{"timestamp", "price", "resolution_seconds"}]}`` döndürür.
    """
    ref_now = now or dt.datetime.now(dt.timezone.utc)
    end_ts = int(ref_now.timestamp())
    start_ts = end_ts - (3600 if live else 24 * 3600)
    data = _request_json(
        session, "GET", f"{DATA_API}/v2/prices-history",
        params={"token_id": token_id, "start": start_ts, "end": end_ts + 1,
                "bucket_seconds": 60 if live else 300},
        timeout=(5.0, 8.0), retries=0, deadline=deadline,
    )
    pts = parse_price_history(data, start_ts=start_ts, end_ts=end_ts)
    if len(pts) < 2:
        return {}
    pts.sort(key=lambda x: x[0])
    latest_t, latest_p = pts[-1]
    out: dict[str, float] = {}
    windows = (("delta_5m", 300.0), ("delta_15m", 900.0), ("delta_1h", 3600.0)) if live else (
        ("delta_1h", 3600.0), ("delta_6h", 6 * 3600.0), ("delta_24h", 24 * 3600.0))
    for label, secs in windows:
        target = latest_t - secs
        anchor = min(pts, key=lambda x: abs(x[0] - target))
        if abs(anchor[0] - target) <= secs * 0.6 and anchor[0] < latest_t:
            out[label] = round(latest_p - anchor[1], 4)
    if ref_now.timestamp() - latest_t > (600.0 if live else 3600.0):
        out["stale_history"] = 1.0
    return out


def _live_event_open(event: Mapping[str, Any]) -> bool:
    status = str(event.get("status") or "").strip().casefold().replace("_", " ")
    return (event.get("live") is True and not event.get("ended") and not event.get("closed")
            and status not in {"ft", "final", "finished", "full time", "ended",
                               "postponed", "cancelled", "canceled", "abandoned", "suspended"})


def parse_event_to_reference(
    event: Mapping[str, Any],
    books_by_token: Mapping[str, Mapping[str, Any]],
    *,
    now: dt.datetime,
    window_hours: float = 7 * 24.0,
    max_spread: float = MAX_SPREAD,
    min_volume_usd: float = MIN_VOLUME_USD,
    min_liquidity_usd: float = MIN_LIQUIDITY_USD,
    include_live: bool = False,
    live_max_minutes: float = 125.0,
    allow_totals_only: bool = False,
) -> dict[str, Any] | None:
    """Tek bir Polymarket futbol etkinliğini QuantFoot referans kaydına dönüştürür."""
    teams = _eligible_teams(event)
    if teams is None:
        return None
    home, away = teams
    league = str(event.get("seriesSlug") or event.get("league") or event.get("ticker") or "").strip()

    ko = _event_kickoff(event)
    if ko is None:
        return None
    elapsed_min = (now - ko).total_seconds() / 60.0
    is_live = False
    if elapsed_min >= 0.0:
        if not include_live or elapsed_min > live_max_minutes or not _live_event_open(event):
            return None
        is_live = True
    elif ko > now + dt.timedelta(hours=window_hours):
        return None
    eff_spread = max(max_spread, 0.05) if is_live else max_spread

    vol = _as_float(event.get("volume")) or 0.0
    liq = _as_float(event.get("liquidity")) or 0.0
    if vol < min_volume_usd and liq < min_liquidity_usd:
        return None

    raw_markets = [m for m in (event.get("markets") or []) if isinstance(m, Mapping) and not m.get("closed")]
    if not raw_markets:
        return None

    x12_probs: dict[str, float] = {}
    x12_spreads: list[float] = []
    x12_tokens: dict[str, str] = {}
    x12_cids: list[str] = []
    x12_contracts: dict[str, dict[str, str]] = {}
    x12_side_imbalance: dict[str, dict[str, float]] = {}
    x12_depth_bid = 0.0
    x12_depth_ask = 0.0
    ou25: list[Any] | None = None
    ou25_spread: float | None = None
    ou25_books: set[tuple] = set()
    direct_markets: dict[str, dict[str, float]] = {}
    ht_probs: dict[str, float] = {}
    seen_slots: dict[tuple[bool, str], tuple[Any, ...]] = {}
    ht_conflict = False

    for m in raw_markets:
        qtext = str(m.get("question") or m.get("groupItemTitle") or "").strip()
        gtitle = str(m.get("groupItemTitle") or "").strip()
        if is_live:
            uma_st = str(m.get("umaResolutionStatus") or "").casefold()
            if uma_st in {"proposed", "resolved"} or m.get("acceptingOrders") is False:
                continue
            m = {k: v for k, v in m.items() if k not in {"bestBid", "bestAsk"}}
        if not qtext or is_non_90m_market(qtext) or _CORNER_CARD_RE.search(qtext):
            continue
        m_vol = _as_float(m.get("volumeNum") or m.get("volume")) or 0.0
        m_liq = _as_float(m.get("liquidityNum") or m.get("liquidity")) or 0.0
        if m_vol < min_volume_usd * 0.25 and m_liq < min_liquidity_usd * 0.25 and vol < min_volume_usd:
            continue

        is_1h = bool(_FIRST_HALF_RE.search(qtext))
        is_2h = bool(_SECOND_HALF_RE.search(qtext))
        ou_match = _OU_RE.search(qtext)

        if ou_match and _is_team_total(qtext, ou_match):
            continue  # takım golü pazarı: maç toplamı yerine yazılmaz
        if ou_match and not is_2h:
            line_str = f"{float(ou_match.group(1)):g}"
            parsed = _parse_binary_quote(m, books_by_token, eff_spread, ("over", "under"))
            if parsed is not None:
                p_over, p_under, sp = parsed[:3]
                if not is_1h and line_str == "2.5":
                    ou25 = [2.5, [round(1.0 / p_over, 4), round(1.0 / p_under, 4)]]
                    ou25_spread = round(sp, 4)
                    ou25_books.add((str(m.get("conditionId") or ""), *parsed))
                elif not is_1h and line_str in {"1.5", "3.5", "4.5"}:
                    direct_markets[f"Over/Under {line_str}"] = {"OVER|Over": round(p_over, 4), "UNDER|Under": round(p_under, 4)}
                elif is_1h and line_str in {"0.5", "1.5", "2.5"}:
                    direct_markets[f"First Half Over/Under {line_str}"] = {"OVER|Over": round(p_over, 4), "UNDER|Under": round(p_under, 4)}
            continue

        if _BTTS_RE.search(qtext):
            parsed = _parse_binary_quote(m, books_by_token, eff_spread)
            if parsed is not None:
                p_yes, p_no = parsed[0], parsed[1]
                if is_1h:
                    direct_markets["Both Teams to Score in First Half"] = {"YES|Yes": round(p_yes, 4), "NO|No": round(p_no, 4)}
                elif is_2h:
                    direct_markets["Both Teams to Score in Second Half"] = {"YES|Yes": round(p_yes, 4), "NO|No": round(p_no, 4)}
                else:
                    direct_markets["Both Teams to Score"] = {"YES|Yes": round(p_yes, 4), "NO|No": round(p_no, 4)}
            continue

        label_src = gtitle or qtext
        if is_2h:
            continue
        parsed = _parse_binary_quote(m, books_by_token, eff_spread)
        if parsed is None:
            continue
        p_yes, _, sp, bd, ad, tok = parsed
        target = ht_probs if is_1h else x12_probs
        if _DRAW_RE.search(label_src):
            slot = "DRAW"
        else:
            slot = _side_for_label(label_src, home, away)
            if slot is None:
                continue
        slot_key = (is_1h, slot)
        condition = str(m.get("conditionId") or "")
        signature = (condition, *parsed)
        if slot_key in seen_slots:
            if (condition or tok) and seen_slots[slot_key] == signature:
                continue  # Same market repeated in the base and extra lists.
            if not is_1h:
                return None
            ht_conflict = True
            continue
        seen_slots[slot_key] = signature
        target[slot] = p_yes
        if not is_1h:
            x12_spreads.append(sp)
            x12_depth_bid += bd
            x12_depth_ask += ad
            tot_d = bd + ad
            imb = round((bd - ad) / tot_d, 3) if tot_d > 0 else 0.0
            x12_side_imbalance[slot] = {"bid_usd": bd, "ask_usd": ad, "imbalance": imb}
            if tok:
                x12_tokens[slot] = tok
            if m.get("conditionId"):
                cid = str(m["conditionId"])
                x12_cids.append(cid)
                if tok:
                    x12_contracts[slot] = {"condition_id": cid, "yes_token": tok}

    s_x12 = sum(x12_probs.values())
    complete_x12 = set(x12_probs) == {"HOME", "DRAW", "AWAY"} and 0.95 <= s_x12 <= 1.05
    if not complete_x12 and (is_live or not allow_totals_only or not ou25):
        return None
    if is_live:
        # Gamma API bitmiş maçı geç kapattığı için kesinleşmiş (>= %97) tahtaları ele
        if sum(1 for p in x12_probs.values() if 0.03 < p < 0.97) < 2:
            return None

    if not ht_conflict and {"HOME", "DRAW", "AWAY"} == set(ht_probs):
        s_ht = ht_probs["HOME"] + ht_probs["DRAW"] + ht_probs["AWAY"]
        if 0.95 <= s_ht <= 1.05:
            direct_markets["Half-Time Result"] = {
                f"HOME|{home}": round(ht_probs["HOME"] / s_ht, 4),
                "DRAW|Draw": round(ht_probs["DRAW"] / s_ht, 4),
                f"AWAY|{away}": round(ht_probs["AWAY"] / s_ht, 4),
            }

    slug = str(event.get("slug") or "").strip()
    rec: dict[str, Any] = {
        "source": SOURCE_LABEL,
        "league": league or None,
        "home": home,
        "away": away,
        "kickoff_utc": ko.isoformat(timespec="seconds"),
        "x12": [round(s_x12 / x12_probs[k], 4) for k in ("HOME", "DRAW", "AWAY")] if complete_x12 else None,
        "x12_spread": round(max(x12_spreads), 4) if x12_spreads else None,
        "ou": ou25,
        "fetched_utc": now.isoformat(timespec="seconds"),
        "polymarket_meta": {
            "event_slug": slug or None,
            "url": f"https://polymarket.com/event/{slug}" if slug else None,
            "volume_usd": round(vol, 2),
            "volume_24h_usd": round(_as_float(event.get("volume24hr")) or 0.0, 2),
            "liquidity_usd": round(liq, 2),
            "bid_depth_usd": round(x12_depth_bid, 2),
            "ask_depth_usd": round(x12_depth_ask, 2),
            "side_depth": x12_side_imbalance,
            "is_live": is_live,
            "elapsed_min": round(elapsed_min, 1) if is_live else None,
            "score": event.get("score"),
            "period": event.get("period"),
            "tokens": x12_tokens,
            "condition_ids": x12_cids,
            "yes_contracts": x12_contracts,
        },
    }
    if ou25_spread is not None:
        rec["ou_spread"] = ou25_spread
        if len(ou25_books) == 1:
            (_, _, _, _, bid_depth, ask_depth, _), = ou25_books
            rec["polymarket_meta"]["ou25_depth"] = {"bid_usd": bid_depth, "ask_usd": ask_depth}
    if direct_markets:
        rec["markets"] = direct_markets
    return rec


def merge_sub_events(events: Sequence[Mapping[str, Any]]) -> dict[str, dict[str, Any]]:
    """Alt etkinlikleri (``-more-markets``, ``-halftime-result``) ana maça ekler, ayrı maç sayılmasını engeller."""
    by_base: dict[str, dict[str, Any]] = {}
    extras: list[tuple[str, Mapping[str, Any]]] = []
    for ev in events:
        slug = str(ev.get("slug") or "")
        if not slug or slug.endswith(_SKIP_SUFFIXES):
            continue
        suffix = next((sfx for sfx in _MERGE_SUFFIXES if slug.endswith(sfx)), None)
        if suffix:
            extras.append((slug[: -len(suffix)], ev))
        else:
            by_base[slug] = dict(ev)
    for base_slug, extra_ev in extras:
        parent = by_base.get(base_slug)
        if parent is not None:
            parent["markets"] = list(parent.get("markets") or []) + list(extra_ev.get("markets") or [])
    return by_base


def fetch_polymarket_references(
    *,
    window_hours: float = 7 * 24.0,
    max_spread: float = MAX_SPREAD,
    min_volume_usd: float = MIN_VOLUME_USD,
    min_liquidity_usd: float = MIN_LIQUIDITY_USD,
    include_history: bool = False,
    include_oi: bool = False,
    include_live: bool = False,
    include_whales: bool = False,
    allow_totals_only: bool = False,
    max_history_events: int = 25,
    time_budget_s: float = 45.0,
    session: requests.Session | None = None,
    now: dt.datetime | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Aktif tüm futbol liglerinden sayfalı olarak likit 90 dk Polymarket referanslarını çeker."""
    sess = session or _build_session()
    ref_now = now or dt.datetime.now(dt.timezone.utc)
    deadline = time.monotonic() + max(5.0, float(time_budget_s))
    meta_log: dict[str, Any] = {"tags_checked": 0, "pages_fetched": 0, "events_raw": 0, "references": 0, "errors": []}

    tags = fetch_sports_tags(sess, deadline=deadline - 12.0)
    # Maç etkinliğinin endDate'i başlama saatidir; pencere filtresi uzun vadeli ve eski etkinlikleri sayfalamadan eler.
    date_window = {
        "end_date_min": (ref_now - dt.timedelta(hours=3)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "end_date_max": (ref_now + dt.timedelta(hours=window_hours + 1)).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    events_by_id: dict[str, dict[str, Any]] = {}
    for tag in tags:
        if time.monotonic() >= deadline - 10.0:
            break
        meta_log["tags_checked"] += 1
        max_pages = MAX_PAGES_SOCCER if tag in {SOCCER_TAG_ID, "soccer"} else 2
        for page in range(max_pages):
            if time.monotonic() >= deadline - 10.0:
                break
            batch = _request_json(
                sess, "GET", f"{GAMMA_API}/events",
                params={"active": "true", "closed": "false", **tag_params(tag), **date_window,
                        "limit": 100, "offset": page * 100},
                timeout=(6.0, 12.0), retries=1, deadline=deadline - 10.0,
            )
            meta_log["pages_fetched"] += 1
            if not isinstance(batch, list) or not batch:
                break
            for ev in batch:
                if isinstance(ev, Mapping) and ev.get("id") is not None:
                    events_by_id[str(ev["id"])] = dict(ev)
            if len(batch) < 100:
                break

    events = list(events_by_id.values())
    meta_log["events_raw"] = len(events)
    by_base_slug = merge_sub_events(events)

    candidate_events: list[dict[str, Any]] = []
    token_ids: list[str] = []
    horizon = ref_now + dt.timedelta(hours=window_hours)
    for ev in by_base_slug.values():
        if _eligible_teams(ev) is None:
            continue
        ko = _event_kickoff(ev)
        if ko is None:
            continue
        elapsed_min = (ref_now - ko).total_seconds() / 60.0
        in_live = include_live and (0.0 <= elapsed_min <= 125.0) and _live_event_open(ev)
        if not in_live and not (ref_now < ko <= horizon):
            continue
        candidate_events.append(ev)
        for m in ev.get("markets") or []:
            if isinstance(m, Mapping) and not m.get("closed"):
                token_ids.extend(str(t) for t in _as_list(m.get("clobTokenIds")))

    books = _fetch_clob_books(sess, token_ids, deadline=deadline - 5.0)
    refs: list[dict[str, Any]] = []
    for ev in candidate_events:
        rec = parse_event_to_reference(
            ev, books, now=ref_now, window_hours=window_hours,
            max_spread=max_spread, min_volume_usd=min_volume_usd, min_liquidity_usd=min_liquidity_usd,
            include_live=include_live, allow_totals_only=allow_totals_only,
        )
        if rec is not None:
            refs.append(rec)

    if (include_history or include_oi or include_whales) and refs:
        refs.sort(
            key=lambda r: (bool((r.get("polymarket_meta") or {}).get("is_live")), float((r.get("polymarket_meta") or {}).get("volume_usd") or 0.0)),
            reverse=True,
        )
        for rec in [r for r in refs if r.get("x12")][:max_history_events]:
            if time.monotonic() >= deadline:
                break
            pm = rec["polymarket_meta"]
            rec_live = bool(pm.get("is_live"))
            if include_history:
                steam: dict[str, dict[str, float]] = {}
                for side, tok in (pm.get("tokens") or {}).items():
                    if time.monotonic() >= deadline:
                        break
                    deltas = fetch_price_history_deltas(sess, str(tok), now=ref_now, deadline=deadline, live=rec_live)
                    if deltas:
                        steam[side] = deltas
                if steam:
                    pm["steam"] = steam
            if include_oi and pm.get("condition_ids"):
                oi = fetch_open_interest(sess, pm["condition_ids"], deadline=deadline)
                if oi is not None:
                    pm["open_interest_usd"] = oi
            if include_whales:
                sides = {}
                for side, contract in (pm.get("yes_contracts") or {}).items():
                    if time.monotonic() >= deadline:
                        break
                    wh = fetch_whale_trades(sess, contract["condition_id"], contract["yes_token"],
                                            lookback_minutes=20.0 if rec_live else 60.0,
                                            now=ref_now, deadline=deadline)
                    if wh.get("count", 0) > 0:
                        sides[side] = wh
                if sides:
                    pm["side_whales"] = sides

    meta_log["references"] = len(refs)
    return refs, meta_log


def _akilli_para(ref: Mapping[str, Any]) -> dict[str, Any] | None:
    from quantfoot.markets.akilli_para import sinyal

    try:
        return sinyal(ref)
    except (TypeError, ValueError):
        return None


def _bucket_15m(ts: dt.datetime) -> str:
    minute = (ts.minute // 15) * 15
    return ts.replace(minute=minute, second=0, microsecond=0).isoformat(timespec="minutes")


def append_shadow_snapshot(
    refs: Sequence[Mapping[str, Any]],
    *,
    ledger_root: Path,
    now: dt.datetime | None = None,
) -> Path | None:
    """Polymarket gölge kalibrasyon kaydını 15 dk tekilleştirmeli olarak polymarket_golge.jsonl'a ekler."""
    if not refs:
        return None
    ref_now = now or dt.datetime.now(dt.timezone.utc)
    month_dir = Path(ledger_root) / ref_now.strftime("%Y-%m")
    month_dir.mkdir(parents=True, exist_ok=True)
    out_path = month_dir / "polymarket_golge.jsonl"
    bucket = _bucket_15m(ref_now)

    existing_keys: set[tuple[str, str, str, str]] = set()
    if out_path.exists():
        try:
            for line in out_path.read_text(encoding="utf-8").splitlines()[-500:]:
                if not line.strip():
                    continue
                prev = json.loads(line)
                existing_keys.add((
                    str(prev.get("bucket_15m") or ""),
                    str(prev.get("kickoff_utc") or ""),
                    str(prev.get("home") or ""),
                    str(prev.get("away") or ""),
                ))
        except (OSError, ValueError):
            pass

    new_lines: list[str] = []
    for r in refs:
        key = (bucket, str(r.get("kickoff_utc") or ""), str(r.get("home") or ""), str(r.get("away") or ""))
        if key in existing_keys:
            continue
        existing_keys.add(key)
        x12 = r.get("x12") or []
        probs = [round(1.0 / float(o), 4) for o in x12] if len(x12) == 3 else None
        meta = r.get("polymarket_meta") or {}
        row = {
            "kayit_utc": ref_now.isoformat(timespec="seconds"),
            "bucket_15m": bucket,
            "kickoff_utc": r.get("kickoff_utc"),
            "league": r.get("league"),
            "home": r.get("home"),
            "away": r.get("away"),
            "x12": x12,
            "x12_p": probs,
            "x12_spread": r.get("x12_spread"),
            "ou": r.get("ou"),
            "markets": sorted((r.get("markets") or {}).keys()),
            "volume_usd": meta.get("volume_usd"),
            "liquidity_usd": meta.get("liquidity_usd"),
            "open_interest_usd": meta.get("open_interest_usd"),
            "steam": meta.get("steam"),
            "url": meta.get("url"),
            # Akıllı para özellikleri (likidite ağırlığı, derinlik, momentum). Keskin fiyat ve iç modelle sapma
            # değerlendirmede (evaluation.akilli_para_olcum) aynı maçın kayıtlarıyla birleştirilerek hesaplanır.
            "akilli_para": _akilli_para(r),
        }
        new_lines.append(json.dumps(row, ensure_ascii=False))
    if new_lines:
        with out_path.open("a", encoding="utf-8") as fd:
            fd.write("\n".join(new_lines) + "\n")
    return out_path
