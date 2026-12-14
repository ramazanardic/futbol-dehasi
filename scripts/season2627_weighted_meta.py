"""V3: coherent constrained mixtures, chronological weekly fitting, no production writes.

Frozen source replay, development through 2026-10-04, diagnostic evaluation thereafter.
The historical season was already examined; this is NOT an independent blind test.
"""
from __future__ import annotations

import argparse
from collections import defaultdict, Counter
from datetime import date
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from timesfm_shadow import LEAGUES

CUT="2026-10-05"  # Monday; a fixed chronological split, not a searched optimum.
OBJECTIVE={"1:1x2":3,"4:over_2.5":2,"7:btts":2,"11:1x2":3,"12:1x2":3,"13:htft":9}
BASE={"stat":"Yari Motoru (stat)","price":"Yari Motoru (piyasa)"}
STAT=("Ilk Motor (replay)","GAS-Poisson","Market Ratings","Dixon-Coles","Bivariate Poisson","Pi Ratings")
CAP={"stat":.30,"price":.15}
MIN_GLOBAL=120
MIN_LOCAL=60
MIN_WEEKS=6
REG=.02
EPS=1e-12


def export_row(league,day,home,away,actual,refs,pure,mean):
    names=set(BASE.values())|set(STAT)
    candidates={n:refs[n] for n in sorted(names) if n in refs}
    candidates["TimesFM"]=pure
    candidates["LongMean"]=mean
    markets=set(actual)
    for n,p in candidates.items():
        if set(p)!=markets:
            raise ValueError(f"Joint market coverage mismatch: {n}")
    return dict(league=league,day=day,home=home,away=away,actual=actual,candidates=candidates)


def names_for(route,signal):
    return (BASE[route],*STAT,signal)


def distribution(row,name,m,route):
    p=row["candidates"].get(name)
    # Missing historical market-rating model receives the route baseline; never a fabricated prediction.
    if p is None and name=="Market Ratings":
        p=row["candidates"][BASE[route]]
    if p is None:
        raise ValueError(f"Missing candidate {name}")
    q=np.asarray(p[m],float)
    y=row["actual"][m]
    if q.ndim!=1 or not 0<=y<len(q) or not np.isfinite(q).all() or (q<-1e-9).any() or not np.isclose(q.sum(),1,atol=1e-5):
        raise ValueError("Invalid outcome distribution")
    q=np.maximum(q,0.)
    return q/q.sum()


def design(rows,route,signal):
    names=names_for(route,signal)
    x=[];scale=[]
    for row in rows:
        for m,k in OBJECTIVE.items():
            y=row["actual"][m]
            p=[distribution(row,n,m,route) for n in names]
            if any(len(v)!=k for v in p):
                raise ValueError("Objective class count mismatch")
            x.append([v[y] for v in p])
            scale.append(1/np.log(k))
    return np.asarray(x,float).reshape(-1,len(names)),np.asarray(scale,float)


def baseline_weights(route,signal):
    w=np.zeros(len(names_for(route,signal)));w[0]=1.
    return w


def fit_weights(x,s,prior,route):
    if len(x)==0:
        return prior.copy()
    bounds=[(1-CAP[route],1.)]+[(0.,CAP[route])]*(len(prior)-2)+[(0.,min(.15,CAP[route]))]
    def objective(w):
        z=np.maximum(x@w,EPS)
        loss=-np.mean(s*np.log(z))+REG*np.sum((w-prior)**2)
        grad=-(x.T@(s/z))/len(x)+2*REG*(w-prior)
        return float(loss),grad
    r=minimize(objective,prior,jac=True,method="SLSQP",bounds=bounds,
               constraints=[dict(type="eq",fun=lambda w:w.sum()-1,jac=lambda w:np.ones(len(w)))],
               options={"ftol":1e-10,"maxiter":150})
    if not r.success or not np.isfinite(r.x).all() or abs(r.x.sum()-1)>1e-7:
        raise RuntimeError(f"Weight optimization failed: {r.message}")
    w=np.maximum(r.x,0.);w/=w.sum()
    if w[0]<1-CAP[route]-1e-7 or w[-1]>.15+1e-7:
        raise ValueError("Weight cap violated")
    return w


def week(day):
    y,w=date.fromisoformat(day).isocalendar()[:2]
    return f"{y}-{w:02d}"


def ready(rows,minimum):
    return len(rows)>=minimum and len({week(r["day"]) for r in rows})>=MIN_WEEKS


def learn(rows,route,signal):
    prior=baseline_weights(route,signal)
    if not ready(rows,MIN_GLOBAL):
        return prior,{}
    x,s=design(rows,route,signal)
    global_w=fit_weights(x,s,prior,route)
    by=defaultdict(list)
    for r in rows: by[r["league"]].append(r)
    local={}
    for lg,ls in by.items():
        if ready(ls,MIN_LOCAL):
            xx,ss=design(ls,route,signal)
            candidate=fit_weights(xx,ss,global_w,route)
            # fixed shrinkage: a 60-match league gets less than half local influence.
            a=len(ls)/(len(ls)+100.)
            local[lg]=(1-a)*global_w+a*candidate
    return global_w,local


def choose(policy,lg):
    global_w,local=policy
    return local.get(lg,global_w)


def loss(p,y):
    one=np.zeros(len(p));one[y]=1.
    return np.array([-np.log(max(p[y],EPS)),np.sum((p-one)**2),float(np.argmax(p)==y)])


def report_metric(ws):
    w=np.array([ws[k] for k in sorted(ws)])
    z=w.sum(axis=0);n=int(z[0])
    a,b=z[1:4]/n,z[4:7]/n
    ci=None
    if len(w)>=10:
        rng=np.random.default_rng(2627)
        draw=w[rng.integers(len(w),size=(4000,len(w)))].sum(axis=1)
        ci=np.quantile((draw[:,1]-draw[:,4])/draw[:,0],[.025,.975]).tolist()
    return dict(n=n,weeks=len(w),candidate_logloss=float(a[0]),reference_logloss=float(b[0]),
                relative_logloss_gain_pct=float(100*(b[0]-a[0])/b[0]) if b[0]>0 else None,
                candidate_brier=float(a[1]),reference_brier=float(b[1]),
                candidate_accuracy=float(a[2]),reference_accuracy=float(b[2]),paired_ci95=ci)


def run_route(rows,route):
    rows=[r for r in rows if BASE[route] in r["candidates"]]
    dev=[r for r in rows if r["day"]<CUT]
    test=[r for r in rows if r["day"]>=CUT]
    if not ready(dev,MIN_GLOBAL) or not test:
        raise ValueError(f"Insufficient split coverage: {route}")
    frozen=learn(dev,route,"TimesFM")
    frozen_control=learn(dev,route,"LongMean")
    by=defaultdict(list)
    for r in test: by[week(r["day"])].append(r)
    score=defaultdict(lambda:defaultdict(lambda:np.zeros(7)))
    corr=defaultdict(list)
    composite=defaultdict(lambda:defaultdict(lambda:np.zeros(3)))
    weights=[]
    history=list(dev)
    names=names_for(route,"TimesFM")
    for w,rs in sorted(by.items()):
        if max(r["day"] for r in history)>=min(r["day"] for r in rs):
            raise ValueError("Current-week leakage")
        live=learn(history,route,"TimesFM")
        control=learn(history,route,"LongMean")
        for lg in sorted({r["league"] for r in rs}):
            weights.append(dict(week=w,league=lg,history_n=len(history),
                                latest_history=max(r["day"] for r in history),
                                rolling=choose(live,lg).tolist(),
                                frozen=choose(frozen,lg).tolist(),
                                rolling_control=choose(control,lg).tolist()))
        for r in rs:
            lg=r["league"]
            wf=choose(frozen,lg);wr=choose(live,lg)
            wc=choose(control,lg);wfc=choose(frozen_control,lg)
            objective_losses=defaultdict(float)
            for m,y in r["actual"].items():
                p=np.stack([distribution(r,n,m,route) for n in names])
                q=p.copy();q[-1]=distribution(r,"LongMean",m,route)
                preds={"baseline":p[0],"frozen":wf@p,"rolling":wr@p,
                       "frozen_control":wfc@q,"rolling_control":wc@q,
                       "fixed_timesfm15":.85*p[0]+.15*p[-1],
                       "fixed_mean15":.85*p[0]+.15*q[-1]}
                losses={n:loss(v,y) for n,v in preds.items()}
                if m in OBJECTIVE:
                    for model,ls in losses.items():
                        objective_losses[model]+=float(ls[0])/(len(OBJECTIVE)*np.log(OBJECTIVE[m]))
                for cand,ref in (("frozen","baseline"),("rolling","baseline"),
                                 ("rolling_control","baseline"),("frozen_control","baseline"),
                                 ("fixed_timesfm15","baseline"),("fixed_mean15","baseline"),
                                 ("rolling","rolling_control"),("frozen","frozen_control")):
                    score[m,cand,ref][w]+=np.r_[1,losses[cand],losses[ref]]
                if m in OBJECTIVE or m=="4:over_5.5":
                    corr[m].append(1-p[:,y])
            for cand,ref in (("frozen","baseline"),("rolling","baseline"),
                             ("frozen_control","baseline"),("rolling_control","baseline"),
                             ("frozen","frozen_control"),("rolling","rolling_control"),
                             ("fixed_timesfm15","fixed_mean15")):
                composite[cand,ref][w]+=np.array([1,objective_losses[cand],objective_losses[ref]])
        # Release outcomes only after all predictions in this week.
        history.extend(rs)
    metrics=[dict(market=m,candidate=c,reference=b,**report_metric(v))
             for (m,c,b),v in sorted(score.items())]
    objectives=[]
    for (cand,ref),ws in sorted(composite.items()):
        a=np.array([ws[k] for k in sorted(ws)])
        n=int(a[:,0].sum())
        x,y=a[:,1:].sum(axis=0)/n
        ci=None
        if len(a)>=10:
            rng=np.random.default_rng(2627)
            z=a[rng.integers(len(a),size=(20000,len(a)))].sum(axis=1)
            # Four primary comparisons are predeclared in prospective contract.
            # Historical diagnostic only; adjusted for both variants and routes (8 comparisons).
            ci=np.quantile((z[:,1]-z[:,2])/z[:,0],[.05/16,1-.05/16]).tolist()
        objectives.append(dict(candidate=cand,reference=ref,n=n,weeks=len(a),
                               candidate_loss=float(x),reference_loss=float(y),
                               relative_gain_pct=float(100*(y-x)/y) if y>0 else None,
                               adjusted_ci95=ci))
    correlations={}
    for m,ls in corr.items():
        z=np.asarray(ls)
        c=[]
        for i in range(z.shape[1]):
            row=[]
            for j in range(z.shape[1]):
                row.append(float(np.corrcoef(z[:,i],z[:,j])[0,1])
                           if np.std(z[:,i])>1e-12 and np.std(z[:,j])>1e-12 else None)
            c.append(row)
        correlations[m]=dict(n=len(z),names=list(names),matrix=c)
    return dict(route=route,development=len(dev),evaluation=len(test),candidate_names=list(names),
                absent_market_ratings=sum("Market Ratings" not in r["candidates"] for r in test),
                frozen_global=frozen[0].tolist(),weights=weights,metrics=metrics,composite_objective=objectives,
                observed_class_error_correlations=correlations)


def read_rows(root):
    files=sorted(root.glob("*-predictions.jsonl"))
    if {p.name.removesuffix("-predictions.jsonl") for p in files}!=set(LEAGUES):
        raise ValueError("Incomplete league coverage")
    rows=[];seen=set()
    for p in files:
        league=p.name.removesuffix("-predictions.jsonl")
        for line in p.read_text().splitlines():
            r=json.loads(line)
            key=(r["league"],r["day"],r["home"],r["away"])
            if r["league"]!=league or key in seen or not "2026-07-01"<=r["day"]<"2026-12-14":
                raise ValueError("Duplicate or invalid fixture")
            seen.add(key);rows.append(r)
    return sorted(rows,key=lambda r:(r["day"],r["league"],r["home"],r["away"]))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    rows=read_rows(a.input)
    routes=[run_route(rows,r) for r in BASE]
    report=dict(status="historical_weighted_meta_diagnostic",cut=CUT,objective=OBJECTIVE,
                caps=CAP,minimum_global=MIN_GLOBAL,minimum_local=MIN_LOCAL,minimum_weeks=MIN_WEEKS,
                regularization=REG,leagues=list(LEAGUES),fixture_count=len(rows),routes=routes,
                limitations=["Historical evaluation already seen; independent prospective validation required.",
                             "One nonnegative weight vector for every joint-derived goal/half market.",
                             "Frozen and rolling variants reported separately; rolling only uses earlier weeks.",
                             "Market Ratings absence falls back to same route baseline; counts reported.",
                             "Observed-class residual correlations are descriptive, not causal.",
                             "Preclosing market quote timing not synchronized with actual historical model calls.",
                             "No count, player, goal-minute or live betting integration; no ROI."])
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,allow_nan=False,ensure_ascii=False)+"\n")
    for r in routes:
        print(json.dumps({k:v for k,v in r.items() if k not in ("weights","metrics","observed_class_error_correlations")}))
        print(json.dumps([m for m in r["metrics"] if m["market"] in (*OBJECTIVE,"4:over_5.5") and m["candidate"] in ("rolling","frozen")],ensure_ascii=False))


if __name__=="__main__":
    main()
