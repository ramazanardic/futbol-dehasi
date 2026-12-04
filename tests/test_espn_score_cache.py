import argparse
import csv
import importlib.util
import json
from pathlib import Path

import pytest

from quantfoot.evaluation.espn_score_cache import (
    CONFLICT, PENDING, espn_cache_needs_refresh, refresh_cached_espn_score, safe_cached_espn_score,
)
from quantfoot.evaluation.settlement import BetResult, settle_result

ROOT = Path(__file__).resolve().parents[1]


def _script(name, monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT / "scripts"))
    spec = importlib.util.spec_from_file_location(f"cache_test_{name}", ROOT / "scripts" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _legacy(**changes):
    return {"completed": True, "status": "FT", "ht": [0, 0], "ft90": [2, 1],
            "corners": [4, 6], **changes}


@pytest.mark.parametrize("phase", ["FT", "AET", "PEN"])
def test_unsupported_legacy_zero_never_grades_a_half_offline(phase):
    record = _legacy(status=phase)
    safe = safe_cached_espn_score(record)
    assert espn_cache_needs_refresh(record) and espn_cache_needs_refresh(safe)
    assert safe["ht_evidence"] == PENDING and safe["ht"] is None
    assert settle_result("İY Skor 0-0", safe) is None
    assert settle_result("Skor 2-1", safe) is BetResult.WIN
    assert safe["corners"] == [4, 6] and record["ht"] == [0, 0]


@pytest.mark.parametrize("changes", [{"ft90": [0, 0]}, {"ht": [1, 0]},
                                      {"ht_evidence": "timeline"}, {"status": "manuel"},
                                      {"status": "FT (Nesine ekranı: İY 0-0)"}, {"status": "MS"}])
def test_valid_or_explicitly_non_espn_record_is_untouched(changes):
    record = _legacy(**changes)
    assert not espn_cache_needs_refresh(record)
    assert safe_cached_espn_score(record) is record


@pytest.mark.parametrize("ht", [[0, 0], [1, 0]])
def test_same_regulation_timeline_can_prove_zero_or_correct_it(ht):
    old = _legacy(corners=[4, 6])
    result = refresh_cached_espn_score(old, _legacy(ht=ht, ht_evidence="timeline", corners=[1, 1]))
    assert result == {**old, "ht": ht, "ht_evidence": "timeline"}
    assert not espn_cache_needs_refresh(result)


@pytest.mark.parametrize("fresh", [None, {}, {"completed": False}, _legacy(ht_evidence="unverified_zero", ht=None),
                                   _legacy(ht=[1, 0], ht_evidence="period_scores"),
                                   _legacy(ht=[4, 0], ht_evidence="timeline")])
def test_weak_refresh_keeps_only_original_full_time(fresh):
    old = _legacy()
    result = refresh_cached_espn_score(old, fresh)
    assert result["ht"] is None and result["ft90"] == old["ft90"]
    assert result["ht_evidence"] == PENDING


@pytest.mark.parametrize("changes", [{"ft90": [3, 1]}, {"status": "AET"}])
def test_conflicting_refresh_is_not_used_to_change_old_full_time(changes):
    old = _legacy()
    result = refresh_cached_espn_score(old, _legacy(ht=[1, 0], ht_evidence="timeline", **changes))
    assert result == {**old, "ht": None, "ht_evidence": CONFLICT}
    assert espn_cache_needs_refresh(result)


def test_ledger_refresh_skips_trusted_cache_and_preserves_unreliable_half_pending(monkeypatch):
    ledger = _script("ledger_report", monkeypatch)
    seen = []
    monkeypatch.setattr(ledger, "fetch_espn_result",
                        lambda eid, *a: seen.append(eid) or {"completed": False})
    records = {"old": _legacy(), "valid": _legacy(ht_evidence="timeline")}
    assert ledger.fetch_scores(set(records), {}, records) is records
    assert seen == ["old"] and records["old"]["ht"] is None
    assert records["valid"]["ht"] == [0, 0]


def test_daily_refresh_retries_legacy_but_not_manual_and_offline_strip(monkeypatch, tmp_path):
    daily = _script("daily", monkeypatch)
    fs = tmp_path / "results.json"
    fs.write_text(json.dumps({"old": _legacy(), "manual": _legacy(), "good": _legacy(ht=[1, 0])}), encoding="utf-8")
    (tmp_path / "manual_results.json").write_text(json.dumps({"manual": {"ht": [0, 0], "ft90": [2, 1]}}), encoding="utf-8")
    matches = [{"event_id": key, "home": "A", "away": "B"} for key in ("old", "manual", "good")]
    monkeypatch.setattr(daily, "_load_predictions", lambda d: matches)
    monkeypatch.setattr(daily, "_day_dir", lambda d: tmp_path)
    monkeypatch.setattr(daily, "DAILY", tmp_path.parent)
    monkeypatch.setattr(daily, "ROOT", tmp_path)
    matches[0]["value"] = [{"selection": "İY Skor 0-0"}]
    hit = daily._collect_day(tmp_path.name)["rows"][0]
    assert hit["hit_best"] is None and hit["score"] == "2-1"
    seen = []
    monkeypatch.setattr(daily, "fetch_espn_result",
                        lambda eid, *a: seen.append(eid) or _legacy(ht=[1, 0], ht_evidence="timeline"))
    daily.cmd_results(argparse.Namespace(date=tmp_path.name))
    assert seen == ["old"]
    current = json.loads(fs.read_text(encoding="utf-8"))
    assert current["old"]["ht"] == [1, 0]
    assert current["manual"]["status"] == "manuel"


def test_played_coupon_does_not_overwrite_receipt_by_disproving_cache(monkeypatch, tmp_path):
    tracker = _script("nesine_takip", monkeypatch)
    monkeypatch.setattr(tracker, "LEDGER", tmp_path)
    monkeypatch.setattr(tracker, "NESINE_CACHE", tmp_path / "nesine.json")
    seen = []
    monkeypatch.setattr(tracker, "fetch_espn_result",
                        lambda eid: seen.append(eid) or {"completed": False})
    receipt = tmp_path / "placed_bets_2026_12_01.csv"
    fields = ("coupon_id", "placed_at", "stake_tl", "total_odds", "n_legs", "event_id", "selection",
              "match", "odds", "coupon_screen", "payout_tl", "kickoff")
    with receipt.open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(fields)
        for selection in ("İY Skor 0-0", "Skor 2-1"):
            writer.writerow(("C", "2026-12-01T18:00:00+03:00", 10, 4, 2, "123", selection,
                             "A - B", 2, "Kazandı", 40, "2026-12-01T20:00:00+03:00"))
    previous = receipt.read_bytes()
    score = tmp_path / "results_2026_12_01.json"
    score.write_text(json.dumps({"123": _legacy(home="A", away="B", kickoff_iso="2026-12-01T20:00:00+03:00")}), encoding="utf-8")
    parsed, = tracker.played_coupons()
    assert seen == ["123"] and receipt.read_bytes() == previous
    assert [x["settlement"] for x in parsed["legs"]] == [None, "win"]
    assert parsed["payout"] == 40 and parsed["projected_payout"] is None
