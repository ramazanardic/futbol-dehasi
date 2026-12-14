"""Read archived evidence after Actions retention expires.

Validate exact ZIP bytes, saved server metadata, pinned model and policy,
and regulation outcomes from the current ledger. The archive is repository
controlled: a final independent provenance/completeness review is required.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path

from light_meta_archive import MODEL_SHA, SEED_ARTIFACT, SEED_RUN, verified_zip
from light_meta_forward import POLICY_SHA, POLICY_PUBLISHED, PROTOCOL
from meta_v3_prospective import MIN_START, validate_row, settle
from timesfm_forward import utc
from timesfm_family_forward import result_values
from quantfoot.evaluation.ileri_kayit import Ledger


def read_archive(root):
    policy=(root/"policy.json").read_bytes()
    meta=json.loads((root/"policy-source.json").read_text())
    if (sha256(policy).hexdigest()!=POLICY_SHA or meta["id"]!=SEED_ARTIFACT
        or meta["workflow_run"]["id"]!=SEED_RUN
        or utc(meta["created_at"])!=utc(POLICY_PUBLISHED)
        or verified_zip((root/"policy-source.zip").read_bytes(),meta,"policy.json")!=policy):
        raise ValueError("Archived policy identity mismatch")
    reports=[];seen=set()
    for path in sorted((root/"records").glob("*")):
        if not path.is_dir():
            raise ValueError("Unexpected archive member")
        source=json.loads((path/"source.json").read_text())
        artifact,run=source["artifact"],source["run"]
        rid,attempt,aid=run["id"],run["run_attempt"],artifact["id"]
        if (aid in seen or path.name!=f"{rid}-{attempt}-{aid}"
            or artifact["workflow_run"]["id"]!=rid
            or artifact["name"]!=f"timesfm-forward-record-{rid}-{attempt}"
            or run["head_branch"]!="research/timesfm-shadow"
            or artifact["workflow_run"]["head_sha"]!=run["head_sha"]):
            raise ValueError("Archive identity conflict")
        seen.add(aid)
        raw=verified_zip((path/"forward.zip").read_bytes(),artifact,"forward.json")
        if raw!=(path/"forward.json").read_bytes():
            raise ValueError("Archived JSON differs from verified ZIP")
        report=json.loads(raw)
        if (report.get("protocol")!=PROTOCOL or report.get("policy_sha256")!=POLICY_SHA
            or report.get("model_code_sha")!=MODEL_SHA or report.get("code_sha")!=run["head_sha"]
            or str(report.get("run_id"))!=str(rid) or str(report.get("run_attempt"))!=str(attempt)):
            raise ValueError("Archived model identity mismatch")
        created=utc(artifact["created_at"])
        if created<MIN_START:
            raise ValueError("Archive predates study")
        for row in report["predictions"]:
            validate_row(row,created,MIN_START)
            if not row["last_history"]<row["history_before"]:
                raise ValueError("Archive contains future history")
        reports.append((report,created,aid))
    return reports


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive",type=Path,required=True)
    p.add_argument("--data",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    reports=read_archive(a.archive/"light-meta-study-v1")
    result=settle(reports,result_values(Ledger(a.data/"ileri_kayit")),
                  policy_digest=POLICY_SHA,policy_published_utc=POLICY_PUBLISHED,
                  complete_artifact_scan=False,as_of=datetime.now(timezone.utc),
                  protocol=PROTOCOL,routes=("stat",))
    result.update(archive_integrity_verified=True,archived_artifacts=len(reports),
                  approval_blocker="Independent full-run inventory and provenance audit still required")
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,allow_nan=False,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="diagnostics"}))


if __name__=="__main__":
    main()
