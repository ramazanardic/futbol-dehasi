"""O51: a failed provider call must not be cached; a real answer still is."""

import quantfoot.data.match_research as mr


def _sayan(cevaplar):
    calls = []

    def fake(url, **p):
        calls.append(url)
        return cevaplar[min(len(calls), len(cevaplar)) - 1]
    return fake, calls


def test_summary_failure_is_retried_then_success_cached(monkeypatch):
    fake, calls = _sayan([None, {"rosters": []}])
    monkeypatch.setattr(mr, "_get", fake)
    mr._summary.cache_clear()
    assert mr._summary("1") is None
    assert mr._summary("1") == {"rosters": []}
    assert mr._summary("1") == {"rosters": []}
    assert len(calls) == 2
    mr._summary.cache_clear()


def test_team_news_failure_returns_empty_without_caching(monkeypatch):
    feed = {"articles": [{"headline": "Striker ruled out with hamstring injury"}]}
    fake, calls = _sayan([None, feed])
    monkeypatch.setattr(mr, "_get", fake)
    mr.team_news.cache_clear()
    assert mr.team_news("eng.1", "1") == []
    assert mr.team_news("eng.1", "1") == ["Striker ruled out with hamstring injury"]
    mr.team_news("eng.1", "1")
    assert len(calls) == 2
    mr.team_news.cache_clear()


def test_empty_but_valid_answer_is_cached(monkeypatch):
    fake, calls = _sayan([{"athletes": []}])
    monkeypatch.setattr(mr, "_get", fake)
    mr.team_profile.cache_clear()
    assert mr.team_profile("eng.1", "1") is None
    assert mr.team_profile("eng.1", "1") is None
    assert len(calls) == 1
    mr.team_profile.cache_clear()


def test_fpl_and_team_stats_failures_not_cached(monkeypatch):
    fake, calls = _sayan([None, None, {"teams": [], "elements": []}])
    monkeypatch.setattr(mr, "_get", fake)
    mr.fpl_availability.cache_clear(); mr.team_stats.cache_clear()
    assert mr.fpl_availability() == {}
    assert mr.team_stats("eng.1", 2026, "1") == {}
    assert mr.fpl_availability() == {}
    mr.fpl_availability()
    assert len(calls) == 3
    assert mr.fpl_availability.cache_info().currsize == 1
    mr.fpl_availability.cache_clear(); mr.team_stats.cache_clear()
