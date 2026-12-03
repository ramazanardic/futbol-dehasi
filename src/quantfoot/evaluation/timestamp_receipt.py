"""Offline RFC 3161 prototype; never contacts a timestamp service."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import subprocess
import tempfile
from typing import Mapping

from quantfoot.evaluation.forecast_evidence import score_fields
from quantfoot.evaluation.forecast_timing import aware_timestamp

_UTC = dt.timezone.utc
_LIMIT = 2 * 1024 * 1024


def _json(value) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def _digest(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def _commitment(row: Mapping, salt: str) -> str:
    return _digest(_json(["quantfoot-forecast-row-v1", salt, score_fields(row)]))


def build_manifest(rows: Mapping, *, ai: str, day: str) -> bytes:
    """Commit to exact scoring fields in a salted, date- and AI-scoped batch."""
    salt = secrets.token_hex(32)
    return _json({"format": "quantfoot-timestamp-v1", "ai": ai, "day": dt.date.fromisoformat(day).isoformat(),
                  "salt": salt, "rows": {str(code): _commitment(row, salt) for code, row in rows.items()}})


def _read_limited(path: Path) -> bytes:
    with path.open("rb") as stream:
        data = stream.read(_LIMIT + 1)
    if not data or len(data) > _LIMIT:
        raise ValueError("empty or oversized input")
    return data


def _openssl_exe() -> str:
    found = shutil.which("openssl")
    if found:
        return found
    for candidate in (
        Path(r"C:\Program Files\Git\usr\bin\openssl.exe"),
        Path(r"C:\Program Files\OpenSSL-Win64\bin\openssl.exe"),
    ):
        if candidate.exists():
            return str(candidate)
    return "openssl"


def _openssl(*opts: str) -> subprocess.CompletedProcess:
    return subprocess.run([_openssl_exe(), "ts", *opts], capture_output=True, timeout=10, check=True,
                          env={**os.environ, "LC_ALL": "C"})


def _verified_bounds(manifest: bytes, receipt: Path, trusted_ca: Path) -> tuple[dt.datetime, dt.datetime]:
    with tempfile.TemporaryDirectory() as name:
        folder = Path(name)
        rsp, ca = folder / "receipt.tsr", folder / "trust.pem"
        rsp.write_bytes(_read_limited(receipt))
        ca.write_bytes(_read_limited(trusted_ca))
        empty = folder / "empty-ca"
        empty.mkdir()
        # Read time from the same bytes subsequently subjected to signature and digest checks.
        # Windows OpenSSL ends lines with CRLF; normalise so the ``$`` anchors below match.
        info = _openssl("-reply", "-in", str(rsp), "-text").stdout.decode("ascii", errors="replace").replace("\r\n", "\n")
        stamp = re.search(r"^Time stamp: (.+) GMT$", info, re.M)
        accuracy = re.search(r"^Accuracy: (0x[0-9A-Fa-f]+|unspecified) seconds, "
                             r"(0x[0-9A-Fa-f]+|unspecified) millis, (0x[0-9A-Fa-f]+|unspecified) micros$", info, re.M)
        if not stamp or not accuracy or not re.search(r"^Hash Algorithm: sha256$", info, re.M):
            raise ValueError("missing UTC time, SHA-256 imprint, or explicit time accuracy")
        fmt = "%b %d %H:%M:%S.%f %Y" if "." in stamp[1] else "%b %d %H:%M:%S %Y"
        signed_at = dt.datetime.strptime(stamp[1], fmt).replace(tzinfo=_UTC)
        seconds, millis, micros = (int(x, 16) if x != "unspecified" else 0 for x in accuracy.groups())
        delta = dt.timedelta(seconds=seconds, milliseconds=millis, microseconds=micros)
        _openssl("-verify", "-in", str(rsp), "-digest", _digest(manifest), "-CAfile", str(ca),
                 "-CApath", str(empty), "-attime", str(int(signed_at.timestamp())))
        return signed_at, signed_at + delta


def receipt_coverage(manifest: bytes, receipt: Path, trusted_ca: Path, rows: Mapping, *, ai: str, day: str) -> dict:
    """Separate authenticated pre-kickoff rows from late and unmatched ones."""
    report: dict = {"attempted": len(rows), "eligible": [], "late": [], "unmatched": [],
                    "receipt_valid": False, "signed_utc": None}
    try:
        if not manifest or len(manifest) > _LIMIT:
            return report
        doc = json.loads(manifest)
        if not isinstance(doc, dict) or doc.get("format") != "quantfoot-timestamp-v1" or doc.get("ai") != ai or doc.get("day") != day:
            return report
        salt, recorded = doc.get("salt"), doc.get("rows")
        if not isinstance(salt, str) or not re.fullmatch(r"[0-9a-f]{64}", salt) or not isinstance(recorded, dict):
            return report
        signed, latest = _verified_bounds(manifest, receipt, trusted_ca)
        if signed > dt.datetime.now(_UTC):
            return report
    except (OSError, ValueError, OverflowError, subprocess.SubprocessError):
        return report
    report.update(receipt_valid=True, signed_utc=signed.isoformat())
    for code, row in sorted((str(k), v) for k, v in rows.items()):
        kickoff = aware_timestamp(row.get("kickoff_iso"))
        if not kickoff or str(row.get("nesine_kodu")) != code or recorded.get(code) != _commitment(row, salt):
            report["unmatched"].append(code)
        elif latest >= kickoff:
            report["late"].append(code)
        else:
            report["eligible"].append(code)
    return report
