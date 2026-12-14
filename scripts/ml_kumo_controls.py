"""Stronger matched controls for Kumo's small-context relational pilot."""
import argparse
import hashlib
import importlib.metadata as md
import json
from pathlib import Path
from time import perf_counter

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from advanced_ml_shadow import KEY, SCORES, clean, paired_ci
from advanced_ml_all_markets import catalog, states_from
from ml_chronos2_shadow import histories, combine
from ml_tabpfn_shadow import partition, templates_for
from ml_season_goal_reference import empirical_masks, metrics
from ml_kumo_shadow import CONTEXT, local_predict


def aggregate(x):
    return np.concatenate([x.mean(-1).reshape(len(x),-1),
                           x[...,-5:].mean(-1).reshape(len(x),-1),
                           combine(x.mean(-1))],axis=1)


def main():
    import torch
    from catboost import CatBoostClassifier
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    torch.set_num_threads(2)
    raw=pd.read_csv(a.input,usecols=KEY+SCORES,low_memory=False)
    d,ctx=histories(clean(raw),context=CONTEXT)
    opts=catalog()
    results=[]
    for year in (2024,2025,2026):
        tr=d[d.MatchDate.dt.year<year].tail(512)
        te=d[d.MatchDate.dt.year==year].sample(n=128,random_state=42).sort_values(KEY)
        xt,xq=ctx[tr.index],ctx[te.index]
        yt,obs=states_from(tr),states_from(te)
        y=partition(yt)
        support,classes,t=templates_for(yt)
        masks=empirical_masks(opts,support,t)
        # All controls use the same examples and exact same template mapping.
        prior=np.array([(y==v).mean() for v in classes])
        predictions={"prior":np.repeat(prior[None,:],len(te),axis=0)}
        timings={"prior":0.}
        models=[
            ("logistic_flat_shrunk",make_pipeline(StandardScaler(),LogisticRegression(C=.01,max_iter=500)),
             xt.reshape(len(xt),-1),xq.reshape(len(xq),-1)),
            ("logistic_aggregate",make_pipeline(StandardScaler(),LogisticRegression(C=.1,max_iter=500)),
             aggregate(xt),aggregate(xq)),
            ("catboost_aggregate",CatBoostClassifier(iterations=150,depth=3,learning_rate=.04,
                 random_seed=42,thread_count=2,verbose=False,allow_writing_files=False),
             aggregate(xt),aggregate(xq))]
        for name,model,xtrain,xtest in models:
            start=perf_counter()
            model.fit(xtrain,y)
            if not np.array_equal(model.classes_,classes):
                raise ValueError("Class mismatch")
            predictions[name]=model.predict_proba(xtest)
            timings[name]=perf_counter()-start
        start=perf_counter()
        predictions["kumo_relational"]=local_predict(xt,xq,y)
        timings["kumo_relational"]=perf_counter()-start
        avg={}
        details={}
        for name,prob in predictions.items():
            if prob.shape!=(len(te),len(classes)) or not np.isfinite(prob).all() or (prob<0).any() or not np.allclose(prob.sum(1),1,atol=1e-4):
                raise ValueError("Invalid probabilities")
            rows,fams=metrics(prob@masks,obs,opts)
            avg[name]=np.mean(list(fams.values()),axis=0)
            details[name]=rows
        for name,ll in avg.items():
            delta=ll-avg["logistic_aggregate"]
            row=dict(year=year,model=name,train_n=len(tr),test_n=len(te),
                     mean_family_logloss=float(ll.mean()),delta_vs_aggregate=float(delta.mean()),
                     paired_week_ci=paired_ci(delta,te.MatchDate),seconds=timings[name],
                     options=details[name])
            if name=="kumo_relational":
                row["paired_vs_controls"]={k:dict(delta=float((ll-v).mean()),
                    ci=paired_ci(ll-v,te.MatchDate)) for k,v in avg.items() if k!=name}
            results.append(row)
            print(year,name,len(te),round(float(ll.mean()),6),flush=True)
    report=dict(status="retrospective_reused_sample_diagnostic",input_sha256=hashlib.sha256(a.input.read_bytes()).hexdigest(),
        versions={p:md.version(p) for p in ("structured-data-models","torch","numpy","catboost","scikit-learn")},
        results=results,limitations=["Same 128 test rows per year as original pilot, NOT independent validation.",
        "Stronger controls specified after seeing original result; no model promotion.",
        "No price inputs, no prospective test, no full production parity."])
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False))


if __name__=="__main__":
    main()
