"""Unified sharp odds aggregation: The Odds API v4, football-data fixtures, and freshness merging.

All external connectors are strictly optional and activate only when their API key environment
variable is configured (e.g. ``THE_ODDS_API_KEY``). Every parser emits the unified sharp reference
schema consumed by the QuantFoot Pro forecasting engine.
"""

from __future__ import annotations

from quantfoot.data.fixture_scope import excluded
from quantfoot.data.fixture_time import football_data_kickoff
import csv
import datetime as dt
import json
import os
from pathlib import Path
import time
from typing import Any, Iterable, Mapping

import requests

from quantfoot.markets.selection_policy import MAX_SHARP_AGE_H

THE_ODDS_API_BASE = "https://api.the-odds-api.com/v4"

#: Sharp-first bookmaker priority inside The Odds API v4.
_ODDS_API_SHARP_ORDER: tuple[tuple[str, str, int], ...] = (
    ("pinnacle", "Pinnacle (TheOddsAPI)", 0),
    ("betfair_ex_eu", "Betfair (TheOddsAPI)", 1),
    ("betfair_ex_uk", "Betfair (TheOddsAPI)", 1),
    ("matchbook", "Matchbook (TheOddsAPI)", 1),
    ("smarkets", "Smarkets (TheOddsAPI)", 1),
    ("marathonbet", "OddsAPI (Marathonbet)", 3),
    ("betonlineag", "OddsAPI (BetOnline)", 3),
)

#: Popular soccer sport keys served by The Odds API v4.
DEFAULT_ODDS_API_SPORTS: tuple[str, ...] = (
    "soccer_epl",
    "soccer_efl_champ",
    "soccer_spain_la_liga",
    "soccer_germany_bundesliga",
    "soccer_italy_serie_a",
    "soccer_france_ligue_one",
    "soccer_turkey_super_league",
    "soccer_netherlands_eredivisie",
    "soccer_portugal_primeira_liga",
    "soccer_belgium_first_div",
    "soccer_uefa_champs_league",
    "soccer_uefa_europa_league",
    "soccer_uefa_europa_conference_league",
)

_PRIORITY_SPORTS = frozenset({
    "soccer_turkey_super_league",
    "soccer_epl",
    "soccer_spain_la_liga",
    "soccer_italy_serie_a",
    "soccer_germany_bundesliga",
    "soccer_france_ligue_one",
    "soccer_uefa_champs_league",
    "soccer_uefa_europa_league",
    "soccer_uefa_europa_conference_league",
    "soccer_netherlands_eredivisie",
    "soccer_portugal_primeira_liga",
})


def _book_meta(book_key: str) -> tuple[str, int] | None:
    low = str(book_key or "").lower()
    for key, label, rank in _ODDS_API_SHARP_ORDER:
        if low == key:
            return label, rank
    return None


#: Source labels of rows built from The Odds API; full refreshes carry them over instead of re-buying them.
ODDS_API_SOURCE_LABELS = frozenset(label for _, label, _ in _ODDS_API_SHARP_ORDER)
_ODDS_API_SOURCE_LABELS = frozenset(label.casefold() for label in ODDS_API_SOURCE_LABELS)


def _clean_2way_odds(o1: float | None, o2: float | None, max_vig: float = 0.14) -> list[float] | None:
    if o1 is None or o2 is None:
        return None
    if o1 <= 1.01 or o2 <= 1.01:
        return None
    vig = (1.0 / o1) + (1.0 / o2) - 1.0
    if not (-0.02 <= vig <= max_vig):
        return None
    return [round(float(o1), 4), round(float(o2), 4)]


def quote_time(raw: Any) -> dt.datetime | None:
    """Strict aware quote timestamp; never assume UTC for an unstamped local time."""
    if not isinstance(raw, str):
        return None
    try:
        parsed = dt.datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed.astimezone(dt.timezone.utc) if parsed.utcoffset() is not None else None


def _book_quote_time(receipt: str, book_update: Any, market_update: Any = None) -> str | None:
    received = quote_time(receipt)
    update = quote_time(market_update if market_update is not None else book_update)
    # A market's own revision is preferred to the entire bookmaker's revision.
    # Both timestamps must be legitimate at the instant this response was observed.
    if received is None or update is None or update > received:
        return None
    if received - update > dt.timedelta(hours=MAX_SHARP_AGE_H):
        return None
    return update.isoformat()



def best_bookmaker_prices(ev: Mapping[str, Any], *, fetched_utc: str) -> dict[str, Any] | None:
    """Highest bookmaker price per outcome (1X2 and Over/Under 2.5) beside Pinnacle's own price.

    Exchanges are left out (their back price carries a commission). Each book's market must be stamped no later
    than the receipt and no older than ``MAX_SHARP_AGE_H``, as for the sharp references. Returns None without a
    Pinnacle 1X2 price. Used only by the global price ledger; it never changes a probability.
    """
    home, away = str(ev.get("home_team") or ""), str(ev.get("away_team") or "")
    best_x12: list[tuple[float, str] | None] = [None, None, None]
    best_ou: list[tuple[float, str] | None] = [None, None]
    pin_x12 = pin_ou = None
    for bk in ev.get("bookmakers") or []:
        key = str(bk.get("key") or "").lower()
        if not key or key in _EXCHANGE_KEYS:
            continue
        for mkt in bk.get("markets") or []:
            raw = mkt["last_update"] if "last_update" in mkt else bk.get("last_update")
            if _book_quote_time(fetched_utc, raw) is None:
                continue
            outcomes = mkt.get("outcomes") or []
            mkey = str(mkt.get("key") or "").lower()
            if mkey == "h2h":
                mp = {str(o.get("name")): o.get("price") for o in outcomes}
                try:
                    o3 = [float(mp[home]), float(mp["Draw"]), float(mp[away])]
                except (KeyError, TypeError, ValueError):
                    continue
                if min(o3) <= 1.01 or not -0.02 <= sum(1 / x for x in o3) - 1 <= 0.14:
                    continue
                if key == "pinnacle":
                    pin_x12 = o3
                for i, o in enumerate(o3):
                    if best_x12[i] is None or o > best_x12[i][0]:
                        best_x12[i] = (o, key)
            elif mkey == "totals":
                sides = {}
                for o in outcomes:
                    try:
                        if abs(float(o.get("point")) - 2.5) < 1e-6:
                            sides[str(o.get("name") or "").lower()] = float(o.get("price"))
                    except (TypeError, ValueError):
                        continue
                pair = _clean_2way_odds(sides.get("over"), sides.get("under"))
                if pair is None:
                    continue
                if key == "pinnacle":
                    pin_ou = pair
                for i, o in enumerate(pair):
                    if best_ou[i] is None or o > best_ou[i][0]:
                        best_ou[i] = (o, key)
    if pin_x12 is None:
        return None
    out: dict[str, Any] = {"pinnacle_x12": [round(x, 4) for x in pin_x12],
                           "x12": [round(b[0], 4) for b in best_x12], "x12_buro": [b[1] for b in best_x12],
                           "fetched_utc": fetched_utc}
    if pin_ou is not None and all(best_ou):
        out.update({"pinnacle_ou25": pin_ou, "ou25": [round(b[0], 4) for b in best_ou],
                    "ou25_buro": [b[1] for b in best_ou]})
    return out


def parse_the_odds_api_events(
    events: Iterable[dict[str, Any]],
    *,
    fetched_utc: str | None = None,
) -> list[dict[str, Any]]:
    """Normalize The Odds API v4 soccer event payloads into ``nesine_global`` reference dicts.

    Extracts sharp 1X2 (``h2h``), Over/Under (``totals`` across 1.5/2.5/3.5/4.5), and
    Asian Handicap (``spreads``, home-team point line) from the highest-priority sharp book
    (Pinnacle > Betfair Exchange / Matchbook / Smarkets).
    """
    ts = fetched_utc or dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    refs: list[dict[str, Any]] = []

    for ev in events:
        if not isinstance(ev, dict) or excluded(ev):
            continue
        home = str(ev.get("home_team") or "").strip()
        away = str(ev.get("away_team") or "").strip()
        ko_raw = ev.get("commence_time")
        league = str(ev.get("sport_title") or ev.get("sport_key") or "").strip()
        if not (home and away and ko_raw):
            continue
        try:
            ko = dt.datetime.fromisoformat(str(ko_raw).replace("Z", "+00:00"))
        except ValueError:
            continue

        x12_cands = []
        ou_by_line: dict[float, list[tuple]] = {}
        ah_cands = []

        for bk in ev.get("bookmakers") or []:
            meta = _book_meta(str(bk.get("key") or ""))
            if meta is None:
                continue
            src_lbl, rk = meta
            last_upd = bk.get("last_update")
            for mkt in bk.get("markets") or []:
                mkey = str(mkt.get("key") or "").lower()
                outcomes = mkt.get("outcomes") or []
                raw_updated = mkt["last_update"] if "last_update" in mkt else last_upd
                at = _book_quote_time(ts, raw_updated)
                if at is None:
                    continue
                member = {"source": src_lbl, "at": at}
                if mkey == "h2h":
                    mp = {str(o.get("name")): o.get("price") for o in outcomes}
                    try:
                        o1x2 = [float(mp[home]), float(mp["Draw"]), float(mp[away])]
                    except (KeyError, TypeError, ValueError):
                        continue
                    if min(o1x2) > 1.01:
                        vig = sum(1.0 / x for x in o1x2) - 1.0
                        if -0.02 <= vig <= 0.14:
                            x12_cands.append((rk, vig, src_lbl, o1x2, raw_updated, member))
                elif mkey == "totals":
                    by_pt: dict[float, dict[str, float]] = {}
                    for o in outcomes:
                        pt = o.get("point")
                        nm = str(o.get("name") or "").lower()
                        pr = o.get("price")
                        if pt is None or pr is None or nm not in ("over", "under"):
                            continue
                        try:
                            by_pt.setdefault(float(pt), {})[nm] = float(pr)
                        except (TypeError, ValueError):
                            continue
                    for pt, sides in by_pt.items():
                        pair = _clean_2way_odds(sides.get("over"), sides.get("under"))
                        if pair and abs(pt % 1.0 - 0.5) < 1e-6:
                            vig = (1.0 / pair[0]) + (1.0 / pair[1]) - 1.0
                            ou_by_line.setdefault(pt, []).append((rk, vig, pair, member))
                elif mkey == "spreads":
                    home_pts: dict[float, float] = {}
                    away_pts: dict[float, float] = {}
                    for o in outcomes:
                        pt = o.get("point")
                        nm = str(o.get("name") or "")
                        pr = o.get("price")
                        if pt is None or pr is None:
                            continue
                        try:
                            fpt, fpr = float(pt), float(pr)
                        except (TypeError, ValueError):
                            continue
                        if nm == home:
                            home_pts[fpt] = fpr
                        elif nm == away:
                            away_pts[fpt] = fpr
                    for h_line, oh in home_pts.items():
                        oa = away_pts.get(-h_line)
                        pair = _clean_2way_odds(oh, oa)
                        if pair:
                            vig = (1.0 / pair[0]) + (1.0 / pair[1]) - 1.0
                            # Prefer balanced lines closest to even money (|oh - oa| small).
                            bal = abs(pair[0] - pair[1])
                            ah_cands.append((rk, bal, h_line, pair, member))

        if not x12_cands:
            continue
        x12_cands.sort(key=lambda x: (x[5]["at"] is None, x[0], x[1]))
        _, _, src_lbl, x12, last_upd, x12_member = x12_cands[0]

        ou_main = None
        ou_members = []
        market_members = {}
        direct_markets: dict[str, dict[str, float]] = {}
        for pt in sorted(ou_by_line):
            cands = sorted(ou_by_line[pt], key=lambda x: (x[3]["at"] is None, x[0], x[1]))
            _, _, pair, member = cands[0]
            if abs(pt - 2.5) < 1e-6:
                ou_main = [2.5, pair]
                ou_members = [member]
            from quantfoot.markets.devig import devig

            probs = devig(pair, method="power").probabilities
            market_name = f"Over/Under {pt:.1f}"
            market_members[market_name] = [member]
            direct_markets[market_name] = {
                "OVER|Over": round(float(probs[0]), 5),
                "UNDER|Under": round(float(probs[1]), 5),
            }
        if ou_main is None and ou_by_line:
            best_pt = min(ou_by_line, key=lambda x: abs(x - 2.5))
            cands = sorted(ou_by_line[best_pt], key=lambda x: (x[3]["at"] is None, x[0], x[1]))
            ou_main = [best_pt, cands[0][2]]
            ou_members = [cands[0][3]]

        ah_main = None
        ah_members = []
        if ah_cands:
            ah_cands.sort(key=lambda x: (x[4]["at"] is None, x[0], x[1]))
            ah_main = [ah_cands[0][2], ah_cands[0][3]]
            ah_members = [ah_cands[0][4]]

        refs.append(
            {
                "source": src_lbl,
                "league": league,
                "home": home,
                "away": away,
                "kickoff": ko,
                "kickoff_utc": ko.isoformat(),
                "x12": x12,
                "ou": ou_main,
                "ah": ah_main,
                "markets": direct_markets,
                "fetched_utc": ts,
                "book_updated_utc": last_upd,
                "quote_members": [x12_member],
                "ou_quote_members": ou_members,
                "ah_quote_members": ah_members,
                "market_quote_members": market_members,
                **({"en_iyi": best} if (best := best_bookmaker_prices(ev, fetched_utc=ts)) else {}),
            }
        )
    return refs


#: Odds API credits are charged per market per region; the five sharp books count as one region.
ODDS_API_MARKETS = "h2h,totals"
#: With room in the run's budget for every due league, Pinnacle's Asian handicap line (``spreads``) is added too.
ODDS_API_WIDE_MARKETS = "h2h,totals,spreads"
#: Bookmakers (not exchanges) whose highest price is recorded beside Pinnacle for the global price ledger
#: (``global_secim``). Up to ten bookmakers cost the same single region credit, so these add no credit.
#: They never enter a sharp reference: none of them is in ``_ODDS_API_SHARP_ORDER``.
_ODDS_API_SOFT_BOOKS = "williamhill,onexbet,betsson,sport888,nordicbet"
_ODDS_API_BOOKMAKERS = "pinnacle,betfair_ex_eu,betfair_ex_uk,matchbook,smarkets," + _ODDS_API_SOFT_BOOKS
#: Exchange prices carry a commission and are left out of the highest bookmaker price.
_EXCHANGE_KEYS = frozenset({"betfair_ex_eu", "betfair_ex_uk", "betfair_ex_au", "matchbook", "smarkets"})
#: Runs per day assumed by ``odds_api_run_budget`` (the horizon fetcher below). The scheduled jobs buy closing
#: prices with ``fetch_the_odds_api_closing`` instead, paced by ``odds_api_allowance``.
ODDS_API_RUNS_PER_DAY = 4


def odds_api_run_budget(remaining: int, now: dt.datetime, *, runs_per_day: int = ODDS_API_RUNS_PER_DAY) -> int:
    """Credits one run may spend so the monthly quota lasts until the calendar month ends.

    The free plan gives 500 credits a month; one odds call costs one credit per market, so an
    unguarded run over 13 leagues would spend the month's quota in a single day.
    """
    first_next = (now.replace(day=1) + dt.timedelta(days=32)).replace(day=1)
    days_left = max(1, (first_next.date() - now.date()).days)
    return max(0, int(remaining) // max(1, days_left * runs_per_day))


def _credits_remaining(resp: Any, previous: int | None) -> int | None:
    try:
        return int(float(resp.headers.get("x-requests-remaining", "")))
    except (AttributeError, TypeError, ValueError):
        return previous


def fetch_the_odds_api_references(
    *,
    api_key: str | None = None,
    sports: Iterable[str] = DEFAULT_ODDS_API_SPORTS,
    cache_dir: Path | None = None,
    cache_ttl_h: float = 2.0,
    timeout: int = 15,
    markets: str | None = None,
    horizon_h: float = 48.0,
    max_credits: int | None = None,
    now: dt.datetime | None = None,
    usage: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Fetch fresh sharp odds from The Odds API v4 when ``THE_ODDS_API_KEY`` is configured.

    Returns an empty list cleanly with zero network traffic when no key is configured. The
    events listing is free, so it is read first: only leagues with a kick-off inside
    ``horizon_h`` are priced, soonest first, and only while the run's credit budget lasts
    (``max_credits``; by default the share of the remaining monthly quota this run may use).
    ``usage`` receives the credits spent, the budget and the quota left. With ``markets`` unset, the
    Asian handicap market is added only when the budget covers it for every due league: on the free plan
    1X2 and totals for more leagues are worth more than handicaps for fewer.
    """
    key = (api_key or os.environ.get("THE_ODDS_API_KEY", "")).strip()
    if not key:
        return []

    real_clock = now is None
    now = now or dt.datetime.now(dt.timezone.utc)
    all_refs: list[dict[str, Any]] = []
    due: list[tuple[tuple[int, int, int, dt.datetime, str], str]] = []
    remaining: int | None = None
    for sport in sports:
        cached = Path(cache_dir) / f"the_odds_api_{sport}.json" if cache_dir is not None else None
        if cached is not None and cached.exists() and time.time() - cached.stat().st_mtime < cache_ttl_h * 3600:
            try:
                loaded = json.loads(cached.read_text(encoding="utf-8"))
                cache_now = dt.datetime.now(dt.timezone.utc) if real_clock else now
                valid = []
                for r in loaded:
                    if not isinstance(r, dict):
                        continue
                    clean = checked_reference(r, cache_now)
                    kickoff = quote_time(r.get("kickoff_utc"))
                    if clean is not None and kickoff is not None and kickoff > cache_now:
                        valid.append({**clean, "kickoff": kickoff})
                if valid or not loaded:
                    all_refs.extend(valid)
                    continue
            except (OSError, ValueError, KeyError, TypeError):
                pass
        try:
            resp = requests.get(f"{THE_ODDS_API_BASE}/sports/{sport}/events", params={"apiKey": key}, timeout=timeout)
            if resp.status_code != 200:
                continue
            remaining = _credits_remaining(resp, remaining)
            events = resp.json()
        except (requests.RequestException, ValueError):
            continue
        kickoffs = []
        for ev in events if isinstance(events, list) else []:
            try:
                ko = dt.datetime.fromisoformat(str(ev.get("commence_time")).replace("Z", "+00:00"))
            except ValueError:
                continue
            if now <= ko <= now + dt.timedelta(hours=horizon_h):
                kickoffs.append(ko)
        if kickoffs:
            min_ko = min(kickoffs)
            bucket = int(max(0.0, (min_ko - now).total_seconds()) // 7200)
            soon_count = sum(1 for k in kickoffs if k <= min_ko + dt.timedelta(hours=6))
            due.append(((bucket, -int(sport in _PRIORITY_SPORTS), -soon_count, min_ko, sport), sport))

    budget = max_credits if max_credits is not None else odds_api_run_budget(remaining or 0, now)
    if markets is None:
        wide_cost = len(ODDS_API_WIDE_MARKETS.split(","))
        markets = ODDS_API_WIDE_MARKETS if due and budget >= wide_cost * len(due) else ODDS_API_MARKETS
    cost = max(1, len([m for m in markets.split(",") if m.strip()]))
    spent = 0
    for _, sport in sorted(due):
        if spent + cost > budget or (remaining is not None and remaining < cost):
            break
        try:
            resp = requests.get(
                f"{THE_ODDS_API_BASE}/sports/{sport}/odds",
                params={
                    "apiKey": key,
                    "markets": markets,
                    "oddsFormat": "decimal",
                    "bookmakers": _ODDS_API_BOOKMAKERS,
                },
                timeout=timeout,
            )
            if resp.status_code != 200:
                continue
            spent += cost
            remaining = _credits_remaining(resp, remaining)
            payload = resp.json()
        except (requests.RequestException, ValueError):
            continue
        # the odds endpoint also returns matches in play: their prices are not pre-match prices
        received = dt.datetime.now(dt.timezone.utc) if real_clock else now
        parsed = [r for r in parse_the_odds_api_events(payload if isinstance(payload, list) else [],
                                                      fetched_utc=received.isoformat())
                  if r["kickoff"] > received]
        cached = Path(cache_dir) / f"the_odds_api_{sport}.json" if cache_dir is not None else None
        if cached is not None:
            try:
                from quantfoot.paths import atomic_write_json
                serializable = [{k: v for k, v in r.items() if k != "kickoff"} for r in parsed]
                atomic_write_json(cached, serializable)
            except OSError:
                pass
        all_refs.extend(parsed)
    if usage is not None:
        usage.update({"credits_spent": spent, "budget": budget, "remaining": remaining, "markets": markets,
                      "leagues_due": len(due), "leagues_priced": len({r.get("league") for r in all_refs})})
    return all_refs


#: Credits on The Odds API free plan; the quota resets with the calendar month.
ODDS_API_MONTHLY_QUOTA = 500
#: Kick-offs priced by the closing fetch, in minutes from now. The oran-tazele loop runs every 30 minutes, so each
#: match falls inside this window at least once and is priced 2-45 minutes before kick-off, its closing price.
ODDS_API_CLOSING_WINDOW_MIN = (2.0, 45.0)
#: The free events listing changes rarely: one read per league every two hours is enough.
ODDS_API_EVENTS_CACHE_H = 2.0
#: Asian handicap prices are added only with this much surplus beyond 1X2 and totals for every due league.
ODDS_API_SPREAD_SURPLUS = 40
#: Second tier after ``_PRIORITY_SPORTS``: leagues Nesine lists often; any other active soccer league comes last.
_SECONDARY_ODDS_API_SPORTS = frozenset(DEFAULT_ODDS_API_SPORTS) | frozenset({
    "soccer_spl",
    "soccer_germany_bundesliga2",
    "soccer_italy_serie_b",
    "soccer_spain_segunda_division",
    "soccer_france_ligue_two",
    "soccer_greece_super_league",
    "soccer_austria_bundesliga",
    "soccer_switzerland_superleague",
    "soccer_denmark_superliga",
    "soccer_england_league1",
    "soccer_fa_cup",
    "soccer_england_efl_cup",
})


def odds_api_allowance(remaining: int | None, now: dt.datetime, *, quota: int = ODDS_API_MONTHLY_QUOTA,
                       period: tuple[dt.datetime, dt.datetime] | None = None) -> int:
    """Credits that may be spent now without running ahead of an even pace through the quota period.

    The reserve shrinks linearly to zero at the period's end, so credits saved on quiet days are spent on busy
    match days, and a run that finds no due match spends nothing at all. ``period`` is the quota period learnt
    by ``odds_api_period``; without it the calendar month is assumed. Unknown quota left means no spending.
    """
    if remaining is None:
        return 0
    start, end = period or _calendar_month(now)
    span = (end - start).total_seconds()
    left = min(1.0, max(0.0, (end - now).total_seconds() / span)) if span > 0 else 0.0
    reserve = int(quota * left + 0.999999)
    return max(0, int(remaining) - reserve)


def _calendar_month(now: dt.datetime) -> tuple[dt.datetime, dt.datetime]:
    start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    return start, (start + dt.timedelta(days=32)).replace(day=1)


def _add_months(anchor: dt.datetime, months: int) -> dt.datetime:
    """The same day and time ``months`` later; a day the month lacks (the 31st) becomes its last day."""
    total = anchor.year * 12 + anchor.month - 1 + months
    year, month = divmod(total, 12)
    first_next = dt.date(year + (month + 1) // 12, (month + 1) % 12 + 1, 1)
    last_day = (first_next - dt.timedelta(days=1)).day
    return anchor.replace(year=year, month=month + 1, day=min(anchor.day, last_day))


# A reset is learnt only when two readings of the quota bracket it this closely: a wider gap gives no reset day.
ODDS_API_RESET_MAX_GAP_H = 48.0


def odds_api_period(state: Mapping[str, Any] | None, now: dt.datetime) -> tuple[dt.datetime, dt.datetime]:
    """The quota period around ``now``: monthly from the last reset that was seen, else the calendar month.

    The Odds API does not document when the free quota resets; a plan's month may run from its sign-up day.
    ``record_odds_api_quota`` notes the moment the used count fell, and each later period starts on the same
    day and time of a later month. The noted moment is the first reading after the reset, so the learnt end is
    never earlier than the real one: pacing may leave a few credits unspent, never spend the next period's.
    """
    reset = _timestamp((state or {}).get("reset_utc"))
    if reset is None or reset > now:
        return _calendar_month(now)
    months = (now.year - reset.year) * 12 + now.month - reset.month
    if _add_months(reset, months) > now:
        months -= 1
    # both ends from the reset itself, so a reset on the 31st comes back on the 31st after a short month
    return _add_months(reset, months), _add_months(reset, months + 1)


def record_odds_api_quota(state: dict[str, Any], *, remaining: int | None, used: int | None,
                          now: dt.datetime) -> dict[str, Any]:
    """Update ``state`` in place with one reading of the quota headers; notes a reset when the count fell.

    Within a period the used count only rises and the remaining count only falls, so a lower used count (or a
    higher remaining count when the used one is missing) than the last reading means the quota was reset in
    between. The plan's size is taken from the headers too (used + remaining).
    """
    if remaining is None and used is None:
        return state
    last_seen = _timestamp(state.get("last_seen_utc"))
    last_used, last_remaining = state.get("last_used"), state.get("last_remaining")
    if used is not None and isinstance(last_used, int):
        fell = used < last_used
    else:
        fell = remaining is not None and isinstance(last_remaining, int) and remaining > last_remaining
    if fell and last_seen is not None and now - last_seen <= dt.timedelta(hours=ODDS_API_RESET_MAX_GAP_H):
        state["reset_utc"] = now.isoformat(timespec="seconds")
        state["reset_after_utc"] = last_seen.isoformat(timespec="seconds")
    if used is not None and remaining is not None and used + remaining > 0:
        state["quota"] = int(used + remaining)
    state["last_seen_utc"] = now.isoformat(timespec="seconds")
    state["last_used"] = None if used is None else int(used)
    state["last_remaining"] = None if remaining is None else int(remaining)
    return state


def _credits_used(resp: Any, previous: int | None) -> int | None:
    try:
        return int(float(resp.headers.get("x-requests-used", "")))
    except (AttributeError, TypeError, ValueError):
        return previous


def _timestamp(raw: Any) -> dt.datetime | None:
    if not raw:
        return None
    try:
        stamp = dt.datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
    except ValueError:
        return None
    return stamp if stamp.tzinfo else stamp.replace(tzinfo=dt.timezone.utc)


def _odds_api_tier(sport: str) -> int:
    return 0 if sport in _PRIORITY_SPORTS else 1 if sport in _SECONDARY_ODDS_API_SPORTS else 2


def _odds_api_get(path: str, params: dict[str, Any], timeout: int) -> Any:
    try:
        return requests.get(f"{THE_ODDS_API_BASE}{path}", params=params, timeout=timeout)
    except requests.RequestException:
        return None


def _active_soccer_sports(payload: Any) -> list[str]:
    """Active men's soccer leagues with match markets, from the free ``/sports`` listing."""
    keys = []
    for row in payload if isinstance(payload, list) else []:
        if not isinstance(row, dict) or str(row.get("group") or "").casefold() != "soccer":
            continue
        key = str(row.get("key") or "")
        if (key.startswith("soccer_") and row.get("active", True) and not row.get("has_outrights")
                and not key.endswith("_winner") and not excluded({"sport_key": key,
                                                                    "sport_title": row.get("title")})):
            keys.append(key)
    return keys


def _cached_events(sport: str, key: str, cache_dir: Path | None, timeout: int) -> list[dict[str, Any]] | None:
    path = Path(cache_dir) / f"events_{sport}.json" if cache_dir is not None else None
    if path is not None and path.exists() and time.time() - path.stat().st_mtime < ODDS_API_EVENTS_CACHE_H * 3600:
        try:
            cached = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(cached, list):
                return cached
        except (OSError, ValueError):
            pass
    resp = _odds_api_get(f"/sports/{sport}/events", {"apiKey": key}, timeout)
    if resp is None or resp.status_code != 200:
        return None
    try:
        events = resp.json()
    except ValueError:
        return None
    events = [e for e in events if isinstance(e, dict)] if isinstance(events, list) else []
    if path is not None:
        try:
            from quantfoot.paths import atomic_write_json
            atomic_write_json(path, events)
        except OSError:
            pass
    return events


def _priced_near_close(previous: Iterable[Mapping[str, Any]], window_h: float) -> set[tuple[str, str, dt.datetime]]:
    """Fixtures that already have an Odds API price taken inside the closing window."""
    done = set()
    for row in previous:
        if not isinstance(row, Mapping) or row.get("source") not in ODDS_API_SOURCE_LABELS:
            continue
        kickoff, fetched = quote_time(row.get("kickoff_utc")), quote_time(row.get("fetched_utc"))
        if kickoff is not None and fetched is not None and fetched >= kickoff - dt.timedelta(hours=window_h):
            done.add((str(row.get("home") or ""), str(row.get("away") or ""), kickoff))
    return done


def fetch_the_odds_api_closing(
    *,
    api_key: str | None = None,
    previous: Iterable[Mapping[str, Any]] = (),
    sports: Iterable[str] | None = None,
    cache_dir: Path | None = None,
    window_min: tuple[float, float] = ODDS_API_CLOSING_WINDOW_MIN,
    quota: int = ODDS_API_MONTHLY_QUOTA,
    timeout: int = 15,
    now: dt.datetime | None = None,
    usage: dict[str, Any] | None = None,
    quota_state: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Buy sharp closing prices: each league is priced once, minutes before its matches kick off.

    A sharp price is used for two hours at most, so a price bought hours ahead is mostly wasted; the closing
    price is also the benchmark every pick is measured against. The free ``/sports`` and events listings show
    which leagues have an unpriced kick-off inside ``window_min``; ``previous`` (the published snapshot) shows
    which fixtures were already priced there. Leagues are priced in priority order with only those kick-offs
    requested, while ``odds_api_allowance`` allows; a request that returns no match costs no credit.
    ``quota_state`` (carried between runs) is updated with each quota reading and paces the spending over the
    quota period it has learnt (``odds_api_period``); the plan's size it saw replaces ``quota``.
    Returns an empty list with no traffic when ``THE_ODDS_API_KEY`` is unset.
    """
    key = (api_key or os.environ.get("THE_ODDS_API_KEY", "")).strip()
    if not key:
        return []
    real_clock = now is None
    now = now or dt.datetime.now(dt.timezone.utc)
    lo, hi = (now + dt.timedelta(minutes=m) for m in window_min)

    remaining: int | None = None
    used: int | None = None
    listing = _odds_api_get("/sports", {"apiKey": key}, timeout)
    discovered: list[str] = []
    if listing is not None and listing.status_code == 200:
        remaining = _credits_remaining(listing, None)
        used = _credits_used(listing, None)
        try:
            discovered = _active_soccer_sports(listing.json())
        except ValueError:
            discovered = []
    wanted = list(dict.fromkeys(sports)) if sports is not None else list(dict.fromkeys(
        [*DEFAULT_ODDS_API_SPORTS, *sorted(_SECONDARY_ODDS_API_SPORTS), *discovered]))
    if sports is None and discovered:  # skip leagues out of season instead of reading their empty listings
        active = set(discovered)
        wanted = [s for s in wanted if s in active]

    period = None
    if quota_state is not None:
        record_odds_api_quota(quota_state, remaining=remaining, used=used, now=now)
        period = odds_api_period(quota_state, now)
        if isinstance(quota_state.get("quota"), int) and quota_state["quota"] > 0:
            quota = quota_state["quota"]
    allowance = odds_api_allowance(remaining, now, quota=quota, period=period)
    done = _priced_near_close(previous, window_min[1] / 60.0 + 0.25)
    due = []
    for sport in wanted if allowance > 0 else ():  # nothing to buy: leave even the free listings alone
        events = _cached_events(sport, key, cache_dir, timeout)
        open_kickoffs = []
        for ev in events or []:
            kickoff = quote_time(ev.get("commence_time"))
            if (kickoff is not None and lo <= kickoff <= hi and not excluded(ev)
                    and (str(ev.get("home_team") or ""), str(ev.get("away_team") or ""), kickoff) not in done):
                open_kickoffs.append(kickoff)
        if open_kickoffs:
            due.append((_odds_api_tier(sport), -len(open_kickoffs), min(open_kickoffs), sport))
    due.sort()

    base_cost = len(ODDS_API_MARKETS.split(","))
    wide = bool(due) and allowance - base_cost * len(due) >= max(ODDS_API_SPREAD_SURPLUS, len(due))
    spent, refs, priced_leagues = 0, [], []
    for tier, _, _, sport in due:
        # the main 1X2 price beats none when the pace leaves a single credit
        options = (ODDS_API_WIDE_MARKETS, ODDS_API_MARKETS, "h2h") if wide and tier == 0 else (ODDS_API_MARKETS, "h2h")
        markets = next((m for m in options if spent + len(m.split(",")) <= allowance), None)
        if markets is None:
            break
        cost = len(markets.split(","))
        resp = _odds_api_get(f"/sports/{sport}/odds", {
            "apiKey": key, "markets": markets, "oddsFormat": "decimal", "bookmakers": _ODDS_API_BOOKMAKERS,
            "commenceTimeFrom": lo.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "commenceTimeTo": hi.strftime("%Y-%m-%dT%H:%M:%SZ"),
        }, timeout)
        if resp is None or resp.status_code != 200:
            continue
        try:
            payload = resp.json()
        except ValueError:
            payload = []
        payload = payload if isinstance(payload, list) else []
        try:
            charged = int(float(resp.headers.get("x-requests-last", "")))
        except (AttributeError, TypeError, ValueError):
            charged = cost if payload else 0
        spent += charged
        remaining = _credits_remaining(resp, remaining)
        used = _credits_used(resp, used)
        received = dt.datetime.now(dt.timezone.utc) if real_clock else now
        parsed = [r for r in parse_the_odds_api_events(payload, fetched_utc=received.isoformat())
                  if r["kickoff"] > received]
        if parsed:
            priced_leagues.append(sport)
        refs.extend(parsed)
    if quota_state is not None and spent:
        record_odds_api_quota(quota_state, remaining=remaining, used=used,
                              now=dt.datetime.now(dt.timezone.utc) if real_clock else now)
    if usage is not None:
        usage.update({"mode": "closing", "credits_spent": spent, "allowance": allowance, "remaining": remaining,
                      "markets": ODDS_API_WIDE_MARKETS if wide else ODDS_API_MARKETS, "leagues_due": len(due),
                      "leagues_priced": len(priced_leagues), "matches_priced": len(refs),
                      "window_min": list(window_min)})
        if period is not None:
            usage.update({"quota": quota, "period_start_utc": period[0].isoformat(timespec="seconds"),
                          "period_end_utc": period[1].isoformat(timespec="seconds")})
    return refs


def _parse_float(raw: Any) -> float | None:
    if raw is None or raw == "":
        return None
    try:
        v = float(raw)
        return v if v > 0.0 else None
    except (TypeError, ValueError):
        return None


def _parse_signed_float(raw: Any) -> float | None:
    if raw is None or raw == "":
        return None
    try:
        return float(raw)
    except (TypeError, ValueError):
        return None


def load_football_data_fixtures(
    csv_path: Path | str,
    *,
    fetched_utc: str | None = None,
) -> list[dict[str, Any]]:
    """Parse ``football-data.co.uk`` ``fixtures.csv`` into sharp reference records.

    Prioritizes Pinnacle (``PSH/PSD/PSA``, ``P>2.5/P<2.5``, ``AHh/PAHH/PAHA``), then
    Betfair Exchange (``BFEH/BFED/BFEA``, ``BFE>2.5/BFE<2.5``, ``AHh/BFEAHH/BFEAHA``).
    """
    path = Path(csv_path)
    if not path.exists():
        return []
    ts = fetched_utc or dt.datetime.fromtimestamp(path.stat().st_mtime, tz=dt.timezone.utc).isoformat(timespec="seconds")
    refs: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8-sig", errors="replace", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            home = (row.get("HomeTeam") or "").strip()
            away = (row.get("AwayTeam") or "").strip()
            ko = football_data_kickoff(row.get("Date") or "", row.get("Time") or "")
            if not (home and away and ko):
                continue
            league = (row.get("Div") or "").strip()

            p_x12 = [_parse_float(row.get(c)) for c in ("PSH", "PSD", "PSA")]
            bfe_x12 = [_parse_float(row.get(c)) for c in ("BFEH", "BFED", "BFEA")]
            if all(v is not None and v > 1.01 for v in p_x12):
                source = "Pinnacle (football-data)"
                x12 = [float(v) for v in p_x12]  # type: ignore[arg-type]
                ou_pair = _clean_2way_odds(_parse_float(row.get("P>2.5")), _parse_float(row.get("P<2.5")))
                ah_pair = _clean_2way_odds(_parse_float(row.get("PAHH")), _parse_float(row.get("PAHA")))
            elif all(v is not None and v > 1.01 for v in bfe_x12):
                source = "Betfair Borsası (football-data)"
                x12 = [float(v) for v in bfe_x12]  # type: ignore[arg-type]
                ou_pair = _clean_2way_odds(_parse_float(row.get("BFE>2.5")), _parse_float(row.get("BFE<2.5")))
                ah_pair = _clean_2way_odds(_parse_float(row.get("BFEAHH")), _parse_float(row.get("BFEAHA")))
            else:
                continue

            ah_line = _parse_signed_float(row.get("AHh"))
            ah = [ah_line, ah_pair] if (ah_line is not None and ah_pair is not None) else None
            ou = [2.5, ou_pair] if ou_pair is not None else None
            refs.append(
                {
                    "source": source,
                    "league": league,
                    "home": home,
                    "away": away,
                    "kickoff": ko,
                    "kickoff_utc": ko.isoformat(),
                    "x12": x12,
                    "ou": ou,
                    "ah": ah,
                    "fetched_utc": ts,
                }
            )
    return refs


def checked_reference(
    ref: Mapping[str, Any], now: dt.datetime, *, max_age_hours: float = MAX_SHARP_AGE_H,
) -> Mapping[str, Any] | None:
    """Check The Odds API revisions separately from when the response was received."""
    if not isinstance(ref, Mapping):
        return None
    if str(ref.get("source") or "").strip().casefold() not in _ODDS_API_SOURCE_LABELS:
        return ref
    observed = quote_time(ref.get("fetched_utc"))
    if observed is None or observed > now:
        return None
    cap = dt.timedelta(hours=min(max_age_hours, MAX_SHARP_AGE_H))

    def valid(members: Any) -> bool:
        return (isinstance(members, list) and bool(members)
                and all(isinstance(m, Mapping)
                        and (stamp := quote_time(m.get("at"))) is not None
                        and stamp <= observed and now - stamp <= cap
                        for m in members))

    if not valid(ref.get("quote_members")):
        return None
    clean = dict(ref)
    for key in ("ou", "ah"):
        if clean.get(key) is not None and not valid(ref.get(key + "_quote_members")):
            clean[key] = None
            clean[key + "_quote_members"] = []
    markets = ref.get("markets")
    members = ref.get("market_quote_members")
    if isinstance(markets, Mapping):
        members = members if isinstance(members, Mapping) else {}
        clean["markets"] = {key: row for key, row in markets.items() if valid(members.get(key))}
        clean["market_quote_members"] = {key: members[key] for key in clean["markets"]}
    return clean


def reference_age_hours(ref: dict[str, Any], now_utc: dt.datetime | None = None) -> float | None:
    """Return age of a reference snapshot in hours, or None if timestamp is missing/invalid/future."""
    raw = ref.get("fetched_utc") or ref.get("book_updated_utc")
    if not raw:
        return None
    try:
        ts = dt.datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
    except ValueError:
        return None
    now = now_utc or dt.datetime.now(dt.timezone.utc)
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=dt.timezone.utc)
    delta_s = (now - ts).total_seconds()
    if delta_s < 0.0:
        return None
    return delta_s / 3600.0


def filter_fresh_references(
    refs: Iterable[dict[str, Any]],
    *,
    max_age_hours: float = 3.0,
    now_utc: dt.datetime | None = None,
) -> list[dict[str, Any]]:
    """Keep only references with a valid, non-future timestamp within ``max_age_hours`` (fail-closed)."""
    now = now_utc or dt.datetime.now(dt.timezone.utc)
    out: list[dict[str, Any]] = []
    for r in refs:
        if excluded(r):
            continue
        clean = checked_reference(r, now, max_age_hours=max_age_hours)
        if clean is None:
            continue
        age = reference_age_hours(clean, now_utc=now)
        if age is not None and 0.0 <= age <= max_age_hours:
            out.append(dict(clean))
    return out
