from datetime import date

import pandas as pd

from archive_calendar_backtest import replay
from fit_advanced_models import _causal_expanding_features


def d(value):
    return date.fromisoformat(value).toordinal()


def test_paired_replay_never_reads_a_future_result_or_same_day_result():
    odds = (2.5, 3, 3)
    items = [
        (d("2023-01-01"), 0, d("2023-04-01"), "E0", ("A","B"), 4, 0, 0, odds),
        (d("2023-02-01"), 1, d("2023-02-01"), "E0", ("A","C"), 0, 0, 1, odds),
        (d("2023-02-01"), 2, d("2023-02-01"), "E0", ("A","D"), 4, 0, 0, odds),
        (d("2023-03-01"), 3, d("2023-01-02"), "E0", ("A","E"), 0, 7, 2, odds),
    ]
    actual = replay(items)
    assert actual[0][5] == actual[0][6] == (0., 0., 0., 0., 0.)
    # The old archive temporarily hides the January win, but cannot import
    # the March loss early even though its old recorded date says January.
    for r in actual[1:3]:
        assert r[5] == (0., 0., 0., 0., 0.)
        assert r[6][0] > 0 and r[6][1] > 0
    assert actual[1][6] == actual[2][6]


def game(day, h="A", a="B", fh=2, fa=0, hh=1, ha=0, *, div="E0", odd=2.0, form=100):
    return dict(MatchDate=day, Division=div, HomeTeam=h, AwayTeam=a, FTHome=fh, FTAway=fa,
                HTHome=hh, HTAway=ha, OddHome=odd, OddDraw=3.0, OddAway=3.0,
                Over25=1.8, HandiSize=0, HomeElo=1500, AwayElo=1500, Form5Home=form, Form5Away=0,
                FTResult="H" if fh>fa else "A" if fh<fa else "D")


def test_fit_features_use_only_earlier_days_and_ignore_stored_future_form():
    rows = [
        game("2023-04-10", a="B", fh=12, hh=12),
        game("2023-04-10", a="C"),
        game("2023-04-11", a="D"),
        game("2023-04-11", a="E", div="D1"),
    ]
    r = _causal_expanding_features(pd.DataFrame(rows)).set_index("AwayTeam")
    assert r.loc["B","club_h_1h"] == r.loc["C","club_h_1h"] == r.loc["E","club_h_1h"]
    assert (r.loc[["B","C","E"],"form5_diff"] == 0).all()
    assert r.loc["D","form5_diff"] == 6 and r.loc["D","club_h_1h"] > r.loc["C","club_h_1h"]


def test_valid_unpriced_past_result_feeds_form_but_invalid_ht_does_not():
    rows = [game("2023-04-09", a="B", fh=3, hh=4, odd=1.0),
            game("2023-04-10", a="C")]
    r = _causal_expanding_features(pd.DataFrame(rows))
    assert list(r.AwayTeam) == ["C"]
    assert r.iloc[0].form5_diff == 3
    from quantfoot.markets.club_half_dna import PRIOR_1H_SHARE
    assert r.iloc[0].club_h_1h == PRIOR_1H_SHARE


def test_pair_reader_rejects_changed_score_and_preserves_original_inputs(tmp_path):
    import csv
    from archive_calendar_backtest import read_paired
    import pytest

    columns = ["Division","MatchDate","HomeTeam","AwayTeam","FTHome","FTAway","FTResult","OddHome","OddDraw","OddAway"]
    before, after = tmp_path / "before.csv", tmp_path / "after.csv"
    def put(p, values):
        with p.open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(columns)
            writer.writerow(values)
    put(before, ["USA","2023-01-02","A","B",1,0,"H",2.3,2.9,3.7])
    put(after, ["USA","2023-02-01","A","B",1,0,"H",2.3,2.9,3.7])
    entries, _ = read_paired(before, after)
    assert entries[0][0] == d("2023-02-01") and entries[0][2] == d("2023-01-02")
    put(after, ["USA","2023-02-01","A","B",2,0,"H",2.3,2.9,3.7])
    with pytest.raises(ValueError, match="identity, result, or odds"):
        read_paired(before, after)
