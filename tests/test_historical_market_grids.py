import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import skor_tahmin_olcum as score  # noqa: E402
import yari_motoru_backtest as half  # noqa: E402


def test_half_replay_uses_no_future_btts_fit_but_live_fit_can(monkeypatch):
    from quantfoot.models import kapanis_motoru as closing

    data = pd.DataFrame([{"PSHome": 2.0, "PSDraw": 3.5, "PSAway": 4.0,
                          "PSOver25": 1.9, "PSUnder25": 1.95}])
    calls = []

    def fake_grid(p, over, *, btts_calibration=closing.BTTS_CALIBRATION):
        calls.append(btts_calibration)
        return np.zeros((len(p), 11, 11))

    monkeypatch.setattr(half, "score_grid_from_market", fake_grid)
    half.priced_grids(data)
    assert calls == [None]
    half.priced_grids(data, use_live_calibration=True)
    assert calls[-1] == closing.BTTS_CALIBRATION


def test_score_replay_grid_does_not_default_to_live_btts_fit(monkeypatch):
    calls = []

    def fake_grid(p, over, **kwargs):
        calls.append(kwargs)
        return np.zeros((len(p), 11, 11))

    monkeypatch.setattr(score.km, "score_grid_from_market", fake_grid)
    score.grids(np.array([[.5, .25, .25]]), None, implied_total=False)
    assert calls == [{"implied_total": False, "btts_calibration": None}]


def test_half_archive_preserves_reported_zero_not_partial_or_impossible_scores(tmp_path):
    path = tmp_path / "matches.csv"
    path.write_text(
        "Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway,PSHome,PSDraw,PSAway,PSOver25,PSUnder25\n"
        "E0,2025-08-01,A,B,1,0,0,0,2,3,4,1.9,1.9\n"
        "E0,2025-08-02,A,B,1,0,0,,2,3,4,1.9,1.9\n"
        "E0,2025-08-03,A,B,1,0,-1,0,2,3,4,1.9,1.9\n"
        "E0,2025-08-04,A,B,1,0,0.5,0,2,3,4,1.9,1.9\n"
        "E0,2025-08-05,A,B,1,0,2,0,2,3,4,1.9,1.9\n",
        encoding="utf-8",
    )
    assert half.load(path).HTHome.tolist() == [0]


def test_half_backtest_returns_empty_grids_for_incomplete_two_way_quote():
    df = pd.DataFrame([{"PSHome": 2.0, "PSDraw": 3.5, "PSAway": 4.0,
                        "PSOver25": 1.9, "PSUnder25": np.nan}])
    priced, grids = half.priced_grids(df)
    assert priced.empty
    assert grids.shape == (0, half.N, half.N)


def test_score_replay_does_not_score_empty_half_cohort():
    assert score.ht_metrics(np.zeros((0, score.N, score.N)), None,
                            np.array([]), np.array([]), np.array([])) == {}
