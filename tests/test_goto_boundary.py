"""Goto devig never prices a quoted outcome as impossible."""

import numpy as np

from quantfoot.markets.consensus import BookmakerQuote, precision_weighted_consensus
from quantfoot.markets.devig import devig, devig_batch


def test_extreme_longshot_stays_positive():
    for odds in ([1.02, 26.0, 67.0], [1.10, 5.5, 15.0], [48.58, 21.59, 1.02]):
        p = devig(odds, method="goto").probabilities
        assert p.min() > 1e-3
        assert abs(p.sum() - 1.0) < 1e-9
        assert np.argsort(p).tolist() == np.argsort(-np.asarray(odds)).tolist()


def test_batch_matches_single_rows():
    rows = np.array([[1.02, 26.0, 67.0], [2.0, 3.4, 4.0], [1.10, 5.5, 15.0]])
    batch = devig_batch(rows, method="goto")
    for i, row in enumerate(rows):
        assert np.allclose(batch[i], devig(row, method="goto").probabilities)


def test_ordinary_rows_unchanged():
    p = devig([2.0, 3.4, 4.0], method="goto").probabilities
    assert np.allclose(p, [0.4871, 0.2788, 0.2342], atol=5e-4)


def test_consensus_keeps_longshot():
    cons = precision_weighted_consensus([BookmakerQuote("pinnacle", (1.02, 26.0, 67.0)),
                                         BookmakerQuote("bet365", (1.01, 21.0, 51.0))])
    assert min(cons.probabilities) > 1e-3
