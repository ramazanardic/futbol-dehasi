import os
import numpy as np
import pytest
from ml_xgblss_shadow import positive_rates, fit_xgb


def test_rates_guard():
    assert np.array_equal(positive_rates([1,2],2),[1,2])
    for x in ([0,2],[-1,2],[1,np.nan],[1]):
        with pytest.raises(ValueError):
            positive_rates(x,2)


@pytest.mark.skipif(os.getenv("RUN_XGBLSS_SMOKE")!="1",reason="optional research dependencies")
def test_real_library_smoke():
    rng=np.random.default_rng(42)
    x=rng.normal(size=(200,3))
    y=rng.poisson(.8,size=(200,4))
    for name in ("native_xgb","xgboostlss"):
        rates,_,_=fit_xgb(name,x[:180],x[180:],y[:180],rounds=3)
        assert rates.shape==(20,4)
        assert np.isfinite(rates).all() and (rates>0).all()
