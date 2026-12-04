"""Regression tests for non-binary result and payout accounting, all offline."""

import pytest

from quantfoot.evaluation import clv_ledger
from quantfoot.evaluation import settlement as s


@pytest.mark.parametrize("selection, score, state, profit", [
    ("DNB Ev", (1, 1), "push", 0.0),
    ("DNB Dep", (1, 2), "win", 1.2),
    ("DNB 1", (1, 2), "loss", -1.0),
    ("DNB 2", (1, 0), "loss", -1.0),
    ("AH Ev +0.25", (1, 1), "half_win", .6),
    ("AH Ev -0,25", (1, 1), "half_loss", -.5),
    ("AH Dep +0.75", (2, 1), "half_loss", -.5),
    ("AH Dep -0.75", (1, 2), "half_win", .6),
    ("AH Ev -1.00", (2, 1), "push", 0.0),
    ("AH Dep -0.50", (0, 1), "win", 1.2),
    ("Asya 2.25 Üst", (1, 1), "half_loss", -.5),
    ("2.75 Alt", (2, 1), "half_loss", -.5),
    ("Asya 3.0 Alt", (2, 1), "push", 0.0),
    ("2.5 Üst", (2, 1), "win", 1.2),
    ("Hnd(-1) 0", (2, 1), "win", 1.2),
])
def test_known_settlement(selection, score, state, profit):
    verdict = s.settle_bet(selection, None, score)
    assert verdict.value == state
    assert verdict.net_return(2.2) == pytest.approx(profit)


@pytest.mark.parametrize("selection", ["AH Ev 0.20", "AH Dep -inf", "DEĞİL(AH Ev +0.25)", "İY AH Ev +0.25", "DNB X"])
def test_unknown_settlement_is_not_guessed(selection):
    assert s.settle_bet(selection, (0, 0), (1, 1)) is None


def test_regulation_score_and_no_settlement_for_abandoned_or_conflicting():
    rec = {"completed": True, "status": "PEN", "ht": [0, 0], "ft90": [1, 1], "ft": [6, 5]}
    assert s.settle_result("AH Ev +0.25", rec).value == "half_win"
    for override in ({"completed": False}, {"status": "ABD"}, {"status": "Ksl."}, {"result_conflict": True}, {"ft90": None},
                     {"ht": [3, 0]}):
        assert s.settle_result("AH Ev +0.25", {**rec, **override}) is None


def test_accumulator_push_and_quarter_returns_are_multiplied_by_adjusted_leg_factor():
    legs = [(s.BetResult.PUSH, None), (s.BetResult.HALF_WIN, 2.20), (s.BetResult.HALF_LOSS, None),
            (s.BetResult.WIN, 2.0)]
    assert s.accumulator_return(legs, 4, quoted_total=22.0) == pytest.approx(1.6)
    assert s.accumulator_return([(s.BetResult.PUSH, None)], 1) == 1.0
    assert s.accumulator_return([(s.BetResult.HALF_WIN, None)], 1, quoted_total=2.4) is None
    assert s.accumulator_return([(s.BetResult.WIN, 2.0)], 2) is None
    assert s.accumulator_return([(s.BetResult.LOSS, None), (None, None)], 2) == 0.0


def test_verified_clv_ledger_counts_economic_results_but_not_as_binary_hits(tmp_path):
    path = tmp_path / "ledger.jsonl"
    records = {}
    for code, name in enumerate(("DNB Ev", "AH Dep -0.25", "AH Dep +0.25", "MS 0"), 1):
        key = str(code)
        rec = {"id": key, "code": code, "selection": name, "market_key": name, "date": "2026-12-01",
               "kickoff_utc": "2026-12-01T20:00:00+00:00", "recorded_at": "2026-12-01T10:00:00+00:00",
               "p_model": .55, "odds_taken": 2.2, "evidence_v": 1, "match": "A - B"}
        rec["forecast_sha256"] = clv_ledger._evidence_hash(rec)
        records[key] = rec
    clv_ledger.save_ledger(path, records)
    result = {code: {"completed": True, "status": "MS", "ft90": [1, 1], "home": "A", "away": "B",
                     "kickoff_iso": "2026-12-01T20:00:00Z"} for code in range(1, 5)}
    assert clv_ledger.settle_ledger(path, result)["settled"] == 4
    assert clv_ledger.settle_ledger(path, result)["settled"] == 0
    settled = clv_ledger.load_ledger(path)
    assert [settled[str(i)]["flat_pnl"] for i in range(1, 5)] == pytest.approx([0, -.5, .6, 1.2])
    report = clv_ledger.summarize_clv_ledger(path)
    assert report["n_settled"] == 4 and report["n_binary_settled"] == 1
    assert report["flat_roi"] == pytest.approx(.325)
    assert report["hit_rate"] == 1.0


def test_saved_receipt_never_guesses_payout_or_accepts_conflicts():
    from quantfoot.evaluation.settlement import recorded_coupon_payout

    def row(status, payout, stake="100"):
        return {"coupon_screen": status, "payout_tl": payout, "stake_tl": stake}

    assert recorded_coupon_payout([row("İADE", "100,00")]) == ("refund", 100., 100.)
    assert recorded_coupon_payout([row("yattı", "")]) == ("loss", 100., 0.)
    assert recorded_coupon_payout([row("KAZANDI", "160")]) == ("win", 100., 160.)
    assert recorded_coupon_payout([row("KAZANDI", "")]) is None
    assert recorded_coupon_payout([row("yattı", "nan")]) is None
    assert recorded_coupon_payout([row("İADE", "1")]) is None
    assert recorded_coupon_payout([row("KAZANDI", "160"), row("KAZANDI", "200")]) is None
    assert recorded_coupon_payout([row("KAZANDI", "160"), row("bekliyor", ""),]) is None


def test_legacy_ledger_report_keeps_screen_payment_separate_from_calculated(tmp_path, monkeypatch):
    import json
    import sys

    import ledger_report

    monkeypatch.setattr(ledger_report, "ROOT", tmp_path)
    monkeypatch.setattr(ledger_report, "LEDGER", tmp_path)
    monkeypatch.setattr(sys, "argv", ["ledger_report", "--date", "2026_12_01", "--offline"])
    (tmp_path / "placed_bets_2026_12_01.csv").write_text(
        "coupon_id,placed_at,stake_tl,total_odds,n_legs,event_id,match,selection,odds,coupon_screen,payout_tl\n"
        "1,2026-12-01 11:00,100,4.4,2,1,A - B,AH Ev +0.25,2.2,KAZANDI,313\n"
        "1,2026-12-01 11:00,100,4.4,2,2,C - D,MS 1,2.0,KAZANDI,313\n"
        "2,2026-12-01 11:00,100,2.2,1,1,A - B,DNB Ev,2.2,KAZANDI,\n", encoding="utf-8")
    (tmp_path / "results_2026_12_01.json").write_text(json.dumps({
        "1": {"completed": True, "status": "FT", "ft90": [1, 1]},
        "2": {"completed": True, "status": "FT", "ft90": [1, 0]}}))
    ledger_report.main()
    report = (tmp_path / "placed_bets_report_2026_12_01.md").read_text(encoding="utf-8")
    assert "313.00 | 320.00" in report
    assert "- | 100.00" in report
    assert "kâr/zarar **+213.00 TL**" in report
    assert "YARIM KAZANÇ" in report and "İADE" in report


def test_asian_handicap_agrees_with_pricing_for_both_teams():
    import numpy as np
    from quantfoot.markets.goal_markets import asian_handicap

    grid = np.zeros((4, 4, 4, 4))
    for h in range(4):
        for a in range(4):
            grid[0, 0, h, a] = 1.0
            for side in ("Ev", "Dep"):
                for q in range(-12, 13):
                    line = q / 4
                    grade = s.settle_bet(f"AH {side} {line:+.2f}", None, (h, a))
                    expected = asian_handicap(grid, line, side)
                    assert grade.net_return(2.2) == pytest.approx(expected.ev(2.2))
            grid[0, 0, h, a] = 0.0


def test_returns_report_separates_partial_economics_and_binary_history(tmp_path):
    import json
    import getiri_raporu

    (tmp_path / "takip_kayit.json").write_text(json.dumps(
        {"1": {"s": {"AH Ev +0.25": [.6, 2.2, 1], "DNB Dep": [.6, 1.8, 1], "MS 0": [.6, 1.9, 1]}}}))
    (tmp_path / "takip_sonuc.json").write_text(json.dumps({"1": {"completed": True,
        "stake_settlements": {"AH Ev +0.25": "half_win", "DNB Dep": "push"},
        "won": {"AH Ev +0.25": True, "DNB Dep": False, "MS 0": True}}}))
    legacy = getiri_raporu.selection_returns([tmp_path])
    assert legacy["fiyat"]["borsa"] == pytest.approx([1, .90, 1])
    special = getiri_raporu.stake_sensitive_returns([tmp_path])
    assert special["half_win"] == pytest.approx((1, .6)) and special["push"] == (1, 0.)
    report = getiri_raporu.to_markdown([tmp_path], legacy, getiri_raporu.LedgerSummary(), special)
    assert "ROI +30.0%" in report and "Bu satır oynanmış bahis ödemesi değildir" in report
