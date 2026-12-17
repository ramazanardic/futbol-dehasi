"""The Odds API on the free plan: sharp closing prices only, bought on an even monthly pace.

No test touches the network: ``requests.get`` is replaced by a fake that charges the stubbed quota like the API
(one credit per market, nothing for a response without matches, nothing for the sports and events listings).
"""

from __future__ import annotations

import datetime as dt
import json
import sys
from types import SimpleNamespace

import pytest

import fetch_global_odds as fgo
from quantfoot.data import sharp_sources as ss

NOW = dt.datetime(2026, 12, 17, 18, 0, tzinfo=dt.timezone.utc)


def _ahead(credits: int) -> int:
    """Quota left that is ``credits`` above the even-pace reserve at NOW."""
    return 1000 - ss.odds_api_allowance(1000, NOW) + credits


def _iso(at: dt.datetime) -> str:
    return at.isoformat().replace("+00:00", "Z")


def _event(sport: str, home: str, kickoff: dt.datetime, *, women: bool = False) -> dict:
    away = f"{home} Away"
    return {
        "id": f"{sport}-{home}", "sport_key": sport, "sport_title": sport + (" Women" if women else ""),
        "commence_time": _iso(kickoff), "home_team": home, "away_team": away,
        "bookmakers": [{"key": "pinnacle", "last_update": _iso(NOW - dt.timedelta(minutes=1)), "markets": [
            {"key": "h2h", "outcomes": [{"name": home, "price": 2.1}, {"name": "Draw", "price": 3.4},
                                        {"name": away, "price": 3.6}]}]}],
    }


class Api:
    """Fake The Odds API: events per sport, a quota and a log of the calls made."""

    def __init__(self, monkeypatch, events: dict[str, list[dict]], *, remaining: int = 400,
                 sports: list[dict] | None = None, used: int | None = None):
        self.events, self.remaining, self.used, self.calls = events, remaining, used, []
        self.sports = sports if sports is not None else [
            {"key": k, "group": "Soccer", "title": k, "active": True, "has_outrights": False} for k in events]
        monkeypatch.setattr(ss.requests, "get", self.get)

    def get(self, url, params=None, timeout=None):
        path = url.split("/v4", 1)[1]
        self.calls.append((path, dict(params or {})))
        last = 0
        if path == "/sports":
            body = self.sports
        else:
            sport = path.split("/")[2]
            body = self.events.get(sport, [])
            if path.endswith("/odds"):
                lo = dt.datetime.fromisoformat(params["commenceTimeFrom"].replace("Z", "+00:00"))
                hi = dt.datetime.fromisoformat(params["commenceTimeTo"].replace("Z", "+00:00"))
                body = [e for e in body
                        if lo <= dt.datetime.fromisoformat(e["commence_time"].replace("Z", "+00:00")) <= hi]
                last = len(params["markets"].split(",")) if body else 0  # no match returned, no credit charged
                self.remaining -= last
                if self.used is not None:
                    self.used += last
        headers = {"x-requests-remaining": str(self.remaining), "x-requests-last": str(last)}
        if self.used is not None:
            headers["x-requests-used"] = str(self.used)
        return SimpleNamespace(status_code=200, headers=headers, json=lambda: body)

    def odds_calls(self) -> list[tuple[str, str]]:
        return [(p.split("/")[2], q["markets"]) for p, q in self.calls if p.endswith("/odds")]


def test_allowance_spreads_the_month_and_banks_quiet_days():
    start = dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc)
    assert ss.odds_api_allowance(500, start) == 0  # day one: the whole month is still ahead
    assert ss.odds_api_allowance(500, start + dt.timedelta(days=1)) == 16  # 500 / 31 a day
    assert ss.odds_api_allowance(500, start + dt.timedelta(days=10)) == 161  # unspent days are banked
    assert ss.odds_api_allowance(40, start + dt.timedelta(days=30, hours=23)) == 39  # month end: spend it
    assert ss.odds_api_allowance(100, start + dt.timedelta(days=10)) == 0  # ahead of pace: wait
    assert ss.odds_api_allowance(None, start + dt.timedelta(days=10)) == 0


def test_no_key_means_no_traffic(monkeypatch):
    monkeypatch.delenv("THE_ODDS_API_KEY", raising=False)
    monkeypatch.setattr(ss.requests, "get", lambda *a, **k: pytest.fail("network call without a key"))
    assert ss.fetch_the_odds_api_closing(now=NOW) == []


def test_prices_only_kickoffs_about_to_start_in_one_filtered_call_per_league(monkeypatch):
    api = Api(monkeypatch, {
        "soccer_epl": [_event("soccer_epl", "Soon", NOW + dt.timedelta(minutes=30)),
                       _event("soccer_epl", "Also", NOW + dt.timedelta(minutes=40)),
                       _event("soccer_epl", "Later", NOW + dt.timedelta(hours=3))],
        "soccer_spl": [_event("soccer_spl", "Tonight", NOW + dt.timedelta(hours=2))],
    }, remaining=_ahead(10))
    usage: dict = {}
    refs = ss.fetch_the_odds_api_closing(api_key="k", now=NOW, usage=usage)
    assert api.odds_calls() == [("soccer_epl", "h2h,totals")]  # SPL has nothing inside the window: no call
    (path, params), = [c for c in api.calls if c[0].endswith("/odds")]
    assert params["commenceTimeFrom"] == "2026-12-17T18:02:00Z" and params["commenceTimeTo"] == "2026-12-17T18:45:00Z"
    assert params["bookmakers"] and "regions" not in params
    assert sorted(r["home"] for r in refs) == ["Also", "Soon"]
    assert {r["source"] for r in refs} == {"Pinnacle (TheOddsAPI)"}
    assert usage["credits_spent"] == 2 and usage["leagues_due"] == 1 and usage["matches_priced"] == 2


def test_fixture_priced_near_close_is_not_bought_again(monkeypatch):
    kickoff = NOW + dt.timedelta(minutes=20)
    api = Api(monkeypatch, {"soccer_epl": [_event("soccer_epl", "Done", kickoff)]})
    taken = {"source": "Pinnacle (TheOddsAPI)", "home": "Done", "away": "Done Away", "kickoff_utc": kickoff.isoformat(),
             "fetched_utc": (NOW - dt.timedelta(minutes=25)).isoformat()}
    assert ss.fetch_the_odds_api_closing(api_key="k", now=NOW, previous=[taken]) == []
    assert api.odds_calls() == []
    # a price bought hours before kick-off is no closing price: buy again
    early = {**taken, "fetched_utc": (NOW - dt.timedelta(hours=5)).isoformat()}
    other_book = {**taken, "source": "Smarkets (borsa)"}
    assert len(ss.fetch_the_odds_api_closing(api_key="k", now=NOW, previous=[early, other_book])) == 1


def test_priority_leagues_first_and_one_credit_buys_the_1x2_price(monkeypatch):
    soon = NOW + dt.timedelta(minutes=30)
    api = Api(monkeypatch, {
        "soccer_poland_ekstraklasa": [_event("soccer_poland_ekstraklasa", f"P{i}", soon) for i in range(5)],
        "soccer_efl_champ": [_event("soccer_efl_champ", "C", soon)],
        "soccer_turkey_super_league": [_event("soccer_turkey_super_league", "T", soon)],
    }, remaining=0)
    # three credits above the even-pace reserve: Süper Lig gets 1X2 + totals, the Championship 1X2 only
    api.remaining = _ahead(3)
    refs = ss.fetch_the_odds_api_closing(api_key="k", now=NOW)
    assert api.odds_calls() == [("soccer_turkey_super_league", "h2h,totals"), ("soccer_efl_champ", "h2h")]
    assert {r["home"] for r in refs} == {"T", "C"}


def test_spent_out_month_reads_no_listing_and_buys_nothing(monkeypatch):
    api = Api(monkeypatch, {"soccer_epl": [_event("soccer_epl", "X", NOW + dt.timedelta(minutes=30))]}, remaining=5)
    assert ss.fetch_the_odds_api_closing(api_key="k", now=NOW) == []
    assert [p for p, _ in api.calls] == ["/sports"]


def test_asian_handicap_only_with_a_large_surplus_and_for_priority_leagues(monkeypatch):
    soon = NOW + dt.timedelta(minutes=30)
    events = {"soccer_epl": [_event("soccer_epl", "E", soon)], "soccer_spl": [_event("soccer_spl", "S", soon)]}
    api = Api(monkeypatch, events, remaining=500)  # mid-December: far ahead of pace
    ss.fetch_the_odds_api_closing(api_key="k", now=NOW)
    assert api.odds_calls() == [("soccer_epl", "h2h,totals,spreads"), ("soccer_spl", "h2h,totals")]

    api = Api(monkeypatch, events, remaining=260)  # a little ahead of pace: no handicaps
    ss.fetch_the_odds_api_closing(api_key="k", now=NOW)
    assert api.odds_calls() == [("soccer_epl", "h2h,totals"), ("soccer_spl", "h2h,totals")]


def test_active_listing_adds_leagues_drops_women_and_off_season(monkeypatch):
    soon = NOW + dt.timedelta(minutes=30)
    sports = [
        {"key": "soccer_epl", "group": "Soccer", "title": "EPL", "active": True, "has_outrights": False},
        {"key": "soccer_japan_j_league", "group": "Soccer", "title": "J League", "active": True,
         "has_outrights": False},
        {"key": "soccer_uefa_champs_league_women", "group": "Soccer", "title": "UEFA Champions League Women",
         "active": True, "has_outrights": False},
        {"key": "soccer_fifa_world_cup_winner", "group": "Soccer", "title": "World Cup Winner", "active": True,
         "has_outrights": True},
        {"key": "basketball_nba", "group": "Basketball", "title": "NBA", "active": True, "has_outrights": False},
    ]
    events = {"soccer_epl": [_event("soccer_epl", "E", soon)],
              "soccer_japan_j_league": [_event("soccer_japan_j_league", "J", soon)],
              "soccer_uefa_champs_league_women": [_event("soccer_uefa_champs_league_women", "W", soon, women=True)]}
    api = Api(monkeypatch, events, sports=sports, remaining=300)
    refs = ss.fetch_the_odds_api_closing(api_key="k", now=NOW)
    read = {p.split("/")[2] for p, _ in api.calls if p.endswith("/events")}
    assert read == {"soccer_epl", "soccer_japan_j_league"}  # Serie A etc. are not in season in this listing
    assert [s for s, _ in api.odds_calls()] == ["soccer_epl", "soccer_japan_j_league"]
    assert {r["home"] for r in refs} == {"E", "J"}


def test_events_listing_is_read_from_cache_between_runs(monkeypatch, tmp_path):
    api = Api(monkeypatch, {"soccer_epl": [_event("soccer_epl", "E", NOW + dt.timedelta(hours=3))]})
    ss.fetch_the_odds_api_closing(api_key="k", now=NOW, cache_dir=tmp_path, sports=["soccer_epl"])
    ss.fetch_the_odds_api_closing(api_key="k", now=NOW, cache_dir=tmp_path, sports=["soccer_epl"])
    assert [p for p, _ in api.calls].count("/sports/soccer_epl/events") == 1
    assert api.odds_calls() == []  # kick-off three hours away: nothing bought yet


def test_empty_odds_answer_costs_nothing(monkeypatch):
    kickoff = NOW + dt.timedelta(minutes=30)
    api = Api(monkeypatch, {"soccer_epl": [_event("soccer_epl", "Moved", kickoff)]})
    api.events["soccer_epl"][0] = {**api.events["soccer_epl"][0]}
    listed = list(api.events["soccer_epl"])
    real_get = api.get

    def moved(url, params=None, timeout=None):  # the match was moved after the listing was read
        if url.endswith("/odds"):
            api.events["soccer_epl"] = [{**listed[0], "commence_time": _iso(kickoff + dt.timedelta(days=1))}]
        return real_get(url, params, timeout)

    monkeypatch.setattr(ss.requests, "get", moved)
    usage: dict = {}
    assert ss.fetch_the_odds_api_closing(api_key="k", now=NOW, usage=usage) == []
    assert usage["credits_spent"] == 0 and usage["leagues_priced"] == 0


def _utc(*args) -> dt.datetime:
    return dt.datetime(*args, tzinfo=dt.timezone.utc)


def test_reset_is_learnt_when_the_used_count_falls():
    state: dict = {}
    ss.record_odds_api_quota(state, remaining=20, used=480, now=NOW - dt.timedelta(minutes=30))
    assert "reset_utc" not in state and state["quota"] == 500
    ss.record_odds_api_quota(state, remaining=498, used=2, now=NOW)
    assert state["reset_utc"] == NOW.isoformat(timespec="seconds")
    assert state["reset_after_utc"] == (NOW - dt.timedelta(minutes=30)).isoformat(timespec="seconds")
    ss.record_odds_api_quota(state, remaining=490, used=10, now=NOW + dt.timedelta(hours=1))
    assert state["reset_utc"] == NOW.isoformat(timespec="seconds")  # spending inside the period is no reset


def test_reset_from_the_remaining_count_when_used_is_missing_and_never_across_a_long_gap():
    state: dict = {}
    ss.record_odds_api_quota(state, remaining=20, used=None, now=NOW - dt.timedelta(hours=1))
    ss.record_odds_api_quota(state, remaining=500, used=None, now=NOW)
    assert state["reset_utc"] == NOW.isoformat(timespec="seconds")
    vague: dict = {}
    ss.record_odds_api_quota(vague, remaining=20, used=480, now=NOW - dt.timedelta(days=5))
    ss.record_odds_api_quota(vague, remaining=500, used=0, now=NOW)
    assert "reset_utc" not in vague  # five quiet days could hide the reset anywhere: no day is learnt


def test_period_runs_monthly_from_the_learnt_reset():
    assert ss.odds_api_period({}, NOW) == (_utc(2026, 12, 1), _utc(2027, 1, 1))  # nothing learnt: calendar
    nov20 = {"reset_utc": "2026-11-20T10:00:00+00:00"}
    assert ss.odds_api_period(nov20, NOW) == (_utc(2026, 11, 20, 10), _utc(2026, 12, 20, 10))
    assert ss.odds_api_period(nov20, _utc(2026, 12, 25)) == (_utc(2026, 12, 20, 10), _utc(2027, 1, 20, 10))
    jan31 = {"reset_utc": "2027-01-31T12:00:00+00:00"}
    assert ss.odds_api_period(jan31, _utc(2027, 3, 1)) == (_utc(2027, 2, 28, 12), _utc(2027, 3, 31, 12))
    assert ss.odds_api_period(jan31, _utc(2027, 12, 31, 13)) == (_utc(2027, 12, 31, 12), _utc(2028, 1, 31, 12))


def test_spending_follows_the_learnt_period_not_the_calendar(monkeypatch):
    kickoff = NOW + dt.timedelta(minutes=30)
    events = {"soccer_epl": [_event("soccer_epl", "Late", kickoff)]}
    # 100 credits left on Dec 17: far behind the calendar pace, but the plan resets on the 20th
    Api(monkeypatch, events, remaining=100, used=400)
    usage: dict = {}
    assert ss.fetch_the_odds_api_closing(api_key="k", now=NOW, usage=usage) == []
    assert usage["allowance"] == 0
    state = {"reset_utc": "2026-11-20T10:00:00+00:00", "last_used": 399, "last_remaining": 101,
             "last_seen_utc": (NOW - dt.timedelta(minutes=30)).isoformat()}
    api = Api(monkeypatch, events, remaining=100, used=400)
    usage = {}
    refs = ss.fetch_the_odds_api_closing(api_key="k", now=NOW, usage=usage, quota_state=state)
    assert [r["home"] for r in refs] == ["Late"] and usage["allowance"] == 55  # 2 days 16 h of 30 left
    assert usage["period_end_utc"] == "2026-12-20T10:00:00+00:00" and usage["quota"] == 500
    assert state["last_used"] == api.used == 403 and state["last_remaining"] == 97  # read after the purchase
    assert state["reset_utc"] == "2026-11-20T10:00:00+00:00"


# --- scripts/fetch_global_odds.py ---------------------------------------------------------------------------------

@pytest.fixture(autouse=True)
def _frozen(freeze_module_clock):
    freeze_module_clock(fgo, NOW)


@pytest.fixture
def isolated(tmp_path, monkeypatch):
    monkeypatch.setattr(fgo, "OUT", tmp_path)
    monkeypatch.setattr(fgo, "LOG", {"counts": {}, "errors": [], "samples": {}})
    for name in ("smarkets", "matchbook", "polymarket", "football_data"):
        monkeypatch.setattr(fgo, name, lambda **_: [])
    monkeypatch.setattr(fgo, "fetch_season_history", lambda: None)
    monkeypatch.setattr(fgo, "fetch_new_league_history", lambda: None)
    monkeypatch.setenv("ODDS_API_CACHE_DIR", str(tmp_path / "cache"))
    monkeypatch.setattr(sys, "argv", ["fetch_global_odds.py"])
    return tmp_path


def _pinnacle_row(home: str, minutes_to_ko: int, fetched_ago: int = 10) -> dict:
    fetched = NOW - dt.timedelta(minutes=fetched_ago)
    event = _event("soccer_epl", home, NOW + dt.timedelta(minutes=minutes_to_ko))
    event["bookmakers"][0]["last_update"] = _iso(fetched)
    row, = ss.parse_the_odds_api_events([event], fetched_utc=fetched.isoformat())
    row.pop("kickoff")
    return row


def test_light_refresh_buys_closing_prices_and_logs_the_spend(isolated, monkeypatch, freeze_module_clock):
    monkeypatch.setenv("THE_ODDS_API_KEY", "k")
    freeze_module_clock(ss, NOW)
    Api(monkeypatch, {"soccer_epl": [_event("soccer_epl", "Soon", NOW + dt.timedelta(minutes=30))]},
        remaining=_ahead(10))
    assert fgo.light(8) is True
    snap = json.loads((isolated / "references.json").read_text())
    assert [r["home"] for r in snap["references"]] == ["Soon"]
    assert fgo.LOG["the_odds_api"]["credits_spent"] == 2
    assert fgo.LOG["counts"]["the_odds_api_references"] == 1
    assert (isolated / "cache" / "events_soccer_epl.json").exists()


def test_full_refresh_keeps_closing_prices_instead_of_buying_them_again(isolated, monkeypatch):
    monkeypatch.delenv("THE_ODDS_API_KEY", raising=False)
    kept, started = _pinnacle_row("Kept", 20), _pinnacle_row("Started", -5)
    exchange = {"source": "Smarkets (borsa)", "home": "Other", "away": "Other Away", "x12": [1.9, 3.5, 4.2],
                "kickoff_utc": (NOW + dt.timedelta(hours=2)).isoformat(), "fetched_utc": NOW.isoformat()}
    assert fgo._write([kept, started])
    monkeypatch.setattr(fgo, "smarkets", lambda **_: [exchange])
    assert fgo.main() == 0
    snap = json.loads((isolated / "references.json").read_text())
    assert [r["home"] for r in snap["references"]] == ["Other", "Kept"]


def test_quota_readings_ride_along_in_the_fetch_log(isolated, monkeypatch, freeze_module_clock):
    freeze_module_clock(ss, NOW)
    state = {"last_used": 480, "last_remaining": 20, "quota": 500,
             "last_seen_utc": (NOW - dt.timedelta(minutes=30)).isoformat()}
    (isolated / "fetch_log.json").write_text(json.dumps({"the_odds_api_quota": state}))
    monkeypatch.delenv("THE_ODDS_API_KEY", raising=False)
    fgo.the_odds_api()
    assert fgo.LOG["the_odds_api_quota"] == state  # a run without the key keeps what was learnt
    monkeypatch.setenv("THE_ODDS_API_KEY", "k")
    Api(monkeypatch, {"soccer_epl": []}, remaining=500, used=0)
    fgo.the_odds_api()
    learnt = fgo.LOG["the_odds_api_quota"]
    assert learnt["reset_utc"] == NOW.isoformat(timespec="seconds") and learnt["last_used"] == 0
    assert fgo.LOG["the_odds_api"]["period_end_utc"] == "2027-01-17T18:00:00+00:00"
