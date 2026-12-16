"""Kayan konformal tahminci: nicelik, küme kuralı, gün kapanışı ve sentetik kapsama güvencesi."""

from __future__ import annotations

import numpy as np
import pytest

from quantfoot.evaluation.konformal import KayanKonformal, lac_esigi, tahmin_kumesi


def test_lac_esigi_sonlu_orneklem_duzeltmesi() -> None:
    puanlar = [i / 10 for i in range(10)]
    # ceil(11 * 0.8) = 9. sıradaki puan
    assert lac_esigi(puanlar, 0.2) == pytest.approx(0.8)
    assert lac_esigi([], 0.2) is None
    assert lac_esigi([0.1, 0.2], 0.1) is None  # ceil(3*0.9)=3 > 2
    with pytest.raises(ValueError):
        lac_esigi(puanlar, 0.0)


def test_tahmin_kumesi_asla_bos_degil() -> None:
    assert tahmin_kumesi([0.5, 0.3, 0.2], 0.75) == (0, 1)
    assert tahmin_kumesi([0.5, 0.3, 0.2], 0.1) == (0,)  # eşik 0.9: boş → en olası


def test_sonuc_gun_kapanmadan_esigi_etkilemez() -> None:
    k = KayanKonformal(pencere=50, min_grup=5)
    assert k.esik(0.2) == (None, "yok")
    for _ in range(20):
        k.sonuc_ekle([0.6, 0.25, 0.15], 0)
    assert k.esik(0.2) == (None, "yok")
    assert k.gunu_kapat() == 20
    q, kaynak = k.esik(0.2)
    assert kaynak == "genel" and q == pytest.approx(0.4)
    with pytest.raises(ValueError):
        k.sonuc_ekle([0.5, 0.5], 2)


def test_mondrian_grubu_yeterli_ornekte_kendi_esigini_alir() -> None:
    k = KayanKonformal(pencere=100, grup_pencere=100, min_grup=10)
    for _ in range(10):
        k.sonuc_ekle([0.9, 0.05, 0.05], 0, grup="A")
        k.sonuc_ekle([0.2, 0.3, 0.5], 0, grup="B")
    k.gunu_kapat()
    assert k.esik(0.2, "A")[1] == "grup" and k.esik(0.2, "A")[0] == pytest.approx(0.1)
    assert k.esik(0.2, "C")[1] == "genel"


def test_degistokus_edilebilir_veride_kapsama_hedefte() -> None:
    rng = np.random.default_rng(7)
    k = KayanKonformal(pencere=3000)
    kapsanan = toplam = 0
    for _gun in range(400):
        p = rng.dirichlet([2.0, 1.5, 1.5], size=20)
        y = [rng.choice(3, p=pi) for pi in p]
        for pi, yi in zip(p, y, strict=True):
            kume = k.kume(pi, 0.2)
            if kume is not None and _gun >= 50:
                toplam += 1
                kapsanan += yi in kume
            k.sonuc_ekle(pi, yi)
        k.gunu_kapat()
    assert toplam > 5000
    assert abs(kapsanan / toplam - 0.8) < 0.02
