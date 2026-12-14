import numpy as np
import pandas as pd

from timesfm_corner_research import fit_weight, valid_prices, probabilities, labels, variants
from quantfoot.markets.korner_kart_piyasa import KornerKartModel


def test_corner_production_distribution_agreement():
    class Fixed:
        def __init__(self,n): self.n=n
        def predict(self,x): return np.full(len(x),self.n)
    from quantfoot.markets.korner_kart_piyasa import FEATURES
    model=KornerKartModel({k:Fixed(v) for k,v in (("hc",5.4),("ac",4.2),("hk",2.),("ak",2.))})
    frame=pd.DataFrame({k:[0.] for k in FEATURES})
    for name,value in (("ts_h",5.4),("ts_a",4.2),("mean_h",5.4),("mean_a",4.2),("recent_h",5.4),("recent_a",4.2)):
        frame[name]=value
    p=variants(model,frame)
    for market,base in p["baseline"].items():
        assert 0<=base[0]<=1
        assert np.allclose(base,p["timesfm"][market])
        assert np.allclose(base,p["timesfm_adjusted"][market])
    assert probabilities([5.],[4.],1.4,1.2)["Korner 9.5 Üst"][0]>0
    assert labels(np.array([5]),np.array([4]))["Korner 1"][0]


def test_corner_weight_fit_is_development_only_and_small_samples_zero():
    y=np.tile([0,1],100)
    base=np.full(200,.5)
    good=np.where(y,.9,.1)
    assert fit_weight(y,base,good)==.35
    assert fit_weight(y,base,1-good)==0
    assert fit_weight(y[:10],base[:10],good[:10])==0
    assert valid_prices([2,3.5,4,1.9,1.9])
    assert not valid_prices([2,3.5,4,np.nan,1.9])
