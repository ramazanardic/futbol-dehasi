"""Regression tests for the audit items still open after v33 (Y05, Y07, K14)."""

import math

import pytest

from quantfoot.coupons.coupon_rules import build_rules_coupon
from quantfoot.markets.bet_builder import price_bet_builder
from quantfoot.markets.omni_markets import compute_omni_markets
from quantfoot.markets.player_markets import PlayerProfile, price_player_markets
from quantfoot.strategy.coupon_builder import select_best_valid_bet
from quantfoot import settings as S


def test_y05_rules_coupon_never_reaches_20_total_odds():
    legs = [{"code": i, "match": f"Ev{i} - Dep{i}", "name": "İY 0.5 Üst", "odds": 1.78, "p": 0.80}
            for i in range(6)]
    coupon = build_rules_coupon(legs, prefer_n=6, max_legs=6)
    assert coupon.legs, "kupon boş olmamalı"
    assert coupon.total_odds < S.BANKO_MAX_TOTAL_ODDS
    assert len(coupon.legs) == 5  # 1.78^6 ≈ 31.8; 6. bacak sınırı aşar


@pytest.mark.parametrize("mu", [(1.5, 1.1), (0.7, 0.6), (2.8, 0.4)])
def test_y07_zero_pas_fallback_never_reopens_removed_markets(mu):
    bundle = compute_omni_markets(*mu, league="e0")
    recs = select_best_valid_bet("m1", "H", "A", "e0", "", bundle, min_prob=0.999)
    for r in recs:
        assert not r.selection.startswith("ÇŞ"), r.selection
        assert r.selection != "İY 1.5 Alt"
        if r.stepped_down_from == "Zorunlu Güvenli Kademe (0 PAS Modu)":
            assert r.selection not in set(r.blocked_traps or [])


def test_k14_goal_or_assist_is_impossible_with_0_0():
    j = compute_omni_markets(1.6, 1.1, league="e0").joint
    pl = {"Kane": PlayerProfile("Kane", "Ev", goal_share=0.4, assist_share=0.2, minutes=90)}
    q = price_bet_builder(["Skor 0-0", "Kane: Gol veya Asist"], j, players=pl)
    assert q.probability == pytest.approx(0.0, abs=1e-12)
    single = price_bet_builder(["Kane: Gol veya Asist"], j, players=pl).probability
    book = price_player_markets(j, list(pl.values()))["Kane"]["Gol veya Asist"]
    assert single == pytest.approx(book, rel=1e-6)


def test_k14_timed_scorer_respects_minutes_on_pitch():
    j = compute_omni_markets(1.6, 1.1, league="e0").joint
    sub = PlayerProfile("Yedek", "Ev", goal_share=0.3, minutes=15, starter=False)
    single = price_player_markets(j, [sub])["Yedek"]["İlk Golü Atar"]
    combo = price_bet_builder(["Yedek: İlk Golü Atar"], j, players={"Yedek": sub}).probability
    assert combo == pytest.approx(single, rel=0.05)  # eskiden ~14× şişiyordu
    assert math.isfinite(combo)
