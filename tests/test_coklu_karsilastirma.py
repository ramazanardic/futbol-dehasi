"""Y17: havuz ağırlığı örnek dışı ölçülür ve çok sayıda dilim BH ile düzeltilir."""

import numpy as np

from quantfoot.evaluation.market_benchmark import _cross_fit_loss, bh_adjust, pooling_test


def test_bh_el_hesabi():
    # p = (0,01, 0,04, 0,03, 0,20), m = 4: sıralı p·m/i = 0,04, 0,06, 0,0533, 0,20 → kümülatif min sağdan.
    q = bh_adjust([0.01, 0.04, 0.03, 0.20])
    assert np.allclose(q, [0.04, 0.0533333, 0.0533333, 0.20], atol=1e-6)
    q = bh_adjust([0.5, np.nan, 0.01])
    assert np.isnan(q[1]) and np.allclose(q[[0, 2]], [0.5, 0.02])
    assert bh_adjust([]).size == 0


def test_bilgisiz_modelde_orneklem_ici_havuz_iyimser_disi_degil():
    rng = np.random.default_rng(3)
    n = 3000
    p_true = rng.dirichlet([4, 3, 3], n)
    y = np.array([rng.choice(3, p=p) for p in p_true])
    noise = rng.dirichlet([3, 3, 3], n)  # piyasaya bilgi eklemeyen model
    r = pooling_test(p_true, noise, y, n_boot=200)
    assert r.logloss_pool <= r.logloss_market + 1e-12
    assert r.logloss_pool_oos >= r.logloss_pool - 1e-12
    assert r.p_value > 0.05


def test_bilgili_modelde_w_pozitif_ve_p_kucuk():
    rng = np.random.default_rng(4)
    n = 4000
    p_true = rng.dirichlet([2, 2, 2], n)
    y = np.array([rng.choice(3, p=p) for p in p_true])
    market = 0.5 * p_true + 0.5 / 3  # piyasa gerçeğin yarısını görüyor
    r = pooling_test(market, p_true, y, n_boot=200)
    assert r.weight > 0.3 and r.p_value < 0.01
    assert r.logloss_pool_oos < r.logloss_market


def test_cross_fit_bloklari_ayri_secer():
    # İki ağırlık, iki blok: her blok kendi en iyisini göremez, ötekinin seçtiğini alır.
    losses = np.array([[1.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 1.0]])
    assert _cross_fit_loss(losses, 2) == 1.0
    assert np.isnan(_cross_fit_loss(losses, 1))
