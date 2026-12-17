"""Consensus v2: pricing, online evaluation and diagnostic guardrails."""
import math

import pytest

from quantfoot.models.consensus_engine import (
    SourceQuote,
    WalkForwardLogPool,
    adjust_lambdas_for_lineup,
    clv_gate,
    compute_clv,
    detect_steam_lag,
    dynamic_rho,
    liquidity_weighted_consensus,
    log_pool_blend,
    odds_ratio_devig,
    quarter_kelly_stake,
    shin_devig,
)


@pytest.mark.parametrize("fn", [shin_devig, odds_ratio_devig])
def test_de_vig(fn):
    odds = (1.40, 4.60, 8.50)
    p = fn(odds)
    assert sum(p) == pytest.approx(1)
    assert p[0] > (1 / odds[0]) / sum(1 / o for o in odds)
    assert fn((2, 2)) == pytest.approx((0.5, 0.5))
    with pytest.raises(ValueError):
        fn((1.7, float("nan")))
    with pytest.raises(ValueError):
        fn((1.6, 2.5), iterations=0)


def test_consensus_gates_only_valid_fresh_distinct_inputs():
    old = SourceQuote("Pinnacle", (1.90, 3.50, 4.20), 3.5)
    smarkets = SourceQuote("Smarkets", (1.92, 3.45, 4.10), 0.2, 0.015)
    matchbook = SourceQuote("Matchbook", (1.90, 3.50, 4.15), 0.2, 0.015)
    fresh = SourceQuote("Pinnacle (TheOddsAPI)", old.odds, 0.3)
    bad = SourceQuote("Pinnacle", (1.25, 2.0, 3.0), 0.2)
    disagree = SourceQuote("Betfair", (2.7, 3.1, 2.75), 0.2, 0.015)
    assert liquidity_weighted_consensus([old]).reason == "eski_fiyat"
    assert not liquidity_weighted_consensus([smarkets]).usable_for_betting
    assert not liquidity_weighted_consensus([smarkets, smarkets, bad]).usable_for_betting
    assert not liquidity_weighted_consensus([smarkets, disagree]).usable_for_betting
    result = liquidity_weighted_consensus([smarkets, matchbook, old])
    assert result.usable_for_betting and result.reason == "coklu_borsa_konsensus"
    assert "Pinnacle" not in result.sources_used
    assert liquidity_weighted_consensus([fresh, smarkets]).reason == "keskin_taze"
    with pytest.raises(ValueError):
        liquidity_weighted_consensus([SourceQuote("Pinnacle", old.odds, -0.5)])
    with pytest.raises(ValueError):
        liquidity_weighted_consensus([fresh], method="typo")


def test_walk_forward_starts_at_market_and_learns_only_on_update():
    model = WalkForwardLogPool(min_samples=10, kappa=100)
    market, poor = (0.7, 0.2, 0.1), (0.34, 0.33, 0.33)
    for i in range(30):
        assert sum(model.predict(market, poor)) == pytest.approx(1)
        model.update(market, poor, 0 if i % 10 < 7 else 1 if i % 10 < 9 else 2)
    assert model.current_weight == 0
    stronger = WalkForwardLogPool(min_samples=4, kappa=4)
    for _ in range(4):
        assert stronger.predict(poor, market) == pytest.approx(poor)
        stronger.update(poor, market, 0)
    assert 0 < stronger.current_weight <= 0.35
    assert stronger.predict(poor, market)[0] > poor[0]


def test_log_pool_blend_symmetry_and_validation():
    p = log_pool_blend((0.5, 0.3, 0.2), (0.2, 0.3, 0.5), 0.5)
    assert p[0] == pytest.approx(p[2])
    assert sum(p) == pytest.approx(1)
    with pytest.raises(ValueError):
        log_pool_blend((0, 0), (0.5, 0.5), 0.5)
    with pytest.raises(ValueError):
        log_pool_blend((0.2, -0.2), (0.5, 0.5), 0.5)


def test_kelly_stake_follows_neutral_policy_and_explicit_limits():
    # Kural dosyası nötr: pazar yasağı, oran alt sınırı ve eşik yok; pay = katsayı × Kelly.
    for market in ("Çifte Şans 1X", "Tek/Çift Tek", "12", "x2"):
        assert quarter_kelly_stake(market, 0.84, 1.6) == pytest.approx(0.344 / 0.6)
    assert quarter_kelly_stake("MS 1", 0.90, 1.20) > 0
    assert quarter_kelly_stake("MS 1", 0.40, 2) == 0  # avantaj yok
    base = quarter_kelly_stake("İY 1", 0.53, 2, fraction=0.25, max_stake=0.02)
    assert 0 < quarter_kelly_stake("İY 1", 0.53, 2, fraction=0.25, max_stake=0.02,
                                   correlated_bets_same_slate=3) < base <= 0.02
    assert quarter_kelly_stake("MS 1", 0.8, 2, max_edge=0.5) == 0


def test_steam_rho_and_lineups_are_diagnostic():
    assert detect_steam_lag(0.50, 0.56, 1.92)["steam_lag_signal"] is True
    assert detect_steam_lag(0.50, 0.51, 1.92)["steam_lag_signal"] is False
    assert detect_steam_lag(0.80, 1.10, 1.92)["steam_lag_signal"] is False
    assert -0.18 <= dynamic_rho(1.85, "Egypt Premier League") < dynamic_rho(3.35, "England U21") <= -0.04
    lh, la = adjust_lambdas_for_lineup(1.40, 1.10, home_att_delta=-0.15, away_def_delta=0.05)
    assert lh < 1.4 and la == pytest.approx(1.10)
    lh, _ = adjust_lambdas_for_lineup(1.4, 1.1, home_att_delta=-5, max_shift=0.22)
    assert lh == pytest.approx(1.4 * math.exp(-0.22))


def test_clv_gate_rejects_unreliable_samples():
    assert compute_clv(2.10, 0.5) == pytest.approx(0.05)
    assert clv_gate([0.04] * 20)["reason"] == "yetersiz_orneklem"
    assert clv_gate([0.03] * 60)["passed"] is False
    assert clv_gate([0.02, 0.04] * 30)["passed"] is True


def test_panel_waits_for_known_outcomes_before_learning():
    import datetime as dt

    from quantfoot.evaluation import ileri_kayit as ik
    from quantfoot.evaluation.performans_paneli import KEYS, comparison

    origin = dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc)
    joined, inputs = [], {}
    for index in range(25):
        kickoff = origin + dt.timedelta(days=index, hours=12)
        mid = str(index)
        forecast = {"id": mid, "kickoff_utc": kickoff.isoformat(),
                    "kayit_utc": (kickoff - dt.timedelta(hours=1)).isoformat(),
                    "kapanis": dict(zip(KEYS, [0.3, 0.35, 0.35]))}
        inputs[mid] = {**forecast, "pro": dict(zip(KEYS, [0.75, 0.1, 0.15]))}
        joined.append(ik.Joined(forecast, {"ft": [1, 0], "kayit_utc": (origin + dt.timedelta(days=30)).isoformat()},
                                None))
    scores = comparison(joined[::-1], inputs)
    assert scores["Log-Pool karışım"]["logloss"] == pytest.approx(scores["Kapanış"]["logloss"])
    for j in joined[:20]:
        j.sonuc["kayit_utc"] = (ik.utc(j.tahmin["kickoff_utc"]) + dt.timedelta(hours=2)).isoformat()
    scores = comparison(joined[::-1], inputs)
    assert scores["Log-Pool karışım"]["n"] == 25
    assert scores["Log-Pool karışım"]["logloss"] < scores["Kapanış"]["logloss"]


def test_daily_report_keeps_approval_separate_from_consensus(monkeypatch):
    import datetime as dt
    import importlib.util
    import sys
    from pathlib import Path

    spec = importlib.util.spec_from_file_location(
        "consensus_daily", Path(__file__).resolve().parents[1] / "scripts/gunun_maclari.py",
    )
    daily = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, daily)
    spec.loader.exec_module(daily)
    now = dt.datetime(2026, 12, 15, 13, tzinfo=dt.timezone.utc)
    match = daily.Match("Alpha", "Beta", "2026-12-15T20:00:00Z", "E0",
                        "Pinnacle", [1.90, 3.50, 4.20], None)
    match.fetched_utc = now.isoformat()
    match.tercih = {"degerli": [{"market": "MS 1", "odds": 1.9, "edge": 0.08}]}
    row = daily.report_match(match, now)
    assert row["konsensus_kapisi"]["kullanilabilir"]
    assert row["onayli_secimler"][0]["ceyrek_kelly"] > 0
    assert "ceyrek_kelly" not in match.tercih["degerli"][0]
    row = daily.report_match(match, now + dt.timedelta(hours=3))  # fiyat yaşı sınırı yok (kural dosyası nötr)
    assert row["konsensus_kapisi"]["neden"] == "keskin_taze" and row["onayli_secimler"]
