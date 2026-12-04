import datetime as dt
import json
from pathlib import Path
import sys

from quantfoot.data import absences, fotmob
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import nesine_global as ng

NOW = dt.datetime(2026, 12, 4, 10, tzinfo=dt.timezone.utc)
MATCH = dict(code=31, home="Arsenal", away="Chelsea", league="İngiltere Premier Lig",
             kickoff_iso="2026-12-04T14:00:00+03:00")


def test_user_absence_snapshot_needs_same_fixture_and_fresh_evidence(tmp_path):
    p = tmp_path / "haftalik_sakatlik_ceza_x.json"
    snapshot = {"generated_tsi": NOW.isoformat(), "matches": [
        dict(MATCH, absences={"covered": True, "alerts": ["keeper"]}),
    ]}
    p.write_text(json.dumps(snapshot))
    got, _ = ng.load_user_absences(tmp_path)
    assert ng.bound_user_absence(got[31], MATCH, NOW)["alerts"] == ["keeper"]
    assert ng.bound_user_absence(got[31], dict(MATCH, home="Ajax"), NOW) is None
    assert ng.bound_user_absence(got[31], MATCH, NOW + dt.timedelta(hours=25)) is None


def test_tm_fallback_retains_only_same_fixture_and_never_refreshes_age(tmp_path):
    p = tmp_path / "nesine_global.json"
    tm = {"alerts": ["keeper"], "_captured_at": NOW.isoformat()}
    p.write_text(json.dumps({"matches": [dict(MATCH, research={"tm_absences": tm})]}))
    assert ng.cached_tm_absences(p, [MATCH], NOW) == {31: tm}
    assert not ng.cached_tm_absences(p, [dict(MATCH, kickoff_iso="2026-12-04T15:00:00+03:00")], NOW)
    assert not ng.cached_tm_absences(p, [MATCH], NOW + dt.timedelta(hours=25))


def test_partial_tm_scrape_does_not_clone_club_across_both_sides(monkeypatch):
    monkeypatch.setattr(absences, "fetch_tm_league", lambda *a, **kw: {
        "clubs": {"1": {"club_id": "1", "name": "Manchester City"}},
    })
    match = dict(MATCH, home="Manchester City", away="Manchester United")
    got = absences.fetch_matchday_absences([match], fetch_squad_stats=False)
    assert got[31]["home"]["club_id"] == "1"
    assert got[31]["away"] is None


def test_fotmob_details_need_matching_event_time_and_ordered_team_ids():
    hit = dict(id=8, home="Arsenal", away="Chelsea", home_id=1, away_id=2, utc="2026-12-04T11:00:00Z")
    detail = {"general": {"matchId": "8", "matchTimeUTCDate": hit["utc"],
                          "homeTeam": {"id": 1, "name": "Arsenal"}, "awayTeam": {"id": 2, "name": "Chelsea"}}}
    assert fotmob.details_match_fixture(detail, hit)
    assert not fotmob.details_match_fixture({"general": dict(detail["general"], matchId=9)}, hit)
    assert not fotmob.details_match_fixture({"general": dict(detail["general"], matchTimeUTCDate="2026-12-04T10:00:00Z")}, hit)
    assert not fotmob.details_match_fixture({"general": dict(detail["general"], awayTeam={"id": 3, "name": "Fulham"})}, hit)
    assert not fotmob.details_match_fixture({}, hit)


def test_fotmob_unbound_starters_never_announce_lineup(monkeypatch):
    from types import SimpleNamespace

    kickoff = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=1)
    m = dict(MATCH, kickoff_iso=kickoff.isoformat(), status="not-priced")
    event = SimpleNamespace(code=m["code"], home=m["home"], away=m["away"], kickoff=kickoff)
    hit = dict(id=8, home=m["home"], away=m["away"], home_id=1, away_id=2, utc=m["kickoff_iso"])
    body = {"general": {"matchId": "8", "matchTimeUTCDate": hit["utc"],
                        "homeTeam": {"id": 1, "name": "Arsenal"}, "awayTeam": {"id": 2, "name": "Chelsea"}},
            "content": {"lineup": {"lineupType": "official",
                                   "homeTeam": {"starters": [{"name": f"H{i}", "id": i} for i in range(1, 12)]},
                                   "awayTeam": {"starters": [{"name": f"A{i}", "id": i} for i in range(20, 31)]}}}}
    native = SimpleNamespace(details=lambda *a, **kw: body)
    monkeypatch.setattr(ng, "CachedHttp", lambda *a, **kw: None)
    monkeypatch.setattr(ng, "load_user_absences", lambda: ({}, None))
    monkeypatch.setattr(ng, "_espn_date_keys", lambda *a: [])
    monkeypatch.setattr(ng, "_fotmob_research_pool", lambda *a: [hit])
    monkeypatch.setattr(fotmob, "enabled", lambda: True)
    monkeypatch.setattr(fotmob, "FotMob", lambda *a, **kw: native)
    unrelated = dict(m)
    body["general"]["matchId"] = 9
    ng.attach_research([unrelated], [event], kickoff.date(), None)
    assert "fotmob" not in unrelated.get("research", {})
    body["general"]["matchId"] = 8
    ng.attach_research([m], [event], kickoff.date(), None)
    assert all(m["research"]["teams"][side]["lineup_announced"] for side in ("home", "away"))
