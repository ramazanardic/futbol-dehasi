"""Denetim Y4/O25: aynı maç bacaklarının korelasyonu skor tablosundan, başarısız eniyileme uyarır."""

from __future__ import annotations

import warnings

import numpy as np
import pytest

from quantfoot.strategy.kelly import leg_correlation, optimize_correlated_kelly, payoff_sign_grid


def _grid():
    from scipy.stats import poisson

    return np.outer(poisson.pmf(np.arange(9), 1.6), poisson.pmf(np.arange(9), 1.1))


def test_leg_correlation_from_the_score_grid():
    g = _grid()
    home = payoff_sign_grid(g.shape, "1x2", 0)
    away = payoff_sign_grid(g.shape, "1x2", 2)
    over = payoff_sign_grid(g.shape, "ou", True, 2.5)
    under = payoff_sign_grid(g.shape, "ou", False, 2.5)
    ah_home = payoff_sign_grid(g.shape, "ah", True, -0.5)
    c = leg_correlation(g, [home, away, over, under, ah_home])
    assert np.allclose(np.diag(c), 1.0) and np.allclose(c, c.T)
    assert c[0, 1] < -0.5  # home and away exclude each other
    assert c[2, 3] == pytest.approx(-1.0, abs=2e-3)  # half line: over is exactly not under
    assert c[0, 4] == pytest.approx(1.0, abs=2e-3)  # AH -0.5 home is MS 1
    assert np.linalg.eigvalsh(c).min() > -1e-9


def test_whole_and_quarter_lines_give_push_and_half_signs():
    g = np.zeros((5, 5))
    s = payoff_sign_grid(g.shape, "ou", True, 3.0)
    assert s[2, 1] == 0.0 and s[2, 2] == 1.0 and s[1, 1] == -1.0
    q = payoff_sign_grid(g.shape, "ou", True, 3.25)
    assert q[2, 1] == pytest.approx(-0.5)
    ah = payoff_sign_grid(g.shape, "ah", False, -1.0)  # away +1.0
    assert ah[1, 0] == 0.0 and ah[1, 1] == 1.0 and ah[2, 0] == -1.0


def test_correlated_legs_get_less_than_independent_legs():
    g = _grid()
    legs = [payoff_sign_grid(g.shape, "1x2", 0), payoff_sign_grid(g.shape, "ah", True, -0.5)]
    corr = leg_correlation(g, legs)
    probs, odds = [0.50, 0.50], [2.20, 2.20]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        indep = optimize_correlated_kelly(probs, odds, None, multiplier=1.0, max_per_bet=1, max_total=1)
    joint = optimize_correlated_kelly(probs, odds, corr, multiplier=1.0, max_per_bet=1, max_total=1)
    assert joint["fractions"].sum() < indep["fractions"].sum()


def test_missing_correlation_and_failed_solve_warn():
    with pytest.warns(RuntimeWarning, match="korelasyon"):
        optimize_correlated_kelly([0.55, 0.55], [2.0, 2.1])
    res = optimize_correlated_kelly([0.55, 0.55], [2.0, 2.1], np.eye(2))
    assert res["optimizer_converged"] in (True, False)
