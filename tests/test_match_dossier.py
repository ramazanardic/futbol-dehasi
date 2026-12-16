import datetime as dt
import json

from quantfoot.data import match_dossier as md

UTC = dt.timezone.utc


def _fx(fid, home, away, hid, aid, when, league="Premier League", lid=39):
    return {"fixture": {"id": fid, "date": when, "referee": "Peter Bankes", "status": {"short": "NS"},
                        "venue": {"name": "Etihad", "city": "Manchester"}},
            "league": {"id": lid, "name": league, "country": "England", "round": "R11"},
            "teams": {"home": {"id": hid, "name": home}, "away": {"id": aid, "name": away}}}


def test_find_fixture_prefers_senior_team_over_youth():
    fixtures = [_fx(1, "Genclerbirligi U19", "Gaziantep U19", 1, 2, "2026-11-21T10:00:00+00:00"),
                _fx(2, "Gençlerbirliği S.K.", "Gaziantep FK", 3, 4, "2026-11-21T10:30:00+00:00")]
    assert md.find_fixture(fixtures, "Gençlerbirliği", "Gaziantep")["fixture"]["id"] == 2
    assert md.find_fixture(fixtures, "Genclerbirligi U19", "Gaziantep U19")["fixture"]["id"] == 1
    assert md.find_fixture(fixtures, "Real Madrid", "Barcelona") is None


def test_rest_and_congestion_counts_all_competitions():
    ko = dt.datetime(2026, 11, 21, 15, tzinfo=UTC)
    sched = [(ko - dt.timedelta(days=3), "UEFA Europa League", 10), (ko - dt.timedelta(days=7), "Premier League", 11),
             (ko - dt.timedelta(days=10), "League Cup", 12), (ko - dt.timedelta(days=13), "Premier League", 13),
             (ko, "Premier League", 99), (ko + dt.timedelta(days=3), "UEFA Europa League", 14)]
    rc = md.rest_and_congestion(sched, ko, 99)
    assert rc["rest_days"] == 3.0 and rc["last_competition"] == "UEFA Europa League"
    assert rc["matches_last_window"] == 4 and rc["days_to_next"] == 3.0
    flags = md.schedule_flags("City", rc)
    assert len(flags) == 3


def test_team_schedule_from_fixtures_by_day():
    by_day = {dt.date(2026, 11, 20): [_fx(5, "City", "X", 50, 7, "2026-11-20T19:00:00+00:00", "Cup", 2)],
              dt.date(2026, 11, 21): [_fx(6, "Y", "City", 8, 50, "2026-11-21T15:00:00+00:00")]}
    s = md.team_schedule(by_day, 50)
    assert [x[2] for x in s] == [5, 6]


def _odds_resp():
    def book(name, h, d, a, o, u):
        return {"name": name, "bets": [
            {"name": "Match Winner", "values": [{"value": "Home", "odd": str(h)}, {"value": "Draw", "odd": str(d)},
                                                {"value": "Away", "odd": str(a)}]},
            {"name": "Goals Over/Under", "values": [{"value": "Over 2.5", "odd": str(o)}, {"value": "Under 2.5", "odd": str(u)}]}]}
    return [{"update": "2026-11-21T09:00:00+00:00",
             "bookmakers": [book("Pinnacle", 2.0, 3.6, 4.2, 1.9, 2.0), book("Bet365", 1.95, 3.5, 4.5, 1.83, 1.95)]}]


def test_summarize_odds_sharp_vs_soft():
    o = md.summarize_odds(_odds_resp())
    m = o["1X2"]
    assert m["sharp_book"] == "Pinnacle"
    assert abs(sum(m["fair"]) - 1) < 1e-3
    assert m["best_soft"] == [1.95, 3.5, 4.5]
    assert abs(m["best_soft_ev"][2] - (m["fair"][2] * 4.5 - 1)) < 2e-4
    assert o["2.5"]["fair"][0] > 0.5


def test_odds_movement_flag():
    a = {"update": "2026-11-21T09:00:00+00:00", "1X2": {"sharp_book": "Pinnacle", "fair": [0.50, 0.27, 0.23]}}
    b = {"update": "2026-11-21T10:00:00+00:00", "1X2": {"sharp_book": "Pinnacle", "fair": [0.45, 0.28, 0.27]}}
    mv = md.odds_movement([a, b])
    assert mv["delta_fair"][0] == -0.05 and "1" in mv["flag"]
    assert md.odds_movement([a]) is None


def test_referee_profile_vs_league():
    rows = [{"Referee": "P Bankes", "HY": "4", "AY": "3", "HR": "0", "AR": "0", "HF": "12", "AF": "11", "FTHG": "1", "FTAG": "1"}] * 6
    rows += [{"Referee": "M Oliver", "HY": "1", "AY": "1", "HR": "0", "AR": "0", "HF": "9", "AF": "9", "FTHG": "2", "FTAG": "1"}] * 10
    prof = md.referee_profile(rows, "Peter Bankes")
    assert prof["matches"] == 6 and prof["yellow"] == 7.0 and "Kartçı" in prof["flag"]
    assert md.referee_profile(rows, "") is None


def test_summarize_injuries_and_prediction():
    inj = [{"player": {"name": "A", "type": "Missing Fixture", "reason": "Knee"}, "team": {"id": 1}},
           {"player": {"name": "B", "type": "Questionable", "reason": "Knock"}, "team": {"id": 2}}]
    out = md.summarize_injuries(inj, 1, 2)
    assert out["home"][0]["player"] == "A" and out["away"][0]["type"] == "Questionable"
    pred = [{"predictions": {"advice": "x"}, "comparison": {}, "h2h": [],
             "teams": {"home": {"last_5": {"form": "40%", "goals": {"for": {"average": "1.6"}, "against": {"average": "1.0"}}},
                                "league": {"form": "WWL"}}, "away": {}}}]
    p = md.summarize_prediction(pred)
    assert p["home"]["last5_goals_for"] == "1.6" and p["home"]["league_form"] == "WWL"


def test_build_dossier_offline_with_fake_fetch(tmp_path, monkeypatch):
    calls = []
    fx = _fx(77, "Manchester City", "Fulham", 50, 36, "2026-11-21T12:30:00+00:00")
    prev = _fx(70, "Real Madrid", "Manchester City", 541, 50, "2026-11-18T20:00:00+00:00", "UEFA Champions League", 2)

    prev["fixture"]["status"]["short"] = "FT"

    def fake(url, params, headers):
        calls.append((url, dict(params)))
        if url.endswith("/fixtures") and params.get("date") == "2026-11-21":
            return 200, {"errors": [], "response": [fx]}
        if url.endswith("/fixtures") and params.get("date") == "2026-11-20":
            return 200, {"errors": [], "response": []}
        if url.endswith("/fixtures"):
            return 200, {"errors": {"plan": "Free plans do not have access to this date"}, "response": []}
        if url.endswith("/injuries"):
            return 200, {"errors": [], "response": []}
        if url.endswith("/predictions"):
            return 200, {"errors": [], "response": []}
        if url.endswith("/odds"):
            return 200, {"errors": [], "response": _odds_resp()}
        if "geocoding" in url:
            return 200, {"results": [{"latitude": 53.4, "longitude": -2.2}]}
        if "forecast" in url:
            return 200, {"hourly": {"time": ["2026-11-21T12:00"], "precipitation": [5.0], "wind_speed_10m": [10],
                                    "snowfall": [0], "temperature_2m": [4]}}
        if "football-data" in url:
            return 200, "Div,Date,Referee,HY,AY,HR,AR,HF,AF,FTHG,FTAG\n" + "E0,19/11/2026,P Bankes,4,4,0,0,10,10,1,1\n" * 6 + "E0,19/11/2026,X Y,1,1,0,0,9,9,2,2\n" * 6
        return 404, None

    http = md.CachedHttp(tmp_path, fetch=fake)
    # pre-cache an older day (free plan cannot fetch it) → read without spending a request
    http._path(f"{md.AF_BASE}/fixtures", {"date": "2026-11-18"}).write_text(
        json.dumps({"t": 0, "url": "", "params": {}, "body": {"response": [prev]}}))
    monkeypatch.setattr(md, "espn_context", lambda *a, **k: None)
    api = md.ApiFootball(http, key="k", budget=md.ApiBudget(tmp_path / "quota", limit=50))
    d = md.build_dossier(dt.date(2026, 11, 21), "Man City", "Fulham", http=http, api=api, history_days=4,
                         future_days=1, today=dt.date(2026, 11, 21), now=dt.datetime(2026, 11, 21, 10, tzinfo=UTC),
                         use_understat=False, use_fotmob=False)
    assert d["fixture_id"] == 77
    assert d["home_schedule"]["rest_days"] == 2.7  # Champions League midweek counted
    assert d["odds"]["1X2"]["sharp_book"] == "Pinnacle"
    assert d["weather"]["rain_mm"] == 5.0
    assert d["referee_profile"]["matches"] == 6
    af_dates = sorted(p.get("date") for u, p in calls if u.endswith("/fixtures"))
    assert af_dates == ["2026-11-20", "2026-11-21", "2026-11-22"]  # outside the free window: cache only
    assert api.used_today() >= 5
    assert "Manchester City" in md.render_markdown(d)


def test_quota_guard_stops_requests(tmp_path):
    http = md.CachedHttp(tmp_path, fetch=lambda u, p, h: (200, {"errors": [], "response": []}))
    api = md.ApiFootball(http, key="k", budget=md.ApiBudget(tmp_path / "quota", limit=1))
    api.get("injuries", {"fixture": 1}, 60)
    try:
        api.get("injuries", {"fixture": 2}, 60)
    except md.QuotaExceeded:
        pass
    else:
        raise AssertionError("quota guard did not trigger")


def test_dossier_rejects_short_substrings_rivals_and_squad_swaps():
    assert md.team_match_score("AZ", "Lazio") < .72
    assert md.team_match_score("AZ", "AZ Alkmaar") >= .95
    assert md.team_match_score("Real Madrid", "Atletico Madrid") < .72
    assert md.team_match_score("PSV Eindhoven", "FC Eindhoven") < .72
    assert md.team_match_score("Manchester City", "Manchester United") < .72
    assert md.team_match_score("Barcelona", "Barcelona Women") < .72
    assert md.team_match_score("Barcelona U19", "Barcelona U21") < .72
    assert md.team_match_score("Kasımpaşa", "Kasimpasa") >= .95


def test_duplicate_fixtures_need_a_separate_kickoff_anchor():
    early = _fx(5, "AZ Alkmaar", "Twente", 1, 2, "2026-11-21T12:00:00Z")
    late = _fx(6, "AZ Alkmaar", "Twente", 1, 2, "2026-11-21T18:00:00+00:00")
    fixtures = [early, late]
    assert md.find_fixture(fixtures, "AZ Alkmaar", "Twente") is None
    assert md.find_fixture([_fx(5, "AZ Alkmaar", "Twente", 1, 2, "?")], "AZ", "Twente") is None
    assert md.find_fixture(fixtures, "AZ Alkmaar", "Twente",
                           kickoff="2026-11-21T21:00:00+03:00") == late


def test_dossier_drops_bad_price_without_losing_other_bookmaker():
    payload = _odds_resp()
    payload[0]["bookmakers"][0]["bets"][0]["values"][0]["odd"] = "0"
    report = md.summarize_odds(payload)
    assert report["1X2"]["sharp_book"] is None
    assert report["1X2"]["best_soft"] == [1.95, 3.5, 4.5]
    assert report["2.5"]["sharp_book"] == "Pinnacle"


def test_espn_research_uses_kickoff_and_never_calls_ambiguous_event(monkeypatch):
    from quantfoot.data import match_research

    events = [{"id": str(i), "home": "Real Madrid", "away": "Valencia",
               "kickoff": dt.datetime(2026, 11, 21, hour, tzinfo=UTC)} for i, hour in ((7, 12), (8, 18))]
    watched = []
    monkeypatch.setattr(match_research, "espn_events", lambda day: events)
    monkeypatch.setattr(match_research, "research", lambda eid: watched.append(eid) or {"teams": {}})
    day = dt.date(2026, 11, 21)
    assert md.espn_context(day, "Real Madrid", "Valencia") is None
    assert watched == []
    assert md.espn_context(day, "Real Madrid", "Valencia", kickoff="2026-11-21T21:00:00+03:00")["event"] == "8"
    assert watched == ["8"]


def test_historical_dossier_does_not_import_postkickoff_data(tmp_path, monkeypatch):
    from quantfoot.data import understat

    day = dt.date(2026, 11, 21)
    fx = _fx(77, "Manchester City", "Fulham", 50, 36, "2026-11-21T12:30:00+00:00")
    fx["fixture"]["status"]["short"] = "FT"
    def fetch(url, params, headers):
        if "football-data" in url:
            return 200, ("Div,Date,Referee,HY,AY,HR,AR,HF,AF,FTHG,FTAG\n"
                         "E0,20/11/2026,P Bankes,1,1,0,0,10,10,1,1\n"
                         "E0,21/11/2026,P Bankes,8,8,0,0,10,10,3,3\n"
                         "E0,22/11/2026,P Bankes,9,9,0,0,10,10,3,3\n")
        raise AssertionError(f"historical mutable source called: {url}")

    http = md.CachedHttp(tmp_path, fetch=fetch)
    for endpoint, params, captured, response in (
        ("fixtures", {"date": day.isoformat()}, dt.datetime(2026, 11, 22, tzinfo=UTC), [fx]),
        ("odds", {"fixture": 77}, dt.datetime(2026, 11, 21, 12, 20, tzinfo=UTC), _odds_resp()),
        ("fixtures/lineups", {"fixture": 77}, dt.datetime(2026, 11, 21, 12, 30, tzinfo=UTC), [{"team": {"name": "wrong"}}]),
    ):
        http._path(f"{md.AF_BASE}/{endpoint}", params).write_text(json.dumps(
            {"t": captured.timestamp(), "body": {"response": response}}))
    monkeypatch.setattr(md, "espn_context", lambda *a, **k: (_ for _ in ()).throw(AssertionError("historical ESPN")))
    monkeypatch.setattr(understat, "league_teams", lambda *a: ({
        "1": {"title": "Manchester City", "history": [
            {"date": "2026-11-20", "xG": 1, "xGA": 1, "scored": 1, "missed": 1},
            {"date": "2026-11-21", "xG": 99, "xGA": 1, "scored": 1, "missed": 1}]}}, "tamam"))
    xg = tmp_path / "xg.csv"
    xg.write_text("date,team,fixture_id,goals,xg\n"
                  "2026-11-22,Manchester City,80,3,9\n2026-11-19,Manchester City,75,1,1.5\n"
                  "2026-11-20,Manchester City,76,1,nan\n2026-11-21,Manchester City,77,2,9\n")
    api = md.ApiFootball(http, key="", budget=md.ApiBudget(tmp_path / "quota"))
    out = md.build_dossier(day, "Man City", "Fulham", http=http, api=api, xg_csv=xg, use_fotmob=True,
                           now=dt.datetime(2026, 11, 22, 9, tzinfo=UTC))
    assert out["analysis_mode"] == "historical"
    assert {"weather", "fotmob", "lineups", "form", "espn", "odds_movement"}.isdisjoint(out)
    assert "odds" in out and out["referee_profile"]["yellow"] == 2
    assert out["xg_local"]["home"] == {"n": 1, "xg": 1.5, "goals": 1}
    assert out["understat"]["home"]["xg"] == 1
    assert api.used_today() == 0
    assert "maç öncesinde yayımlanmış bir tahmin değildir" in md.render_markdown(out)

    saved = http._path(f"{md.AF_BASE}/odds", {"fixture": 77})
    rec = json.loads(saved.read_text())
    rec["body"]["response"][0]["update"] = "2026-11-21T15:30:00+03:00"
    saved.write_text(json.dumps(rec))
    out = md.build_dossier(day, "Man City", "Fulham", http=http, api=api, xg_csv=xg, use_fotmob=True,
                           now=dt.datetime(2026, 11, 22, 9, tzinfo=UTC))
    assert "odds" not in out and api.used_today() == 0


def test_referee_profile_does_not_merge_different_people_with_same_surname():
    row = {"AY": "1", "HR": "0", "AR": "0", "HF": "1", "AF": "1", "FTHG": "1", "FTAG": "1"}
    rows = [{**row, "Referee": "A. Taylor", "HY": "2"},
            {**row, "Referee": "R. Taylor", "HY": "9"}]
    assert md.referee_profile(rows, "Anthony Taylor")["yellow"] == 3.0
    assert md.referee_profile(rows, "Taylor") is None
    rows += [{**row, "Referee": "Adam Taylor", "HY": "8"}, {**row, "Referee": "Anthony Taylor", "HY": "4"}]
    assert md.referee_profile(rows, "A. Taylor") is None
    assert md.referee_profile(rows, "Anthony Taylor")["yellow"] == 5.0


def test_dossier_rejects_impossible_book_and_uses_next_valid_sharp():
    rows = _odds_resp()
    pinn, soft = rows[0]["bookmakers"]
    for entry in pinn["bets"][0]["values"]:
        entry["odd"] = "7.0"
    rows[0]["bookmakers"].append({**soft, "name": "Betfair"})
    assert md.summarize_odds(rows)["1X2"]["sharp_book"] == "Betfair"
    rows[0]["bookmakers"].pop()
    assert "fair" not in md.summarize_odds(rows)["1X2"]


def test_odds_movement_orders_updates_and_ignores_book_switches():
    def snap(hour, book, fair):
        return {"update": f"2026-11-21T{hour}:00:00+00:00", "1X2": {"sharp_book": book, "fair": fair}}
    a = snap("09", "Pinnacle", [.50, .28, .22])
    b = snap("10", "Pinnacle", [.45, .31, .24])
    c = snap("11", "Betfair", [.65, .20, .15])
    assert md.odds_movement([a, c]) is None
    mv = md.odds_movement([b, a])
    assert mv["delta_fair"][0] == -0.05
    assert mv["from"] == a["update"] and mv["to"] == b["update"]
    assert md.odds_movement([a, {**b, "update": a["update"]}]) is None
