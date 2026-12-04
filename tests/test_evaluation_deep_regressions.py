import importlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from quantfoot.evaluation.kabul_kapisi import decide, MIN_N
from quantfoot.evaluation.kupon_simulasyon import simulate_coupons
from quantfoot.evaluation.yuksek_oran_backtest import outcomes

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))


def _script(monkeypatch, name):
    monkeypatch.setenv("QUANTFOOT_AI", "chatgbttahmin")
    return importlib.import_module(name)


def test_live_result_is_provisional_and_official_result_grades(monkeypatch):
    sd = _script(monkeypatch, "sonuc_defteri")
    leg = {"code": 1, "name": "2.5 Üst", "match": "A - B", "ko": "2026-12-02T20:00:00+03:00"}
    ticket = {"id": "1", "legs": [leg]}
    assert not sd.grade_coupons([ticket], {1: {"state": "canlı", "score": [2, 1]}})
    assert leg.get("won") is None and leg["provisional_won"] is True
    rows = sd.grade_coupons([ticket], {1: {"state": "bitti", "status": "MS", "ht": [1, 0], "ft90": [1, 1],
                                              "home": "A", "away": "B", "kickoff_iso": "2026-12-02T20:00:00+03:00"}})
    assert rows[0]["won"] == 0 and ticket["status"] == "kaybetti"


def test_ledger_excludes_pending_and_unknown_payment(monkeypatch, tmp_path):
    m = _script(monkeypatch, "getiri_raporu")
    p = tmp_path / "defter"
    p.mkdir()
    (p / "placed_bets_test.csv").write_text(
        "coupon_id,stake_tl,coupon_screen,payout_tl\n1,100,bekliyor,\n2,100,KAZANDI,160\n3,200,kazandı,\n", encoding="utf-8")
    x = m.ledger(tmp_path)
    assert (x.settled_n, x.won, x.stake, x.payout, x.open_stake, x.unknown_stake) == (1, 1, 100, 160, 100, 200)


def test_gate_refuses_unidentified_or_repeated_fixtures():
    n = MIN_N
    ps = [np.full(n, .5), np.full(n, .8), np.ones(n)]
    assert not decide(*ps, n_boot=20).promote
    assert not decide(*ps, fixtures=["same"] * n, n_boot=20).promote


def test_daily_audit_excludes_explicit_late_prediction(monkeypatch, tmp_path):
    gd = _script(monkeypatch, "gun_degerlendirme")
    monkeypatch.setattr(gd, "TAHMIN", tmp_path)
    day = "2026-12-02"
    p = tmp_path / "test-ai" / day
    p.mkdir(parents=True)
    (p / "mac_tahminleri.csv").write_text(
        "nesine_kodu,ana_secim,secim_adi,tarih,mac,saat,tahmin_zamani,olasilik,nesine_oran,olasilik_1,olasilik_X,olasilik_2\n"
        "1,1,MS 1,2026-12-02,A - B,20:00,2026-12-02T22:00:00+03:00,0.9,1.25,0.9,0.08,0.02\n",
        encoding="utf-8",
    )
    a = gd.evaluate(day, {1: {"completed": True, "ht": [0, 0], "ft90": [2, 0]}})["ais"]["test-ai"]
    assert (a["main_picks"], a["n_1x2"]) == (0, 0)
    assert a["data_quality"]["post_kickoff_predictions"] == 1


def test_sim_excludes_missing_label_and_dedupes_fixture():
    df = pd.DataFrame({"MatchDate": [1, 1, 1], "HomeTeam": ["A", "A", "C"], "AwayTeam": ["B", "B", "D"],
                       "p": [.8, .8, .8], "hit": [1, 1, np.nan]})
    assert simulate_coupons(df, "p", "hit", lambda p: 1.5, 2, .7) is None


def test_high_odds_outcome_requires_away_half():
    df = pd.DataFrame({"FTHome": [1], "FTAway": [1], "HTHome": [1], "HTAway": [np.nan],
                       "HomeCorners": [3], "AwayCorners": [4]})
    assert not outcomes(df)["ht_ok"][0]


def test_old_live_row_is_ignored_then_replaced_only_by_final(monkeypatch, tmp_path):
    sd = _script(monkeypatch, "sonuc_defteri")
    p = sd.ledger_path(tmp_path)
    p.parent.mkdir()
    p.write_text("coupon_id,code,name,won,ft\n1,1,2.5 Üst,1,null\n", encoding="utf-8")
    leg = {"code": 1, "name": "2.5 Üst", "match": "A - B", "ko": "2026-12-02T20:00:00+03:00", "won": True, "state": "canlı", "ft": None}
    ticket = {"id": "1", "legs": [leg]}
    assert not sd.read_ledger(tmp_path)
    assert not sd.grade_coupons([ticket], {})
    assert ticket["status"] == "açık" and leg["provisional_won"] is True
    rows = sd.grade_coupons([ticket], {1: {"state": "bitti", "status": "MS", "ht": [1, 0], "ft90": [1, 1],
                                              "home": "A", "away": "B", "kickoff_iso": "2026-12-02T20:00:00+03:00"}})
    assert sd.append_ledger(tmp_path, rows) == 1
    assert sd.append_ledger(tmp_path, rows) == 0
    assert len(p.read_text(encoding="utf-8").splitlines()) == 2
    assert sd.read_ledger(tmp_path)[0]["won"] == "0"


def test_fixture_bootstrap_is_invariant_to_identical_row_repeats():
    from quantfoot.evaluation.kabul_kapisi import paired_diff_ci

    orig = paired_diff_ci([.4, .6, .45], [.6, .55, .4], [1, 0, 0],
                          fixtures=["a", "b", "c"], n_boot=30)
    rep = paired_diff_ci([.4, .6, .45, .4, .4], [.6, .55, .4, .6, .6], [1, 0, 0, 1, 1],
                         fixtures=["a", "b", "c", "a", "a"], n_boot=30)
    assert orig == rep
