"""Full-time corner/card outcome pilot. No bookmaker settlement equivalence claims."""
from pathlib import Path
import argparse
import hashlib
import importlib.metadata as md
import json
import re

import numpy as np
import pandas as pd

from advanced_ml_shadow import KEY, SCORES, FEATURES, clean, features, losses, paired_ci

CORNER = ["HomeCorners", "AwayCorners"]
CARD = ["HomeYellow", "AwayYellow", "HomeRed", "AwayRed"]


def options(kind):
    if kind == "corners":
        return ([f"Korner {x} {s}" for x in np.arange(6.5, 14, 1) for s in ("Üst", "Alt")]
                + [f"{t} Korner {x} {s}" for t in ("Ev", "Dep") for x in np.arange(2.5, 8, 1) for s in ("Üst", "Alt")]
                + [f"Korner Hnd {t} {x:+.1f}" for t in ("Ev", "Dep") for x in np.arange(-3.5, 4, 1)]
                + [f"Korner {x}" for x in ("1", "0", "2", "Tek", "Çift")])
    return ([f"Kart {x} {s}" for x in np.arange(1.5, 8, 1) for s in ("Üst", "Alt")]
            + [f"{t} Kart {x} {s}" for t in ("Ev", "Dep") for x in np.arange(.5, 4, 1) for s in ("Üst", "Alt")]
            + [f"Kart Puanı {x} {s}" for x in np.arange(15.5, 76, 10) for s in ("Üst", "Alt")]
            + ["Kırmızı Kart Var", "Kırmızı Kart Yok", "Ev Kırmızı Kart Var", "Dep Kırmızı Kart Var"]
            + [f"Kart {x}" for x in "102"])


def counts(states, kind):
    v = np.asarray(states, int)
    return (v[:, 0], v[:, 1]) if kind == "corners" else (v[:, 0]+v[:, 2], v[:, 1]+v[:, 3])


def event(name, states, kind):
    h, a = counts(states, kind)
    if "Kırmızı Kart" in name:
        v = states[:, 2] if name.startswith("Ev ") else states[:, 3] if name.startswith("Dep ") else states[:, 2]+states[:, 3]
        return v == 0 if name.endswith("Yok") else v > 0
    if name.startswith("Korner Hnd"):
        _, _, side, line = name.split()
        return (h-a if side == "Ev" else a-h)+float(line) > 0
    if name.endswith((" Tek", " Çift")):
        return (h+a)%2 == int(name.endswith(" Tek"))
    if re.fullmatch(r"(Korner|Kart) [102]", name):
        return np.sign(h-a) == 1-int(name[-1]) if name[-1] != "0" else h == a
    prefix, line, direction = name.rsplit(" ", 2)
    if prefix == "Kart Puanı":
        # Internal 10/25 convention only; NOT Nesine scoring.
        val = 10*(states[:, 0]+states[:, 1])+25*(states[:, 2]+states[:, 3])
    else:
        val = h if prefix.startswith("Ev ") else a if prefix.startswith("Dep ") else h+a
    over = val > float(line)
    return over if direction == "Üst" else ~over


def group(states, kind):
    h, a = counts(states, kind)
    return 3*np.minimum(h+a, 16 if kind == "corners" else 9)+1-np.sign(h-a)


def prepare(raw, df, cols):
    if not set(cols).issubset(raw):
        return pd.DataFrame()
    x = raw[KEY+cols].copy()
    x.MatchDate = pd.to_datetime(x.MatchDate, errors="coerce", utc=True).dt.tz_convert(None).dt.normalize()
    for k in KEY[2:]:
        x[k] = x[k].astype(str).str.strip()
    for c in cols:
        x[c] = pd.to_numeric(x[c], errors="coerce")
    x = x.dropna(subset=KEY+cols)
    x = x[(x[cols]>=0).all(1) & (x[cols]%1==0).all(1)]
    x = x.drop_duplicates(KEY+cols).drop_duplicates(KEY, keep=False)
    return df.merge(x, on=KEY, validate="one_to_one")


def benchmark(df, kind, cols):
    from catboost import CatBoostClassifier
    from lightgbm import LGBMClassifier
    out = []
    for year in (2024, 2025, 2026):
        tr, te = df[df.MatchDate.dt.year<year], df[df.MatchDate.dt.year==year]
        if len(tr)<1000 or len(te)<100:
            out.append(dict(year=year, family=kind, status="insufficient_data", train_n=len(tr), test_n=len(te)))
            continue
        train_states, test_states = tr[cols].to_numpy(int), te[cols].to_numpy(int)
        support, n = np.unique(train_states, axis=0, return_counts=True)
        train_group, support_group = group(train_states, kind), group(support, kind)
        classes = np.unique(train_group)
        templates = np.stack([np.where(support_group==c, n, 0) for c in classes]).astype(float)
        templates /= templates.sum(1, keepdims=True)
        prior = np.array([(train_group==c).sum() for c in classes], float)
        prior /= prior.sum()
        league_prior = {}
        for league, part in tr.groupby("Division"):
            g = group(part[cols].to_numpy(int), kind)
            p = np.array([(g==c).sum() for c in classes], float)+20*prior
            league_prior[league] = p/p.sum()
        pred = {"league_prior": np.stack([league_prior.get(lg, prior) for lg in te.Division])}
        for name, model in {
            "lightgbm": LGBMClassifier(n_estimators=250, learning_rate=.04, num_leaves=15, min_child_samples=100,
                                        random_state=42, n_jobs=2, verbosity=-1),
            "catboost": CatBoostClassifier(iterations=250, depth=5, learning_rate=.04, random_seed=42,
                                           thread_count=2, verbose=False, allow_writing_files=False),
        }.items():
            model.fit(tr[FEATURES], train_group)
            if not np.array_equal(model.classes_, classes):
                raise ValueError("Class order mismatch")
            pred[name] = model.predict_proba(te[FEATURES])
        for opt in options(kind):
            y = event(opt, test_states, kind).astype(int)
            conditional = templates @ np.eye(2)[event(opt, support, kind).astype(int)]
            probs = {m:p@conditional for m,p in pred.items()}
            ref = losses(probs["lightgbm"], y)[0]
            for name, p in probs.items():
                ll, br = losses(p, y)
                out.append(dict(year=year, family=kind, option=opt, model=name, train_n=len(tr), test_n=len(te),
                                class_counts=np.bincount(y,minlength=2).tolist(), mean_prob=p.mean(0).tolist(),
                                log_loss=float(ll.mean()), brier_sum=float(br.mean()),
                                logloss_vs_lightgbm=float((ll-ref).mean()), paired_week_ci=paired_ci(ll-ref,te.MatchDate)))
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/matches.csv"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    raw = pd.read_csv(args.input, usecols=lambda c:c in KEY+SCORES+CORNER+CARD, low_memory=False)
    df = features(clean(raw))
    results, coverage = [], {}
    for kind, cols in (("corners", CORNER), ("cards", CARD)):
        part = prepare(raw, df, cols)
        coverage[kind] = {"matched_rows": len(part), "option_count":len(options(kind))}
        if not part.empty:
            results.extend(benchmark(part, kind, cols))
    report = dict(status="research_only_not_promotion", input_sha256=hashlib.sha256(args.input.read_bytes()).hexdigest(),
                  versions={p:md.version(p) for p in ("numpy","pandas","catboost","lightgbm","scikit-learn")},
                  coverage=coverage, results=results,
                  limitations=["Goal-history features only; no dedicated count history yet.",
                               "No first or half-time corner outcomes.",
                               "Card points are internal 10/25, not verified bookmaker settlement.",
                               "No odds, mixed combination or player outcome test."])
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False),encoding="utf-8")


if __name__ == "__main__":
    main()
