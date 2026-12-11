"""Regression tests for v31 independent audit findings."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from quantfoot.evaluation import metrics as M  # noqa: E402
# 1. Closed corner market bypass via casing / comma formatting


# 2. 3.5 Alt "only measured leagues" must reject unmeasured known divisions like D2


# 3. Missing offered / sharp reference confirmation fails closed in kupon_modu


# 4. Invalid probability rows must raise instead of defaulting to uniform 1/k


@pytest.mark.parametrize(
    "bad_probs",
    [
        np.array([[np.nan, np.nan, np.nan], [0.7, 0.2, 0.1]]),
        np.array([[0.0, 0.0, 0.0], [0.7, 0.2, 0.1]]),
        np.array([[0.6, -0.1, 0.5], [0.7, 0.2, 0.1]]),
        np.array([[np.inf, 0.2, 0.1], [0.7, 0.2, 0.1]]),
    ],
)
def test_v31_invalid_probs_raise_instead_of_uniform_fallback(bad_probs):
    y = np.array([0, 1])
    for fn in (M.multiclass_log_loss, M.multiclass_brier, M.ranked_probability_score, M.classwise_ece):
        with pytest.raises(ValueError):
            fn(bad_probs, y)


def test_v31_valid_slightly_unnormalized_probs_still_normalize():
    probs = np.array([[0.51, 0.30, 0.21], [0.20, 0.32, 0.50]])
    y = np.array([0, 2])
    assert np.isfinite(M.multiclass_log_loss(probs, y))
    assert np.isfinite(M.multiclass_brier(probs, y))


# 5. ZeroDivisionError in yuksek_oran target reachability / max_banko_total


