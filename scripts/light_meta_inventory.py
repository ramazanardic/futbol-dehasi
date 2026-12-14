"""Cross-check recent prospective artifact inventory against the durable archive.

Diagnostic only. This is not the final independent provenance audit: GitHub may
remove old metadata, and an operator with repository write access can modify it.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path

import requests

from light_meta_archive_score import read_archive
from meta_v3_prospective import MIN_START
from timesfm_forward import utc


def compare_inventory(reports, artifacts, failed_records):
    archived={aid:(r,created) for r,created,aid in reports}
    live={a["id"]:a for a in artifacts}
    if len(live)!=len(artifacts):
        raise ValueError("Duplicate artifact identity")
    missing=sorted(set(live)-set(archived))
    mismatch=[]
    for aid,a in live.items():
        if aid not in archived:
            continue
        report,created=archived[aid]
        if (str(report["run_id"])!=str(a["run_id"])
            or str(report["run_attempt"])!=str(a["run_attempt"])
            or created!=utc(a["created_at"])
            or report["code_sha"]!=a["head_sha"]
            or a["digest"]!=a["archive_digest"]):
            mismatch.append(aid)
    return dict(missing_archive_ids=missing,metadata_mismatch_ids=sorted(mismatch),
                failed_record_runs=failed_records,checked_artifacts=len(live),
                recent_inventory_consistent=not (missing or mismatch or failed_records))


def inventory(root,reports,repo,token,current_run,now):
    session=requests.Session()
    session.headers.update({"Authorization":"Bearer "+token,
                            "Accept":"application/vnd.github+json",
                            "X-GitHub-Api-Version":"2022-11-28"})
    base=f"https://api.github.com/repos/{repo}"
    def get(path,**params):
        r=session.get(base+path,params=params,timeout=60)
        r.raise_for_status()
        return r.json()
    def pages(path,field,**params):
        out=[]
        for page in range(1,11):
            d=get(path,per_page=100,page=page,**params)
            if d.get("total_count",0)>1000:
                raise ValueError("Inventory API window exceeds 1000 objects")
            chunk=d[field]
            out.extend(chunk)
            if len(chunk)<100:
                return out
        raise ValueError("Inventory pagination not exhausted")
    current=get(f"/actions/runs/{current_run}")
    since=max(MIN_START,now-timedelta(days=7))
    if since>now:
        return dict(compare_inventory(reports,[],[]),window_start=since.isoformat(),
                    window_end=now.isoformat(),runs_checked=0,not_started=True)
    all_runs=pages(f"/actions/workflows/{current['workflow_id']}/runs","workflow_runs",
                   branch="research/timesfm-shadow",created=f">={since.isoformat()}")
    artifacts=[];failed=[];checked=0
    for run in all_runs:
        rid=run["id"]
        if rid!=int(current_run) and run["status"]!="completed":
            continue
        if run["head_branch"]!="research/timesfm-shadow":
            raise ValueError("Unexpected run branch")
        checked+=1
        run_artifacts=pages(f"/actions/runs/{rid}/artifacts","artifacts")
        by_attempt={}
        for a in run_artifacts:
            prefix=f"timesfm-forward-record-{rid}-"
            if not a["name"].startswith(prefix):
                continue
            attempt=int(a["name"][len(prefix):])
            if attempt in by_attempt:
                raise ValueError("Ambiguous record artifact")
            by_attempt[attempt]=a
            source=root/"records"/f"{rid}-{attempt}-{a['id']}"/"source.json"
            archived_digest=None
            if source.is_file():
                archived_digest=json.loads(source.read_text())["artifact"]["digest"]
            artifacts.append(dict(id=a["id"],run_id=rid,run_attempt=attempt,
                                  created_at=a["created_at"],head_sha=run["head_sha"],
                                  digest=a.get("digest"),archive_digest=archived_digest))
        # Detect attempted recordings with no artifact, including failed uploads.
        for attempt in range(1,int(run["run_attempt"])+1):
            jobs=pages(f"/actions/runs/{rid}/attempts/{attempt}/jobs","jobs")
            for job in jobs:
                if job["name"]!="pilot":
                    continue
                steps=[s for s in job.get("steps",[]) if s["name"]=="Prospective pilot record"]
                if any(s.get("conclusion") not in ("skipped",None) for s in steps) and attempt not in by_attempt:
                    failed.append(dict(run_id=rid,attempt=attempt,reason="record step attempted without artifact"))
    return dict(compare_inventory(reports,artifacts,failed),window_start=since.isoformat(),
                window_end=now.isoformat(),runs_checked=checked,not_started=False)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    root=a.archive/"light-meta-study-v1"
    result=inventory(root,read_archive(root),os.environ["GITHUB_REPOSITORY"],
                     os.environ["GH_TOKEN"],os.environ["GITHUB_RUN_ID"],datetime.now(timezone.utc))
    result["final_independent_review_required"]=True
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,allow_nan=False,indent=2)+"\n")
    print(json.dumps(result,allow_nan=False))
    if not result["recent_inventory_consistent"]:
        raise SystemExit("Prospective inventory discrepancy")


if __name__=="__main__":
    main()
