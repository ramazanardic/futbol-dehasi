"""Does the model add information to the market? Pooling-weight test and closing-line value.

Pooling test (Pitcan 2026, arXiv:2608.11505): combine market and model probabilities in a
logarithmic opinion pool

    p_w  proportional to  p_market^(1 - w) * p_model^w ,   w in [0, 1]

and choose w by minimum mean log-loss on settled matches. w = 0 means the model carries no
information the (margin-free) market price has not already absorbed. A bootstrap over
matches gives a confidence interval; only an interval clearly above 0 is evidence of an edge.

Closing-line value (CLV): beating the closing price is a far less noisy indicator of skill
than realised profit (Kaunitz et al. 2017, arXiv:1710.02824).
    raw CLV  = taken_odds / closing_odds - 1
    fair CLV = taken_odds * p_close_fair - 1   (expected value at the margin-free closing price)
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from quantfoot.evaluation.metrics import bootstrap_means

GRID = np.round(np.linspace(0.0, 1.0, 101), 2)


def log_pool(p_market: np.ndarray, p_model: np.ndarray, w: float) -> np.ndarray:
    """Logarithmic opinion pool of two (n, k) probability arrays."""
    lm = np.log(np.clip(p_market, 1e-12, 1.0))
    lf = np.log(np.clip(p_model, 1e-12, 1.0))
    z = (1.0 - w) * lm + w * lf
    z -= z.max(axis=1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(axis=1, keepdims=True)


def _pool_losses(p_market: np.ndarray, p_model: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Per-match log-loss for every grid weight: shape (len(GRID), n)."""
    rows = np.arange(len(y))
    return np.stack([-np.log(np.clip(log_pool(p_market, p_model, w)[rows, y], 1e-12, 1.0)) for w in GRID])


def _cross_fit_loss(losses: np.ndarray, folds: int) -> float:
    """Mean log loss when each block's weight is chosen on the other blocks only."""
    n = losses.shape[1]
    if folds < 2 or n < folds:
        return float("nan")
    total = losses.sum(axis=1)
    out = 0.0
    for block in np.array_split(np.arange(n), folds):
        held = losses[:, block].sum(axis=1)
        out += float(held[int(np.argmin(total - held))])
    return out / n


def bh_adjust(p_values) -> np.ndarray:
    """Benjamini-Hochberg adjusted p values (false discovery rate), same order as the input; NaN stays NaN."""
    p = np.asarray(p_values, dtype=float)
    out = np.full(p.shape, np.nan)
    ok = np.flatnonzero(np.isfinite(p))
    if not len(ok):
        return out
    order = ok[np.argsort(p[ok])]
    m = len(order)
    scaled = p[order] * m / np.arange(1, m + 1)
    out[order] = np.minimum(1.0, np.minimum.accumulate(scaled[::-1])[::-1])
    return out


@dataclass(frozen=True)
class PoolResult:
    n: int
    weight: float
    ci_low: float
    ci_high: float
    logloss_market: float
    logloss_model: float
    logloss_pool: float
    # ``logloss_pool`` picks w on the same matches it scores, so it can only flatter the pool. The cross-fitted
    # value picks w on the other folds (contiguous blocks, in input order) and scores the held-out one.
    logloss_pool_oos: float = float("nan")
    # One-sided bootstrap p value for w > 0: share of resamples whose best weight is 0.
    p_value: float = float("nan")


def pooling_test(
    p_market: np.ndarray,
    p_model: np.ndarray,
    y: np.ndarray,
    n_boot: int = 1000,
    seed: int = 7,
    groups: np.ndarray | None = None,
    folds: int = 5,
) -> PoolResult:
    """Fit the pooling weight and a percentile bootstrap interval.

    Maçlar yeniden örneklenir; ``groups`` (ör. gün) verilirse aynı gruptaki maçlar birlikte çekilir.
    Many slices tested at once (leagues) should be read through ``bh_adjust`` of their ``p_value``.
    """
    p_market = np.asarray(p_market, dtype=float)
    p_model = np.asarray(p_model, dtype=float)
    y = np.asarray(y, dtype=int)
    if len(y) == 0:
        raise ValueError("Sonuçlanmış maç yok.")
    losses = _pool_losses(p_market, p_model, y)
    mean = losses.mean(axis=1)
    best = int(np.argmin(mean))
    if groups is None:
        sums = losses
    else:
        g = np.asarray(groups)
        if len(g) != len(y):
            raise ValueError("groups ile y aynı uzunlukta olmalı.")
        _, inv = np.unique(g, return_inverse=True)
        sums = np.stack([np.bincount(inv, weights=row) for row in losses])
    rng = np.random.default_rng(seed)
    boots = np.empty(n_boot)
    for b in range(n_boot):
        idx = rng.integers(0, sums.shape[1], sums.shape[1])
        boots[b] = GRID[int(np.argmin(sums[:, idx].sum(axis=1)))]
    return PoolResult(
        logloss_pool_oos=_cross_fit_loss(losses, folds),
        p_value=float(np.mean(boots <= 0.0)),
        n=len(y),
        weight=float(GRID[best]),
        ci_low=float(np.quantile(boots, 0.025)),
        ci_high=float(np.quantile(boots, 0.975)),
        logloss_market=float(mean[0]),
        logloss_model=float(mean[-1]),
        logloss_pool=float(mean[best]),
    )


def raw_clv(taken_odds: float, closing_odds: float) -> float:
    return float(taken_odds) / float(closing_odds) - 1.0


def fair_clv(taken_odds: float, p_close_fair: float) -> float:
    return float(taken_odds) * float(p_close_fair) - 1.0


def mean_with_ci(
    values: list[float], n_boot: int = 2000, seed: int = 11, groups: list | None = None
) -> tuple[float, float, float] | None:
    """Mean and 95% bootstrap interval of a list (None when empty).

    ``groups`` (ör. maç kimliği) verilirse aynı maçın birden çok bahsi birlikte yeniden örneklenir.
    """
    raw = np.asarray(values, dtype=float)
    ok = np.isfinite(raw)
    v = raw[ok]
    if v.size == 0:
        return None
    g = None if groups is None else np.asarray(groups)[ok]
    boots = bootstrap_means(v, groups=g, n_boot=n_boot, seed=seed)
    return float(v.mean()), float(np.quantile(boots, 0.025)), float(np.quantile(boots, 0.975))
