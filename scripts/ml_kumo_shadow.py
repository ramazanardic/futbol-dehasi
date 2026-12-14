"""Small local NVIDIA Kumo relational pilot; isolated prior-match neighborhoods."""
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
from ml_chronos2_shadow import histories
from ml_tabpfn_shadow import partition, templates_for
from ml_season_goal_reference import empirical_masks, metrics

CONTEXT=10


def tables(ctx, ids):
    """Each task gets disjoint past-only records; no team ID shared across tasks."""
    ctx=np.asarray(ctx,float)
    if ctx.shape != (len(ids),2,4,CONTEXT) or len(set(ids))!=len(ids):
        raise ValueError("Invalid task histories")
    task=pd.DataFrame({"task_id":ids,"h_mean":ctx[:,0,0,:].mean(1),
                       "a_mean":ctx[:,1,0,:].mean(1)})
    past=pd.DataFrame({"task_id":np.repeat(ids,2*CONTEXT),
        "side":np.tile(np.repeat([0,1],CONTEXT),len(ids)),
        "lag":np.tile(np.arange(CONTEXT,0,-1),2*len(ids))})
    for i,name in enumerate(("first_scored","second_scored","first_conceded","second_conceded")):
        past[name]=ctx[:,:,i,:].reshape(-1)
    return task,past


def local_predict(xtr,xte,y,device="cpu"):
    import sdm
    import torch

    def inputs(ctx,ids):
        task,past=tables(ctx,ids)
        def tensor(df):
            return sdm.TableTensor.from_pandas(df=df,stypes={
                c:"id" if c=="task_id" else "numerical" for c in df.columns},device=device)
        # A task must link to exactly one entity; histories are its many child rows.
        related=sdm.RelatedTables(tables={"fixture":tensor(task),"history":tensor(past)},
            relationships=[{"left_table":"history","left_columns":"task_id",
                            "right_table":"fixture","right_columns":"task_id"}],
            task_links=[{"task_columns":"task_id","table":"fixture","table_columns":"task_id"}])
        return tensor(task),related
    xc,rc=inputs(xtr,np.arange(len(xtr)))
    xq,rq=inputs(xte,np.arange(len(xtr),len(xtr)+len(xte)))
    labels=pd.DataFrame({"target":[f"c{v}" for v in y]})
    yc=sdm.TableTensor.from_pandas(df=labels,stypes={"target":"categorical"},device=device)
    model=sdm.models.KumoRelational(task="classification",device=device)
    model.eval()
    with torch.inference_mode():
        out=model(x_context=xc,y_context=yc,x_query=xq,
                  related_context_tables=rc,related_query_tables=rq,num_hops=1,num_estimators=1)
    p=out.to_pandas()
    cols=[f"c{v}" for v in np.unique(y)]
    if not set(cols).issubset(p.columns):
        raise ValueError(f"Unexpected probability columns {list(p.columns)}")
    return p[cols].to_numpy(float)


def main():
    import torch
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--device",choices=("cpu","cuda"),default="cpu")
    a=p.parse_args()
    torch.set_num_threads(2)
    raw=pd.read_csv(a.input,usecols=KEY+SCORES,low_memory=False)
    d,ctx=histories(clean(raw),context=CONTEXT)
    results=[]
    opts=catalog()
    for year in (2024,2025,2026):
        tr=d[d.MatchDate.dt.year<year].tail(512)
        te=d[d.MatchDate.dt.year==year].sample(n=128,random_state=42).sort_values(KEY)
        xt,xq=ctx[tr.index],ctx[te.index]
        yt,obs=states_from(tr),states_from(te)
        y=partition(yt)
        support,classes,t=templates_for(yt)
        masks=empirical_masks(opts,support,t)
        model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=500))
        model.fit(xt.reshape(len(xt),-1),y)
        if not np.array_equal(model.classes_,classes):
            raise ValueError("Class mismatch")
        base=model.predict_proba(xq.reshape(len(xq),-1))
        start=perf_counter()
        kumo=local_predict(xt,xq,y,device=a.device)
        sec=perf_counter()-start
        ref=None
        for name,prob in (("logistic_flat_history",base),("kumo_relational",kumo)):
            if prob.shape!=(len(te),len(classes)) or not np.isfinite(prob).all() or (prob<0).any() or not np.allclose(prob.sum(1),1,atol=1e-4):
                raise ValueError("Invalid probability matrix")
            rows,fams=metrics(prob@masks,obs,opts)
            avg=np.mean(list(fams.values()),axis=0)
            if ref is None:
                ref=avg
            delta=avg-ref
            results.append(dict(year=year,model=name,train_n=len(tr),test_n=len(te),
                mean_family_logloss=float(avg.mean()),delta_vs_logistic=float(delta.mean()),
                paired_week_ci=paired_ci(delta,te.MatchDate),model_load_and_predict_seconds=sec if name=="kumo_relational" else None,options=rows))
            print(year,name,len(te),round(float(avg.mean()),6),flush=True)
    report=dict(status="small_local_pilot_not_promotion",device=a.device,
        input_sha256=hashlib.sha256(a.input.read_bytes()).hexdigest(),
        versions={p:md.version(p) for p in ("structured-data-models","torch","numpy","pandas","scikit-learn")},
        results=results,limitations=["512 prior labeled rows and 128 test rows per calendar year.",
        "Disjoint ten-match history per team; no current or future results in related rows.",
        "Nine coarse score groups and past-only empirical templates, not native 318 targets.",
        "CPU compatibility must be demonstrated; no GPU purchase or remote API use.",
        "Checkpoint provenance not independently audited; no prospective test or production parity."])
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False))


if __name__=="__main__":
    main()
