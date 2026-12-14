"""Audit an existing Football-Data snapshot; short-history zero-shot diagnostic, no training or downloads."""
from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import date
import hashlib
import json
import math
from pathlib import Path
from statistics import fmean

import pandas as pd

from quantfoot.data.fixture_scope import excluded
from quantfoot.models.timesfm_signal import CHECKPOINT, REVISION, TimesFMBackend, forecast_signal
from timesfm_shadow import LEAGUES, candidate, blend, losses, block_intervals, nonnegative_int
from timesfm_weight_research import read_rows

CUTOFF = "2026-12-14"
MINIMUM = 8
CONTEXT = 12


def finite_pair(h, a):
    try:
        x, y = float(h), float(a)
    except (TypeError, ValueError):
        return None
    return (x, y) if all(math.isfinite(v) and 0 <= v <= 15 for v in (x, y)) else None


def load_snapshot(root, *, cutoff=CUTOFF):
    index = defaultdict(dict)
    conflicts = defaultdict(set)
    provenance = []
    for path in sorted(root.glob("season_*/*.csv")):
        league = path.stem
        if league not in LEAGUES:
            continue
        f = pd.read_csv(path, encoding="latin-1", low_memory=False)
        if not {"Date","HomeTeam","AwayTeam","FTHG","FTAG","HxG","AxG"} <= set(f.columns):
            continue
        provenance.append({"file":str(path),"sha256":hashlib.sha256(path.read_bytes()).hexdigest()})
        f["_day"] = pd.to_datetime(f.Date, dayfirst=True, errors="coerce").dt.strftime("%Y-%m-%d")
        for r in f.to_dict("records"):
            if pd.isna(r["_day"]) or r["_day"] >= cutoff or excluded(r):
                continue
            if pd.isna(r["HomeTeam"]) or pd.isna(r["AwayTeam"]):
                continue
            home, away = str(r["HomeTeam"]).strip(), str(r["AwayTeam"]).strip()
            hg, ag = nonnegative_int(r["FTHG"]), nonnegative_int(r["FTAG"])
            if not home or not away or home == away or hg is None or ag is None:
                continue
            k = (r["_day"], home, away)
            item = (hg, ag, finite_pair(r["HxG"], r["AxG"]))
            if k in index[league] and index[league][k] != item:
                conflicts[league].add(k)
            index[league][k] = item
    for league, keys in conflicts.items():
        for k in keys:
            index[league].pop(k, None)
    return index, {k:len(v) for k,v in conflicts.items()}, provenance


def series_before(rows, home, away, cutoff, *, venue=False, minimum=MINIMUM, context=CONTEXT):
    """Consecutive played fixtures; missing xG blocks a series, never compressed or filled."""
    lists = [[],[],[],[]]
    for (day,h,a), (_,_,xg) in sorted(rows.items()):
        if day >= cutoff:
            break
        hx,ax = xg if xg is not None else (None,None)
        if h==home:
            lists[0].append(hx)
            lists[3].append(ax)
        elif not venue and a==home:
            lists[0].append(ax)
            lists[3].append(hx)
        if a==away:
            lists[1].append(hx)
            lists[2].append(ax)
        elif not venue and h==away:
            lists[1].append(ax)
            lists[2].append(hx)
    # Require a contiguous recent run, up to context; do not bridge missing games.
    out=[]
    for seq in lists:
        seq=seq[-context:]
        last_missing=max((i for i,x in enumerate(seq) if x is None),default=-1)
        seq=seq[last_missing+1:]
        if len(seq)<minimum:
            return None
        out.append(seq)
    return out


def diagnostic(rows, predictions, backend):
    metrics=defaultdict(lambda: defaultdict(list))
    blocks=defaultdict(lambda: defaultdict(list))
    counts=defaultdict(int)
    dates=[]
    for r in predictions:
        counts["archive_predictions"]+=1
        day,home,away=r["date"],r["home"],r["away"]
        k=(day,home,away)
        if k not in rows:
            counts["missing_fixture"]+=1
            continue
        hg,ag,_=rows[k]
        if [hg,ag]!=r["goals"]:
            counts["score_mismatch"]+=1
            continue
        counts["matched_fixture"]+=1
        if series_before(rows,home,away,day,venue=True,minimum=24,context=64) is not None:
            counts["original_24_venue_ready"]+=1
        seq=series_before(rows,home,away,day)
        if seq is None:
            counts["short_history_unavailable"]+=1
            continue
        counts["evaluated"]+=1
        dates.append(day)
        base=r["probabilities"]["baseline"]
        signal=forecast_signal(seq,backend,target="xg")
        fm=candidate(signal.home_rate,signal.away_rate)
        avg=candidate(fmean([fmean(seq[0]),fmean(seq[1])]), fmean([fmean(seq[2]),fmean(seq[3])]))
        forecasts={"baseline":base,"fd_xg_timesfm":fm,"fd_xg_mean":avg,
                   "baseline_plus_fd_xg_timesfm":blend(base,fm),"baseline_plus_fd_xg_mean":blend(base,avg),
                   "baseline_plus_goal_timesfm":r["probabilities"]["baseline_plus_timesfm"]}
        scored={name:losses(p,hg,ag) for name,p in forecasts.items()}
        week=date.fromisoformat(day).isocalendar()[:2]
        for name, values in scored.items():
            for metric,value in values.items():
                metrics[name][metric].append(value)
        for other in ("baseline","baseline_plus_fd_xg_mean","baseline_plus_goal_timesfm"):
            for metric,value in scored["baseline_plus_fd_xg_timesfm"].items():
                blocks[other][week,metric].append(value-scored[other][metric])
    return {"counts":dict(counts),"first_eval":min(dates,default=None),"last_eval":max(dates,default=None),
            "metrics":{m:{k:fmean(v) for k,v in vals.items()} for m,vals in metrics.items()},
            "paired_ci":{m:block_intervals(v) for m,v in blocks.items()}}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input",type=Path,required=True)
    ap.add_argument("--root",type=Path,default=Path("data/global_odds/latest"))
    ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--league",choices=LEAGUES,required=True)
    args=ap.parse_args()
    index,conflicts,provenance=load_snapshot(args.root)
    rows=index[args.league]
    valid=[k[0] for k,v in rows.items() if v[2] is not None]
    source={"played_rows":len(rows),"xg_rows":len(valid),"first_xg":min(valid,default=None),
            "last_xg":max(valid,default=None),"conflicts":conflicts.get(args.league,0)}
    predictions=read_rows(args.input/f"{args.league}-goals-evaluation.jsonl",False)
    result=diagnostic(rows,predictions,TimesFMBackend(context=64))
    report={"league":args.league,"source":"football-data.co.uk HxG/AxG (provider/model not specified)",
            "source_coverage":source,"input_files":[f for f in provenance if Path(f["file"]).stem==args.league],
            "checkpoint":CHECKPOINT,"revision":REVISION,"context":CONTEXT,"backend_context":64,"minimum":MINIMUM,"weight":.15,
            "status":"exploratory_only","caveats":["Existing local snapshot only; no download or data training.",
            "All-venue sequence; fixed weights; same already-viewed evaluation period, not a blind test.",
            "Date-only cutoff, source publication time not certified. No mixing with Understat.",
            "Match xG is an historical input only; current match result used for verification and scoring only."],**result}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps(report,indent=2,allow_nan=False))


if __name__=="__main__":
    main()
