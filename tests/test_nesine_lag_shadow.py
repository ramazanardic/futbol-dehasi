import datetime as dt
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "nesine_lag_shadow.py"
START = dt.datetime(2026, 12, 4, 15, tzinfo=dt.timezone.utc)
SPEC = importlib.util.spec_from_file_location("nesine_lag_shadow", SCRIPT)
lag = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = lag
SPEC.loader.exec_module(lag)


def stamp(minute):
    return (START + dt.timedelta(minutes=minute)).isoformat()


def snap(minute, p, *, at=None, odds=1.85, src="Smarkets (borsa)", key="1|MS 1|0", kickoff=60):
    return {"ts": stamp(minute), "m": {"10": {"kickoff_iso": stamp(kickoff),
            "s": {key: [odds, p, src, stamp(minute if at is None else at)]}}}}


def test_persistence_and_single_event_per_uninterrupted_run():
    rows = [snap(0, .53), snap(3, .58), snap(5, .59), snap(7, .60), snap(9, .61)]
    report = lag.measure(reversed(rows))
    assert report["summary"] == {"signals": 1, "persistent": 1, "not_persistent": 0, "unobserved": 0}
    event, = report["events"]
    assert event["seen_at"] == stamp(3)
    assert event["check_at"] == stamp(5)
    assert event["check_odds"] == 1.85
    assert event["wait_seconds"] == 120


@pytest.mark.parametrize("changes,status", [
    ({"odds": 1.63}, "not_persistent"),
    ({"p": .54}, "not_persistent"),
    ({"src": "Matchbook (borsa)"}, "unobserved"),
    ({"key": "7|MS 1|0"}, "unobserved"),
    ({"kickoff": 90}, "unobserved"),
    ({"at": 7}, "unobserved"),
])
def test_confirmation_does_not_borrow_evidence(changes, status):
    kwargs = {"p": .58, **changes}
    report = lag.measure([snap(0, .53), snap(3, .58), snap(5, **kwargs)])
    assert report["summary"][status] == 1
    assert report["summary"]["persistent"] == 0


@pytest.mark.parametrize("rows", [
    [snap(0, .53), snap(3, .58, at=0)],       # old source clock cannot explain a new move
    [snap(0, .53), snap(3, .58, at=4)],       # source quote after the snapshot
    [snap(0, .53), snap(3, float("inf"))],
    [snap(0, .53), snap(3, .58, odds=10**400)],
    [snap(0, .53, src="Smarkets (borsa) başka"), snap(3, .58, src="Smarkets (borsa) başka")],
    [snap(0, .53, src="OddsMath (Borsa)"), snap(3, .58, src="OddsMath (Borsa)")],
    [snap(0, .53, at=-20), snap(3, .58)],
    [snap(0, .53), snap(31, .58)],
    [snap(0, .53, odds=True), snap(3, .58)],
    [snap(0, .53, kickoff=3), snap(3, .58, kickoff=3)],
    [snap(0, .53, odds=1.40), snap(3, .58, odds=1.40)],  # implied value still negative
    [snap(0, .53), snap(3, .58), snap(3, .57)],           # conflicting snapshot, no invented ordering
])
def test_invalid_or_nonpositive_evidence_is_not_a_signal(rows):
    assert lag.measure(rows)["events"] == []


def test_repeated_snapshot_is_not_second_check_and_late_snapshot_is_unobserved():
    assert lag.measure([snap(0, .53), snap(3, .58), snap(3, .58), snap(20, .59)])["summary"]["unobserved"] == 1


def test_cli_is_read_only_and_ignores_bad_lines(tmp_path):
    path = tmp_path / "nesine_history.jsonl"
    payload = "\n".join([json.dumps(snap(0, .53)), "bad line", json.dumps(snap(3, .58))])
    path.write_text(payload, encoding="utf-8")
    run = subprocess.run([sys.executable, str(SCRIPT), str(path)], check=True, capture_output=True)
    report = json.loads(run.stdout)
    assert report["summary"]["unobserved"] == 1
    assert report["malformed_lines"] == 1
    assert list(tmp_path.iterdir()) == [path]
    assert path.read_text(encoding="utf-8") == payload


def test_copied_sharp_quote_cannot_affirm_persistence():
    report = lag.measure([snap(0, .53), snap(3, .58), snap(5, .58, at=3), snap(7, .58)])
    event, = report["events"]
    assert event["status"] == "persistent"
    assert event["check_at"] == stamp(7)
    assert event["check_sharp_at"] == stamp(7)
    assert lag.measure([snap(0, .53), snap(3, .58), snap(5, .58, at=3)])["summary"]["unobserved"] == 1


def test_explicit_offline_capture_filters_and_never_overwrites(tmp_path):
    source = tmp_path / "observed.json"
    dest = tmp_path / "capture.jsonl"
    incoming = snap(3, .58)
    incoming["m"]["10"]["s"]["2|MS 2|0"] = [2.0, .51, "Smarkets (borsa)", stamp(4)]
    payload = json.dumps(incoming)
    source.write_text(payload)
    args = [sys.executable, str(SCRIPT), "--capture-from", str(source), "--capture-to", str(dest)]
    run = subprocess.run(args, check=True, capture_output=True)
    assert json.loads(run.stdout)["observations"] == 1
    assert json.loads(dest.read_text()) == snap(3, .58)
    assert source.read_text() == payload
    old = dest.read_bytes()
    assert subprocess.run(args, capture_output=True).returncode != 0
    assert dest.read_bytes() == old


def test_capture_fails_closed_without_eligible_observation(tmp_path):
    source = tmp_path / "observed.json"
    dest = tmp_path / "capture.jsonl"
    source.write_text(json.dumps(snap(3, .58, kickoff=3)))
    args = [sys.executable, str(SCRIPT), "--capture-from", str(source), "--capture-to", str(dest)]
    assert subprocess.run(args, capture_output=True).returncode != 0
    assert not dest.exists()


def test_newly_ingested_quote_issued_before_signal_is_not_confirmation():
    report = lag.measure([snap(0, .53), snap(3, .58, at=1), snap(5, .58, at=2)])
    assert report["summary"]["unobserved"] == 1


def test_duplicate_keys_fail_closed_in_capture_and_replay(tmp_path):
    source = tmp_path / "observed.json"
    dest = tmp_path / "capture.jsonl"
    source.write_text(json.dumps(snap(3, .58)).replace('"ts": ', '"ts": "duplicate", "ts": ', 1))
    capture = [sys.executable, str(SCRIPT), "--capture-from", str(source), "--capture-to", str(dest)]
    assert subprocess.run(capture, capture_output=True).returncode != 0
    assert not dest.exists()
    replay = subprocess.run([sys.executable, str(SCRIPT), str(source)], check=True, capture_output=True)
    assert json.loads(replay.stdout)["malformed_lines"] == 1


def test_audited_cli_excludes_old_report_clocks_and_reports_coverage(tmp_path):
    path = tmp_path / "mixed.jsonl"
    rows = [snap(0, .53), snap(3, .58), snap(5, .59)]
    for row in rows[1:]:
        row["nesine_clock"] = "bulletin_receipt"
    path.write_text("\n".join(map(json.dumps, rows)), encoding="utf-8")
    run = subprocess.run([sys.executable, str(SCRIPT), "--require-bulletin-clock", str(path)],
                         check=True, capture_output=True)
    result = json.loads(run.stdout)
    assert result["unverified_clock_rows"] == 1
    assert result["selection_observations"] == 2
    assert result["comparable_pairs"] == 1
    assert result["summary"]["signals"] == 0
