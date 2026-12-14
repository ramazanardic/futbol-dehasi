import pandas as pd
from ml_tabicl_shadow import split


def test_split_strictly_causal_and_reproducible():
    df=pd.DataFrame(dict(MatchDate=pd.date_range("2024-01-01",periods=730),
                         Division="E0",HomeTeam="A",AwayTeam="B"))
    tr,te=split(df,2025,context=100,test_size=50)
    assert len(tr)==100 and len(te)==50
    assert tr.MatchDate.max()<te.MatchDate.min()
    assert te.equals(split(df,2025,context=100,test_size=50)[1])
