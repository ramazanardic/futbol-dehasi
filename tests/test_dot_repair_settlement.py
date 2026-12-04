"""Regressions found in the two independent audits."""
import json

import numpy as np
import pytest

from quantfoot.data.nesine import translate, parse_results
from quantfoot.evaluation.leg_grading import early_decide, grade
from quantfoot.markets.devig import devig
from quantfoot.markets.halves_btts import compute_halves_btts
from quantfoot.markets.tail_goals import negative_binomial_score_matrix


def test_live_exact_score_does_not_settle_after_halftime():
    assert early_decide({"name": "Skor 2-1"},
                        {"state": "canlı", "score": [2, 1], "ht": [1, 0]}) is None


def test_live_both_halves_btts_only_settles_after_both_halves_score():
    leg = {"name": "KGKG"}
    assert early_decide(leg, {"state": "canlı", "score": [2, 1], "ht": [1, 1]}) is None
    assert early_decide(leg, {"state": "canlı", "score": [2, 2], "ht": [1, 1]}) is True
    assert early_decide(leg, {"state": "canlı", "score": [2, 2], "ht": [1, 0]}) is False
    assert grade(leg, {"state": "bitti", "status": "FT", "ft": [2, 2]}) is None


def test_fixed_market_line_and_scoped_compound():
    result = {"state": "bitti", "status": "FT", "ht": [1, 0], "ft": [3, 1]}
    assert grade({"market": "2,5 Gol Alt/Üst", "sel": "Üst"}, result) is True
    assert grade({"name": "İY 1.5 Alt & 2Y 1.5 Üst"}, result) is True
    assert grade({"name": "MS 1 & Dep 1.5 Alt"}, result) is True


def test_live_compound_not_treated_as_a_single_total():
    assert early_decide({"name": "MS 1 & 1.5 Üst"},
                        {"state": "canlı", "score": [1, 1], "ht": [1, 0]}) is None


@pytest.mark.parametrize("title", ["Deplasman 1. Yarı 0,5 Gol Alt/Üst",
                                  "Deplasman 1.Y 0,5 Gol Alt/Üst",
                                  "Uzt 0,5 Gol Alt/Üst", "Uzatmalar 0,5 Gol Alt/Üst"])
def test_team_half_and_extra_time_not_mapped_to_regular_full_time(title):
    assert translate(626, 1, None, {626: {"title": title, "outcomes": {1: "0,5 Alt"}}}) is None


def test_nesine_conflicting_or_truncated_results(monkeypatch):
    monkeypatch.setattr("quantfoot.data.nesine.finished_score_pairs", lambda row: row["scores"])
    winner = {"C": 1, "scores": ((1, 0), (2, 0))}
    incomplete = {"C": 1, "scores": (None, None)}
    conflict = {"C": 1, "scores": ((0, 1), (0, 4))}
    assert parse_results({"d": [winner, incomplete]})[1]["completed"] is True
    assert parse_results({"d": [winner, conflict, winner]})[1]["completed"] is False
    assert parse_results({"d": 25}) == {}


def test_historical_live_and_aet_not_recorded_as_regulation_final(tmp_path):
    from ai_history_audit import load_references, canonical_selection, evaluate_selection

    d = tmp_path / "reports/ledger"
    d.mkdir(parents=True)
    base = dict(home="A", away="B", ft_h=2, ft_a=1, ht_h=1, ht_a=1)
    (d / "nov18_audit_results.json").write_text(json.dumps({"matches": [
        dict(base, event_id="1", status="2H", is_finished=False, is_live=True),
        dict(base, event_id="2", status="AET", is_finished=True, is_live=False),
        dict(base, event_id="3", status="FT", is_finished=True, is_live=False),
    ]}))
    refs = load_references(tmp_path)
    assert len(refs) == 1
    assert canonical_selection({"name": "Var", "pazar": "İlk Yarı Karşılıklı Gol"}) == "İY KG Var"
    assert evaluate_selection("Ev İY 1.5 Alt", {"ht": None, "ft": [3, 0]}) is None


def test_small_positive_gamma_kappa_is_finite_and_normalized():
    mat = negative_binomial_score_matrix(1.7, 0.9, shared_kappa=0.005)
    assert np.isfinite(mat).all() and np.isclose(mat.sum(), 1)
    summary = compute_halves_btts(1.7, 0.9, match_kappa=0.005)
    assert all(np.isfinite(x) for x in vars(summary).values())


def test_devig_rejects_nonfinite_and_handles_quotes_close_to_one():
    with pytest.raises(ValueError):
        devig([np.inf, 1.9])
    p = devig([1.0000001, 1.0000002]).probabilities
    assert p[0] > p[1] > 0 and np.isclose(p.sum(), 1)


def test_global_snapshot_checks_kickoff_and_research_veto():
    from datetime import datetime, timedelta, timezone
    from nesine_global import _snapshot_betting_ok

    now = datetime(2026, 12, 3, 12, tzinfo=timezone.utc)
    match = dict(status="fiyatlandı", kickoff_iso=(now + timedelta(seconds=1)).isoformat(),
                 reference_members=[dict(source="provider", at=now.isoformat())])
    assert _snapshot_betting_ok(match, now)
    assert not _snapshot_betting_ok(dict(match, kickoff_iso=now.isoformat()), now)
    assert not _snapshot_betting_ok(dict(match, kickoff_iso=None), now)
    assert not _snapshot_betting_ok(dict(match, research_block=True), now)


def test_af_does_not_confirm_a_partial_or_contradictory_lineup():
    from quantfoot.data.free_absences import af_lineup_records

    starters = [{"player": {"name": f"Player {i}", "pos": "G" if i == 0 else "D"}} for i in range(11)]
    def payload(xi):
        return {"response": [{"team": {"name": "Team A"}, "startXI": xi}]}

    assert not af_lineup_records(payload(starters[:1]))["Team A"]["lineup_confirmed"]
    assert not af_lineup_records(payload([starters[0]] * 11))["Team A"]["lineup_confirmed"]
    rec = af_lineup_records(payload(starters), {"Team A": {"injuries": [{"name": "Player 0", "state": "out"}]}})["Team A"]
    assert rec["lineup_confirmed"] and not rec["gk1_out"]


def test_calibration_reads_only_active_ai_and_only_settled_boolean(tmp_path, monkeypatch):
    import clv_analiz as clv
    d = tmp_path / "degerlendirme"
    d.mkdir()
    monkeypatch.setattr(clv, "ROOT", tmp_path)
    exact = {"pick": "MS 1", "p": .7, "won": False}
    (d / "2026-12-01.json").write_text(json.dumps({"matches": {
        "1": {"ft": [0, 1], "picks": {"dot": exact, "other": dict(exact, won=True)}},
        "2": {"ft": None, "picks": {"dot": exact}},
        "3": {"ft": [0, 1], "picks": {"dot": dict(exact, won="false")}}
    }, "ais": {"dot": {"rows": [dict(exact, code="1")]}}}))
    assert clv._load_shared_degerlendirme_rows("dot") == [{"name": "MS 1", "p": .7, "won": False}]


def test_return_report_reads_shared_ledger_without_assuming_missing_status(tmp_path):
    from getiri_raporu import ledger

    shared = tmp_path / "ledger"
    shared.mkdir()
    (shared / "placed_bets_2026_12_01.csv").write_text(
        "coupon_id,stake_tl,payout_tl,coupon_screen\n"
        "1,20,45,KAZANDI\n1,20,45,KAZANDI\n2,10,0,YATTI\n3,50,,\n")
    summary = ledger(tmp_path / "ai", shared)
    assert (summary.n, summary.settled_n, summary.won, summary.stake,
            summary.payout, summary.unknown_n) == (3, 2, 1, 30, 45, 1)


def test_lightgbm_dataset_preserves_row_class_init_scores():
    lgb = pytest.importorskip("lightgbm")
    probabilities = np.array([[.72, .18, .10], [.20, .30, .50], [.3, .4, .3]])
    ds = lgb.Dataset(np.arange(12).reshape(3, 4), label=[0, 1, 2], init_score=np.log(probabilities),
                     params={"min_data_in_leaf": 1, "min_data_in_bin": 1, "verbosity": -1}).construct()
    assert np.allclose(ds.get_field("init_score"), np.log(probabilities))


def test_builder_cannot_award_first_goal_to_both_sides_and_deduplicates():
    from quantfoot.markets.bet_builder import price_bet_builder
    j = np.zeros((3,) * 4)
    j[1, 1, 0, 0] = 1
    first = price_bet_builder(["İlk Gol Ev"], j).probability
    assert first == pytest.approx(.5)
    assert price_bet_builder(["İlk Gol Ev", "İlk Gol Ev"], j).probability == first
    assert price_bet_builder(["İlk Gol Ev", "İlk Gol Dep"], j).probability == 0


def test_invalid_multinomial_shares_are_not_priced():
    from quantfoot.markets.bet_builder import _multinomial_condition
    with pytest.raises(ValueError):
        _multinomial_condition(5, [(.8, 1), (.8, 1)])
