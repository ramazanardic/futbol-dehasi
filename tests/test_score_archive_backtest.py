import numpy as np
import pytest

from backtest_score_archive import (
    score_grid, market_anchor, half_projection, measure_exact, fitted_half_shares,
)


def test_market_projection_hits_draw_and_over_on_the_same_matrix():
    q = np.array([[.32,.39,.29],[.61,.18,.21]])
    over = np.array([.63,.40])
    prior = score_grid(q, over)
    joint = market_anchor(prior, q, over)
    h,a = np.indices(joint.shape[-2:])
    assert joint.sum(axis=(1,2)) == pytest.approx([1.,1.], abs=1e-10)
    assert joint[:, h == a].sum(axis=1) == pytest.approx(q[:, 1], abs=1e-10)
    assert joint[:, h+a >= 3].sum(axis=1) == pytest.approx(over, abs=1e-10)


def test_halftime_projection_cannot_exceed_full_time_goals_and_has_valid_probabilities():
    joint = np.zeros((1,4,4))
    joint[0,1,2] = 1
    half = half_projection(joint, .4)
    assert half.sum() == pytest.approx(1)
    assert half[0,2:,:].sum() == 0 and half[0,:,3:].sum() == 0
    assert half[0,0,0] == pytest.approx(.6**3)
    assert half[0,1,2] == pytest.approx(.4**3)


def test_outside_grid_label_goes_to_other_without_counting_as_exact_top_hit():
    p = np.array([[[.5,.1],[.2,.18]]])
    (top1, top3, nll, _), outside = measure_exact(p, np.array([5]), np.array([0]))
    assert outside[0] and top1[0] == top3[0] == 0.
    assert nll[0] == pytest.approx(-np.log(.02))


def test_league_half_fit_ignores_impossible_halftime_cases():
    p = fitted_half_shares(np.array(["E0","E0"]), np.array([10,5]), np.array([3,10]))
    assert p["E0"] < .44


def test_market_anchor_routine_rejects_nonfinite_1x2_inputs():
    from quantfoot.markets.tail_goals import MarketConstraintError, rake_score_matrix_to_markets
    with pytest.raises(MarketConstraintError):
        rake_score_matrix_to_markets(np.ones((5,5)), p_1x2=[.4,np.nan,.3])


def test_rare_event_marginals_have_the_right_goal_and_half_scope():
    from backtest_score_archive import event_probability
    grid = np.zeros((3, 8, 8))
    grid[0,3,2], grid[1,3,3], grid[2,2,2] = 1,1,1
    assert event_probability(grid,"6_plus") == pytest.approx([0,1,0])
    assert event_probability(grid,"7_plus") == pytest.approx([0,0,0])
    assert event_probability(grid[2:],"both_halves_btts",.5) == pytest.approx([.25])
    grid[2,2,2],grid[2,1,3] = 0,1
    assert event_probability(grid[2:],"both_halves_btts",.5) == pytest.approx([0])


@pytest.mark.parametrize("reverse", [False, True])
def test_backtest_halftime_conflict_is_not_hidden_by_missing_odds(tmp_path, reverse):
    import pandas as pd
    from backtest_score_archive import _load

    common = dict(Division="E0", MatchDate="2026-08-10", HomeTeam="Alpha",
                  AwayTeam="Beta", FTHome=2, FTAway=1, FTResult="H",
                  HTHome=0, HTAway=0, OddHome=2, OddDraw=3, OddAway=4,
                  Over25=2, Under25=2)
    fixtures = [
        common,
        dict(common, HTHome=1, OddHome=None),  # comparable result, no usable odds
        dict(common, HomeTeam="Charlie", AwayTeam="Delta"),
        dict(common, HomeTeam="Echo", AwayTeam="Foxtrot", HTAway=None),
    ]
    archive = tmp_path / "matches.csv"
    pd.DataFrame(fixtures[::-1] if reverse else fixtures).to_csv(archive, index=False)

    loaded, source_count = _load(archive)
    assert source_count == 4
    assert len(loaded) == 3  # a disputed HT must not discard a confirmed FT
    by_home = loaded.set_index("HomeTeam")
    actual = {str(team).lower(): bool(row.valid_ht) for team, row in by_home.iterrows()}
    assert actual == {"alpha": False, "charlie": True, "echo": False}
