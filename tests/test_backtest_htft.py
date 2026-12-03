import numpy as np
import pytest

from backtest_htft import apply_conditional_calibration, htft_probability, result_code


def test_labels_keep_all_nine_states_separate():
    home=np.array([2,1,2])
    away=np.array([0,1,4])
    assert list(result_code(home,away)) == [0,1,2]


def test_htft_draw_at_full_time_can_follow_home_lead():
    grid=np.zeros((1,4,4))
    grid[0,1,1]=1.
    transitions=htft_probability(grid,.5)
    assert transitions.shape == (1,3,3)
    assert transitions.sum() == pytest.approx(1)
    assert transitions[0,:,1] == pytest.approx([.25,.50,.25])
    assert transitions[0,:,0].sum() == transitions[0,:,2].sum() == 0.


def test_home_to_away_reversal_cannot_use_same_time_independence():
    grid=np.zeros((1,4,4))
    grid[0,1,2]=1.
    transitions=htft_probability(grid,.5)
    assert transitions[0,0,2] == pytest.approx(.125)
    assert transitions[0,2,2] > transitions[0,0,2]


def test_calibration_does_not_break_full_time_probabilities_or_add_impossible_states():
    transitions=np.array([[[.2,.05,0.],[.1,.2,.05],[0.,.1,.3]]])
    weights=np.array([[[1.2,.9,1.4],[.6,1.4,.8],[.9,1.1,.9]]])
    new=apply_conditional_calibration(transitions,weights)
    assert new.sum(axis=1)==pytest.approx(transitions.sum(axis=1))
    assert new[0,0,2] == new[0,2,0] == 0.


def test_replay_outputs_nine_rows_for_out_of_sample_dates(monkeypatch,tmp_path):
    import pandas as pd
    import backtest_htft
    archive=tmp_path/"archive.csv"
    archive.write_text("synthetic archive")
    data=pd.DataFrame([
        {"MatchDate":"2023-12-27","HTHome":1,"HTAway":0,"FTHome":2,"FTAway":1},
        {"MatchDate":"2024-02-17","HTHome":0,"HTAway":1,"FTHome":2,"FTAway":1},
        {"MatchDate":"2024-02-18","HTHome":0,"HTAway":0,"FTHome":0,"FTAway":1},
    ]).assign(p_h=.45,p_d=.27,p_a=.28,over_fair=.50,valid_ht=True,Division="E0")
    monkeypatch.setattr(backtest_htft,"_load",lambda _:(data,len(data)))
    report=backtest_htft.run(archive)
    assert report["training_n"] == 1 and report["holdout_n"] == 2
    assert report["by_label"]["2/1"]["actual_hits"] == 1
    assert report["by_label"]["0/2"]["actual_hits"] == 1
    assert report["by_label"]["1/1"]["actual_hits"] == 0
    assert len(report["by_label"]) == 9
