"""Denetim O33: kombine kurucuda korner bacakları maç sonucuna (oyun durumuna) koşullu."""

import numpy as np
import pytest
from scipy.stats import poisson

from quantfoot.markets.bet_builder import OYUN_DURUMU_KORNER, oyun_durumu_korner, price_bet_builder
from quantfoot.markets.corners_cards import CardDistribution, CornerDistribution


def _joint(lh=1.5, la=1.1):
    ph, pa = poisson.pmf(np.arange(6), lh / 2), poisson.pmf(np.arange(6), la / 2)
    j = np.einsum("a,b,c,d->acbd", ph, pa, ph, pa)
    return j / j.sum()


def test_kosullu_tablolar_karisimda_kitabi_verir():
    c = CornerDistribution.from_expectations(5.5, 4.5)
    p_gd = np.array([0.05, 0.1, 0.2, 0.3, 0.2, 0.1, 0.05])
    out = oyun_durumu_korner(c.pmf, p_gd)
    assert out.shape == (7, *c.pmf.shape)
    assert np.allclose(out.sum(axis=(1, 2)), 1.0)
    assert np.abs(np.tensordot(p_gd, out, axes=1) - c.pmf).max() < 1e-10
    h, a = np.indices(c.pmf.shape)
    eh = (out * h).sum(axis=(1, 2))
    ea = (out * a).sum(axis=(1, 2))
    # geride kalan taraf daha çok korner kazanır
    assert eh[1] > eh[5] and ea[5] > ea[1]


def test_ev_kazanirken_ev_korner_ustunlugu_bagimsizdan_dusuk():
    j, c = _joint(), CornerDistribution.from_expectations(5.5, 4.5)
    ms1 = price_bet_builder(["MS 1", "Korner 1"], j, corners=c)
    ms2 = price_bet_builder(["MS 2", "Korner 1"], j, corners=c)
    assert ms1.correlation_ratio < 0.97
    assert ms2.correlation_ratio > 1.03
    assert price_bet_builder(["Korner 1"], j, corners=c).probability == pytest.approx(c.prob("Korner 1"))


def test_kart_bacaklari_bagimsiz_kalir():
    j, k = _joint(), CardDistribution.for_division("E0")
    q = price_bet_builder(["MS 1", "Kart 3.5 Üst"], j, cards=k)
    assert q.correlation_ratio == pytest.approx(1.0)


def test_carpan_tablosu_sekli():
    mh, ma = OYUN_DURUMU_KORNER
    assert len(mh) == len(ma) == 7
    assert mh[2] > 1 > mh[4] and ma[4] > 1 > ma[2]
