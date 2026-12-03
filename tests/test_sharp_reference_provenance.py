"""Source provenance must survive candidate construction and JSON ingestion."""
import datetime as dt
import json

import pytest

import nesine_kupon as builder
from sonuc_defteri import legs_from_file
from quantfoot.strategy.kupon_modu import guard_legs


@pytest.mark.parametrize("reference", ["OddsMath (BetInAsia/Pinnacle)", "OddsMath (Borsa)",
                                       "Pinnacle (football-data)"])
def test_builder_preserves_approved_full_reference(reference):
    legs = candidate_legs(reference)
    assert len(legs) == 2
    assert [leg["reference"] for leg in legs] == [reference, reference]
    assert guard_legs(legs, at_selection=False).ok


def test_builder_does_not_clean_an_unapproved_source_into_an_approved_one():
    assert not candidate_legs("Pinnacle (arbitrary)")


def candidate_legs(reference):
    now = dt.datetime(2026, 11, 19, 9, tzinfo=dt.timezone(dt.timedelta(hours=3)))
    matches = [
        {"status": "fiyatlandı", "reference": reference, "kickoff_iso": "2026-11-19T20:00:00+03:00",
         "kickoff": "2026-11-19 20:00", "code": i, "league": "İngiltere Premier Lig",
         "home": f"A{i}", "away": f"B{i}",
         "selections": [{"market": "MS", "name": "MS 1", "selection": "1", "odds": 1.40,
                         "fair_prob": .85, "ev": .19, "mbs": 1, "direct": True}]}
        for i in (1, 2)
    ]
    return [p[0] for p in builder.candidates(matches, now, 1.20, .70, False,
                                            market_calibration=None, keep_all=True)]


@pytest.mark.parametrize(("reference", "flag", "expected"), [
    ("Bilinmeyen kaynak", True, False),
    ("Bilinmeyen kaynak", "true", False),
    ("", True, False),
    ("Pinnacle", True, True),
    ("Pinnacle", False, False),
    ("Pinnacle", None, True),
])
def test_imported_json_flag_cannot_override_source_validation(tmp_path, reference, flag, expected):
    f = tmp_path / "coupon.json"
    f.write_text(json.dumps({"legs": [
        {"code": i, "match": f"A{i} - B{i}", "name": name, "odds": 1.40, "p": .85,
         "league": "İngiltere Premier Lig", "offered": True, "direct": True,
         "reference": reference, "sharp_ref": flag}
        for i, name in enumerate(("MS 1", "2.5 Üst"), 1)]}), encoding="utf-8")
    result = guard_legs(legs_from_file(f), at_selection=False)
    assert result.ok is expected
    if not expected:
        assert any("keskin referans fiyatı yok" in why for why in result.errors)
