"""Regressions for registry integrity, fixture-level grading and partial odds outages."""
import datetime as dt
import json
from argparse import Namespace
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import fetch_global_odds as odds
import sonuc_defteri as ledger
from quantfoot.data import nesine
from quantfoot.evaluation import settlement
from quantfoot.strategy import kupon_modu as KM


@pytest.mark.parametrize("bad", ['{"coupons":[', 'null', '{"coupons":[{"id":"x","legs":"bad"}]}'])
def test_corrupt_registry_blocks_exposure_and_aborts_write_without_data_loss(tmp_path, bad):
    f = KM.registry_path(tmp_path)
    assert KM.open_exposure(tmp_path) == {}
    f.write_text(bad, encoding="utf-8")
    with pytest.raises(RuntimeError, match="kupon kayd"):
        KM.open_exposure(tmp_path)
    with pytest.raises(RuntimeError, match="kupon kayd"):
        KM.register_placed(tmp_path, {"id": "new", "stake": 10, "legs": [{"odds": 1.4}]})
    assert f.read_text(encoding="utf-8") == bad


def test_unsuccessful_save_retains_previous_snapshot(tmp_path, monkeypatch):
    original = [{"id": "old", "legs": []}]
    KM.save_placed(tmp_path, original)
    def unavailable(*a):
        raise OSError("write interrupted")
    monkeypatch.setattr(KM.os, "replace", unavailable)
    with pytest.raises(OSError, match="write interrupted"):
        KM.save_placed(tmp_path, [{"id": "new", "legs": []}])
    assert KM.load_placed(tmp_path) == original


def _match(monkeypatch):
    ko = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=4)).isoformat()
    leg = dict(code=99, match="North - South", kickoff_iso=ko, odds=1.6, name="MS 1")
    official = dict(home="North", away="South", kickoff_iso=ko, status="MS", completed=True, ft90=[2, 1], ht=[1, 0])
    def enrich(results, matches):
        assert matches[0]["home"] == "North" and matches[0]["away"] == "South"
        results[99].update(corners=[6, 4], yellows=[4, 3], reds=[0, 0], stats_source="espn")
        return 1
    monkeypatch.setattr(settlement, "enrich_results_stats", enrich)
    return leg, official


def test_grading_preserves_registered_mid_refresh_and_does_not_overwrite_edited_slip(tmp_path, monkeypatch):
    leg, official = _match(monkeypatch)
    KM.save_placed(tmp_path, [{"id": "edited", "legs": [leg]}, {"id": "unchanged", "legs": [leg]}])

    def official_results(*args):
        new = {"stake": 10, "legs": [dict(leg, name="MS 2")]}
        KM.register_placed(tmp_path, dict(new, id="new"))
        KM.register_placed(tmp_path, dict(new, id="edited"))
        return {99: official}

    monkeypatch.setattr(nesine, "fetch_results", official_results)
    ledger.cmd_notla(Namespace(eslesme=None), tmp_path)
    rows = {c["id"]: c for c in KM.load_placed(tmp_path)}
    assert rows["new"]["legs"][0]["name"] == rows["edited"]["legs"][0]["name"] == "MS 2"
    assert "settlement" not in rows["edited"]["legs"][0]
    assert rows["unchanged"]["legs"][0]["settlement"] == "win"
    assert [r["coupon_id"] for r in ledger.read_ledger(tmp_path)] == ["unchanged"]


@pytest.mark.parametrize("market", ["Korner 8.5 Üst", "Kart 5.5 Üst"])
def test_pending_stats_are_not_overwritten_by_already_graded_fixture(tmp_path, monkeypatch, market):
    leg, official = _match(monkeypatch)
    finished = dict(leg, state="bitti", ft=[2, 1], ht=[1, 0], won=True)
    KM.save_placed(tmp_path, [{"id": "open", "legs": [dict(leg, name=market)]},
                             {"id": "closed", "legs": [finished]}])
    monkeypatch.setattr(nesine, "fetch_results", lambda *a: {99: official})
    ledger.cmd_notla(Namespace(eslesme=None), tmp_path)
    assert KM.load_placed(tmp_path)[0]["legs"][0]["settlement"] == "win"


def test_full_refresh_preserves_only_fresh_missing_prices_of_failed_provider(tmp_path, monkeypatch):
    now = dt.datetime.now(dt.timezone.utc)
    def quote(source, home, *, age=30, starts=90):
        return dict(source=source, home=home, away="Away", x12=[1.9, 3.1, 4.0],
                    fetched_utc=(now - dt.timedelta(minutes=age)).isoformat(),
                    kickoff_utc=(now + dt.timedelta(minutes=starts)).isoformat())
    a, b = "Matchbook (borsa)", "Smarkets (borsa)"
    carry = quote(a, "Carry")
    prev = [carry, quote(a, "Expired", age=181), quote(a, "Started", starts=-1), quote(b, "Closed")]
    fresh = quote(b, "New", age=0)
    monkeypatch.setattr(odds, "OUT", tmp_path)
    monkeypatch.setattr(odds, "LOG", dict(counts={}, errors=[]))
    monkeypatch.setattr(sys, "argv", ["fetch_global_odds.py"])
    monkeypatch.setattr(odds, "football_data", lambda: [])
    def matchbook_timeout():
        raise RuntimeError("provider timeout")
    monkeypatch.setattr(odds, "matchbook", matchbook_timeout)
    monkeypatch.setattr(odds, "smarkets", lambda: [fresh])
    monkeypatch.setattr(odds, "fetch_season_history", lambda: None)
    monkeypatch.setattr(odds, "fetch_new_league_history", lambda: None)
    assert odds._write(prev)
    odds.main()
    merged = json.loads((tmp_path / "references.json").read_text())
    assert merged["references"] == [fresh, carry]
    assert merged["generated_utc"] == merged["full_utc"]
    assert odds.LOG["counts"]["usable_refreshed"] == 1
    assert odds.LOG["counts"]["usable_carried"] == 1

    monkeypatch.setattr(odds, "smarkets", lambda: [])
    frozen = (tmp_path / "references.json").read_bytes()
    odds.main()
    assert (tmp_path / "references.json").read_bytes() == frozen
    assert odds.LOG["refresh_status"] == "no_usable_quotes_snapshot_preserved"
