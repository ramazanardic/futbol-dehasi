import datetime as dt

import numpy as np

from quantfoot.evaluation import prospective_scores as ps

NOW = dt.datetime.fromisoformat("2026-12-02T18:00:00+00:00")
KICK = (NOW + dt.timedelta(hours=2)).isoformat()
MARKET = {"code": 10, "kickoff_iso": KICK, "home": "A", "away": "B", "league": "EPL",
          "reference": "Pinnacle", "ref_fetched_utc": NOW.isoformat(), "nesine_captured_utc": NOW.isoformat(),
          "ref_1x2": [1.96, 3.4, 4.1], "ref_ou": [2.5, [1.91, 1.91]], "status": "fiyatlandı"}


def example_joint():
    arr = np.zeros((3, 3, 3, 3))
    arr[1, 0, 0, 2] = .5
    arr[1, 1, 2, 2] = .5
    return arr


def test_shadow_records_both_forecasts_once_and_scores_same_completed_fixture(tmp_path):
    path = tmp_path / "scores.jsonl"
    assert ps.freeze_batch(path, [MARKET], {10: {"joint": example_joint()}}, now=NOW) == 1
    assert ps.freeze_batch(path, [MARKET], {10: {"joint": np.ones((3,) * 4)}}, now=NOW) == 0
    report = ps.scorecard([path], {("2026-12-02", 10): {"completed": True, "status": "MS", "home": "A", "away": "B", "kickoff_utc": KICK, "ht": [1, 0], "ft90": [1, 2]}})
    assert report["n_paired"] == 1
    assert report["models"]["mevcut_ortak"]["htft"]["logloss"] == np.round(np.log(2), 5)
    assert report["models"]["mevcut_ortak"]["ft"]["top3"] == 1.
    assert ps.scorecard([path], {("2026-12-02", 10): {"completed": True, "status": "MS", "home": "A", "away": "B", "kickoff_utc": KICK, "ht": [2, 0], "ft90": [1, 2]}})["n_paired"] == 0


def test_late_stale_or_naive_quotes_do_not_open_shadow_record(tmp_path):
    for ix, (m, now) in enumerate([
        (MARKET, NOW + dt.timedelta(hours=2)),
        (MARKET, NOW + dt.timedelta(minutes=16)),
        ({**MARKET, "ref_fetched_utc": "2026-12-02T16:00:00"}, NOW),
        ({**MARKET, "ref_fetched_utc": "2026-12-02T18:20:00+00:00"}, NOW),
    ]):
        assert ps.freeze_batch(tmp_path / f"{ix}.jsonl", [m], {10: {"joint": example_joint()}}, now=now) == 0


def test_future_member_of_consensus_is_rejected(tmp_path):
    m = dict(MARKET, reference_members=[
        {"source": "Pinnacle", "at": NOW.isoformat()},
        {"source": "Betfair", "at": (NOW + dt.timedelta(minutes=2)).isoformat()},
    ])
    assert ps.freeze_batch(tmp_path / "scores.jsonl", [m], {10: {"joint": example_joint()}}, now=NOW) == 0
