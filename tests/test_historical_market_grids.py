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
