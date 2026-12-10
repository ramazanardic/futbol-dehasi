"""Scoring helpers of scripts/model_piyasa_karsilastirma.py agree with the engine's reference metrics."""

import numpy as np
import pytest

import model_piyasa_karsilastirma as mp
from quantfoot.models.probability_fusion import brier_score, log_loss, ranked_probability_score


def test_vectorised_scores_match_reference_metrics():
    rng = np.random.default_rng(1)
    p = rng.dirichlet([2, 1.5, 2], size=200)
    y = rng.integers(0, 3, 200)
    assert mp.rps_rows(p, y).mean() == pytest.approx(ranked_probability_score(p.tolist(), y.tolist()), abs=1e-9)
    assert mp.logloss_rows(p, y).mean() == pytest.approx(log_loss(p.tolist(), y.tolist()), abs=1e-9)
    assert mp.brier_rows(p, y).mean() == pytest.approx(brier_score(p.tolist(), y.tolist()), abs=1e-9)


def test_paired_ci_brackets_the_mean():
    diff = np.random.default_rng(2).normal(0.01, 0.05, 500)
    mean, lo, hi = mp.paired_ci(diff)
    assert lo < mean < hi and mean == pytest.approx(diff.mean())
