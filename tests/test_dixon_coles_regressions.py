"""Regressions for the Dixon-Coles scoring distribution and fitting objective."""
import numpy as np
import pytest
from scipy.optimize import check_grad
from scipy.stats import poisson

from quantfoot import cli
from quantfoot.models import dixon_coles as dc


@pytest.mark.parametrize("rho", [-0.25, 0.0, 0.25])
def test_extreme_fixture_preserves_poisson_marginals_and_retains_nine_goals(monkeypatch, rho):
    model = dc.TimeDecayedDixonColes()
    model.rho = rho
    monkeypatch.setattr(model, "expected_goals", lambda *a, **kw: (6.0, 7.0))
    mat = model.score_matrix("A", "B")
    support = np.arange(mat.shape[0])
    assert mat.shape[0] > 9 and mat[9, 0] > 0.0
    assert mat.min() >= 0.0 and mat.sum() == pytest.approx(1.0)
    assert poisson.sf(support[-1], 6) + poisson.sf(support[-1], 7) <= 1e-6
    for actual, rate in [(mat.sum(axis=1), 6), (mat.sum(axis=0), 7)]:
        expected = poisson.pmf(support, rate)
        np.testing.assert_allclose(actual, expected / expected.sum(), atol=1e-14)
    assert model.predict_1x2("A", "B").sum() == pytest.approx(1.0)


def test_goal_cap_bounds_blended_targets_without_relabeling_real_scores(monkeypatch):
    model = dc.TimeDecayedDixonColes()

    def objective(params, n, hi, ai, h, a, w, m00, m01, m10, m11, neutral):
        np.testing.assert_allclose(h, [4.0, 0.5])
        np.testing.assert_allclose(a, [4.0, 4.0])
        assert m01.tolist() == [False, True]
        return 0.0, np.zeros_like(params)

    monkeypatch.setattr(model, "_nll_and_grad", objective)
    model.fit(
        ["A", "B"],
        ["B", "A"],
        [8, 0],
        [0, 1],
        [0, 1],
        home_xg=[2, 1],
        away_xg=[12, 10],
        xg_weight=0.5,
        goal_cap=4.0,
    )


def test_analytical_gradients_match_clipped_objective():
    model = dc.TimeDecayedDixonColes()
    hi, ai = np.array([0, 1, 0, 1]), np.array([1, 0, 1, 0])
    h, a = np.array([0, 1, 3, 0]), np.array([1, 0, 2, 0])
    masks = [(h == x) & (a == y) for x, y in [(0, 0), (0, 1), (1, 0), (1, 1)]]
    x = np.array([2.0, -1.5, 1.6, -1.8, 0.42, -0.03, 0.1])

    def objective(v):
        return model._nll_and_grad(v, 2, hi, ai, h, a, np.ones(4), *masks)

    assert check_grad(lambda v: objective(v)[0], lambda v: objective(v)[1], x, epsilon=1e-7) < 1e-4


def test_cli_blend_keeps_larger_support():
    a, b = np.zeros((9, 9)), np.zeros((15, 15))
    a[1, 0], b[10, 1] = 1.0, 1.0
    mat = cli._blend_score_matrices((a, b), (0.3, 0.7))
    assert mat[1, 0] == pytest.approx(0.3)
    assert mat[10, 1] == pytest.approx(0.7)
    assert mat.sum() == pytest.approx(1.0)
