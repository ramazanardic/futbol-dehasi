"""ESPN research layer: regular starters, absences, staleness guard, table labels (offline, synthetic data)."""

import datetime as dt

import pytest

from quantfoot.data import match_research as mr


@pytest.fixture(autouse=True)
def _offline_espn(monkeypatch):
    """research() also pulls roster/news/team-stat endpoints; keep every test off the network."""
    monkeypatch.setattr(mr, "_get", lambda *a, **k: None)


def _roster(team_id, players):
    return {"team": {"id": team_id}, "roster": [{"starter": True, "athlete": {"id": pid, "displayName": f"P{pid}"},
                                                  "position": {"abbreviation": pos}} for pid, pos in players]}


XI = [(str(i), "G" if i == 1 else "M") for i in range(1, 12)]


def _fake_summaries(today_xi):
    past = {str(100 + k): {"rosters": [_roster("7", XI)]} for k in range(5)}
    games = [{"id": str(100 + k), "gameResult": "W", "score": "1-0", "atVs": "vs", "opponent": {"displayName": "X"},
              "gameDate": f"2026-11-{10 + k:02d}T18:00Z"} for k in range(5)]
    today = {
        "header": {"league": {"slug": "bra.1"}, "competitions": [{"date": "2026-11-19T18:00Z", "competitors": [
            {"homeAway": "home", "team": {"id": "7"}}, {"homeAway": "away", "team": {"id": "8"}}]}]},
        "lastFiveGames": [{"team": {"id": "7", "displayName": "Home FC"}, "events": games}],
        "leaders": [{"team": {"id": "7"}, "leaders": [{"name": "goalsLeaders", "leaders": [
            {"displayValue": "G: 9", "athlete": {"id": "11", "displayName": "P11"}}]}]}],
        "standings": {"groups": [{"standings": {"entries": [
            {"id": str(t), "stats": [{"name": "rank", "value": t}, {"name": "points", "value": 40 - t}, {"name": "gamesPlayed", "value": 30}]}
            for t in range(1, 21)]}}]},
        "rosters": [_roster("7", today_xi)],
    }
    return {"999": today, **past}


def test_absent_goalkeeper_and_top_scorer_are_flagged(monkeypatch, freeze_module_clock):
    xi = [("1b", "G")] + [(str(i), "M") for i in range(2, 11)] + [("12", "F")]  # keeper 1 and scorer 11 out
    data = _fake_summaries(xi)
    monkeypatch.setattr(mr, "_summary", lambda eid: data.get(eid))
    res = mr.research("999")
    home = res["teams"]["home"]
    assert home["form"] == "WWWWW" and home["rest_days"] == 5.0
    assert home["lineup_announced"] and home["goalkeeper_changed"] and home["top_scorer_missing"]
    assert {p["id"] for p in home["missing_regulars"]} == {"1", "11"}
    now = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
    freeze_module_clock(mr, now)
    old_price = now - dt.timedelta(hours=3)
    flags = mr.staleness_flags(res, old_price)
    assert any("kaleci" in f for f in flags) and flags[-1].startswith("global fiyat")
    assert not mr.staleness_flags(res, now)[-1].startswith("global fiyat")


def test_full_regular_lineup_raises_nothing(monkeypatch):
    data = _fake_summaries(XI)
    monkeypatch.setattr(mr, "_summary", lambda eid: data.get(eid))
    res = mr.research("999")
    assert res["teams"]["home"]["missing_regulars"] == []
    assert mr.staleness_flags(res, dt.datetime(2026, 1, 1, tzinfo=dt.timezone.utc)) == []


def test_motivation_only_for_domestic_leagues():
    rec = {"table": {"rank": 18, "size": 20, "points": 30}}
    assert "küme hattı" in mr.motivation(rec, "bra.1")
    assert mr.motivation({"table": {"rank": 2, "size": 20, "points": 70}}, "eng.1").startswith("2./20 (zirve")
    assert mr.motivation(rec, "uefa.wchampions") is None


def test_fpl_availability_marks_key_players(monkeypatch):
    feed = {"teams": [{"id": 1, "name": "Arsenal"}],
            "elements": [{"team": 1, "web_name": "Saka", "status": "i", "starts": 10, "chance_of_playing_next_round": 0,
                          "news": "Thigh", "goals_scored": 5},
                         {"team": 1, "web_name": "Kid", "status": "d", "starts": 1, "chance_of_playing_next_round": 75,
                          "news": "Knock", "goals_scored": 0},
                         {"team": 1, "web_name": "Fit", "status": "a", "starts": 12}]}
    mr.fpl_availability.cache_clear()
    monkeypatch.setattr(mr, "_get", lambda url, **p: feed)
    a = mr.fpl_availability()["Arsenal"]
    mr.fpl_availability.cache_clear()
    assert [(p["name"], p["status"], p["key"]) for p in a] == [("Saka", "sakat", True), ("Kid", "şüpheli", False)]


def test_team_profile_and_stats(monkeypatch):
    def ath(name, pos, **st):
        return {"displayName": name, "position": {"abbreviation": pos},
                "statistics": {"splits": {"categories": [{"stats": [{"name": k, "value": v} for k, v in st.items()]}]}}}
    roster = {"athletes": [ath("Keeper", "G", appearances=30, saves=90, goalsConceded=30),
                           ath("Striker", "F", appearances=30, totalGoals=12, goalAssists=2, yellowCards=5),
                           ath("Playmaker", "M", appearances=28, totalGoals=3, goalAssists=9)]}
    stats = {"splits": {"categories": [{"stats": [{"name": "appearances", "value": 30}, {"name": "totalShots", "value": 450},
                                                  {"name": "possessionPct", "value": 55.2}, {"name": "passPct", "value": 0.86},
                                                  {"name": "avgExpectedGoals", "value": 1.57}]}]}}
    monkeypatch.setattr(mr, "_get", lambda url, **p: roster if url.endswith("/roster") else stats)
    mr.team_profile.cache_clear(); mr.team_stats.cache_clear()
    prof = mr.team_profile("bra.1", "1")
    assert prof["top_scorers"][0]["name"] == "Striker" and prof["top_assists"][0]["name"] == "Playmaker"
    assert prof["goalkeeper"]["save_pct"] == 0.75 and prof["goalkeeper"]["conceded_per_game"] == 1.0
    assert [p["name"] for p in prof["cards"]] == ["Striker"]
    ts = mr.team_stats("bra.1", 2026, "1")
    assert ts == {"Topla oynama": "%55.2", "Şut": "15.0 / maç", "xG (beklenen gol)": "1.57", "Pas isabeti": "%86"}
    mr.team_profile.cache_clear(); mr.team_stats.cache_clear()


def test_likely_absentees_from_recent_squads():
    def sq(starters, bench=(), red=()):
        d = {p: {"name": p, "starter": True, "pos": "M", "red": int(p in red)} for p in starters}
        d.update({p: {"name": p, "starter": False, "pos": "M", "red": 0} for p in bench})
        return d
    base = [f"p{i}" for i in range(11)]
    squads = [sq(base), sq(base), sq(base), sq(base[1:], bench=["x"]), sq(base[2:] + ["y"], red=["p5"])]
    out = {x["name"]: x["reason"] for x in mr.likely_absentees(squads)}
    assert out["p0"].startswith("son 2 maçta")      # missing from the last two squads
    assert out["p1"].startswith("son 1 maçta")      # missing from the latest squad only
    assert "kırmızı" in out["p5"]                    # sent off in the latest game
    assert "p2" not in out
    rotation = squads[:4] + [sq(["a", "b", "c", "d", "e"] + base[5:])]
    assert all("rotasyon" in r for n, r in ((x["name"], x["reason"]) for x in mr.likely_absentees(rotation)) if n in base[1:5])


def test_team_news_keeps_only_injury_and_suspension_headlines(monkeypatch):
    feed = {"articles": [{"headline": "Star ruled out for six weeks with hamstring injury"},
                         {"headline": "Club announces new kit", "description": "Fans react"},
                         {"headline": "Defender banned for two games after red card"}]}
    mr.team_news.cache_clear()
    monkeypatch.setattr(mr, "_get", lambda url, **p: feed)
    assert mr._NEWS_RE.search("Two-match ban for striker") and not mr._NEWS_RE.search("Banana kit launch")
    assert mr.team_news("eng.1", "1") == ["Star ruled out for six weeks with hamstring injury",
                                          "Defender banned for two games after red card"]
    mr.team_news.cache_clear()


def test_repeated_or_partial_current_xi_does_not_report_player_absences(monkeypatch):
    data = _fake_summaries([*XI[:10], XI[0]])
    monkeypatch.setattr(mr, "_summary", data.get)
    home = mr.research("999")["teams"]["home"]
    assert not home["lineup_announced"]
    assert not home.get("top_scorer_missing")
    assert not home.get("goalkeeper_changed")


def test_partial_historical_xi_is_not_regular_starter_evidence(monkeypatch):
    data = _fake_summaries([("12", "G"), *XI[1:]])
    for eid in ("100", "101"):
        data[eid]["rosters"] = [_roster("7", [XI[0]])]
    monkeypatch.setattr(mr, "_summary", data.get)
    home = mr.research("999")["teams"]["home"]
    assert home["lineup_announced"]
    assert home["lineup_evidence"]["valid_historical_xis"] == 3
    assert not home["goalkeeper_changed"]
    assert home["regulars"] == []


def test_defensive_midfield_counts_as_midfield():
    from quantfoot.data.match_research import _pos_group
    assert [_pos_group(x) for x in ("DM", "DMF", "D", "CB")] == ["M", "M", "D", "D"]
