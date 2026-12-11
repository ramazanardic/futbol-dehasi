import importlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from quantfoot.evaluation.yuksek_oran_backtest import outcomes

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))


def _script(monkeypatch, name):
    monkeypatch.setenv("QUANTFOOT_AI", "chatgbttahmin")
    return importlib.import_module(name)


def test_high_odds_outcome_requires_away_half():
    df = pd.DataFrame({"FTHome": [1], "FTAway": [1], "HTHome": [1], "HTAway": [np.nan],
                       "HomeCorners": [3], "AwayCorners": [4]})
    assert not outcomes(df)["ht_ok"][0]


