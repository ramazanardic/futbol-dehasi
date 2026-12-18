import numpy as np

import tahmin_teshis as tt


def test_platt_recovers_known_miscalibration():
    rng = np.random.default_rng(3)
    p = rng.uniform(0.02, 0.98, 40000)
    z = np.log(p / (1 - p))
    y = (rng.uniform(size=p.size) < 1 / (1 + np.exp(-(0.8 * z - 0.3)))).astype(float)
    a, b = tt._platt_fit(p, y)
    assert abs(a - 0.8) < 0.05 and abs(b + 0.3) < 0.05


def test_recalibration_never_uses_test_season():
    rng = np.random.default_rng(5)
    n = 3000
    season = np.repeat([2020, 2021, 2022], n)
    P = rng.uniform(0.1, 0.9, (3 * n, 1))
    Y = (rng.uniform(size=(3 * n, 1)) < P).astype(float)
    Q1, test, _ = tt.recalibrated(P, Y, season)
    Y2 = Y.copy()
    Y2[season == 2022] = 1 - Y2[season == 2022]  # test sezonunun sonucunu değiştirmek tahmini değiştirmemeli
    Q2, _, _ = tt.recalibrated(P, Y2, season)
    assert np.allclose(Q1[season == 2022], Q2[season == 2022])
    assert not test[season == 2020].any() and np.allclose(Q1[season == 2020], P[season == 2020])


def test_band_comparison_signs():
    p = np.full(200, 0.05)
    q = np.full(200, 0.20)
    y = np.zeros(200)
    rows = tt.bant_kiyasi(p, q, y, np.arange(200))
    assert rows[0]["bant"] == "%0-10" and rows[0]["fark"][2] < 0
    assert tt._anlamli(rows[0]["fark"]) == "motor iyi"
