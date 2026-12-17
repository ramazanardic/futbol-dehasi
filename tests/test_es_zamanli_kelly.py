"""Denetim O39, O40, Y18: eşzamanlı bahis kasası, aynı maçın bahisleri, uygulanabilir ödeme."""

from __future__ import annotations

import numpy as np
import pytest

from quantfoot.evaluation import backtest
from quantfoot.evaluation.metrics import betting_metrics, simulate_fraction_equity, simulate_kelly_equity


def test_same_slot_bets_are_sized_from_the_same_bankroll():
    f = np.array([0.1, 0.1])
    o = np.array([2.0, 2.0])
    w = np.array([True, False])
    seq = simulate_fraction_equity(f, o, w)
    con = simulate_fraction_equity(f, o, w, groups=np.array(["d1", "d1"]))
    # sırayla: 1000 -> 1100 -> 990; eşzamanlı: +100 -100 = 1000
    assert seq["final_bankroll"] == pytest.approx(990.0)
    assert con["final_bankroll"] == pytest.approx(1000.0)
    assert len(con["curve"]) == 2


def test_total_slot_exposure_never_exceeds_bankroll():
    f = np.full(5, 0.3)
    res = simulate_fraction_equity(f, np.full(5, 3.0), np.zeros(5, dtype=bool), groups=np.zeros(5))
    assert res["final_bankroll"] == pytest.approx(0.0)
    assert res["final_bankroll"] >= 0.0


def test_kelly_without_groups_matches_old_sequential_compounding():
    rng = np.random.default_rng(4)
    p = rng.uniform(0.3, 0.7, 50)
    o = 1 / p * rng.uniform(0.95, 1.15, 50)
    w = rng.random(50) < p
    res = simulate_kelly_equity(p, o, w, kelly_mult=0.25)
    from quantfoot.strategy.kelly import kelly_fraction

    bank = 1000.0
    for pi, oi, wi in zip(p, o, w):
        f = kelly_fraction(float(pi), float(oi), multiplier=0.25, max_stake=backtest.SECIM_TAVAN)
        if f > 0:
            s = bank * f
            bank += s * (oi - 1) if wi else -s
    assert res["final_bankroll"] == pytest.approx(bank)


def test_same_match_bets_share_one_degree_of_freedom():
    r = np.array([1.0, 1.0, -1.0, -1.0, 1.0, 1.0, 0.5, 0.5])
    plain = betting_metrics(r)
    grouped = betting_metrics(r, groups=np.repeat(np.arange(4), 2))
    assert grouped["roi"] == plain["roi"]
    assert grouped["p_value"] > plain["p_value"]
    assert betting_metrics(r, groups=np.arange(8))["t_stat"] == pytest.approx(plain["t_stat"])


def test_joint_portfolio_clusters_by_match_and_sizes_by_day():
    n = 6
    p_1x2 = np.tile([0.6, 0.2, 0.2], (n, 1))
    odds_1x2 = np.tile([2.0, 5.0, 5.0], (n, 1))
    y_1x2 = np.array([0, 1, 0, 2, 0, 0])
    p_ou = np.tile([0.4, 0.6], (n, 1))
    odds_ou = np.tile([2.0, 2.0], (n, 1))
    y_ou = np.array([1, 1, 0, 1, 1, 0])
    ok = np.ones(n, dtype=bool)
    kw = dict(min_ev_1x2=0.01, max_odds_1x2=3.0, min_ev_ou=0.01, max_odds_ou=3.0, kelly_mult=0.25)
    per_match = backtest._evaluate_joint_portfolio(p_1x2, odds_1x2, y_1x2, p_ou, odds_ou, y_ou, ok, **kw)
    per_day = backtest._evaluate_joint_portfolio(
        p_1x2, odds_1x2, y_1x2, p_ou, odds_ou, y_ou, ok, groups=np.array(["a"] * 3 + ["b"] * 3), **kw
    )
    assert per_match["metrics"]["bets"] == 12
    flat = per_match["metrics"]
    ret = np.where(per_match["won"], per_match["taken_odds"] - 1, -1.0)
    # her maçta iki bahis var: t istatistiği maç kümelerine göre
    assert flat == betting_metrics(ret, per_match["taken_odds"], groups=np.repeat(np.arange(n), 2))
    assert flat["t_stat"] != pytest.approx(betting_metrics(ret)["t_stat"])
    assert len(per_match["kelly"]["curve"]) == n + 1
    assert len(per_day["kelly"]["curve"]) == 3


def test_masked_bm_kelly_groups_concurrent_bets():
    probs = np.array([0.6, 0.6, 0.6])
    odds = np.array([2.0, 2.0, 2.0])
    won = np.array([True, False, True])
    mask = np.ones(3, dtype=bool)
    seq = backtest._evaluate_masked_bm_kelly(probs, odds, won, mask)
    con = backtest._evaluate_masked_bm_kelly(probs, odds, won, mask, groups=np.array([1, 1, 1]))
    assert len(seq["kelly"]["curve"]) == 4 and len(con["kelly"]["curve"]) == 2
    assert seq["metrics"] == con["metrics"]


def test_payout_labels_mark_upper_bounds():
    assert "üst sınır" in backtest.PAYOUT_MAX and "üst sınır" in backtest.PAYOUT_BEST_SOFT
    assert "üst sınır" not in backtest.PAYOUT_SINGLE
