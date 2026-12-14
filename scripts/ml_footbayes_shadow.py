"""Fixed-cutoff footBayes pilot on men's Premier League; no live-system change."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import PoissonRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline

from advanced_ml_shadow import KEY, SCORES, clean, paired_ci
from advanced_ml_all_markets import catalog, states_from
from ml_season_goal_reference import conditional_masks, metrics
from quantfoot.models import yari_motoru as ym
from quantfoot.models.kapanis_motoru import _grid

CUT=pd.Timestamp("2026-07-01")


def select(d):
    d=d[d.Division=="E0"].sort_values(["MatchDate","HomeTeam","AwayTeam"])
    train=d[(d.MatchDate>="2024-07-01")&(d.MatchDate<CUT)]
    test=d[d.MatchDate>=CUT]
    known=set(train.HomeTeam)|set(train.AwayTeam)
    test=test[test.HomeTeam.isin(known)&test.AwayTeam.isin(known)]
    if len(train)<500 or len(test)<50:
        raise ValueError("Insufficient fixed-cutoff sample")
    return train,test


def draw_grid(draws,n):
    g=np.zeros((n,ym.N,ym.N))
    for i,part in draws.groupby("fixture_id"):
        v=part[["home_goals","away_goals"]].to_numpy(float)
        if not 1<=i<=n or len(v)<500 or not np.isfinite(v).all() or (v<0).any() or (v%1!=0).any():
            raise ValueError("Invalid posterior draw")
        valid=(v<ym.N).all(axis=1)
        if valid.mean()<.999:
            raise ValueError("Excess posterior tail outside support")
        h,a=v[valid].astype(int).T
        np.add.at(g[i-1],(h,a),1)
    if (g.sum(axis=(1,2))==0).any():
        raise ValueError("Missing posterior fixture")
    return g/g.sum(axis=(1,2),keepdims=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=("prepare","evaluate"))
    p.add_argument("--input",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--work",type=Path,required=True)
    a=p.parse_args()
    a.work.mkdir(parents=True,exist_ok=True)
    raw=pd.read_csv(a.input,usecols=KEY+SCORES,low_memory=False)
    tr,te=select(clean(raw))
    if a.mode=="prepare":
        frame=pd.concat([tr,te]).rename(columns=dict(HomeTeam="home_team",AwayTeam="away_team",
                                                    FTHome="home_goals",FTAway="away_goals"))
        frame["periods"]=1
        frame["is_test"]=(frame.MatchDate>=CUT).astype(int)
        # Holdout outcomes are not passed to R even if the package promises to exclude them.
        frame.loc[frame.is_test==1,["home_goals","away_goals"]]=0
        frame[["periods","home_team","away_team","home_goals","away_goals","is_test"]].to_csv(a.work/"input.csv",index=False)
        return
    draws=pd.read_csv(a.work/"draws.csv")
    diag=json.loads((a.work/"diagnostics.json").read_text())
    grids={"footbayes_bivariate":draw_grid(draws,len(te))}
    means=[]
    for target in ("FTHome","FTAway"):
        model=make_pipeline(OneHotEncoder(handle_unknown="error"),PoissonRegressor(alpha=.01,max_iter=500))
        model.fit(tr[KEY[2:]],tr[target])
        means.append(model.predict(te[KEY[2:]]))
    grids["static_poisson_glm"]=_grid(*means,0.)
    y=states_from(tr)
    share=(y[:,:2].sum()+1)/(y.sum()+2)
    opts=catalog()
    masks=conditional_masks(opts,ym.binomial_table(share))
    # Shared conditional half split: package itself only estimates full-time scores.
    results=[]
    ref=None
    for name in ("static_poisson_glm","footbayes_bivariate"):
        rows,fams=metrics(np.einsum("nha,hac->nc",grids[name],masks),states_from(te),opts)
        avg=np.mean(list(fams.values()),axis=0)
        if ref is None:
            ref=avg
        delta=avg-ref
        results.append(dict(model=name,mean_family_logloss=float(avg.mean()),delta_vs_glm=float(delta.mean()),
                            paired_week_ci=paired_ci(delta,te.MatchDate),options=rows))
        print(name,len(te),float(avg.mean()),flush=True)
    report=dict(status="research_only_fixed_cutoff",input_sha256=hashlib.sha256(a.input.read_bytes()).hexdigest(),
                train_n=len(tr),test_n=len(te),test_start=str(te.MatchDate.min()),test_end=str(te.MatchDate.max()),
                diagnostics=diag,results=results,limitations=["E0 only, teams seen during training only.",
                "Both models fixed at July 1; no in-season update.",
                "Half outcomes are derived from identical past-only binomial table, not footBayes-native.",
                "Posterior simulation error, finite support, no odds or prospective validation."])
    (a.work/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False))


if __name__=="__main__":
    main()
