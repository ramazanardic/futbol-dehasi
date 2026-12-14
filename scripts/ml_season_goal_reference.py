"""Matched 2026/27 historical evaluation; not a new prospective blind holdout."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from advanced_ml_shadow import KEY, SCORES, FEATURES, clean, features, losses, paired_ci
from advanced_ml_all_markets import catalog, event_classes, states_from, view, group, class_templates
from ml_distribution_shadow import CAP, fit_means, score_options
from beraberlik_devre_testi import exchange_2627
import yari_motoru_backtest as bt
from quantfoot.models import yari_motoru as ym
from quantfoot.models.kapanis_motoru import _grid, DEFAULT_RHO

CUT = pd.Timestamp("2026-07-01")
PRICES = ["PSHome","PSDraw","PSAway","PSOver25","PSUnder25"]


def price_rows(raw):
    x=raw[KEY+SCORES+PRICES].copy()
    x.MatchDate=pd.to_datetime(x.MatchDate,errors="coerce",utc=True).dt.tz_convert(None).dt.normalize()
    for c in KEY[2:]:
        x[c]=x[c].astype(str).str.strip()
    for c in SCORES+PRICES:
        x[c]=pd.to_numeric(x[c],errors="coerce")
    x=x.dropna(subset=KEY+SCORES+PRICES)
    x=x[np.isfinite(x[PRICES]).all(axis=1)&(x[PRICES]>1).all(axis=1)]
    return x.drop_duplicates(KEY+SCORES+PRICES).drop_duplicates(KEY,keep=False)


def conditional_masks(opts, table):
    # Existing half table indexes full score then first-half score.
    # Invalid score splits have exactly zero mass.
    h,a,x,y=np.indices((ym.N,)*4)
    valid=(x<=h)&(y<=a)
    g=view(np.column_stack((x[valid],y[valid],(h-x)[valid],(a-y)[valid])))
    parts=[]
    for f,o,k in opts:
        cls=event_classes(f,o,k,g)
        enc=cls[:,None] if k==2 else np.eye(k)[cls]
        mask=np.zeros((*valid.shape,enc.shape[1]))
        mask[valid]=enc
        parts.append(np.einsum("haxyc,haxy->hac",mask,table))
    return np.concatenate(parts,axis=2)


def empirical_masks(opts,support,templates):
    g=view(support)
    parts=[]
    for f,o,k in opts:
        y=event_classes(f,o,k,g)
        parts.append(templates @ (y[:,None] if k==2 else np.eye(k)[y]))
    return np.concatenate(parts,axis=1)


def metrics(projected, observed, opts):
    off=0
    rows=[]
    fam={}
    g=view(observed)
    for f,o,k in opts:
        y=event_classes(f,o,k,g)
        if k==2:
            p=np.clip(projected[:,off],0,1)
            p=np.column_stack((1-p,p))
            off+=1
        else:
            p=np.clip(projected[:,off:off+k],0,1)
            off+=k
        ll,br=losses(p,y)
        rows.append(dict(family=f,option=o,logloss=float(ll.mean()),brier=float(br.mean())))
        fam.setdefault(f,[]).append(ll)
    return rows,{f:np.mean(v,axis=0) for f,v in fam.items()}


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    raw=pd.read_csv(args.input,usecols=KEY+SCORES+PRICES,low_memory=False)
    raw.MatchDate=pd.to_datetime(raw.MatchDate,errors="coerce",utc=True).dt.tz_convert(None).dt.normalize()
    exchange=exchange_2627()[KEY+SCORES+PRICES].copy()
    # Explicit provider separation: prior Pinnacle, current season exchange.
    raw=pd.concat([raw[raw.MatchDate<CUT],exchange],ignore_index=True)
    d=clean(raw)
    f=features(d).merge(d,on=KEY,validate="one_to_one")
    priced=d.merge(price_rows(raw),on=KEY+SCORES,validate="one_to_one")
    priced["season"]=priced.MatchDate.dt.year-(priced.MatchDate.dt.month<7)
    d["season"]=d.MatchDate.dt.year-(d.MatchDate.dt.month<7)
    priced,grids=bt.priced_grids(priced)
    prm=bt.fit_upto(d,priced,grids,2026)
    test,idx=priced[priced.season==2026].merge(
        f[KEY+FEATURES],on=KEY,how="inner",validate="one_to_one"),priced[priced.season==2026].index
    ix=pd.Series(idx,index=pd.MultiIndex.from_frame(priced.loc[idx,KEY]))
    grid=grids[ix.loc[pd.MultiIndex.from_frame(test[KEY])].to_numpy(int)]
    tr=f[f.MatchDate<CUT]
    if len(test)<100 or len(tr)<1000:
        raise ValueError("Insufficient matched season sample")
    observed=states_from(test)
    opts=catalog()
    predictions={}
    first=_grid(test.mu_h.to_numpy(),test.mu_a.to_numpy(),DEFAULT_RHO)
    corrected=ym.apply_score_factors(grid,prm.score_factors)
    # Both references are components, not a claim of live-system parity.
    for name,gs in (("market_half_component",corrected),("market_binomial",grid),
                    ("form_grid_half_component",first)):
        out=np.empty((len(test),sum(1 if k==2 else k for _,_,k in opts)))
        for lg,part in test.groupby("Division"):
            table=ym.binomial_table(prm.recent_share) if name=="market_binomial" else prm.table(lg)
            masks=conditional_masks(opts,table)
            out[part.index]=np.einsum("nha,hac->nc",gs[part.index],masks)
        predictions[name]=metrics(out,observed,opts)
    xtr,xte=tr[FEATURES].to_numpy(float),test[FEATURES].to_numpy(float)
    yt=states_from(tr)
    support,classes,templates=class_templates(yt)
    clf=make_pipeline(StandardScaler(),LogisticRegression(max_iter=500))
    clf.fit(xtr,group(yt))
    if not np.array_equal(clf.classes_,classes):
        raise ValueError("Class order mismatch")
    predictions["logistic"]=metrics(clf.predict_proba(xte)@empirical_masks(opts,support,templates),observed,opts)
    support=np.indices((CAP+1,)*4).reshape(4,-1).T
    g=view(support)
    parts=[]
    for fam,opt,k in opts:
        y=event_classes(fam,opt,k,g)
        parts.append(y[:,None] if k==2 else np.eye(k)[y])
    masks=np.ascontiguousarray(np.concatenate(parts,axis=1),dtype=float)
    mu,_,_=fit_means("poisson_glm",xtr,xte,yt)
    rows,fams,tail,_=score_options(mu,observed,opts,masks)
    predictions["poisson_glm"]=(rows,fams)
    ref=predictions["market_half_component"][1]
    results=[]
    for model,(rows,fams) in predictions.items():
        avg=np.mean(list(fams.values()),axis=0)
        delta=avg-np.mean(list(ref.values()),axis=0)
        results.append(dict(model=model,mean_family_logloss=float(avg.mean()),delta_vs_market_half=float(delta.mean()),
                            paired_week_ci=paired_ci(delta,test.MatchDate),options=rows,
                            families=[dict(family=family,mean_option_logloss=float(ll.mean()),
                                           delta_vs_market_half=float((ll-ref[family]).mean()),
                                           paired_week_ci=paired_ci(ll-ref[family],test.MatchDate))
                                      for family,ll in fams.items()]))
        print(model,len(test),round(float(avg.mean()),6),flush=True)
    files=[args.input,*sorted((bt.ROOT/"data/global_odds/latest/season_2627").glob("*.csv"))]
    report=dict(status="retrospective_season_comparison_not_prospective",
                inputs={str(x):hashlib.sha256(x.read_bytes()).hexdigest() for x in files},
                train_n=len(tr),test_n=len(test),test_start=str(test.MatchDate.min()),
                test_end=str(test.MatchDate.max()),options=len(opts),max_poisson_omitted_mass=tail,results=results,
                limitations=["Market references use exchange prices, candidates use only past scores.",
                             "Season models refit before July 1; test period previously available to researchers.",
                             "Current fixed grid constants may use later knowledge; no full live production parity.",
                             "Only score-derived outcomes; no odds-based return or player/count evaluation.",
                             "Exploratory weekly intervals, no multiple-testing correction."])
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False),encoding="utf-8")


if __name__=="__main__":
    main()
