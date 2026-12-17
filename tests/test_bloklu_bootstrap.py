"""Denetim Y16: bağımlı satırlar (aynı maç, aynı gün) bootstrap'ta birlikte çekilir."""

from __future__ import annotations

import numpy as np
import pytest

from quantfoot.evaluation.market_benchmark import mean_with_ci, pooling_test
from quantfoot.evaluation.metrics import bootstrap_mean_ci, bootstrap_means, cluster_mean_se
from quantfoot.evaluation.yuksek_oran_backtest import paired_delta


def _kumeli(n_kume: int = 200, boy: int = 10, seed: int = 1) -> tuple[np.ndarray, np.ndarray]:
    """Her kümede tek bir ortak şok: satırlar küme içinde tamamen bağımlı."""
    rng = np.random.default_rng(seed)
    sok = rng.normal(0.0, 1.0, n_kume)
    return np.repeat(sok, boy), np.repeat(np.arange(n_kume), boy)


def test_singleton_groups_match_plain_bootstrap_and_se():
    rng = np.random.default_rng(3)
    x = rng.normal(size=500)
    np.testing.assert_allclose(bootstrap_means(x, n_boot=300), bootstrap_means(x, np.arange(500), n_boot=300))
    assert cluster_mean_se(x) == pytest.approx(x.std(ddof=1) / np.sqrt(x.size))
    assert cluster_mean_se(x, np.arange(500)) == pytest.approx(x.std(ddof=1) / np.sqrt(x.size))


def test_grouped_interval_reflects_cluster_dependence():
    x, g = _kumeli()
    lo_i, hi_i = bootstrap_mean_ci(x)
    lo_k, hi_k = bootstrap_mean_ci(x, groups=g)
    # 10 kopya, bağımsız sayılınca aralık yaklaşık sqrt(10) kat dar çıkar
    assert (hi_k - lo_k) / (hi_i - lo_i) == pytest.approx(np.sqrt(10), rel=0.2)
    assert cluster_mean_se(x, g) / cluster_mean_se(x) == pytest.approx(np.sqrt(10), rel=0.05)


def test_grouped_bootstrap_weights_unequal_groups_by_rows():
    x = np.array([1.0, 1.0, 1.0, 0.0])
    g = np.array(["a", "a", "a", "b"])
    m = bootstrap_means(x, g, n_boot=4000, seed=0)
    # iki küme çekilir: (a,a)=1, (a,b)=3/4, (b,b)=0; satır sayısına göre ağırlıklı
    assert set(np.round(np.unique(m), 6)) <= {0.0, 0.75, 1.0}
    assert m.mean() == pytest.approx(0.625, abs=0.02)


def test_default_n_boot_is_at_least_2000():
    assert bootstrap_means(np.arange(10.0)).size >= 2000


def test_mismatched_groups_raise():
    with pytest.raises(ValueError):
        bootstrap_means(np.arange(3.0), np.arange(2))


def test_paired_delta_t_shrinks_under_clustering():
    x, g = _kumeli(seed=5)
    a = np.zeros_like(x)
    b = x + 0.3
    assert abs(paired_delta(a, b, g)["t"]) < abs(paired_delta(a, b)["t"]) / 2.5
    assert paired_delta(a, b, g)["fark"] == paired_delta(a, b)["fark"]


def test_mean_with_ci_groups_drop_nonfinite_together():
    x, g = _kumeli(n_kume=100)
    vals = list(x) + [np.nan]
    grp = list(g) + [999]
    m, lo, hi = mean_with_ci(vals, groups=grp)
    assert m == pytest.approx(x.mean())
    m0, lo0, hi0 = mean_with_ci(list(x))
    assert hi - lo > 2 * (hi0 - lo0)


def test_pooling_test_groups_same_point_estimate():
    rng = np.random.default_rng(2)
    n = 400
    pm = rng.dirichlet([5, 3, 4], n)
    pmod = rng.dirichlet([4, 3, 5], n)
    y = np.array([rng.choice(3, p=p) for p in pm])
    a = pooling_test(pm, pmod, y, n_boot=100)
    b = pooling_test(pm, pmod, y, n_boot=100, groups=np.arange(n) // 8)
    assert a.weight == b.weight and a.logloss_pool == b.logloss_pool
    assert b.ci_low <= b.weight <= b.ci_high
