"""Paired research comparison with the existing closing and half engines, not production changes."""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path

import numpy as np
import pandas as pd

from quantfoot.data.fixture_scope import excluded
from quantfoot.models import kapanis_motoru as km, yari_motoru as ym
from timesfm_shadow import LEAGUES
from timesfm_weight_research import read_rows, evaluate, PAIRS, paired_interval, probabilities, loss, outcome


def valid_odds(values):
    try:
        a = np.asarray(values, dtype=float)
        return bool(np.isfinite(a).all() and (a > 1).all() and .97 <= (1/a).sum() <= 1.12)
    except (ValueError, TypeError):
        return False


def key(r):
    return (str(r["date"])[:10], str(r["home"]), str(r["away"]))


def half_valid(f):
    try:
        h,a,hh,ha = (float(f[k]) for k in ("FTHome","FTAway","HTHome","HTAway"))
        return all(np.isfinite(v) and v >= 0 and v.is_integer() for v in (h,a,hh,ha)) and hh <= h and ha <= a
    except (ValueError, TypeError, KeyError):
        return False


def load_archive(path):
    d = pd.read_csv(path, low_memory=False)
    d = d[d.Division.isin(LEAGUES) & (d.MatchDate >= "2019-07-01") & (d.MatchDate < "2026-12-14")]
    index = defaultdict(dict)
    for f in d.to_dict("records"):
        if excluded(f):
            continue
        k=(str(f["MatchDate"])[:10],str(f["HomeTeam"]),str(f["AwayTeam"]))
        lg=f["Division"]
        if k in index[lg]:
            raise ValueError(f"Duplicate archive match {lg} {k}")
        index[lg][k]=f
    return index


def exchange_index(root):
    """Explicit Betfair Exchange closing columns only; never relabel a source."""
    index = defaultdict(dict)
    xg_audit = []
    for path in sorted(root.glob("season_*/*.csv")):
        league = path.stem
        if league not in LEAGUES:
            continue
        frame = pd.read_csv(path, low_memory=False, encoding="latin-1")
        required = {"Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG"}
        if not required <= set(frame.columns):
            continue
        dates = pd.to_datetime(frame.Date, dayfirst=True, errors="coerce")
        frame = frame.assign(_day=dates.dt.strftime("%Y-%m-%d"))
        xg = frame.reindex(columns=["HxG", "AxG"]).apply(pd.to_numeric, errors="coerce")
        good = np.isfinite(xg).all(axis=1) & xg.ge(0).all(axis=1) & frame._day.notna()
        xg_audit.append({"league": league, "file": str(path), "rows":len(frame),
                         "finite_xg_rows":int(good.sum()), "first_xg":frame.loc[good,"_day"].min() if good.any() else None,
                         "last_xg":frame.loc[good,"_day"].max() if good.any() else None})
        for f in frame.to_dict("records"):
            if pd.isna(f["_day"]) or excluded(f):
                continue
            k=(f["_day"],str(f["HomeTeam"]),str(f["AwayTeam"]))
            odds=[f.get(k) for k in ("BFECH","BFECD","BFECA")]
            ou=[f.get(k) for k in ("BFEC>2.5","BFEC<2.5")]
            if not valid_odds(odds) or not valid_odds(ou):
                continue
            scores=(f["FTHG"], f["FTAG"])
            item=(odds,ou,scores)
            if k in index[league] and index[league][k]!=item:
                raise ValueError(f"Conflicting exchange fixture {league} {k}")
            index[league][k]=item
    return index,xg_audit


def fit_half(index):
    rows=[f for matches in index.values() for k,f in matches.items()
          if k[0] < "2025-10-01" and half_valid(f)]
    if not rows:
        raise RuntimeError("No historical half scores")
    f=pd.DataFrame(rows)
    season=pd.to_datetime(f.MatchDate)
    year=season.dt.year-(season.dt.month<7)
    return ym.fit_params(f.FTHome.to_numpy(),f.FTAway.to_numpy(),f.HTHome.to_numpy(),f.HTAway.to_numpy(),year.to_numpy(),f.Division.to_numpy())


def attach(rows, index, league, target, params, *, source="pinnacle", exchange=None, audit=None):
    ready=[]
    counts = defaultdict(int)
    for r in rows:
        f=index[league].get(key(r))
        if f is None:
            counts["missing_fixture"]+=1
            continue
        if target in ("first_half","second_half") and not half_valid(f):
            continue
        h,a=float(f["FTHome"]),float(f["FTAway"])
        if target=="first_half":
            h,a=float(f["HTHome"]),float(f["HTAway"])
        elif target=="second_half":
            h,a=h-float(f["HTHome"]),a-float(f["HTAway"])
        if [h,a]!=r["goals"]:
            raise ValueError("Result mismatch")
        if source=="pinnacle":
            odds=[f.get(k) for k in ("PSCHome","PSCDraw","PSCAway")]
            ou=[f.get(k) for k in ("PSCOver25","PSCUnder25")]
        elif source=="betfair_exchange":
            item=(exchange or {}).get(league,{}).get(key(r))
            if item is None:
                counts["missing_exchange"]+=1
                continue
            odds,ou,scores=item
            if tuple(map(float,scores))!=(float(f["FTHome"]),float(f["FTAway"])):
                counts["exchange_score_mismatch"]+=1
                continue
        else:
            raise ValueError("Unknown source")
        counts["valid_1x2"]+=int(valid_odds(odds))
        counts["valid_ou25"]+=int(valid_odds(ou))
        if valid_odds(odds) and valid_odds(ou):
            ready.append((r,odds,ou))
    if audit is not None:
        audit.update(counts)
    out=[]
    for start in range(0,len(ready),128):
        batch=ready[start:start+128]
        p=km.devig_power_batch(np.array([x[1] for x in batch]))
        over=km.devig_power_batch(np.array([x[2] for x in batch]))[:,0]
        grids=km.score_grid_from_market(p,over)
        full=km.market_probabilities(grids)
        for i,(r,_,_) in enumerate(batch):
            if target in ("first_half","second_half"):
                prefix="İY" if target=="first_half" else "2Y"
                q=ym.predict_from_grid(grids[i],division=league,params=params)
                market={"1x2":[q[f"{prefix} {k}"] for k in ("1","X","2")],
                        "btts":q[f"{prefix} KG Var"],"over_1.5":q[f"{prefix} 1.5 Üst"]}
            else:
                market={"1x2":[float(full[f"MS {k}"][i]) for k in ("1","X","2")],
                        "btts":float(full["KG Var"][i])}
                for line in (.5,1.5,2.5,3.5,4.5,5.5):
                    h,a=np.indices(grids[i].shape)
                    market[f"over_{line}"]=float(grids[i][h+a>line].sum())
            preds=dict(r["probabilities"])
            preds["fundamental_reference"]=preds["baseline"]
            # Reconstruct adjusted candidates relative to their original reference, not the closing price.
            for name in ("baseline_plus_adjusted_timesfm","baseline_plus_adjusted_recent5"):
                old=preds[name]
                b=preds["baseline"]
                preds[name]={k:([x+(y-x)/.15 for x,y in zip(b[k],old[k])] if k=="1x2" else b[k]+(old[k]-b[k])/.15) for k in old}
            preds["baseline"]=market
            out.append(dict(r,probabilities=preds))
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--csv",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--source",choices=("pinnacle","betfair_exchange"),default="pinnacle")
    p.add_argument("--exchange-root",type=Path,default=Path("data/global_odds/latest"))
    a=p.parse_args()
    idx=load_archive(a.csv)
    params=fit_half(idx)
    exchange,xg_audit=exchange_index(a.exchange_root) if a.source=="betfair_exchange" else ({},[])
    detail=[]
    coverage=[]
    pooled=defaultdict(list)
    for path in sorted(a.input.glob("*-development.jsonl")):
        league,target=path.stem.removesuffix("-development").split("-",1)
        if league not in LEAGUES or target=="xg":
            continue
        dev=read_rows(path,True)
        test=read_rows(a.input/f"{league}-{target}-evaluation.jsonl",False)
        da,ta={},{}
        d=attach(dev,idx,league,target,params,source=a.source,exchange=exchange,audit=da)
        t=attach(test,idx,league,target,params,source=a.source,exchange=exchange,audit=ta)
        coverage.append({"league":league,"target":target,"dev_total":len(dev),"dev_paired":len(d),"test_total":len(test),"test_paired":len(t),"dev_audit":da,"test_audit":ta})
        if not t:
            continue
        for market in t[0]["probabilities"]["baseline"]:
            for model,control,_ in PAIRS:
                pair=(model,control,1.)
                result=evaluate(d,t,market,pair) if d else {"n_dev":0,"n_test":len(t),"weight":0.,"control_weight":0.}
                # No development prices: fixed predeclared .15 diagnostic, never learned on evaluation.
                fixed = not d
                if fixed:
                    result.update(weight=.15,control_weight=.15)
                result["weight_mode"]="fixed_15_diagnostic" if fixed else "development_only"
                b,pr=probabilities(t,model,market)
                _,pc=probabilities(t,control,market)
                _,pf=probabilities(t,"fundamental_reference",market)
                lm=loss(b,pr,result["weight"])
                lc=loss(b,pc,result["control_weight"])
                lb=loss(b,pr,0.)
                lf=loss(b,pf,1.)
                result.update(fundamental_loss=float(lf.mean()),baseline_loss=float(lb.mean()),timesfm_loss=float(lm.mean()),control_loss=float(lc.mean()),delta_vs_baseline=float((lm-lb).mean()),delta_vs_control=float((lm-lc).mean()),ci_vs_baseline=paired_interval(t,lm-lb),ci_vs_control=paired_interval(t,lm-lc),event_counts={str(k):sum(outcome(r,market)==k for r in t) for k in range(3 if market=="1x2" else 2)})
                detail.append(dict(league=league,target=target,market=market,variant=model,**result))
                pooled[target,market,model,result["weight_mode"]].extend((r,float(x),float(y),float(z),float(w)) for r,x,y,z,w in zip(t,lb,lm,lc,lf))
    summary=[]
    for (target,market,variant,mode), rows in sorted(pooled.items()):
        obs,b,m,c,f=zip(*rows)
        b,m,c,f=map(np.asarray,(b,m,c,f))
        ci=paired_interval(obs,m-b)
        cc=paired_interval(obs,m-c)
        summary.append(dict(target=target,market=market,variant=variant,weight_mode=mode,n=len(rows),closing_loss=float(b.mean()),timesfm_loss=float(m.mean()),control_loss=float(c.mean()),fundamental_loss=float(f.mean()),ci_vs_closing=ci,ci_vs_control=cc))
    report={"status":"research_only" if summary else "no_paired_prices","source":a.source,"xg_column_audit":xg_audit,"caveats":["Closing engine constants are current repository constants; historic calibration provenance not certified.","Half engine refit strictly before development; score-factor calibration omitted.","Evaluation already viewed; no production approval."],"coverage":coverage,"summary":summary,"detail":detail}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,allow_nan=False))
    print(json.dumps({"source":a.source,"status":report["status"],"coverage":coverage,"summary":summary,"xg_column_audit":xg_audit},indent=2,allow_nan=False))
    if not summary:
        raise RuntimeError("No paired sharp-price fixtures; coverage report saved")


if __name__=="__main__":
    main()
