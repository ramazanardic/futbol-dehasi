"""Regression tests for the forecast audit: provenance, quote changes and timeline."""
import datetime as dt

import dc_model
import gunluk_tahmin
import wiki_gecmis
from quantfoot.evaluation.research_binding import match_basis, selection_basis


def test_dc_cannot_fall_back_to_the_current_undated_season(monkeypatch):
    day = dt.date(2020, 8, 5)
    monkeypatch.setattr(dc_model, "_season_2627_results", lambda *_: [])
    monkeypatch.setattr(dc_model.of, "league_file", lambda *_: [])
    def must_not_read(*_):
        raise AssertionError("undated season entered the decision")
    monkeypatch.setattr(wiki_gecmis, "season_for", must_not_read)
    assert dc_model.league_results("Test", day) == ([], "")
    row = {"pick": "untouched"}
    assert wiki_gecmis.research(row, {}) is False
    assert row == {"pick": "untouched"}


def test_dc_model_checks_dates_again_before_fit(monkeypatch):
    day = dt.date(2020, 8, 5)
    monkeypatch.setattr(dc_model, "league_results", lambda *_: (
        [(day, "A", "B", 2, 0)] * dc_model.MIN_GAMES, "test"))
    dc_model._fit.cache_clear()
    try:
        assert dc_model._fit("Invalid time", day) == (None, "test", {})
    finally:
        dc_model._fit.cache_clear()


def test_model_basis_includes_the_offers_not_just_priced_probabilities():
    offer = dict(key="m1", odds=1.9, market="1X2")
    extra = dict(key="m2", odds=2.0)
    snap = dict(home="A", away="B", league="Test", code=1, kickoff_iso="2026-12-06T20:00:00+03:00",
                selections=[dict(offer, fair_prob=.65)], offered_selections=[offer, extra])
    assert match_basis(snap) == match_basis(dict(snap, offered_selections=[extra, offer]))
    assert match_basis(snap) != match_basis(dict(snap, offered_selections=[offer]))
    removed = dict(snap, offered_selections=[extra])
    assert match_basis(snap) != match_basis(removed)
    assert selection_basis(removed, "m1") is None
    moved = dict(snap, offered_selections=[dict(offer, odds=1.8), extra])
    assert selection_basis(moved, "m1") != selection_basis(snap, "m1")
    assert selection_basis(dict(snap, offered_selections=[offer, offer]), "m1") is None


def test_oddspapi_config_order(tmp_path):
    path = tmp_path / ".env"
    path.write_text("ODDSPAPI_API_KEY=legacy\nODDSPAPI_KEY=canonical\n", encoding="utf-8-sig")
    for env, want in (({}, "canonical"), ({"ODDSPAPI_API_KEY": "process-legacy"}, "process-legacy"),
                      ({"ODDSPAPI_KEY": "process", "ODDSPAPI_API_KEY": "unused"}, "process")):
        gunluk_tahmin.load_env_keys(path, env)
        assert env["ODDSPAPI_KEY"] == want
    no_file = {"ODDSPAPI_API_KEY": "process-legacy"}
    gunluk_tahmin.load_env_keys(tmp_path / "missing", no_file)
    assert no_file["ODDSPAPI_KEY"] == "process-legacy"



def test_observer_only_uses_a_new_bulletin(tmp_path, monkeypatch):
    from subprocess import CompletedProcess
    daily = gunluk_tahmin
    date, ai = "2026-12-06", "chatgbttahmin"
    snapshot = tmp_path / "tahminler" / ai / date / "nesine_global.json"
    snapshot.parent.mkdir(parents=True)
    snapshot.write_text("old", encoding="utf-8")
    monkeypatch.setattr(daily, "ROOT", tmp_path)
    monkeypatch.setattr(daily, "load_env_keys", lambda: [])
    calls = []
    monkeypatch.setattr(daily, "capture_model_observation", calls.append)
    fresh = False

    def run(cmd, **kwargs):
        if fresh and "nesine_global.py" in cmd[1]:
            snapshot.write_text("new-data", encoding="utf-8")
        return CompletedProcess(cmd, 0)

    monkeypatch.setattr(daily.subprocess, "run", run)
    args = ["--tarih", date, "--ai", ai, "--yalniz", "bulten", "--model-gozlem"]
    assert daily.main([*args, "--kuru"]) == 0
    assert daily.main(args) == 0
    assert calls == []
    fresh = True
    assert daily.main(args) == 0
    assert calls == [snapshot]
