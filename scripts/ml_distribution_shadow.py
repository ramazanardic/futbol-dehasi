"""Research-only four-count distribution benchmark on the full score market catalog.

NGBoost and regularized Poisson regression share features and chronological splits.
Conditional independence of the four goal counts is a hypothesis, not established.
"""
import argparse
import hashlib
import importlib.metadata as md
import json
from pathlib import Path
from time import perf_counter
import resource

import numpy as np
import pandas as pd
from scipy.stats import poisson
from sklearn.linear_model import PoissonRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

from advanced_ml_shadow import KEY, SCORES, FEATURES, clean, features, losses, paired_ci
from advanced_ml_all_markets import catalog, event_classes, states_from, view

CAP = 10
BATCH = 96
TAIL_LIMIT = .001


def joint_batch(marginals):
    """Truncate the joint support, verify omitted mass and normalize explicitly."""
    p = np.asarray(marginals, float)
    if p.ndim != 3 or p.shape[1] != 4 or not np.isfinite(p).all() or (p < 0).any():
        raise ValueError("Invalid marginals")
    mass = p.sum(axis=2)
    if (mass > 1+1e-9).any() or (mass <= 0).any():
        raise ValueError("Invalid marginal mass")
    omitted = 1 - mass.prod(axis=1)
    if omitted.max() > TAIL_LIMIT:
        raise ValueError(f"Truncation guard: omitted mass {omitted.max():.6g}")
    p = p / mass[:, :, None]
    joint = np.einsum("ni,nj,nk,nl->nijkl", p[:,0], p[:,1], p[:,2], p[:,3], optimize=True)
    return joint.reshape(len(p), -1), omitted


def fit_means(name, xtr, xte, ytr):
    if name == "poisson_glm":
        def factory():
            return make_pipeline(StandardScaler(), PoissonRegressor(alpha=.1, max_iter=500))
    elif name == "ngboost_poisson":
        from ngboost import NGBRegressor
        from ngboost.distns import Poisson

        def factory():
            return NGBRegressor(Dist=Poisson, Base=DecisionTreeRegressor(max_depth=3, min_samples_leaf=100),
                                n_estimators=150, learning_rate=.03, random_state=42, verbose=False)
    else:
        raise ValueError(name)
    means = []
    fit_s = predict_s = 0.
    for col in ytr.T:
        model = factory()
        start = perf_counter()
        model.fit(xtr, col)
        fit_s += perf_counter() - start
        start = perf_counter()
        mu = model.predict(xte)
        predict_s += perf_counter() - start
        means.append(mu)
    means = np.column_stack(means)
    if not np.isfinite(means).all() or (means <= 0).any():
        raise ValueError(f"Invalid predicted means: {name}")
    return means, fit_s, predict_s


def score_options(mu, observed, options, masks):
    # Matrix projections from a single coherent four-score distribution.
    p = poisson.pmf(np.arange(CAP+1)[None,None,:], mu[:,:,None])
    projected = np.empty((len(mu), masks.shape[1]), dtype=np.float64)
    omitted = []
    start = perf_counter()
    for begin in range(0, len(mu), BATCH):
        end = min(len(mu), begin+BATCH)
        joint, tail = joint_batch(p[begin:end])
        projected[begin:end] = joint @ masks
        omitted.extend(tail.tolist())
    projection_s = perf_counter()-start
    rows, offset, family_losses = [], 0, {}
    g = view(observed)
    for fam, opt, k in options:
        y = event_classes(fam, opt, k, g)
        if k == 2:
            positive = np.clip(projected[:,offset], 0, 1)
            prob = np.column_stack((1-positive,positive))
            offset += 1
        else:
            prob = np.clip(projected[:,offset:offset+k], 0, 1)
            offset += k
        ll, br = losses(prob, y)
        rows.append(dict(family=fam, option=opt, n=len(y), log_loss=float(ll.mean()),
                         brier_sum=float(br.mean()), class_counts=np.bincount(y,minlength=k).tolist(),
                         mean_prob=prob.mean(0).tolist()))
        family_losses.setdefault(fam, []).append(ll)
    family_avg = {f:np.mean(v,axis=0) for f,v in family_losses.items()}
    return rows, family_avg, float(max(omitted)), projection_s


def benchmark(df):
    options = catalog()
    support = np.indices((CAP+1,)*4).reshape(4,-1).T
    g = view(support)
    parts = []
    for fam, opt, k in options:
        y = event_classes(fam,opt,k,g)
        parts.append(y[:,None] if k == 2 else np.eye(k)[y])
    masks = np.ascontiguousarray(np.concatenate(parts,axis=1),dtype=float)
    results = []
    for year in (2024,2025,2026):
        tr,te = df[df.MatchDate.dt.year<year],df[df.MatchDate.dt.year==year]
        if len(tr)<1000 or len(te)<100:
            raise ValueError(f"Insufficient sample {year}")
        train_y,test_y = states_from(tr),states_from(te)
        xtr,xte = tr[FEATURES].to_numpy(float),te[FEATURES].to_numpy(float)
        # Training-only overall half share, with current causal form rates.
        hshare = (train_y[:,0].sum()+1)/(train_y[:,[0,2]].sum()+2)
        ashare = (train_y[:,1].sum()+1)/(train_y[:,[1,3]].sum()+2)
        mh,ma = te.mu_h.to_numpy(),te.mu_a.to_numpy()
        reference = np.column_stack((mh*hshare,ma*ashare,mh*(1-hshare),ma*(1-ashare)))
        predictions = {"form_poisson": (reference,0.,0.)}
        for name in ("poisson_glm","ngboost_poisson"):
            predictions[name] = fit_means(name,xtr,xte,train_y)
        base_families = None
        for model,(mu,fit_s,pred_s) in predictions.items():
            options_rows,fams,tail,projection_s = score_options(mu,test_y,options,masks)
            if base_families is None:
                base_families = fams
            joint_ll = -poisson.logpmf(test_y,mu).sum(1)
            family_balanced = np.mean(list(fams.values()),axis=0)
            baseline = np.mean(list(base_families.values()),axis=0)
            family_report = []
            for family, ll in fams.items():
                delta = ll-base_families[family]
                family_report.append(dict(family=family,mean_option_logloss=float(ll.mean()),
                                          delta_vs_form=float(delta.mean()),paired_week_ci=paired_ci(delta,te.MatchDate)))
            results.append(dict(year=year,model=model,train_n=len(tr),test_n=len(te),
                                exact_joint_logloss=float(joint_ll.mean()),
                                family_balanced_logloss=float(family_balanced.mean()),
                                delta_vs_form=float((family_balanced-baseline).mean()),
                                paired_week_ci=paired_ci(family_balanced-baseline,te.MatchDate),
                                max_omitted_mass=tail,fit_seconds=fit_s,predict_seconds=pred_s,
                                projection_seconds=projection_s,process_peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                                families=family_report,options=options_rows))
            print(year,model,"joint_logloss",round(float(joint_ll.mean()),6),
                  "family_balanced",round(float(family_balanced.mean()),6),"fit_seconds",round(fit_s,2),flush=True)
    return results


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--input",type=Path,default=Path("data/matches.csv"))
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    raw=pd.read_csv(args.input,usecols=KEY+SCORES,low_memory=False)
    d=clean(raw)
    df=features(d).merge(d[KEY+SCORES],on=KEY,validate="one_to_one")
    report=dict(status="research_only_not_promotion",input_sha256=hashlib.sha256(args.input.read_bytes()).hexdigest(),
                versions={p:md.version(p) for p in ("numpy","pandas","scipy","scikit-learn","ngboost")},
                options=len(catalog()),feature_n=len(df),results=benchmark(df),
                limitations=["Independent four-count Poisson hypothesis; no market odds or production engine parity.",
                             "Finite support for option projections; exact untruncated joint log score.",
                             "RSS is cumulative process peak, not per-model isolated memory.",
                             "Exploratory confidence intervals not corrected for multiplicity.",
                             "Score-derived catalog only; counts, timing and player outcomes require separate experiments."])
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False),encoding="utf-8")


if __name__=="__main__":
    main()
