"""Regression tests for non-binary result and payout accounting, all offline."""

import pytest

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




def test_football_data_stats_look_up_london_date_after_istanbul_midnight(tmp_path):
    csv = tmp_path / "E0.csv"
    csv.write_text("Date,Time,HomeTeam,AwayTeam,FTHG,FTAG,HTHG,HTAG,HC,AC,HY,AY\n"
                   "16/12/2026,21:30,Home,Away,1,0,0,0,4,3,1,2\n", encoding="utf-8")
    fixtures = [{"code": "m", "date": "2026-12-17", "home": "Home", "away": "Away",
                 "kickoff_utc": "2026-12-16T21:30:00Z"}]
    results = {"m": {"completed": True, "status": "FT", "ft90": [1, 0], "ht": [0, 0]}}

    def lookup(home, away, day):
        return s.football_data_stats(home, away, day, data_dir=tmp_path)

    assert s.enrich_results_stats(results, fixtures, fd_lookup=lookup) == 1
    assert results["m"]["corners"] == [4, 3]
    fixtures[0]["kickoff_utc"] = "2026-12-16T22:30:00Z"
    results["m"].pop("corners")
    assert s.enrich_results_stats(results, fixtures, fd_lookup=lookup) == 0
