"""ESPN günlük maç eşleştirme: ad + başlama saatiyle eşler, belirsizlikte atlar."""

from quantfoot.data import espn_eslestir as si


def _ev(eid, home, away, kickoff):
    return {"id": eid, "kickoff": kickoff, "home_names": [home], "away_names": [away]}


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


def test_parse_day_events_keeps_only_finished():
    def event(eid, name):
        return {"id": eid, "date": "2026-11-22T17:00Z", "competitions": [{
            "status": {"type": {"completed": name == "STATUS_FULL_TIME", "state": "post", "name": name,
                                "abbreviation": "FT", "shortDetail": "FT"}},
            "competitors": [{"homeAway": "home", "team": {"displayName": "Galatasaray"}},
                            {"homeAway": "away", "team": {"displayName": "Fenerbahce"}}]}]}

    rows = si.parse_day_events({"events": [event("1", "STATUS_FULL_TIME"), event("2", "STATUS_SCHEDULED")]})
    assert [r["id"] for r in rows] == ["1"]





def test_match_event_knows_espn_name_of_koln():
    ko = "2026-12-19T14:30:00+00:00"
    events = [_ev("1", "Mainz", "FC Cologne", "2026-12-19T14:30Z")]
    assert si.match_event(_fixture("Mainz", "Köln", ko), events)["id"] == "1"
    assert si.match_event(_fixture("Mainz", "1. FC Köln", ko), events)["id"] == "1"
    for other in ("Fortuna Köln", "Viktoria Köln"):
        assert si.match_event(_fixture("Mainz", other, ko), events) is None
