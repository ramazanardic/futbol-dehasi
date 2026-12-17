"""Kapanış Motoru and the regression tests for the bugs fixed with it."""

from __future__ import annotations

import datetime as dt

import numpy as np
import pandas as pd
import pytest

from quantfoot.models.kapanis_motoru import (
    MS_CALIBRATION,
    calibrate_1x2,
    devig_power_batch,
    fit_1x2_calibration,
    implied_over25,
    market_probabilities,
    predict_from_odds,
    raise_btts,
    score_grid_from_market,
    select_picks,
)


def test_devig_rows_sum_to_one_and_bad_rows_are_nan():
    p = devig_power_batch(np.array([[2.1, 3.4, 3.6], [1.03, 13.0, 26.0], [np.nan, 3.0, 3.0], [1.0, 3.0, 3.0]]))
    assert np.allclose(p[:2].sum(1), 1.0)
    assert np.isnan(p[2:]).all()
    assert p[1, 2] > 0.005  # the power method keeps a real longshot probability


def test_grid_matches_price_exactly():
    p = devig_power_batch(np.array([[2.1, 3.4, 3.6], [1.35, 5.2, 9.0]]))
    over = np.array([0.48, 0.62])
    mk = market_probabilities(score_grid_from_market(p, over, ms_calibration=None))
    assert np.allclose(np.column_stack([mk["MS 1"], mk["MS X"], mk["MS 2"]]), p, atol=1e-6)
    assert np.allclose(mk["2.5 Üst"], over, atol=1e-6)
    assert np.allclose(mk["2.5 Üst"] + mk["2.5 Alt"], 1.0)
    # combinations come from the same grid
    assert np.allclose(mk["MS 1 + 2.5 Üst"] + mk["MS 1 + 2.5 Alt"], mk["MS 1"], atol=1e-9)
    assert np.allclose(mk["2.5 Üst + KG Var"] + mk["2.5 Üst + KG Yok"], mk["2.5 Üst"], atol=1e-9)


def test_calibrate_1x2_rows_sum_to_one_and_keep_order():
    p = devig_power_batch(np.array([[2.1, 3.4, 3.6], [1.12, 9.0, 21.0], [6.5, 4.4, 1.5]]))
    q = calibrate_1x2(p)
    assert np.allclose(q.sum(1), 1.0)
    assert (np.argsort(q[:, [0, 2]], axis=1) == np.argsort(p[:, [0, 2]], axis=1)).all()
    # gamma > 1 pulls the long shot down; the draw shift lifts the draw
    assert q[1, 2] < p[1, 2] and q[2, 0] < p[2, 0]
    assert q[0, 1] > p[0, 1]  # a level match gets a dearer draw
    assert np.allclose(calibrate_1x2(p, None), p)
    assert np.allclose(calibrate_1x2(p, (1.0, 0.0)), p)


def test_fit_1x2_calibration_recovers_known_parameters():
    rng = np.random.default_rng(7)
    raw = rng.dirichlet([4.0, 2.5, 3.0], size=40000)
    truth = calibrate_1x2(raw, (1.08, 0.06))
    outcome = np.array([rng.choice(3, p=row) for row in truth])
    gamma, shift = fit_1x2_calibration(raw, outcome)
    assert gamma == pytest.approx(1.08, abs=0.03)
    assert shift == pytest.approx(0.06, abs=0.03)


def test_default_grid_carries_the_calibrated_1x2():
    p = devig_power_batch(np.array([[2.1, 3.4, 3.6], [1.35, 5.2, 9.0]]))
    over = np.array([0.48, 0.62])
    mk = market_probabilities(score_grid_from_market(p, over))
    assert np.allclose(np.column_stack([mk["MS 1"], mk["MS X"], mk["MS 2"]]), calibrate_1x2(p, MS_CALIBRATION), atol=1e-5)
    assert np.allclose(mk["2.5 Üst"], over, atol=1e-6)


def test_btts_raise_keeps_goal_lines_and_result():
    p = devig_power_batch(np.array([[2.1, 3.4, 3.6]]))
    over = np.array([0.5])
    raw = score_grid_from_market(p, over, btts_calibration=None, ms_calibration=None)
    before = market_probabilities(raw)
    after = market_probabilities(raise_btts(raw, p, over, before["KG Var"] + 0.01))
    assert after["KG Var"][0] == pytest.approx(before["KG Var"][0] + 0.01, abs=1e-5)
    for market in ("MS 1", "MS X", "MS 2", "1.5 Üst", "2.5 Üst", "3.5 Üst", "4.5 Üst"):
        assert after[market][0] == pytest.approx(before[market][0], abs=1e-5)


def test_btts_raise_holds_25_line_without_an_over_price():
    # No over/under price: the BTTS calibration must still leave every goal line, 2.5 included, where it was.
    p = devig_power_batch(np.array([[2.0, 3.5, 4.0], [1.3, 5.5, 11.0]]))
    over = np.full(2, np.nan)
    raw = score_grid_from_market(p, over, btts_calibration=None, ms_calibration=None)
    before = market_probabilities(raw)
    after = market_probabilities(raise_btts(raw, p, over, before["KG Var"] + 0.02))
    assert np.allclose(after["KG Var"], before["KG Var"] + 0.02, atol=1e-5)
    for market in ("MS 1", "MS X", "MS 2", "1.5 Üst", "2.5 Üst", "3.5 Üst", "4.5 Üst"):
        assert np.allclose(after[market], before[market], atol=1e-5), market
    cal = market_probabilities(score_grid_from_market(p, None, ms_calibration=None))
    assert np.allclose(cal["2.5 Üst"], before["2.5 Üst"], atol=1e-5)


def test_default_engine_raises_btts_above_raw_grid():
    p = devig_power_batch(np.array([[2.1, 3.4, 3.6]]))
    raw = market_probabilities(score_grid_from_market(p, np.array([0.5]), btts_calibration=None))
    cal = market_probabilities(score_grid_from_market(p, np.array([0.5])))
    assert cal["KG Var"][0] > raw["KG Var"][0]


def test_picks_need_real_odds_without_fixed_floor_and_include_double_chance():
    probs = predict_from_odds((2.1, 3.4, 3.6), (1.95, 1.9))
    assert probs["ÇŞ 1X"] == pytest.approx(probs["MS 1"] + probs["MS X"])
    assert probs["Tek"] + probs["Çift"] == pytest.approx(1.0)
    dc_odds = round(1.08 / probs["ÇŞ 1X"], 2)
    out = select_picks(probs, {"1.5 Üst": 1.20, "ÇŞ 1X": dc_odds, "MS 1": 2.35, "KG Var": 1.70, "Yok": 3.0})
    # Sabit alt oran yok: 1,20'lik 1.5 Üst aday olur, ama değeri yoksa önerilmez.
    assert out["en_olasi"].market == "1.5 Üst"
    assert sorted(c.market for c in out["degerli"]) == ["MS 1", "ÇŞ 1X"]
    assert select_picks(probs, {"1.5 Üst": 1.20})["degerli"] == []
    assert select_picks(probs, {"1.5 Üst": 1.0})["en_olasi"] is None


def test_predict_from_odds_requires_valid_price():
    with pytest.raises(ValueError):
        predict_from_odds((1.0, 3.0, 3.0))


# ---------------------------------------------------------------- regression tests for fixed bugs
def test_model_only_run_does_not_publish_market_over25():
    from quantfoot.predictor import MatchForecastInput, predict_match

    market_ou = (1.40, 2.95)  # ~69% over 2.5
    model_only = predict_match(MatchForecastInput("A", "B", sharp_ou25_odds=market_ou, market_weight=0.0))
    priced = predict_match(MatchForecastInput("A", "B", sharp_ou25_odds=market_ou))
    over_model_only = model_only["markets"]["over_under"]["2.5"]["over"]
    over_priced = priced["markets"]["over_under"]["2.5"]["over"]
    assert over_model_only < over_priced - 0.05


def test_walk_forward_same_day_results_do_not_leak():
    from quantfoot.evaluation import walk_forward as wf
    from quantfoot.models.xg_dixon_coles import MatchObservation

    day0 = dt.date(2024, 1, 1)
    matches = []
    teams = [f"T{i}" for i in range(8)]
    for r in range(8):
        for i in range(0, 8, 2):
            matches.append(MatchObservation(date=day0 + dt.timedelta(days=7 * r), home=teams[(i + r) % 8],
                                            away=teams[(i + r + 1) % 8], home_goals=(i + r) % 3, away_goals=r % 2))
    last = day0 + dt.timedelta(days=7 * 8)
    a = MatchObservation(date=last, home="T0", away="T1", home_goals=0, away_goals=0)
    b = MatchObservation(date=last, home="T2", away="T0", home_goals=0, away_goals=0)
    b_after_big_win = MatchObservation(date=last, home="T0", away="T3", home_goals=9, away_goals=0)
    preds_quiet, _ = wf._collect_oos_predictions(matches + [a, b], min_train=24, refit_every=5, bp_iterations=5)
    preds_loud, _ = wf._collect_oos_predictions(matches + [b_after_big_win, b], min_train=24, refit_every=5,
                                                bp_iterations=5)
    for model in preds_quiet:  # the forecast of b is the same whatever T0 did earlier the same day
        assert preds_quiet[model][-1] == pytest.approx(preds_loud[model][-1])


def test_mov_elo_moves_more_after_an_upset():
    from quantfoot.models.ratings import CausalRatingEngine

    def delta(underdog_wins: bool) -> float:
        eng = CausalRatingEngine()
        eng.elo["Fav"] = 1700.0
        eng.elo["Dog"] = 1400.0
        hg, ag = (0, 2) if underdog_wins else (2, 0)
        eng.update("Fav", "Dog", hg, ag, 1.0, 1.0, 3, 3, 10, 10, pd.Timestamp("2024-01-01"))
        return abs(eng.get_elo("Fav") - 1700.0)

    exp_fav = 1.0 / (1.0 + 10.0 ** (-(300.0 + CausalRatingEngine().elo_hfa) / 400.0))
    # per unit of surprise, an upset moves ratings more than a favourite's win by the same margin
    assert delta(True) / exp_fav > delta(False) / (1.0 - exp_fav)


def test_kickoff_with_seconds_is_parsed():
    from quantfoot.evaluation.backtest import _available_clocks

    row = pd.Series({"MatchDate": pd.Timestamp("2024-03-02"), "MatchTime": "15:00:00"})
    kickoff, _ = _available_clocks(type("R", (), row.to_dict())())
    assert kickoff == pd.Timestamp("2024-03-02 15:00")


def test_no_goal_price_reads_the_total_from_the_draw_price():
    # Without an over/under price the grid takes its 2.5 line from the 1X2 price: a dearer draw means more goals,
    # a lopsided match too; with implied_total=False the old fixed 2.65 goals stay available.
    p = devig_power_batch(np.array([[2.6, 2.9, 3.1], [2.1, 3.4, 3.6], [1.3, 5.5, 10.0]]))
    over = implied_over25(p)
    assert over[0] < over[1] < over[2]
    grid = market_probabilities(score_grid_from_market(p, None))
    assert np.allclose(grid["2.5 Üst"], over, atol=1e-4)
    assert np.allclose(grid["MS X"], calibrate_1x2(p)[:, 1], atol=1e-6)
    fixed = score_grid_from_market(p, None, implied_total=False)
    goals = np.arange(11)[:, None] + np.arange(11)[None, :]
    assert np.allclose((fixed * goals).sum(axis=(1, 2)), 2.65, atol=0.08)
    priced = market_probabilities(score_grid_from_market(p, np.array([0.55, 0.55, 0.55])))
    assert np.allclose(priced["2.5 Üst"], 0.55, atol=1e-4)  # a real price always wins


def test_pick_rejects_invalid_probabilities_without_hiding_valid_candidates():
    p = {"MS 1": float("nan"), "MS X": 1.2, "MS 2": 0.61, "KG Var": None, "KG Yok": -0.08}
    picks = select_picks(p, {k: 1.50 for k in p})
    assert picks["en_olasi"].market == "MS 2"
    assert not picks["degerli"]


def test_pick_ranks_and_filters_before_display_rounding():
    p = {"MS 1": 0.51998, "MS X": 0.51999}
    picks = select_picks(p, {"MS 1": 2.0, "MS X": 2.0})
    assert picks["en_olasi"].market == "MS X"
    assert picks["degerli"] == []
    p = {"MS 1": 0.74999}
    picks = select_picks(p, {"MS 1": 2.0})
    assert [x.market for x in picks["degerli"]] == ["MS 1"]

def test_selection_threshold_depends_on_market_not_engine():
    from quantfoot.models.kapanis_motoru import select_picks

    probs = {"2.5 Üst": 0.8, "Korner 9.5 Üst": 0.8, "İY 0.5 Üst": 0.8,
             "2Y 1": 0.8, "Ev İY 1.5 Alt": 0.8, "İki Yarıda KG Var": 0.8,
             "İY/MS 1/1": 0.8, "ÇŞ 1X": 0.8}
    near = {market: 1.30 for market in probs}  # %4 avantaj
    value = select_picks(probs, near)["degerli"]
    assert {pick.market for pick in value} == {"2.5 Üst", "Korner 9.5 Üst", "ÇŞ 1X"}

    above = {market: 1.32 for market in probs}  # %5,6 avantaj
    value = select_picks(probs, above)["degerli"]
    assert {pick.market for pick in value} == set(probs)


def test_shared_selector_keeps_common_limits():
    from quantfoot.models.kapanis_motoru import select_picks

    assert select_picks({"MS 1": .90}, {"MS 1": 1.24})["degerli"]  # sabit alt oran yok
    assert not select_picks({"MS 1": .75}, {"MS 1": 2.0}, max_edge=.9)["degerli"]
    assert not select_picks({"İY 1": .8}, {"İY 1": 1.3}, min_edge=0)["degerli"]
    assert not select_picks({"Kart 4.5 Üst": .8}, {})["degerli"]


@pytest.mark.parametrize("label", ["ÇŞ 1X", "İY ÇŞ 12", "2Y ÇŞ X2", "Tek", "İY Çift"])
def test_double_chance_and_odd_even_pass_the_same_value_filter(label):
    out = select_picks({label: 0.7, "İY/MS 1/2": 0.6}, {label: 1.6, "İY/MS 1/2": 1.8})
    assert sorted(pick.market for pick in out["degerli"]) == sorted([label, "İY/MS 1/2"])
    assert not select_picks({label: 0.6}, {label: 1.6})["degerli"]


@pytest.mark.parametrize(("x12", "ou"), [([1.01, 1.01, 1.01], None),
                                          ([2.1, 3.4, 3.6], [0.9, 1.9]),
                                          ([2.1, 3.4, 3.6], [1.1, 1.1])])
def test_closing_prediction_does_not_use_invalid_market_vectors(x12, ou):
    with pytest.raises(ValueError):
        predict_from_odds(x12, ou)


# ---------------------------------------------------------------- expected-value filter replaces the "safest" pick
def test_no_safest_recommendation_most_likely_is_information_only():
    """The likeliest market is never recommended when its expected value is negative."""
    probs = {"MS 1": 0.70, "MS X": 0.18, "MS 2": 0.12}
    picks = select_picks(probs, {"MS 1": 1.30, "MS X": 4.50, "MS 2": 7.00})
    assert "en_guvenli" not in picks
    assert picks["en_olasi"].market == "MS 1" and picks["en_olasi"].edge < 0
    assert picks["oneri"] is None and picks["degerli"] == []


def test_recommendation_is_most_probable_pick_that_passes_ev_filter():
    probs = {"MS 1": 0.55, "MS X": 0.25, "MS 2": 0.20, "2.5 Üst": 0.60}
    offers = {"MS 1": 1.80, "MS X": 4.40, "MS 2": 6.00, "2.5 Üst": 1.55}
    picks = select_picks(probs, offers)
    # 2.5 Üst is likeliest but -7% EV; MS 1 (−1%) fails; MS X +10%, MS 2 +20% pass.
    assert picks["en_olasi"].market == "2.5 Üst"
    assert [p.market for p in picks["degerli"]] == ["MS 2", "MS X"]
    assert picks["oneri"].market == "MS X"
    assert picks["oneri"].edge >= 0.04


def test_ev_filter_uses_half_threshold_and_mismatch_ceiling():
    from quantfoot.models.kapanis_motoru import passes_ev_filter

    assert passes_ev_filter("MS 1", 0.52, 2.0)  # +4% full match
    assert not passes_ev_filter("İY 1", 0.52, 2.0)  # +4% < 5% half threshold
    assert passes_ev_filter("İY 1", 0.53, 2.0)
    assert not passes_ev_filter("MS 1", 0.80, 2.0)  # +60%: mismatch, never value
    assert not passes_ev_filter("MS 1", float("nan"), 2.0)
    assert not passes_ev_filter("MS 1", 0.6, 1.0)


def test_shift_1x2_holding_goals_keeps_goal_distributions_and_btts():
    """MS uç düzeltmesi yalnız 1X2'yi taşır: iki takımın gol dağılımı, toplam gol ve KG olduğu gibi kalır."""
    import numpy as np

    from quantfoot.models.kapanis_motoru import (
        _A, _BTTS, _H, calibrate_1x2, market_probabilities, score_grid_from_market, shift_1x2_holding_goals,
    )

    p = np.array([[0.62, 0.22, 0.16], [0.30, 0.30, 0.40]])
    m = score_grid_from_market(p, np.array([0.55, 0.47]), btts_calibration=None, ms_calibration=None)
    q = calibrate_1x2(p, (1.08, 0.05))
    out = shift_1x2_holding_goals(m, q)
    mp = market_probabilities(out)
    assert np.allclose(np.stack([mp["MS 1"], mp["MS X"], mp["MS 2"]], axis=1), q, atol=1e-6)
    assert np.allclose(out.sum(axis=2), m.sum(axis=2), atol=1e-9)
    assert np.allclose(out.sum(axis=1), m.sum(axis=1), atol=1e-9)
    tot = _H + _A
    for k in range(int(tot.max()) + 1):
        assert np.allclose((out * (tot == k)).sum(axis=(1, 2)), (m * (tot == k)).sum(axis=(1, 2)), atol=1e-9)
    assert np.allclose((out * _BTTS).sum(axis=(1, 2)), (m * _BTTS).sum(axis=(1, 2)), atol=1e-9)
