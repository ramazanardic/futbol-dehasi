import numpy as np

import arsiv_hata_taramasi as H


def test_bh_yalniz_guclu_testi_tutar():
    assert H.bh([1e-6, 0.2, 0.5, 0.9]) == [True, False, False, False]
    assert H.bh([0.5, 0.6]) == [False, False]


def test_murphy_ayrisimi_brierle_tutarli():
    rng = np.random.default_rng(3)
    p = rng.uniform(0.1, 0.9, 20000)
    y = (rng.uniform(size=p.size) < p).astype(float)
    m = H.murphy(p, y)
    assert m["kalibrasyon"] < 0.001  # iyi kalibre
    assert abs(m["brier"] - (m["kalibrasyon"] - m["ayirma"] + m["belirsizlik"])) < 0.003


def test_kumeli_se_ve_ondalik():
    d = np.array([1.0, 1.0, -1.0, -1.0])
    g = np.array(["a", "a", "b", "b"])
    assert H.cluster_se(d, g) > H.cluster_se(d, np.array(["a", "b", "c", "d"]))
    dec = H.deciles(np.arange(100.0))
    assert dec.min() == 0 and dec.max() == 9 and (np.bincount(dec) == 10).all()
