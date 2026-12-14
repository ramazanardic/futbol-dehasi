import pandas as pd
from ml_count_history_ablation import count_history
from advanced_ml_count_markets import CORNER, CARD


def test_history_is_frozen_per_calendar_day_and_team_relative():
    d = pd.DataFrame([
        ("E0","2024-01-01","A","B",4,8),
        ("E0","2024-01-02","B","C",2,5),
        ("E0","2024-01-02","A","D",9,3),
        ("E0","2024-01-03","C","A",7,2),
    ], columns=["Division","MatchDate","HomeTeam","AwayTeam",*CORNER])
    d.MatchDate = pd.to_datetime(d.MatchDate)
    f, names = count_history(d,CORNER)
    assert len(names) == 21
    assert f.iloc[0].cnt_h_5_n == 0
    assert f.iloc[1].cnt_h_5_0 == 8
    assert f.iloc[1].cnt_h_5_1 == 4
    assert f.iloc[2].cnt_league_n == 1
    assert f.iloc[3].cnt_league_n == 3


def test_cards_keep_yellows_and_reds_separate():
    d = pd.DataFrame([
        ("E0","2024-01-01","A","B",3,4,1,0),
        ("E0","2024-01-02","B","A",0,0,0,0),
    ],columns=["Division","MatchDate","HomeTeam","AwayTeam",*CARD])
    d.MatchDate=pd.to_datetime(d.MatchDate)
    f,_=count_history(d,CARD)
    assert [f.iloc[1][f"cnt_h_5_{i}"] for i in range(4)] == [4,0,3,1]
