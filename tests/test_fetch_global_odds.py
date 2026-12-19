"""Offline contract tests for scripts/fetch_global_odds.py (sharp exchange + football-data fetcher).

The fetcher feeds four downstream readers, so these tests pin the snapshot schema they rely on:
``references.json`` -> ``{"references": [...]}`` (quantfoot.markets.consensus) and
``season_2627/*.csv`` (quantfoot.data.loader, quantfoot.markets.match_intelligence, scripts/arsiv_guncelle.py).
No test touches the network: every HTTP call is replaced by a fake.
"""

from __future__ import annotations

import datetime as dt
import json
import sys
from types import SimpleNamespace

import pandas as pd
import pytest
import requests

import fetch_global_odds as fgo
import arsiv_guncelle as ag
from quantfoot.data import loader

NOW = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
RECENT = (NOW - dt.timedelta(minutes=5)).isoformat()
KO = (NOW + dt.timedelta(hours=2)).isoformat()


def quote(**kwargs):
    return {"home": "Example City", "away": "Example Town", "kickoff_utc": KO, "x12": [1.32, 5.1, 8],
            "fetched_utc": RECENT, "source": "Smarkets (borsa)"} | kwargs


@pytest.fixture(autouse=True)
def _fixed_odds_clock(freeze_module_clock):
    freeze_module_clock(fgo, NOW)


@pytest.fixture
def isolated(tmp_path, monkeypatch):
    monkeypatch.setattr(fgo, "OUT", tmp_path)
    monkeypatch.setattr(fgo, "LOG", {"counts": {}, "errors": [], "samples": {}})
    monkeypatch.setattr(fgo, "polymarket", lambda **_: [])
    monkeypatch.delenv("THE_ODDS_API_KEY", raising=False)
    monkeypatch.setattr(sys, "argv", ["fetch_global_odds.py"])
    return tmp_path


def test_new_league_mapping_matches_archive_codes():
    assert fgo.NEW_LEAGUES == ag.NEW_LEAGUES


@pytest.mark.parametrize("flag", ["-h", "--help"])
def test_help_exits_successfully(isolated, monkeypatch, capsys, flag):
    monkeypatch.setattr(sys, "argv", ["fetch_global_odds.py", flag])

    assert fgo.main() == 0
    assert "kullanım:" in capsys.readouterr().out


def test_snapshot_schema_keeps_references(isolated):
    assert fgo._write([quote()])
    snap = json.loads((isolated / "references.json").read_text(encoding="utf-8"))
    assert set(snap) == {"generated_utc", "full_utc", "references"}
    (ref,) = snap["references"]
    assert (ref["home"], ref["away"]) == ("Example City", "Example Town")


def test_empty_refresh_keeps_prior_snapshot_time_and_payload(isolated, monkeypatch):
    p = isolated / "references.json"
    p.write_text(json.dumps({"references": [quote()], "generated_utc": RECENT, "full_utc": RECENT}))
    before = p.read_bytes()
    for key in ("smarkets", "matchbook", "football_data", "fetch_season_history", "fetch_new_league_history"):
        monkeypatch.setattr(fgo, key, lambda **_: [])
    assert fgo.light(2) is False
    assert p.read_bytes() == before
    assert fgo.main() == 1
    assert p.read_bytes() == before


def test_full_refresh_preserves_only_fresh_missing_prices_of_failed_provider(isolated, monkeypatch):
    def q(source, home, *, age=30, starts=90):
        return dict(source=source, home=home, away="Away", x12=[1.9, 3.1, 4.0],
                    fetched_utc=(NOW - dt.timedelta(minutes=age)).isoformat(),
                    kickoff_utc=(NOW + dt.timedelta(minutes=starts)).isoformat())

    a, b = "Matchbook (borsa)", "Smarkets (borsa)"
    carry = q(a, "Carry")
    prev = [carry, q(a, "Expired", age=181), q(a, "Started", starts=-1), q(b, "Closed")]
    fresh = q(b, "New", age=0)
    monkeypatch.setattr(fgo, "football_data", lambda: [])

    def matchbook_timeout():
        raise RuntimeError("provider timeout")

    monkeypatch.setattr(fgo, "matchbook", matchbook_timeout)
    monkeypatch.setattr(fgo, "smarkets", lambda: [fresh])
    monkeypatch.setattr(fgo, "fetch_season_history", lambda: None)
    monkeypatch.setattr(fgo, "fetch_new_league_history", lambda: None)
    assert fgo._write(prev)
    assert fgo.main() == 0
    merged = json.loads((isolated / "references.json").read_text())
    assert merged["references"] == [fresh, carry]
    assert merged["generated_utc"] == merged["full_utc"]
    assert fgo.LOG["counts"]["usable_refreshed"] == 1
    assert fgo.LOG["counts"]["usable_carried"] == 1

    monkeypatch.setattr(fgo, "smarkets", lambda: [])
    frozen = (isolated / "references.json").read_bytes()
    assert fgo.main() == 1
    assert (isolated / "references.json").read_bytes() == frozen
    assert fgo.LOG["refresh_status"] == "no_usable_quotes_snapshot_preserved"


def test_optional_odds_api_provider_is_silent_without_key(isolated, monkeypatch):
    monkeypatch.setattr(fgo, "_get", lambda *a, **k: pytest.fail("no request expected"))
    assert fgo.the_odds_api() == []


def test_season_history_uses_pooled_session_and_time_threshold(tmp_path, monkeypatch):
    assert isinstance(fgo._HTTP_SESSION, requests.Session)
    body = b"Date,HomeTeam,AwayTeam,FTHG,FTAG\n05/12/2026,Arsenal,Chelsea,2,1\n"
    monkeypatch.setattr(fgo, "_get", lambda url, **kw: SimpleNamespace(status_code=200, content=body))
    monkeypatch.setattr(fgo, "_time_left", lambda: 25.0)
    assert fgo.fetch_season_history(season="2627", divisions=("E0",), out_dir=tmp_path) == 1
    assert (tmp_path / "season_2627" / "E0.csv").exists()
    monkeypatch.setattr(fgo, "_time_left", lambda: 10.0)
    assert fgo.fetch_season_history(season="2627", divisions=("E1",), out_dir=tmp_path) == 0


def test_smarkets_skips_contracts_when_quotes_have_no_two_sided_book(monkeypatch):
    calls: list[str] = []
    ko = (NOW + dt.timedelta(hours=2)).strftime("%Y-%m-%dT%H:%M:%SZ")

    def fake_get(url: str, **params):
        calls.append(url)
        if "/events/" in url and "/markets/" not in url:
            events = [{"id": "10", "name": "Alpha vs Beta", "start_datetime": ko, "parent_id": "1"}]
            return SimpleNamespace(status_code=200,
                                   json=lambda: {"events": events if params.get("start_datetime_min") else []})
        if "/events/" in url and "/markets/" in url:
            return SimpleNamespace(status_code=200, json=lambda: {"markets": [
                {"id": "100", "event_id": "10", "name": "Full-time result", "market_type": {"name": "WINNER_3_WAY"}}]})
        if "/quotes/" in url:
            return SimpleNamespace(status_code=200, json=lambda: {"c1": {"bids": [], "offers": []}})
        if "/contracts/" in url:
            raise AssertionError("contracts/ should be skipped when quotes have no two-sided book")
        return SimpleNamespace(status_code=404, json=lambda: {})

    monkeypatch.setattr(fgo, "_get", fake_get)
    monkeypatch.setattr(fgo, "_time_left", lambda: 500.0)
    assert fgo.smarkets(window_hours=4) == []
    assert any("/quotes/" in u for u in calls)
    assert not any("/contracts/" in u for u in calls)


def test_stdlib_log_pool_consensus():
    books = {"PS": [1.95, 3.55, 4.15], "BFE": [1.98, 3.60, 4.20], "B365": [1.91, 3.50, 4.00]}
    odds, gap = fgo._log_pool_consensus_x12(books)
    assert len(odds) == 3
    assert sum(1.0 / o for o in odds) == pytest.approx(1.0, abs=1e-3)
    assert 0.0 <= gap < 0.02


def test_sharp_anchor_price_is_not_replaced_by_soft_book_consensus(tmp_path, monkeypatch):
    monkeypatch.setattr(fgo, "OUT", tmp_path)
    csv_text = (
        "Div,Date,Time,HomeTeam,AwayTeam,PSH,PSD,PSA,B365H,B365D,B365A,AvgH,AvgD,AvgA\n"
        "E0,21/11/2026,15:00,Arsenal,Chelsea,1.85,3.70,4.50,1.80,3.60,4.33,1.82,3.62,4.30\n"
    )

    def fake_get(url: str, **params):
        if "fixtures.csv" in url and "new_league" not in url:
            return SimpleNamespace(status_code=200, content=csv_text.encode(), raise_for_status=lambda: None)
        return SimpleNamespace(status_code=200, content=b"Country,League,Date,Time,Home,Away\n",
                               raise_for_status=lambda: None)

    monkeypatch.setattr(fgo, "_get", fake_get)
    refs = fgo.football_data()
    assert len(refs) == 1
    assert refs[0]["source"] == "Pinnacle (football-data)"
    assert refs[0]["x12"] == [1.85, 3.70, 4.50]
    assert refs[0]["books_x12"]["B365"] == [1.80, 3.60, 4.33]
    cons = refs[0]["x12_consensus"]
    assert len(cons) == 3 and sum(1.0 / o for o in cons) == pytest.approx(1.0, abs=1e-3)
    assert refs[0]["consensus_gap"] is not None


def test_pinnacle_ah_and_season_history_feed_loader(tmp_path, monkeypatch):
    monkeypatch.setattr(fgo, "OUT", tmp_path)
    fixtures_csv = (
        "Div,Date,Time,HomeTeam,AwayTeam,PSH,PSD,PSA,P>2.5,P<2.5,AHh,PAHH,PAHA\n"
        "E0,21/11/2026,15:00,Arsenal,Chelsea,1.85,3.70,4.50,1.78,2.10,-0.75,2.04,1.88\n"
    )
    season_csv = (
        "Div,Date,Time,HomeTeam,AwayTeam,FTHG,FTAG,FTR,HTHG,HTAG,HTR,HS,AS,HST,AST,HC,AC,HY,AY,HR,AR,"
        "B365H,B365D,B365A,PSH,PSD,PSA,AHh,PAHH,PAHA\n"
        "E0,15/11/2026,15:00,Arsenal,Liverpool,2,1,H,1,0,H,15,9,6,3,7,4,1,2,0,0,"
        "2.10,3.50,3.40,2.15,3.60,3.50,-0.25,1.90,2.00\n"
    )

    def fake_get(url: str, **params):
        ok = dict(status_code=200, raise_for_status=lambda: None)
        if "fixtures.csv" in url and "new_league" not in url:
            return SimpleNamespace(content=fixtures_csv.encode(), **ok)
        if "new_league_fixtures.csv" in url:
            return SimpleNamespace(content=b"Country,League,Date,Time,Home,Away\n", **ok)
        if "/mmz4281/2627/E0.csv" in url:
            return SimpleNamespace(content=season_csv.encode(), **ok)
        return SimpleNamespace(status_code=404, content=b"Not Found", raise_for_status=lambda: None)

    monkeypatch.setattr(fgo, "_get", fake_get)
    refs = fgo.football_data()
    assert len(refs) == 1
    assert refs[0]["source"] == "Pinnacle (football-data)"
    assert refs[0]["ou"] == [2.5, [1.78, 2.10]]
    assert refs[0]["ah"] == [-0.75, [2.04, 1.88]]

    assert fgo.fetch_season_history(season="2627", divisions=("E0", "BAD"), out_dir=tmp_path) == 1
    assert (tmp_path / "season_2627" / "E0.csv").exists()
    assert not (tmp_path / "season_2627" / "BAD.csv").exists()

    data_root = tmp_path / "data"
    season_dir = data_root / "global_odds" / "latest" / "season_2627"
    season_dir.mkdir(parents=True)
    (season_dir / "E0.csv").write_text(season_csv, encoding="utf-8")
    pd.DataFrame([{"Division": "E0", "MatchDate": "2026-11-01", "MatchTime": "15:00", "HomeTeam": "Chelsea",
                   "AwayTeam": "Tottenham", "FTHome": 1, "FTAway": 1, "FTResult": "D", "OddHome": 2.0,
                   "OddDraw": 3.5, "OddAway": 3.6, "HandiSize": -0.3}]).to_csv(data_root / "matches.csv", index=False)
    assert len(loader.load_matches(data_dir=data_root, leagues=["E0"], include_season_history=False)) == 1
    merged = loader.load_matches(data_dir=data_root, leagues=["E0"], include_season_history=True)
    assert set(merged["HomeTeam"]) == {"Chelsea", "Arsenal"}
    assert merged.loc[merged["HomeTeam"] == "Arsenal", "PinHome"].iloc[0] == pytest.approx(2.15)


def _odds_api_stub(monkeypatch, *, remaining, kickoffs):
    """Stub The Odds API: free events listing per sport, odds calls charged per market."""
    import datetime as dt

    from quantfoot.data import sharp_sources as ss

    calls = []
    state = {"remaining": remaining}

    class Resp:
        def __init__(self, payload):
            self.status_code = 200
            self._payload = payload
            self.headers = {"x-requests-remaining": str(state["remaining"])}

        def json(self):
            return self._payload

    def fake_get(url, params=None, timeout=None):
        sport = url.split("/sports/")[1].split("/")[0]
        calls.append((sport, url.rsplit("/", 1)[1]))
        ko = kickoffs.get(sport)
        started = {"id": "live", "commence_time": "2020-01-01T00:00:00Z", "home_team": "Live H", "away_team": "Live A",
                   "bookmakers": [{"key": "pinnacle", "markets": [{"key": "h2h", "outcomes": [
                       {"name": "Live H", "price": 9.0}, {"name": "Live A", "price": 1.1}, {"name": "Draw", "price": 7.0}]}]}]}
        events = [] if ko is None else [started, {
            "id": sport, "sport_key": sport, "sport_title": sport, "commence_time": ko.isoformat().replace("+00:00", "Z"),
            "home_team": f"{sport} H", "away_team": f"{sport} A",
            "bookmakers": [{"key": "pinnacle", "last_update": "2026-12-10T13:59:00Z", "markets": [
                {"key": "h2h", "outcomes": [{"name": f"{sport} H", "price": 2.0}, {"name": f"{sport} A", "price": 3.6},
                                            {"name": "Draw", "price": 3.4}]}]}],
        }]
        if url.endswith("/odds"):
            state["remaining"] -= len(params["markets"].split(","))
            assert "regions" not in params  # bookmakers alone: one region's charge
        return Resp(events)

    monkeypatch.setattr(ss.requests, "get", fake_get)
    return ss, calls, dt


def test_odds_api_prices_only_leagues_with_soon_kickoffs_within_budget(monkeypatch):
    import datetime as dt

    now = dt.datetime(2026, 12, 10, 14, tzinfo=dt.timezone.utc)
    kickoffs = {"a": now + dt.timedelta(hours=30), "b": now + dt.timedelta(hours=5),
                "c": now + dt.timedelta(hours=10), "far": now + dt.timedelta(days=6)}
    ss, calls, _ = _odds_api_stub(monkeypatch, remaining=500, kickoffs=kickoffs)
    usage: dict = {}
    refs = ss.fetch_the_odds_api_references(api_key="k", sports=["a", "b", "c", "far", "none"], now=now,
                                            max_credits=4, usage=usage)
    priced = [s for s, kind in calls if kind == "odds"]
    assert priced == ["b", "c"]  # soonest first, stops when the next league would exceed the budget
    assert {r["home"] for r in refs} == {"b H", "c H"}
    assert usage["credits_spent"] == 4 and usage["leagues_due"] == 3 and usage["remaining"] == 496


def test_odds_api_prioritizes_major_and_busy_leagues_within_window(monkeypatch):
    import datetime as dt

    now = dt.datetime(2026, 12, 10, 14, tzinfo=dt.timezone.utc)
    kickoffs = {
        "minor_league": now + dt.timedelta(hours=2, minutes=10),  # aynı 2 saatlik dilimde erken ama düşük öncelik
        "soccer_turkey_super_league": now + dt.timedelta(hours=2, minutes=50),
    }
    ss, calls, _ = _odds_api_stub(monkeypatch, remaining=500, kickoffs=kickoffs)
    refs = ss.fetch_the_odds_api_references(
        api_key="k",
        sports=["minor_league", "soccer_turkey_super_league"],
        now=now,
        max_credits=2,
    )
    priced = [s for s, kind in calls if kind == "odds"]
    assert priced == ["soccer_turkey_super_league"]
    assert {r["home"] for r in refs} == {"soccer_turkey_super_league H"}


def test_odds_api_default_budget_spreads_quota_over_the_month(monkeypatch):
    import datetime as dt

    from quantfoot.data.sharp_sources import odds_api_run_budget

    now = dt.datetime(2026, 12, 10, 14, tzinfo=dt.timezone.utc)
    assert odds_api_run_budget(500, now) == 500 // (22 * 4)
    assert odds_api_run_budget(500, dt.datetime(2026, 12, 31, tzinfo=dt.timezone.utc)) == 500 // 4
    assert odds_api_run_budget(2, now) == 0
    ss, calls, _ = _odds_api_stub(monkeypatch, remaining=2, kickoffs={"a": now + dt.timedelta(hours=3)})
    assert ss.fetch_the_odds_api_references(api_key="k", sports=["a"], now=now) == []
    assert [kind for _, kind in calls] == ["events"]  # an exhausted month spends nothing


def test_retry_keeps_newer_concurrent_quotes_without_reviving_old_rows(isolated):
    def at(minutes):
        return (NOW + dt.timedelta(minutes=minutes)).isoformat()

    fresh = quote(fetched_utc=at(-2), x12=[1.5, 4, 6])
    other = quote(home="Added by light worker", fetched_utc=at(-2))
    started = quote(home="Started", kickoff_utc=at(-1), fetched_utc=at(-2))
    saved = quote(fetched_utc=at(-4), x12=[1.6, 4, 6])
    added_by_full = quote(home="Full fetch only", fetched_utc=at(-4))
    latest = {"generated_utc": at(-1), "full_utc": at(-180), "references": [
        fresh, other, started, quote(home="Gone before collection started", fetched_utc=at(-8)),
    ]}
    candidate = {"generated_utc": at(-3), "full_utc": at(-3), "references": [saved, added_by_full]}
    (isolated / "references.json").write_text(json.dumps(latest))
    backup = isolated / "backup"
    backup.mkdir()
    (backup / "references.json").write_text(json.dumps(candidate))
    (backup / "fetch_log.json").write_text(json.dumps({"started_utc": at(-5)}))
    fgo.reconcile_refresh(backup, now=NOW)
    result = json.loads((isolated / "references.json").read_text())
    assert result == {"generated_utc": at(-1), "full_utc": at(-3), "references": [fresh, added_by_full, other]}


def test_light_refresh_does_not_overwrite_newer_quote(isolated, monkeypatch):
    fresh = quote(fetched_utc=(NOW - dt.timedelta(minutes=1)).isoformat())
    stale = quote(x12=[1.5, 4, 6])
    isolated.joinpath("references.json").write_text(json.dumps({"references": [fresh], "full_utc": RECENT}))
    monkeypatch.setattr(fgo, "smarkets", lambda **_: [stale])
    monkeypatch.setattr(fgo, "matchbook", lambda **_: [])
    assert fgo.light(2) is True
    result = json.loads(isolated.joinpath("references.json").read_text())
    assert result["references"] == [fresh]


def test_light_cli_propagates_empty_snapshot_failure(isolated, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["fetch_global_odds.py", "--light", "8"])
    monkeypatch.setattr(fgo, "smarkets", lambda **_: [])
    monkeypatch.setattr(fgo, "matchbook", lambda **_: [])
    assert fgo.main() == 1
    assert not (isolated / "references.json").exists()
    assert fgo.LOG["refresh_status"] == "no_usable_quotes_snapshot_preserved"


def test_light_without_fixtures_in_window_is_not_a_failure(isolated, monkeypatch):
    later = quote(kickoff_utc=(NOW + dt.timedelta(hours=10)).isoformat())
    snapshot = json.dumps({"references": [later], "full_utc": RECENT})
    isolated.joinpath("references.json").write_text(snapshot)
    monkeypatch.setattr(sys, "argv", ["fetch_global_odds.py", "--light", "4"])
    monkeypatch.setattr(fgo, "smarkets", lambda **_: [])
    monkeypatch.setattr(fgo, "matchbook", lambda **_: [])
    assert fgo.main() == 0
    assert isolated.joinpath("references.json").read_text() == snapshot
    assert not (isolated / "fetch_log.json").exists()
    assert fgo.LOG["refresh_status"] == "no_fixtures_in_window"


def test_light_replay_respects_fixture_set_of_a_newer_full_run(isolated):
    def at(minutes):
        return (NOW + dt.timedelta(minutes=minutes)).isoformat()

    current = quote(home="Current full only", fetched_utc=at(-3))
    closed = quote(home="Removed by full", fetched_utc=at(-8))
    later = quote(home="New price after full", fetched_utc=at(-2))
    full = {"generated_utc": at(-3), "full_utc": at(-3), "references": [current]}
    light = {"generated_utc": at(-1), "full_utc": at(-50), "references": [closed, later]}
    (isolated / "references.json").write_text(json.dumps(full))
    backup = isolated / "backup"
    backup.mkdir()
    (backup / "references.json").write_text(json.dumps(light))
    (backup / "fetch_log.json").write_text(json.dumps({"started_utc": at(-9)}))
    fgo.reconcile_refresh(backup, now=NOW)
    assert json.loads((isolated / "references.json").read_text()) == {
        "generated_utc": at(-1), "full_utc": at(-3), "references": [current, later],
    }


def test_only_season_cli_fetches_requested_season(isolated, monkeypatch):
    calls: list[str | None] = []
    monkeypatch.setattr(fgo, "fetch_season_history", lambda season=None: calls.append(season) or 22)
    monkeypatch.setattr(fgo, "fetch_new_league_history", lambda: pytest.fail("new leagues not expected"))
    monkeypatch.setattr(sys, "argv", ["fetch_global_odds.py", "--only-season", "2526"])
    assert fgo.main() == 0
    assert calls == ["2526"]

    monkeypatch.setattr(sys, "argv", ["fetch_global_odds.py", "--only-season", "bad"])
    with pytest.raises(SystemExit):
        fgo.main()


@pytest.mark.parametrize("updated", ["2026-12-16T09:30:00Z", "2026-12-16T08:00:00Z", None, "invalid",
                                     "2026-12-16T12:01:00Z"])
def test_odds_api_does_not_publish_invalid_or_old_book_quotes(updated):
    from quantfoot.data.sharp_sources import parse_the_odds_api_events

    now = "2026-12-16T12:00:00Z"
    assert parse_the_odds_api_events([odds_api_event(updated)], fetched_utc=now) == []


def odds_api_event(updated):
    return {"home_team": "Crewe Alexandra", "away_team": "Salford City",
            "commence_time": "2026-12-16T17:00:00Z", "sport_title": "EFL League Two",
            "bookmakers": [{"key": "pinnacle", "last_update": updated, "markets": [
                {"key": "h2h", "outcomes": [{"name": "Crewe Alexandra", "price": 2.4},
                                           {"name": "Draw", "price": 3.4},
                                           {"name": "Salford City", "price": 2.8}]}]}]}


def test_odds_api_recheck_uses_revision_not_download_age(tmp_path):
    from argparse import Namespace

    import gunun_maclari as daily
    from quantfoot.data.sharp_sources import parse_the_odds_api_events
    from quantfoot.markets.nesine_deger import value_bets

    received = "2026-12-16T12:00:00Z"
    row = parse_the_odds_api_events([odds_api_event("2026-12-16T10:01:00Z")], fetched_utc=received)[0]
    assert row["fetched_utc"] == received  # receipt stays auditable and does not become the earlier revision
    now = dt.datetime.fromisoformat("2026-12-16T12:02:00+00:00")
    b = {"home": row["home"], "away": row["away"], "league": row["league"],
         "kickoff_utc": row["kickoff_utc"], "odds": {"MS X": 3.85}}
    assert value_bets([b], [row], now=now) == []
    path = tmp_path / "refs.json"
    path.write_text(json.dumps({"references": [{k: v for k, v in row.items() if k != "kickoff"}]}), encoding="utf8")
    ctx = daily.Ctx(Namespace(referans=str(path), en_fazla=None), now, now.date())
    with pytest.raises(RuntimeError):
        daily.st_mac_listesi(ctx)
    assert not ctx.matches


def test_odds_api_old_goal_quote_does_not_inherit_fresh_1x2():
    from quantfoot.data.sharp_sources import parse_the_odds_api_events

    e = odds_api_event("2026-12-16T11:50:00Z")
    e["bookmakers"][0]["markets"].append({"key": "totals", "last_update": "2026-12-16T08:00:00Z",
        "outcomes": [{"name": "Over", "point": 2.5, "price": 1.9}, {"name": "Under", "point": 2.5, "price": 1.9}]})
    [row] = parse_the_odds_api_events([e], fetched_utc="2026-12-16T12:00:00Z")
    assert row["ou"] is None and row["markets"] == {}


@pytest.mark.parametrize(("day", "clock", "expected"), [
    ("16/12/2026", "", None), ("29/03/2026", "00:30", "2026-03-29T00:30:00+00:00"),
    ("29/03/2026", "01:30", None), ("25/10/2026", "01:30", None),
])
def test_football_data_kickoff_requires_unambiguous_source_time(day, clock, expected):
    assert fgo._fd_kickoff(day, clock) == expected


def test_odds_api_does_not_reuse_freshly_written_cache_with_stale_quotes(tmp_path, monkeypatch):
    from quantfoot.data import sharp_sources as ss

    row = ss.parse_the_odds_api_events(
        [odds_api_event("2026-12-16T10:01:00Z")], fetched_utc="2026-12-16T12:00:00Z",
    )[0]
    row.pop("kickoff")
    (tmp_path / "the_odds_api_a.json").write_text(json.dumps([row]), encoding="utf-8")
    monkeypatch.setattr(ss.requests, "get", lambda *_a, **_k: SimpleNamespace(status_code=200, headers={},
                                                                              json=lambda: []))
    assert ss.fetch_the_odds_api_references(api_key="mock", sports=["a"], cache_dir=tmp_path, max_credits=0,
                                           now=dt.datetime.fromisoformat("2026-12-16T12:02:00+00:00")) == []


def test_matchbook_drops_unbalanced_books_and_excluded_events(monkeypatch):
    def event(label, prices, **meta):
        home, away = label.split(" vs ")
        runners = [{"name": n, "prices": [{"side": side, "decimal-odds": p} for side in ("back", "lay")]}
                   for n, p in zip((home, "Draw", away), prices)]
        return {"name": label, "start": KO, "markets": [{"market-type": "one_x_two", "runners": runners}], **meta}
    events = [event("Men Home vs Men Away", (2.1, 3.4, 3.6)),
              event("Poor Home vs Poor Away", (5.0, 5.0, 5.0)),
              event("Excluded Home vs Excluded Away", (2.1, 3.4, 3.6), gender="women")]
    monkeypatch.setattr(fgo, "_get", lambda *a, **k: SimpleNamespace(status_code=200,
                                                                    json=lambda: {"events": events, "total": 3}))
    assert [row["home"] for row in fgo.matchbook()] == ["Men Home"]
