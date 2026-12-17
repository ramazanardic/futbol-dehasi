"""Denetim O31: korner 1/X/2 toplam ve takım dağılımlarıyla tutarlı tek bir ortak tablodan gelir."""

import numpy as np
import pandas as pd
import pytest

from quantfoot.markets import korner_kart_piyasa as kk
from quantfoot.markets.korner_kart_piyasa import K, _convolve, _nb_pmf, ortak_korner

TOPLAM = K[:, None] + K[None, :]


def _tablo(mh, ma, r=1.4, rt=1.15):
    mh, ma = np.atleast_1d(mh).astype(float), np.atleast_1d(ma).astype(float)
    ph, pa, pt = _nb_pmf(mh, r), _nb_pmf(ma, r), _nb_pmf(mh + ma, rt)
    return ph, pa, pt, ortak_korner(ph, pa, pt)


def test_tablo_uc_marjinali_birlikte_tasir():
    ph, pa, pt, m = _tablo([6.2, 4.0], [3.9, 5.5])
    assert np.abs(m.sum(2) - ph).max() < 1e-5
    assert np.abs(m.sum(1) - pa).max() < 1e-5
    tot = np.stack([m[:, TOPLAM == k].sum(1) for k in range(len(K))], 1)
    assert np.abs(tot - pt).max() < 1e-5
    assert (m >= 0).all()


def test_dar_toplam_yayilimi_kornerleri_ters_baglar():
    _, _, _, m = _tablo(5.5, 4.5)
    m = m[0] / m[0].sum()
    eh, ea = (m.sum(1) * K).sum(), (m.sum(0) * K).sum()
    cov = (m * np.outer(K - eh, K - ea)).sum()
    assert cov < 0


def test_toplam_bagimsiz_evrisimse_tablo_bagimsiz_kalir():
    ph, pa = _nb_pmf(np.array([5.0]), 1.4), _nb_pmf(np.array([4.0]), 1.4)
    pt = _convolve(ph, pa)
    m = ortak_korner(ph, pa, pt)
    assert np.abs(m - ph[:, :, None] * pa[:, None, :]).max() < 1e-9


class _Sahte(kk.KornerKartModel):
    def __init__(self):
        self.corner_ratio, self.total_corner_ratio = 1.4, 1.15

    def expected(self, X):
        n = len(X)
        return {"hc": np.full(n, 5.0), "ac": np.full(n, 5.0), "hk": np.full(n, 2.0), "ak": np.full(n, 2.0)}


def test_line_probs_1x2_ortak_tablodan():
    p = _Sahte().line_probs(pd.DataFrame(index=[0])).iloc[0]
    assert p["Korner 1"] + p["Korner X"] + p["Korner 2"] == pytest.approx(1.0, abs=1e-6)
    # eşit güçte ters bağ farkın yayılımını artırır: beraberlik bağımsız çarpımdan düşük
    ph = _nb_pmf(np.array([5.0]), 1.4)
    bagimsiz_x = (ph[0] * ph[0]).sum()
    assert p["Korner X"] < bagimsiz_x
    assert p["Korner 1"] == pytest.approx(p["Korner 2"], abs=1e-6)
