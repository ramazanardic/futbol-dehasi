"""Fetch sharp global football prices on a server outside Turkey (GitHub Actions) and store them in the repo.

Runs in .github/workflows/global-odds.yml. Downstream readers:
quantfoot.data.loader / scripts/arsiv_guncelle.py (season_2627 and new_leagues CSVs).

Sources (free, no key, no quota; blocked from Turkey, hence the remote runner):
  * football-data.co.uk fixtures files — Betfair Exchange 1X2 / O/U (`BFE*`) for upcoming matches
    (fixtures.csv: main European leagues; new_league_fixtures.csv: ARG, BRA, JPN, MEX, USA ...).
    The parser still prefers Pinnacle (`PSH`/`PH`, `P>2.5`) when those columns are present, but in
    2026/27 fixture and season files they are missing or empty. `PPH`/`PPD`/`PPA` are Paddy Power,
    not Pinnacle, and are not used as the sharp anchor.
  * Smarkets and Matchbook exchange public APIs — live back/lay quotes; the bid/offer mid of a
    liquid book (spread ≤ 4 percentage points) is a low-margin estimate of the market probability.
    Besides 1X2 and O/U 2.5 they give the Asian handicap main line (``ah``; Smarkets draw no bet = AH 0) and
    goal/half markets in ``markets`` (other O/U lines, first-half totals, half-time result, BTTS, HT/FT).
  * Optional: The Odds API v4 (Pinnacle / Betfair Exchange / Matchbook / Smarkets books) when the
    ``THE_ODDS_API_KEY`` environment variable is set; skipped with zero traffic otherwise. On the free plan
    (500 credits a month) only closing prices are bought: each league minutes before its kick-offs.

Output (per run):
  data/global_odds/latest/references.json   normalised sharp reference list ({"references": [...]})
  data/global_odds/latest/fetch_log.json     counts, errors and small raw samples for debugging
  data/global_odds/latest/*.csv               raw football-data files

The core providers need only `requests` and the standard library, so the job has no fragile dependencies.
"""

from __future__ import annotations

import logging

import csv
import datetime as dt
import io
import json
import math
import re
import sys
from pathlib import Path
import tempfile
import time

import requests
from requests.adapters import HTTPAdapter

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.fixture_scope import excluded
from quantfoot.markets.selection_policy import MAX_BOOK_TOTAL, MIN_BOOK_TOTAL


def _out_of_scope_exchange_event(event: dict) -> bool:
    name = str(event.get("name") or "")
    teams = name.split(" vs ", 1)
    return excluded(event) or (len(teams) == 2 and excluded({"home": teams[0], "away": teams[1]}))

OUT = ROOT / "data" / "global_odds" / "latest"
UA = {"User-Agent": "Mozilla/5.0 (QuantFoot research; contact via repository)"}


def _build_session(pool_size: int = 16) -> requests.Session:
    sess = requests.Session()
    sess.headers.update(UA)
    adapter = HTTPAdapter(pool_connections=pool_size, pool_maxsize=pool_size)
    sess.mount("https://", adapter)
    sess.mount("http://", adapter)
    return sess


_HTTP_SESSION = _build_session()
FD_FILES = {
    "fixtures.csv": "https://www.football-data.co.uk/fixtures.csv",
    "new_league_fixtures.csv": "https://www.football-data.co.uk/new_league_fixtures.csv",
}
SEASON_DIVISIONS: tuple[str, ...] = (
    "E0", "E1", "E2", "E3", "EC", "SP1", "SP2", "D1", "D2", "I1", "I2", "F1", "F2", "T1", "N1", "P1", "B1", "SC0", "SC1",
    "SC2", "SC3", "G1",
)
FD_SEASON_URL = "https://www.football-data.co.uk/mmz4281/{season}/{div}.csv"
# Ek ligler (football-data.co.uk "new leagues": tek dosyada bütün sezonlar). Dosya kodu -> arşiv Division kodu.
FD_NEW_LEAGUE_URL = "https://www.football-data.co.uk/new/{code}.csv"
NEW_LEAGUES: dict[str, str] = {
    "ARG": "ARG", "AUT": "AUT", "BRA": "BRA", "CHN": "CHN", "DNK": "DEN", "FIN": "FIN", "IRL": "IRL", "JPN": "JAP",
    "MEX": "MEX", "NOR": "NOR", "POL": "POL", "ROU": "ROM", "RUS": "RUS", "SWZ": "SUI", "SWE": "SWE", "USA": "USA",
}
NEW_LEAGUE_SINCE = dt.date(2024, 7, 1)  # repoda yalnız arşivde eksik olabilecek son iki sezon tutulur
SMARKETS = "https://api.smarkets.com/v3"
# Smarkets market types stored as direct references for derivative selections (KG, other O/U lines, halves...).
DIRECT_TYPES = {"OVER_UNDER", "BTTS", "DOUBLE_CHANCE", "ODD_EVEN", "SCORE_RANGE", "HALF_FULL", "HALF_TIME_WINNER_3_WAY",
                "SECOND_HALF_WINNER_3_WAY", "FIRST_HALF_OVER_UNDER", "SECOND_HALF_OVER_UNDER", "BTTS_FIRST_HALF",
                "BTTS_SECOND_HALF", "BTTS_BOTH_HALVES", "HIGHEST_SCORING_HALF", "FIRST_HALF_ODD_EVEN", "WINNER_AND_BTTS",
                "WINNER_AND_OVER", "BTTS_AND_OVER", "HALF_TIME_DOUBLE_CHANCE", "FIRST_HALF_WINNER_AND_BTTS",
                "CORNERS_OVER_UNDER", "FIRST_HALF_CORNERS_OVER_UNDER"}
MAX_SPREAD = 0.04  # widest acceptable bid/offer spread (4 percentage points) for an exchange reference

DEADLINE = time.monotonic() + 11 * 60  # hard time budget for the whole run (seconds)
SEASON_HISTORY_RESERVE_S = 120.0  # time reserved in full mode for football-data season_2627 + new_leagues CSVs
_SMARKETS_RESERVE_S = 0.0


def _say(msg: str) -> None:
    print(msg, flush=True)


def _time_left() -> float:
    return DEADLINE - time.monotonic()


LOG: dict = {"started_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "errors": [], "counts": {}, "samples": {}}


def _get(url: str, **params) -> requests.Response:
    for attempt in range(4):
        if _time_left() < 5:
            raise TimeoutError("time budget exhausted")
        try:
            r = _HTTP_SESSION.get(url, params=params or None, headers=UA, timeout=(10, 20))
            if r.status_code == 429:
                retry = r.headers.get("Retry-After") or r.headers.get("x-ratelimit-reset")
                try:
                    wait = min(max(float(retry), 1.0), max(1.0, min(65.0, _time_left() - 6.0)))
                except (TypeError, ValueError):
                    wait = min(5.0 * (attempt + 1), max(1.0, _time_left() - 6.0))
                if wait > 0:
                    time.sleep(wait)
                continue
            return r
        except requests.RequestException as exc:
            if attempt == 3:
                raise
            LOG["errors"].append(f"retry {url}: {exc}")
            logging.getLogger(__name__).warning("%s", LOG["errors"][-1], exc_info=True)
            time.sleep(3)
    return r


def _f(row: dict, *names: str) -> float | None:
    for n in names:
        v = (row.get(n) or "").strip()
        try:
            x = float(v)
            if x > 1.0:
                return x
        except ValueError:
            continue
    return None


def _f_signed(row: dict, *names: str) -> float | None:
    """Parse a signed float such as an Asian Handicap line (e.g. -0.75, 0.0, +0.5)."""
    for n in names:
        v = (row.get(n) or "").strip()
        if not v:
            continue
        try:
            return float(v)
        except ValueError:
            continue
    return None


def current_season_code(today: dt.date | None = None) -> str:
    """Return European split-year football-data.co.uk season code (e.g. '2627' for Nov 2026)."""
    ref = today or dt.datetime.now(dt.timezone.utc).date()
    start_year = ref.year if ref.month >= 7 else ref.year - 1
    return f"{start_year % 100:02d}{(start_year + 1) % 100:02d}"


def _fd_kickoff(date_s: str, time_s: str) -> str | None:
    from quantfoot.data.fixture_time import football_data_kickoff

    kickoff = football_data_kickoff(date_s, time_s)
    return kickoff.isoformat() if kickoff is not None else None


def _log_pool_consensus_x12(books: dict[str, list[float]]) -> tuple[list[float], float]:
    """Pure-stdlib precision-weighted log-opinion-pool consensus (prior / sqrt(overround)) across sharp and soft books.

    Returned as fair (margin-free) odds; it is never the sharp anchor price itself.
    """
    priors = {"PS": 1.35, "P": 1.35, "BFE": 1.40, "B365": 0.85, "BV": 0.85, "Avg": 0.90}
    valid: list[tuple[list[float], float]] = []
    for key, odds in books.items():
        if len(odds) != 3 or any(o <= 1.01 for o in odds):
            continue
        inv = [1.0 / o for o in odds]
        s = sum(inv)
        ov = max(0.0, s - 1.0)
        # Power-method exponent k so sum(inv_i^k) == 1 via fast bisection
        lo, hi = 0.5, 2.0
        for _ in range(30):
            mid = 0.5 * (lo + hi)
            if sum(v ** mid for v in inv) > 1.0:
                lo = mid
            else:
                hi = mid
        k = 0.5 * (lo + hi)
        probs = [v ** k for v in inv]
        ps = sum(probs)
        probs = [p / ps for p in probs]
        prec = priors.get(key, 0.75) / math.sqrt(max(ov, 0.015))
        valid.append((probs, prec))
    if not valid:
        raise ValueError("no valid books")
    tot_w = sum(w for _, w in valid)
    log_p = [sum((w / tot_w) * math.log(max(p[i], 1e-9)) for p, w in valid) for i in range(3)]
    m = max(log_p)
    ex = [math.exp(x - m) for x in log_p]
    z = sum(ex)
    cons = [x / z for x in ex]
    max_gap = max(abs(p[i] - cons[i]) for p, _ in valid for i in range(3)) if len(valid) > 1 else 0.0
    return [round(1.0 / max(c, 1e-6), 4) for c in cons], round(max_gap, 4)


def _sane(odds: list[float]) -> bool:
    """Bozuk (ince piyasa) fiyatı ele: toplam ters oran 0,97–1,12 arasında mı. Sınırlar
    ``quantfoot.markets.nesine_deger.MARJ_ALT/MARJ_UST`` ile aynı; bu iş paketi kurmadan çalıştığı için burada yazılı
    (tests/test_fetch_global_odds.py ikisinin eşit kaldığını denetler)."""
    try:
        vals = [float(o) for o in odds]
    except (TypeError, ValueError):
        return False
    return all(math.isfinite(v) and v > 1.0 for v in vals) and 0.97 <= sum(1.0 / v for v in vals) <= 1.12


def fd_price_time(last_modified: str | None, now: dt.datetime | None = None) -> str:
    """football-data satırlarının fiyat zamanı: dosyanın Last-Modified başlığı (oranlar dosya güncellenirken
    toplanır). Önceden indirme anı yazılıyordu; cuma günü toplanmış fiyat pazar günü "taze" görünüyordu. Başlık
    yoksa ya da okunamazsa indirme anı (eski davranış)."""
    import email.utils

    now = now or dt.datetime.now(dt.timezone.utc)
    try:
        t = email.utils.parsedate_to_datetime(last_modified) if last_modified else None
    except (TypeError, ValueError):
        t = None
    if t is None or t.tzinfo is None or t > now:
        t = now
    return t.astimezone(dt.timezone.utc).isoformat(timespec="seconds")


def football_data() -> list[dict]:
    refs = []
    for name, url in FD_FILES.items():
        try:
            r = _get(url)
            r.raise_for_status()
        except Exception as exc:
            LOG["errors"].append(f"football-data {name}: {exc}")
            logging.getLogger(__name__).warning("%s", LOG["errors"][-1], exc_info=True)
            continue
        text = r.content.decode("utf-8-sig", errors="replace")
        (OUT / name).write_text(text, encoding="utf-8")
        stamp = fd_price_time((getattr(r, "headers", None) or {}).get("Last-Modified"))
        rows = list(csv.DictReader(io.StringIO(text)))
        LOG["counts"][name] = len(rows)
        LOG["samples"][name] = {"columns": list(rows[0].keys()) if rows else [], "first": rows[0] if rows else None}
        for row in rows:
            home = row.get("HomeTeam") or row.get("Home")
            away = row.get("AwayTeam") or row.get("Away")
            ko = _fd_kickoff(row.get("Date", ""), row.get("Time", ""))
            # Collect all available sharp & tier-1 books for precision-weighted consensus + dispersion.
            books_x12: dict[str, list[float]] = {}
            for prefix in ("PS", "P", "BFE", "B365", "BV", "Avg"):
                cand = [_f(row, f"{prefix}H"), _f(row, f"{prefix}D"), _f(row, f"{prefix}A")]
                if None not in cand:
                    if prefix == "P" and "PS" in books_x12:
                        continue
                    books_x12[prefix] = cand
            # Sharpest anchor required: Pinnacle (PS*/P*) or Betfair Exchange (BFE*).
            x12, source = None, None
            for prefix, label in (("PS", "Pinnacle (football-data)"), ("P", "Pinnacle (football-data)"),
                                  ("BFE", "Betfair Borsası (football-data)")):
                if prefix in books_x12 and _sane(books_x12[prefix]):
                    x12, source = books_x12[prefix], label
                    break
            if x12 is None:
                continue
            # x12 stays the sharp anchor's own price, as its source says: Nesine value and odds drift compare
            # soft books against it. The multi-book consensus (soft books included) is kept beside it, labelled.
            cons_x12, gap = (_log_pool_consensus_x12(books_x12) if len(books_x12) >= 2 else (None, None))
            ou = None
            for prefix in ("P", "BFE"):
                over, under = _f(row, f"{prefix}>2.5"), _f(row, f"{prefix}<2.5")
                if over and under and _sane([over, under]):
                    ou = [2.5, [over, under]]
                    break
            ah = None
            ah_line = _f_signed(row, "AHh", "BbAHh")
            if ah_line is not None:
                for prefix in ("PAH", "BFEAH"):
                    ah_h, ah_a = _f(row, f"{prefix}H"), _f(row, f"{prefix}A")
                    if ah_h and ah_a:
                        ah = [ah_line, [ah_h, ah_a]]
                        break
            if home and away and ko:
                rec = {
                    "source": source,
                    "league": row.get("Div") or f"{row.get('Country', '')} {row.get('League', '')}".strip(),
                    "home": home,
                    "away": away,
                    "kickoff_utc": ko,
                    "fetched_utc": stamp,
                    "x12": x12,
                    "ou": ou,
                    "ah": ah,
                }
                if len(books_x12) >= 2:
                    rec["n_books"] = len(books_x12)
                    rec["consensus_gap"] = gap
                    rec["x12_consensus"] = cons_x12
                    rec["books_x12"] = books_x12
                refs.append(rec)
    return refs


def fetch_season_history(
    season: str | None = None,
    divisions: tuple[str, ...] = SEASON_DIVISIONS,
    out_dir: Path | None = None,
) -> int:
    """Download current-season football-data.co.uk match-history CSVs (shots, corners, cards, Pinnacle close)."""
    season_code = season or current_season_code()
    dest = (out_dir or OUT) / f"season_{season_code}"
    dest.mkdir(parents=True, exist_ok=True)
    saved_files = 0
    total_rows = 0
    for div in divisions:
        if _time_left() < 15:
            LOG["errors"].append(f"season_history {season_code}: time budget reached at {div}")
            break
        url = FD_SEASON_URL.format(season=season_code, div=div)
        try:
            r = _get(url)
            if r.status_code != 200:
                LOG["errors"].append(f"season_history {season_code}/{div}: HTTP {r.status_code}")
                continue
        except Exception as exc:
            LOG["errors"].append(f"season_history {season_code}/{div}: {exc}")
            logging.getLogger(__name__).warning("%s", LOG["errors"][-1], exc_info=True)
            continue
        text = r.content.decode("utf-8-sig", errors="replace")
        first_line = text.splitlines()[0] if text.splitlines() else ""
        if "Date" not in first_line or "HomeTeam" not in first_line:
            LOG["errors"].append(f"season_history {season_code}/{div}: unexpected header")
            continue
        (dest / f"{div}.csv").write_text(text, encoding="utf-8")
        rows = max(0, len(text.splitlines()) - 1)
        saved_files += 1
        total_rows += rows
    LOG["counts"][f"season_{season_code}_files"] = saved_files
    LOG["counts"][f"season_{season_code}_rows"] = total_rows
    _say(f"football-data season {season_code}: {saved_files}/{len(divisions)} divisions ({total_rows} matches)")
    return saved_files


def fetch_new_league_history(
    codes: dict[str, str] | None = None,
    out_dir: Path | None = None,
    since: dt.date = NEW_LEAGUE_SINCE,
) -> int:
    """football-data.co.uk ek lig geçmişleri (ARG, BRA, JPN, USA …) -> data/global_odds/latest/new_leagues/<KOD>.csv.

    Dosyalar bütün sezonları taşır; depo şişmesin diye yalnız ``since`` sonrası oynanmış satırlar yazılır.
    """
    dest = (out_dir or OUT) / "new_leagues"
    dest.mkdir(parents=True, exist_ok=True)
    saved = rows_total = 0
    for code in (codes or NEW_LEAGUES):
        if _time_left() < 15:
            LOG["errors"].append(f"new_league_history: time budget reached at {code}")
            break
        try:
            r = _get(FD_NEW_LEAGUE_URL.format(code=code))
            if r.status_code != 200:
                LOG["errors"].append(f"new_league_history/{code}: HTTP {r.status_code}")
                continue
        except Exception as exc:
            LOG["errors"].append(f"new_league_history/{code}: {exc}")
            continue
        text = r.content.decode("utf-8-sig", errors="replace")
        lines = text.splitlines()
        if not lines or "Home" not in lines[0] or "HG" not in lines[0]:
            LOG["errors"].append(f"new_league_history/{code}: unexpected header")
            continue
        rd = csv.reader(lines)
        header = next(rd)
        try:
            di = header.index("Date")
        except ValueError:
            continue
        kept = [header]
        for row in rd:
            if len(row) <= di:
                continue
            try:
                d = dt.datetime.strptime(row[di].strip(), "%d/%m/%Y").date()
            except ValueError:
                try:
                    d = dt.datetime.strptime(row[di].strip(), "%d/%m/%y").date()
                except ValueError:
                    continue
            if d >= since:
                kept.append(row)
        buf = io.StringIO()
        csv.writer(buf, lineterminator="\n").writerows(kept)
        (dest / f"{code}.csv").write_text(buf.getvalue(), encoding="utf-8")
        saved += 1
        rows_total += len(kept) - 1
    LOG["counts"]["new_league_files"] = saved
    LOG["counts"]["new_league_rows"] = rows_total
    _say(f"football-data new leagues: {saved} files ({rows_total} matches since {since})")
    return saved


def _chunks(items: list, n: int):
    for i in range(0, len(items), n):
        yield items[i:i + n]


def smarkets(days: int = 7, max_events: int = 3000, window_hours: float | None = None,
             direct_hours: float = 36.0, reserve_s: float | None = None) -> list[dict]:
    res_s = _SMARKETS_RESERVE_S if reserve_s is None else reserve_s
    now = dt.datetime.now(dt.timezone.utc)
    horizon = now + (dt.timedelta(hours=window_hours) if window_hours else dt.timedelta(days=days))
    # Query in 6-hour windows: a single sorted query stops at ~600 events, which silently dropped every
    # match after Saturday afternoon. Each window is paginated and events are de-duplicated by id.
    events, seen_ids = [], set()
    start = now
    while start < horizon and len(events) < max_events and _time_left() > 120 + res_s:
        end = min(start + dt.timedelta(hours=6), horizon)
        url = f"{SMARKETS}/events/"
        params = {"type": "football_match", "state": "upcoming", "limit": 300, "sort": "start_datetime,id",
                  "start_datetime_min": start.strftime("%Y-%m-%dT%H:%M:%SZ"),
                  "start_datetime_max": end.strftime("%Y-%m-%dT%H:%M:%SZ")}
        seen_pages: set[str] = set()
        for _ in range(6):  # pagination within the window (bounded)
            r = _get(url, **params) if params else _get(url)
            if r.status_code != 200:
                LOG["errors"].append(f"smarkets events HTTP {r.status_code}: {r.text[:200]}")
                break
            js = r.json()
            for e in js.get("events", []):
                if e["id"] not in seen_ids and not _out_of_scope_exchange_event(e):
                    seen_ids.add(e["id"])
                    events.append(e)
            nxt = (js.get("pagination") or {}).get("next_page")
            if not nxt or nxt in seen_pages:
                break
            seen_pages.add(nxt)
            url, params = f"{SMARKETS}/events/{nxt}", None
        start = end
    _say(f"smarkets events (6 h windows): {len(events)}")
    LOG["counts"]["smarkets_events"] = len(events)
    if events:
        LOG["samples"]["smarkets_event"] = events[0]
    events = events[:max_events]
    _say(f"smarkets events: {len(events)}")
    by_event = {str(e["id"]): e for e in events}

    markets = []
    for ids in _chunks(list(by_event), 50):
        if _time_left() < 60 + res_s:
            LOG["errors"].append("smarkets: time budget reached while fetching markets")
            break
        r = _get(f"{SMARKETS}/events/{','.join(ids)}/markets/")
        if r.status_code == 200:
            markets += r.json().get("markets", [])
        else:
            LOG["errors"].append(f"smarkets markets HTTP {r.status_code}")
    LOG["counts"]["smarkets_markets"] = len(markets)
    if markets:
        LOG["samples"]["smarkets_market"] = markets[0]

    names: dict[str, int] = {}
    for m in markets:
        key = f"{(m.get('market_type') or {}).get('name')} | {m.get('name')}"
        names[key] = names.get(key, 0) + 1
    LOG["samples"]["smarkets_market_names"] = dict(sorted(names.items(), key=lambda kv: -kv[1])[:60])

    def _kind(m: dict) -> str | None:
        # Full-time markets only: half-time markets share the same market_type, so match on the name.
        name = (m.get("name") or "").strip().lower()
        mtype = str((m.get("market_type") or {}).get("name", "")).upper()
        if mtype == "WINNER_3_WAY" and name in ("full-time result", "full time result", "match odds"):
            return "1x2"
        if name in ("over/under 2.5", "over/under 2.5 goals", "total goals over/under 2.5") and "half" not in name:
            return "ou25"
        if mtype == "WINNER_DNB" and _soon(m):
            return "dnb"  # draw no bet is the Asian handicap 0 line
        if mtype in DIRECT_TYPES and _soon(m):
            return "direct"
        return None

    direct_until = now + dt.timedelta(hours=direct_hours)

    def _soon(m: dict) -> bool:
        # derivative markets only for matches within direct_hours (time budget); the light run refreshes them pre-kick-off
        ev = by_event.get(str(m.get("event_id")))
        try:
            return dt.datetime.fromisoformat(ev["start_datetime"].replace("Z", "+00:00")) <= direct_until
        except (TypeError, KeyError, ValueError):
            return False

    wanted = {str(m["id"]): (m, _kind(m)) for m in markets if _kind(m)}
    contracts, quotes = [], {}
    _say(f"smarkets markets: {len(markets)}, wanted: {len(wanted)}")
    # 1X2 and O/U 2.5 first, so a time-budget cut only ever loses the optional direct derivative markets.
    def _order(k: str) -> tuple:
        m, kind = wanted[k]
        ev = by_event.get(str(m.get("event_id"))) or {}
        return (kind in ("direct", "dnb"), ev.get("start_datetime") or "")

    # 100-market chunks halve HTTP requests against Smarkets' 60 req/min rate limit;
    # query /quotes/ first so chunks with zero two-sided bids/offers skip /contracts/.
    for ids in _chunks(sorted(wanted, key=_order), 100):
        if _time_left() < 30 + res_s:
            LOG["errors"].append("smarkets: time budget reached while fetching quotes")
            break
        rq = _get(f"{SMARKETS}/markets/{','.join(ids)}/quotes/")
        if rq.status_code != 200:
            continue
        chunk_quotes = rq.json()
        has_two_sided = any(
            isinstance(q, dict) and q.get("bids") and q.get("offers")
            for q in chunk_quotes.values()
        )
        if not has_two_sided:
            continue
        quotes.update(chunk_quotes)
        rc = _get(f"{SMARKETS}/markets/{','.join(ids)}/contracts/")
        if rc.status_code == 200:
            contracts += rc.json().get("contracts", [])
    LOG["counts"]["smarkets_contracts"] = len(contracts)
    if contracts:
        LOG["samples"]["smarkets_contract"] = contracts[0]
    if quotes:
        k = next(iter(quotes))
        LOG["samples"]["smarkets_quote"] = {k: quotes[k]}

    def _mid_and_spread(cid: str) -> tuple[float, float] | None:
        """Bid/offer mid probability and spread (both in probability units, prices are basis points)."""
        q = quotes.get(str(cid)) or {}
        bids = [b["price"] for b in q.get("bids", []) if b.get("price")]
        offers = [o["price"] for o in q.get("offers", []) if o.get("price")]
        if bids and offers:
            hi_bid, lo_offer = max(bids) / 10000.0, min(offers) / 10000.0
            return (hi_bid + lo_offer) / 2, lo_offer - hi_bid
        return None

    per_market: dict[str, dict[str, float]] = {}
    labelled: dict[str, dict[str, float]] = {}  # direct markets: "CONTRACT_TYPE|contract name" -> mid
    spreads: dict[str, float] = {}
    n_contracts: dict[str, int] = {}
    for c in contracts:
        mkt = str(c["market_id"])
        n_contracts[mkt] = n_contracts.get(mkt, 0) + 1
        ms = _mid_and_spread(c["id"])
        if ms is None:
            continue
        ctype = str((c.get("contract_type") or {}).get("name", "") or c.get("name", "")).upper()
        per_market.setdefault(mkt, {})[ctype] = ms[0]
        labelled.setdefault(mkt, {})[f"{ctype}|{c.get('name', '')}"] = ms[0]
        spreads[mkt] = max(spreads.get(mkt, 0.0), ms[1])
    # Liquidity guard: a thin exchange book has a wide bid/offer spread and its mid is not a price.
    illiquid = {mid for mid, sp in spreads.items() if sp > MAX_SPREAD}
    LOG["counts"]["smarkets_markets_illiquid"] = len(illiquid)

    refs: dict[str, dict] = {}
    for mid_id, probs in per_market.items():
        if mid_id in illiquid:
            continue
        m, kind = wanted[mid_id]
        ev = by_event.get(str(m["event_id"]))
        if not ev:
            continue
        name = ev.get("name", "")
        if " vs " not in name:
            continue
        home, away = name.split(" vs ", 1)
        rec = refs.setdefault(str(ev["id"]), {"source": "Smarkets (borsa)", "league": ev.get("parent_id"), "home": home.strip(),
                                              "away": away.strip(), "kickoff_utc": ev.get("start_datetime"), "x12": None, "ou": None,
                                              "fetched_utc": now.isoformat(timespec="seconds")})
        if kind == "1x2" and {"HOME", "DRAW", "AWAY"} <= set(probs):
            p = [probs["HOME"], probs["DRAW"], probs["AWAY"]]
            s = sum(p)
            if not MIN_BOOK_TOTAL <= s <= MAX_BOOK_TOTAL:
                continue
            rec["x12"] = [round(s / x, 4) for x in p]  # margin-free odds from the exchange mid
            rec["x12_spread"] = round(spreads[mid_id], 4)
        if kind == "ou25" and {"OVER", "UNDER"} <= set(probs):
            p = [probs["OVER"], probs["UNDER"]]
            s = sum(p)
            if not MIN_BOOK_TOTAL <= s <= MAX_BOOK_TOTAL:
                continue
            rec["ou"] = [2.5, [round(s / x, 4) for x in p]]
            rec["ou_spread"] = round(spreads[mid_id], 4)
        if kind == "dnb" and {"HOME", "AWAY"} == set(probs) and n_contracts.get(mid_id) == 2:
            p = [probs["HOME"], probs["AWAY"]]
            s = sum(p)
            if MIN_BOOK_TOTAL <= s <= MAX_BOOK_TOTAL:
                rec["ah"] = [0.0, [round(s / x, 4) for x in p]]  # margin-free AH 0 (draw no bet) odds
                rec["ah_spread"] = round(spreads[mid_id], 4)
        if kind == "direct" and len(labelled.get(mid_id, {})) == n_contracts.get(mid_id):  # every outcome quoted
            lab = labelled[mid_id]
            s = sum(lab.values())
            if 0.9 < s < 1.1:  # exchange mids of a complete book sum to ~1
                rec.setdefault("markets", {})[m.get("name", "")] = {k: round(v / s, 4) for k, v in lab.items()}
    out = [r for r in refs.values() if r["x12"]]
    LOG["counts"]["smarkets_references"] = len(out)
    LOG["counts"]["smarkets_references_ah"] = sum(1 for r in out if r.get("ah"))
    return out


MATCHBOOK = "https://api.matchbook.com/edge/rest/events"
# Matchbook half markets stored as direct references, named like Smarkets so nesine_uyari.direct_fair reads them.
_MB_HALF_RESULT = {"half-time result", "half time result"}
_MB_FT_TOTAL = {"total", "total goals"}
_MB_HT_TOTAL = {"1st half total", "first half total", "1st half total goals"}


def _mb_mid(runner: dict) -> tuple[float, float] | None:
    """Back/lay mid probability and spread of one Matchbook runner.

    A back price is the odds a backer gets and a lay price the odds a layer gives, so in a normal book the lay odds
    are the higher of the two: the implied probabilities are lay = lower bound, back = upper bound. The older code took
    them the other way round and rejected every two-sided runner, so Matchbook never produced a reference.
    """
    backs = [p["decimal-odds"] for p in runner.get("prices", []) if p.get("side") == "back" and p.get("decimal-odds")]
    lays = [p["decimal-odds"] for p in runner.get("prices", []) if p.get("side") == "lay" and p.get("decimal-odds")]
    if not backs or not lays:
        return None
    try:
        lo, hi = sorted((1 / float(min(lays)), 1 / float(max(backs))))
    except (TypeError, ValueError, ZeroDivisionError):
        return None
    return ((lo + hi) / 2, hi - lo) if 0 < lo <= hi < 1 else None


def _mb_side(name: str, home: str, away: str) -> str | None:
    low = name.strip().casefold()
    if low in ("draw", "x", "the draw"):
        return "DRAW"
    h, a = home.casefold(), away.casefold()
    hit_h, hit_a = low.startswith(h), low.startswith(a)
    if hit_h and hit_a:  # one name is a prefix of the other ("Real" / "Real Sociedad"): take the longer
        return "HOME" if len(h) >= len(a) else "AWAY"
    return "HOME" if hit_h else "AWAY" if hit_a else None


_MB_LINE = re.compile(r"([+-]?)(\d+(?:\.\d+)?)(?:/[+-]?(\d+(?:\.\d+)?))?\s*$")


def _mb_parse_line(raw) -> float | None:
    """A handicap as Matchbook writes it: a number, or a split Asian line such as "-0.0/0.5" (= -0.25)."""
    if isinstance(raw, (int, float)) and not isinstance(raw, bool):
        return float(raw)
    found = _MB_LINE.search(str(raw or "").strip())
    if not found:
        return None
    sign, first, second = found.groups()
    value = float(first) if second is None else (float(first) + float(second)) / 2
    return -value if sign == "-" else value


def _mb_line(runner: dict, market: dict) -> float | None:
    """Handicap line of a runner: its own field, else the line at the end of its name, else the market's."""
    for raw in (runner.get("handicap"), runner.get("name"), market.get("handicap")):
        line = _mb_parse_line(raw)
        if line is not None:
            return line
    return None


def _mb_ou(runners: list[dict], mids: list[tuple[float, float]]) -> tuple[float, float] | None:
    over = next((mid[0] for x, mid in zip(runners, mids) if "over" in x["name"].lower()), None)
    under = next((mid[0] for x, mid in zip(runners, mids) if "under" in x["name"].lower()), None)
    return (over, under) if over and under else None


def matchbook_record(ev: dict, now: dt.datetime, names: dict[str, int] | None = None) -> dict | None:
    """One Matchbook event as a margin-free reference: 1X2, O/U 2.5, Asian handicap and half/goal direct markets."""
    home, away = (x.strip() for x in ev["name"].split(" vs ", 1))
    rec = {"source": "Matchbook (borsa)", "home": home, "away": away, "kickoff_utc": ev["start"], "x12": None, "ou": None,
           "fetched_utc": now.isoformat(timespec="seconds")}
    direct: dict[str, dict[str, float]] = {}
    ah_cands: list[tuple[float, float, list[float], float]] = []
    for m in ev.get("markets", []):
        mtype = str(m.get("market-type") or "").strip().lower()
        mname = str(m.get("name") or "").strip().lower()
        if names is not None:
            key = f"{m.get('market-type')} | {m.get('name')}"
            names[key] = names.get(key, 0) + 1
        runners = [x for x in m.get("runners", []) if not x.get("withdrawn")]
        mids = [_mb_mid(x) for x in runners]
        if not runners or any(x is None for x in mids) or max(x[1] for x in mids) > MAX_SPREAD:
            continue  # incomplete or illiquid book
        total = sum(x[0] for x in mids)
        if not MIN_BOOK_TOTAL <= total <= MAX_BOOK_TOTAL:
            continue
        spread = round(max(x[1] for x in mids), 4)
        sides = [_mb_side(x.get("name") or "", home, away) for x in runners]
        if mtype == "one_x_two" and len(runners) == 3 and sorted(map(str, sides)) == ["AWAY", "DRAW", "HOME"]:
            by = dict(zip(sides, (mid[0] for mid in mids)))
            rec["x12"] = [round(total / by[k], 4) for k in ("HOME", "DRAW", "AWAY")]
            rec["x12_spread"] = spread
        elif mtype == "total" and len(runners) == 2 and (mname in _MB_FT_TOTAL or mname in _MB_HT_TOTAL):
            line, ou = _mb_line({}, m), _mb_ou(runners, mids)
            if ou is None or line is None or abs(line % 1.0 - 0.5) > 1e-9:
                continue
            if mname in _MB_FT_TOTAL and abs(line - 2.5) < 1e-9:
                # Full-time match total only: "1st Half Total" and team totals share market-type "total".
                rec["ou"] = [2.5, [round(total / ou[0], 4), round(total / ou[1], 4)]]
                rec["ou_spread"] = spread
            label = f"Over/under {line:g}" if mname in _MB_FT_TOTAL else f"First half over/under {line:g}"
            direct[label] = {"OVER|Over": round(ou[0] / total, 4), "UNDER|Under": round(ou[1] / total, 4)}
        elif mname in _MB_HALF_RESULT and len(runners) == 3 and sorted(map(str, sides)) == ["AWAY", "DRAW", "HOME"]:
            direct["Half-time result"] = {f"{s}|{x['name']}": round(mid[0] / total, 4) for s, x, mid in zip(sides, runners, mids)}
        elif mtype == "both_to_score" and len(runners) == 2:
            yn = {x["name"].strip().casefold(): mid[0] for x, mid in zip(runners, mids)}
            if {"yes", "no"} <= set(yn):
                direct["Both teams to score"] = {"YES|Yes": round(yn["yes"] / total, 4), "NO|No": round(yn["no"] / total, 4)}
        elif mtype == "half_time_full_time" and len(runners) == 9:
            lab = {}
            for x, mid in zip(runners, mids):
                parts = [p.strip() for p in (x.get("name") or "").split("/")]
                halves = [_mb_side(p, home, away) for p in parts] if len(parts) == 2 else []
                if len(halves) == 2 and None not in halves:
                    lab[f"{halves[0]}_{halves[1]}|{x['name']}"] = round(mid[0] / total, 4)
            if len({k.split("|", 1)[0] for k in lab}) == 9:
                direct["Half-time/full-time"] = lab
        elif mtype == "handicap" and len(runners) == 2 and sorted(map(str, sides)) == ["AWAY", "HOME"]:
            by = {s: (x, mid) for s, x, mid in zip(sides, runners, mids)}
            line_h, line_a = _mb_line(by["HOME"][0], m), _mb_line(by["AWAY"][0], {})
            if line_h is None or (line_a is not None and abs(line_h + line_a) > 1e-9):
                continue  # the two runners must quote the same line from opposite sides
            odds = [round(total / by["HOME"][1][0], 4), round(total / by["AWAY"][1][0], 4)]
            ah_cands.append((abs(odds[0] - odds[1]), line_h, odds, spread))
    if ah_cands:  # the main line is the one closest to even money
        _, line, odds, spread = min(ah_cands, key=lambda c: (c[0], abs(c[1])))
        rec["ah"] = [line, odds]
        rec["ah_spread"] = spread
    if direct:
        rec["markets"] = direct
    return rec


def matchbook(window_hours: float = 7 * 24.0) -> list[dict]:
    """Matchbook exchange (public price feed, no account): margin-free prices from back/lay mids."""
    now = dt.datetime.now(dt.timezone.utc)
    horizon = now + dt.timedelta(hours=window_hours)
    events, offset = [], 0
    while offset < 1000 and _time_left() > 60:
        r = _get(MATCHBOOK, **{"sport-ids": 15, "per-page": 100, "offset": offset, "include-prices": "true", "price-depth": 1,
                               "exchange-type": "back-lay", "odds-type": "DECIMAL", "states": "open"})
        if r.status_code != 200:
            LOG["errors"].append(f"matchbook HTTP {r.status_code}")
            break
        js = r.json()
        batch = js.get("events", [])
        events += [event for event in batch if not _out_of_scope_exchange_event(event)]
        offset += len(batch)
        if not batch or offset >= js.get("total", 0):
            break
    LOG["counts"]["matchbook_events"] = len(events)
    if events and events[0].get("markets"):
        LOG["samples"]["matchbook_market"] = events[0]["markets"][0]
    names: dict[str, int] = {}
    out = []
    for ev in events:
        try:
            ko = dt.datetime.fromisoformat(ev["start"].replace("Z", "+00:00"))
        except (KeyError, ValueError):
            continue
        if not now < ko <= horizon or ev.get("in-running-flag") is True or " vs " not in ev.get("name", ""):
            continue
        if "matchbook_handicap_market" not in LOG["samples"]:
            sample = next((m for m in ev.get("markets", []) if m.get("market-type") == "handicap"), None)
            if sample:
                LOG["samples"]["matchbook_handicap_market"] = sample
        rec = matchbook_record(ev, now, names)
        if rec and rec["x12"]:
            out.append(rec)
    LOG["samples"]["matchbook_market_names"] = dict(sorted(names.items(), key=lambda kv: -kv[1])[:30])
    LOG["counts"]["matchbook_references"] = len(out)
    LOG["counts"]["matchbook_references_ah"] = sum(1 for r in out if r.get("ah"))
    return out


def polymarket(window_hours: float = 7 * 24.0, *, include_history: bool = False, include_oi: bool = False) -> list[dict]:
    """Polymarket exchange (Gamma + CLOB + Data API, no account): liquid 90m 1X2, O/U 2.5 and direct markets."""
    src = str(ROOT / "src")
    if src not in sys.path:
        sys.path.insert(0, src)
    from quantfoot.data.polymarket import fetch_polymarket_references

    budget = max(10.0, min(45.0, _time_left() - 20.0))
    refs, meta = fetch_polymarket_references(
        window_hours=window_hours,
        max_spread=MAX_SPREAD,
        include_history=include_history,
        include_oi=include_oi,
        time_budget_s=budget,
        session=_HTTP_SESSION,
    )
    LOG["counts"]["polymarket_events"] = meta.get("events_raw", 0)
    LOG["counts"]["polymarket_references"] = len(refs)
    for err in meta.get("errors", [])[:10]:
        LOG["errors"].append(f"polymarket {err}")
    # Gölge kayıt (polymarket_golge.jsonl) Aralık 2026'da durduruldu: Polymarket fiyatının motora katkısı ölçülmedi,
    # tek okuyan ölçümde (gec_fiyat_olcum.py) yön sinyalinin CLV'si eksi çıktı. Geçmiş satırlar defterde kalır.
    return refs


def the_odds_api() -> list[dict]:
    """Optional keyed provider: sharp closing prices for kick-offs in the next minutes, bought on the free plan's
    pace (sharp_sources.fetch_the_odds_api_closing). Returns [] without any request when THE_ODDS_API_KEY is unset."""
    import os

    # The quota readings (and the reset moment learnt from them) ride along in fetch_log.json from run to run.
    try:
        quota_state = json.loads((OUT / "fetch_log.json").read_text(encoding="utf-8")).get("the_odds_api_quota")
    except (OSError, ValueError, AttributeError):
        quota_state = None
    quota_state = dict(quota_state) if isinstance(quota_state, dict) else {}
    if quota_state:
        LOG["the_odds_api_quota"] = quota_state
    if not os.environ.get("THE_ODDS_API_KEY", "").strip():
        return []
    src = str(ROOT / "src")
    if src not in sys.path:
        sys.path.insert(0, src)
    from quantfoot.data.sharp_sources import fetch_the_odds_api_closing

    usage: dict = {}
    try:
        previous = _snapshot().get("references", [])
    except (OSError, ValueError):
        previous = []
    # The loop in oran-tazele keeps its runner for hours: the free league listings are read from here, not re-asked.
    cache = Path(os.environ.get("ODDS_API_CACHE_DIR") or Path(tempfile.gettempdir()) / "the_odds_api")
    try:
        cache.mkdir(parents=True, exist_ok=True)
    except OSError:
        cache = None
    refs = [{k: v for k, v in r.items() if k != "kickoff"}
            for r in fetch_the_odds_api_closing(previous=previous if isinstance(previous, list) else [],
                                                cache_dir=cache, usage=usage, quota_state=quota_state)]
    LOG["counts"]["the_odds_api_references"] = len(refs)
    LOG["the_odds_api"] = usage
    if quota_state:
        LOG["the_odds_api_quota"] = quota_state
    return refs


def _dumps(value) -> str:
    """references.json: one fixture per line, so a price refresh changes only the refreshed fixtures' lines in git
    (indented output changed ~13,000 lines per commit). Other files keep the indented form."""
    refs = value.get("references") if isinstance(value, dict) else None
    if not isinstance(refs, list):
        return json.dumps(value, ensure_ascii=False, indent=1, default=str)
    head = json.dumps({k: v for k, v in value.items() if k != "references"}, ensure_ascii=False, default=str)
    rows = ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":"), default=str) for r in refs)
    return (head[:-1] + (", " if head != "{}" else "") + '"references": [\n' + rows + "\n]}\n")


def _atomic_json(path: Path, value) -> None:
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, encoding="utf-8", newline="\n", delete=False) as fd:
        tmp = Path(fd.name)
        try:
            fd.write(_dumps(value))
            fd.flush()
        except Exception:
            tmp.unlink(missing_ok=True)
            raise
    try:
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def _timestamp(value) -> dt.datetime | None:
    try:
        stamp = dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return stamp if stamp.tzinfo is not None else None
    except ValueError:
        return None


def _usable_fresh(refs: list[dict], now: dt.datetime) -> int:
    """Count timestamped main odds on upcoming fixtures, not just returned rows."""
    from quantfoot.data.sharp_sources import checked_reference

    count = 0
    for ref in refs:
        try:
            if checked_reference(ref, now) is None:
                continue
            stamp = _timestamp(ref.get("fetched_utc"))
            kickoff = _timestamp(ref.get("kickoff_utc"))
            odds = list(map(float, ref["x12"]))
            count += (len(odds) == 3 and all(math.isfinite(o) and o > 1 for o in odds)
                      and kickoff is not None and kickoff > now and stamp is not None
                      and dt.timedelta(0) <= now - stamp <= dt.timedelta(hours=3))
        except (KeyError, ValueError, TypeError):
            continue
    return count


def _write(refs: list[dict], full_utc: str | None = None, *, fresh: list[dict] | None = None,
           full_refresh: bool = False) -> bool:
    """Publish atomically only if at least one usable quote was refreshed."""
    now = dt.datetime.now(dt.timezone.utc)
    accepted = _usable_fresh(refs if fresh is None else fresh, now)
    LOG["counts"].update(references_total=len(refs), usable_refreshed=accepted)
    LOG["finished_utc"] = now.isoformat(timespec="seconds")
    if accepted:
        _atomic_json(OUT / "references.json", {"generated_utc": LOG["finished_utc"],
                     "full_utc": (full_utc or LOG["finished_utc"]) if fresh is None or full_refresh else full_utc,
                     "references": refs})
        LOG["refresh_status"] = "published"
    else:
        LOG["refresh_status"] = "no_usable_quotes_snapshot_preserved"
        warning = "no fresh timestamped prices; previous odds snapshot unchanged"
        LOG["errors"].append(warning)
        _say(warning)
    _atomic_json(OUT / "fetch_log.json", LOG)
    _say(json.dumps(LOG["counts"]) + f" errors: {len(LOG['errors'])}")
    return bool(accepted)


def _key(r: dict) -> tuple:
    return (r.get("source"), r.get("home"), r.get("away"), r.get("kickoff_utc"))


def _merge_prices(rows: list[dict], incoming: list[dict], now: dt.datetime, *,
                  add_after: dt.datetime | None = None, add_missing: bool = True) -> list[dict]:
    """Keep the newest usable price per book/fixture; never extend a quote's recorded lifetime."""
    merged = {_key(row): row for row in rows}
    cutoff = dt.datetime.min.replace(tzinfo=dt.timezone.utc)
    for ref in incoming:
        if not _usable_fresh([ref], now):
            continue
        key = _key(ref)
        stamp = _timestamp(ref.get("fetched_utc"))
        old = merged.get(key)
        if old is None:
            if add_missing and (add_after is None or stamp >= add_after):
                merged[key] = ref
        elif not _usable_fresh([old], now) or stamp > (_timestamp(old.get("fetched_utc")) or cutoff):
            merged[key] = ref
    return list(merged.values())


def _snapshot() -> dict:
    path = OUT / "references.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def reconcile_refresh(backup: Path, *, now: dt.datetime | None = None) -> None:
    """Replay a completed collection over the current branch without another provider request."""
    now = now or dt.datetime.now(dt.timezone.utc)
    saved = json.loads((backup / "references.json").read_text(encoding="utf-8"))
    log = json.loads((backup / "fetch_log.json").read_text(encoding="utf-8"))
    current = _snapshot()
    started = _timestamp(log.get("started_utc"))
    if started is None:
        raise ValueError("Collection start time is missing; refusing to replay the snapshot")
    epoch = dt.datetime.min.replace(tzinfo=dt.timezone.utc)

    def field_newest(field: str):
        return max((saved.get(field), current.get(field)), key=lambda v: _timestamp(v) or epoch)

    # For a full refresh use the newly collected fixture set, but carry rows collected in parallel.
    # If main has an even newer full refresh, never restore rows it intentionally dropped.
    current_full = _timestamp(current.get("full_utc")) or epoch
    if current_full > (_timestamp(saved.get("full_utc")) or epoch):
        rows = _merge_prices(current["references"], saved["references"], now, add_after=current_full)
    else:
        rows = _merge_prices(saved["references"], current.get("references", []), now, add_after=started)
    _atomic_json(OUT / "references.json", {"generated_utc": field_newest("generated_utc"),
                                          "full_utc": field_newest("full_utc"), "references": rows})
    path = OUT / "fetch_log.json"
    latest_log = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    if (_timestamp(latest_log.get("finished_utc")) or epoch) > (_timestamp(log.get("finished_utc")) or epoch):
        log = latest_log
    _atomic_json(path, log)


def light(window_hours: float) -> bool:
    """Pre-kick-off refresh: re-fetch Smarkets (all stored markets) only for matches starting within the window
    and merge them into the last full snapshot, so line-up news is priced in without a full 5-minute run."""
    prev = _snapshot()
    old, full_utc = prev.get("references", []), prev.get("full_utc", prev.get("generated_utc"))
    LOG["mode"] = f"light ({window_hours:g} h)"
    try:
        fresh = smarkets(window_hours=window_hours)
    except Exception as exc:
        LOG["errors"].append(f"light smarkets: {type(exc).__name__}: {exc}")
        logging.getLogger(__name__).warning("%s", LOG["errors"][-1], exc_info=True)
        fresh = []
    try:
        fresh += matchbook(window_hours=window_hours)
    except Exception as exc:
        LOG["errors"].append(f"light matchbook: {type(exc).__name__}: {exc}")
        logging.getLogger(__name__).warning("%s", LOG["errors"][-1], exc_info=True)
    try:
        fresh += polymarket(window_hours=window_hours, include_history=True)
    except Exception as exc:
        LOG["errors"].append(f"light polymarket: {type(exc).__name__}: {exc}")
        logging.getLogger(__name__).warning("%s", LOG["errors"][-1], exc_info=True)
    try:
        fresh += the_odds_api()
    except Exception as exc:
        LOG["errors"].append(f"light the_odds_api: {type(exc).__name__}: {exc}")
        logging.getLogger(__name__).warning("%s", LOG["errors"][-1], exc_info=True)
    now = dt.datetime.now(dt.timezone.utc)
    if not fresh and old and not _in_window(old, now, window_hours):
        # Gece penceresinde maç yoksa yenilenecek fiyat da yoktur: hata değil, dosyalar olduğu gibi kalır.
        LOG["refresh_status"] = "no_fixtures_in_window"
        _say(f"no fixtures within {window_hours:g} h; previous odds snapshot unchanged")
        return True
    merged = _merge_prices(old, fresh, now)
    return _write(merged, full_utc=full_utc, fresh=fresh)


def _in_window(refs: list[dict], now: dt.datetime, window_hours: float) -> bool:
    end = now + dt.timedelta(hours=window_hours)
    return any(now < kickoff <= end for r in refs if (kickoff := _timestamp(r.get("kickoff_utc"))) is not None)


def _preserve_degraded_prices(refs: list[dict], degraded: set[str], now: dt.datetime) -> list[dict]:
    """Carry only still-usable quotes of degraded providers, never re-dating them."""
    if not degraded:
        return refs
    try:
        snapshot = json.loads((OUT / "references.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return refs
    old = snapshot.get("references") if isinstance(snapshot, dict) else None
    if not isinstance(old, list):
        return refs
    keys = {_key(r) for r in refs if _usable_fresh([r], now)}
    carry = []
    for row in old:
        if (isinstance(row, dict) and row.get("source") in degraded
                and _usable_fresh([row], now) and _key(row) not in keys):
            keys.add(_key(row))
            carry.append(row)
    LOG["counts"]["usable_carried"] = len(carry)
    if not carry:
        return refs
    carry_keys = {_key(r) for r in carry}
    return [r for r in refs if _key(r) not in carry_keys] + carry


USAGE = "kullanım: fetch_global_odds.py [--light SAAT | --season-history [SEZON] | --only-season SEZON | --reconcile-refresh KLASÖR]"


def main() -> int:
    args = sys.argv[1:]
    if args in (["-h"], ["--help"]):
        print(USAGE)
        return 0
    if args:
        flag, *values = args
        if ((flag == "--season-history" and len(values) > 1)
                or (flag in ("--light", "--only-season", "--reconcile-refresh") and len(values) != 1)
                or flag not in ("--light", "--season-history", "--only-season", "--reconcile-refresh")):
            sys.exit(USAGE)  # bilinmeyen seçenek tam çekime dönüşüp latest/ dosyasının üstüne yazmasın
    OUT.mkdir(parents=True, exist_ok=True)
    if args and args[0] == "--light":
        return 0 if light(float(args[1])) else 1
    if args and args[0] == "--reconcile-refresh":
        reconcile_refresh(Path(args[1]))
        return 0
    if args and args[0] == "--only-season":
        season = str(args[1]).strip()
        if not (len(season) == 4 and season.isdigit()):
            sys.exit(USAGE)
        return 0 if fetch_season_history(season=season) > 0 else 1
    if args and args[0] == "--season-history":
        fetch_season_history(season=args[1] if len(args) == 2 else None)
        fetch_new_league_history()
        return 0
    refs: list[dict] = []
    # Pinnacle (football-data) first: small, fast, most reliable. Saved before the exchange fetch.
    degraded: set[str] = set()
    providers = ((football_data, {"Pinnacle (football-data)", "Betfair Borsası (football-data)"}),
                 (matchbook, {"Matchbook (borsa)"}), (polymarket, {"Polymarket (borsa)"}),
                 (the_odds_api, set()), (smarkets, {"Smarkets (borsa)"}))
    global _SMARKETS_RESERVE_S
    for fn, sources in providers:  # Smarkets last: it is the one trimmed by the time budget
        errors_before = len(LOG["errors"])
        _say(f"--- {fn.__name__} (time left {_time_left():.0f}s)")
        prev_reserve = _SMARKETS_RESERVE_S
        if fn is smarkets:
            _SMARKETS_RESERVE_S = SEASON_HISTORY_RESERVE_S
        try:
            refs += fn()
        except Exception as exc:  # keep the other source if one fails
            LOG["errors"].append(f"{fn.__name__}: {type(exc).__name__}: {exc}")
            logging.getLogger(__name__).warning("%s", LOG["errors"][-1], exc_info=True)
            _say(f"{fn.__name__} failed: {type(exc).__name__}: {exc}")
        finally:
            _SMARKETS_RESERVE_S = prev_reserve
        if len(LOG["errors"]) > errors_before:
            degraded.update(sources)
    # Give the live providers the first use of the time budget; publish only the
    # completed collection, then update optional historical inputs separately.
    now = dt.datetime.now(dt.timezone.utc)
    from quantfoot.data.sharp_sources import ODDS_API_SOURCE_LABELS

    # Closing prices bought from The Odds API are never re-bought by a full run: carry them while still usable.
    merged = _preserve_degraded_prices(refs, degraded | ODDS_API_SOURCE_LABELS, now)
    merged = _merge_prices(merged, _snapshot().get("references", []), now, add_missing=False)
    if not _write(merged, fresh=refs, full_refresh=True):
        return 1
    _say(f"--- fetch_season_history (time left {_time_left():.0f}s)")
    try:
        fetch_season_history()
        fetch_new_league_history()
    except Exception as exc:
        LOG["errors"].append(f"fetch_season_history: {type(exc).__name__}: {exc}")
        logging.getLogger(__name__).warning("%s", LOG["errors"][-1], exc_info=True)
        _say(f"fetch_season_history failed: {type(exc).__name__}: {exc}")
    _atomic_json(OUT / "fetch_log.json", LOG)
    return 0


if __name__ == "__main__":
    sys.exit(main())
