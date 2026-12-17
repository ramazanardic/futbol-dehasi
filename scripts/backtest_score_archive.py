"""Offline HT and FT exact-score benchmarks with one chronological holdout.

Uses common archived 1X2 and 2.5-goal market inputs. No production tables are
written. These are candidate score distributions, not a live odds replay.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.special import expit, gammaln
from scipy.stats import binom

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.archive_team_aliases import archive_team_identity


def classify_score_regime(p1: float, px: float, p2: float, p_over25: float | None = None) -> str:
    """Maçı 6 makro skor rejiminden birine ayırır (eski score_calibrator kuralı, yalnız bu araştırmada)."""
    is_open = p_over25 is not None and p_over25 >= 0.51
    if p1 - p2 >= 0.14 and p1 >= 0.44:
        return "strong_home_open" if is_open else "strong_home_low"
    if p2 - p1 >= 0.12 and p2 >= 0.42:
        return "strong_away_open" if is_open else "strong_away_low"
    return "balanced_open" if is_open else "balanced_low"


GRID = 17  # scores 0..16; all larger scores share the explicit Other bucket
HALF_PRIOR = 0.44
BATCH = 4096
CUTOFF = "2024-01-01"
NAMES = ("top1", "top3", "log_loss", "brier")


def score_grid(q, over, n=GRID):
    """Dixon–Coles baseline: total from O2.5, split from H/A difference."""
    lo, hi = np.zeros_like(over), np.full_like(over, 12.0)
    for _ in range(32):
        mid = (lo + hi) / 2
        v = 1.0 - np.exp(-mid) * (1.0 + mid + mid * mid / 2)
        lo, hi = np.where(v < over, mid, lo), np.where(v >= over, mid, hi)
    mu = (lo + hi) / 2
    share = np.clip(.5 + .58 * (q[:,0] - q[:,2]), .16, .84)
    h, a = mu * share, mu * (1 - share)
    idx = np.arange(n)
    def pmf(rate):
        return np.exp(-rate[:,None] + idx * np.log(rate[:,None]) - gammaln(idx + 1))
    joint = pmf(h)[:, :, None] * pmf(a)[:, None, :]
    rho = -.05
    joint[:, 0, 0] *= 1 - h * a * rho
    joint[:, 1, 0] *= np.maximum(.2, 1 + a * rho)
    joint[:, 0, 1] *= np.maximum(.2, 1 + h * rho)
    joint[:, 1, 1] *= 1 - rho
    return joint


def market_anchor(grid, p1x2, over):
    """I-project onto 1X2 and O2.5 on the finite grid, retaining its missing mass."""
    h,a = np.indices(grid.shape[-2:])
    order = (h > a, h == a, h < a)
    is_over = h + a >= 3
    raw_high = np.column_stack([grid[:, m & is_over].sum(axis=1) for m in order])
    raw_low = np.column_stack([grid[:, m & ~is_over].sum(axis=1) for m in order])
    if np.any(raw_high <= 0) or np.any(raw_low <= 0) or not np.isfinite(grid).all():
        raise ValueError("1X2 and totals need a positive finite prior in every joint bucket")
    # Group mass q_i is fixed. The same log-odds shift in each group
    # produces the minimum-KL adjustment satisfying the O2.5 target.
    base_logit = np.log(raw_high) - np.log(raw_low)
    lo, hi = np.full(len(over), -45.), np.full(len(over), 45.)
    for _ in range(42):
        mid = (lo + hi) / 2
        current = (p1x2 * expit(base_logit + mid[:,None])).sum(axis=1)
        lo, hi = np.where(current < over, mid, lo), np.where(current >= over, mid, hi)
    f = expit(base_logit + ((lo+hi)/2)[:,None])
    out = np.zeros_like(grid)
    for k, m in enumerate(order):
        upper, lower = m & is_over, m & ~is_over
        out[:, upper] = grid[:, upper] * (p1x2[:, k] * f[:, k] / raw_high[:, k])[:,None]
        out[:, lower] = grid[:, lower] * (p1x2[:, k] * (1-f[:, k]) / raw_low[:, k])[:,None]
    return out * grid.sum(axis=(1,2))[:,None,None]


def half_projection(grid, share):
    """Conditional allocation yields HT≤FT in each possible match state."""
    if not 0.0 < share < 1.0:
        raise ValueError("half share must be in (0, 1)")
    goals = np.arange(grid.shape[-1])
    transform = binom.pmf(goals[None,:], goals[:,None], share)
    return transform.T @ grid @ transform


def event_probability(grid, name, share=HALF_PRIOR):
    """Marginalize a rare event; do not rank or infer playable prices."""
    if name in ("6_plus","7_plus"):
        n = int(name[0])
        if grid.shape[-1] < n:
            raise ValueError("cannot resolve total-goal event within this score grid")
        a,b = np.indices(grid.shape[-2:])
        return grid[:,a+b>=n].sum(axis=1) + np.maximum(0.,1.-grid.sum(axis=(1,2)))
    if name == "both_halves_btts":
        if not 0.0 < share < 1.0:
            raise ValueError("half share must be in (0, 1)")
        goals = np.arange(grid.shape[-1])
        p = np.where(goals>=2,1.0-(1.0-share)**goals-share**goals,0.)
        return np.sum(grid * (p[:,None]*p[None,:]),axis=(1,2))
    raise ValueError(f"unknown event {name!r}")


def _event_report(rows):
    output = {}
    for event, streams in rows.items():
        y = np.concatenate(streams["actual"]).astype(float)
        scores = {}
        for model in ("raw","anchored"):
            p = np.concatenate(streams[model]).clip(1e-15,1-1e-15)
            scores[model] = {"mean_forecast":float(p.mean()),
                             "brier":float(np.mean((p-y)**2)),
                             "log_loss":float(np.mean(-y*np.log(p)-(1-y)*np.log1p(-p)))}
        output[event] = {"n":len(y),"actual_hits":int(y.sum()),"observed_rate":float(y.mean()),"scores":scores}
    return output


def fitted_half_shares(div, ft_total, ht_total):
    """Independent of the test period: shrink historical goals to a fixed prior."""
    out = {}
    valid = (ft_total >= 0) & (ht_total >= 0) & (ht_total <= ft_total)
    for name in np.unique(div[valid]):
        pick = valid & (div == name)
        out[str(name)] = float(np.clip((ht_total[pick].sum() + 600 * HALF_PRIOR) /
                                      (ft_total[pick].sum() + 600), .30, .55))
    return out


def measure_exact(grid, h, a):
    """Score the full discrete outcome distribution, including the Other class."""
    n = grid.shape[-1]
    flat = grid.reshape(len(grid), -1)
    missing = np.maximum(0., 1. - flat.sum(axis=1))
    outside = (h >= n) | (a >= n)
    idx = np.minimum(h,n-1)*n + np.minimum(a,n-1)
    observed = np.where(outside, missing, flat[np.arange(len(flat)),idx])
    ranked = np.argsort(-flat, axis=1, kind="stable")[:,:3]
    top1 = (~outside & (ranked[:,0]==idx)).astype(float)
    top3 = (~outside & (ranked==idx[:,None]).any(axis=1)).astype(float)
    nll = -np.log(np.maximum(observed, 1e-15))
    brier = (flat**2).sum(axis=1) + missing**2 - 2*observed + 1
    return (top1,top3,nll,brier),outside


def _load(path):
    columns = ["Division","MatchDate","HomeTeam","AwayTeam","FTHome","FTAway","FTResult",
               "HTHome","HTAway","OddHome","OddDraw","OddAway","Over25","Under25"]
    matches = pd.read_csv(path,usecols=columns,low_memory=False)
    count = len(matches)
    times = pd.to_datetime(matches.MatchDate,format="%Y-%m-%d",errors="coerce")
    matches = matches.loc[times.ge("2018-01-01")].copy()
    matches["MatchDate"] = times.loc[matches.index].dt.strftime("%Y-%m-%d")
    for c in columns[4:]:
        if c != "FTResult":
            matches[c] = pd.to_numeric(matches[c],errors="coerce")
    goals = matches[["FTHome","FTAway"]].to_numpy()
    valid = (np.isfinite(goals) & (goals>=0) & (goals==np.floor(goals))).all(axis=1)
    expected = np.where(goals[:,0]>goals[:,1],"H",np.where(goals[:,0]<goals[:,1],"A","D"))
    matches = matches.loc[valid & matches.FTResult.eq(expected)].dropna(subset=["HomeTeam","AwayTeam","Division"]).copy()
    for side in ("HomeTeam","AwayTeam"):
        matches[side] = [archive_team_identity(d,t) for d,t in zip(matches.Division,matches[side])]
    matches = matches[matches.HomeTeam.ne(matches.AwayTeam)].copy()
    keys = ["Division","MatchDate","HomeTeam","AwayTeam"]
    # For repeated rows retain a match only if their exact FT labels agree.
    wins = matches.groupby(keys,sort=False)[["FTHome","FTAway"]].transform("nunique").eq(1).all(axis=1)
    matches = matches.loc[wins].copy()
    hg,ag = matches.HTHome, matches.HTAway
    matches["valid_ht"] = (hg.ge(0)&ag.ge(0)&hg.eq(np.floor(hg))&ag.eq(np.floor(ag))&
                          hg.le(matches.FTHome)&ag.le(matches.FTAway))
    # Check result conflicts before filtering odds; missing odds do not invalidate a score.
    half_labels = matches[["HTHome", "HTAway"]].where(matches.valid_ht, axis=0)
    conflict = half_labels.groupby([matches[k] for k in keys], sort=False).transform("nunique").gt(1).any(axis=1)
    matches.loc[conflict, "valid_ht"] = False
    qcols = ["OddHome","OddDraw","OddAway","Over25","Under25"]
    odds = matches[qcols].to_numpy(dtype=float)
    okay = (np.isfinite(odds) & (odds>1.0)).all(axis=1)
    matches = matches.loc[okay].copy()
    odds = 1/matches[qcols].to_numpy(dtype=float)
    matches["over_fair"] = odds[:,3]/odds[:,3:].sum(axis=1)
    matches[["p_h","p_d","p_a"]] = odds[:,:3]/odds[:,:3].sum(axis=1,keepdims=True)
    matches = matches[matches.over_fair.between(.005,.995)].copy()
    matches = matches.sort_values("valid_ht",ascending=False,kind="stable").drop_duplicates(keys)
    return matches.sort_values("MatchDate",kind="stable").reset_index(drop=True),count


def _chunks(df):
    for i in range(0,len(df),BATCH):
        t = df.iloc[i:i+BATCH]
        q = t[["p_h","p_d","p_a"]].to_numpy()
        over = t.over_fair.to_numpy()
        yield t,q,over


def _regimes(q,po):
    return np.array([classify_score_regime(*r,o) for r,o in zip(q,po)])


def _fit_ft(train):
    expected = defaultdict(lambda: np.zeros((GRID,GRID)))
    actual = defaultdict(lambda: np.zeros((GRID,GRID)))
    for t,q,over in _chunks(train):
        grid = market_anchor(score_grid(q,over),q,over)
        rg = _regimes(q,over)
        h,a = t.FTHome.to_numpy(int),t.FTAway.to_numpy(int)
        for regime in np.unique(rg):
            use = rg == regime
            expected[regime] += grid[use].sum(axis=0)
            good = use & (h<GRID) & (a<GRID)
            np.add.at(actual[regime],(h[good],a[good]),1.)
    return {r: np.where(e>=8, np.clip((actual[r]+25)/(e+25),.72,1.38), 1.) for r,e in expected.items()}


def _mean(v):
    return {k:float(x) for k,x in zip(NAMES,v.mean(axis=0))}


def _paired_ci(a,b,day):
    week = (day+3)//7
    _,inv = np.unique(week,return_inverse=True)
    n = np.bincount(inv)
    delta = a-b
    sums = np.column_stack([np.bincount(inv,weights=d) for d in delta.T])
    draws = np.random.default_rng(83).integers(len(n),size=(1500,len(n)))
    distribution = sums[draws].sum(axis=1) / n[draws].sum(axis=1)[:,None]
    ci = np.quantile(distribution,[.025,.975],axis=0)
    return {key:ci[:,i].tolist() for i,key in enumerate(NAMES)}


def _report(series, dates, outside, comparisons):
    arrays = {k:np.concatenate(v) for k,v in series.items()}
    d = np.concatenate(dates)
    return {"n":len(d),"outside_grid_observed":int(np.concatenate(outside).sum()),
            "scores":{k:_mean(x) for k,x in arrays.items()},
            "yearly":{str(y):{k:_mean(x[d.astype("datetime64[D]").astype("datetime64[Y]").astype(int)+1970==y])
                              for k,x in arrays.items()}
                      for y in sorted(set(d.astype("datetime64[D]").astype("datetime64[Y]").astype(int)+1970))},
            "paired_week_ci_95":{f"{a}_minus_{b}":_paired_ci(arrays[a],arrays[b],d) for a,b in comparisons}}


def run(path):
    frame,raw_n = _load(path)
    train,test = frame[frame.MatchDate.lt(CUTOFF)],frame[frame.MatchDate.ge(CUTOFF)]
    ht_train = train[train.valid_ht]
    if train.empty or test.empty or ht_train.empty or not test.valid_ht.any():
        raise ValueError("score benchmark needs nonempty train and holdout, including validated HT scores")
    ft_table = _fit_ft(train)
    ratios = fitted_half_shares(ht_train.Division.to_numpy(),(ht_train.FTHome+ht_train.FTAway).to_numpy(),
                               (ht_train.HTHome+ht_train.HTAway).to_numpy())
    result = [{k:[] for k in models} for models in (
        ("raw","anchored","anchored_calibrated"),("raw_fixed","anchored_fixed","anchored_league"))]
    dates, outside = [[],[]],[[],[]]
    events = defaultdict(lambda: defaultdict(list))
    for t,q,over in _chunks(test):
        raw = score_grid(q,over)
        anchor = market_anchor(raw,q,over)
        rg = _regimes(q,over)
        calibration = np.stack([ft_table.get(r,np.ones((GRID,GRID))) for r in rg])
        calibrated = anchor*calibration
        calibrated *= (anchor.sum(axis=(1,2))/calibrated.sum(axis=(1,2)))[:,None,None]
        calibrated = market_anchor(calibrated,q,over)
        dt = t.MatchDate.to_numpy(dtype="datetime64[D]").astype(int)
        dates[0].append(dt)
        h,a = t.FTHome.to_numpy(int),t.FTAway.to_numpy(int)
        for key,matrix in zip(result[0],(raw,anchor,calibrated)):
            x,mask = measure_exact(matrix,h,a)
            result[0][key].append(np.column_stack(x))
        outside[0].append(mask)
        for threshold in (6,7):
            name = f"{threshold}_plus"
            streams = events[name]
            streams["actual"].append(h+a>=threshold)
            streams["raw"].append(event_probability(raw,name))
            streams["anchored"].append(event_probability(calibrated,name))
        use = t.valid_ht.to_numpy()
        if not use.any():
            continue
        ht = t.loc[use]
        dates[1].append(dt[use])
        h,a = ht.HTHome.to_numpy(int),ht.HTAway.to_numpy(int)
        div = ht.Division.to_numpy()
        anchored_ht = anchor[use]
        grouped = np.empty_like(anchored_ht)
        for name in np.unique(div):
            group = div==name
            grouped[group] = half_projection(anchored_ht[group],ratios.get(name,HALF_PRIOR))
        for key,matrix in zip(result[1],(half_projection(raw[use],HALF_PRIOR),
                                       half_projection(anchored_ht,HALF_PRIOR),grouped)):
            x,mask = measure_exact(matrix,h,a)
            result[1][key].append(np.column_stack(x))
        outside[1].append(mask)
        ft_h,ft_a = ht.FTHome.to_numpy(int),ht.FTAway.to_numpy(int)
        name = "both_halves_btts"
        streams = events[name]
        streams["actual"].append((h>0)&(a>0)&(ft_h-h>0)&(ft_a-a>0))
        streams["raw"].append(event_probability(raw[use],name))
        streams["anchored"].append(event_probability(anchored_ht,name))
    with path.open("rb") as f:
        checksum = hashlib.file_digest(f,"sha256").hexdigest()
    return {"archive_sha256":checksum,"raw_rows":raw_n,"holdout_from":str(test.MatchDate.min()),
            "holdout_through":str(test.MatchDate.max()),"training_through":str(train.MatchDate.max()),
            "training_matches":len(train),"training_ht_matches":len(ht_train),"league_half_share":ratios,
            "ft":_report(result[0],dates[0],outside[0],[("anchored","raw"),("anchored_calibrated","anchored"),("anchored_calibrated","raw")]),
            "ht":_report(result[1],dates[1],outside[1],[("anchored_fixed","raw_fixed"),("anchored_league","anchored_fixed")]),
            "rare_events":_event_report(events)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive",type=Path,default=ROOT/"data"/"matches.csv")
    p.add_argument("--out",type=Path)
    a = p.parse_args()
    if a.out and a.out.resolve()==a.archive.resolve():
        p.error("report cannot overwrite archive")
    payload = json.dumps(run(a.archive),indent=2,allow_nan=False)
    if a.out:
        a.out.write_text(payload+"\n",encoding="utf-8")
    else:
        print(payload)


if __name__ == "__main__":
    main()
