"""Regression checks for auditable coupon and analysis decisions."""
import csv
import datetime as dt
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import ai_history_audit as audit
import nesine_kupon as nk
import tekli_liste as tl
from quantfoot.evaluation import yuksek_oran_backtest as bt


def leg(code, p, odds, *, name="MS 1", mbs=1, low=None):
    return {"code": code, "match": f"Ev{code} - Dep{code}", "name": name,
            "p": p, "p_low": p if low is None else low, "odds": odds, "mbs": mbs,
            "kickoff": "2026-12-02 21:00"}


def test_optimizer_does_not_drop_feasible_near_threshold_alternative():
    pools = [[leg(1, .8, 1.5), leg(1, .79, 1.5005, name="2.5 Üst")], [leg(2, .75, 1.5)]]
    c = nk.best_coupon(pools, 2.2505, max_legs=2, min_legs=2)
    assert c and [x["odds"] for x in c["legs"]] == [1.5005, 1.5]


def test_optimizer_ranks_calibrated_probability_and_enforces_total_maximum():
    pools = [[leg(1, .86, 2, low=.70), leg(1, .80, 2.1, low=.79, name="2.5 Üst")],
             [leg(2, .8, 1.5)]]
    c = nk.best_coupon(pools, 3, max_legs=2, min_legs=2, max_total_odds=3.2)
    assert c["probability"] == pytest.approx(.86*.8)


def test_single_list_preserves_existing_inclusive_minimum():
    pools = [[leg(1, .84, 1.50), leg(1, .95, 1.49, name="2.5 Üst")],
             [leg(2, .79, 1.60, name="MS 2")]]
    assert [(x["code"], x["odds"]) for x in tl.build_list(pools, 1.50, 10)] == [(1, 1.50), (2, 1.60)]


@pytest.mark.parametrize("stamp", [None, "bozuk", "2026-12-02T18:01:00+00:00", "2026-12-02T18:00:00"])
def test_live_candidates_reject_unverifiable_reference(stamp):
    now = dt.datetime.fromisoformat("2026-12-02T18:00:00+00:00")
    s = {"market":"MS","selection":"1","name":"MS 1","odds":1.5,"fair_prob":.72,"ev":.08,"mbs":1,"direct":True}
    m = {"status":"fiyatlandı","reference":"Smarkets (borsa)","kickoff_iso":"2026-12-02T22:00:00+03:00",
         "kickoff":"2026-12-02 22:00","code":1,"league":"L","home":"A","away":"B","selections":[s],
         "ref_fetched_utc":stamp}
    assert nk.candidates([m], now, 1.2, .6, False, mode="tekli") == []


def test_cashflow_requires_final_status_and_consistent_stake(tmp_path):
    path = tmp_path / "reports/ledger/placed_bets_test.csv"
    path.parent.mkdir(parents=True)
    fields=["coupon_id","stake_tl","payout_tl","n_legs","selection","coupon_screen"]
    with path.open("w", newline="", encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(fields)
        w.writerows([["u",100,0,1,"MS 1",""],["c",10,40,2,"MS 1","Kazandı"],
                     ["c",20,40,2,"MS 2","Kazandı"],["s",30,0,1,"MS 1","Yattı"]])
    r=audit.audit_placed_ledger(tmp_path)[path.name]
    assert (r["fully_specified_with_payout"],r["known_net_tl"]) == (1,-30.0)


def test_historical_prior_cannot_see_later_results(tmp_path, monkeypatch):
    d=tmp_path/"data/gfi"; d.mkdir(parents=True)
    (d/"lig_yari_dakika_gfi.csv").write_text("lig,son,iy_payi\nen.1,2025-05-25,0.4539\n_genel,2025-06-01,0.4493\n")
    monkeypatch.setattr(bt,"ROOT",tmp_path)
    assert bt.gfi_share_prior(as_of="2024-07-01") == {}
    assert bt.gfi_share_prior(as_of="2025-05-26") == {"E0": .4539}
    assert bt.gfi_share_prior(as_of="2025-06-02") == {"E0": .4539, "_genel": .4493}


def test_specialist_scan_separates_each_htft_and_unavailable_prices():
    from yuksek_oran_pazarlar import rank_specials
    base = {"status": "fiyatlandı", "kickoff_iso": "2026-12-02T21:00:00+00:00",
            "ref_fetched_utc": "2026-12-02T17:55:00+00:00", "home": "Ev", "away": "Dep",
            "league": "Test", "kickoff": "2026-12-02 24:00"}
    def selection(n, k, p):
        return {"name": n, "key": k, "fair_prob": p, "odds": 12, "direct": True}
    matches = [
        {**base, "code": 1, "selections": [selection("İY/MS 1/2","a",.04), selection("İY/MS 2/1","b",.03)]},
        {**base, "code": 2, "selections": [selection("İY/MS 1/2","a",.07), selection("Skor 1-0","c",.22)]},
    ]
    now = dt.datetime.fromisoformat("2026-12-02T18:00:00+00:00")
    r = rank_specials(matches, {1: {"a":14,"b":18}}, now)
    assert r["İY/MS 1/2"]["priced"][0]["code"] == 1
    assert r["İY/MS 1/2"]["watch"][0]["code"] == 2
    assert r["İY/MS 1/2"]["watch"][0]["odds"] is None
    assert r["İY/MS 2/1"]["priced"][0]["odds"] == 18
    assert r["Skor"]["watch"][0]["name"] == "Skor 1-0"


def test_optimizer_matches_exhaustive_search_for_small_realistic_pools():
    import itertools
    import math
    import random
    rng = random.Random(20261202)
    for _ in range(12):
        pools = [[leg(i, rng.uniform(.60,.90), round(rng.uniform(1.20,2.5), 2),
                      mbs=rng.choice((1,1,2,3)), name=f"MS {j+1}")
                  for j in range(2)] for i in range(5)]
        all_sets = (tuple(x for x in c if x) for c in itertools.product(*[[None,*q] for q in pools]))
        ok = [c for c in all_sets if 2 <= len(c) <= 4 and max(x["mbs"] for x in c) <= len(c)
              and 4.2 <= math.prod(x["odds"] for x in c) < 8.0]
        result = nk.best_coupon(pools, 4.2, 4, 2, max_total_odds=8)
        expected = max((math.prod(x["p"] for x in c) for c in ok), default=None)
        assert (result is None) == (expected is None)
        if result:
            assert result["probability"] == pytest.approx(expected)


def test_live_double_read_does_not_fallback_when_second_read_fails(monkeypatch):
    from types import SimpleNamespace
    p = SimpleNamespace(code=1, home="A", away="B", kickoff=dt.datetime(2026, 11, 30, 17, tzinfo=dt.timezone.utc),
                        selections=[SimpleNamespace(odds=1.50)])
    snapshots = iter(([p], []))
    monkeypatch.setattr(nk, "fetch_bulletin", lambda: next(snapshots))
    monkeypatch.setattr(nk, "parse_bulletin", lambda x: x)
    monkeypatch.setattr(nk, "selection_key", lambda x: "side")
    assert nk.read_bulletin_odds(gap_s=0) == ({}, {})
