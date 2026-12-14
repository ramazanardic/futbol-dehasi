"""Read-only chronological ML pilot; no production model or prices."""
from collections import defaultdict, deque
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from quantfoot.data.fixture_scope import is_women_match
from quantfoot.data.engine_archive import rates
from quantfoot.models.kapanis_motoru import _grid, DEFAULT_RHO

# Explicit men's league registry, deliberately narrow pilot.
LEAGUES = {"E0", "E1", "E2", "E3", "D1", "D2", "I1", "I2", "SP1", "SP2", "F1", "F2", "T1", "N1", "P1", "B1"}
KEY = ["Division", "MatchDate", "HomeTeam", "AwayTeam"]
SCORES = ["FTHome", "FTAway", "HTHome", "HTAway"]
TARGETS = ("result", "six_plus", "btts", "first_btts", "second_btts", "both_halves_btts")
FEATURES = ["mu_h", "mu_a", "h_n", "a_n", "h_rest", "a_rest", "league_h", "league_a"]
for side in ("h", "a"):
    for window in (5, 15):
        FEATURES += [f"{side}_{window}_{x}" for x in ("gf", "ga", "hgf", "hga", "sgf", "sga", "six", "hbtts", "sbtts")]


def clean(raw, *, end_day="2026-12-14"):
    d = raw[KEY + SCORES].copy()
    d["MatchDate"] = pd.to_datetime(d.MatchDate, errors="coerce", utc=True).dt.tz_convert(None).dt.normalize()
    for c in SCORES:
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d = d.dropna(subset=KEY + SCORES)
    for c in ("HomeTeam", "AwayTeam"):
        d[c] = d[c].astype(str).str.strip()
    d = d[d.Division.isin(LEAGUES) & (d.MatchDate >= "2020-01-01") & (d.MatchDate < end_day)]
    d = d[(d.HomeTeam != "") & (d.AwayTeam != "") & (d.HomeTeam != d.AwayTeam)]
    d = d[(d[SCORES] >= 0).all(axis=1) & (d[SCORES] % 1 == 0).all(axis=1)]
    d = d[(d.HTHome <= d.FTHome) & (d.HTAway <= d.FTAway)]
    d = d.loc[[not is_women_match(l, h, a) for l, h, a in zip(d.Division, d.HomeTeam, d.AwayTeam)]]
    d = d.drop_duplicates(KEY + SCORES).drop_duplicates(KEY, keep=False)
    # Ambiguous double bookings within the same league/day: discard every affected fixture.
    long = pd.concat([d[KEY[:2] + [side]].rename(columns={side: "team"}) for side in KEY[2:]])
    bad = set(map(tuple, long[long.duplicated(keep=False)].to_numpy()))
    d = d.loc[[(l, t, h) not in bad and (l, t, a) not in bad for l, t, h, a in d[KEY].itertuples(index=False, name=None)]]
    return d.sort_values(KEY).reset_index(drop=True)


def labels(fh, fa, hh, ha):
    sh, sa = fh - hh, fa - ha
    first, second = int(hh > 0 and ha > 0), int(sh > 0 and sa > 0)
    return (int(1 - np.sign(fh - fa)), int(fh + fa >= 6), int(fh > 0 and fa > 0),
            first, second, first * second)


def features(d):
    rows = []
    for league, part in d.groupby("Division"):
        hist = defaultdict(lambda: deque(maxlen=25))
        league_hist = deque(maxlen=400)
        for day, games in part.groupby("MatchDate", sort=True):
            for m in games.itertuples():
                h, a = hist[m.HomeTeam], hist[m.AwayTeam]
                means = rates([(x[0], x[1], x[2]) for x in h],
                              [(x[0], x[1], x[2]) for x in a], league_hist, day)
                if means is None:
                    continue
                lh, la = np.mean([x[1:] for x in league_hist], axis=0)
                vals = [*means, len(h), len(a), (day-h[-1][0]).days, (day-a[-1][0]).days, lh, la]
                for team in (h, a):
                    for n in (5, 15):
                        vals.extend(np.mean([x[1:] for x in list(team)[-n:]], axis=0))
                row = dict(zip(FEATURES, vals, strict=True))
                row.update(dict(zip(TARGETS, labels(m.FTHome, m.FTAway, m.HTHome, m.HTAway), strict=True)))
                row.update(Division=league, MatchDate=day, HomeTeam=m.HomeTeam, AwayTeam=m.AwayTeam)
                rows.append(row)
            # Freeze the whole day's feature state before updating any results.
            for m in games.itertuples():
                fh, fa, hh, ha = m.FTHome, m.FTAway, m.HTHome, m.HTAway
                _, six, _, first, second, _ = labels(fh, fa, hh, ha)
                league_hist.append((day, fh, fa))
                for team, gf, ga, hg, ag in ((m.HomeTeam, fh, fa, hh, ha), (m.AwayTeam, fa, fh, ha, hh)):
                    hist[team].append((day, gf, ga, hg, ag, gf-hg, ga-ag, six, first, second))
    return pd.DataFrame(rows).sort_values(KEY).reset_index(drop=True) if rows else pd.DataFrame()


def losses(p, y):
    p = np.asarray(p, float)
    y = np.asarray(y, int)
    if p.ndim != 2 or len(p) != len(y) or not np.isfinite(p).all() or (p < 0).any():
        raise ValueError("Invalid probabilities")
    if not np.allclose(p.sum(axis=1), 1, atol=1e-6):
        raise ValueError("Probabilities do not sum to one")
    return -np.log(np.clip(p[np.arange(len(y)), y], 1e-12, 1)), ((p-np.eye(p.shape[1])[y])**2).sum(axis=1)


def paired_ci(delta, dates):
    # Resample complete calendar weeks; report exploratory, unadjusted interval.
    week = dates.dt.to_period("W-SUN")
    blocks = pd.DataFrame({"d": delta, "week": week.to_numpy()}).groupby("week").d.agg(["sum", "count"])
    if len(blocks) < 12:
        return None
    rng = np.random.default_rng(42)
    idx = rng.integers(0, len(blocks), size=(2000, len(blocks)))
    means = blocks["sum"].to_numpy()[idx].sum(1) / blocks["count"].to_numpy()[idx].sum(1)
    return np.quantile(means, [0.025, 0.975]).tolist()


def benchmark(df):
    from catboost import CatBoostClassifier
    from lightgbm import LGBMClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    results = []
    for year in (2024, 2025, 2026):
        tr = df[df.MatchDate.dt.year < year]
        te = df[df.MatchDate.dt.year == year]
        if len(tr) < 1000 or len(te) < 100:
            raise ValueError(f"Insufficient data for {year}")
        xtr, xte = tr[FEATURES], te[FEATURES]
        grids = _grid(te.mu_h.to_numpy(), te.mu_a.to_numpy(), DEFAULT_RHO)
        h, a = np.indices(grids.shape[1:])
        for target in TARGETS:
            k = 3 if target == "result" else 2
            ytr, y = tr[target].to_numpy(int), te[target].to_numpy(int)
            if not np.array_equal(np.unique(ytr), np.arange(k)):
                raise ValueError(f"Missing class: {year} {target}")
            counts = np.bincount(ytr, minlength=k) + 1
            global_prior = counts / counts.sum()
            prior = {}
            for lg, part in tr.groupby("Division"):
                c = np.bincount(part[target], minlength=k) + 20*global_prior
                prior[lg] = c/c.sum()
            probs = {"league_prior": np.stack([prior.get(lg, global_prior) for lg in te.Division])}
            if target == "result":
                probs["form_grid_no_elo"] = np.stack([grids[:, mask].sum(1) for mask in (h>a, h==a, h<a)], axis=1)
            elif target in ("six_plus", "btts"):
                mask = h+a >= 6 if target == "six_plus" else (h>0)&(a>0)
                p = grids[:, mask].sum(1)
                probs["form_grid_no_elo"] = np.column_stack([1-p, p])
            models = {
                "logistic": make_pipeline(StandardScaler(), LogisticRegression(max_iter=500)),
                "lightgbm": LGBMClassifier(n_estimators=250, learning_rate=.04, num_leaves=15,
                                            min_child_samples=100, random_state=42, n_jobs=2, verbosity=-1),
                "catboost": CatBoostClassifier(iterations=250, depth=5, learning_rate=.04,
                                               random_seed=42, thread_count=2, verbose=False,
                                               allow_writing_files=False),
            }
            for name, model in models.items():
                model.fit(xtr, ytr)
                if not np.array_equal(model.classes_, np.arange(k)):
                    raise ValueError(f"Unexpected class order: {name}")
                probs[name] = model.predict_proba(xte)
            reference = losses(probs["lightgbm"], y)[0]
            for name, p in probs.items():
                ll, br = losses(p, y)
                row = dict(year=year, target=target, model=name, train_n=len(tr), test_n=len(te),
                           class_counts=np.bincount(y, minlength=k).tolist(),
                           mean_prob=p.mean(0).tolist(), log_loss=float(ll.mean()),
                           brier_sum=float(br.mean()), logloss_vs_lightgbm=float((ll-reference).mean()),
                           paired_week_ci=paired_ci(ll-reference, te.MatchDate))
                results.append(row)
    return results


def main():
    import importlib.metadata as md
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/matches.csv"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    raw = pd.read_csv(args.input, usecols=KEY+SCORES, low_memory=False)
    clean_df = clean(raw)
    df = features(clean_df)
    if df.empty:
        raise ValueError("No eligible features")
    report = dict(status="research_only_not_promotion", raw_rows=len(raw), clean_rows=len(clean_df),
                  feature_rows=len(df), leagues=sorted(df.Division.unique()),
                  input_sha256=hashlib.sha256(args.input.read_bytes()).hexdigest(),
                  versions={p: md.version(p) for p in ("numpy", "pandas", "scikit-learn", "catboost", "lightgbm")},
                  results=benchmark(df))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False), encoding="utf-8")
    print(f"Research report: {args.output}, feature rows: {len(df)}")


if __name__ == "__main__":
    main()
