"""Power devig'in bütün kopyaları aynı sonucu vermeli (fazla ve eksik marjda)."""

from __future__ import annotations

import numpy as np
import pytest

from quantfoot.markets import kadro_haber, nesine_deger
from quantfoot.markets.oran_kaymasi import _devig_power as kayma_devig
from quantfoot.models.kapanis_motoru import devig_power_batch
from quantfoot.models.probability_fusion import devig_power

ORANLAR = [(2.2, 3.6, 3.5), (1.3, 6.0, 11.0), (2.5, 3.8, 3.2), (1.8, 2.3), (1.9, 1.95), (1.5, 4.5, 9.0)]


@pytest.mark.parametrize("oran", ORANLAR)
def test_tum_power_devig_kopyalari_ayni(oran):
    ref = np.asarray(devig_power(oran))
    assert ref.sum() == pytest.approx(1.0)
    for diger in (nesine_deger.devig_power(oran), kadro_haber.devig_power(oran),
                  devig_power_batch(np.array([oran]))[0], kayma_devig(np.array([oran]))[0]):
        assert np.allclose(diger, ref, atol=1e-8)


def test_gecersiz_girdi():
    assert nesine_deger.devig_power([1.0, 2.0]) is None
    assert nesine_deger.devig_power([float("nan"), 2.0]) is None
    assert kadro_haber.price_probs({"x12": [float("nan"), 3.0, 3.0]}) is None
    with pytest.raises(ValueError):
        devig_power([2.0])
