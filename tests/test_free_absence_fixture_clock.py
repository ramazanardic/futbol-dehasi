import datetime as dt

from quantfoot.data import free_absences as fa

NOW = dt.datetime(2026, 12, 4, 9, tzinfo=dt.timezone.utc)
EVENT = dict(code=7, home="Arsenal", away="Chelsea", kickoff_iso="2026-12-04T13:00:00+03:00")
PREVIOUS = dict(id=881, home="Arsenal", away="Chelsea", kickoff="2026-12-03T10:00:00+00:00")
EXACT = dict(PREVIOUS, id=882, kickoff="2026-12-04T10:00:00+00:00")


def _capture(monkeypatch):
    calls = []
    def lineups(fid, **kwargs):
        calls.append(fid)
        return {"Arsenal": {"lineup_confirmed": True}, "Chelsea": {"lineup_confirmed": True}}
    monkeypatch.setattr(fa, "fetch_af_lineups", lineups)
    return calls


def test_injury_candidate_does_not_override_same_pair_exact_clock(monkeypatch):
    calls = _capture(monkeypatch)
    af = {"Arsenal": {"injuries": [{"fixture": 881}]}}
    match = dict(EVENT, af_fixture=881)
    got = fa.fetch_candidate_lineups([match], af, now=NOW, fixtures=[PREVIOUS, EXACT])
    assert calls == [882]
    assert got[7]["home"]["lineup_confirmed"]


def test_wrong_day_undated_and_ambiguous_fixture_refused(monkeypatch):
    calls = _capture(monkeypatch)
    for fs in ([PREVIOUS], [dict(EXACT, kickoff="2026-12-04")],
               [EXACT, dict(EXACT, id=883)], [dict(EXACT, away="Chelsea Women")]):
        assert fa.fetch_candidate_lineups([EVENT], now=NOW, fixtures=fs) == {}
    assert calls == []


def test_fetches_needed_provider_day_once_when_fixtures_not_supplied(monkeypatch):
    calls = _capture(monkeypatch)
    days = []
    def day_fixtures(day, **kwargs):
        days.append(day)
        return [EXACT]
    monkeypatch.setattr(fa, "fetch_af_fixtures", day_fixtures)
    assert fa.fetch_candidate_lineups([EVENT], now=NOW)[7]["away"]["lineup_confirmed"]
    assert days == ["2026-12-04"]
    assert calls == [882]
