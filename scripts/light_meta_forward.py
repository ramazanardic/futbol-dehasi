"""Separate fixed-seed lightweight prospective pilot, no production writes."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess

from quantfoot.evaluation.ileri_kayit import Ledger
from light_meta_seed import State, load
from meta_v3_prospective import MARKETS, MODELS, MIN_START, LEAD, AGE, FIXED_END, validate_row, settle
from timesfm_family_forward import plan_fixtures, archive_names, result_values
from timesfm_forward import utc, digest, fetch_prior_artifacts

PROTOCOL="light-meta-forward-v1"
POLICY_SHA="6fa2199e46a67ccbdaace47fd618edc92d8a310df4d72f7e5f4a68946e70ea5c"
POLICY_PUBLISHED="2026-12-14T14:14:59Z"


def read_policy(path):
    if digest(path)!=POLICY_SHA:
        raise ValueError("Frozen policy SHA256 mismatch")
    return json.loads(path.read_text())


def record(data,policy,output,*,preview=False,clock=lambda:datetime.now(timezone.utc)):
    now=clock()
    if not preview and not MIN_START<=now<FIXED_END:
        raise ValueError("Outside registered forward window")
    cutoff=now.date().isoformat()
    csv=data/"matches.csv"
    refs=data/"global_odds/latest/references.json"
    exchange=data/"global_odds/latest/season_2627"
    ledger=Ledger(data/"ileri_kayit")
    planned,audit=plan_fixtures(json.loads(refs.read_text())["references"],ledger,now)
    states={};reject=Counter();predictions=[]
    exchange_hashes={}
    for r in planned:
        league=r["league"];ko=utc(r["kickoff_utc"])
        if ko>FIXED_END or clock()+LEAD>ko:
            reject["late_or_outside_study"]+=1;continue
        if league not in states:
            rows,source_audit=load(csv,exchange,league,end=cutoff)
            states[league]=State(rows,league,cutoff)
            f=exchange/f"{league}.csv"
            exchange_hashes[league]=digest(f) if f.exists() else None
        state=states[league]
        mapped=archive_names(r,state.names)
        if mapped is None:
            reject["unmapped_identity"]+=1;continue
        if any(state.history.series(*mapped,kind) is None for kind in ("h1","h2")):
            reject["insufficient_venue_history"]+=1;continue
        p=state.predict(*mapped,ko.date().isoformat(),policy)
        stamp=clock()
        if stamp+LEAD>ko or stamp-AGE>utc(r["fetched_utc"]):
            reject["late_or_stale_after_fit"]+=1;continue
        if not state.last_history<cutoff:
            raise ValueError("Future history")
        probs={model:{m:p[model][m] for m in MARKETS} for model in MODELS}
        row=dict(r,route="stat",recorded_utc=stamp.isoformat(),history_before=cutoff,
                 last_history=state.last_history,archive_home=mapped[0],archive_away=mapped[1],
                 training_n=state.training_n,weights=p["weights"],probabilities=probs)
        # Preview never becomes eligible, even if its clock is inside the study.
        if not preview:
            validate_row(row,stamp,MIN_START)
        predictions.append(row)
    report=dict(protocol="light-meta-preview-only" if preview else PROTOCOL,
                policy_sha256=POLICY_SHA,code_sha=os.environ.get("GITHUB_SHA"),
                model_code_sha=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
                data_sha=subprocess.check_output(["git","-C",str(data.parent),"rev-parse","HEAD"],text=True).strip(),
                run_id=os.environ.get("GITHUB_RUN_ID"),run_attempt=os.environ.get("GITHUB_RUN_ATTEMPT"),
                started_utc=now.isoformat(),finished_utc=clock().isoformat(),
                archive_sha256=digest(csv),references_sha256=digest(refs),exchange_hashes=exchange_hashes,
                eligible=len(planned),fixture_audit=audit,rejections=dict(reject),predictions=predictions)
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(report,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k!="predictions"}|{"predictions_count":len(predictions)}))


def score(data,output,expected_code):
    reports,problems=fetch_prior_artifacts(os.environ["GITHUB_REPOSITORY"],os.environ["GH_TOKEN"],
                                          os.environ["GITHUB_RUN_ID"])
    compatible=[]
    for report,created,aid in reports:
        if report.get("protocol")!=PROTOCOL:
            continue
        if report.get("model_code_sha")!=expected_code:
            problems.append(dict(artifact=aid,reason="Frozen model code mismatch"))
            continue
        compatible.append((report,created,aid))
    # Pilot retention is not sufficient for the fixed-end review. This explicit
    # blocker prevents a partial history from ever being presented as approval.
    result=settle(compatible,result_values(Ledger(data/"ileri_kayit")),
                  policy_digest=POLICY_SHA,policy_published_utc=POLICY_PUBLISHED,
                  complete_artifact_scan=False,as_of=datetime.now(timezone.utc),
                  protocol=PROTOCOL,routes=("stat",))
    result.update(artifacts_read=len(reports),artifact_problems=problems,
                  pilot_only=True,retention_blocker="Durable fixed-end archive not activated")
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,allow_nan=False,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="diagnostics"}))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data",type=Path,required=True)
    p.add_argument("--policy",type=Path)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--preview",action="store_true")
    p.add_argument("--settle",action="store_true")
    p.add_argument("--expected-code")
    a=p.parse_args()
    if a.settle:
        if not a.expected_code: p.error("--expected-code required")
        score(a.data,a.output,a.expected_code)
    else:
        if a.policy is None: p.error("--policy required")
        record(a.data,read_policy(a.policy),a.output,preview=a.preview)


if __name__=="__main__":
    main()
