"""End-to-end checks for the second audit; no bets, networks or real tickets."""
import csv
import datetime as dt
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

import gunluk_tahmin as daily
import kupon_dosyalari as files
import kupon_kontrol as watcher
import nesine_kupon as builder
import nesine_takip as tracker
import test_current_coupon_publication as pub
import test_forecast_evidence as fc
from quantfoot.data.nesine import parse_results
from quantfoot.evaluation import backtest as bt, clv_ledger as clv, settlement as s

DAY = "2026-12-04"
KO = DAY + "T17:00:00+00:00"
FIXTURE = {"home": "A", "away": "B", "kickoff_iso": KO}
FINAL = {**FIXTURE, "completed": True, "status": "MS", "ht": [0, 0], "ft90": [0, 1]}


def test_final_csv_lock_blocks_active_publication(tmp_path, monkeypatch):
    ai = pub.AI
    area = tmp_path / "tahminler" / ai
    now = dt.datetime.now(builder.TSI)
    date = now.date().isoformat()
    day = area / date
    matches = [pub._match(i, now.replace(second=0, microsecond=0) + dt.timedelta(hours=2)) for i in range(1, 4)]
    monkeypatch.setenv("QUANTFOOT_AI", ai)
    monkeypatch.setenv(files.STAGE_ENV, pub.TOKEN)
    monkeypatch.setattr(daily, "ROOT", tmp_path)
    monkeypatch.setattr(watcher, "AREA", area)
    monkeypatch.setattr(builder, "AI_AREA", area)
    monkeypatch.setattr(builder, "analyze_day", lambda *a, **k: (matches, {}, []))
    monkeypatch.setattr(builder, "read_bulletin_odds", lambda: (pub._book(matches), {}))
    old = files.publish_coupon_files(day, 1.6, "karma", now - dt.timedelta(minutes=30),
                                    {"mode": "banko", "coupons": []}, "prior")
    draft = builder.main(["--tarih", date, "--hedef", "1.60", "--adet", "1", "--no-pull"], review=lambda *_: True)
    assert draft.parent == files.staging_area(day, pub.TOKEN)
    (day / "mac_tahminleri.csv").write_text("wrong_header\n1\n", encoding="utf-8")
    # Isolate the ordering bug: the existing publication suite tests live-quote vetoes.
    monkeypatch.setattr(daily, "audit_coupons", lambda *a, **k: {"ok": True, "coupons": []})
    with pytest.raises(ValueError, match="Yayın öncesi son doğrulama"):
        daily.run_audit(date, ai, live=True, stage_token=pub.TOKEN)
    assert watcher.active_coupons(date) == {old.stem}
    assert draft.exists() and not (day / "kuponlar.csv").exists()


def _daily_store(tmp_path, monkeypatch):
    folder = tmp_path / DAY
    folder.mkdir()
    (folder / tracker.PREDICTIONS_FILE).write_text(json.dumps({
        "7": {**FIXTURE, "espn_event": "31", "s": {"MS 1": [.7, 1.4, 1], "İY Skor 0-0": [.4, 2, 1]}},
    }))
    monkeypatch.setattr(tracker, "DAILY", tmp_path)
    monkeypatch.setattr(tracker, "enrich_results_stats", lambda *a, **k: 0)
    return folder


def test_tracking_rejects_wrong_fixture_and_revises_corrected_final(tmp_path, monkeypatch):
    folder = _daily_store(tmp_path, monkeypatch)
    monkeypatch.setattr(tracker, "fetch_espn_result", lambda *a: {})
    responses = iter([{7: {**FINAL, "away": "Another fixture", "ft90": [2, 0]}},
                      {7: {**FINAL, "ft90": [2, 0]}}, {7: FINAL}])
    monkeypatch.setattr(tracker, "fetch_nesine_results", lambda *a: next(responses))
    assert tracker.settle_day(DAY)["7"]["completed"] is False
    assert tracker.settle_day(DAY)["7"]["won"]["MS 1"] is True
    refreshed = tracker.settle_day(DAY)["7"]
    assert refreshed["won"]["MS 1"] is False and refreshed["score_revisions"][0]["ft90"] == [2, 0]
    assert (folder / tracker.RESULTS_FILE).exists()


def test_espn_partial_final_settles_full_time_without_inventing_half(tmp_path, monkeypatch):
    _daily_store(tmp_path, monkeypatch)
    monkeypatch.setattr(tracker, "fetch_nesine_results", lambda *a: {})
    initial = {**FINAL, "status": "FT", "ht": None, "ht_evidence": "unverified_zero", "ft90": [2, 1]}
    evidence = iter([initial, {**initial, "ht": [0, 0], "ht_evidence": "timeline"}])
    monkeypatch.setattr(tracker, "fetch_espn_result", lambda *a: next(evidence))
    first = tracker.settle_day(DAY)["7"]
    assert first["completed"] and first["ht"] is None and first["won"] == {"MS 1": True}
    latest = tracker.settle_day(DAY)["7"]
    assert latest["won"] == {"MS 1": True, "İY Skor 0-0": True}


def test_nesine_full_time_without_halftime_is_independently_preserved(tmp_path, monkeypatch):
    _daily_store(tmp_path, monkeypatch)
    data = parse_results({"d": [{"C": 7, "HT": "A", "AT": "B", "MD": KO, "ST": "MS",
                                 "ES": [{"T": 3, "H": 2, "A": 1}]}]})
    monkeypatch.setattr(tracker, "fetch_nesine_results", lambda *a: data)
    monkeypatch.setattr(tracker, "fetch_espn_result", lambda *a: {})
    first = tracker.settle_day(DAY)["7"]
    assert first["ft90"] == [2, 1] and first["ht"] is None and first["won"] == {"MS 1": True}


@pytest.mark.parametrize("wrong_team", [True, False])
def test_receipt_conflict_never_creates_theoretical_payout(tmp_path, monkeypatch, wrong_team):
    cache = tmp_path / "nesine.json"
    cache.write_text(json.dumps({"7": {**FINAL, "home": "Wrong team" if wrong_team else "A", "ft90": [2, 0]}}))
    receipt = tmp_path / "placed_bets_2026_12_04.csv"
    fields = ("coupon_id", "placed_at", "stake_tl", "total_odds", "n_legs", "nesine_code", "selection", "match",
              "odds", "coupon_screen", "payout_tl", "leg_screen", "kickoff")
    with receipt.open("w", encoding="utf-8", newline="") as fd:
        w = csv.writer(fd)
        w.writerow(fields)
        w.writerow(("Q", DAY + "T16:00:00Z", 100, 1.4, 1, 7, "MS 1", "A - B", 1.4, "Kaybetti", 0, "✗", KO))
    original = receipt.read_bytes()
    monkeypatch.setattr(tracker, "LEDGER", tmp_path)
    monkeypatch.setattr(tracker, "NESINE_CACHE", cache)
    monkeypatch.setattr(tracker, "fetch_nesine_results", lambda *a: {})
    monkeypatch.setattr(tracker, "_system_prob", lambda *a: None)
    row, = tracker.played_coupons()
    assert row["legs"][0]["settlement"] == "loss" and row["legs"][0]["result_conflict"]
    assert row["payout"] == 0 and row["projected_payout"] is None and receipt.read_bytes() == original


def test_clv_uses_fixture_identity_and_revises_corrected_score(tmp_path):
    root, _, ledger = fc.forecast.__wrapped__(tmp_path)
    assert clv.record_daily_picks(root, fc.DAY, now=fc.OPEN)["added"] == 1
    bound = {**FINAL, "kickoff_iso": fc.KICK}
    assert clv.settle_ledger(ledger, {42: {**bound, "away": "Different", "ft90": [2, 0]}})["settled"] == 0
    assert clv.settle_ledger(ledger, {42: {**bound, "ft90": [2, 0]}})["settled"] == 1
    assert clv.settle_ledger(ledger, {42: bound})["settled"] == 1
    assert clv.settle_ledger(ledger, {42: bound})["settled"] == 0
    row = next(iter(clv.load_ledger(ledger).values()))
    assert row["settlement"] == "loss" and row["settlement_revisions"][0]["settlement"] == "win"
    assert row["flat_pnl"] == -1.0


def test_bound_espn_stats_fill_cards_independently_and_reject_wrong_scores():
    info = {**FIXTURE, "date": DAY, "code": "7", "espn_id": "123"}
    result = {**FINAL, "corners": [6, 6]}
    responses = iter([{**FINAL, "status": "FT", "ft90": [3, 2], "yellows": [8, 5]},
                      {**FINAL, "status": "FT", "yellows": [2, 3]}])
    fetch = lambda _: next(responses)
    no_fd = lambda *a: None
    assert s.enrich_results_stats({"7": result}, [info], fetch_espn=fetch, fd_lookup=no_fd) == 0
    assert "yellows" not in result
    assert s.enrich_results_stats({"7": result}, [info], fetch_espn=fetch, fd_lookup=no_fd) == 1
    assert result["yellows"] == [2, 3] and result["corners"] == [6, 6]


def test_espn_parser_attaches_kickoff_and_both_teams():
    from test_dec04_audit_repairs import _espn_payload

    payload = _espn_payload()
    comp = payload["header"]["competitions"][0]
    comp["date"] = KO
    comp["competitors"][0]["team"] = {"displayName": "A"}
    comp["competitors"][1]["team"] = {"displayName": "B"}
    parsed = s.parse_espn_score_evidence(payload, "123")
    assert parsed["completed"] and all(parsed[k] == v for k, v in FIXTURE.items())


def test_cross_midnight_walk_forward_does_not_see_outcome_before_finish(monkeypatch):
    raw = bt.load_matches(data_dir=Path(__file__).resolve().parents[1] / "data", leagues=["E0"],
                          min_date="2016-07-01", require_odds=True)
    df = raw.head(295).copy()
    anchor = pd.Timestamp("2019-01-09")
    home, away = raw.iloc[0][["HomeTeam", "AwayTeam"]]
    a, b, c = (raw.iloc[i].copy() for i in range(300, 303))
    a["MatchDate"] = anchor
    b["MatchDate"] = anchor + pd.Timedelta(days=1)
    c["MatchDate"] = anchor + pd.Timedelta(days=2)
    a["MatchTime"], b["MatchTime"], c["MatchTime"] = "23:55", "00:10", "19:15"
    a["kickoff_utc"], b["kickoff_utc"], c["kickoff_utc"] = ("2019-01-09T23:55:00Z",
        "2019-01-10T00:10:00Z", "2019-01-11T19:15:00Z")
    a["HomeTeam"], a["AwayTeam"] = "Synthetic-A", "Synthetic-B"
    for row in (b, c):
        row["HomeTeam"], row["AwayTeam"] = home, away
    df = pd.concat([df, pd.DataFrame([a, b, c])], ignore_index=True)
    observations = []

    class Captured(Exception):
        pass

    class DummyDC:
        def __init__(self, *a, **kw): pass
        def fit(self, *a, **kw): return self
        def score_matrix(self, *a, **kw): return np.ones((8, 8)) / 64
        def predict_1x2(self, *a, **kw): return [1 / 3] * 3

    class SpyEnsemble:
        def fit(self, cal): return self
        def predict_components(self, data):
            observations.append(data.loc[data.MatchDate > anchor, "lg_avg_goals"].tolist())
            raise Captured()

    monkeypatch.setattr(bt, "TimeDecayedDixonColes", DummyDC)
    monkeypatch.setattr(bt, "FundamentalEnsemble", SpyEnsemble)
    monkeypatch.setattr(bt, "_fit_causal_xg_proxies", lambda x, *_: (np.ones(len(x)), np.ones(len(x))))
    for adjustment in (0, 5):
        sample = df.copy()
        sample.loc[len(df) - 3, "FTHome"] += adjustment
        monkeypatch.setattr(bt, "load_matches", lambda **_: sample)
        with pytest.raises(Captured):
            bt.run_walk_forward_backtest(leagues=["E0"], start_date="2016-07-01", cal_start="2017-01-01",
                                         test_start="2018-01-01", expanding_refit=False)
    assert observations[0][0] == observations[1][0]
    assert observations[0][1] < observations[1][1]
