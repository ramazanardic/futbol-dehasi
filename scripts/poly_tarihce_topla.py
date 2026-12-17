#!/usr/bin/env python3
"""Polymarket ve Kalshi'nin kapanmış futbol maç piyasalarından maç önü fiyat geçmişi toplar (salt okunur).

Yalnız herkese açık, anahtarsız uç noktalar okunur; hesap, cüzdan ya da işlem yoktur.

  * Polymarket Gamma ``/events?closed=true`` ile kapanmış maç etkinlikleri, CLOB ``/prices-history`` ile
    her YES jetonunun başlama saatinden önceki fiyatları alınır.
  * Kalshi ``/markets?status=settled`` ile futbol maç serilerinin sonuçlanmış piyasaları, ``candlesticks`` ile
    saatlik fiyatlar alınır.

Çıktı satır başına bir maç (gzip JSONL). Fiyatlar başlama saatine göre dakika ofsetiyle tutulur; değerlendirme
(``scripts/poly_tarihce_degerlendir.py``) yalnız başlamadan önceki noktaları kullanır, sonuç sütunu ayrıdır.

    python scripts/poly_tarihce_topla.py --baslangic 2025-01-01 --cikti data/poly_radar/tarihce/polymarket.jsonl.gz
    python scripts/poly_tarihce_topla.py --canli-dok /tmp/aktif.json.gz   # açık etkinliklerin ham dökümü
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import gzip
import json
import re
import sys
import time
from pathlib import Path
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.fixture_time import fixture_time  # noqa: E402
from quantfoot.data.polymarket import (  # noqa: E402
    CLOB_API,
    GAMMA_API,
    _as_float,
    _as_list,
    _build_session,
    _eligible_teams,
    _is_team_total,
    _request_json,
    fetch_sports_tags,
    is_non_90m_market,
)

OFFSETS_MIN = (-1440, -360, -180, -60, -30, -15, -5)
_OU_RE = re.compile(r"\b(?:o/u|over/under|total goals?)\s*(\d+(?:\.\d+)?)\b", re.I)
_HALF_RE = re.compile(r"\b(?:1st|2nd|first|second)\s+half\b|\b(?:1h|2h|half[- ]?time)\b", re.I)
_BTTS_RE = re.compile(r"\b(?:both teams to score|btts)\b", re.I)
_DRAW_RE = re.compile(r"\bdraw\b", re.I)
_WIN_RE = re.compile(r"^will\s+(.+?)\s+win(?:\s+on\s+\d{4}-\d{2}-\d{2})?\??$", re.I)


def _kickoff(event: Mapping[str, Any]) -> dt.datetime | None:
    vals = [event.get("gameStartTime")] + [m.get("gameStartTime") for m in event.get("markets") or []
                                           if isinstance(m, Mapping)]
    got = {fixture_time(v) for v in vals if v not in (None, "")}
    got.discard(None)
    return next(iter(got)) if len(got) == 1 else None


def _resolved(market: Mapping[str, Any], idx: int) -> float | None:
    prices = [_as_float(p) for p in _as_list(market.get("outcomePrices"))]
    if len(prices) != 2 or None in prices:
        return None
    a, b = prices
    if {round(a, 3), round(b, 3)} == {0.0, 1.0}:
        return prices[idx]
    if abs(a - 0.5) < 1e-6 and abs(b - 0.5) < 1e-6:
        return 0.5  # iptal / yarım iade
    return None


def classify_event(event: Mapping[str, Any]) -> dict[str, Any] | None:
    """Kapanmış etkinlikten 1X2, Ü/A 2,5 ve KG YES jetonlarını ve sonucunu çıkarır."""
    teams = _eligible_teams(event)
    ko = _kickoff(event)
    if teams is None or ko is None:
        return None
    home, away = teams
    out: dict[str, Any] = {"slug": event.get("slug"), "home": home, "away": away,
                           "kickoff_utc": ko.isoformat(timespec="seconds"),
                           "league": event.get("seriesSlug") or event.get("league"),
                           "volume_usd": _as_float(event.get("volume")), "tokens": {}, "sonuc": {}}
    for m in event.get("markets") or []:
        if not isinstance(m, Mapping):
            continue
        q = str(m.get("question") or "").strip()
        if not q or is_non_90m_market(q) or _HALF_RE.search(q):
            continue
        outcomes = [str(o).strip().casefold() for o in _as_list(m.get("outcomes"))]
        toks = [str(t) for t in _as_list(m.get("clobTokenIds"))]
        if len(outcomes) != 2 or len(toks) != 2:
            continue
        key = None
        idx = None
        ou = _OU_RE.search(q)
        if ou and not _is_team_total(q, ou) and f"{float(ou.group(1)):g}" == "2.5" and "over" in outcomes:
            key, idx = "O25", outcomes.index("over")
        elif _BTTS_RE.search(q) and "yes" in outcomes:
            key, idx = "BTTS", outcomes.index("yes")
        elif "yes" in outcomes:
            idx = outcomes.index("yes")
            if _DRAW_RE.search(q) and "end in a draw" in q.casefold():
                key = "D"
            else:
                w = _WIN_RE.match(q)
                if w:
                    name = w.group(1).strip()
                    if name.casefold() == home.casefold():
                        key = "H"
                    elif name.casefold() == away.casefold():
                        key = "A"
        if key is None or key in out["tokens"]:
            continue
        out["tokens"][key] = toks[idx]
        r = _resolved(m, idx)
        if r is not None:
            out["sonuc"][key] = r
        out.setdefault("market_volume", {})[key] = _as_float(m.get("volumeNum") or m.get("volume"))
    return out if out["tokens"] else None


def price_points(session, token: str, ko: dt.datetime) -> dict[str, float]:
    end = int(ko.timestamp())
    start = end - 26 * 3600
    data = _request_json(session, "GET", f"{CLOB_API}/prices-history",
                         params={"market": token, "startTs": start, "endTs": end, "fidelity": 5},
                         timeout=(6.0, 15.0), retries=3)
    hist = data.get("history") if isinstance(data, Mapping) else None
    pts = sorted((float(p["t"]), float(p["p"])) for p in hist or []
                 if isinstance(p, Mapping) and _as_float(p.get("t")) is not None and _as_float(p.get("p")) is not None)
    pts = [(t, p) for t, p in pts if t <= end]
    out: dict[str, float] = {}
    for off in OFFSETS_MIN:
        target = end + off * 60
        prior = [pt for pt in pts if pt[0] <= target]
        if prior and target - prior[-1][0] <= max(1800, abs(off) * 60 * 0.25):
            out[str(off)] = round(prior[-1][1], 4)
            out[f"{off}_yas_dk"] = round((target - prior[-1][0]) / 60.0, 1)
    return out


def collect_polymarket(start: dt.date, end: dt.date, workers: int = 8) -> list[dict[str, Any]]:
    sess = _build_session(pool_size=workers + 4)
    events: dict[str, dict[str, Any]] = {}
    day = start
    while day < end:
        nxt = min(day + dt.timedelta(days=3), end)
        for offset in range(0, 3000, 100):
            batch = _request_json(sess, "GET", f"{GAMMA_API}/events", params={
                "closed": "true", "tag_slug": "soccer", "limit": 100, "offset": offset,
                "end_date_min": f"{day.isoformat()}T00:00:00Z", "end_date_max": f"{nxt.isoformat()}T00:00:00Z",
            }, timeout=(6.0, 20.0), retries=3)
            if not isinstance(batch, list) or not batch:
                break
            for ev in batch:
                if isinstance(ev, Mapping) and ev.get("id") is not None:
                    events[str(ev["id"])] = dict(ev)
            if len(batch) < 100:
                break
        print(f"  {day} → {len(events)} etkinlik", flush=True)
        day = nxt

    # "- More Markets" etkinliklerini ana maçla birleştir
    base: dict[str, dict[str, Any]] = {}
    extra: list[tuple[str, dict[str, Any]]] = []
    for ev in events.values():
        slug = str(ev.get("slug") or "")
        if slug.endswith("-more-markets"):
            extra.append((slug[: -len("-more-markets")], ev))
        elif slug:
            base[slug] = ev
    for b, ev in extra:
        if b in base:
            base[b]["markets"] = list(base[b].get("markets") or []) + list(ev.get("markets") or [])

    rows = [r for r in (classify_event(ev) for ev in base.values()) if r]
    print(f"Polymarket: {len(base)} maç etkinliği, {len(rows)} sınıflandı", flush=True)

    def work(row: dict[str, Any]) -> dict[str, Any]:
        ko = dt.datetime.fromisoformat(row["kickoff_utc"])
        row["fiyat"] = {k: price_points(sess, tok, ko) for k, tok in row["tokens"].items()}
        return row

    done: list[dict[str, Any]] = []
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for i, r in enumerate(ex.map(work, rows), 1):
            done.append(r)
            if i % 250 == 0:
                print(f"  fiyat {i}/{len(rows)}", flush=True)
    return done


KALSHI = "https://api.elections.kalshi.com/trade-api/v2"


def collect_kalshi(start: dt.date, end: dt.date) -> list[dict[str, Any]]:
    """Kalshi futbol maç (GAME) serilerinin sonuçlanmış piyasaları ve saatlik mum fiyatları."""
    sess = _build_session()
    series = _request_json(sess, "GET", f"{KALSHI}/series", params={"category": "Sports"}, timeout=(6, 30), retries=2)
    tickers = [s.get("ticker") for s in (series or {}).get("series", []) if isinstance(s, Mapping)]
    game = [t for t in tickers if t and re.search(r"GAME$", t) and re.search(
        r"EPL|UCL|UEL|UECL|MLS|LALIGA|BUNDES|LIGUE|SERIEA|SOCCER|EREDIV|LIGAMX|BRASIL|SUPERLIG|FACUP|EFL|SPL|"
        r"PRIMEIRA|ARG|SAUDI|JLEAGUE|KLEAGUE|CONCACAF|LIBERT|WC|EURO|NATIONS|FRIENDLY", t, re.I)]
    print(f"Kalshi futbol maç serileri: {game}", flush=True)
    rows: list[dict[str, Any]] = []
    for s in game:
        cursor = None
        for _ in range(60):
            params = {"series_ticker": s, "status": "settled", "limit": 1000,
                      "min_close_ts": int(dt.datetime.combine(start, dt.time(), dt.timezone.utc).timestamp())}
            if cursor:
                params["cursor"] = cursor
            data = _request_json(sess, "GET", f"{KALSHI}/markets", params=params, timeout=(6, 30), retries=3)
            if not isinstance(data, Mapping):
                break
            for m in data.get("markets") or []:
                rows.append({"series": s, **{k: m.get(k) for k in (
                    "ticker", "event_ticker", "title", "subtitle", "yes_sub_title", "result", "close_time",
                    "expected_expiration_time", "occurrence_datetime", "volume", "open_time", "rules_primary")}})
            cursor = data.get("cursor")
            if not cursor:
                break
        print(f"  {s}: toplam {len(rows)} piyasa", flush=True)

    def candles(row: dict[str, Any]) -> dict[str, Any]:
        ref = fixture_time(row.get("occurrence_datetime")) or fixture_time(row.get("expected_expiration_time"))
        if ref is None:
            return row
        row["ref_utc"] = ref.isoformat(timespec="seconds")
        endt = int(ref.timestamp())
        data = _request_json(sess, "GET", f"{KALSHI}/series/{row['series']}/markets/{row['ticker']}/candlesticks",
                             params={"start_ts": endt - 30 * 3600, "end_ts": endt + 4 * 3600, "period_interval": 60},
                             timeout=(6, 20), retries=3)
        cs = (data or {}).get("candlesticks") if isinstance(data, Mapping) else None
        row["mum"] = [{"t": c.get("end_period_ts"), "bid": (c.get("yes_bid") or {}).get("close_dollars") or (c.get("yes_bid") or {}).get("close"),
                       "ask": (c.get("yes_ask") or {}).get("close_dollars") or (c.get("yes_ask") or {}).get("close"),
                       "p": (c.get("price") or {}).get("close_dollars") or (c.get("price") or {}).get("close"),
                       "v": c.get("volume")} for c in cs or [] if isinstance(c, Mapping)]
        return row

    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        rows = list(ex.map(candles, rows))
    return rows


def dump_active(path: Path) -> None:
    sess = _build_session()
    tags = fetch_sports_tags(sess)
    events: dict[str, Any] = {}
    for tag in tags:
        for page in range(5 if tag == "soccer" else 2):
            batch = _request_json(sess, "GET", f"{GAMMA_API}/events", params={
                "active": "true", "closed": "false", "tag_slug": tag, "limit": 100, "offset": page * 100})
            if not isinstance(batch, list) or not batch:
                break
            for ev in batch:
                if isinstance(ev, Mapping) and ev.get("id") is not None:
                    events[str(ev["id"])] = ev
            if len(batch) < 100:
                break
    tokens: list[str] = []
    for ev in events.values():
        for m in ev.get("markets") or []:
            if isinstance(m, Mapping) and not m.get("closed"):
                tokens.extend(str(t) for t in _as_list(m.get("clobTokenIds")))
    from quantfoot.data.polymarket import _fetch_clob_books
    books = _fetch_clob_books(sess, tokens)
    payload = {"fetched_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "tags": tags,
               "events": list(events.values()), "books": books}
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8") as fd:
        json.dump(payload, fd, ensure_ascii=False)
    print(f"Aktif döküm: {len(events)} etkinlik, {len(books)} defter → {path}")


def _write(rows: list[dict[str, Any]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8") as fd:
        for r in rows:
            fd.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{len(rows)} satır → {path}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--baslangic", default="2025-01-01")
    ap.add_argument("--bitis", default=dt.date.today().isoformat())
    ap.add_argument("--cikti", type=Path, default=None, help="Polymarket tarihçe çıktısı (jsonl.gz)")
    ap.add_argument("--kalshi-cikti", type=Path, default=None, help="Kalshi tarihçe çıktısı (jsonl.gz)")
    ap.add_argument("--canli-dok", type=Path, default=None, help="Açık etkinliklerin ham dökümü (json.gz)")
    ap.add_argument("--isci", type=int, default=8)
    args = ap.parse_args(argv)
    start, end = dt.date.fromisoformat(args.baslangic), dt.date.fromisoformat(args.bitis)
    t0 = time.monotonic()
    if args.canli_dok:
        dump_active(args.canli_dok)
    if args.cikti:
        _write(collect_polymarket(start, end, args.isci), args.cikti)
    if args.kalshi_cikti:
        _write(collect_kalshi(start, end), args.kalshi_cikti)
    print(f"süre {time.monotonic() - t0:.0f} sn")
    return 0


if __name__ == "__main__":
    sys.exit(main())
