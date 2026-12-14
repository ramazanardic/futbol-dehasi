"""Research-only weight selection on development data, frozen evaluation on later matches."""
from __future__ import annotations

from collections import defaultdict
from datetime import date
from pathlib import Path
import argparse
import json

import numpy as np

GRID = (0., .05, .10, .15, .20, .25, .30, .35)
PAIRS = (("timesfm", "rolling_mean", 1.0),
         ("baseline_plus_adjusted_timesfm", "baseline_plus_adjusted_recent5", .15))
MIN_N = 100
MIN_CLASS = 15
DEV_END = date(2026, 8, 1)
EVAL_START = date(2026, 9, 1)


def read_rows(path, development):
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    keys = set()
    for r in rows:
        day = date.fromisoformat(r["date"])
        if (development and day >= DEV_END) or (not development and day < EVAL_START):
            raise ValueError(f"Wrong period in {path}: {day}")
        key = (day, r["home"], r["away"])
        if key in keys:
            raise ValueError(f"Duplicate fixture: {key}")
        keys.add(key)
    return rows


def outcome(r, market):
    h, a = r["goals"]
    if market == "1x2":
        return 0 if h > a else 1 if h == a else 2
    if market == "btts":
        return int(h > 0 and a > 0)
    return int(h + a > float(market.split("_")[1]))


def observed_probability(r, model, market):
    p = r["probabilities"][model][market]
    y = outcome(r, market)
    return float(p[y] if market == "1x2" else p if y else 1-p)


def probabilities(rows, model, market, original_weight=1.):
    base = np.array([observed_probability(r, "baseline", market) for r in rows])
    other = np.array([observed_probability(r, model, market) for r in rows])
    # In the stored adjusted variants only a .15 blend was retained; invert that blend.
    other = base + (other-base)/original_weight
    if not np.isfinite(base).all() or not np.isfinite(other).all() or (base < -1e-8).any() or (other < -1e-8).any() or (base > 1+1e-8).any() or (other > 1+1e-8).any():
        raise ValueError("Invalid probability")
    return np.clip(base, 0, 1), np.clip(other, 0, 1)


def loss(base, other, weight):
    return -np.log(np.clip((1-weight)*base + weight*other, 1e-12, 1.))


def fit_weight(rows, model, market, original_weight=1.):
    labels = [outcome(r, market) for r in rows]
    classes = range(3 if market == "1x2" else 2)
    if len(rows) < MIN_N or any(labels.count(c) < MIN_CLASS for c in classes):
        return 0.
    b, p = probabilities(rows, model, market, original_weight)
    # Fixed penalty discourages overfitting small effects; zero is always an option.
    return min(GRID, key=lambda w: (float(loss(b,p,w).mean()) + .005*w*w, w))


def paired_interval(rows, delta, seed=42):
    blocks = defaultdict(list)
    for r, value in zip(rows, delta):
        blocks[date.fromisoformat(r["date"]).isocalendar()[:2]].append(float(value))
    if len(blocks) < 10:
        return None
    totals = np.array([sum(v) for v in blocks.values()])
    counts = np.array([len(v) for v in blocks.values()])
    idx = np.random.default_rng(seed).integers(0, len(blocks), (2000,len(blocks)))
    return np.quantile(totals[idx].sum(axis=1)/counts[idx].sum(axis=1), [.025,.975]).tolist()


def evaluate(dev, test, market, pair):
    model, control, original = pair
    w = fit_weight(dev, model, market, original)
    cw = fit_weight(dev, control, market, original)
    b,p = probabilities(test, model, market, original)
    _,c = probabilities(test, control, market, original)
    a = loss(b,p,w)
    x = loss(b,c,cw)
    baseline = loss(b,p,0.)
    return {"n_dev":len(dev), "n_test":len(test), "weight":w, "control_weight":cw,
            "baseline_loss":float(baseline.mean()), "timesfm_loss":float(a.mean()),
            "control_loss":float(x.mean()), "delta_vs_baseline":float((a-baseline).mean()),
            "delta_vs_control":float((a-x).mean()),
            "ci_vs_baseline":paired_interval(test,a-baseline),
            "ci_vs_control":paired_interval(test,a-x),
            "event_counts":{str(k):sum(outcome(r,market)==k for r in test) for k in range(3 if market=="1x2" else 2)}}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    results=[]
    skipped=[]
    for path in sorted(args.input.glob("*-development.jsonl")):
        key=path.stem.removesuffix("-development")
        league,target=key.split("-",1)
        other=args.input/f"{key}-evaluation.jsonl"
        if not other.exists():
            skipped.append({"league":league,"target":target,"reason":"missing evaluation file"})
            continue
        dev,test=read_rows(path,True),read_rows(other,False)
        if not dev or not test:
            skipped.append({"league":league,"target":target,"reason":"no matched data"})
            continue
        for market in dev[0]["probabilities"]["baseline"]:
            for pair in PAIRS:
                r=evaluate(dev,test,market,pair)
                results.append({"league":league,"target":target,"market":market,"variant":pair[0],**r})
    if not results:
        raise RuntimeError("No paired prediction records")
    # Summaries are descriptive; do not select a deployment weight from this evaluation.
    groups=defaultdict(list)
    for r in results:
        groups[r["target"],r["market"],r["variant"]].append(r)
    pooled=[]
    for (target,market,variant), rows in sorted(groups.items()):
        n=sum(r["n_test"] for r in rows)
        pooled.append({"target":target,"market":market,"variant":variant,"n_test":n,
                       "leagues":len(rows),"nonzero_weights":sum(r["weight"]>0 for r in rows),
                       **{k:sum(r[k]*r["n_test"] for r in rows)/n for k in ("baseline_loss","timesfm_loss","control_loss","delta_vs_baseline","delta_vs_control")}})
    report={"status":"research_only", "selection":"development only; evaluation previously viewed, not a pristine blind test",
            "grid":GRID,"minimum_dev":MIN_N,"minimum_class":MIN_CLASS,"skipped":skipped,"pooled":pooled,"detail":results}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"skipped":skipped,"pooled":pooled},indent=2,allow_nan=False))


if __name__=="__main__":
    main()
