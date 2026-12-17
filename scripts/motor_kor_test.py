"""Walk forward on common price rows. Historical Elo is never filled from today's snapshot."""

import json
import argparse
from collections import defaultdict, deque
from pathlib import Path
import numpy as np
import pandas as pd
import yari_motoru_backtest as bt
from beraberlik_devre_testi import exchange_2627
from quantfoot.data.engine_archive import rates
from quantfoot.data.fixture_scope import is_women_match
from quantfoot.models.kapanis_motoru import _grid, DEFAULT_RHO

ORAN_TABANI = 1.01  # gerçek ondalık oranın en küçüğü; sabit alt oran kuralı yok


def weight(previous):
    if len(previous) < 100:
        return 0.0
    delta = previous.ilk - previous.piyasa
    return float(np.clip(((previous.sonuc - previous.piyasa) * delta).sum() / max(1e-10, (delta**2).sum()), 0, 0.5))


def _replay_matches(df):
    """Keep a single copy only when the source rows agree on scores and prices."""
    identity = ["Division", "MatchDate", "HomeTeam", "AwayTeam"]
    return df.drop_duplicates().drop_duplicates(identity, keep=False)


def replay():
    df = bt.load()
    df = pd.concat([df[(df.season >= 2023) & (df.season < 2026)], exchange_2627()[df.columns]], ignore_index=True)
    df = _replay_matches(df[(df.HTHome >= 0) & (df.HTAway >= 0)])
    df = df[~np.array([is_women_match(d, h, a) for d, h, a in zip(df.Division, df.HomeTeam, df.AwayTeam)])]
    rows = []
    for div, part in df.groupby("Division"):
        league = deque(maxlen=400)
        teams = defaultdict(lambda: deque(maxlen=25))
        for day, games in part.sort_values("MatchDate").groupby("MatchDate"):
            for x in games.itertuples():
                if x.season < 2024:
                    continue
                mu = rates(teams[x.HomeTeam], teams[x.AwayTeam], league, day)
                if mu:
                    rows.append((x.Index, *mu))
            for x in games.itertuples():
                league.append((day, x.FTHome, x.FTAway))
                teams[x.HomeTeam].append((day, x.FTHome, x.FTAway))
                teams[x.AwayTeam].append((day, x.FTAway, x.FTHome))
    indexed = df.loc[[r[0] for r in rows]].copy()
    indexed["lh"], indexed["la"] = np.array([r[1:] for r in rows]).T
    d, grids = bt.priced_grids(indexed)
    first = _grid(d.lh.to_numpy(), d.la.to_numpy(), DEFAULT_RHO)
    h, a = np.indices(grids.shape[1:])
    result = []
    for name, col, mask, y in [
        ("MS 1", "PSHome", h > a, d.FTHome > d.FTAway),
        ("MS X", "PSDraw", h == a, d.FTHome == d.FTAway),
        ("MS 2", "PSAway", h < a, d.FTHome < d.FTAway),
        ("2.5 Üst", "PSOver25", h + a > 2, d.FTHome + d.FTAway > 2),
        ("2.5 Alt", "PSUnder25", h + a < 3, d.FTHome + d.FTAway < 3),
    ]:
        one = d[["season", "Division", "MatchDate", "HomeTeam", "AwayTeam"]].copy()
        one["pazar"] = name
        one["oran"] = d[col]
        one["ilk"] = first[:, mask].sum(axis=1)
        one["piyasa"] = grids[:, mask].sum(axis=1)
        one["sonuc"] = y.astype(int)
        result.append(one)
    all_rows = pd.concat(result, ignore_index=True)
    all_rows = all_rows[all_rows.oran >= ORAN_TABANI].copy()
    all_rows["bant"] = pd.cut(
        all_rows.oran, [ORAN_TABANI, 1.25, 1.5, 2, 3, np.inf], right=False, labels=[f"{ORAN_TABANI:.2f}-1.24", "1.25-1.49", "1.50-1.99", "2-2.99", "3+"]
    )
    outputs = []
    for season in [2025, 2026]:
        for name, g in all_rows.groupby("pazar"):
            test = g[g.season == season].copy()
            test["agirlik"] = weight(g[g.season < season])
            test["karma"] = test.piyasa + test.agirlik * (test.ilk - test.piyasa)
            outputs.append(test)
    return pd.concat(outputs, ignore_index=True), df


def score(data, keys):
    scores = []
    for model in ("ilk", "piyasa", "karma"):
        e = data[model] - data.sonuc
        g = data.assign(brier=e**2, hata=e, yanlis=((data[model] >= 0.5) != data.sonuc).astype(int))
        stat = (
            g.groupby(keys, observed=True)
            .agg(
                n=("sonuc", "size"),
                yanlis=("yanlis", "sum"),
                brier=("brier", "mean"),
                sapma=("hata", "mean"),
                ilk_agirlik=("agirlik", "mean"),
            )
            .reset_index()
        )
        scores.append(stat.assign(model=model))
    return pd.concat(scores).round(7)


def halves(df):
    # One score per match and period. No half-time bookmaker price in this archive.
    from quantfoot.models.yari_motoru import apply_score_factors

    priced, grids = bt.priced_grids(df)
    out = []
    for season in [2025, 2026]:
        params = bt.fit_upto(df, priced, grids, season)
        use = priced.season == season
        test = priced[use].reset_index(drop=True)
        gs = apply_score_factors(grids[use], params.score_factors)
        h, a, x, y = np.indices((gs.shape[-1],) * 4)
        for lg, g in test.groupby("Division"):
            for period, diff, target in [
                ("İY", x - y, g.HTHome - g.HTAway),
                ("2Y", h - a - x + y, g.FTHome - g.FTAway - g.HTHome + g.HTAway),
            ]:
                kernel = np.einsum("khaxy,haxy->kha", np.stack([diff > 0, diff == 0, diff < 0]), params.table(lg))
                p = np.einsum("nha,kha->nk", gs[g.index], kernel)
                ytrue = np.sign(target.to_numpy()).astype(int)
                out.append(
                    dict(
                        season=season,
                        lig=lg,
                        pazar=period,
                        n=len(g),
                        yanlis=int((p.argmax(1) != 1 - ytrue).sum()),
                        brier=float(((p - np.eye(3)[1 - ytrue]) ** 2).sum(1).mean()),
                    )
                )
    return pd.DataFrame(out)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--kanit", action="store_true", help="2026/27 eşleştirilmiş referans denetimi")
    parser.add_argument("--cikti", type=Path, default=Path("reports/research/motor_kor_test"))
    args = parser.parse_args()
    path = args.cikti
    path.mkdir(parents=True, exist_ok=True)
    data, df = replay()
    if args.kanit:
        from motor_kanit import audit

        audit(data, df, path)
    data.to_csv(path / "denemeler.csv.gz", index=False)
    score(data, ["season", "Division", "pazar", "bant"]).to_csv(path / "hata.csv", index=False)
    score(data, ["season", "pazar"]).to_csv(path / "pazar.csv", index=False)
    report = score(data, ["season"])
    print(report.to_string(index=False), flush=True)
    halves(df).to_csv(path / "yari.csv", index=False)
    print(
        json.dumps(
            data.drop_duplicates(["Division", "MatchDate", "HomeTeam", "AwayTeam"]).groupby("season").size().to_dict()
        )
    )


if __name__ == "__main__":
    main()
