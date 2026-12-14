import numpy as np
import pandas as pd
import pytest

from advanced_ml_shadow import KEY, SCORES, FEATURES, clean, features, labels, losses


def sample():
    rows = []
    for i in range(8):
        rows.append(["E0", f"2023-01-{i+1:02}", "A", "B", 2, 1, 1, 0])
    return pd.DataFrame(rows, columns=KEY+SCORES)


def test_scope_conflicts_and_invalid_halves():
    d = sample()
    extra = pd.DataFrame([
        ["WSL", "2023-01-01", "C", "D", 2, 1, 1, 0],
        ["E0", "2023-01-02", "A", "B", 3, 1, 1, 0],
        ["E0", "2023-01-03", "A", "C", 2, 1, 1, 0],
        ["E0", "2023-01-09", "C", "D", 1, 0, 2, 0],
        ["E0", "2023-01-10", "C Women", "D", 1, 0, 0, 0],
    ], columns=KEY+SCORES)
    out = clean(pd.concat([d, extra], ignore_index=True))
    assert len(out) == 6
    assert set(out.Division) == {"E0"}


def test_current_and_future_scores_do_not_change_current_features():
    d = sample()
    a = features(clean(d))
    changed = d.copy()
    changed.loc[4:, SCORES] = [7, 6, 4, 3]
    b = features(clean(changed))
    assert len(a) == 4
    np.testing.assert_allclose(a.iloc[0][FEATURES].astype(float), b.iloc[0][FEATURES].astype(float))
    assert a.iloc[0].six_plus == 0 and b.iloc[0].six_plus == 1


def test_half_targets_and_probability_validation():
    assert labels(4, 2, 2, 1) == (0, 1, 1, 1, 1, 1)
    assert labels(3, 1, 2, 0) == (0, 0, 1, 0, 1, 0)
    ll, br = losses([[.25, .75]], [1])
    assert ll[0] == pytest.approx(-np.log(.75))
    assert br[0] == pytest.approx(.125)
    with pytest.raises(ValueError):
        losses([[.2, .2]], [0])
