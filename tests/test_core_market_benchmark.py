from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))

import numpy as np

from backtest_core_markets import compare, replay, probs


def samples():
    # Eighty historical games in a single day suffice for the league and venue gates.
    return [('L', 1, 'A', 'B', i % 3, i % 2, 2.0, 3.0, 4.0, 1.9, 1.9)
            for i in range(80)]


def test_no_same_day_leakage():
    base = samples()
    a = [('L', 2, 'A', 'B', 0, 0, 2, 3, 4, 2, 2), ('L', 2, 'A', 'B', 0, 1, 2, 3, 4, 2, 2)]
    b = [('L', 2, 'A', 'B', 8, 8, 2, 3, 4, 2, 2), a[1]]
    x, y = list(replay(base+a, 2)), list(replay(base+b, 2))
    assert len(x) == len(y) == 2
    assert x[1][3:7] == y[1][3:7] and x[0][3:7] == x[1][3:7]


def test_per_market_sample_and_no_btts_market_proxy():
    rows = list(replay(samples() + [('L', 2, 'A', 'B', 1, 2, 2, 3, 4, np.nan, np.nan)], 2))
    info = compare(rows)
    assert info["1X2"]["paired_pinnacle"]["n"] == 1
    assert info["2.5 Alt/Üst"]["football"]["team"]["n"] == 1
    assert info["2.5 Alt/Üst"]["paired_pinnacle"]["n"] == 0
    assert info["KG Var/Yok"]["paired_pinnacle"]["n"] == 0
    for market in probs(np.array([1.5]), np.array([1.2])):
        assert np.allclose(market.sum(axis=1), 1)
