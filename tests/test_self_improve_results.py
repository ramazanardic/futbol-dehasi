"""Öz-denetim sonuç kaynağı: ESPN maçlarını ad + başlama saatiyle eşler, belirsizlikte atlar."""

import json

from quantfoot.evaluation import self_improve as si


def _ev(eid, home, away, kickoff):
    return {"id": eid, "kickoff": kickoff, "home_names": [home], "away_names": [away]}


FINAL = {"completed": True, "status": "FT", "ht": [1, 0], "ft90": [2, 1], "ht_evidence": "linescore"}


def _fixture(home="Galatasaray", away="Fenerbahce", ko="2026-11-22T20:00:00+03:00"):
    return {"home": home, "away": away, "kickoff_iso": ko}


def test_match_event_needs_both_names_and_kickoff():
    events = [_ev("1", "Galatasaray", "Fenerbahce", "2026-11-22T17:00Z"),
              _ev("2", "Galatasaray", "Besiktas", "2026-11-22T17:00Z"),
              _ev("3", "Galatasaray", "Fenerbahce", "2026-11-23T17:00Z")]
    assert si.match_event(_fixture(), events)["id"] == "1"
    assert si.match_event(_fixture(away="Trabzonspor"), events) is None
    assert si.match_event(_fixture(ko="2026-11-22T22:00:00+03:00"), events) is None


def test_match_event_rejects_ambiguous_pair():
    events = [_ev("1", "Galatasaray", "Fenerbahce", "2026-11-22T17:00Z"),
              _ev("2", "Galatasaray", "Fenerbahce", "2026-11-22T17:10Z")]
    assert si.match_event(_fixture(), events) is None


def test_fetch_results_keys_by_code_and_counts(tmp_path):
    calls = []

    def day_events(day):
        return [_ev("10", "Galatasaray", "Fenerbahce", "2026-11-22T17:00Z")] if day == "2026-11-22" else []

    def fetch_event(eid):
        calls.append(eid)
        return dict(FINAL)

    fixtures = {111: _fixture(), 222: _fixture("Ajax", "PSV")}
    stats = {}
    out = si.fetch_results(["2026-11-22"], fixtures, day_events=day_events, fetch_event=fetch_event,
                           cache_dir=tmp_path, stats=stats)
    assert set(out) == {111}
    assert out[111]["ft90"] == [2, 1] and out[111]["home"] == "Galatasaray"
    assert stats["fixtures"] == 2 and stats["matched"] == 1 and stats["settled"] == 1
    # İkinci çalıştırma önbellekten okur.
    si.fetch_results(["2026-11-22"], fixtures, day_events=day_events, fetch_event=fetch_event, cache_dir=tmp_path)
    assert calls == ["10"]


def test_unverified_half_does_not_settle(tmp_path):
    def day_events(day):
        return [_ev("10", "Galatasaray", "Fenerbahce", "2026-11-22T17:00Z")]

    stats = {}
    out = si.fetch_results(["2026-11-22"], {1: _fixture()}, day_events=day_events,
                           fetch_event=lambda eid: {**FINAL, "ht": None}, cache_dir=tmp_path, stats=stats)
    assert out == {} and stats["matched"] == 1 and stats["settled"] == 0


def test_failed_day_is_reported(tmp_path):
    stats = {}
    si.fetch_results(["2026-11-22"], {1: _fixture()}, day_events=lambda day: None,
                     fetch_event=lambda eid: FINAL, cache_dir=tmp_path, stats=stats)
    assert "2026-11-22" in stats["failed_days"]


def test_parse_day_events_keeps_only_finished():
    def event(eid, name):
        return {"id": eid, "date": "2026-11-22T17:00Z", "competitions": [{
            "status": {"type": {"completed": name == "STATUS_FULL_TIME", "state": "post", "name": name,
                                "abbreviation": "FT", "shortDetail": "FT"}},
            "competitors": [{"homeAway": "home", "team": {"displayName": "Galatasaray"}},
                            {"homeAway": "away", "team": {"displayName": "Fenerbahce"}}]}]}

    rows = si.parse_day_events({"events": [event("1", "STATUS_FULL_TIME"), event("2", "STATUS_SCHEDULED")]})
    assert [r["id"] for r in rows] == ["1"]


def test_audit_reports_empty_source(tmp_path, monkeypatch):
    day = tmp_path / "2026-11-22"
    day.mkdir()
    sel = {"name": "MS 1", "odds": 1.5, "fair_prob": 0.7}
    match = {"code": 111, "status": "fiyatlandı", "home": "Galatasaray", "away": "Fenerbahce",
             "kickoff_iso": "2026-11-22T20:00:00+03:00", "selections": [sel]}
    (day / "nesine_global.json").write_text(json.dumps({"matches": [match]}), encoding="utf-8")
    monkeypatch.setattr(si, "espn_day_events", lambda d: None)
    monkeypatch.setattr(si, "RESULT_CACHE", tmp_path / "cache")
    report = si.run_self_audit(tmp_path)
    assert report["result_source"]["fixtures"] == 1 and report["result_source"]["settled"] == 0
    assert "Hiç sonuç bulunamadı" in si.render_markdown(report)


def test_audit_settles_matched_fixture(tmp_path, monkeypatch):
    from quantfoot.evaluation import settlement

    day = tmp_path / "2026-11-22"
    day.mkdir()
    sel = {"name": "MS 1", "odds": 1.5, "fair_prob": 0.7}
    match = {"code": 111, "status": "fiyatlandı", "home": "Galatasaray", "away": "Fenerbahce",
             "kickoff_iso": "2026-11-22T20:00:00+03:00", "selections": [sel]}
    (day / "nesine_global.json").write_text(json.dumps({"matches": [match]}), encoding="utf-8")
    monkeypatch.setattr(si, "espn_day_events",
                        lambda d: [_ev("10", "Galatasaray SK", "Fenerbahce", "2026-11-22T17:00Z")])
    monkeypatch.setattr(settlement, "fetch_espn_result", lambda eid, *a, **k: dict(FINAL))
    monkeypatch.setattr(si, "RESULT_CACHE", tmp_path / "cache")
    report = si.run_self_audit(tmp_path)
    assert report["settled_matches"] == 1
    assert report["overall_coupon_zone"]["n"] == 1 and report["overall_coupon_zone"]["hits"] == 1
