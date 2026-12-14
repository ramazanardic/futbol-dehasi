"""Research-only XGBoostLSS Poisson pilot versus native XGBoost and simple GLM."""
import argparse
import hashlib
import importlib.metadata as md
import json
from pathlib import Path
from time import perf_counter

import numpy as np
import pandas as pd
from scipy.stats import poisson

from advanced_ml_shadow import KEY, SCORES, FEATURES, clean, features, paired_ci
from advanced_ml_all_markets import catalog, event_classes, states_from, view
from ml_distribution_shadow import CAP, fit_means, score_options


def positive_rates(prediction, n):
    p = np.asarray(prediction, float)
    if p.shape != (n,) or not np.isfinite(p).all() or (p <= 0).any():
        raise ValueError("Invalid Poisson rates")
    return p


def fit_xgb(name, xtr, xte, ytr, rounds=150):
    import xgboost as xgb
    from xgboostlss.model import XGBoostLSS
    from xgboostlss.distributions.Poisson import Poisson

    params = dict(max_depth=3, eta=.03, min_child_weight=100, tree_method="hist",
                  nthread=2, seed=42, verbosity=0)
    outputs = []
    fit_s = pred_s = 0.
    for y in ytr.T:
        a, z = xgb.DMatrix(xtr,label=y,nthread=2), xgb.DMatrix(xte,nthread=2)
        start = perf_counter()
        if name == "native_xgb":
            model = xgb.train(dict(params,objective="count:poisson"),a,num_boost_round=rounds)
        elif name == "xgboostlss":
            model = XGBoostLSS(Poisson(response_fn="exp"))
            model.train(dict(params),a,num_boost_round=rounds,verbose_eval=False)
        else:
            raise ValueError(name)
        fit_s += perf_counter()-start
        start = perf_counter()
        p = model.predict(z) if name == "native_xgb" else model.predict(z,pred_type="parameters")["rate"].to_numpy()
        outputs.append(positive_rates(p,len(xte)))
        pred_s += perf_counter()-start
    return np.column_stack(outputs),fit_s,pred_s


def benchmark(df):
    opts = catalog()
    support = np.indices((CAP+1,)*4).reshape(4,-1).T
    g = view(support)
    parts = []
    for f,o,k in opts:
        y = event_classes(f,o,k,g)
        parts.append(y[:,None] if k==2 else np.eye(k)[y])
    masks = np.ascontiguousarray(np.concatenate(parts,axis=1),dtype=float)
    results = []
    for year in (2024,2025,2026):
        tr,te = df[df.MatchDate.dt.year<year],df[df.MatchDate.dt.year==year]
        if len(tr)<1000 or len(te)<100:
            raise ValueError("Insufficient sample")
        xtr,xte = tr[FEATURES].to_numpy(float),te[FEATURES].to_numpy(float)
        yt,y = states_from(tr),states_from(te)
        base = None
        for name in ("poisson_glm","native_xgb","xgboostlss"):
            mu,fit_s,pred_s = (fit_means(name,xtr,xte,yt) if name=="poisson_glm"
                               else fit_xgb(name,xtr,xte,yt))
            rows,families,tail,projection_s=score_options(mu,y,opts,masks)
            avg=np.mean(list(families.values()),axis=0)
            if base is None:
                base=families
            delta=avg-np.mean(list(base.values()),axis=0)
            joint=-poisson.logpmf(y,mu).sum(1)
            result=dict(year=year,model=name,train_n=len(tr),test_n=len(te),
                        exact_joint_logloss=float(joint.mean()),family_balanced_logloss=float(avg.mean()),
                        delta_vs_glm=float(delta.mean()),paired_week_ci=paired_ci(delta,te.MatchDate),
                        fit_seconds=fit_s,predict_seconds=pred_s,projection_seconds=projection_s,
                        max_omitted_mass=tail,options=rows,
                        families=[dict(family=f,mean_option_logloss=float(ll.mean()),
                                       delta_vs_glm=float((ll-base[f]).mean()),
                                       paired_week_ci=paired_ci(ll-base[f],te.MatchDate))
                                  for f,ll in families.items()])
            results.append(result)
            print(year,name,"joint",result["exact_joint_logloss"],"family",result["family_balanced_logloss"],
                  "fit_s",fit_s,flush=True)
    return results


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    raw=pd.read_csv(a.input,usecols=KEY+SCORES,low_memory=False)
    d=clean(raw)
    df=features(d).merge(d[KEY+SCORES],on=KEY,validate="one_to_one")
    report=dict(status="research_only_not_promotion",input_sha256=hashlib.sha256(a.input.read_bytes()).hexdigest(),
                versions={p:md.version(p) for p in ("numpy","pandas","scipy","scikit-learn","xgboost","xgboostlss","torch")},
                options=len(catalog()),feature_n=len(df),results=benchmark(df),
                limitations=["Poisson rate only: no evidence about multi-parameter LSS distributions.",
                             "Independent four-count hypothesis; no odds or full production-engine reference.",
                             "Calendar-year historical test; no genuine forward holdout.",
                             "All 318 score-derived options only; other families measured separately."])
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False),encoding="utf-8")


if __name__=="__main__":
    main()
