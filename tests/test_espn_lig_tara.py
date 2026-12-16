from datetime import date
from pathlib import Path
import sys
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import arsiv_ek_kaynak as merge  # noqa: E402
import espn_lig_tara as collector  # noqa: E402

DAY = date(2026, 12, 15)


def event(mid, phase, goals="1"):
    return {"id": mid, "date": "2026-12-15T17:00:00Z", "competitions": [{
        "status": {"type": {"name": phase, "completed": True, "state": "post"}},
        "competitors": [{"homeAway": side, "team": {"displayName": name}, "score": score}
                        for side, name, score in [("home", "Alpha", goals), ("away", "Beta", "0")]],
    }]}


def test_league_collector_requires_explicit_finished_phase_and_valid_score():
    xs = [event("1", "STATUS_FULL_TIME"), event("2", "STATUS_FINAL_PEN"),
          event("3", "STATUS_ABANDONED"), event("4", None),
          event("5", "STATUS_FULL_TIME", "-1"), event(None, "STATUS_FULL_TIME")]
    assert [(r["id"], r["st"]) for r in collector.compact({"events": xs}, "rsa.1")] == [
        ("1", "FT"), ("2", "PEN")]


def test_successful_empty_league_day_is_distinct_from_a_source_failure(monkeypatch):
    monkeypatch.setattr(collector.time, "sleep", lambda *_: None)
    for code, payload, expected in [(200, {"events": []}, []), (200, {"error": "unknown"}, None), (404, {}, None)]:
        session = SimpleNamespace(get=lambda *a, **k: SimpleNamespace(status_code=code, json=lambda: payload))
        assert collector.fetch("rsa.1", DAY, session) == expected


def test_failed_day_keeps_previous_download(tmp_path, monkeypatch):
    path = tmp_path / "rsa.1.jsonl.gz"
    path.write_bytes(b"old cache")
    import json

    class FailedSession:
        headers = {}

        def get(self, *args, **kwargs):
            return SimpleNamespace(status_code=404)

    monkeypatch.setattr(collector.requests, "Session", FailedSession)
    result = collector.run(["rsa.1"], DAY, DAY, tmp_path, gap=0)
    assert result["rsa.1"]["basarisiz_gun"] == 1
    assert path.read_bytes() == b"old cache"
    manifest = json.loads((tmp_path / "rsa.1.collection-audit.json").read_text())
    assert manifest["summary"]["yazildi"] is False
    assert manifest["days"][0]["date"] == DAY.isoformat()
    assert manifest["days"][0]["status"] == "http_error"
    assert manifest["days"][0]["http_status"] == 404


def test_archive_merge_does_not_turn_unknown_or_nonregulation_scores_into_ft(tmp_path):
    import gzip
    import json

    base = {"d": DAY.isoformat(), "l": "rsa.1", "h": "Alpha", "a": "Beta", "hg": 1, "ag": 0}
    with gzip.open(tmp_path / "rsa.1.jsonl.gz", "wt", encoding="utf-8") as file:
        for phase in ("PEN", "AET", "STATUS_AWARDED", "FT"):
            file.write(json.dumps({**base, "st": phase}) + "\n")
    assert [(x["durum"], x["hg"], x["ag"]) for x in merge.espn_rows(tmp_path)] == [
        ("PEN", None, None), ("AET", None, None), ("FT", 1, 0)]


def test_daily_audit_separates_source_failure_empty_and_rejected_payloads(monkeypatch):
    monkeypatch.setattr(collector.time, "sleep", lambda *_: None)
    for code, payload, expected in [
        (200, {"events": []}, "source_empty"),
        (200, {"events": [event("1", "STATUS_ABANDONED")]}, "no_accepted_results"),
        (200, {"events": [event("1", "STATUS_FULL_TIME")]}, "results"),
        (200, {"error": "unknown"}, "invalid_schema"),
        (404, {}, "http_error"),
    ]:
        details = {}
        session = SimpleNamespace(get=lambda *a, **k: SimpleNamespace(status_code=code, json=lambda: payload))
        result = collector.fetch("rsa.1", DAY, session, audit=details)
        assert details["status"] == expected
        assert details["http_status"] == code
        assert details["accepted_results"] == (len(result) if result is not None else None)
        assert details["raw_events"] == (len(payload["events"]) if "events" in payload else None)


def test_invalid_json_is_not_a_connection_failure(monkeypatch):
    monkeypatch.setattr(collector.time, "sleep", lambda *_: None)

    def bad_json():
        raise collector.requests.exceptions.JSONDecodeError("Expecting value", "", 0)

    details = {}
    session = SimpleNamespace(get=lambda *a, **k: SimpleNamespace(status_code=200, json=bad_json))
    assert collector.fetch("rsa.1", DAY, session, audit=details) is None
    assert details["status"] == "invalid_json"
    assert details["attempts"] == 3
