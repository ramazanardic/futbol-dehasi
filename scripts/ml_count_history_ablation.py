"""Count-specific causal features: matched ablation, not production promotion."""
import argparse
from collections import defaultdict, deque
import hashlib
import json
from pathlib import Path
from time import perf_counter

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from advanced_ml_shadow import KEY, SCORES, FEATURES, clean, features, losses, paired_ci
from advanced_ml_count_markets import CORNER, CARD, prepare, group, options, event


def count_history(d, cols):
    """Use only previously completed calendar days, with missing history explicit."""
    n = len(cols) // 2
    rows = []
    names = []
    for side in ("h", "a"):
        for window in (5, 15, 25):
            names.extend([f"cnt_{side}_{window}_n"] +
                         [f"cnt_{side}_{window}_{j}" for j in range(2*n)])
    names.extend(["cnt_league_n"] + [f"cnt_league_{j}" for j in range(2*n)])
    for league, part in d.groupby("Division"):
        history = defaultdict(lambda: deque(maxlen=25))
        league_hist = deque(maxlen=400)
        for day, games in part.groupby("MatchDate", sort=True):
            for m in games.itertuples(index=False):
                values = []
                for side in (m.HomeTeam, m.AwayTeam):
                    for window in (5, 15, 25):
                        h = list(history[side])[-window:]
                        values.extend([len(h), *(np.mean(h, axis=0) if h else np.zeros(2*n))])
                values.extend([len(league_hist), *(np.mean(league_hist, axis=0)
                               if league_hist else np.zeros(2*n))])
                rows.append(dict(zip(KEY+names, (league, day, m.HomeTeam, m.AwayTeam, *values), strict=True)))
            for m in games.itertuples(index=False):
                counts = np.array([getattr(m, c) for c in cols], float)
                home, away = counts[::2], counts[1::2]
                history[m.HomeTeam].append(np.r_[home, away])
                history[m.AwayTeam].append(np.r_[away, home])
                league_hist.append(np.r_[home, away])
    return pd.DataFrame(rows, columns=KEY+names), names


def benchmark(d, kind, cols, extra):
    results = []
    for year in (2024, 2025, 2026):
        tr, te = d[d.MatchDate.dt.year < year], d[d.MatchDate.dt.year == year]
        if len(tr) < 1000 or len(te) < 100:
            results.append(dict(year=year, family=kind, status="insufficient_data",
                                train_n=len(tr), test_n=len(te)))
            continue
        ts, ys = tr[cols].to_numpy(int), te[cols].to_numpy(int)
        support, freq = np.unique(ts, axis=0, return_counts=True)
        tg, sg = group(ts, kind), group(support, kind)
        classes = np.unique(tg)
        templates = np.stack([np.where(sg==c, freq, 0) for c in classes]).astype(float)
        templates /= templates.sum(1, keepdims=True)
        prior = np.array([(tg==c).sum() for c in classes], float)
        prior /= prior.sum()
        by_league = {}
        for league, part in tr.groupby("Division"):
            g = group(part[cols].to_numpy(int), kind)
            p = np.array([(g==c).sum() for c in classes], float) + 20*prior
            by_league[league] = p/p.sum()
        predictions = {"league_prior": np.stack([by_league.get(lg,prior) for lg in te.Division])}
        timing = {"league_prior": (0.,0.)}
        from catboost import CatBoostClassifier
        for name, factory in (
            ("logistic", lambda: make_pipeline(StandardScaler(), LogisticRegression(max_iter=500))),
            ("catboost", lambda: CatBoostClassifier(iterations=250, depth=5, learning_rate=.04,
                         random_seed=42, thread_count=2, verbose=False, allow_writing_files=False)),
        ):
            for suffix, featureset in (("goals", FEATURES), ("counts", FEATURES+extra)):
                model = factory()
                start = perf_counter()
                model.fit(tr[featureset], tg)
                fit = perf_counter()-start
                if not np.array_equal(model.classes_, classes):
                    raise ValueError("Class order mismatch")
                start = perf_counter()
                predictions[name+"_"+suffix] = model.predict_proba(te[featureset])
                timing[name+"_"+suffix] = fit, perf_counter()-start
        loss_by_model = defaultdict(list)
        br_by_model = defaultdict(list)
        option_rows = []
        for opt in options(kind):
            y = event(opt, ys, kind).astype(int)
            conditional = templates @ np.eye(2)[event(opt, support, kind).astype(int)]
            for name, p in predictions.items():
                ll, br = losses(p @ conditional, y)
                loss_by_model[name].append(ll)
                br_by_model[name].append(br)
                option_rows.append(dict(model=name, option=opt, logloss=float(ll.mean()),
                                        brier_sum=float(br.mean())))
        avg = {m:np.mean(v, axis=0) for m,v in loss_by_model.items()}
        for name, ll in avg.items():
            baseline = avg[name.replace("_counts","_goals")] if name.endswith("_counts") else avg["league_prior"]
            delta = ll-baseline
            results.append(dict(year=year, family=kind, model=name, train_n=len(tr), test_n=len(te),
                                mean_option_logloss=float(ll.mean()),
                                mean_option_brier=float(np.mean(br_by_model[name])),
                                delta_vs_reference=float(delta.mean()),
                                reference=name.replace("_counts","_goals") if name.endswith("_counts") else "league_prior",
                                paired_week_ci=paired_ci(delta,te.MatchDate),
                                fit_seconds=timing[name][0], predict_seconds=timing[name][1],
                                options=[row for row in option_rows if row["model"]==name]))
            print(year,kind,name,round(float(ll.mean()),6),"delta",round(float(delta.mean()),6),flush=True)
    return results


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    raw=pd.read_csv(a.input,usecols=lambda c:c in KEY+SCORES+CORNER+CARD,low_memory=False)
    clean_df=clean(raw)
    goal=features(clean_df)
    results=[]
    for kind,cols in (("corners",CORNER),("cards",CARD)):
        valid=prepare(raw,clean_df,cols)
        history,extra=count_history(valid,cols)
        d=goal.merge(valid[KEY+cols],on=KEY,validate="one_to_one").merge(history,on=KEY,validate="one_to_one")
        results.extend(benchmark(d,kind,cols,extra))
    report=dict(status="research_only_not_promotion",
                input_sha256=hashlib.sha256(a.input.read_bytes()).hexdigest(),results=results,
                limitations=["Full-time counts only; internal card settlement, not bookmaker settlement.",
                             "No odds or production-engine comparison. Same samples within each year/family.",
                             "Calendar-year exploratory intervals; not multiplicity-corrected.",
                             "Missing count history marked by zero sample counts, not observed zero values."])
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False),encoding="utf-8")


if __name__=="__main__":
    main()
