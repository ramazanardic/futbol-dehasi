"""Matched count-model blend, with weights fitted only on prior calendar years."""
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

from advanced_ml_shadow import KEY, SCORES, FEATURES, LEAGUES, is_women_match, clean, features, losses, paired_ci
from advanced_ml_count_markets import CORNER, CARD, prepare, group, options, event
from ml_count_history_ablation import count_history
from ml_count_component_reference import replay
from ml_count_forward_preflight import candidate_weights

NAMES = ("current_ratings", "logistic_counts", "catboost_counts")


def blend_weights(q):
    """q contains observed-class probabilities from earlier out-of-sample forecasts."""
    q = np.asarray(q, float)
    if q.ndim != 3 or q.shape[0] != len(NAMES) or not np.isfinite(q).all() or (q<0).any() or (q>1).any():
        raise ValueError("Invalid probability tensor")
    anchor = np.eye(len(NAMES))[0]
    def objective(w):
        return float(-np.log(np.clip(np.tensordot(w,q,axes=1),1e-12,1)).mean()
                     + .001*np.sum((w-anchor)**2))
    fit = minimize(objective,anchor,method="SLSQP",bounds=[(0,1)]*len(NAMES),
                   constraints=[dict(type="eq",fun=lambda w:w.sum()-1)],
                   options=dict(maxiter=150,ftol=1e-10))
    if not fit.success:
        raise ValueError(f"Optimization failed: {fit.message}")
    w = np.clip(fit.x,0,1)
    return w/w.sum()



def fit_count_projection(states, kind):
    """Conditional event probabilities by group, fitted only on caller-supplied training rows."""
    states = np.asarray(states)
    width = {"corners": 2, "cards": 4}.get(kind)
    if width is None or states.ndim != 2 or states.shape[1] != width:
        raise ValueError("Unexpected count state dimensions")
    if not len(states) or not np.issubdtype(states.dtype, np.integer) or (states < 0).any():
        raise ValueError("Training states must be nonnegative integers")
    support, freq = np.unique(states, axis=0, return_counts=True)
    classes = np.unique(group(states, kind))
    groups = group(support, kind)
    templates = np.stack([np.where(groups == key, freq, 0) for key in classes]).astype(float)
    templates /= templates.sum(1, keepdims=True)
    return classes, templates @ np.column_stack([event(name, support, kind) for name in options(kind)])


def frozen_single_count_probabilities(policy, kind, projection, grouped, ratings):
    """Price one offline fixture from fitted model outputs; no capture or production hooks.

    Each grouped vector must include its estimator's class order. The caller
    must supply a pre-kickoff feature snapshot and past-only fitted models and
    projection. The historical ratings component is not interchangeable with
    the daily LightGBM control.
    """
    weights = candidate_weights(policy, kind)
    catalog = options(kind)
    if set(ratings) != set(catalog):
        raise ValueError("Ratings options must match the frozen catalog")
    base = np.asarray([ratings[key] for key in catalog], float)
    classes, masks = map(np.asarray, projection)
    if (classes.ndim != 1 or not len(classes) or len(np.unique(classes)) != len(classes)
            or masks.shape != (len(classes), len(catalog))
            or not np.isfinite(masks).all() or (masks < -1e-12).any() or (masks > 1 + 1e-12).any()
            or not np.isfinite(base).all() or (base < 0).any() or (base > 1).any()):
        raise ValueError("Invalid count projection or ratings probabilities")
    expected = set(NAMES) - {"current_ratings"}
    if set(grouped) != expected:
        raise ValueError("Grouped member names must match the frozen policy")
    out = weights["current_ratings"] * base
    for name in NAMES[1:]:
        member_classes, probabilities = grouped[name]
        if not np.array_equal(member_classes, classes):
            raise ValueError(f"Class order mismatch: {name}")
        mass = np.asarray(probabilities, float)
        if (mass.shape != (len(classes),) or not np.isfinite(mass).all()
                or (mass < 0).any() or (mass > 1).any() or not np.isclose(mass.sum(), 1, atol=1e-12, rtol=0)):
            raise ValueError(f"Invalid probability mass: {name}")
        out += weights[name] * (mass @ masks)
    return dict(zip(catalog, np.clip(out, 0, 1).tolist()))


def single_fixture_features(raw, kind, division, kickoff, home, away):
    """Return research model features, not outcomes, from strictly prior UTC days.

    The internal target row is a query marker. The batch builders read feature
    state before processing all results on that day; only features are returned.
    This does not authenticate when the caller obtained the archive.
    """
    cols = {"corners": CORNER, "cards": CARD}.get(kind)
    timestamp = pd.to_datetime(kickoff, utc=True, errors="coerce")
    if not isinstance(timestamp, pd.Timestamp):
        raise ValueError("Invalid kickoff")
    day = timestamp.tz_convert(None).normalize()
    if (cols is None or division not in LEAGUES or pd.isna(day)
            or any(not isinstance(t, str) or not t or t != t.strip() for t in (home, away))
            or home == away or is_women_match(division, home, away)):
        raise ValueError("Invalid research fixture")
    if not set(KEY + SCORES + cols).issubset(raw.columns):
        raise ValueError("Archive is missing required feature inputs")
    days = pd.to_datetime(raw.MatchDate, utc=True, errors="coerce").dt.tz_convert(None).dt.normalize()
    prior = raw.loc[(days < day) & (raw.Division == division)]
    scored = clean(prior, end_day=day)
    counted = prepare(prior, scored, cols)
    marker = dict(zip(KEY, (division, day, home, away), strict=True))
    # No current/future fixture from the source survives the cutoff, and this
    # query marker is sorted onto the last day, so its dummy values are unused.
    query = {**marker, **dict.fromkeys(SCORES + cols, 0)}
    goal = features(pd.concat([scored, pd.DataFrame([query])], ignore_index=True))
    if goal.empty:
        raise ValueError("Insufficient prior goal history")
    count, names = count_history(pd.concat([counted, pd.DataFrame([query])], ignore_index=True), cols)
    for key, value in marker.items():
        goal = goal.loc[goal[key] == value]
        count = count.loc[count[key] == value]
    if len(goal) != 1 or len(count) != 1:
        raise ValueError("Insufficient or ambiguous prior fixture history")
    return pd.concat([goal[FEATURES].reset_index(drop=True), count[names].reset_index(drop=True)], axis=1)


def evaluate(d, rows, kind, cols, extra):
    from catboost import CatBoostClassifier
    opts = options(kind)
    ref = {r[0]:r for r in rows}
    if len(ref)!=len(rows):
        raise ValueError("Duplicate component fixture")
    previous = []
    results = []
    for year in (2024,2025,2026):
        tr,te = d[d.MatchDate.dt.year<year],d[d.MatchDate.dt.year==year]
        keys = list(te[KEY].itertuples(index=False,name=None))
        if len(tr)<1000 or len(te)<100 or any(k not in ref for k in keys):
            raise ValueError("Insufficient or mismatched sample")
        ts,ys = tr[cols].to_numpy(int),te[cols].to_numpy(int)
        if not np.array_equal(ys,np.asarray([ref[k][3] for k in keys],int)):
            raise ValueError("Outcome mismatch")
        tg = group(ts,kind)
        classes,masks = fit_count_projection(ts,kind)
        y = np.column_stack([event(o,ys,kind) for o in opts]).astype(int)
        pred = {"current_ratings":np.stack([ref[k][2] for k in keys])}
        models = {
            "logistic_counts":make_pipeline(StandardScaler(),LogisticRegression(max_iter=500)),
            "catboost_counts":CatBoostClassifier(iterations=250,depth=5,learning_rate=.04,
                random_seed=42,thread_count=2,verbose=False,allow_writing_files=False)}
        for name,model in models.items():
            model.fit(tr[FEATURES+extra],tg)
            if not np.array_equal(model.classes_,classes):
                raise ValueError("Class order mismatch")
            pred[name] = model.predict_proba(te[FEATURES+extra]) @ masks
        for name,p in pred.items():
            if p.shape!=y.shape or not np.isfinite(p).all() or (p<-1e-8).any() or (p>1+1e-8).any():
                raise ValueError(f"Invalid probabilities {name}")
            pred[name]=np.clip(p,0,1)
        q=np.stack([np.where(y==1,pred[n],1-pred[n]) for n in NAMES])
        if previous:
            w=blend_weights(np.concatenate(previous,axis=1))
            pred["past_only_blend"]=sum(w[i]*pred[n] for i,n in enumerate(NAMES))
            pred["equal_blend"]=sum(pred[n] for n in NAMES)/len(NAMES)
            ref_ll=None
            metrics=[]
            for name,p in pred.items():
                ll,br=[],[]
                for j,o in enumerate(opts):
                    a,b=losses(np.column_stack([1-p[:,j],p[:,j]]),y[:,j])
                    ll.append(a)
                    br.append(b)
                avg=np.mean(ll,axis=0)
                if ref_ll is None:
                    ref_ll=avg
                delta=avg-ref_ll
                metrics.append(dict(model=name,mean_option_logloss=float(avg.mean()),
                    mean_option_brier=float(np.mean(br)),delta_vs_current=float(delta.mean()),
                    paired_week_ci=paired_ci(delta,te.MatchDate),
                    options=[dict(option=o,logloss=float(a.mean()),brier_sum=float(b.mean()))
                             for o,a,b in zip(opts,ll,br)]))
                print(year,kind,name,len(te),round(float(avg.mean()),6),flush=True)
            results.append(dict(year=year,family=kind,test_n=len(te),weights=dict(zip(NAMES,w.tolist())),
                                fit_years=list(range(2024,year)),results=metrics))
            print("weights",year,kind,w.tolist(),flush=True)
        previous.append(q)
    return results


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    raw=pd.read_csv(a.input,usecols=lambda c:c in KEY+SCORES+CORNER+CARD,low_memory=False)
    clean_df=clean(raw)
    goal=features(clean_df)
    results=[]
    for kind,cols in (("corners",CORNER),("cards",CARD)):
        valid=prepare(raw,clean_df,cols)
        h,extra=count_history(valid,cols)
        d=goal.merge(valid[KEY+cols],on=KEY,validate="one_to_one").merge(h,on=KEY,validate="one_to_one")
        rows=replay(valid,d,kind,cols)
        results.extend(evaluate(d,rows,kind,cols,extra))
    report=dict(status="research_only_not_promotion",input_sha256=hashlib.sha256(a.input.read_bytes()).hexdigest(),
                results=results,limitations=["Full-time corner/card counts only; internal settlement definitions.",
                "One convex blend per count distribution; no independent option weighting.",
                "2024 fit-only; 2025/2026 test with weights fitted on previous out-of-sample forecasts.",
                "Current static league parameters may include hindsight; no full production or true prospective validation.",
                "No odds, referee inputs, or evidence of financial returns."])
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False))


if __name__=="__main__":
    main()
