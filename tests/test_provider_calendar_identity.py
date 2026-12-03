"""Provider calendars and identity at offset/midnight boundaries; no live connections."""

import datetime as dt
from types import SimpleNamespace

import pytest

import derin_arastirma as dr
import derin_tahmin as deep
import nesine_global as ng
import nesine_takip as takip
import sonuc_defteri as ledger
import tekli_liste as tekli
from quantfoot.data import oddspapi
from quantfoot.data.sharp_sources import _parse_fd_kickoff
from quantfoot.evaluation import leg_grading


@pytest.mark.parametrize("day, clock, utc", [
    ("21/08/2026", "20:00", "2026-08-21T19:00:00+00:00"),
    ("02/12/2026", "20:15", "2026-12-02T20:15:00+00:00"),
    ("29/03/2026", "01:30", None),  # spring gap
    ("25/10/2026", "01:30", None),  # autumn duplication
    ("02/12/2026", "", None),
])
def test_football_data_clock_is_not_fixed_utc_or_noon(day, clock, utc):
    result = _parse_fd_kickoff(day, clock)
    assert (result.isoformat() if result else None) == utc


def scoreboard(event_id, when, home, away):
    return {"id": event_id, "date": when, "competitions": [{"competitors": [
        {"homeAway": "home", "team": {"displayName": home}},
        {"homeAway": "away", "team": {"displayName": away}},
    ]}]}


def test_deep_espn_match_checks_away_side_and_provider_day(monkeypatch):
    wrong = scoreboard("wrong", "2026-12-03T00:02:00Z", "Chelsea", "Wolves")
    correct = scoreboard("right", "2026-12-03T00:02:00Z", "Chelsea", "Crystal Palace")
    calls = []
    def board(path, ttl, **kw):
        calls.append(kw["dates"])
        return {"events": [correct]} if kw["dates"] == "20261202" else {"events": [wrong]}
    monkeypatch.setattr(dr, "espn", board)
    match = {"home": "Chelsea", "away": "Crystal Palace", "league": "İngiltere Premier Lig",
             "kickoff_iso": "2026-12-03T03:02:00+03:00"}
    assert dr.find_espn_event(match) == ("eng.1", "right")
    assert "20261202" in calls and "20261203" in calls
    assert dr.find_espn_event({**match, "away": "Arsenal"}) is None


def test_night_fotmob_pool_loads_the_next_local_day():
    calls = []
    class Fake:
        def matches_on(self, day, ttl_s):
            calls.append(day)
            return {"leagues": []}
    events = [SimpleNamespace(kickoff=dt.datetime.fromisoformat("2026-12-02T22:20:00Z"))]
    assert ng._fotmob_research_pool(Fake(), events) == []
    assert calls == [dt.date(2026, 12, 2), dt.date(2026, 12, 3)]


def test_espn_reference_calendar_covers_eastern_midnight():
    events = [SimpleNamespace(kickoff=dt.datetime.fromisoformat("2026-12-03T04:40:00Z"))]
    assert ng._espn_date_keys(events) == ["2026-12-02", "2026-12-03"]


def test_oddspapi_drop_naive_and_normalize_aware_timestamp():
    odds = {"pinnacle": {"markets": {"1x2": {"home": {"price": 2}, "draw": {"price": 3}, "away": {"price": 4}}}}}
    fixture = {"home": "A", "away": "B", "odds": odds}
    assert oddspapi.parse_oddspapi_fixtures([{**fixture, "startTime": "2026-12-02T23:45:00"}]) == []
    rows = oddspapi.parse_oddspapi_fixtures([{**fixture, "startTime": "2026-12-03T01:45:00+02:00"}])
    assert rows[0]["kickoff_utc"] == "2026-12-02T23:45:00+00:00"


def test_football_match_windows_and_markdown_use_istanbul_clock(monkeypatch):
    assert deep.in_window("2026-12-02T22:30:00Z", "01:00-02:00")
    assert not deep.in_window("2026-12-02T22:30:00Z", "22:00-23:00")
    assert not deep.in_window("no time", "01:00-02:00")
    row = {"match": "A - B", "kickoff_iso": "2026-12-02T22:30:00Z", "kickoff": "2026-12-02 22:30",
           "league": "L", "name": "MS 1", "odds": 1.8, "p": .7, "alternatifler": []}
    monkeypatch.setattr(tekli, "form_note", lambda *x: "-")
    markdown = tekli.to_markdown("2026-12-02", 1.2, [row], 1, as_of=dt.datetime.fromisoformat("2026-12-02T22:10:00Z"))
    assert "Üretim: 2026-12-03 01:10 TSİ" in markdown and "| 1 | 01:30 |" in markdown


def test_played_probability_uses_betting_day_after_timezone_conversion(tmp_path, monkeypatch):
    import json
    day = tmp_path / "2026-12-03"
    day.mkdir()
    (day / "takip_kayit.json").write_text(json.dumps({"42": {"s": {"MS 1": [.68, 1.8, 1]}}}))
    monkeypatch.setattr(takip, "DAILY", tmp_path)
    assert takip._system_prob("42", "MS 1", "2026-12-03T04:15:00Z") == .68  # 07:15 TSİ
    assert takip._system_prob("42", "MS 1", "2026-12-03T03:55:00Z") is None  # 06:55 TSİ


def test_coupon_kickoff_retains_offset_and_matches_fotmob_across_midnight(tmp_path):
    import json
    source = tmp_path / "placed.json"
    source.write_text(json.dumps({"legs": [{"code": 1, "home": "A United", "away": "B City",
        "kickoff_iso": "2026-12-02T22:40:00Z", "odds": 1.8}]}))
    leg = ledger.legs_from_file(source)[0]
    assert leg["ko"] == "2026-12-03 01:40"
    assert leg["kickoff_iso"] == "2026-12-02T22:40:00+00:00"
    match = {"id": 2, "utc": "2026-12-02T22:40:00Z", "home": "A United", "away": "B City", "hg": 0, "ag": 0,
             "finished": False, "ongoing": False}
    assert leg_grading.fetch_result(leg, None, [match])["fotmob_id"] == 2


def test_fixture_rejects_same_provider_id_with_conflicting_away_sides():
    from quantfoot.data.match_dossier import select_named_fixture
    stamp = "2026-12-03T00:00:00Z"
    candidates = [{"id": 41, "utc": stamp, "home": "Chelsea", "away": name} for name in ("Arsenal", "Crystal Palace")]
    assert select_named_fixture(candidates, "Chelsea", "Arsenal", kickoff=stamp) is None


def test_rescheduled_same_code_does_not_reuse_placed_probability(tmp_path, monkeypatch):
    import json
    day = tmp_path / "2026-12-02"
    day.mkdir()
    (day / "takip_kayit.json").write_text(json.dumps({
        "42": {"kickoff_iso": "2026-12-03T01:00:00Z", "s": {"MS 1": [.68, 1.8, 1]}}}))
    monkeypatch.setattr(takip, "DAILY", tmp_path)
    assert takip._system_prob("42", "MS 1", "2026-12-03T02:00:00Z") is None
    assert takip._system_prob("42", "MS 1", "2026-12-03T04:00:00+03:00") == .68


def test_fotmob_cache_keys_repeated_codes_to_the_actual_kickoff():
    first = {"code": 1, "home": "A United", "away": "B City", "ko": "2026-12-02 20:00"}
    second = {**first, "ko": "2026-12-03 20:00"}
    matches = [{"id": d, "utc": f"2026-12-{d:02d}T17:00:00Z", "home": "A United", "away": "B City",
                "hg": 0, "ag": 0, "finished": False, "ongoing": False} for d in (2, 3)]
    cache = {}
    assert leg_grading.fetch_result(first, None, matches, cache=cache)["fotmob_id"] == 2
    assert leg_grading.fetch_result(second, None, matches, cache=cache)["fotmob_id"] == 3



def test_fotmob_without_a_recorded_kickoff_never_guesses_from_names():
    fixture = {"id": 51, "home": "A", "away": "B", "utc": "2026-12-02T20:00:00Z", "finished": False, "ongoing": False}
    leg = {"code": 123, "home": "A", "away": "B"}
    assert leg_grading.fetch_result(leg, None, [fixture])["state"] == "eşleşmedi"
    # A date-only ISO must not let a UI display string masquerade as verified provider evidence.
    bad = {**leg, "kickoff_iso": "2026-12-02", "ko": "2026-12-02 23:00"}
    assert leg_grading.fetch_result(bad, None, [fixture])["state"] == "eşleşmedi"
