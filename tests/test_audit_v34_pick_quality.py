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


# 2. gunluk_analiz.best_pick: 0.60 floor & direct/policy-aligned ranking


def test_v34_best_pick_enforces_060_floor_for_sharp():
    ga = importlib.import_module("gunluk_analiz")
    m = {
        "status": "fiyatlandı",
        "reference": "Pinnacle",
        "league": "İngiltere Premier Lig",
        "selections": [
            {"name": "MS 1", "market": "Maç Sonucu", "selection": "1", "fair_prob": 0.58, "odds": 1.55, "ev": -0.10, "direct": True},
        ],
    }
    pick, _ = ga.best_pick(m)
    assert pick is None


def test_v34_best_pick_prefers_direct_and_rejects_weak_derived():
    ga = importlib.import_module("gunluk_analiz")
    m = {
        "status": "fiyatlandı",
        "reference": "Pinnacle",
        "league": "İngiltere Premier Lig",
        "selections": [
            {"name": "Ev Sahibi İki Yarıda da Gol: Atar", "market": "Ev Sahibi İki Yarıda da Gol", "selection": "Atar", "fair_prob": 0.68, "odds": 1.28, "ev": -0.13, "direct": False},
            {"name": "MS 1", "market": "Maç Sonucu", "selection": "1", "fair_prob": 0.66, "odds": 1.60, "ev": 0.056, "direct": True},  # 5 Ara: EV tabanı
        ],
    }
    pick, _ = ga.best_pick(m)
    assert pick is not None and pick["name"] == "MS 1"

    m_weak_derived = {
        "status": "fiyatlandı",
        "reference": "Pinnacle",
        "league": "İngiltere Premier Lig",
        "selections": [
            {"name": "Ev Sahibi İki Yarıda da Gol: Atar", "market": "Ev Sahibi İki Yarıda da Gol", "selection": "Atar", "fair_prob": 0.61, "odds": 1.45, "ev": -0.115, "direct": False},
        ],
    }
    pick2, _ = ga.best_pick(m_weak_derived)
    assert pick2 is None


# 3. derin_tahmin.update_table falls back to safe direct alternative instead of blanking when contradicted


def test_v34_derin_tahmin_uses_safe_direct_fallback_when_previous_pick_contradicted(tmp_path, monkeypatch):
    dt_mod = importlib.import_module("derin_tahmin")
    monkeypatch.setattr(dt_mod, "AREA", tmp_path)
    day = tmp_path / "2099-12-05"
    day.mkdir()
    csv_path = day / "mac_tahminleri.csv"
    base_row = {
        "tarih": "2099-12-05",
        "saat": "20:00",
        "lig": "İngiltere Premier Lig",
        "mac": "A - B",
        "nesine_kodu": "1",
        "ana_secim_pazar": "1. Yarı 0,5 Gol Alt/Üst",
        "ana_secim": "0,5 Üst",
        "nesine_oran": "1.25",
        "olasilik": "0.6600",
        "secim_adi": "İY 0.5 Üst",
        "not": "",
        "analiz_parmak_izi": "basis-1",
    }
    with csv_path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(base_row))
        w.writeheader()
        w.writerow(base_row)

    rows = [
        {
            "code": 1,
            "kickoff": "2099-12-05 20:00",
            "analiz_parmak_izi": "basis-1",
            "pick": None,
            "dropped": [{"name": "İY 0.5 Üst", "verdict": "⚠"}],
            "legs": [
                {"name": "İY 0.5 Üst", "market": "1. Yarı 0,5 Gol Alt/Üst", "sel": "0,5 Üst", "p": 0.66, "odds": 1.25, "verdict": "⚠ geçmiş desteklemiyor"},
                {"name": "2.5 Alt", "market": "2,5 Gol Alt/Üst", "sel": "2,5 Alt", "p": 0.67, "odds": 1.50, "verdict": "✓ geçmiş destekliyor"},  # 5 Ara: EV tabanı
            ],
        }
    ]
    assert dt_mod.update_table("2099-12-05", rows) == 1
    out = list(csv.DictReader(csv_path.open(encoding="utf-8-sig")))[0]
    assert out["secim_adi"] == "2.5 Alt"
    assert out["ana_secim"] == "2,5 Alt"
    assert out["not"] == dt_mod.FALLBACK_ALT_NOTE
