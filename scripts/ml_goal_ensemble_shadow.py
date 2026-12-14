"""Past-season-only convex ensemble selection on matched male football score options.

One shared weight vector preserves a coherent joint distribution across markets.
Do not select weights separately per option or from the test season.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from advanced_ml_shadow import KEY, SCORES, FEATURES, clean, features, paired_ci
from advanced_ml_all_markets import catalog, states_from, group, class_templates, view, event_classes
from ml_season_goal_reference import PRICES, price_rows, conditional_masks, empirical_masks, metrics
from beraberlik_devre_testi import exchange_2627
import yari_motoru_backtest as bt
from quantfoot.models import yari_motoru as ym

NAMES=("market_half","market_binomial","logistic","catboost")
EPS=1e-12


def observed_probabilities(p,obs,opts):
    """Observed-category probabilities, with each family contributing equally."""
    g=view(obs)
    offset=0
    truth=[]
    for family,option,k in opts:
        y=event_classes(family,option,k,g)
        if k==2:
            q=p[:,offset]
            truth.append(np.where(y==1,q,1-q))
            offset+=1
        else:
            truth.append(p[np.arange(len(p)),offset+y])
            offset+=k
    if offset!=p.shape[1]:
        raise ValueError("Projection width mismatch")
    if not np.isfinite(p).all() or (p < -1e-8).any() or (p > 1+1e-8).any():
        raise ValueError("Invalid probabilities")
    return np.clip(np.column_stack(truth),0,1)


def fit_weights(q,opts,penalty=.001):
    """Minimize family-balanced log loss plus fixed shrinkage toward market anchor."""
    q=np.asarray(q,float)
    if q.ndim!=3 or q.shape[0]!=len(NAMES) or q.shape[2]!=len(opts):
        raise ValueError("Wrong training tensor")
    fam=[f for f,_,_ in opts]
    wopt=np.array([1/fam.count(f)/len(set(fam)) for f in fam])
    anchor=np.eye(len(NAMES))[0]
    def objective(w):
        mix=np.tensordot(w,q,axes=1)
        return float((-np.log(np.clip(mix,EPS,1))@wopt).mean()+penalty*np.sum((w-anchor)**2))
    fit=minimize(objective,anchor,method="SLSQP",bounds=[(0,1)]*len(NAMES),
                 constraints=[dict(type="eq",fun=lambda w:w.sum()-1)],options=dict(maxiter=150,ftol=1e-10))
    if not fit.success:
        raise ValueError(f"Weight optimization failed: {fit.message}")
    w=np.clip(fit.x,0,1)
    return w/w.sum()


def predict_season(d,features_frame,priced,grids,season,opts):
    from catboost import CatBoostClassifier
    cutoff=pd.Timestamp(f"{season}-07-01")
    prm=bt.fit_upto(d,priced,grids,season)
    index=priced.index[priced.season==season]
    test=priced.loc[index].merge(features_frame[KEY+FEATURES],on=KEY,validate="one_to_one")
    ix=pd.Series(index,index=pd.MultiIndex.from_frame(priced.loc[index,KEY]))
    grid=grids[ix.loc[pd.MultiIndex.from_frame(test[KEY])].to_numpy(int)]
    tr=features_frame[features_frame.MatchDate<cutoff]
    if len(tr)<1000 or len(test)<100:
        raise ValueError("Insufficient season data")
    pred={}
    for name,gs in (("market_half",ym.apply_score_factors(grid,prm.score_factors)),("market_binomial",grid)):
        out=np.empty((len(test),sum(1 if k==2 else k for _,_,k in opts)))
        for lg,part in test.groupby("Division"):
            table=prm.table(lg) if name=="market_half" else ym.binomial_table(prm.recent_share)
            out[part.index]=np.einsum("nha,hac->nc",gs[part.index],conditional_masks(opts,table))
        pred[name]=out
    yt=states_from(tr)
    support,classes,t=class_templates(yt)
    masks=empirical_masks(opts,support,t)
    xtr,xte=tr[FEATURES].to_numpy(float),test[FEATURES].to_numpy(float)
    models={"logistic":make_pipeline(StandardScaler(),LogisticRegression(max_iter=500)),
            "catboost":CatBoostClassifier(iterations=250,depth=5,learning_rate=.04,
                random_seed=42,thread_count=2,verbose=False,allow_writing_files=False)}
    for name,model in models.items():
        model.fit(xtr,group(yt))
        if not np.array_equal(model.classes_,classes):
            raise ValueError("Class order mismatch")
        pred[name]=model.predict_proba(xte)@masks
    return test,pred


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    raw=pd.read_csv(args.input,usecols=KEY+SCORES+PRICES,low_memory=False)
    raw.MatchDate=pd.to_datetime(raw.MatchDate,errors="coerce",utc=True).dt.tz_convert(None).dt.normalize()
    raw=pd.concat([raw[raw.MatchDate<"2026-07-01"],exchange_2627()[KEY+SCORES+PRICES]],ignore_index=True)
    d=clean(raw)
    f=features(d).merge(d[KEY+SCORES],on=KEY,validate="one_to_one")
    priced=d.merge(price_rows(raw),on=KEY+SCORES,validate="one_to_one")
    for frame in (d,priced):
        frame["season"]=frame.MatchDate.dt.year-(frame.MatchDate.dt.month<7)
    priced,grids=bt.priced_grids(priced)
    opts=catalog()
    previous=[]
    results=[]
    for season in (2024,2025,2026):
        test,pred=predict_season(d,f,priced,grids,season,opts)
        obs=states_from(test)
        q=np.stack([observed_probabilities(pred[m],obs,opts) for m in NAMES])
        if previous:
            w=fit_weights(np.concatenate(previous,axis=1),opts)
            pred["past_only_ensemble"]=sum(w[i]*pred[m] for i,m in enumerate(NAMES))
            pred["equal_ensemble"]=sum(pred[m] for m in NAMES)/len(NAMES)
            ref=None
            rows=[]
            for name,out in pred.items():
                options,fams=metrics(out,obs,opts)
                avg=np.mean(list(fams.values()),axis=0)
                if ref is None:
                    ref=avg
                delta=avg-ref
                rows.append(dict(model=name,mean_family_logloss=float(avg.mean()),
                                 delta_vs_market=float(delta.mean()),paired_week_ci=paired_ci(delta,test.MatchDate),
                                 options=options))
                print(season,name,len(test),round(float(avg.mean()),6),flush=True)
            results.append(dict(season=season,test_n=len(test),weight_fit_seasons=list(range(2024,season)),
                weights=dict(zip(NAMES,w.tolist())),results=rows))
            print("weights",season,w.tolist(),flush=True)
        previous.append(q)
    files=[args.input,*sorted((bt.ROOT/"data/global_odds/latest/season_2627").glob("*.csv"))]
    report=dict(status="research_only_retrospective_no_promotion",inputs={str(x):hashlib.sha256(x.read_bytes()).hexdigest() for x in files},
                results=results,options=len(opts),limitations=[
                "Weights fit exclusively on earlier out-of-season predictions; 2024 is fit-only, 2025 and 2026 are evaluation.",
                "One convex weight vector across all options; no post-hoc family winner selection.",
                "Price inputs differ by source for 2026 (exchange vs historical Pinnacle).",
                "Current fixed market-grid constants may contain hindsight; no true prospective test.",
                "Only score-derived options; no timing, player, corner or card outcomes."])
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False))


if __name__=="__main__":
    main()
