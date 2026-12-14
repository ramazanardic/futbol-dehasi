"""Coherent score-grid calibration of the frozen price-free form candidate.

Fit on 2024/25, choose on 2025/26, refit on both and measure 2026/27.
The final period was previously inspected: retrospective diagnostic only.
No odds, production changes, or independent per-market probability adjustments.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from form_model_shadow import load, replay, weekly_interval
from quantfoot.models.kapanis_motoru import _grid, DEFAULT_RHO

MODES = ("raw", "temperature", "goal_scale", "separate_goal_scale", "scale_temperature")


def grid_for(means, mode, theta):
    scales = np.ones(2)
    temp = 1.
    if mode == "temperature":
        temp = np.exp(theta[0])
    elif mode == "goal_scale":
        scales[:] = np.exp(theta[0])
    elif mode == "separate_goal_scale":
        scales = np.exp(theta)
    elif mode == "scale_temperature":
        scales[:] = np.exp(theta[0])
        temp = np.exp(theta[1])
    g = _grid(means[:, 0] * scales[0], means[:, 1] * scales[1], DEFAULT_RHO)
    if temp != 1.:
        g = g ** (1. / temp)
        g /= g.sum(axis=(1, 2), keepdims=True)
    return g


def events(d, g):
    h, a = np.indices(g.shape[1:])
    fh, fa = d.FTHome.to_numpy(dtype=int), d.FTAway.to_numpy(dtype=int)
    total = fh + fa
    target = 1 - np.sign(fh - fa)
    p = np.stack([g[:, h>a].sum(1), g[:, h==a].sum(1), g[:, h<a].sum(1)], axis=1)
    out = {"MS": (p, target)}
    for name, mask, y in [
        *[(f"O{k-.5}", h+a>=k, total>=k) for k in range(1, 7)],
        ("BTTS", (h>0)&(a>0), (fh>0)&(fa>0)),
        ("HomeO1.5", h>=2, fh>=2), ("AwayO1.5", a>=2, fa>=2),
    ]:
        q = g[:, mask].sum(1)
        out[name] = (np.stack([1-q, q], axis=1), y.astype(int))
    return out


def metrics(p, y):
    assert np.isfinite(p).all() and (p >= -1e-10).all()
    assert np.allclose(p.sum(1), 1.)
    hot = np.eye(p.shape[1])[y]
    ll = -np.log(np.clip(p[np.arange(len(y)), y], 1e-12, 1.))
    brier = ((p-hot)**2).sum(1)
    # Equal-width bins and macro-average across outcome classes.
    ece = []
    for c in range(p.shape[1]):
        bins = np.minimum(9, (np.clip(p[:,c],0.,1.)*10).astype(int))
        ece.append(sum(abs(float((p[bins==b,c]-hot[bins==b,c]).sum())) for b in range(10))/len(y))
    return ll, brier, float(np.mean(ece))


def evaluate(d, means, mode, theta):
    g = grid_for(means, mode, theta)
    assert np.isfinite(g).all() and (g>=0).all() and np.allclose(g.sum((1,2)),1.)
    return {k:metrics(p,y) for k,(p,y) in events(d,g).items()}


def objective(scores):
    return float(np.mean([scores[f][0].mean() for f in ("MS","O2.5","BTTS")]))


def fit(d, means, mode):
    if mode == "raw":
        return np.array([])
    n = 2 if mode in ("separate_goal_scale","scale_temperature") else 1
    # A modest fixed regularizer discourages large changes on finite samples.
    def loss(theta):
        return objective(evaluate(d, means, mode, theta)) + .002*float(theta@theta)
    opt = minimize(loss, np.zeros(n), method="L-BFGS-B", bounds=[(-.35,.35)]*n)
    if not opt.success or not np.isfinite(opt.fun):
        raise RuntimeError(f"Calibration did not converge for {mode}: {opt.message}")
    return opt.x


def run():
    df, _ = load()
    rows = replay(df)
    d = df.loc[[i for i,_ in rows]].reset_index(drop=True)
    means = np.asarray([p["shrink_12"] for _,p in rows])
    tr = (d.season==2024).to_numpy()
    va = (d.season==2025).to_numpy()
    te = (d.season==2026).to_numpy()
    assert min(tr.sum(),va.sum(),te.sum())>500
    assert d.loc[tr,"MatchDate"].max()<d.loc[va,"MatchDate"].min()
    assert d.loc[va,"MatchDate"].max()<d.loc[te,"MatchDate"].min()
    val = {}
    for mode in MODES:
        theta = fit(d.loc[tr], means[tr], mode)
        val[mode] = {"theta":theta.tolist(),"objective":objective(evaluate(d.loc[va],means[va],mode,theta))}
    selected = min(MODES,key=lambda m:val[m]["objective"])
    theta = fit(d.loc[tr|va],means[tr|va],selected)
    old = evaluate(d.loc[te],means[te],"raw",[])
    new = evaluate(d.loc[te],means[te],selected,theta)
    families = {}
    for k,(ll,b,ece) in old.items():
        nl,nb,ne = new[k]
        delta = nl-ll
        families[k] = {"baseline_logloss":float(ll.mean()),"candidate_logloss":float(nl.mean()),
                       "delta_logloss":float(delta.mean()),"baseline_brier":float(b.mean()),
                       "candidate_brier":float(nb.mean()),"baseline_ece":ece,"candidate_ece":ne,
                       "weekly_ci95_delta":weekly_interval(delta,d.loc[te,"MatchDate"])}
    return {"scope":"Frozen shrink_12 score-grid calibration; 22 allowed male leagues; no odds.",
            "train_matches":int(tr.sum()),"validation_matches":int(va.sum()),"test_matches":int(te.sum()),
            "validation":val,"selected":selected,"refit_theta":theta.tolist(),
            "baseline_objective":objective(old),"candidate_objective":objective(new),"families":families,
            "limits":"Retrospective diagnostics on previously examined seasons. Fixed 10-bin macro ECE, exploratory weekly intervals. Brier uses sum across outcome classes. No automatic promotion."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output",required=True,type=Path)
    args = parser.parse_args()
    result = run()
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print("FORM_CALIBRATION_RESULT "+json.dumps(result,ensure_ascii=False))
