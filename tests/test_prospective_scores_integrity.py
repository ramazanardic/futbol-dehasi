import copy

import pytest

from quantfoot.evaluation import prospective_scores as ps
from test_prospective_scores import KICK, MARKET, NOW, example_joint


def _row(tmp_path):
    path = tmp_path / "row.jsonl"
    assert ps.freeze_batch(path, [MARKET], {10: {"joint": example_joint()}}, now=NOW) == 1
    return next(iter(ps.load_ledger(path).values()))


def _result(**fields):
    return {"completed": True, "status": "MS", "ht": [1, 0], "ft90": [1, 2],
            "home": "A", "away": "B", "kickoff_utc": KICK, **fields}


def _score(monkeypatch, rows, result):
    for item in rows:
        item.pop("sha256", None)
        item["sha256"] = ps._fingerprint(item)
    monkeypatch.setattr(ps, "load_ledger", lambda path: dict(enumerate(rows)))
    return ps.scorecard([None], {("2026-12-02", 10): result})


@pytest.mark.parametrize("override", [{"status": None}, {"status": "Ksl."}, {"result_conflict": True},
                                     {"home": "A II"}, {"away": None}, {"kickoff_utc": None},
                                     {"ht": None}])
def test_verified_final_phase_score_and_identity_required(tmp_path, monkeypatch, override):
    report = _score(monkeypatch, [_row(tmp_path)], _result(**override))
    assert report["n_paired"] == 0
    assert report["n_pending_or_ungradable"] == 1


@pytest.mark.parametrize("field,value", [("forecasts", {}), ("reference_captured_utc", "2026-12-02T22:00:00+00:00"),
                                         ("nesine_captured_at", "2026-12-01T00:00:00+00:00"),
                                         ("reference_members", [{"source": "X", "at": "2026-12-02T22:00:00+00:00"}])])
def test_rejects_invalid_hashed_evidence_without_hiding_later_valid_row(tmp_path, monkeypatch, field, value):
    good = _row(tmp_path)
    invalid = {**good, field: value}
    report = _score(monkeypatch, [invalid, good], _result())
    assert report["n_paired"] == report["n_invalid"] == 1


@pytest.mark.parametrize("key,value", [("ft", [1]), ("ht", [float("nan")] * 10), ("htft", [.6] * 9),
                                         ("ms_result", [1., 0., 0.]), ("both_kg", .9)])
def test_invalid_probability_vectors_and_coherence_are_not_paired(tmp_path, monkeypatch, key, value):
    row = copy.deepcopy(_row(tmp_path))
    row["forecasts"]["mevcut_ortak"][key] = value
    report = _score(monkeypatch, [row], _result())
    assert report["n_paired"] == 0
    assert report["n_invalid"] == 1


def test_uses_earliest_valid_pre_kickoff_observation_independent_of_file_order(tmp_path, monkeypatch):
    early = _row(tmp_path)
    later = copy.deepcopy(early)
    later["decision_utc"] = "2026-12-02T18:01:00+00:00"
    for name in ps.MODELS:
        later["forecasts"][name] = copy.deepcopy(early["forecasts"]["ortak_durum"])
    forward = _score(monkeypatch, [early, later], _result())
    reverse = _score(monkeypatch, [later, early], _result())
    assert forward == reverse
    assert forward["n_by_market"] == dict.fromkeys(ps._KEYS, 1)
    assert forward["models"]["mevcut_ortak"]["htft"]["logloss"] == pytest.approx(.69315)


def test_conflicting_same_fixture_and_clock_is_quarantined(tmp_path, monkeypatch):
    row = _row(tmp_path)
    different = copy.deepcopy(row)
    different["forecasts"]["mevcut_ortak"] = different["forecasts"]["ortak_durum"]
    assert _score(monkeypatch, [row, different], _result())["n_paired"] == 0
    assert _score(monkeypatch, [different, row], _result())["n_invalid"] == 2


def test_recycled_code_same_day_does_not_block_real_fixture(tmp_path, monkeypatch):
    row = _row(tmp_path)
    other = {**row, "home": "Other"}
    report = _score(monkeypatch, [other, row], _result())
    assert report == _score(monkeypatch, [row, other], _result())
    assert report["n_paired"] == report["n_pending_or_ungradable"] == 1


def test_date_only_result_not_reused_across_two_kickoffs(tmp_path, monkeypatch):
    row = _row(tmp_path)
    other = {**row, "kickoff_utc": "2026-12-02T20:30:00+00:00"}
    report = _score(monkeypatch, [other, row], _result(kickoff_utc=None, fixture_dates=["2026-12-02"]))
    assert report["n_paired"] == 0
    assert report["n_pending_or_ungradable"] == 2


def test_paired_market_benchmark_uses_same_frozen_rows_without_tiny_sample_interval(tmp_path, monkeypatch):
    row = _row(tmp_path)
    report = _score(monkeypatch, [row], _result())
    assert report["baseline_market_1x2"]["n"] == report["n_paired"] == 1
    delta = report["paired_loss_deltas"]["models_minus_market_1x2"]["mevcut_ortak"]
    assert delta["delta"] == pytest.approx(report["models"]["mevcut_ortak"]["ms_result"]["logloss"]
                                           - report["baseline_market_1x2"]["logloss"], abs=1e-5)
    assert delta["weeks"] == 1 and delta["low95"] is None and delta["high95"] is None
