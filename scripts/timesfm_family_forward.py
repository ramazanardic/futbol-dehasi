"""Separate forward protocol for representative 20-family probability research."""
from __future__ import annotations

import argparse
from datetime import date, datetime, timezone
import json
import os
from pathlib import Path
import subprocess

from quantfoot.data.fixture_scope import excluded
from quantfoot.evaluation.ileri_kayit import Ledger
from quantfoot.models.timesfm_signal import CHECKPOINT, REVISION, TimesFMBackend
from timesfm_family_research import archive, History, forecast, actuals, score_rows, WEIGHT
from timesfm_forward import (MIN_LEAD, MIN_START, fixtures, utc, key, digest, fetch_prior_artifacts,
                             verified_scores)
from timesfm_shadow import LEAGUES, nonnegative_int

PROTOCOL="timesfm-families-forward-v2"


def record(data, output, *, clock=lambda:datetime.now(timezone.utc)):
    now=clock()
    if now<MIN_START:
        raise ValueError("Protocol not started")
    refs=data/"global_odds/latest/references.json"
    csv=data/"matches.csv"
    planned=fixtures(json.loads(refs.read_text())["references"],now)
    histories={}
    backend=TimesFMBackend(context=64)
    rows=[]
    skipped=0
    for r in planned:
        league=r["league"]
        ko=utc(r["kickoff_utc"])
        if clock()+MIN_LEAD>ko:
            skipped+=1
            continue
        if league not in histories:
            h=History()
            for _,home,away,v in archive(csv,league,now.date().isoformat()):
                h.add(home,away,v)
            histories[league]=h
        p=forecast(histories[league],r["home"],r["away"],backend)
        stamp=clock()
        if p and stamp+MIN_LEAD<=ko:
            rows.append(dict(r,recorded_utc=stamp.isoformat(),history_before=now.date().isoformat(),
                             probabilities=p))
        else:
            skipped+=1
    report={"protocol":PROTOCOL,"checkpoint":CHECKPOINT,"revision":REVISION,"weight":WEIGHT,
            "code_sha":os.environ.get("GITHUB_SHA"),
            "data_sha":subprocess.check_output(["git","-C",str(data.parent),"rev-parse","HEAD"],text=True).strip(),
            "input_sha256":{"archive":digest(csv),"fixtures":digest(refs)},
            "run_id":os.environ.get("GITHUB_RUN_ID"),"run_attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),
            "started_utc":now.isoformat(),"finished_utc":clock().isoformat(),
            "eligible":len(planned),"skipped":skipped,"predictions":rows}
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"eligible":len(planned),"recorded":len(rows),"skipped":skipped}))


def pair(v):
    if not isinstance(v,(tuple,list)) or len(v)!=2 or any(nonnegative_int(x) is None for x in v):
        return None
    return tuple(nonnegative_int(x) for x in v)


def result_values(ledger):
    """Accept scores from the verified existing ledger; missing stats are never zero."""
    scores=verified_scores(ledger)
    preds,results=ledger.read_canonical("tahminler","sonuclar")
    by_id={r["id"]:r for r in preds}
    out={}
    for r in results:
        t=by_id.get(r["id"])
        if not t or excluded(t) or r.get("result_conflict"):
            continue
        try:
            k=key(dict(t,league=t["lig"]))
            ft=pair(r.get("ft"))
            if k not in scores or scores[k]!=ft or utc(r["kickoff_utc"])!=utc(t["kickoff_utc"]):
                continue
            if utc(r["kayit_utc"])<=utc(t["kickoff_utc"]):
                continue
        except (ValueError,KeyError,TypeError):
            continue
        ht=pair(r.get("ht"))
        v={}
        if ht is not None and all(x<=y for x,y in zip(ht,ft)):
            v.update(h1=ht,h2=tuple(y-x for x,y in zip(ht,ft)))
        stats=r.get("stats") or {}
        if stats.get("stats_regulation") is True:
            v["corners"]=pair(stats.get("corners"))
            yh,rd=pair(stats.get("yellows")),pair(stats.get("reds"))
            if yh is not None and rd is not None:
                v["cards"]=tuple(x+y for x,y in zip(yh,rd))
        out[k]=actuals(v)
    return out


def settle(reports, outcomes):
    first={}
    for report,created,aid in reports:
        if report.get("protocol")!=PROTOCOL or report.get("revision")!=REVISION or report.get("weight")!=WEIGHT:
            raise ValueError("Incorrect family protocol")
        for r in report["predictions"]:
            if excluded(r) or r["league"] not in LEAGUES:
                continue
            ko,recorded=utc(r["kickoff_utc"]),utc(r["recorded_utc"])
            if not MIN_START<=recorded<=created<=ko-MIN_LEAD:
                continue
            if date.fromisoformat(r["history_before"])>recorded.date():
                continue
            k=key(r)
            if k not in first or (created,aid)<first[k][:2]:
                first[k]=(created,aid,r)
    rows=[(utc(r["kickoff_utc"]).date().isoformat(),r["probabilities"],outcomes[k])
          for k,(_,_,r) in first.items() if k in outcomes]
    return {"protocol":PROTOCOL,"unique_pre_match":len(first),"matched_results":len(rows),
            "families":score_rows(rows),"status":"research_only",
            "note":"One frozen record per fixture; no production approval, no odds or ROI."}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--settle",action="store_true")
    a=p.parse_args()
    if not a.settle:
        record(a.data,a.output)
        return
    reports,problems=fetch_prior_artifacts(os.environ["GITHUB_REPOSITORY"],os.environ["GH_TOKEN"],
                                         os.environ["GITHUB_RUN_ID"])
    compatible=[r for r in reports if r[0].get("protocol")==PROTOCOL]
    result=settle(compatible,result_values(Ledger(a.data/"ileri_kayit")))
    result["other_protocol_artifacts"]=len(reports)-len(compatible)
    result.update(artifacts_read=len(reports),artifact_problems=problems,complete_artifact_scan=not problems)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="families"},indent=2))
    print(json.dumps([{k:v for k,v in f.items() if k!="markets"} for f in result["families"]],ensure_ascii=False))


if __name__=="__main__":
    main()
