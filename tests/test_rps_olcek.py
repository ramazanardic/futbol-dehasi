import numpy as np

from quantfoot.evaluation.metrics import ranked_probability_score


def test_rps_1x2_unchanged():
    p = np.array([[0.5, 0.3, 0.2], [0.1, 0.2, 0.7]])
    y = np.array([0, 2])
    want = np.mean([0.5 * ((0.5 - 1) ** 2 + (0.8 - 1) ** 2), 0.5 * (0.1**2 + 0.3**2)])
    assert abs(ranked_probability_score(p, y) - want) < 1e-12


def test_rps_scaled_by_outcome_count():
    # en kötü tahmin her K'da 1 verir: olasılığın tamamı uçtaki yanlış sonuçta
    for k in (2, 3, 5, 8):
        p = np.zeros((1, k))
        p[0, -1] = 1.0
        assert abs(ranked_probability_score(p, np.array([0])) - 1.0) < 1e-12
