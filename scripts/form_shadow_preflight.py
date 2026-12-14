"""Read-only provenance check for downloaded form-shadow Actions artifacts."""

from datetime import date, datetime, timedelta
from hashlib import sha256
from io import BytesIO
import json
from zipfile import ZipFile
from zoneinfo import ZoneInfo


def preflight(archive: bytes, metadata: dict, expected_head: str, earliest_actual_kickoff: datetime) -> int:
    """Return eligible row count, not a settlement or a performance result.

    Fetch metadata from GitHub's authenticated API; do not take it from the
    archive. Confirm actual fixture identities and kickoffs separately.
    """
    if metadata["name"] != "form-prospective" or metadata.get("expired"):
        raise ValueError("not an available form prospective artifact")
    run = metadata["workflow_run"]
    if run["head_branch"] != "research/form-model-shadow" or run["head_sha"] != expected_head:
        raise ValueError("unexpected workflow head")
    if metadata["digest"] != "sha256:" + sha256(archive).hexdigest():
        raise ValueError("artifact digest mismatch")
    with ZipFile(BytesIO(archive)) as z:
        member = z.getinfo("form-prospective.json")
        if member.file_size > 20_000_000:
            raise ValueError("unexpected artifact size")
        payload = json.loads(z.read(member))
    if payload["kind"] != "prospective_shadow_v1" or payload["data_commit"] != expected_head:
        raise ValueError("unexpected forecast schema or data head")
    captured = datetime.fromisoformat(payload["captured_utc"])
    generated = datetime.fromisoformat(payload["generated_utc"])
    # GitHub metadata rounds artifact creation to whole seconds.
    uploaded = datetime.fromisoformat(metadata["created_at"]) + timedelta(seconds=1)
    if not captured <= generated < uploaded < earliest_actual_kickoff:
        raise ValueError("forecast was not verifiably published before actual kickoff")
    if date.fromisoformat(payload["history_end_exclusive"]) != captured.astimezone(ZoneInfo("Europe/London")).date():
        raise ValueError("unexpected history cutoff")
    rows = payload["predictions"]
    identities = set()
    for row in rows:
        kickoff = datetime.fromisoformat(row["kickoff_utc"])
        identity = (row["division"], row["home"], row["away"], kickoff)
        if identity in identities or not uploaded < kickoff:
            raise ValueError("duplicate or post-kickoff forecast")
        identities.add(identity)
    return len(rows)
