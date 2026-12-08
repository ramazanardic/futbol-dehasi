"""Regression tests for v34 pick quality improvements, derin_tahmin fallback, and sharp source tags."""

from __future__ import annotations

import csv
import importlib
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from quantfoot.strategy import kupon_modu as KM  # noqa: E402


# 1. Valid OddsMath & API-Football sharp source tags accepted; spoofed ones rejected


@pytest.mark.parametrize(
    "valid_ref",
    [
        "OddsMath (BetInAsia/Pinnacle)",
        "OddsMath (BetInAsia/Matchbook)",
        "OddsMath (BetInAsia/Smarkets)",
        "OddsMath (BetInAsia/Betfair)",
        "OddsMath (Borsa: Matchbook)",
        "OddsMath (Borsa: Smarkets)",
        "OddsMath (Borsa)",
        "Pinnacle (API-Football)",
        "Betfair (API-Football)",
    ],
)
def test_v34_valid_oddsmath_and_api_football_sharp_sources_accepted(valid_ref):
    assert KM.is_known_sharp_ref(valid_ref) is True
    legs = [
        {"code": 1, "match": "A - B", "name": "MS 1", "odds": 1.35, "p": 0.80, "offered": True, "reference": valid_ref},
        {"code": 2, "match": "C - D", "name": "2.5 Alt", "odds": 1.35, "p": 0.80, "offered": True, "reference": "Pinnacle"},
    ]
    assert KM.guard_legs(legs, "banko").ok


@pytest.mark.parametrize(
    "bad_ref",
    [
        "OddsMath (Bet365)",
        "OddsMath (BetInAsia/Bet365)",
        "OddsMath (Borsa: sahte)",
        "API-Football (Bet365)",
        "Pinnacle (sahte)",
        "Pinnacle olmayan kaynak",
        "RastgeleKaynak",
    ],
)
def test_v34_spoofed_sources_and_sharp_ref_true_with_unknown_ref_rejected(bad_ref):
    assert KM.is_known_sharp_ref(bad_ref) is False
    legs = [
        {"code": 1, "match": "A - B", "name": "MS 1", "odds": 1.35, "p": 0.80, "offered": True, "sharp_ref": True,
         "reference": bad_ref},
        {"code": 2, "match": "C - D", "name": "2.5 Alt", "odds": 1.35, "p": 0.80, "offered": True, "reference": "Pinnacle"},
    ]
    res = KM.guard_legs(legs, "banko")
    assert not res.ok and any("keskin referans fiyatı yok" in e for e in res.errors)
