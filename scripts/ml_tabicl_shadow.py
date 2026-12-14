"""Bounded CPU TabICLv2 pilot; score-derived options, matched training/test context."""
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

from advanced_ml_shadow import KEY, SCORES, FEATURES, clean, features, paired_ci
from advanced_ml_all_markets import catalog, states_from, group, class_templates
from ml_season_goal_reference import empirical_masks, metrics

CHECKPOINT = "tabicl-classifier-v2-20260212.ckpt"


def split(d, year, context=3000, test_size=512):
    past=d[d.MatchDate.dt.year<year].sort_values(["MatchDate",*KEY[:1],*KEY[2:]])
    future=d[d.MatchDate.dt.year==year]
    if len(past)<context or len(future)<test_size:
        raise ValueError("Insufficient pilot data")
    return past.tail(context),future.sample(n=test_size,random_state=42).sort_values(KEY)


def benchmark(d):
    from tabicl import TabICLClassifier
    from catboost import CatBoostClassifier
    opts=catalog()
    results=[]
    for year in (2024,2025,2026):
        tr,te=split(d,year)
        yt,y=states_from(tr),states_from(te)
        support,classes,templates=class_templates(yt)
        masks=empirical_masks(opts,support,templates)
        xtr,xte=tr[FEATURES].to_numpy(float),te[FEATURES].to_numpy(float)
        base=None
        models={
            "logistic":make_pipeline(StandardScaler(),LogisticRegression(max_iter=500)),
            "catboost":CatBoostClassifier(iterations=250,depth=5,learning_rate=.04,
                random_seed=42,thread_count=2,verbose=False,allow_writing_files=False),
            "tabicl_v2":TabICLClassifier(checkpoint_version=CHECKPOINT,device="cpu",
                n_estimators=2,batch_size=1,random_state=42,n_jobs=2,verbose=False),
        }
        for name,model in models.items():
            start=perf_counter()
            model.fit(xtr,group(yt))
            fit=perf_counter()-start
            if not np.array_equal(model.classes_,classes):
                raise ValueError("Class order mismatch")
            start=perf_counter()
            p=model.predict_proba(xte)
            pred=perf_counter()-start
            rows,fams=metrics(p@masks,y,opts)
            avg=np.mean(list(fams.values()),axis=0)
            if base is None:
                base=avg
            delta=avg-base
            results.append(dict(year=year,model=name,train_n=len(tr),test_n=len(te),
                mean_family_logloss=float(avg.mean()),delta_vs_logistic=float(delta.mean()),
                paired_week_ci=paired_ci(delta,te.MatchDate),fit_seconds=fit,predict_seconds=pred,
                options=rows))
            print(year,name,round(float(avg.mean()),6),"fit",round(fit,3),"predict",round(pred,3),flush=True)
    return results


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    raw=pd.read_csv(a.input,usecols=KEY+SCORES,low_memory=False)
    d=clean(raw)
    df=features(d).merge(d[KEY+SCORES],on=KEY,validate="one_to_one")
    report=dict(status="bounded_research_pilot_not_promotion",checkpoint=CHECKPOINT,
        input_sha256=hashlib.sha256(a.input.read_bytes()).hexdigest(),
        versions={p:md.version(p) for p in ("tabicl","torch","numpy","scikit-learn","catboost")},
        results=benchmark(df),limitations=["CPU pilot only: 3000 recent training matches and 512 sampled test matches per calendar year.",
        "All three classifiers use identical training context and empirical templates.",
        "No full archive or odds reference; no prospective holdout.",
        "Published checkpoint training provenance is not independently audited; no deployment decision."])
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False),encoding="utf-8")


if __name__=="__main__":
    main()
