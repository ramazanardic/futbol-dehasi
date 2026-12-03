"""Chronological offline benchmark for the nine half-time/full-time states."""
from __future__ import annotations

import argparse
from collections import defaultdict
from functools import lru_cache
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import binom

from backtest_score_archive import (
    CUTOFF, HALF_PRIOR, ROOT, _chunks, _load, _paired_ci, _regimes,
    fitted_half_shares, market_anchor, score_grid,
)

LABELS = tuple(f"{a}/{b}" for a in "102" for b in "102")
METRICS = ("top1","top3","log_loss","brier")


def result_code(home, away):
    return np.where(home>away,0,np.where(home<away,2,1))


@lru_cache(maxsize=128)
def _half_conditionals(size, share):
    scores = np.arange(size)
    h,a = np.indices((size,size))
    t = binom.pmf(scores[None,:], scores[:,None],share)
    ordering = result_code(h,a)
    return np.stack([t @ (ordering==code).astype(float) @ t.T for code in range(3)])


def htft_probability(grid, share):
    """Use a conditional HT split, not a product of independent HT/FT marginals."""
    if not 0 < share < 1:
        raise ValueError("HT share must be between 0 and 1")
    h,a = np.indices(grid.shape[-2:])
    order = result_code(h,a)
    want = _half_conditionals(grid.shape[-1],float(share))
    pieces = []
    for ft in range(3):
        mask = order == ft
        restricted = grid[:,mask]
        pieces.append(restricted @ want[:,mask].T)
    probs = np.maximum(0.,np.stack(pieces,axis=-1))
    mass = probs.sum(axis=(1,2))
    if np.any(mass<=0) or not np.isfinite(mass).all():
        raise ValueError("non-positive or non-finite probability mass for İY/MS")
    return probs / mass[:,None,None]


def apply_conditional_calibration(p, weights):
    """Reweight HT given each FT result, preserving the final-result marginals."""
    if not np.isfinite(weights).all() or np.any(weights<=0):
        raise ValueError("calibration weights must be positive and finite")
    weighted = p*weights
    original = p.sum(axis=1,keepdims=True)
    calibrated = weighted.sum(axis=1,keepdims=True)
    gain = np.divide(original,calibrated,out=np.zeros_like(original),where=calibrated>0)
    return weighted * gain


def _league_probabilities(grid, division, ratios):
    result = np.empty((len(grid),3,3))
    for key in np.unique(division):
        mask = division == key
        result[mask] = htft_probability(grid[mask],ratios.get(str(key),HALF_PRIOR))
    return result


def _codes(df):
    ht = result_code(df.HTHome.to_numpy(),df.HTAway.to_numpy())
    ft = result_code(df.FTHome.to_numpy(),df.FTAway.to_numpy())
    return ht,ft


def _fit_conditional(train,ratios):
    expected = defaultdict(lambda:np.zeros((3,3)))
    actual = defaultdict(lambda:np.zeros((3,3)))
    for t,q,over in _chunks(train):
        anchored = market_anchor(score_grid(q,over),q,over)
        probs = _league_probabilities(anchored,t.Division.to_numpy(),ratios)
        regime = _regimes(q,over)
        h,f = _codes(t)
        for name in np.unique(regime):
            use = regime == name
            expected[name] += probs[use].sum(axis=0)
            np.add.at(actual[name],(h[use],f[use]),1.)
    return {name:np.where(e>=10,np.clip((actual[name]+25)/(e+25),.72,1.38),1.)
            for name,e in expected.items()}


def _loss(p,h,f):
    flat = p.reshape(-1,9)
    observed = 3*h+f
    ranked = np.argsort(-flat,axis=1,kind="stable")[:,:3]
    correct = flat[np.arange(len(observed)),observed]
    return np.column_stack((ranked[:,0]==observed,(ranked==observed[:,None]).any(axis=1),
                            -np.log(np.maximum(correct,1e-15)),1+(flat**2).sum(axis=1)-2*correct))


def _mean(values):
    return {metric:float(value) for metric,value in zip(METRICS,values.mean(axis=0))}


def run(path):
    frame,_ = _load(path)
    valid = frame.loc[frame.valid_ht]
    train,test = valid[valid.MatchDate.lt(CUTOFF)],valid[valid.MatchDate.ge(CUTOFF)]
    if train.empty or test.empty:
        raise ValueError("no train or holdout samples with verified HT/FT")
    ratios = fitted_half_shares(train.Division.to_numpy(),(train.FTHome+train.FTAway).to_numpy(),
                                (train.HTHome+train.HTAway).to_numpy())
    table = _fit_conditional(train,ratios)
    tracks = {k:[] for k in ("raw_fixed","anchored_fixed","anchored_league","anchored_calibrated")}
    p_all = {k:[] for k in tracks}
    dates, codes = [],[]
    max_omitted = 0.
    for t,q,over in _chunks(test):
        raw = score_grid(q,over)
        max_omitted = max(max_omitted,float(np.maximum(0.,1-raw.sum(axis=(1,2))).max()))
        anchor = market_anchor(raw,q,over)
        league = _league_probabilities(anchor,t.Division.to_numpy(),ratios)
        weights = np.stack([table.get(x,np.ones((3,3))) for x in _regimes(q,over)])
        h,f = _codes(t)
        dates.append(t.MatchDate.to_numpy(dtype="datetime64[D]").astype(int))
        codes.append(3*h+f)
        candidates = (htft_probability(raw,HALF_PRIOR),htft_probability(anchor,HALF_PRIOR),league,
                      apply_conditional_calibration(league,weights))
        for name,p in zip(tracks,candidates):
            tracks[name].append(_loss(p,h,f))
            p_all[name].append(p.reshape(-1,9))
    day = np.concatenate(dates)
    actual = np.concatenate(codes)
    all_probs = {name:np.concatenate(parts) for name,parts in p_all.items()}
    losses = {name:np.concatenate(parts) for name,parts in tracks.items()}
    by_label = {}
    for i,label in enumerate(LABELS):
        y = actual==i
        forecasts = {}
        for model,arr in all_probs.items():
            p = np.clip(arr[:,i],1e-15,1-1e-15)
            forecasts[model] = {"mean_forecast":float(p.mean()),"binary_brier":float(np.mean((p-y)**2)),
                                "log_loss":float(np.mean(-(y*np.log(p)+(1-y)*np.log1p(-p)))),
                                "top1_predictions":int((arr.argmax(axis=1)==i).sum()),
                                "top1_hits":int(((arr.argmax(axis=1)==i)&y).sum())}
        by_label[label] = {"actual_hits":int(y.sum()),"observed_rate":float(y.mean()),"candidates":forecasts}
    with path.open("rb") as f:
        checksum = hashlib.file_digest(f,"sha256").hexdigest()
    return {"archive_sha256":checksum,"training_n":len(train),"holdout_n":len(test),
            "train_through":str(train.MatchDate.max()),"holdout_from":str(test.MatchDate.min()),
            "holdout_through":str(test.MatchDate.max()),"max_tail_mass_outside_finite_grid":max_omitted,
            "scores":{k:_mean(v) for k,v in losses.items()},"by_label":by_label,
            "paired_week_ci_95":{f"{a}_minus_{b}":_paired_ci(losses[a],losses[b],day)
                                  for a,b in (("anchored_fixed","raw_fixed"),("anchored_league","anchored_fixed"),
                                              ("anchored_calibrated","anchored_league"),
                                              ("anchored_calibrated","raw_fixed"))}}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive",type=Path,default=ROOT/"data"/"matches.csv")
    p.add_argument("--out",type=Path)
    a=p.parse_args()
    if a.out and a.out.resolve()==a.archive.resolve():
        p.error("report cannot overwrite archive")
    payload=json.dumps(run(a.archive),indent=2,allow_nan=False)
    if a.out:
        a.out.write_text(payload+"\n",encoding="utf-8")
    else:
        print(payload)


if __name__=="__main__":
    main()
