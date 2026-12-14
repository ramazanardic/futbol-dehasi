"""TabPFN v2 CPU-only pilot with identical small-context controls."""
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

from advanced_ml_shadow import KEY, SCORES, FEATURES, clean, features, paired_ci
from advanced_ml_all_markets import catalog, states_from
from ml_season_goal_reference import empirical_masks, metrics
from ml_tabicl_shadow import split, CHECKPOINT

ATTRIBUTION = "Built with PriorLabs-TabPFN"


def partition(states):
    """At most nine classes; v2's class limit is ten."""
    h = states[:, 0] + states[:, 2]
    a = states[:, 1] + states[:, 3]
    total = h + a
    bucket = np.where(total <= 2, 0, np.where(total <= 4, 1, 2))
    return (bucket * 3 + 1 - np.sign(h-a)).astype(int)


def templates_for(states):
    support, counts = np.unique(states, axis=0, return_counts=True)
    labels = partition(support)
    classes = np.unique(labels)
    t = np.stack([np.where(labels == k, counts, 0) for k in classes]).astype(float)
    return support, classes, t/t.sum(axis=1, keepdims=True)


def benchmark(d):
    from tabpfn import TabPFNClassifier
    from tabpfn.constants import ModelVersion
    from tabicl import TabICLClassifier
    from catboost import CatBoostClassifier

    results = []
    opts = catalog()
    for year in (2024, 2025, 2026):
        tr, te = split(d, year, context=1000, test_size=256)
        yt, y = states_from(tr), states_from(te)
        support, classes, templates = templates_for(yt)
        masks = empirical_masks(opts, support, templates)
        xtr, xte = tr[FEATURES].to_numpy(float), te[FEATURES].to_numpy(float)
        models = {
            "logistic": make_pipeline(StandardScaler(), LogisticRegression(max_iter=500)),
            "catboost": CatBoostClassifier(iterations=250, depth=5, learning_rate=.04,
                random_seed=42, thread_count=2, verbose=False, allow_writing_files=False),
            "tabicl_v2": TabICLClassifier(checkpoint_version=CHECKPOINT, device="cpu",
                n_estimators=2, batch_size=1, random_state=42, n_jobs=2, verbose=False),
            "tabpfn_v2": TabPFNClassifier.create_default_for_version(ModelVersion.V2,
                device="cpu", n_estimators=2, random_state=42),
        }
        base = None
        for name, model in models.items():
            start = perf_counter()
            model.fit(xtr, partition(yt))
            fit = perf_counter()-start
            if not np.array_equal(model.classes_, classes):
                raise ValueError("Class order mismatch")
            start = perf_counter()
            p = model.predict_proba(xte)
            pred = perf_counter()-start
            rows, fams = metrics(p@masks, y, opts)
            avg = np.mean(list(fams.values()), axis=0)
            if base is None:
                base = avg
            delta = avg-base
            results.append(dict(year=year, model=name, train_n=len(tr), test_n=len(te),
                mean_family_logloss=float(avg.mean()), delta_vs_logistic=float(delta.mean()),
                paired_week_ci=paired_ci(delta, te.MatchDate), fit_seconds=fit,
                predict_seconds=pred, options=rows))
            print(year, name, round(float(avg.mean()), 6), "fit", round(fit, 3),
                  "predict", round(pred, 3), flush=True)
    return results


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", type=Path, default=Path("data/matches.csv"))
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    raw = pd.read_csv(a.input, usecols=KEY+SCORES, low_memory=False)
    d = clean(raw)
    df = features(d).merge(d[KEY+SCORES], on=KEY, validate="one_to_one")
    report = dict(status="bounded_research_pilot_not_promotion", attribution=ATTRIBUTION,
        license="https://huggingface.co/Prior-Labs/TabPFN-v2-clf/blob/main/LICENSE.txt",
        input_sha256=hashlib.sha256(a.input.read_bytes()).hexdigest(),
        versions={p:md.version(p) for p in ("tabpfn","tabicl","torch","numpy","scikit-learn","catboost")},
        results=benchmark(df), limitations=[
        "V2 only; no newer restricted checkpoints, no token or license acceptance automation.",
        "1000 training and 256 sampled test rows per year; nine coarse score-result classes.",
        "All controls refitted with identical grouping, contexts and templates; not comparable directly to larger TabICL pilot.",
        "No odds or prospective holdout; no independently audited checkpoint provenance.",
        "Do not promote or distribute derived model without license review."])
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False),
                        encoding="utf-8")


if __name__ == "__main__":
    main()
