"""Regression tests for v31 independent audit findings."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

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
from quantfoot.strategy import banko_guard as BG  # noqa: E402
from quantfoot.strategy import kupon_modu as KM  # noqa: E402


# 1. Closed corner market bypass via casing / comma formatting


@pytest.mark.parametrize("name", ["Korner 9,5 üst", "KORNER 9.5 ÜST", "korner 9,5 Üst", "Korner 11,5 alt"])
def test_v31_closed_corner_casing_rejected_everywhere(name):
    assert KB.parse_selection(name) is not None
    assert PP.policy_reason(name, 0.85, "İngiltere Premier Lig", banko=True)
    if "9" in name:
        assert PP.policy_reason(name, 0.85, "İngiltere Premier Lig", banko=False)
    dec = leg_decision({"name": name, "odds": 1.35, "p": 0.85, "league": "İngiltere Premier Lig"})
    assert not dec.ok
    res = KM.guard_legs(
        [
            {"code": 1, "match": "A - B", "name": name, "odds": 1.35, "p": 0.85, "league": "İngiltere Premier Lig",
             "offered": True, "tier": "keskin"},
            {"code": 2, "match": "C - D", "name": "MS 1", "odds": 1.35, "p": 0.80, "league": "İngiltere Premier Lig",
             "offered": True, "tier": "keskin"},
        ],
        "banko",
    )
    assert not res.ok
    mod = importlib.import_module("ai_cikti_dogrula")
    assert mod.leg_rule_issues(name, 1.35, 0.85, league="İngiltere Premier Lig")


def test_v31_korner_parse_selection_canonical_side():
    assert KB.parse_selection("Korner 9,5 üst") == (9.5, "Üst")
    assert KB.parse_selection("Korner 11,5 alt") == (11.5, "Alt")


# 2. 3.5 Alt "only measured leagues" must reject unmeasured known divisions like D2


@pytest.mark.parametrize("league", ["Almanya Bundesliga 2", "D2"])
def test_v31_under35_unmeasured_known_league_rejected_in_banko(league):
    assert PP.policy_reason("3.5 Alt", 0.80, league, banko=True)
    assert not leg_decision({"name": "3.5 Alt", "odds": 1.35, "p": 0.80, "league": league}).ok
    res = KM.guard_legs(
        [
            {"code": 1, "match": "A - B", "name": "3.5 Alt", "odds": 1.35, "p": 0.80, "league": league,
             "offered": True, "tier": "keskin"},
            {"code": 2, "match": "C - D", "name": "MS 1", "odds": 1.35, "p": 0.80, "league": "İngiltere Premier Lig",
             "offered": True, "tier": "keskin"},
        ],
        "banko",
    )
    assert not res.ok and any("ölçülen liglerde" in e for e in res.errors)
    mod = importlib.import_module("ai_cikti_dogrula")
    assert any("ölçülen liglerde" in e for e in mod.leg_rule_issues("3.5 Alt", 1.35, 0.80, league=league))


def test_v31_under35_measured_open_vs_closed_league():
    assert PP.policy_reason("3.5 Alt", 0.80, "İngiltere Premier Lig", banko=True) is None
    assert PP.policy_reason("3.5 Alt", 0.80, "İspanya LaLiga 2", banko=True) is not None  # SP2 kapalı


# 3. Missing offered / sharp reference confirmation fails closed in kupon_modu


def test_v31_missing_offered_and_sharp_ref_rejected():
    bare = [
        {"code": 1, "match": "A - B", "name": "MS 1", "odds": 1.35, "p": 0.80},
        {"code": 2, "match": "C - D", "name": "2.5 Alt", "odds": 1.35, "p": 0.80},
    ]
    res = KM.guard_legs(bare, "banko")
    assert not res.ok
    assert any("Nesine bülteninde yok" in e for e in res.errors)
    assert any("keskin referans fiyatı yok" in e for e in res.errors)

    only_offered = [dict(x, offered=True) for x in bare]
    res_no_ref = KM.guard_legs(only_offered, "banko")
    assert not res_no_ref.ok and any("keskin referans fiyatı yok" in e for e in res_no_ref.errors)

    only_ref = [dict(x, reference="Pinnacle") for x in bare]
    res_no_off = KM.guard_legs(only_ref, "banko")
    assert not res_no_off.ok and any("Nesine bülteninde yok" in e for e in res_no_off.errors)

    confirmed = [dict(x, offered=True, reference="Pinnacle") for x in bare]
    assert KM.guard_legs(confirmed, "banko").ok

    # Live bulletin lookup can also confirm offered legs when explicit tier/reference is set
    live_offered = KM.bulletin_offered({1: {"name:MS 1": 1.35}, 2: {"name:2.5 Alt": 1.35}})
    assert KM.guard_legs(only_ref, "banko", offered=live_offered).ok


# 4. Invalid probability rows must raise instead of defaulting to uniform 1/k


@pytest.mark.parametrize(
    "bad_probs",
    [
        np.array([[np.nan, np.nan, np.nan], [0.7, 0.2, 0.1]]),
        np.array([[0.0, 0.0, 0.0], [0.7, 0.2, 0.1]]),
        np.array([[0.6, -0.1, 0.5], [0.7, 0.2, 0.1]]),
        np.array([[np.inf, 0.2, 0.1], [0.7, 0.2, 0.1]]),
    ],
)
def test_v31_invalid_probs_raise_instead_of_uniform_fallback(bad_probs):
    y = np.array([0, 1])
    for fn in (M.multiclass_log_loss, M.multiclass_brier, M.ranked_probability_score, M.classwise_ece):
        with pytest.raises(ValueError):
            fn(bad_probs, y)


def test_v31_valid_slightly_unnormalized_probs_still_normalize():
    probs = np.array([[0.51, 0.30, 0.21], [0.20, 0.32, 0.50]])
    y = np.array([0, 2])
    assert np.isfinite(M.multiclass_log_loss(probs, y))
    assert np.isfinite(M.multiclass_brier(probs, y))


# 5. ZeroDivisionError in yuksek_oran target reachability / max_banko_total


def test_v31_yuksek_oran_target_reachable_no_zero_division():
    assert KM.target_reachable(5.0, "yuksek_oran") is True
    assert KM.target_reachable(1000.0, "yuksek_oran") is False
    pol = KM.policy("yuksek_oran")
    assert BG.max_banko_total(2, pol.guard) == pytest.approx(pol.max_leg_odds ** 2)
