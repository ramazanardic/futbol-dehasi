"""Small handoff record for rotating between AI profiles without mixing their outputs."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

from quantfoot.evaluation.forecast_timing import aware_timestamp

VERSION = 1
# No credentials, remote URLs, unpublished predictions or raw observations are emitted.
REPRO_FILES = ("src", "scripts", "data", "pyproject.toml", "KURALLAR.md", "Makefile")


def checkout(root: Path) -> dict:
    def read(*args):
        return subprocess.run(["git", "-C", str(root), *args], timeout=5,
                              capture_output=True, check=True, text=True).stdout.strip()

    try:
        sha = read("rev-parse", "HEAD")
        if not re.fullmatch(r"[a-f0-9]{40,64}", sha):
            raise ValueError("unknown public commit format")
        dirty = bool(read("status", "--porcelain", "--untracked-files=normal", "--", *REPRO_FILES))
        return {"commit": sha, "tracked_inputs_dirty": dirty}
    except (OSError, ValueError, subprocess.SubprocessError):
        return {"commit": None, "tracked_inputs_dirty": None}


def digest(value):
    try:
        payload = json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False, separators=(",", ":"))
    except (TypeError, ValueError, OverflowError):
        return None
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def setup_input(matches, notes, exposure, arguments):
    """Fingerprint the input captured before candidate pricing and live rechecks."""
    return {"analysis_matches": len(matches),
            "analysis_sha256": digest(matches),
            "research_notes_sha256": digest(notes),
            "exposure_sha256": digest(sorted((str(k), v) for k, v in exposure.items())),
            "normalized_request_sha256": digest(arguments)}


def _extent(values):
    dates = [ts for v in values if (ts := aware_timestamp(v)) is not None]
    return {"first_utc": min(dates).isoformat(), "last_utc": max(dates).isoformat()} if dates else None


def make_record(*, start, end, inputs, profile, mode, date, family, target, decision, legs):
    a, b = start.get("commit"), end.get("commit")
    if not a or not b:
        checkout_state = "unverified"
    elif a != b:
        checkout_state = "changed_during_run"
    elif start.get("tracked_inputs_dirty") or end.get("tracked_inputs_dirty"):
        checkout_state = "local_changes"
    else:
        checkout_state = "same_clean_checkout"
    members = [q for leg in legs for q in (leg.get("reference_members") or []) if isinstance(q, dict)]
    return {"version": VERSION, "entry": "nesine_kupon", "profile": profile, "mode": mode, "betting_day": date,
            "family": family, "minimum_target": target, "python": ".".join(map(str, sys.version_info[:3])),
            "checkout": {"start": start, "end": end, "state": checkout_state},
            "inputs": inputs, "decision_utc": decision.astimezone(dt.timezone.utc).isoformat(),
            "nesine_observations": _extent(leg.get("odds_observed_at") for leg in legs),
            "reference_observations": _extent(q.get("at") for q in members)}


def markdown(record):
    text = {"same_clean_checkout": "Git " + (record["checkout"]["start"]["commit"] or "")[:10],
            "local_changes": "yerel değişiklik var",
            "changed_during_run": "çalışırken sürüm değişti",
            "unverified": "git sürümü doğrulanamadı"}[record["checkout"]["state"]]
    nesine = record["nesine_observations"]
    return (f"> **Çalışma kaydı:** {text} · mod {record['mode']} · {record['inputs']['analysis_matches']} maç · "
            f"Nesine son gözlem {nesine['last_utc'] if nesine else 'doğrulanamadı'}. Ayrıntılar JSON kaydında.")
