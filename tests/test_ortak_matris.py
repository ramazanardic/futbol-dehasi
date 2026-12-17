"""Ortak olasılık matrisi: marjinaller korunur, pazarlar çapraz tutarlı, yarılar maç sonucuna toplanır."""

from __future__ import annotations

import numpy as np
import pytest

from quantfoot.models.kapanis_motoru import calibrate_1x2
from quantfoot.models.ortak_matris import en_olasi_skorlar, ortak_dagilim, tum_pazarlar, tutarlilik_hatasi
from quantfoot.models.yari_motoru import N


@pytest.mark.parametrize("p1x2,ust", [((0.5, 0.27, 0.23), 0.55), ((0.2, 0.25, 0.55), None), ((0.75, 0.16, 0.09), 0.7)])
def test_marjinaller_ve_tutarlilik(p1x2, ust) -> None:
    j = ortak_dagilim(p1x2, ust, division="E0")
    p = tum_pazarlar(j)
    ms = calibrate_1x2(np.array(p1x2))[0]  # 1X2 the matrix is raked onto (uç olasılık düzeltmesiyle)
    assert p["MS 1"] == pytest.approx(ms[0], abs=1e-6)
    assert p["MS 2"] == pytest.approx(ms[2], abs=1e-6)
    if ust is not None:
        assert p["2.5 Üst"] == pytest.approx(ust, abs=1e-6)
    assert tutarlilik_hatasi(p) < 1e-9
    for ad in ("İY 0.5 Üst", "İY 1.5 Üst", "2Y 1.5 Üst", "İki Yarıda KG Var", "3.5 Üst", "4.5 Üst", "5.5 Üst"):
        assert 0.0 <= p[ad] <= 1.0


def test_yari_skorlari_mac_sonucuna_toplanir() -> None:
    j = ortak_dagilim((0.45, 0.28, 0.27), 0.5)
    h, a, h1, a1 = np.indices(j.shape)
    assert j[(h1 > h) | (a1 > a)].sum() < 1e-12  # İY golü MS golünü aşamaz
    ft = j.sum(axis=(2, 3))
    assert ft.shape == (N, N) and ft.sum() == pytest.approx(1.0)


def test_en_olasi_skorlar_sirali() -> None:
    s = en_olasi_skorlar(ortak_dagilim((0.5, 0.27, 0.23), 0.5))
    assert len(s) == 3 and s[0][1] >= s[1][1] >= s[2][1]


def test_gecersiz_girdi() -> None:
    with pytest.raises(ValueError):
        ortak_dagilim((0.5, 0.0, 0.5))
