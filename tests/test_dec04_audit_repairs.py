"""Regression checks for eight audit findings; no live requests or archive writes."""
from argparse import Namespace
import copy
import datetime as dt
from itertools import product
from pathlib import Path
from unittest.mock import Mock

import numpy as np
import pandas as pd
import pytest

import sonuc_defteri as ledger
from quantfoot.data import nesine
from quantfoot.evaluation import backtest as bt, settlement as s
from quantfoot.evaluation.espn_score_cache import espn_cache_needs_refresh, refresh_cached_espn_score
from quantfoot.evaluation.leg_grading import early_decide, fetch_result, grade_outcome

KO = "2026-12-04T12:00:00+00:00"
LEG = {"code": 1, "match": "A - B", "kickoff_iso": KO, "name": "MS 1", "odds": 1.4}
MARKET = "1. Yarı / 2. Yarı Karşılıklı Gol"
RESULT = {"state": "bitti", "result_source": "Nesine", "status": "MS", "ft90": [0, 1], "ht": [0, 0],
          "home": "A", "away": "B", "kickoff_iso": KO}


@pytest.mark.parametrize("raw, canonical", [
    ("Evet/Evet", "İki Yarıda KG Var"), ("Evet/Hayır", "İY KG Var & 2Y KG Yok"),
    ("Hayır/Evet", "İY KG Yok & 2Y KG Var"), ("Hayır/Hayır", "İY KG Yok & 2Y KG Yok"),
])
def test_split_btts_exhaustive_and_missing_half(raw, canonical):
    for h, a, h2, a2 in product(range(4), repeat=4):
        ht, ft = [h, a], [h + h2, a + a2]
        observed = {**RESULT, "ht": ht, "ft90": ft}
        expect = (bool(h and a), bool(h2 and a2)) == tuple(x == "Evet" for x in raw.split("/"))
        verdict = s.BetResult.WIN if expect else s.BetResult.LOSS
        for label in (canonical, ""):
            leg = {"market": MARKET, "sel": raw, "name": label}
            assert grade_outcome(leg, observed) is verdict
            assert grade_outcome(leg, {**observed, "ht": None}) is None


def test_split_market_conflict_and_live_do_not_fall_back_to_first_half():
    leg = {"market": MARKET, "sel": "Evet/Evet", "name": "İY KG Var"}
    assert grade_outcome(leg, {**RESULT, "ht": [1, 1], "ft90": [1, 1]}) is None
    leg["name"] = "İki Yarıda KG Var"
    live = {"state": "canlı", "score": [1, 1], "ht": [1, 1], "minute": 60}
    assert early_decide(leg, live) is None
    assert early_decide(leg, {**live, "score": [2, 2]}) is True


def _provider_fixture():
    return {"id": 41, "home": "A", "away": "B", "home_id": 11, "away_id": 22, "utc": KO,
            "finished": True, "ongoing": False, "hg": 0, "ag": 1}


def _detail():
    return {"general": {"matchId": 41, "matchTimeUTCDate": KO,
                        "homeTeam": {"id": 11, "name": "A"}, "awayTeam": {"id": 22, "name": "B"}},
            "header": {"status": {"finished": True, "reason": {"short": "FT"}}},
            "content": {"matchFacts": {"events": {"events": [
                {"type": "Half", "halfStrShort": "HT", "homeScore": 0, "awayScore": 0},
                {"type": "Half", "halfStrShort": "FT", "homeScore": 0, "awayScore": 1},
            ]}}}}


@pytest.mark.parametrize("field,value", [
    ("matchId", 99), ("homeTeam", {"id": 90, "name": "A"}),
    ("awayTeam", {"id": 22, "name": "Other"}), ("matchTimeUTCDate", "2026-12-04T12:30:00Z"),
])
def test_fotmob_rejects_wrong_details_and_bypasses_stale_cache(field, value):
    wrong = _detail()
    wrong["general"][field] = value
    wrong["content"]["matchFacts"]["events"]["events"][-1]["homeScore"] = 5
    provider = Mock()
    provider.details.return_value = wrong
    result = fetch_result(LEG, provider, [_provider_fixture()])
    assert result["state"] == "eşleşmedi" and result.get("ft90") is None
    assert ledger.merge_tracking_result(result, None).get("state") != "bitti"
    provider.details.reset_mock()
    provider.details.side_effect = [wrong, _detail()]
    assert fetch_result(LEG, provider, [_provider_fixture()])["ft90"] == [0, 1]
    assert provider.details.call_args.kwargs["ttl_s"] == 0


def test_first_final_needs_fixture_evidence_even_with_matching_coupon_code():
    leg = dict(LEG)
    ticket = {"id": "match", "legs": [leg]}
    no_identity = {k: v for k, v in RESULT.items() if k not in {"home", "away", "kickoff_iso"}}
    assert ledger.grade_coupons([ticket], {1: no_identity}) == []
    assert ledger.grade_coupons([ticket], {1: {**RESULT, "away": "Wrong"}}) == []
    assert ledger.grade_coupons([ticket], {1: RESULT})[0]["settlement"] == "loss"


def test_legacy_wrong_grade_recomputed_on_identical_confirmed_score_and_audited(tmp_path):
    leg = {**LEG, "state": "bitti", "won": True, "settlement": "win", "ft": [0, 1], "ht": [0, 0]}
    old = {"coupon_id": "archive", "code": 1, "name": "MS 1", "won": 1, "settlement": "win",
           "ft": "[0, 1]", "ht": "[0, 0]"}
    assert ledger.append_ledger(tmp_path, [old]) == 1
    ticket = {"id": "archive", "legs": [leg], "stake": 100, "odds": 1.4, "payout_tl": 0}
    rows = ledger.grade_coupons([ticket], {1: RESULT})
    assert rows[0]["replaces_grade"] == ((0, 1), (0, 0), "win")
    assert rows[0]["settlement"] == "loss" and ticket["payout_tl"] == 0
    assert ledger.append_ledger(tmp_path, rows) == 1
    assert ledger.append_ledger(tmp_path, rows) == 0
    assert ledger.grade_coupons([ticket], {1: RESULT}) == []


def test_historical_preview_reports_difference_without_writing(monkeypatch, tmp_path, capsys):
    old = {**LEG, "state": "bitti", "won": True, "settlement": "win", "ft": [0, 1], "ht": [0, 0]}
    old["kickoff_iso"] = "2025-12-04T12:00:00Z"
    ticket = {"id": "historical", "legs": [old]}
    frozen = copy.deepcopy(ticket)
    monkeypatch.setattr(ledger.KM, "load_placed", lambda _area: [ticket])
    monkeypatch.setattr(nesine, "fetch_results", lambda _: {
        1: {**RESULT, "completed": True, "kickoff_iso": old["kickoff_iso"]},
    })
    ledger.cmd_notla(Namespace(yeniden_kontrol=True, eslesme=None), tmp_path)
    assert '"settlement": "loss"' in capsys.readouterr().out
    assert ticket == frozen and list(tmp_path.iterdir()) == []


@pytest.mark.parametrize("marker", ["unverified_zero", "ht_conflict"])
def test_new_pending_espn_half_can_refresh_with_matching_regulation(marker):
    initial = {"completed": True, "status": "FT", "ft90": [2, 1], "ht": None, "ht_evidence": marker}
    cached = refresh_cached_espn_score(None, initial)
    assert espn_cache_needs_refresh(cached)
    timeline = {**initial, "ht": [1, 0], "ht_evidence": "timeline"}
    assert refresh_cached_espn_score(cached, timeline) == timeline
    assert not espn_cache_needs_refresh(timeline)


def _response(data):
    reply = Mock(status_code=200)
    if isinstance(data, Exception):
        reply.json.side_effect = data
    else:
        reply.json.return_value = data
    return reply


def _espn_payload(status="STATUS_FULL_TIME"):
    return {"header": {"id": "123", "competitions": [
        {"id": "123", "status": {"type": {"name": status, "completed": True}}, "competitors": [
            {"homeAway": "home", "score": "2", "linescores": [{"value": 1}, {"value": 1}]},
            {"homeAway": "away", "score": "1", "linescores": [{"value": 0}, {"value": 1}]},
        ]}
    ]}}


@pytest.mark.parametrize("first", ["empty", "json", "timeout", "http"])
def test_espn_fallback_uses_all_for_transient_failures(monkeypatch, first):
    request = Mock(side_effect=[{"empty": _response({}), "json": _response(ValueError("invalid JSON")),
                                 "timeout": s.requests.Timeout(), "http": Mock(status_code=404)}[first],
                                _response(_espn_payload())])
    monkeypatch.setattr(s.requests, "get", request)
    assert s.fetch_espn_result("123", "eng.1")["ft90"] == [2, 1]
    assert request.call_count == 2 and "/all/" in request.call_args.args[0]


def test_espn_fallback_does_not_override_an_explicit_postponement(monkeypatch):
    request = Mock(side_effect=[_response(_espn_payload("STATUS_POSTPONED")), _response(_espn_payload())])
    monkeypatch.setattr(s.requests, "get", request)
    assert not s.fetch_espn_result("123", "eng.1")["completed"]
    assert request.call_count == 1


def test_unknown_half_does_not_impute_a_2_goal_lead_or_dilute_real_halves():
    rating = bt._VerifiedHalftimeRatings()
    pre = pd.Timestamp("2026-10-01")
    rating.apply_final("A", "B", 4, 0, 2.0, 0.8, 5.0, 2.0, 12.0, 7.0, pre, ht_gd=2.0)
    rating.apply_final("A", "B", 4, 0, 2.0, 0.8, 5.0, 2.0, 12.0, 7.0,
                       pre + pd.Timedelta(days=1), ht_gd=None)
    assert rating.hist["A"][-1]["gs_xg"] == pytest.approx(1.2)
    assert rating.team_rolling("A")["ht_gd"] == 2.0
    assert rating.team_rolling("B")["ht_gd"] == -2.0


def test_walk_forward_blocks_same_day_and_keeps_next_day_signal(monkeypatch):
    root = Path(__file__).resolve().parents[1]
    raw = bt.load_matches(data_dir=root / "data", leagues=["E0"], min_date="2016-07-01", require_odds=True)
    df = raw.head(295).copy()
    anchor = pd.Timestamp("2019-01-09")
    home, away = raw.iloc[0][["HomeTeam", "AwayTeam"]]
    a, b, c = (raw.iloc[i].copy() for i in range(300, 303))
    a["MatchDate"] = b["MatchDate"] = anchor
    c["MatchDate"] = anchor + pd.Timedelta(days=1)
    a["MatchTime"], b["MatchTime"], c["MatchTime"] = None, "19:15", "19:15"
    a["HomeTeam"], a["AwayTeam"] = "Synthetic-A", "Synthetic-B"
    for row in (b, c):
        row["HomeTeam"], row["AwayTeam"] = home, away
    df = pd.concat([df, pd.DataFrame([a, b, c])], ignore_index=True)
    output = []

    class StopAfterCapturing(Exception):
        pass

    class DummyDC:
        def __init__(self, *a, **kw): pass
        def fit(self, *a, **kw): return self
        def score_matrix(self, *a, **kw): return np.ones((8, 8)) / 64
        def predict_1x2(self, *a, **kw): return [1 / 3] * 3

    class SpyEnsemble:
        def fit(self, cal): return self
        def predict_components(self, data):
            output.append(data.loc[data.MatchDate >= anchor, "lg_avg_goals"].tolist())
            raise StopAfterCapturing()

    monkeypatch.setattr(bt, "TimeDecayedDixonColes", DummyDC)
    monkeypatch.setattr(bt, "FundamentalEnsemble", SpyEnsemble)
    monkeypatch.setattr(bt, "_fit_causal_xg_proxies", lambda x, *_: (np.ones(len(x)), np.ones(len(x))))
    for adjustment in (0, 5):
        sample = df.copy()
        sample.loc[len(df) - 3, "FTHome"] += adjustment
        monkeypatch.setattr(bt, "load_matches", lambda **_: sample)
        with pytest.raises(StopAfterCapturing):
            bt.run_walk_forward_backtest(leagues=["E0"], start_date="2016-07-01", cal_start="2017-01-01",
                                         test_start="2018-01-01", expanding_refit=False)
    assert output[0][0] == output[1][0]
    assert output[0][1] < output[1][1]
