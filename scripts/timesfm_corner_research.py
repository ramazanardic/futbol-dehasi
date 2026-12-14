"""Research-only corner benchmark against season-refitted production LightGBM architecture."""
from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import date
import hashlib
import json
from pathlib import Path
from statistics import fmean

import numpy as np
import pandas as pd
from scipy.stats import nbinom, poisson

from quantfoot.data.fixture_scope import excluded
from quantfoot.markets import korner_kart_piyasa as kk
from quantfoot.models.timesfm_signal import CHECKPOINT, REVISION, TimesFMBackend
from timesfm_family_research import History, values
from timesfm_shadow import LEAGUES, block_intervals, form_ratio
from timesfm_weight_research import GRID

DEV_START="2025-07-01"
DEV_END="2026-07-01"
EVAL_START="2026-09-01"
EVAL_END="2026-12-14"
KEYS=["Division","MatchDate","HomeTeam","AwayTeam"]
PRICE=["PSHome","PSDraw","PSAway","PSOver25","PSUnder25"]
FALLBACK=["OddHome","OddDraw","OddAway","Over25","Under25"]
EXCHANGE=["BFEH","BFED","BFEA","BFE>2.5","BFE<2.5"]
MARKETS={**{f"Korner {x} Üst":("total",x) for x in (7.5,8.5,9.5,10.5,11.5,12.5)},
         **{f"{label} Korner {x} Üst":(side,x) for label,side in (("Ev","home"),("Dep","away")) for x in (3.5,4.5,5.5)},
         "Korner 1":("home_win",0),"Korner 2":("away_win",0)}


def valid_prices(p):
    p=np.asarray(p,dtype=float)
    return p.shape==(5,) and np.isfinite(p).all() and (p>1).all() and .90<=sum(1/p[:3])<=1.20 and .90<=sum(1/p[3:])<=1.20


def prepare(path,root):
    f=pd.read_csv(path,low_memory=False)
    f=f[(f.Division.isin(LEAGUES))&(f.MatchDate>="2018-07-01")&(f.MatchDate<EVAL_END)].copy()
    f=f.loc[[not excluded(r) for r in f.to_dict("records")]]
    if f.duplicated(KEYS).any():
        raise ValueError("Duplicate archive fixtures")
    f["MatchDate"]=pd.to_datetime(f.MatchDate).dt.strftime("%Y-%m-%d")
    # Drop ambiguous same-day team appearances globally, before shifted features.
    long=pd.concat([f[["MatchDate","HomeTeam"]].rename(columns={"HomeTeam":"team"}).assign(idx=f.index),
                    f[["MatchDate","AwayTeam"]].rename(columns={"AwayTeam":"team"}).assign(idx=f.index)])
    bad=set(long.loc[long.duplicated(["MatchDate","team"],keep=False),"idx"])
    f=f.loc[~f.index.isin(bad)].copy()
    current=f.MatchDate>=DEV_END
    f.loc[current,PRICE+FALLBACK]=np.nan
    f["price_source"]="missing"
    for i,r in f.loc[~current].iterrows():
        p=r[PRICE].to_numpy(float)
        a=r[FALLBACK].to_numpy(float)
        if valid_prices(p):
            f.loc[i,"price_source"]="pinnacle_preclose"
            f.loc[i,FALLBACK]=np.nan
        elif valid_prices(a):
            f.loc[i,"price_source"]="bet365_preclose"
            f.loc[i,PRICE]=np.nan
        else:
            f.loc[i,PRICE+FALLBACK]=np.nan
    idx={}
    conflicts=set()
    for p in sorted(root.glob("*.csv")):
        if p.stem not in LEAGUES:
            continue
        d=pd.read_csv(p,encoding="latin-1",low_memory=False)
        if not set(EXCHANGE+["Date","HomeTeam","AwayTeam","FTHG","FTAG"])<=set(d):
            continue
        d["day"]=pd.to_datetime(d.Date,dayfirst=True,errors="coerce").dt.strftime("%Y-%m-%d")
        for r in d.to_dict("records"):
            if pd.isna(r["day"]) or excluded(r):
                continue
            odds=[r[x] for x in EXCHANGE]
            if not valid_prices(odds):
                continue
            k=(p.stem,r["day"],r["HomeTeam"],r["AwayTeam"])
            item=(tuple(odds),(r["FTHG"],r["FTAG"]))
            if k in idx and idx[k]!=item:
                conflicts.add(k)
            idx[k]=item
    for i,r in f.loc[current].iterrows():
        k=tuple(r[x] for x in KEYS)
        if k in conflicts or k not in idx:
            continue
        odds,goals=idx[k]
        if goals!=(r.FTHome,r.FTAway):
            continue
        # The feature interface expects PS* names. Provenance remains explicitly exchange.
        f.loc[i,PRICE]=list(odds)
        f.loc[i,"price_source"]="betfair_exchange_preclose"
    # Retain missing-stat fixtures in independent TimesFM histories so gaps break the series.
    full=f.sort_values(["MatchDate","Division","HomeTeam","AwayTeam"])
    counts=f[kk.STAT_COLS].apply(pd.to_numeric,errors="coerce")
    ok=np.isfinite(counts).all(axis=1)&(counts>=0).all(axis=1)&(counts%1==0).all(axis=1)
    d=kk.prepare(f.loc[ok].copy())
    # Production feature implementation is sequential; freeze league features at day start.
    for k in ("lg_c","lg_y","lg_fl"):
        d[k]=d.groupby(["Division","MatchDate"],sort=False)[k].transform(lambda x:x.iloc[0])
    d=d[d.price_source!="missing"].copy()
    return full,d,{"duplicate_team_day_removed":len(bad),"exchange_conflicts":len(conflicts),
                   "price_sources":d.price_source.value_counts().to_dict()}


def corner_pmf(mu,ratio):
    mu=np.asarray(mu,dtype=float)
    if ratio<=1.0001:
        return poisson.pmf(kk.K[None,:],mu[:,None])
    n=mu/(ratio-1.)
    return nbinom.pmf(kk.K[None,:],n[:,None],(n/(n+mu))[:,None])


def probabilities(h,a,ratio,total_ratio):
    """Same finite-grid implementation as KornerKartModel.line_probs."""
    h,a=np.asarray(h),np.asarray(a)
    ph,pa=corner_pmf(h,ratio),corner_pmf(a,ratio)
    pt=corner_pmf(h+a,total_ratio)
    out={}
    for name,(kind,line) in MARKETS.items():
        if kind in ("home_win","away_win"):
            mask=kk.K[:,None]>kk.K[None,:] if kind=="home_win" else kk.K[:,None]<kk.K[None,:]
            out[name]=(ph[:,:,None]*pa[:,None,:]*mask).sum((1,2))
        else:
            p={"home":ph,"away":pa,"total":pt}[kind]
            out[name]=p[:,int(line)+1:].sum(1)
    return out


def labels(h,a):
    return {m:(h>a if k=="home_win" else h<a if k=="away_win" else
               (h if k=="home" else a if k=="away" else h+a)>l)
            for m,(k,l) in MARKETS.items()}


def collect(full,priced,backend):
    by_key={tuple(r[k] for k in KEYS):r for r in priced.to_dict("records")}
    history=defaultdict(History)
    rows=[]
    for day,batch in full.groupby("MatchDate",sort=True):
        pending=[]
        for r in batch.to_dict("records"):
            lg,h,a=r["Division"],r["HomeTeam"],r["AwayTeam"]
            k=(lg,day,h,a)
            if DEV_START<=day<DEV_END or EVAL_START<=day<EVAL_END:
                base=by_key.get(k)
                s=history[lg].series(h,a,"corners")
                if base is not None and s is not None:
                    pending.append((base,s))
        if pending:
            flat=[v for _,s in pending for v in s]
            means=backend.forecast(flat)[0]
            if len(means)!=len(flat):
                raise ValueError("Forecast count mismatch")
            for i,(r,s) in enumerate(pending):
                z=means[4*i:4*i+4]
                def combine(x): return [float(np.clip(fmean(x[j:j+2]),.02,20.)) for j in (0,2)]
                long=combine([fmean(x) for x in s])
                fm=combine(z)
                recent=combine([fmean(x[-5:]) for x in s])
                rows.append({**r,"ts_h":fm[0],"ts_a":fm[1],"mean_h":long[0],"mean_a":long[1],
                             "recent_h":recent[0],"recent_a":recent[1]})
        for r in batch.to_dict("records"):
            v=values(r)
            history[r["Division"]].add(r["HomeTeam"],r["AwayTeam"],{"corners":v["corners"] if v else None})
    return pd.DataFrame(rows)


def fit_weight(y,base,extra):
    if len(y)<100 or min(int(y.sum()),int((1-y).sum()))<15:
        return 0.
    return min(GRID,key=lambda w:(float(logloss(y,(1-w)*base+w*extra).mean())+.005*w*w,w))


def logloss(y,p):
    p=np.clip(p,1e-12,1-1e-12)
    return -np.where(y,np.log(p),np.log1p(-p))


def variants(model,part):
    mu=model.expected(part)
    base=model.line_probs(part)
    ref=probabilities(mu["hc"],mu["ac"],model.corner_ratio,model.total_corner_ratio)
    if any(not np.allclose(ref[m],base[m].to_numpy(),atol=1e-12) for m in MARKETS):
        raise ValueError("Production probability mismatch")
    fm=probabilities(part.ts_h,part.ts_a,model.corner_ratio,model.total_corner_ratio)
    recent=probabilities(part.recent_h,part.recent_a,model.corner_ratio,model.total_corner_ratio)
    def adjusted(prefix):
        h=mu["hc"]*np.array([form_ratio(x,y) for x,y in zip(part[prefix+"_h"],part.mean_h)])
        a=mu["ac"]*np.array([form_ratio(x,y) for x,y in zip(part[prefix+"_a"],part.mean_a)])
        return probabilities(h,a,model.corner_ratio,model.total_corner_ratio)
    return {"baseline":ref,"timesfm":fm,"recent5":recent,"timesfm_adjusted":adjusted("ts"),
            "recent5_adjusted":adjusted("recent")}


def evaluate(dev,test,pd_,pt):
    out=[]
    for lg in ("ALL",*LEAGUES):
        di=np.ones(len(dev),bool) if lg=="ALL" else dev.Division.to_numpy()==lg
        ti=np.ones(len(test),bool) if lg=="ALL" else test.Division.to_numpy()==lg
        if not ti.any():
            continue
        yd=labels(dev.hc.to_numpy()[di],dev.ac.to_numpy()[di])
        yt=labels(test.hc.to_numpy()[ti],test.ac.to_numpy()[ti])
        days=test.MatchDate.to_numpy()[ti]
        for m in MARKETS:
            b=pd_["baseline"][m][di]
            bt=pt["baseline"][m][ti]
            y=yt[m].astype(int)
            for tm,control in (("timesfm","recent5"),("timesfm_adjusted","recent5_adjusted")):
                w=fit_weight(yd[m].astype(int),b,pd_[tm][m][di])
                cw=fit_weight(yd[m].astype(int),b,pd_[control][m][di])
                pp=(1-w)*bt+w*pt[tm][m][ti]
                cc=(1-cw)*bt+cw*pt[control][m][ti]
                bl,tl,cl=logloss(y,bt),logloss(y,pp),logloss(y,cc)
                blocks=defaultdict(list)
                for day,db,dc in zip(days,tl-bl,tl-cl):
                    week=date.fromisoformat(day).isocalendar()[:2]
                    blocks[week,"vs_base"].append(float(db))
                    blocks[week,"vs_control"].append(float(dc))
                out.append({"league":lg,"market":m,"variant":tm,"n_dev":int(di.sum()),"n_test":int(ti.sum()),
                            "positives":int(y.sum()),"weight":w,"control_weight":cw,
                            "loss_base":float(bl.mean()),"loss_timesfm":float(tl.mean()),"loss_control":float(cl.mean()),
                            "brier_base":float(((bt-y)**2).mean()),"brier_timesfm":float(((pp-y)**2).mean()),
                            "brier_control":float(((cc-y)**2).mean()),"paired_ci":block_intervals(blocks)})
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--csv",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--exchange",type=Path,default=Path("data/global_odds/latest/season_2627"))
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    full,priced,audit=prepare(a.csv,a.exchange)
    data=collect(full,priced,TimesFMBackend(context=64))
    if data.empty:
        raise RuntimeError("No paired forecasts")
    dev=data[data.MatchDate<DEV_END]
    test=data[data.MatchDate>=EVAL_START]
    if not len(dev) or not len(test):
        raise RuntimeError("No paired development or test matches")
    md=kk.train(priced,DEV_START,"2024-07-01")
    mt=kk.train(priced,DEV_END,DEV_START)
    results=evaluate(dev,test,variants(md,dev),variants(mt,test))
    report={"status":"exploratory_only","checkpoint":CHECKPOINT,"revision":REVISION,
            "data_sha256":hashlib.sha256(a.csv.read_bytes()).hexdigest(),"audit":audit,
            "development":len(dev),"evaluation":len(test),"details":results,
            "caveats":["Refit production architecture, not identical live model artifact.",
                       "Historical opening/preclose price sources differ from current exchange.",
                       "No corner-market odds, profit or production approval.",
                       "Evaluation previously viewed. Multiple comparisons descriptive.",
                       "Same-day league features frozen; raw data gaps excluded from TimesFM histories."]}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps({**report,"details":[r for r in results if r["league"]=="ALL"]},indent=2,allow_nan=False))


if __name__=="__main__":
    main()
