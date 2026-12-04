"""No live observations, receipt guesses or penalty scores in the financial ledger."""

import datetime as dt

import pytest

import sonuc_defteri as sd
from quantfoot.evaluation import leg_grading
from quantfoot.evaluation.settlement import BetResult
from quantfoot.strategy.kupon_modu import open_exposure


def leg(code, name, odds=2.2, **fields):
    return {"code": code, "name": name, "odds": odds, "ko": "2026-12-01 20:00", "home": "A", "away": "B", "p": .6, **fields}


def final(a=1, b=1, **fields):
    return {"state": "bitti", "status": "MS", "ft90": [a, b], "home": "A", "away": "B", "kickoff_iso": "2026-12-01T20:00:00+03:00", **fields}


def test_live_grading_distinguishes_half_result_and_requires_regulation_score():
    l = leg(1, "AH Ev +0.25")
    assert leg_grading.grade_outcome(l, {"state": "canlı", "score": [1, 1], "minute": 89}) is None
    assert leg_grading.grade_outcome(l, final(status="PEN", ft=[7, 6])) is BetResult.HALF_WIN
    assert leg_grading.grade_outcome(l, {"state": "bitti", "status": "PEN", "ft": [7, 6]}) is None
    assert leg_grading.grade_outcome(l, final(status="ABD")) is None
    assert leg_grading.grade_outcome(l, final(result_conflict=True)) is None
    assert leg_grading.grade_outcome({**l, "market": "İlk Yarı Asya Handikabı"}, final()) is None
    assert leg_grading.grade_outcome({**l, "market": "Uzatma Asya Handikabı"}, final()) is None


def test_live_ledger_is_idempotent_and_roi_not_confused_with_accuracy(tmp_path):
    legs = [leg(1, "AH Ev +0.25"), leg(2, "DNB Dep"), leg(3, "MS 1", 2)]
    ticket = {"id": "K", "stake": 100, "odds": 9.68, "legs": legs}
    assert sd.grade_coupons([ticket], {1: {"state": "canlı", "score": [1, 1]}}) == []
    assert ticket["status"] == "açık"
    rows = sd.grade_coupons([ticket], {1: final(status="PEN", ft=[7, 6]), 2: final(), 3: final(2, 1)})
    assert [(r["settlement"], r["won"], r["flat_pnl"]) for r in rows] == [
        ("half_win", None, .6), ("push", None, 0.), ("win", 1, 1.)]
    assert ticket["status"] == "düzeltilmiş sonuç"
    assert legs[0]["ft"] == [1, 1]
    assert sd.append_ledger(tmp_path, rows) == 3
    assert sd.append_ledger(tmp_path, rows) == 0
    assert sd.grade_coupons([ticket], {}) == []
    rep = "\n".join(sd.calibration_report(sd.read_ledger(tmp_path)))
    assert "tümü | 1" in rep and "yarım kazanç" in rep
    summary = "\n".join(sd.summary_lines([ticket]))
    assert "320.00 TL" in summary and "teorik" in summary.lower()
    assert "net +220.00 TL" in summary


def test_old_binary_asian_grading_is_replaced_only_after_official_evidence(tmp_path):
    p = sd.ledger_path(tmp_path)
    p.parent.mkdir()
    p.write_text("coupon_id,code,name,p,won,ft\nK,1,DNB Ev,.7,0,\"[1,1]\"\n")
    ticket = {"id": "K", "legs": [leg(1, "DNB Ev", won=False, state="bitti", ft=[1, 1])]}
    assert sd.read_ledger(tmp_path) == []
    assert sd.grade_coupons([ticket], {}) == []
    assert ticket["status"] == "açık"
    rows = sd.grade_coupons([ticket], {1: final()})
    assert sd.append_ledger(tmp_path, rows) == 1
    assert sd.read_ledger(tmp_path)[0]["settlement"] == "push"
    assert ticket["status"] == "iade"


def test_official_match_phase_overrides_auxiliary_phase_but_not_auxiliary_score_conflict():
    observed = {"state": "bitti", "status": "FT", "ft": [3, 2], "ft90": [3, 2], "corners": [8, 2]}
    result = sd.merge_tracking_result(observed, {"completed": True, "status": "UZT", "ht": [1, 1], "ft90": [1, 1]})
    assert result["status"] == "UZT" and result["ft"] == [1, 1]
    assert result.get("corners") is None
    assert leg_grading.grade_outcome(leg(1, "DNB Ev"), result) is BetResult.PUSH
    assert sd.merge_tracking_result(observed, {"completed": False, "result_conflict": True})["state"] != "bitti"
    assert sd.merge_tracking_result(observed, {"completed": True, "status": "Ksl.", "ht": [0, 0], "ft90": [1, 1]})["state"] != "bitti"


def test_open_exposure_keeps_provisional_but_not_confirmed_partial_legs():
    current = dt.datetime(2026, 12, 1, 19, tzinfo=dt.timezone(dt.timedelta(hours=3)))
    ticket = {"status": "açık", "legs": [
        leg(1, "DNB Ev", settlement="push", state="bitti", ft=[1, 1]),
        leg(2, "MS 1", won=True, state="canlı", ft=None),
        leg(3, "MS 1"),
    ]}
    assert open_exposure(coupons=[ticket], now=current) == {"2": 1, "3": 1}


def test_explicit_system_ticket_does_not_report_accumulator_payment():
    ticket = {"id": "S", "stake": 100, "odds": 4.4, "system_sizes": [1, 2],
              "legs": [leg(1, "MS 1"), leg(2, "MS 2")]}
    sd.grade_coupons([ticket], {1: final(2, 1), 2: final(2, 1)})
    assert ticket["status"] == "sistem ödemesi belirsiz"
    summary = "\n".join(sd.summary_lines([ticket]))
    assert "net -100.00 TL" not in summary and "ödeme veya türü belirsiz 100.00 TL" in summary


def test_equivalent_asian_labels_do_not_create_a_false_conflict():
    assert leg_grading.grade_outcome(leg(1, "AH Ev +0.25", sel="Ev +0,25"), final()) is BetResult.HALF_WIN
    assert leg_grading.grade_outcome(leg(1, "DNB Ev", sel="DNB 1"), final()) is BetResult.PUSH
    assert leg_grading.grade_outcome(leg(1, "AH Ev +0.25", sel="AH Ev -0.25"), final()) is None


def test_recording_system_ticket_preserves_metadata_from_source(tmp_path):
    import json

    source = tmp_path / "ticket.json"
    source.write_text(json.dumps({"coupons": [{"legs": [leg(1, "MS 1"), leg(2, "MS 2")],
                                             "system_sizes": [1, 2]}]}))
    args = type("Args", (), {"dosya": source, "kupon_no": 1, "oranlar": [], "mod": "eski",
                              "id": "SYS", "tarih": "2026-12-01", "tutar": 100, "oran": 4.4})()
    sd.cmd_kaydet(args, tmp_path)
    saved = sd.KM.load_placed(tmp_path)[0]
    assert saved["system_sizes"] == [1, 2]
    sd.grade_coupons([saved], {1: final(2, 1), 2: final(2, 1)})
    assert saved["status"] == "sistem ödemesi belirsiz"
