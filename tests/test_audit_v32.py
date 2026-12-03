"""Regression tests for v32 audit findings (sources/CSV false/0, ASCII corners, live odds, target validation)."""

from __future__ import annotations

import csv
import importlib
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from quantfoot.coupons import pazar_politikasi as PP  # noqa: E402
from quantfoot.coupons.coupon_rules import leg_decision  # noqa: E402
from quantfoot.evaluation import metrics as M  # noqa: E402
from quantfoot.markets import korner_banko as KB  # noqa: E402
from quantfoot.strategy import kupon_modu as KM  # noqa: E402


# 1. Source validation + CSV false/0 preservation


@pytest.mark.parametrize("bad_ref", ["RastgeleKaynak", "Bet365", "Book", "OddsAPI (Marathonbet)", "Marathonbet [orta]", "ESPN", "Nesine (yerel)"])
def test_v32_unknown_or_soft_reference_rejected(bad_ref):
    legs = [
        {"code": 1, "match": "A - B", "name": "MS 1", "odds": 1.35, "p": 0.80, "offered": True, "reference": bad_ref},
        {"code": 2, "match": "C - D", "name": "2.5 Alt", "odds": 1.35, "p": 0.80, "offered": True, "reference": "Pinnacle"},
    ]
    res = KM.guard_legs(legs, "banko")
    assert not res.ok and any("keskin referans fiyatı yok" in e for e in res.errors)


@pytest.mark.parametrize("good_ref", ["Pinnacle", "Smarkets (borsa)", "Matchbook + Smarkets (borsa)", "OddsMath (BetInAsia/Pinnacle)"])
def test_v32_known_sharp_reference_accepted(good_ref):
    legs = [
        {"code": 1, "match": "A - B", "name": "MS 1", "odds": 1.35, "p": 0.80, "offered": True, "reference": good_ref},
        {"code": 2, "match": "C - D", "name": "2.5 Alt", "odds": 1.35, "p": 0.80, "offered": True, "reference": "Pinnacle"},
    ]
    assert KM.guard_legs(legs, "banko").ok


@pytest.mark.parametrize("false_val", ["false", "0", "FALSE", "hayir"])
def test_v32_kupon_politikasi_csv_preserves_false_and_zero_offered(tmp_path, false_val):
    kp = importlib.import_module("kupon_politikasi")
    f = tmp_path / "legs.csv"
    with f.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["match_id", "selection", "odds", "prob", "offered", "reference"])
        w.writerow(["1", "MS 1", "1.40", "0.82", false_val, "Pinnacle"])
        w.writerow(["2", "2.5 Alt", "1.40", "0.82", "1", "Pinnacle"])
    df = kp.read_legs(f)
    meta = kp._extract_leg_meta(df)
    assert meta[("1", "MS 1")]["offered"] is False
    assert meta[("2", "2.5 Alt")]["offered"] is True

    from quantfoot.strategy.accumulator_policy import evaluate_coupon
    ev = evaluate_coupon(kp.to_legs(df))
    kp.mode_guard([ev], "banko", exposure={}, leg_meta=meta)
    assert any("Nesine bülteninde yok" in r for r in ev.reasons)


@pytest.mark.parametrize("false_val", ["false", "0"])
def test_v32_kupon_politikasi_csv_preserves_false_and_zero_sharp_ref(tmp_path, false_val):
    kp = importlib.import_module("kupon_politikasi")
    f = tmp_path / "legs_sharp.csv"
    with f.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["match_id", "selection", "odds", "prob", "offered", "sharp_ref", "reference"])
        w.writerow(["1", "MS 1", "1.40", "0.82", "true", false_val, "Pinnacle"])
        w.writerow(["2", "2.5 Alt", "1.40", "0.82", "true", "1", "Pinnacle"])
    df = kp.read_legs(f)
    meta = kp._extract_leg_meta(df)
    assert meta[("1", "MS 1")]["sharp_ref"] is False

    from quantfoot.strategy.accumulator_policy import evaluate_coupon
    ev = evaluate_coupon(kp.to_legs(df))
    kp.mode_guard([ev], "banko", exposure={}, leg_meta=meta)
    assert any("keskin referans fiyatı yok" in r for r in ev.reasons)


# 2. Closed corner market ASCII spelling variants


@pytest.mark.parametrize("name", ["Korner 9.5 Ust", "korner 9,5 ust", "KORNER 9.5 UST", "Korner 11.5 alt"])
def test_v32_closed_corner_ascii_variants_rejected_everywhere(name):
    assert KB.parse_selection(name) is not None
    assert PP.policy_reason(name, 0.85, "İngiltere Premier Lig", banko=True)
    if "9" in name:
        assert PP.policy_reason(name, 0.85, "İngiltere Premier Lig", banko=False)
    assert not leg_decision({"name": name, "odds": 1.35, "p": 0.85, "league": "İngiltere Premier Lig"}).ok
    res = KM.guard_legs(
        [
            {"code": 1, "match": "A - B", "name": name, "odds": 1.35, "p": 0.85, "league": "İngiltere Premier Lig",
             "offered": True, "reference": "Pinnacle"},
            {"code": 2, "match": "C - D", "name": "MS 1", "odds": 1.35, "p": 0.80, "league": "İngiltere Premier Lig",
             "offered": True, "reference": "Pinnacle"},
        ],
        "banko",
    )
    assert not res.ok
    mod = importlib.import_module("ai_cikti_dogrula")
    assert mod.leg_rule_issues(name, 1.35, 0.85, league="İngiltere Premier Lig")


@pytest.mark.parametrize("removed_name", ["IY CS 1X", "Cifte Sans 1-X", "IY 1.5 alt", "0.5 alt"])
def test_v32_ascii_removed_markets_caught(removed_name):
    assert PP.user_removed_reason(removed_name) is not None


# 3. Live bulletin odds override stale stored odds in kupon_modu


def test_v32_bulletin_offered_updates_stale_odds_and_enforces_floor_and_cap():
    ev1 = SimpleNamespace(code=1, selections=[SimpleNamespace(name="MS 1", odds=1.19)])
    ev2 = SimpleNamespace(code=2, selections=[SimpleNamespace(name="2.5 Alt", odds=1.35)])
    off_drop = KM.bulletin_offered(KM.bulletin_book([ev1, ev2]))

    stale_legs = [
        {"code": 1, "match": "A - B", "name": "MS 1", "odds": 1.40, "p": 0.82, "offered": True, "reference": "Pinnacle"},
        {"code": 2, "match": "C - D", "name": "2.5 Alt", "odds": 1.40, "p": 0.82, "offered": True, "reference": "Pinnacle"},
    ]
    res_drop = KM.guard_legs(stale_legs, "banko", offered=off_drop)
    assert not res_drop.ok and any("< 1.20" in e for e in res_drop.errors)

    ev1_hi = SimpleNamespace(code=1, selections=[SimpleNamespace(name="MS 1", odds=1.85)])
    off_hi = KM.bulletin_offered(KM.bulletin_book([ev1_hi, ev2]))
    res_hi = KM.guard_legs(stale_legs, "banko", offered=off_hi)
    assert not res_hi.ok and any("> 1.80" in e for e in res_hi.errors)

    ev1_ok = SimpleNamespace(code=1, selections=[SimpleNamespace(name="MS 1", odds=1.28)])
    off_ok = KM.bulletin_offered(KM.bulletin_book([ev1_ok, ev2]))
    res_ok = KM.guard_legs(stale_legs, "banko", offered=off_ok)
    assert res_ok.ok and res_ok.total_odds == pytest.approx(1.28 * 1.35)


# 4. Invalid outcome indices (-1, out-of-range, non-int) must raise in all metrics


@pytest.mark.parametrize(
    "bad_y",
    [
        np.array([0, -1]),
        np.array([0, 3]),
        np.array([0.0, np.nan]),
        np.array([0.5, 1.0]),
        np.array([True, False]),
    ],
)
def test_v32_invalid_class_targets_raise_across_all_metrics(bad_y):
    p = np.array([[0.7, 0.2, 0.1], [0.2, 0.3, 0.5]])
    for fn in (M.multiclass_log_loss, M.multiclass_brier, M.ranked_probability_score, M.classwise_ece):
        with pytest.raises(ValueError):
            fn(p, bad_y)
