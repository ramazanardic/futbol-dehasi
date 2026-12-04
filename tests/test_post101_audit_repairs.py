"""Reproduce the third audit without live bets or modifying real receipts."""
import csv
import datetime as dt
import json

import pytest

import kupon_dosyalari as files
import nesine_takip as tracker
import test_forecast_evidence as fc
from quantfoot.evaluation import clv_ledger as clv, settlement as s
from quantfoot.evaluation.coupon_history import coupon_is_published
from quantfoot.data.nesine import TSI, parse_results

DAY = "2026-12-04"
KO = DAY + "T17:00:00Z"
FIXTURE = {"home": "A", "away": "B", "kickoff_iso": KO}
BASE = {**FIXTURE, "completed": True, "status": "MS", "ht": [0, 0], "ft90": [2, 0]}


def test_coupon_receipt_end_state_hides_conflicting_projection_without_leg_mark(tmp_path, monkeypatch):
    cache = tmp_path / "nesine.json"
    cache.write_text(json.dumps({"7": BASE}))
    receipt = tmp_path / "placed_bets_2026_12_04.csv"
    with receipt.open("w", newline="", encoding="utf-8") as out:
        w = csv.writer(out)
        w.writerow(("coupon_id", "placed_at", "stake_tl", "total_odds", "n_legs", "nesine_code", "selection", "match",
                    "odds", "coupon_screen", "payout_tl", "leg_screen", "kickoff"))
        w.writerow(("Q", DAY + "T16:00:00Z", 100, 1.4, 1, 7, "MS 1", "A - B", 1.4, "Kaybetti", 0, "", KO))
    recorded = receipt.read_bytes()
    monkeypatch.setattr(tracker, "LEDGER", tmp_path)
    monkeypatch.setattr(tracker, "NESINE_CACHE", cache)
    monkeypatch.setattr(tracker, "_system_prob", lambda *a: .7)
    row, = tracker.played_coupons()
    assert row["payout"] == 0 and row["status"] == "yattı"
    assert row["projected_payout"] is None and row["result_conflict"]
    report = "\n".join(tracker._played_section())
    assert "Çelişki: gösterilmedi" in report and "olasılığı bilinen" not in report
    assert receipt.read_bytes() == recorded


def test_clv_verified_score_correction_without_half_removes_old_grade(tmp_path):
    day = tmp_path / fc.DAY
    day.mkdir()
    (day / "mac_tahminleri.csv").write_text("nesine_kodu,secim_adi,nesine_oran,olasilik,mac\n42,İY Skor 0-0,2.0,0.57,A - B\n", encoding="utf-8")
    payload = fc.payload(fc.DAY + "T18:55:00+00:00")
    payload["matches"][0]["selections"][0].update(name="İY Skor 0-0", key="ht-score:0-0")
    (day / "nesine_global.json").write_text(json.dumps(payload))
    ledger = tmp_path / "clv_defteri.jsonl"
    assert clv.record_daily_picks(tmp_path, fc.DAY, now=fc.OPEN)["added"] == 1
    final = {**BASE, "kickoff_iso": fc.KICK}
    assert clv.settle_ledger(ledger, {42: final})["settled"] == 1
    assert clv.settle_ledger(ledger, {42: {**final, "ht": None}})["invalidated"] == 0
    assert clv.settle_ledger(ledger, {42: {**final, "away": "Wrong", "ht": None, "ft90": [0, 1]}})["invalidated"] == 0
    changed = parse_results({"d": [{"C": 42, "HT": "A", "AT": "B", "MD": fc.KICK, "ST": "MS",
                                    "ES": [{"T": 3, "H": 0, "A": 1}]}]})[42]
    assert changed["completed"] is False and changed["regulation_verified"] is True
    assert clv.settle_ledger(ledger, {42: changed})["invalidated"] == 1
    row, = clv.load_ledger(ledger).values()
    assert row["settlement"] is row["won"] is row["flat_pnl"] is None
    assert row["settlement_revisions"][0]["result_score"] == {"ft90": [2, 0], "ht": [0, 0]}
    assert clv.summarize_clv_ledger(ledger)["n_settled"] == 0
    assert clv.settle_ledger(ledger, {42: {**changed, "completed": True, "ht": [0, 1]}})["settled"] == 1
    row, = clv.load_ledger(ledger).values()
    assert row["settlement"] == "loss" and "settlement_pending" not in row


def test_recent_espn_result_rechecks_without_downgrading_on_provider_outage(tmp_path, monkeypatch):
    day = tmp_path / DAY
    day.mkdir()
    (day / tracker.PREDICTIONS_FILE).write_text(json.dumps({
        "7": {**FIXTURE, "espn_event": "123", "s": {"MS 1": [.7, 1.4, 1]}}}))
    first = {**BASE, "status": "FT"}
    corrected = {**first, "ft90": [0, 1]}
    answers = iter([first, {}, corrected])
    calls = []
    monkeypatch.setattr(tracker, "DAILY", tmp_path)
    monkeypatch.setattr(tracker, "fetch_nesine_results", lambda *a: {})
    monkeypatch.setattr(tracker, "enrich_results_stats", lambda *a, **k: 0)
    monkeypatch.setattr(tracker, "fetch_espn_result", lambda eid: calls.append(eid) or next(answers))
    now = dt.datetime.fromisoformat(DAY + "T22:00:00+00:00")
    assert tracker.settle_day(DAY, now=now)["7"]["won"]["MS 1"] is True
    assert tracker.settle_day(DAY, now=now)["7"]["won"]["MS 1"] is True
    rec = tracker.settle_day(DAY, now=now)["7"]
    assert rec["won"]["MS 1"] is False and rec["score_revisions"][0]["ft90"] == [2, 0]
    assert tracker.settle_day(DAY, now=now + dt.timedelta(days=4))["7"]["ft90"] == [0, 1]
    assert calls == ["123"] * 3


@pytest.mark.parametrize("reverse", [False, True])
def test_duplicate_espn_stats_conflict_is_order_independent_and_per_field(reverse):
    def row(side, corners, yellows):
        return {"homeAway": side, "statistics": [{"name": "wonCorners", "displayValue": str(corners)},
                                                  {"name": "yellowCards", "displayValue": str(yellows)}]}
    homes = [row("home", 2, 1), row("home", 8, 1)]
    payload = {"boxscore": {"teams": [*(homes[::-1] if reverse else homes), row("away", 3, 2)]}}
    assert s.parse_espn_boxscore(payload) == {"yellows": [1, 2], "stats_source": "espn"}
    payload["boxscore"]["teams"] = [row("home", 2, 1), row("home", 2, 1), row("away", 3, 2)]
    assert s.parse_espn_boxscore(payload)["corners"] == [2, 3]


def _drafts(root):
    token = "a" * 32
    today = root / DAY
    stage = files.staging_area(today, token)
    stamp = dt.datetime.fromisoformat(DAY + "T15:00:00+03:00")
    old = files.publish_coupon_files(today, 2, "karma", stamp - dt.timedelta(minutes=12),
                                     {"mode": "banko", "created": (stamp-dt.timedelta(minutes=12)).isoformat()}, "old")
    payloads = {}
    for target in (2, 3):
        data = {"mode": "banko", "created": stamp.isoformat(), "target": target, "family": "karma",
                "coupons": [{"legs": [{"code": target}]}]}
        path = files.publish_coupon_files(stage, target, "karma", stamp, data, "draft")
        payloads[path] = data
    return today, token, stamp, old, payloads


def test_injected_second_move_failure_hides_new_batch_and_preserves_existing(tmp_path, monkeypatch):
    today, token, stamp, old, payloads = _drafts(tmp_path)
    replace = files.os.replace

    def fail(src, dest):
        if dest.parent == today and dest.name.startswith("kupon_3x"):
            active = files.latest_coupons(today)
            assert set(active.values()) == {old}  # the first packet is on disk but uncommitted
            raise OSError("simulated disk error")
        return replace(src, dest)

    monkeypatch.setattr(files.os, "replace", fail)
    with pytest.raises(OSError, match="simulated disk error"):
        files.promote_coupons(today, token, payloads, stamp)
    assert set(files.latest_coupons(today).values()) == {old}
    assert set(today.glob("kupon_*x_*.json")) == {old}
    assert all(path.is_file() for path in payloads)


def test_successful_publication_requires_both_packets_and_committed_marker(tmp_path):
    today, token, stamp, old, payloads = _drafts(tmp_path)
    names = files.promote_coupons(today, token, payloads, stamp)
    packets = [today / (name + ".json") for name in names.values()]
    assert set(files.latest_coupons(today).values()) == set(packets)
    a, b = packets
    first = json.loads(a.read_text())
    assert coupon_is_published(a, first)
    assert len(list((today / "kupon_yayinlari").glob("*.json"))) == 1
    b.unlink()
    assert not coupon_is_published(a, first)
    assert set(files.latest_coupons(today).values()) == {old}
