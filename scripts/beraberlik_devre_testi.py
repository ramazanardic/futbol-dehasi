"""Sezon dışı MS X ve devre skoru bilindiğinde ikinci yarı 1X2 kıyası."""
import argparse
import json
import pandas as pd

import numpy as np
import yari_motoru_backtest as bt


def second_half(grid, table, ht):
    """Return prior, halftime posterior and supported rows in home/draw/away order."""
    n = grid.shape[-1]
    h, a, x, y = np.indices((n,) * 4)
    effects = np.stack([h-x > a-y, h-x == a-y, h-x < a-y])
    kernel = table * effects
    prior = np.einsum("bha,cha->bc", grid, kernel.sum(axis=(3, 4)))
    post = np.zeros_like(prior)
    for u, v in np.unique(ht, axis=0):
        if 0 <= u < n and 0 <= v < n:
            mask = (ht == (u, v)).all(axis=1)
            post[mask] = np.einsum("bha,cha->bc", grid[mask], kernel[:, :, :, u, v])
    mass = post.sum(axis=1)
    valid = mass > 0
    post[valid] /= mass[valid, None]
    return prior, post, valid


def exchange_2627():
    """Use pre-closing Betfair exchange columns, never impute absent Pinnacle prices."""
    parts = []
    rename = dict(Div="Division", Date="MatchDate", FTHG="FTHome", FTAG="FTAway",
                  HTHG="HTHome", HTAG="HTAway", BFEH="PSHome", BFED="PSDraw", BFEA="PSAway")
    rename.update({"BFE>2.5": "PSOver25", "BFE<2.5": "PSUnder25"})
    for path in sorted((bt.ROOT / "data/global_odds/latest/season_2627").glob("*.csv")):
        frame = pd.read_csv(path, encoding_errors="replace").rename(columns=rename)
        if not set(rename.values()).issubset(frame):
            continue
        frame["MatchDate"] = pd.to_datetime(frame.MatchDate, dayfirst=True, errors="coerce")
        for field in list(rename.values())[2:]:
            frame[field] = pd.to_numeric(frame[field], errors="coerce")
        frame = frame.dropna(subset=list(rename.values()) + ["HomeTeam", "AwayTeam"])
        frame = frame[(frame.MatchDate >= "2026-07-01") & (frame.MatchDate < "2027-07-01")]
        parts.append(frame.assign(season=2026))
    return pd.concat(parts, ignore_index=True)


def run(exchange=False):
    df = bt.load()
    if exchange:
        df = pd.concat([df[df.season < 2026], exchange_2627()[df.columns]], ignore_index=True)
    df = df[(df.HTHome >= 0) & (df.HTAway >= 0)].drop_duplicates(
        ["Division", "MatchDate", "HomeTeam", "AwayTeam"])
    priced, grids = bt.priced_grids(df)
    draw = bt.devig_power_batch(priced[["PSHome", "PSDraw", "PSAway"]].to_numpy(float))[:, 1]
    label = (priced.FTHome == priced.FTAway).to_numpy(int)
    report = []
    for season in sorted(int(s) for s in priced.season.unique() if s >= (2026 if exchange else 2021)):
        before = (priced.season < season).to_numpy()
        test = (priced.season == season).to_numpy()
        if not before.any():
            continue
        # Only previous seasons inform the draw correction. Shrink toward zero by 500 matches.
        offset = (label[before]-draw[before]).sum() / (before.sum()+500)
        p = draw[test]
        adj = np.clip(p+offset, .001, .999)
        params = bt.fit_upto(df, priced, grids, season)
        gc = bt.ym.apply_score_factors(grids[test], params.score_factors)
        te = priced[test]
        ht = te[["HTHome", "HTAway"]].to_numpy(int)
        goals = te[["FTHome", "FTAway"]].to_numpy(int) - ht
        target = 1-np.sign(goals[:, 0]-goals[:, 1])
        prior = np.zeros((len(te), 3))
        post = np.zeros_like(prior)
        valid = np.zeros(len(te), dtype=bool)
        for lg in te.Division.unique():
            idx = (te.Division == lg).to_numpy()
            prior[idx], post[idx], valid[idx] = second_half(gc[idx], params.table(lg), ht[idx])
        def loss(probs):
            return round(float(bt.losses(probs[valid], target[valid]).mean()), 6)
        report.append(dict(season=season, matches=len(te), supported=int(valid.sum()),
                           draw_base=round(float(bt.losses(p, label[test]).mean()), 6),
                           draw_adjusted=round(float(bt.losses(adj, label[test]).mean()), 6),
                           second_prematch=loss(prior), second_at_break=loss(post)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--borsa-2627", action="store_true")
    print(json.dumps(run(parser.parse_args().borsa_2627), indent=2))
