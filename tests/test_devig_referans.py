"""O26: her power devig uygulaması el hesabı referans değerleri verir (yalnız birbirine eşitlik değil).

Referanslar kapalı formdan:
- 2 / 2 / 4 oranı: t = 0,5^k ise 2t + t² = 1, t = √2 − 1 → (t, t, t²).
- 1,25 / 1,5625 oranı: t = 0,8^k ise t + t² = 1, t = (√5 − 1) / 2 → (t, t²).
- 2,5 / 2,5 / 6,25 (marj altı, Σ1/o = 0,96): t = 0,4^k ise yine 2t + t² = 1 → k < 1.
"""

import math

import numpy as np
import pytest

from quantfoot.evaluation.ileri_kayit import devig_power as ileri_kayit_dp
from quantfoot.markets.devig import devig as devig_tek, devig_batch
from quantfoot.markets.kadro_haber import devig_power as kadro_dp
from quantfoot.markets.korner_kart_piyasa import _devig_power as korner_dp
from quantfoot.markets.nesine_deger import devig_power as nesine_dp
from quantfoot.markets.oran_kaymasi import _devig_power as kayma_dp
from quantfoot.models.kapanis_motoru import devig_power_batch
from quantfoot.models.probability_fusion import devig_power as fusion_dp

R2 = math.sqrt(2.0) - 1.0
PHI = (math.sqrt(5.0) - 1.0) / 2.0
VAKALAR = [
    ([2.0, 2.0, 4.0], [R2, R2, R2 * R2]),
    ([1.25, 1.5625], [PHI, PHI * PHI]),
]
ALT_MARJ = ([2.5, 2.5, 6.25], [R2, R2, R2 * R2])

TEKIL = {
    "probability_fusion": fusion_dp,
    "kadro_haber": kadro_dp,
    "nesine_deger": nesine_dp,
    "ileri_kayit": ileri_kayit_dp,
    "devig.devig": lambda o: devig_tek(o, method="power").probabilities,
}
TOPLU = {
    "kapanis_motoru": devig_power_batch,
    "oran_kaymasi": kayma_dp,
    "korner_kart_piyasa": korner_dp,
    "devig.devig_batch": lambda a: devig_batch(a, method="power"),
}


@pytest.mark.parametrize("ad", sorted(TEKIL))
@pytest.mark.parametrize("oran,beklenen", VAKALAR)
def test_tekil_uygulamalar_el_hesabini_verir(ad, oran, beklenen):
    assert np.allclose(TEKIL[ad](oran), beklenen, atol=1e-9)


@pytest.mark.parametrize("ad", sorted(TOPLU))
@pytest.mark.parametrize("oran,beklenen", VAKALAR)
def test_toplu_uygulamalar_el_hesabini_verir(ad, oran, beklenen):
    assert np.allclose(TOPLU[ad](np.array([oran]))[0], beklenen, atol=1e-9)


@pytest.mark.parametrize("ad", ["probability_fusion", "nesine_deger", "kadro_haber", "ileri_kayit"])
def test_marj_alti_power_k_birden_kucuk(ad):
    assert np.allclose(TEKIL[ad](ALT_MARJ[0]), ALT_MARJ[1], atol=1e-9)


@pytest.mark.parametrize("ad", ["kapanis_motoru", "oran_kaymasi", "korner_kart_piyasa"])
def test_toplu_marj_alti_power(ad):
    assert np.allclose(TOPLU[ad](np.array([ALT_MARJ[0]]))[0], ALT_MARJ[1], atol=1e-9)


def test_devig_modulu_marj_altinda_carpimsal_kalir():
    # Bilinçli fark: 14.270 marj altı en iyi oran (Max) satırında çarpımsal 0,997394, k < 1 power 0,997498 log
    # kaybı verdi (fark +0,00010, güne göre bloklu %95 aralık [−0,00003, +0,00024], anlamlı değil).
    p = devig_tek(ALT_MARJ[0], method="power").probabilities
    assert np.allclose(p, [0.4 / 0.96, 0.4 / 0.96, 0.16 / 0.96])


def test_gecersiz_satir_nan():
    out = kayma_dp(np.array([[2.0, 2.0, 4.0], [1.0, 2.0, 3.0], [np.nan, 2.0, 3.0]]))
    assert np.allclose(out[0], VAKALAR[0][1]) and np.isnan(out[1:]).all()
