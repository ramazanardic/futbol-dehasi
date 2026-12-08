"""Local publication evidence for the daily main-pick and 1X2 scorecard."""
from __future__ import annotations

from collections import Counter
import datetime as dt
from pathlib import Path
from typing import Iterable, Mapping

from quantfoot.evaluation.clv_ledger import _fingerprint, _serial_ledger, load_ledger, save_ledger
from quantfoot.evaluation.forecast_timing import aware_timestamp

FILE = "mac_onu_tahmin_kaniti.jsonl"
_FIELDS = ("nesine_kodu", "kickoff_iso", "mac", "secim_adi", "olasilik_1", "olasilik_X", "olasilik_2")


def score_fields(row: Mapping) -> dict[str, str]:
    """Store the literal scoring inputs as written, excluding display-only notes."""
    return {k: str(row.get(k) if row.get(k) is not None else "").strip() for k in _FIELDS}


def _record_hash(rec: dict) -> str:
    return _fingerprint({k: rec.get(k) for k in ("id", "recorded_at", "snapshot")})


def _latest(records: dict, cutoff: dt.datetime) -> dict[str, dict]:
    out: dict[str, tuple[dt.datetime, dict]] = {}
    for rec in records.values():
        snapshot = rec.get("snapshot")
        if not isinstance(snapshot, dict) or rec.get("sha256") != _record_hash(rec):
            continue
        code = snapshot.get("nesine_kodu")
        seen = aware_timestamp(rec.get("recorded_at"))
        kickoff = aware_timestamp(snapshot.get("kickoff_iso"))
        if not (isinstance(code, str) and code.isdigit() and seen and kickoff and seen < kickoff and seen <= cutoff):
            continue
        prior = out.get(code)
        if prior is None or (seen, rec["id"]) > (prior[0], prior[1]["id"]):
            out[code] = (seen, rec)
    return {code: rec for code, (_seen, rec) in out.items()}


@_serial_ledger
def _capture(path: Path, rows: Iterable[Mapping], now: dt.datetime | None) -> int:
    now = aware_timestamp(now if now is not None else dt.datetime.now(dt.timezone.utc))
    if now is None:
        return 0
    records = load_ledger(path)
    last = _latest(records, now)
    rows = [score_fields(r) for r in rows]
    counts = Counter(row["nesine_kodu"] for row in rows)
    added = 0
    for row in rows:
        code = row["nesine_kodu"]
        kickoff = aware_timestamp(row["kickoff_iso"])
        if not (code.isdigit() and counts[code] == 1 and row["mac"] and kickoff and now < kickoff
                and (row["secim_adi"] or all(row[k] for k in ("olasilik_1", "olasilik_X", "olasilik_2")))):
            continue
        if last.get(code, {}).get("snapshot") == row:
            continue
        key = f"{code}|{now.isoformat()}"
        if key in records:
            continue
        rec = {"id": key, "recorded_at": now.isoformat(), "snapshot": row}
        rec["sha256"] = _record_hash(rec)
        records[key] = rec
        added += 1
    if added:
        save_ledger(path, records)
    return added


def capture_match_forecasts(day_dir: Path, rows: Iterable[Mapping], *, now: dt.datetime | None = None) -> int:
    """Record new published inputs before kickoff; never fabricate a timestamp for old tables."""
    return _capture(day_dir / FILE, rows, now)


def latest_match_forecasts(day_dir: Path) -> dict[str, dict]:
    """Recover the latest independently stored pre-match scoring inputs by fixture code."""
    return {code: rec["snapshot"] for code, rec in
            _latest(load_ledger(day_dir / FILE), dt.datetime.now(dt.timezone.utc)).items()}
