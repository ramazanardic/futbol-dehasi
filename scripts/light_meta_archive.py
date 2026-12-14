"""Persist exact verified GitHub artifact bytes in an append-only research branch.

This is durable retention, not a tamper-proof third-party timestamp service.
The writer must check out only the dedicated archive branch and never force-push.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import zipfile

import requests

from light_meta_forward import POLICY_SHA, PROTOCOL
from meta_v3_prospective import validate_row, MIN_START
from timesfm_forward import utc

SEED_RUN=49306299685
SEED_ARTIFACT=16761321905
MODEL_SHA="9856fd7405256b4d88a81a234db5abffab7aca27"
ARCHIVE_BRANCH="research/light-meta-archive"


def put_once(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        if path.read_bytes()!=data:
            raise ValueError(f"Refusing to overwrite archived bytes: {path}")
    else:
        path.write_bytes(data)


def json_bytes(v):
    return (json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()


def verified_zip(raw,artifact,filename):
    if artifact.get("digest")!="sha256:"+sha256(raw).hexdigest():
        raise ValueError("Artifact digest mismatch")
    if len(raw)>20_000_000:
        raise ValueError("Artifact too large")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        if z.namelist()!=[filename]:
            raise ValueError("Unexpected artifact contents")
        info=z.getinfo(filename)
        if info.file_size>40_000_000:
            raise ValueError("Artifact member too large")
        return z.read(info)


def archive_policy(root,raw,artifact):
    if artifact["id"]!=SEED_ARTIFACT or artifact["workflow_run"]["id"]!=SEED_RUN:
        raise ValueError("Seed artifact identity mismatch")
    data=verified_zip(raw,artifact,"policy.json")
    if sha256(data).hexdigest()!=POLICY_SHA:
        raise ValueError("Seed content hash mismatch")
    put_once(root/"policy.json",data)
    put_once(root/"policy-source.zip",raw)
    # Only stable server fields, not mutable expiry/status metadata.
    put_once(root/"policy-source.json",json_bytes({k:artifact[k] for k in ("id","name","created_at","digest","workflow_run")}))


def archive_record(root,raw,artifact,run):
    rid=run["id"]
    attempt=run["run_attempt"]
    if artifact["workflow_run"]["id"]!=rid or artifact["name"]!=f"timesfm-forward-record-{rid}-{attempt}":
        raise ValueError("Artifact run identity mismatch")
    data=verified_zip(raw,artifact,"forward.json")
    report=json.loads(data)
    if (report.get("protocol")!=PROTOCOL or report.get("policy_sha256")!=POLICY_SHA
        or report.get("model_code_sha")!=MODEL_SHA or report.get("code_sha")!=run["head_sha"]
        or str(report.get("run_id"))!=str(rid) or str(report.get("run_attempt"))!=str(attempt)):
        raise ValueError("Unexpected frozen protocol or run identity")
    created=utc(artifact["created_at"])
    if created<MIN_START:
        raise ValueError("Artifact predates registered study")
    # Reject the complete batch if any forecast missed its upload deadline.
    for row in report["predictions"]:
        validate_row(row,created,MIN_START)
        if not row["last_history"]<row["history_before"]:
            raise ValueError("History cutoff violation")
    prefix=root/"records"/f"{rid}-{attempt}-{artifact['id']}"
    put_once(prefix/"forward.zip",raw)
    put_once(prefix/"forward.json",data)
    put_once(prefix/"source.json",json_bytes({"artifact":{k:artifact[k] for k in ("id","name","created_at","digest","workflow_run")},
             "run":{k:run[k] for k in ("id","run_attempt","head_sha","head_branch","workflow_id")}}))
    return len(report["predictions"])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive",type=Path,required=True)
    p.add_argument("--record",action="store_true")
    a=p.parse_args()
    root=a.archive/"light-meta-study-v1"
    repo=os.environ["GITHUB_REPOSITORY"]
    session=requests.Session()
    session.headers.update({"Authorization":"Bearer "+os.environ["GH_TOKEN"],
                            "Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"})
    base=f"https://api.github.com/repos/{repo}"
    def get(path,**kw):
        r=session.get(base+path,timeout=90,**kw);r.raise_for_status();return r
    def download(aid):
        artifact=get(f"/actions/artifacts/{aid}").json()
        raw=get(f"/actions/artifacts/{aid}/zip").content
        return raw,artifact
    if (root/"policy.json").exists():
        if sha256((root/"policy.json").read_bytes()).hexdigest()!=POLICY_SHA:
            raise ValueError("Archived policy changed")
    else:
        archive_policy(root,*download(SEED_ARTIFACT))
    count=None
    if a.record:
        run=get(f"/actions/runs/{os.environ['GITHUB_RUN_ID']}").json()
        if run["head_branch"]!="research/timesfm-shadow":
            raise ValueError("Unexpected source branch")
        # One record artifact expected for this exact run attempt.
        name=f"timesfm-forward-record-{run['id']}-{run['run_attempt']}"
        artifacts=get(f"/actions/runs/{run['id']}/artifacts",params={"per_page":100,"name":name}).json()["artifacts"]
        found=[x for x in artifacts if x["name"]==name and not x["expired"]]
        if len(found)!=1:
            raise ValueError("Missing/ambiguous record artifact")
        count=archive_record(root,*download(found[0]["id"]),run)
    print(json.dumps(dict(policy_sha256=POLICY_SHA,archived_record_count=count,archive_branch=ARCHIVE_BRANCH)))


if __name__=="__main__":
    main()
