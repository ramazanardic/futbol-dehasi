"""Regression tests for the audit items still open after v33 (Y05, Y07, K14)."""

import math

import pytest

from quantfoot.coupons.coupon_rules import build_rules_coupon
from quantfoot.markets.bet_builder import price_bet_builder
from quantfoot.markets.omni_markets import compute_omni_markets
from quantfoot.markets.player_markets import PlayerProfile, price_player_markets
from quantfoot.strategy.coupon_builder import select_best_valid_bet
from quantfoot import settings as S


def test_y05_rules_coupon_never_reaches_20_total_odds():
    legs = [{"code": i, "match": f"Ev{i} - Dep{i}", "name": "İY 0.5 Üst", "odds": 1.78, "p": 0.80}
            for i in range(6)]
    coupon = build_rules_coupon(legs, prefer_n=6, max_legs=6)
    assert coupon.legs, "kupon boş olmamalı"
    assert coupon.total_odds < S.BANKO_MAX_TOTAL_ODDS
    assert len(coupon.legs) == 5  # 1.78^6 ≈ 31.8; 6. bacak sınırı aşar


@pytest.mark.parametrize("mu", [(1.5, 1.1), (0.7, 0.6), (2.8, 0.4)])
def test_y07_zero_pas_fallback_never_reopens_removed_markets(mu):
    bundle = compute_omni_markets(*mu, league="e0")
    recs = select_best_valid_bet("m1", "H", "A", "e0", "", bundle, min_prob=0.999)
    for r in recs:
        assert not r.selection.startswith("ÇŞ"), r.selection
        assert r.selection != "İY 1.5 Alt"
        if r.stepped_down_from == "Zorunlu Güvenli Kademe (0 PAS Modu)":
            assert r.selection not in set(r.blocked_traps or [])


def test_k14_goal_or_assist_is_impossible_with_0_0():
    j = compute_omni_markets(1.6, 1.1, league="e0").joint
    pl = {"Kane": PlayerProfile("Kane", "Ev", goal_share=0.4, assist_share=0.2, minutes=90)}
    q = price_bet_builder(["Skor 0-0", "Kane: Gol veya Asist"], j, players=pl)
    assert q.probability == pytest.approx(0.0, abs=1e-12)
    single = price_bet_builder(["Kane: Gol veya Asist"], j, players=pl).probability
    book = price_player_markets(j, list(pl.values()))["Kane"]["Gol veya Asist"]
    assert single == pytest.approx(book, rel=1e-6)


def test_k14_timed_scorer_respects_minutes_on_pitch():
    j = compute_omni_markets(1.6, 1.1, league="e0").joint
    sub = PlayerProfile("Yedek", "Ev", goal_share=0.3, minutes=15, starter=False)
    single = price_player_markets(j, [sub])["Yedek"]["İlk Golü Atar"]
    combo = price_bet_builder(["Yedek: İlk Golü Atar"], j, players={"Yedek": sub}).probability
    assert combo == pytest.approx(single, rel=0.05)  # eskiden ~14× şişiyordu
    assert math.isfinite(combo)


def test_ai_tahmin_runs_without_pythonpath():
    import os
    import subprocess
    import sys
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    env["QUANTFOOT_AI"] = "claudetahmin"
    res = subprocess.run([sys.executable, str(root / "scripts" / "ai_tahmin.py"), "--help"],
                         cwd=str(root.parent), env=env, capture_output=True, timeout=60)
    assert res.returncode == 0, res.stderr.decode(errors="replace")[-400:]


def test_update_table_tolerates_family_only_rows(tmp_path, monkeypatch):
    import csv
    import datetime as dt
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    monkeypatch.setenv("QUANTFOOT_AI", "claudetahmin")
    import derin_tahmin as dtah

    day = "2099-01-01"
    monkeypatch.setattr(dtah, "AREA", tmp_path)
    (tmp_path / day).mkdir()
    ko = dt.datetime(2099, 1, 1, 20, 0, tzinfo=dtah.TSI)
    with (tmp_path / day / "mac_tahminleri.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["nesine_kodu", "kickoff_iso", "secim_adi", "not"])
        w.writeheader()
        w.writerow({"nesine_kodu": "7", "kickoff_iso": ko.isoformat(), "secim_adi": "", "not": ""})
    family_only = {"code": "7", "kickoff": ko.strftime("%Y-%m-%d %H:%M"), "kickoff_iso": ko.isoformat(),
                   "match": "A - B", "league": "X", "families": []}
    dtah.update_table(day, [family_only])  # eskiden KeyError: 'pick'


def test_top_score_uses_saved_grid_in_a_separate_process(monkeypatch):
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    monkeypatch.setenv("QUANTFOOT_AI", "claudetahmin")
    import ai_tahmin
    import nesine_global as ng

    monkeypatch.setattr(ng, "PRICED", {})
    joint = compute_omni_markets(1.4, 0.9, league="e0").joint
    m = {"code": 1, "mu_home": 1.4, "mu_away": 0.9, "selections": [],
         "score_dist": ng.score_distributions(joint)}
    top = ai_tahmin._top_score(1, m)  # eskiden PRICED boşken hep "" dönüyordu
    assert top and "-" in top.split(" ")[0]
    assert ai_tahmin._top_score(2, {"code": 2}) == ""
