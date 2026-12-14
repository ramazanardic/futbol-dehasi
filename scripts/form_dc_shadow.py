"""Dixon-Coles sensitivity of the fixed archive form-rate model.

No prices, new data, or live changes. The 2026/27 diagnostic has been inspected
by earlier experiments and is not independent prospective evidence.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from form_model_shadow import load, replay, weekly_interval
from form_calibration_shadow import events, metrics, objective
from quantfoot.models.kapanis_motoru import _grid, DEFAULT_RHO


RHOS = (-.18, -.12, -.09, -.06, -.03, 0., .03, .05)


def evaluate(d, means, rho):
    lh, la = means.T
    # Every low-score multiplier must be strictly positive before the
    # existing grid function normalizes. Never rely on its clipping.
    factors = np.stack([1-lh*la*rho, 1+lh*rho, 1+la*rho, np.full(len(lh),1-rho)])
    assert (factors > 0).all()
    g = _grid(lh, la, rho)
    assert np.isfinite(g).all() and (g >= 0).all() and np.allclose(g.sum((1,2)), 1)
    return {k: metrics(p, y) for k, (p,y) in events(d,g).items()}


def run():
    df, _ = load()
    rows = replay(df)
    d = df.loc[[i for i,_ in rows]].reset_index(drop=True)
    means = np.asarray([p["shrink_12"] for _,p in rows])
    va = d.season.isin([2024,2025]).to_numpy()
    te = (d.season==2026).to_numpy()
    assert va.sum()>1000 and te.sum()>500
    assert d.loc[va,"MatchDate"].max()<d.loc[te,"MatchDate"].min()
    assert DEFAULT_RHO in RHOS
    validation = {rho:objective(evaluate(d.loc[va],means[va],rho)) for rho in RHOS}
    chosen = min(RHOS,key=lambda rho:(validation[rho],abs(rho-DEFAULT_RHO)))
    old = evaluate(d.loc[te],means[te],DEFAULT_RHO)
    new = evaluate(d.loc[te],means[te],chosen)
    families = {}
    for family,(ll,b,ece) in old.items():
        nl,nb,ne = new[family]
        delta = nl-ll
        families[family] = {"baseline_logloss":float(ll.mean()),"candidate_logloss":float(nl.mean()),
                            "delta_logloss":float(delta.mean()),"baseline_brier":float(b.mean()),
                            "candidate_brier":float(nb.mean()),"baseline_ece":ece,"candidate_ece":ne,
                            "weekly_ci95_delta":weekly_interval(delta,d.loc[te,"MatchDate"])}
    return {"scope":"Price-free fixed shrink_12 form component; not closing engine calibration.",
            "validation_matches":int(va.sum()),"test_matches":int(te.sum()),
            "default_rho":DEFAULT_RHO,"selected_rho":chosen,
            "validation_objective":{str(r):v for r,v in validation.items()},
            "baseline_objective":objective(old),"candidate_objective":objective(new),
            "families":families,
            "limitations":"Fixed predeclared rho grid; retrospective previously inspected diagnostic; no production promotion. Temperature interaction not tested here."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output",required=True,type=Path)
    args = parser.parse_args()
    result = run()
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print("FORM_DC_RESULT "+json.dumps(result,ensure_ascii=False))
