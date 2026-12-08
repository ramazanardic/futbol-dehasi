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


def test_sim_excludes_missing_label_and_dedupes_fixture():
    df = pd.DataFrame({"MatchDate": [1, 1, 1], "HomeTeam": ["A", "A", "C"], "AwayTeam": ["B", "B", "D"],
                       "p": [.8, .8, .8], "hit": [1, 1, np.nan]})
    assert simulate_coupons(df, "p", "hit", lambda p: 1.5, 2, .7) is None


def test_high_odds_outcome_requires_away_half():
    df = pd.DataFrame({"FTHome": [1], "FTAway": [1], "HTHome": [1], "HTAway": [np.nan],
                       "HomeCorners": [3], "AwayCorners": [4]})
    assert not outcomes(df)["ht_ok"][0]


def test_fixture_bootstrap_is_invariant_to_identical_row_repeats():
    from quantfoot.evaluation.kabul_kapisi import paired_diff_ci

    orig = paired_diff_ci([.4, .6, .45], [.6, .55, .4], [1, 0, 0],
                          fixtures=["a", "b", "c"], n_boot=30)
    rep = paired_diff_ci([.4, .6, .45, .4, .4], [.6, .55, .4, .6, .6], [1, 0, 0, 1, 1],
                         fixtures=["a", "b", "c", "a", "a"], n_boot=30)
    assert orig == rep
