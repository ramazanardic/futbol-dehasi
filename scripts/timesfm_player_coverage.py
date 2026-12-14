"""Audit verified post-match player evidence before any player forecasting. No fetching or inference."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from pathlib import Path
import json

from quantfoot.evaluation.ileri_kayit import Ledger
from quantfoot.data.fixture_scope import excluded
from timesfm_forward import utc
from timesfm_shadow import LEAGUES

FIELDS=("goals","assists","shots","shots_on_target","passes","accurate_passes","saves","yellows","reds","minutes")


def audit(ledger):
    preds,results=ledger.read_canonical("tahminler","sonuclar")
    by_id={r["id"]:r for r in preds}
    counts=Counter()
    coverage=Counter()
    players=defaultdict(set)
    dates=defaultdict(set)
    leagues=defaultdict(Counter)
    seen=set()
    for r in results:
        t=by_id.get(r["id"])
        if not t or t.get("lig") not in LEAGUES or excluded(t) or r.get("result_conflict"):
            continue
        try:
            if utc(r["kickoff_utc"])!=utc(t["kickoff_utc"]) or utc(r["kayit_utc"])<=utc(t["kickoff_utc"]):
                continue
        except (ValueError,TypeError,KeyError):
            continue
        event=r.get("espn_event")
        if not event:
            continue
        counts["espn_results"]+=1
        perf=r.get("gecmis_performans") or {}
        if perf.get("kaynak")!="ESPN" or str(perf.get("espn_event"))!=str(event):
            continue
        try:
            if utc(perf["gozlem_utc"])<=utc(t["kickoff_utc"]):
                continue
        except (ValueError,TypeError,KeyError):
            continue
        counts["verified_performance_matches"]+=1
        facts=perf.get("players")
        if not isinstance(facts,list):
            continue
        match_fields=set()
        for person in facts:
            if not isinstance(person,dict):
                continue
            pid,team,side=person.get("id"),person.get("team_id"),person.get("side")
            if not all(isinstance(x,str) and x.isascii() and x.isdecimal() for x in (pid,team)) or side not in ("home","away"):
                continue
            if (event,pid) in seen:
                continue
            seen.add((event,pid))
            stats=person.get("stats") or {}
            counts["player_match_rows"]+=1
            for f in FIELDS:
                v=stats.get(f)
                if type(v) is int and v>=0:
                    coverage[f]+=1
                    match_fields.add(f)
                    players[f].add(pid)
                    dates[f,pid].add(str(t["kickoff_utc"])[:10])
                    leagues[t["lig"]][f]+=1
        for f in match_fields:
            counts["matches_with_"+f]+=1
    fields={f:{"observations":coverage[f],"players":len(players[f]),
               "players_with_8_distinct_match_days":sum(len(dates[f,p])>=8 for p in players[f]),
               "players_with_24_distinct_match_days":sum(len(dates[f,p])>=24 for p in players[f]),
               "matches":counts["matches_with_"+f]} for f in FIELDS}
    return {"status":"coverage_only","counts":dict(counts),"fields":fields,
            "league_observations":{k:dict(v) for k,v in leagues.items()},
            "blockers":["Player participation before kickoff not verified by this audit.",
                        "Actual participants cannot define the pre-match candidate universe.",
                        "No player model fitted; no missing counts interpreted as zero.",
                        "Goal-minute event timing not collected by existing player records."]}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ledger",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    result=audit(Ledger(a.ledger))
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps(result,indent=2,allow_nan=False))


if __name__=="__main__":
    main()
