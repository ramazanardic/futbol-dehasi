"""Keskin referanslar: Matchbook orta fiyatı, Asya handikapı ve yarı/gol pazarları, Smarkets beraberlikte iade."""

from __future__ import annotations

import datetime as dt
from types import SimpleNamespace

import pytest

import fetch_global_odds as fgo
from quantfoot.markets.nesine_uyari import direct_fair

NOW = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
KO = (NOW + dt.timedelta(hours=3)).isoformat().replace("+00:00", "Z")


@pytest.fixture(autouse=True)
def _fixed_clock(freeze_module_clock, monkeypatch):
    freeze_module_clock(fgo, NOW)
    monkeypatch.setattr(fgo, "LOG", {"counts": {}, "errors": [], "samples": {}})
    monkeypatch.setattr(fgo, "_time_left", lambda: 500.0)


def runner(name, back, lay, **extra):
    """Normal exchange book: the lay odds are a tick above the back odds."""
    return {"name": name, "prices": [{"side": "back", "decimal-odds": back}, {"side": "lay", "decimal-odds": lay}], **extra}


def market(mtype, name, runners, **extra):
    return {"market-type": mtype, "name": name, "runners": runners, **extra}


def mb_event(markets, name="Alpha FC vs Beta United"):
    return {"name": name, "start": KO, "markets": markets}


def stub_matchbook(monkeypatch, events):
    monkeypatch.setattr(fgo, "_get", lambda *a, **k: SimpleNamespace(
        status_code=200, json=lambda: {"events": events, "total": len(events)}))


ONE_X_TWO = market("one_x_two", "Match Odds", [runner("Alpha FC", 2.10, 2.12), runner("Draw", 3.40, 3.45),
                                                runner("Beta United", 3.75, 3.80)])


def test_matchbook_mid_reads_lay_as_lower_bound():
    mid, spread = fgo._mb_mid(runner("Alpha FC", 2.0, 2.04))
    assert 1 / 2.04 < mid < 1 / 2.0
    assert spread == pytest.approx(1 / 2.0 - 1 / 2.04)
    assert fgo._mb_mid({"name": "x", "prices": [{"side": "back", "decimal-odds": 2.0}]}) is None


def test_matchbook_normal_book_now_yields_a_reference(monkeypatch):
    """Back below lay is every normal book; the old bound order rejected all of them (0 references a day)."""
    stub_matchbook(monkeypatch, [mb_event([ONE_X_TWO])])
    refs = fgo.matchbook()
    assert len(refs) == 1
    x12 = refs[0]["x12"]
    assert sum(1 / o for o in x12) == pytest.approx(1.0, abs=1e-3)  # margin-free
    assert x12[0] < x12[2]


def test_matchbook_collects_handicap_goal_and_half_markets(monkeypatch):
    markets = [
        ONE_X_TWO,
        market("total", "Total", [runner("Over 2.5", 1.95, 1.98), runner("Under 2.5", 2.02, 2.06)], handicap=2.5),
        market("total", "Total", [runner("Over 1.5", 1.36, 1.38), runner("Under 1.5", 3.70, 3.80)], handicap=1.5),
        market("total", "1st Half Total", [runner("Over 0.5", 1.42, 1.44), runner("Under 0.5", 3.25, 3.35)],
               handicap=0.5),
        market("total", "Home Team Total Goals", [runner("Over 1.5", 2.6, 2.64), runner("Under 1.5", 1.6, 1.62)],
               handicap=1.5),
        market("other", "Half-time Result", [runner("Alpha FC", 2.80, 2.86), runner("Draw", 2.20, 2.24),
                                             runner("Beta United", 4.40, 4.50)]),
        market("both_to_score", "Both Teams To Score", [runner("Yes", 1.80, 1.83), runner("No", 2.18, 2.22)]),
        market("handicap", "Handicap", [runner("Alpha FC -1.0", 3.00, 3.05, handicap=-1.0),
                                        runner("Beta United +1.0", 1.48, 1.50, handicap=1.0)]),
        market("handicap", "Handicap", [runner("Alpha FC -0.25", 1.95, 1.98, handicap=-0.25),
                                        runner("Beta United +0.25", 1.98, 2.02, handicap=0.25)]),
    ]
    stub_matchbook(monkeypatch, [mb_event(markets)])
    ref = fgo.matchbook()[0]
    assert ref["ou"][0] == 2.5 and ref["ou"][1][0] < ref["ou"][1][1]
    assert ref["ah"][0] == -0.25  # the line closest to even money is the main line
    assert sum(1 / o for o in ref["ah"][1]) == pytest.approx(1.0, abs=1e-3)
    assert "Over/under 2.5" in ref["markets"] and "Home Team Total Goals" not in str(ref["markets"])
    fair = direct_fair(ref)
    assert fair["İY 1"] > fair["İY 2"] and sum(fair[k] for k in ("İY 1", "İY X", "İY 2")) == pytest.approx(1.0)
    assert fair["İY 0.5 Üst"] > 0.6 and fair["1.5 Üst"] > 0.7
    assert fair["KG Var"] + fair["KG Yok"] == pytest.approx(1.0)
    assert fgo.LOG["counts"]["matchbook_references_ah"] == 1


def test_matchbook_rejects_mismatched_handicap_pair_and_thin_books(monkeypatch):
    markets = [
        ONE_X_TWO,
        market("handicap", "Handicap", [runner("Alpha FC -0.5", 2.0, 2.02, handicap=-0.5),
                                        runner("Beta United +0.75", 1.9, 1.92, handicap=0.75)]),
        market("other", "Half-time Result", [runner("Alpha FC", 2.5, 3.2), runner("Draw", 2.2, 2.24),
                                             runner("Beta United", 4.4, 4.5)]),  # 9-point spread: not a price
    ]
    stub_matchbook(monkeypatch, [mb_event(markets)])
    ref = fgo.matchbook()[0]
    assert "ah" not in ref and "markets" not in ref


def test_matchbook_half_time_full_time_labels_use_home_draw_away():
    names = [f"{a}/{b}" for a in ("Alpha FC", "Draw", "Beta United") for b in ("Alpha FC", "Draw", "Beta United")]
    probs = [0.30, 0.04, 0.02, 0.14, 0.12, 0.09, 0.04, 0.05, 0.20]
    runners = [runner(n, round(1 / p, 2), round(1 / p * 1.008, 2)) for n, p in zip(names, probs)]
    ref = fgo.matchbook_record(mb_event([ONE_X_TWO, market("half_time_full_time", "Half Time/Full Time", runners)]),
                               NOW)
    htft = ref["markets"]["Half-time/full-time"]
    assert {k.split("|")[0] for k in htft} == {f"{a}_{b}" for a in ("HOME", "DRAW", "AWAY")
                                                 for b in ("HOME", "DRAW", "AWAY")}
    assert sum(htft.values()) == pytest.approx(1.0, abs=1e-3)


def test_matchbook_side_prefers_the_longer_matching_team_name():
    assert fgo._mb_side("Real Sociedad +0.5", "Real", "Real Sociedad") == "AWAY"
    assert fgo._mb_side("Real -0.5", "Real", "Real Sociedad") == "HOME"
    assert fgo._mb_side("The Draw", "A", "B") == "DRAW"


def test_smarkets_draw_no_bet_becomes_asian_handicap_zero(monkeypatch):
    ko = (NOW + dt.timedelta(hours=2)).strftime("%Y-%m-%dT%H:%M:%SZ")
    contracts = [("c1", "100", "HOME", 4900, 5000), ("c2", "100", "DRAW", 2800, 2900), ("c3", "100", "AWAY", 2200, 2300),
                 ("d1", "200", "HOME", 6800, 6900), ("d2", "200", "AWAY", 3100, 3200)]

    def fake_get(url: str, **params):
        if "/events/" in url and "/markets/" not in url:
            events = [{"id": "10", "name": "Alpha vs Beta", "start_datetime": ko, "parent_id": "1"}]
            return SimpleNamespace(status_code=200,
                                   json=lambda: {"events": events if params.get("start_datetime_min") else []})
        if "/events/" in url and "/markets/" in url:
            return SimpleNamespace(status_code=200, json=lambda: {"markets": [
                {"id": "100", "event_id": "10", "name": "Full-time result", "market_type": {"name": "WINNER_3_WAY"}},
                {"id": "200", "event_id": "10", "name": "Draw No Bet", "market_type": {"name": "WINNER_DNB"}}]})
        if "/quotes/" in url:
            return SimpleNamespace(status_code=200, json=lambda: {
                cid: {"bids": [{"price": bid}], "offers": [{"price": offer}]} for cid, _, _, bid, offer in contracts})
        if "/contracts/" in url:
            return SimpleNamespace(status_code=200, json=lambda: {"contracts": [
                {"id": cid, "market_id": mid, "contract_type": {"name": kind}, "name": kind.title()}
                for cid, mid, kind, _, _ in contracts]})
        return SimpleNamespace(status_code=404, json=lambda: {})

    monkeypatch.setattr(fgo, "_get", fake_get)
    ref = fgo.smarkets(window_hours=4)[0]
    line, (home, away) = ref["ah"]
    assert line == 0.0 and home < away
    assert 1 / home + 1 / away == pytest.approx(1.0, abs=1e-3)
    assert fgo.LOG["counts"]["smarkets_references_ah"] == 1


def _odds_api(monkeypatch, *, remaining, n_leagues):
    from quantfoot.data import sharp_sources as ss

    seen = []
    ko = (NOW + dt.timedelta(hours=3)).isoformat().replace("+00:00", "Z")
    upd = (NOW - dt.timedelta(minutes=5)).isoformat().replace("+00:00", "Z")

    def fake_get(url, params=None, timeout=None):
        sport = url.split("/sports/")[1].split("/")[0]
        event = {"id": sport, "sport_title": sport, "commence_time": ko, "home_team": f"{sport} H",
                 "away_team": f"{sport} A", "bookmakers": [{"key": "pinnacle", "last_update": upd, "markets": [
                     {"key": "h2h", "outcomes": [{"name": f"{sport} H", "price": 2.0}, {"name": "Draw", "price": 3.5},
                                                 {"name": f"{sport} A", "price": 3.9}]},
                     {"key": "spreads", "outcomes": [{"name": f"{sport} H", "price": 1.93, "point": -0.25},
                                                     {"name": f"{sport} A", "price": 1.97, "point": 0.25}]}]}]}
        if url.endswith("/odds"):
            seen.append(params["markets"])
        return SimpleNamespace(status_code=200, headers={"x-requests-remaining": str(remaining)},
                               json=lambda: [event])

    monkeypatch.setattr(ss.requests, "get", fake_get)
    return ss, seen, [f"s{i}" for i in range(n_leagues)]


def test_odds_api_adds_asian_handicap_only_when_budget_covers_every_league(monkeypatch):
    ss, seen, sports = _odds_api(monkeypatch, remaining=19000, n_leagues=3)
    usage: dict = {}
    refs = ss.fetch_the_odds_api_references(api_key="k", sports=sports, now=NOW, max_credits=9, usage=usage)
    assert seen == ["h2h,totals,spreads"] * 3 and usage["markets"] == "h2h,totals,spreads"
    assert all(r["ah"] == [-0.25, [1.93, 1.97]] for r in refs)

    ss, seen, sports = _odds_api(monkeypatch, remaining=19000, n_leagues=3)
    ss.fetch_the_odds_api_references(api_key="k", sports=sports, now=NOW, max_credits=8)
    assert seen == ["h2h,totals"] * 3  # free-plan budget: 1X2 and totals for every league first


@pytest.mark.parametrize("raw, line", [(-0.5, -0.5), ("+1.0", 1.0), ("-0.0/0.5", -0.25), ("+0.5/1.0", 0.75),
                                       ("Al Diriyah -0.5/1.0", -0.75), ("", None), (None, None)])
def test_matchbook_parses_split_asian_lines(raw, line):
    assert fgo._mb_parse_line(raw) == line


def test_matchbook_live_feed_shape_17_dec(monkeypatch):
    """Prices read from Matchbook's public feed on 17 Dec (Al-Khaleej v Al Diriyah): lay above back on every runner."""
    home, away = "Al-Khaleej Saihat", "Al Diriyah"
    ev = mb_event([
        market("one_x_two", "Match Odds", [runner(home, 2.80, 3.10), runner(away, 2.38, 2.62),
                                           runner("Draw", 3.60, 4.10)]),
        market("other", "Half-time Result", [runner(home, 3.35, 3.75), runner(away, 2.94, 3.25),
                                             runner("Draw", 2.40, 2.66)]),
        market("handicap", "Handicap", [runner(f"{home} -0.0/0.5", 2.46, 2.70, handicap="-0.0/0.5"),
                                        runner(f"{away} +0.0/0.5", 1.59, 1.69, handicap="+0.0/0.5")], handicap=-0.25),
        market("handicap", "Handicap", [runner(f"{home} +0.0/0.5", 1.79, 1.97, handicap="+0.0/0.5"),
                                        runner(f"{away} -0.0/0.5", 2.04, 2.26, handicap="-0.0/0.5")], handicap=0.25),
    ], name=f"{home} vs {away}")
    stub_matchbook(monkeypatch, [ev])
    ref = fgo.matchbook()[0]
    assert ref["x12"][1] > ref["x12"][0] > ref["x12"][2]  # draw longest, away favourite
    assert ref["ah"][0] == -0.25  # the +0.25 book is closer to even money but its 5-point spread is not a price
    assert direct_fair(ref) == {}  # half-time draw at 2.40/2.66 is a 4.1-point spread: too thin to be a reference
