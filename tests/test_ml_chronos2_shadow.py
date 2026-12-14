import numpy as np
import pandas as pd
from ml_chronos2_shadow import histories, quantile_mean, combine


def test_history_uses_prior_day_only():
    d=pd.DataFrame(dict(Division="E0",MatchDate=pd.date_range("2025-01-01",periods=3),
                         HomeTeam="A",AwayTeam="B",HTHome=[0,1,9],HTAway=[0,0,8],
                         FTHome=[1,2,10],FTAway=[0,1,9]))
    te,x=histories(d,context=2)
    assert len(te)==1
    assert x.shape==(1,2,4,2)
    assert x.max()==1
    assert np.allclose(x[0,0,0],[0,1])


def test_quantile_integration_and_orientation():
    assert np.allclose(quantile_mean([[2,2,2]],[.1,.5,.9]),[2])
    assert np.allclose(quantile_mean([[0,1,2]],[.1,.5,.9]),[1])
    rates=combine(np.array([[[1,2,0,1],[2,1,1,2]]],float))
    assert np.allclose(rates,[[1,1,2,1]])
