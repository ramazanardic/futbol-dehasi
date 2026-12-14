"""Chronos-2 zero-shot pilot on match-indexed team histories, not odds time series."""
import argparse
from collections import defaultdict, deque
import hashlib
import importlib.metadata as md
import json
from pathlib import Path
from time import perf_counter

import numpy as np
import pandas as pd

from advanced_ml_shadow import KEY, SCORES, clean, paired_ci
from advanced_ml_all_markets import catalog, states_from, view, event_classes
from ml_distribution_shadow import CAP, score_options

MODEL = "amazon/chronos-2"
CONTEXT = 25
LEVELS = [.01,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,.95,.99]


def histories(d, context=CONTEXT):
    """Columns per club: first/second-half scored, first/second-half conceded."""
    hist = defaultdict(lambda: deque(maxlen=context))
    examples = []
    for day, games in d.sort_values(KEY).groupby("MatchDate", sort=True):
        for row in games.itertuples():
            h, a = (row.Division,row.HomeTeam), (row.Division,row.AwayTeam)
            if len(hist[h]) == context and len(hist[a]) == context:
                examples.append((row.Index, np.stack([hist[h],hist[a]]).transpose(0,2,1)))
        for row in games.itertuples():
            h, a = (row.Division,row.HomeTeam), (row.Division,row.AwayTeam)
            h1,a1 = row.HTHome,row.HTAway
            h2,a2 = row.FTHome-h1,row.FTAway-a1
            hist[h].append([h1,h2,a1,a2])
            hist[a].append([a1,a2,h1,h2])
    if not examples:
        raise ValueError("No eligible histories")
    ids, contexts = zip(*examples)
    return d.loc[list(ids)].reset_index(drop=True), np.asarray(contexts,float)


def quantile_mean(q, levels):
    """Approximate nonnegative count expectation with flat endpoint tails."""
    q = np.asarray(q,float)
    levels = np.asarray(levels,float)
    if q.shape[-1] != len(levels) or not np.isfinite(q).all() or not (np.diff(levels)>0).all():
        raise ValueError("Invalid quantiles")
    q = np.maximum.accumulate(np.maximum(q,0),axis=-1)
    padded = np.concatenate([q[...,:1],q,q[...,-1:]],axis=-1)
    return np.sum((padded[...,1:]+padded[...,:-1])/2 * np.diff(np.r_[0,levels,1]),axis=-1)


def combine(team):
    """Average each club's forecast attack with opponent forecast defence."""
    h,a = team[:,0],team[:,1]
    rates = np.column_stack(((h[:,0]+a[:,2])/2,(a[:,0]+h[:,2])/2,
                             (h[:,1]+a[:,3])/2,(a[:,1]+h[:,3])/2))
    if not np.isfinite(rates).all():
        raise ValueError("Invalid rates")
    # Same fixed bound for every challenger; projection tail guard remains active.
    return np.clip(rates,.05,2.5)


def main():
    import torch
    from chronos import Chronos2Pipeline
    from huggingface_hub import model_info

    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    raw=pd.read_csv(args.input,usecols=KEY+SCORES,low_memory=False)
    d,ctx=histories(clean(raw))
    opts=catalog()
    support=np.indices((CAP+1,)*4).reshape(4,-1).T
    g=view(support)
    parts=[]
    for f,o,k in opts:
        y=event_classes(f,o,k,g)
        parts.append(y[:,None] if k==2 else np.eye(k)[y])
    masks=np.ascontiguousarray(np.concatenate(parts,axis=1),dtype=float)
    torch.set_num_threads(2)
    revision=model_info(MODEL).sha
    model=Chronos2Pipeline.from_pretrained(MODEL,revision=revision,device_map="cpu")
    # Do not interpret library point prediction as the arithmetic mean:
    # the current implementation returns the median as its "mean".
    levels=[float(q) for q in model.quantiles if LEVELS[0]<=q<=LEVELS[-1]]
    if len(levels)<5:
        raise ValueError("Insufficient checkpoint quantile levels")
    results=[]
    for year in (2024,2025,2026):
        te=d[d.MatchDate.dt.year==year].sample(n=256,random_state=42).sort_values(KEY)
        x=ctx[te.index]
        inputs=[torch.tensor(v,dtype=torch.float32) for v in x.reshape(-1,4,CONTEXT)]
        start=perf_counter()
        qs,_=model.predict_quantiles(inputs,prediction_length=1,quantile_levels=levels,
                                     batch_size=32,cross_learning=False)
        pred=np.stack([q.detach().cpu().numpy()[:,0,:] for q in qs]).reshape(len(x),2,4,-1)
        chronos=combine(quantile_mean(pred,levels))
        elapsed=perf_counter()-start
        models={"mean_25":combine(x.mean(axis=-1)),
                "mean_5":combine(x[...,-5:].mean(axis=-1)),
                "ewma_25":combine(np.average(x,axis=-1,weights=.9**np.arange(CONTEXT-1,-1,-1))),
                "chronos2_poisson":chronos}
        ref=None
        for name,mu in models.items():
            rows,fams,tail,_=score_options(mu,states_from(te),opts,masks)
            avg=np.mean(list(fams.values()),axis=0)
            if ref is None:
                ref=avg
            delta=avg-ref
            results.append(dict(year=year,model=name,test_n=len(te),mean_family_logloss=float(avg.mean()),
                delta_vs_mean25=float(delta.mean()),paired_week_ci=paired_ci(delta,te.MatchDate),
                predict_seconds=elapsed if name=="chronos2_poisson" else None,
                max_omitted_mass=tail,options=rows))
            print(year,name,len(te),round(float(avg.mean()),6),flush=True)
    report=dict(status="bounded_research_pilot_not_promotion",model=MODEL,revision=revision,
        input_sha256=hashlib.sha256(args.input.read_bytes()).hexdigest(),
        versions={p:md.version(p) for p in ("chronos-forecasting","torch","numpy","pandas")},
        context=CONTEXT,levels=levels,results=results,limitations=[
        "256 historical test fixtures per calendar year; only teams with 25 prior matches in same division.",
        "Time index is match number, not calendar days; no explicit venue, opponent strength or odds covariates.",
        "Quantile integration estimates means; all candidates share clipped independent four-count Poisson projection.",
        "Not native joint score forecasts; no prospective holdout or pretraining provenance audit.",
        "Separate from existing TimesFM odds and family research; no production changes."])
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False))


if __name__=="__main__":
    main()
