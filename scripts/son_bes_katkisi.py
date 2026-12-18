"""Son beş maçın ek tahmin gücünü yıllık ileri testle ölçer. Üretim ağırlıklarını değiştirmez."""
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.archive_quality import valid_half_score_rows
from quantfoot.data.fixture_scope import kadin_disi

ODDS = ["OddHome", "OddDraw", "OddAway", "Over25", "Under25"]
FULL = ["FTHome", "FTAway"]
HALF = ["HTHome", "HTAway"]
KEY = ["Division", "MatchDate", "HomeTeam", "AwayTeam"]
MARKETS = ["MS X", "2.5 Üst", "3.5 Üst", "İY 1.5 Üst"]


def prepare(raw):
    x = kadin_disi(raw).copy()
    x["MatchDate"] = pd.to_datetime(x.MatchDate, errors="coerce")
    x = x.dropna(subset=KEY).drop_duplicates(KEY, keep=False)
    x = x[x.HomeTeam != x.AwayTeam].sort_values("MatchDate").reset_index(drop=True)
    for col in ODDS + FULL + HALF:
        x[col] = pd.to_numeric(x[col], errors="coerce")
    full = x[FULL]
    valid = (np.isfinite(full) & full.ge(0) & full.eq(np.floor(full))).all(axis=1)
    x = x.loc[valid].copy()
    goals = x.FTHome + x.FTAway
    x["MS X"] = (x.FTHome == x.FTAway).astype(float)
    x["2.5 Üst"] = (goals > 2.5).astype(float)
    x["3.5 Üst"] = (goals > 3.5).astype(float)
    x["İY 1.5 Üst"] = (x.HTHome + x.HTAway > 1.5).astype(float).where(
        valid_half_score_rows(x[FULL], x[HALF]))
    # İki taraf için aynı ligde, aynı isimle kaydedilmiş önceki beş maç.
    sides = pd.concat([x[["Division", "MatchDate", *MARKETS]].assign(
        team=x[side + "Team"], side=side, row=x.index) for side in ("Home", "Away")],
        ignore_index=True).sort_values("MatchDate")
    group = ["Division", "team"]
    clash = sides.duplicated(group + ["MatchDate"], keep=False)
    sides.loc[clash, MARKETS] = np.nan
    g = sides.groupby(group, sort=False)
    lag = g[MARKETS].shift(1)
    form = lag.groupby([sides[c] for c in group], sort=False).rolling(5).mean().droplevel([0, 1])
    form = form.reindex(sides.index)
    form.loc[clash, :] = np.nan
    # Önceki yanıttaki örüntü: iki takımın da önceki ikişer maçı.
    pair = (lag["İY 1.5 Üst"] + g["İY 1.5 Üst"].shift(2)).mask(clash)
    previous = pd.concat([g.row.shift(1), g.row.shift(2)], axis=1, ignore_index=True)
    for side in ("Home", "Away"):
        block = sides[sides.side == side]
        x[[side + "One", side + "Two"]] = previous.loc[block.index].set_axis(block.row)
        x[side + "Pair"] = pair.loc[block.index].set_axis(block.row)
        x[[side + m for m in MARKETS]] = form.loc[block.index].set_axis(block.row)
    x["four"] = (x.HomePair + x.AwayPair).eq(4)
    for h in (x.HomeOne, x.HomeTwo):
        x["four"] &= h.ne(x.AwayOne) & h.ne(x.AwayTwo)
    return x


def intervals(dates, delta):
    # Aynı haftadaki maçları birlikte yeniden örnekle.
    weeks = dates.dt.to_period("W")
    grouped = pd.Series(delta, index=dates.index).groupby(weeks).agg(["sum", "size"])
    rng = np.random.default_rng(1826)
    ids = rng.integers(len(grouped), size=(2000, len(grouped)))
    values = grouped["sum"].to_numpy()[ids].sum(1) / grouped["size"].to_numpy()[ids].sum(1)
    return np.quantile(values, [0.025, 0.975])


def evaluate(raw, cutoff):
    x = prepare(raw[pd.to_datetime(raw.MatchDate, errors="coerce") < cutoff])
    x = x.loc[(np.isfinite(x[ODDS]) & x[ODDS].gt(1)).all(axis=1)].copy()
    odds = 1 / x[ODDS]
    ms = odds.iloc[:, :3].div(odds.iloc[:, :3].sum(axis=1), axis=0)
    over = odds.Over25 / (odds.Over25 + odds.Under25)
    base = pd.DataFrame({"draw": np.log(ms.OddDraw / (1 - ms.OddDraw)),
                         "goal": np.log(over / (1 - over)),
                         "gap": abs(ms.OddHome - ms.OddAway),
                         "home": ms.OddHome}, index=x.index)
    base = base.join(pd.get_dummies(x.Division, dtype=float))
    results = []
    for market in MARKETS:
        cols = ["Home" + market, "Away" + market]
        frame = x.dropna(subset=[market, *cols])
        sets = [base.loc[frame.index], base.loc[frame.index].join(frame[cols])]
        for year in range(2023, cutoff.year + 1):
            train = frame.MatchDate.dt.year < year
            test = frame.MatchDate.dt.year == year
            if not test.any() or frame.loc[train, market].nunique() < 2:
                continue
            actual = frame.loc[test, market].to_numpy()
            for j, features in enumerate(sets):
                clf = LogisticRegression(max_iter=1000, tol=1e-7)
                clf.fit(features.loc[train], frame.loc[train, market])
                pred = clf.predict_proba(features.loc[test])[:, 1]
                if j == 0:
                    prior = pred
            results.append(pd.DataFrame({"market": market, "date": frame.loc[test, "MatchDate"],
                                         "actual": actual, "base": prior, "form": pred,
                                         "four": frame.loc[test, "four"]}))
    return pd.concat(results, ignore_index=True)


def report(results):
    lines = ["| Pazar | Maç | Temel Brier | Formlu Brier | Fark ve %95 aralık | Log-loss farkı |",
             "|---|---:|---:|---:|---:|---:|"]
    for market, rows in results.groupby("market", sort=False):
        y = rows.actual.to_numpy()
        p = np.clip(rows[["base", "form"]].to_numpy(), 1e-12, 1 - 1e-12)
        sq = (p - y[:, None]) ** 2
        loss = -np.log(np.where(y[:, None] == 1, p, 1 - p))
        delta = sq[:, 1] - sq[:, 0]
        lo, hi = intervals(rows.date, delta)
        lines.append(f"| {market} | {len(y)} | {sq[:, 0].mean():.6f} | {sq[:, 1].mean():.6f} | "
                     f"{delta.mean():+.6f} [{lo:+.6f}, {hi:+.6f}] | {np.diff(loss.mean(axis=0))[0]:+.6f} |")
    rows = results[(results.market == MARKETS[-1]) & results.four]
    if len(rows):
        y = rows.actual.to_numpy()
        delta = y - rows.base.to_numpy()
        lo, hi = intervals(rows.date, delta)
        lines.extend(["", "### İki takımın da önceki ikişer maçında ilk yarıda en az iki gol",
                      "", f"{len(rows)} maçta {int(y.sum())} isabet (%{100*y.mean():.2f}). "
                      f"Temel model ortalaması %{100*rows.base.mean():.2f}. "
                      f"Fark {100*delta.mean():+.2f} yüzde puan "
                      f"(%95 aralık {100*lo:+.2f} ile {100*hi:+.2f})."])
    return "\n".join(lines)


if __name__ == "__main__":
    cutoff = pd.Timestamp(sys.argv[1] if len(sys.argv) > 1 else "2026-12-18")
    data = pd.read_csv(ROOT / "data/matches.csv", low_memory=False)
    print(report(evaluate(data, cutoff)))
