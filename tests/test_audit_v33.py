"""Regression tests for v33 audit findings (JSON string false/0, exact sharp source, malformed bulletin)."""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from quantfoot.strategy import kupon_modu as KM  # noqa: E402


# 1. JSON string "false" / "0" / invalid bool tokens fail closed


@pytest.mark.parametrize("token", ["false", "0", "0.0", "hayir", "hayır", "no", "belki"])
def test_v33_string_false_and_zero_offered_or_sharp_rejected(token):
    legs_off = [
        {"code": 1, "match": "A - B", "name": "MS 1", "odds": 1.35, "p": 0.80, "offered": token, "reference": "Pinnacle"},
        {"code": 2, "match": "C - D", "name": "2.5 Alt", "odds": 1.35, "p": 0.80, "offered": True, "reference": "Pinnacle"},
    ]
    res_off = KM.guard_legs(legs_off, "banko")
    assert not res_off.ok and any("Nesine bülteninde yok" in e for e in res_off.errors)

    legs_sharp = [
        {"code": 1, "match": "A - B", "name": "MS 1", "odds": 1.35, "p": 0.80, "offered": True, "sharp_ref": token,
         "reference": "Pinnacle"},
        {"code": 2, "match": "C - D", "name": "2.5 Alt", "odds": 1.35, "p": 0.80, "offered": True, "reference": "Pinnacle"},
    ]
    res_sharp = KM.guard_legs(legs_sharp, "banko")
    assert not res_sharp.ok and any("keskin referans fiyatı yok" in e for e in res_sharp.errors)


@pytest.mark.parametrize("token", ["false", "0"])
def test_v33_json_ledger_kaydet_rejects_string_false_and_zero(tmp_path, monkeypatch, token):
    sd = importlib.import_module("sonuc_defteri")
    coupon_file = tmp_path / "kupon.json"
    coupon_file.write_text(
        json.dumps(
            {
                "coupons": [
                    {
                        "legs": [
                            {
                                "code": 1,
                                "match": "A - B",
                                "market": "MS",
                                "selection": "MS 1",
                                "name": "MS 1",
                                "odds": 1.35,
                                "p": 0.80,
                                "kickoff": "2026-12-03 20:00",
                                "offered": token,
                                "reference": "Pinnacle",
                                "live": "false",
                            },
                            {
                                "code": 2,
                                "match": "C - D",
                                "market": "AÜ",
                                "selection": "2.5 Alt",
                                "name": "2.5 Alt",
                                "odds": 1.35,
                                "p": 0.80,
                                "kickoff": "2026-12-03 20:00",
                                "offered": "true",
                                "reference": "Pinnacle",
                                "live": "0",
                            },
                        ]
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    legs = sd.legs_from_file(coupon_file, 0)
    assert legs[0]["live"] is False and legs[1]["live"] is False
    assert KM.to_leg(legs[0]).live is False
    monkeypatch.setattr(sd, "ai_area", lambda: tmp_path)
    sd.main(["kaydet", "--dosya", str(coupon_file), "--id", "V33", "--tutar", "100"])
    saved = KM.load_placed(tmp_path)[0]
    assert saved["guard_ok"] is False
    assert any("Nesine bülteninde yok" in e for e in saved["guard_errors"])


# 2. Exact / structural sharp source matching (no loose prefix bypass)


@pytest.mark.parametrize(
    "spoofed_ref",
    [
        "Pinnacle olmayan kaynak",
        "Pinnacle (sahte)",
        "Smarkets benzeri",
        "Matchbook + Bet365",
        "OddsMath (Bet365)",
        "OddsMath (keskin konsensüs)",
        "Pinnacle + Sahte (borsa)",
        "Pinnacle [orta]",
    ],
)
def test_v33_spoofed_sharp_prefix_rejected(spoofed_ref):
    legs = [
        {"code": 1, "match": "A - B", "name": "MS 1", "odds": 1.35, "p": 0.80, "offered": True, "reference": spoofed_ref},
        {"code": 2, "match": "C - D", "name": "2.5 Alt", "odds": 1.35, "p": 0.80, "offered": True, "reference": "Pinnacle"},
    ]
    res = KM.guard_legs(legs, "banko")
    assert not res.ok and any("keskin referans fiyatı yok" in e for e in res.errors)


@pytest.mark.parametrize(
    "valid_ref",
    [
        "Pinnacle",
        "Pinnacle (football-data)",
        "Pinnacle (TheOddsAPI)",
        "Smarkets (borsa)",
        "Matchbook (borsa)",
        "Matchbook + Smarkets (borsa)",
        "Betfair Borsası (football-data)",
        "OddsMath (BetInAsia/Pinnacle)",
        "OddsMath (Borsa)",
        "Pinnacle + Smarkets + OddsMath (keskin konsensüs)",
    ],
)
def test_v33_real_sharp_sources_accepted(valid_ref):
    legs = [
        {"code": 1, "match": "A - B", "name": "MS 1", "odds": 1.35, "p": 0.80, "offered": True, "reference": valid_ref},
        {"code": 2, "match": "C - D", "name": "2.5 Alt", "odds": 1.35, "p": 0.80, "offered": True, "reference": "Pinnacle"},
    ]
    assert KM.guard_legs(legs, "banko").ok


# 3. Non-numeric or malformed bulletin / leg fields must reject cleanly without raising


def test_v33_non_numeric_bulletin_or_leg_values_return_clean_rejection():
    legs = [
        {"code": 1, "match": "A - B", "name": "MS 1", "odds": 1.35, "p": 0.80, "offered": True, "reference": "Pinnacle"},
        {"code": 2, "match": "C - D", "name": "2.5 Alt", "odds": 1.35, "p": 0.80, "offered": True, "reference": "Pinnacle"},
    ]

    off_text = KM.bulletin_offered({1: {"name:MS 1": "metin"}, 2: {"name:2.5 Alt": 1.35}})
    assert off_text(1, None, "MS 1") is False
    res_text = KM.guard_legs(legs, "banko", offered=off_text)
    assert not res_text.ok and any("Nesine bülteninde yok" in e for e in res_text.errors)

    off_bad_row = KM.bulletin_offered({1: "bozuk_kayit", 2: {"name:2.5 Alt": 1.35}})
    assert off_bad_row(1, None, "MS 1") is False
    assert not KM.guard_legs(legs, "banko", offered=off_bad_row).ok

    ev1 = SimpleNamespace(code=1, selections=[SimpleNamespace(name="MS 1", odds="metin")])
    ev2 = SimpleNamespace(code=2, selections=[SimpleNamespace(name="2.5 Alt", odds=1.35)])
    off_book = KM.bulletin_offered(KM.bulletin_book([ev1, ev2]))
    assert not KM.guard_legs(legs, "banko", offered=off_book).ok

    bad_leg = [
        {"code": 1, "match": "A - B", "name": "MS 1", "odds": "metin", "p": 0.80, "offered": True, "reference": "Pinnacle"},
        {"code": 2, "match": "C - D", "name": "2.5 Alt", "odds": 1.35, "p": "bozuk", "offered": True, "reference": "Pinnacle"},
    ]
    res_bad_leg = KM.guard_legs(bad_leg, "banko")
    assert not res_bad_leg.ok and any("doğrulanamadı" in e for e in res_bad_leg.errors)
