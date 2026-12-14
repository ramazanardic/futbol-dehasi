"""All score-derived MarketBook options, research-only coherent forecast benchmark."""
from types import SimpleNamespace
from pathlib import Path
import argparse
import hashlib
import importlib.metadata as md
import json

import numpy as np
import pandas as pd

from advanced_ml_shadow import KEY, SCORES, FEATURES, clean, features, losses, paired_ci
from quantfoot.markets.goal_markets import goal_event_mask, price_goal_markets, price_asian_markets, _sub_lines


def view(states):
    h1, a1, h2, a2 = np.asarray(states, dtype=int).T
    return SimpleNamespace(h1=h1, a1=a1, h2=h2, a2=a2, fh=h1+h2, fa=a1+a2,
                           p=np.ones(len(h1)))


def states_from(d):
    h, a, h1, a1 = d[SCORES].to_numpy(int).T
    return np.column_stack([h1, a1, h-h1, a-a1])


def group(states):
    g = view(states)
    # A compact mutually exclusive partition of all scores, including extreme totals.
    return 3*np.minimum(g.fh+g.fa, 6) + 1-np.sign(g.fh-g.fa)


def option_mask(name, g):
    if name == "Skor Diğer":
        return (g.fh > 6) | (g.fa > 6)
    if name == "İY Skor Diğer":
        return (g.h1 > 3) | (g.a1 > 3)
    return goal_event_mask(name, g)


def settlement(name, g, family):
    if family == "Beraberlikte İade":
        values = g.fh-g.fa if name == "DNB Ev" else g.fa-g.fh
        line = 0.
    elif family == "Asya Handikabı":
        side, text = name.split()
        values = g.fh-g.fa if side == "Ev" else g.fa-g.fh
        line = float(text)
    else:
        text, side = name.split()
        values = g.fh+g.fa if side == "Üst" else -g.fh-g.fa
        line = -float(text) if side == "Üst" else float(text)
    subs = _sub_lines(line)
    # 0 loss, 1 half-loss, 2 push, 3 half-win, 4 win.
    return (np.sign(values[:, None]+np.array(subs)).sum(1)*(2//len(subs))+2).astype(int)


def catalog():
    seed = np.ones((2, 2, 2, 2))
    return [(family, option, 2) for family, opts in price_goal_markets(seed).items() for option in opts] + [
        (family, option, 5) for family, opts in price_asian_markets(seed).items() for option in opts]


def class_templates(states):
    # Empirical conditional distributions on exact observed four-part scores.
    support, counts = np.unique(states, axis=0, return_counts=True)
    groups = group(support)
    classes = np.unique(groups)
    templates = np.stack([np.where(groups == c, counts, 0) for c in classes]).astype(float)
    templates /= templates.sum(axis=1, keepdims=True)
    return support, classes, templates


def event_classes(family, name, k, g):
    return option_mask(name, g).astype(int) if k == 2 else settlement(name, g, family)


def benchmark_all(df):
    from catboost import CatBoostClassifier
    from lightgbm import LGBMClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    output = []
    options = catalog()
    for year in (2024, 2025, 2026):
        train = df[df.MatchDate.dt.year < year]
        test = df[df.MatchDate.dt.year == year]
        if len(train) < 1000 or len(test) < 100:
            raise ValueError(f"Insufficient sample: {year}")
        tr, te = states_from(train), states_from(test)
        support, classes, templates = class_templates(tr)
        group_train = group(tr)
        xtr, xte = train[FEATURES], test[FEATURES]
        models = {
            "logistic": make_pipeline(StandardScaler(), LogisticRegression(max_iter=500)),
            "lightgbm": LGBMClassifier(n_estimators=250, learning_rate=.04, num_leaves=15,
                                        min_child_samples=100, random_state=42, n_jobs=2, verbosity=-1),
            "catboost": CatBoostClassifier(iterations=250, depth=5, learning_rate=.04,
                                           random_seed=42, thread_count=2, verbose=False,
                                           allow_writing_files=False),
        }
        counts = np.array([(group_train == c).sum() for c in classes], float)
        prior = counts/counts.sum()
        league_prior = {}
        for league, part in train.groupby("Division"):
            gl = group(states_from(part))
            c = np.array([(gl == x).sum() for x in classes], float)+20*prior
            league_prior[league] = c/c.sum()
        predictions = {"league_prior": np.stack([league_prior.get(lg, prior) for lg in test.Division])}
        for name, model in models.items():
            model.fit(xtr, group_train)
            if not np.array_equal(model.classes_, classes):
                raise ValueError(f"Class mismatch: {name}")
            predictions[name] = model.predict_proba(xte)
        gs, gt = view(support), view(te)
        for family, name, k in options:
            y = event_classes(family, name, k, gt)
            state_y = event_classes(family, name, k, gs)
            conditional = templates @ np.eye(k)[state_y]
            # Tiny common probability floor is for scoring only, not a production distribution.
            all_p = {m: p@conditional for m, p in predictions.items()}
            ref = losses(all_p["lightgbm"], y)[0]
            for model, p in all_p.items():
                ll, br = losses(p, y)
                output.append(dict(year=year, family=family, option=name, model=model,
                                   test_n=len(test), train_n=len(train),
                                   class_counts=np.bincount(y, minlength=k).tolist(),
                                   mean_prob=p.mean(0).tolist(), log_loss=float(ll.mean()),
                                   brier_sum=float(br.mean()), logloss_vs_lightgbm=float((ll-ref).mean()),
                                   paired_week_ci=paired_ci(ll-ref, test.MatchDate)))
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/matches.csv"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    raw = pd.read_csv(args.input, usecols=KEY+SCORES, low_memory=False)
    d = clean(raw)
    f = features(d)
    df = f.merge(d[KEY+SCORES], on=KEY, validate="one_to_one")
    report = {
        "status": "research_only_not_promotion",
        "input_sha256": hashlib.sha256(args.input.read_bytes()).hexdigest(),
        "versions": {p: md.version(p) for p in ("numpy", "pandas", "scikit-learn", "catboost", "lightgbm")},
        "raw_n": len(raw), "clean_n": len(d), "feature_n": len(df),
        "leagues": sorted(df.Division.unique()), "option_count": len(catalog()),
        "unmeasured": {
            "15. Goal timing": "Only most-goals half from scores; minute and first/last scorer not measured.",
            "16. Goalscorer": "Requires pre-match player profiles and matched outcomes.",
            "17. Player props": "Requires exact matched player stat and settlement.",
            "18. Corners": "Separate count benchmark needed.",
            "19. Cards": "Separate count benchmark and provider scoring rules needed.",
            "20. Mixed combos": "Only combinations in the goal catalog tested; cross-stat dependence not measured.",
        },
        "results": benchmark_all(df),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False), encoding="utf-8")
    print(f"Scope: {report['option_count']} score-derived options, {len(df)} feature rows")
    

if __name__ == "__main__":
    main()
