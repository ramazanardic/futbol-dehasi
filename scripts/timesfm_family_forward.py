"""Separate forward protocol for representative 20-family probability research."""
from __future__ import annotations

import argparse
from datetime import date, datetime, timedelta, timezone
from collections import Counter, defaultdict
import json
import os
from pathlib import Path
import subprocess

from quantfoot.data.fixture_scope import excluded
from quantfoot.data.fixture_identity import fixture_similarity
from quantfoot.evaluation.ileri_kayit import Ledger
from quantfoot.models.timesfm_signal import CHECKPOINT, REVISION, TimesFMBackend
from timesfm_family_research import archive, History, forecast, actuals, score_rows, WEIGHT
from timesfm_forward import (MIN_LEAD, MIN_START, HORIZON, utc, key, digest, fetch_prior_artifacts)
from timesfm_shadow import LEAGUES, nonnegative_int

PROTOCOL="timesfm-families-forward-v3"


def plan_fixtures(refs, ledger, now):
    """Use fresh, league-coded existing pre-match records; never use stale odds as inputs.

    Preserve ledger identity for settlement. Older league-coded reference rows may
    corroborate historical archive spelling only, with exact kickoff and ordered teams.
    """
    counts=Counter()
    prior=ledger.read_canonical("tahminler")[0]
    old_names=defaultdict(list)
    for r in refs:
        if r.get("league") not in LEAGUES or excluded(r):
            counts["reference_uncoded_or_excluded"]+=1
            continue
        try:
            ko=utc(r["kickoff_utc"])
            seen=utc(r["fetched_utc"])
            if not now+MIN_LEAD<=ko<=now+HORIZON:
                continue
            if not now-timedelta(hours=24)<=seen<=now:
                counts["reference_not_fresh"]+=1
            if seen<=now:
                old_names[r["league"],ko].append(r)
        except (KeyError,ValueError,TypeError):
            counts["reference_invalid"]+=1
    planned={}
    conflict=set()
    for t in prior:
        lg=t.get("lig")
        if lg not in LEAGUES or excluded(t):
            continue
        try:
            ko,seen,recorded=(utc(t[k]) for k in ("kickoff_utc","fetched_utc","kayit_utc"))
            if not now+MIN_LEAD<=ko<=now+HORIZON:
                continue
            if not now-timedelta(hours=24)<=seen<=recorded<=now:
                counts["ledger_not_fresh"]+=1
                continue
            home,away=t["home"],t["away"]
            if not all(isinstance(x,str) and x.strip() for x in (home,away)) or home==away:
                continue
            ident=(lg,home,away,ko.date())
            row=dict(league=lg,home=home,away=away,kickoff_utc=ko.isoformat(),
                     fetched_utc=seen.isoformat(),ledger_id=t["id"],fixture_source="canonical_prematch_ledger")
            candidates={(r["home"],r["away"]) for r in old_names[lg,ko]
                        if fixture_similarity(home,r["home"])>=.88 and fixture_similarity(away,r["away"])>=.88}
            if len(candidates)==1:
                row["corroborated_names"]=list(next(iter(candidates)))
            elif len(candidates)>1:
                counts["ambiguous_reference_names"]+=1
            if ident in planned and (planned[ident]["kickoff_utc"]!=row["kickoff_utc"] or
                                      planned[ident]["ledger_id"]!=row["ledger_id"]):
                conflict.add(ident)
            if ident not in planned or seen>utc(planned[ident]["fetched_utc"]):
                planned[ident]=row
        except (KeyError,ValueError,TypeError):
            counts["ledger_invalid"]+=1
    counts["conflicting_fixtures"]=len(conflict)
    rows=[r for k,r in sorted(planned.items()) if k not in conflict]
    counts["eligible_ledger_fixtures"]=len(rows)
    return rows,dict(counts)


def archive_names(row, names):
    def resolve(name):
        if name in names:
            return name
        hits=[n for n in names if fixture_similarity(name,n)==1.]
        return hits[0] if len(hits)==1 else None
    h,a=resolve(row["home"]),resolve(row["away"])
    if h and a and h!=a:
        return h,a
    # Match older reference spellings only when the exact dated fixture was
    # independently corroborated above; no fuzzy mapping of arbitrary teams.
    if row.get("corroborated_names"):
        h,a=map(resolve,row["corroborated_names"])
        if h and a and h!=a:
            return h,a
    return None


def record(data, output, *, clock=lambda:datetime.now(timezone.utc)):
    now=clock()
    if now<MIN_START:
        raise ValueError("Protocol not started")
    refs=data/"global_odds/latest/references.json"
    csv=data/"matches.csv"
    planned,audit=plan_fixtures(json.loads(refs.read_text())["references"],Ledger(data/"ileri_kayit"),now)
    reject=Counter()
    histories={}
    backend=TimesFMBackend(context=64)
    rows=[]
    skipped=0
    for r in planned:
        league=r["league"]
        ko=utc(r["kickoff_utc"])
        if clock()+MIN_LEAD>ko:
            skipped+=1
            reject["too_late"]+=1
            continue
        if league not in histories:
            h=History()
            names=set()
            for _,home,away,v in archive(csv,league,now.date().isoformat()):
                h.add(home,away,v)
                names.update((home,away))
            histories[league]=(h,names)
        history,names=histories[league]
        mapped=archive_names(r,names)
        if mapped is None:
            reject["unmapped_team_identity"]+=1
            skipped+=1
            continue
        p=forecast(history,*mapped,backend)
        stamp=clock()
        if p and stamp+MIN_LEAD<=ko:
            rows.append(dict(r,recorded_utc=stamp.isoformat(),history_before=now.date().isoformat(),
                             archive_home=mapped[0],archive_away=mapped[1],probabilities=p))
        else:
            skipped+=1
            reject["history_missing_or_late"]+=1
    report={"protocol":PROTOCOL,"checkpoint":CHECKPOINT,"revision":REVISION,"weight":WEIGHT,
            "code_sha":os.environ.get("GITHUB_SHA"),
            "data_sha":subprocess.check_output(["git","-C",str(data.parent),"rev-parse","HEAD"],text=True).strip(),
            "input_sha256":{"archive":digest(csv),"fixtures":digest(refs)},
            "run_id":os.environ.get("GITHUB_RUN_ID"),"run_attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),
            "started_utc":now.isoformat(),"finished_utc":clock().isoformat(),
            "eligible":len(planned),"skipped":skipped,"fixture_audit":audit,"rejections":dict(reject),"predictions":rows}
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"eligible":len(planned),"recorded":len(rows),"skipped":skipped,"fixture_audit":audit,"rejections":dict(reject)}))


def pair(v):
    if not isinstance(v,(tuple,list)) or len(v)!=2 or any(nonnegative_int(x) is None for x in v):
        return None
    return tuple(nonnegative_int(x) for x in v)


def result_values(ledger):
    """Verify each result row, reject conflicting observations instead of overwriting."""
    preds,results=ledger.read_canonical("tahminler","sonuclar")
    by_id={r["id"]:r for r in preds}
    accepted=defaultdict(lambda:defaultdict(set))
    scores=defaultdict(set)
    for r in results:
        t=by_id.get(r["id"])
        if not t or excluded(t) or excluded(r) or r.get("result_conflict"):
            continue
        if not (r.get("espn_event") or r.get("livescore_event")):
            continue
        try:
            k=key(dict(t,league=t["lig"]))
            ft=pair(r.get("ft"))
            if ft is None or utc(r["kickoff_utc"])!=utc(t["kickoff_utc"]):
                continue
            if utc(r["kayit_utc"])<=utc(t["kickoff_utc"]):
                continue
        except (ValueError,KeyError,TypeError):
            continue
        # The ledger stores verified regulation scores. Counts require explicit FT.
        scores[k].add(ft)
        ht=pair(r.get("ht"))
        if ht is not None and all(x<=y for x,y in zip(ht,ft)):
            accepted[k]["ht"].add(ht)
        stats=r.get("stats") or {}
        if stats.get("stats_regulation") is True and stats.get("status")=="FT":
            corners=pair(stats.get("corners"))
            if corners is not None:
                accepted[k]["corners"].add(corners)
            yh,rd=pair(stats.get("yellows")),pair(stats.get("reds"))
            if yh is not None and rd is not None:
                accepted[k]["cards"].add(tuple(x+y for x,y in zip(yh,rd)))
    out={}
    for k,ft_set in scores.items():
        if len(ft_set)!=1:
            continue
        ft=next(iter(ft_set))
        facts={name:next(iter(v)) for name,v in accepted[k].items() if len(v)==1}
        ht=facts.pop("ht",None)
        if ht is not None and all(x<=y for x,y in zip(ht,ft)):
            facts.update(h1=ht,h2=tuple(y-x for x,y in zip(ht,ft)))
        out[k]=actuals(facts)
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
