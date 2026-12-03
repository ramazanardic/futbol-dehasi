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
