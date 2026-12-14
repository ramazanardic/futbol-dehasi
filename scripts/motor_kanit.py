"""2026/27 paired out-of-season checks, run via motor_kor_test.py --kanit."""

import numpy as np
import pandas as pd
import yari_motoru_backtest as bt
from korner_kart_olcum import LINES
from quantfoot.markets import korner_kart_piyasa as kk
from quantfoot.data.fixture_scope import is_women_match
from quantfoot.models.yari_motoru import default_params, apply_score_factors

CUT = pd.Timestamp("2026-07-01")
KEY = ["MatchDate", "Division", "HomeTeam", "AwayTeam"]


def eligible(df):
    return df.loc[[not is_women_match(d, h, a) for d, h, a in zip(df.Division, df.HomeTeam, df.AwayTeam)]]


def freeze_days(frame):
    # All games in a competition on the same date see the same pre-day averages.
    d = frame.sort_values(["MatchDate", "MatchTime"], kind="stable").copy()
    for col in ("lg_c", "lg_y", "lg_fl"):
        d[col] = d.groupby(["Division", "MatchDate"])[col].transform(lambda x: x.iloc[0])
    return d


def card_data():
    prev = pd.read_csv(bt.ROOT / "data/matches.csv", low_memory=False, parse_dates=["MatchDate"])
    prev = prev[(prev.MatchDate >= "2018-07-01") & (prev.MatchDate < CUT) & prev.FTHome.notna()]
    names = dict(
        Div="Division",
        Date="MatchDate",
        Time="MatchTime",
        HC="HomeCorners",
        AC="AwayCorners",
        HY="HomeYellow",
        AY="AwayYellow",
        HR="HomeRed",
        AR="AwayRed",
        HS="HomeShots",
        AS="AwayShots",
        HST="HomeTarget",
        AST="AwayTarget",
        HF="HomeFouls",
        AF="AwayFouls",
        BFEH="PSHome",
        BFED="PSDraw",
        BFEA="PSAway",
        FTHG="FTHome",
        FTAG="FTAway",
    )
    names.update({"BFE>2.5": "PSOver25", "BFE<2.5": "PSUnder25"})
    parts = []
    for path in sorted((bt.ROOT / "data/global_odds/latest/season_2627").glob("*.csv")):
        part = pd.read_csv(path, encoding_errors="replace").rename(columns=names)
        if not set(KEY + kk.STAT_COLS).issubset(part):
            continue
        part["MatchDate"] = pd.to_datetime(part.MatchDate, dayfirst=True, errors="coerce")
        parts.append(part)
    new = pd.concat(parts, ignore_index=True)
    new = new[(new.MatchDate >= CUT) & (new.MatchDate < "2027-07-01")].copy()
    required = kk.STAT_COLS + ["FTHome", "FTAway", "PSHome", "PSDraw", "PSAway", "PSOver25", "PSUnder25"]
    new[required] = new[required].apply(pd.to_numeric, errors="coerce")
    new = new.dropna(subset=required)
    new = new[(new[kk.STAT_COLS] >= 0).all(axis=1) & (new[required[-5:]] > 1).all(axis=1)]
    data = eligible(pd.concat([prev, new], ignore_index=True).drop_duplicates(KEY))
    # Exclude same-day repeat teams before feature generation.
    teams = pd.concat([data[["MatchDate", side]].rename(columns={side: "club"}) for side in ("HomeTeam", "AwayTeam")])
    data = data.drop(index=teams.index[teams.duplicated(keep=False)].unique())
    return freeze_days(kk.prepare(data))


def cards():
    data = card_data()
    past = data[(data.MatchDate < CUT) & (data.MatchDate >= "2025-07-01")]
    test = data[data.MatchDate >= CUT]
    model = kk.train(data[data.MatchDate < CUT], "2026-07-01", "2025-07-01")
    pred = model.line_probs(test)
    out = []
    for name, target in LINES.items():
        base = test.Division.map(target(past).groupby(past.Division).mean())
        ix = base.notna()
        y = target(test)[ix].astype(float)
        out.append(record("Korner/Kart", name, "Lig", test.MatchDate[ix], y, pred.loc[ix, name], base[ix]))
    return out


def record(engine, market, baseline, dates, y, p, q):
    y, p, q = map(lambda x: np.asarray(x, dtype=float), (y, p, q))
    if not (len(dates) > 0 and y.shape == p.shape == q.shape and len(y) == len(dates)):
        raise ValueError("eşleşmeyen örnek")
    for a in (y, p, q):
        if not np.isfinite(a).all() or (a < -1e-8).any() or (a > 1 + 1e-8).any():
            raise ValueError("geçersiz olasılık")
        if a.ndim == 2 and not np.allclose(a.sum(axis=1), 1):
            raise ValueError("olasılık toplamı")

    def loss(a):
        return ((a - y) ** 2).reshape(len(y), -1).sum(axis=1)

    return (engine, market, baseline, pd.DataFrame(dict(day=np.asarray(dates), model=loss(p), base=loss(q))))


def summarize(rows, repeats=30000):
    rng = np.random.default_rng(2627)
    out = []
    for engine, market, baseline, d in rows:
        diff = d.model - d.base
        blocks = diff.groupby(d.day.dt.to_period("W-SUN")).agg(["sum", "size"]).to_numpy()
        idx = rng.integers(len(blocks), size=(repeats, len(blocks)))
        totals = blocks[idx].sum(axis=1)
        draws = totals[:, 0] / totals[:, 1]
        alpha = 0.025 / len(rows)
        lo, hi = np.quantile(draws, [alpha, 1 - alpha])
        verdict = "yetersiz" if len(blocks) < 12 else "daha iyi" if hi < 0 else "daha kötü" if lo > 0 else "belirsiz"
        out.append(
            dict(
                motor=engine,
                pazar=market,
                referans=baseline,
                n=len(d),
                hafta=len(blocks),
                model=d.model.mean(),
                baz=d.base.mean(),
                fark=diff.mean(),
                alt=lo,
                ust=hi,
                sonuc=verdict,
            )
        )
    return pd.DataFrame(out).round(7)


def halves(df):
    priced, grids = bt.priced_grids(df)
    params = bt.fit_upto(df, priced, grids, 2026)
    test = priced[priced.season == 2026].reset_index(drop=True)
    raw = grids[priced.season == 2026]
    gs = apply_score_factors(raw, params.score_factors)
    h, a, x, y = np.indices((gs.shape[-1],) * 4)
    out = []
    for name, delta, ht in [("İY", x - y, True), ("2Y", h - a - x + y, False)]:

        def label(g):
            dif = g.HTHome - g.HTAway
            if not ht:
                dif = g.FTHome - g.FTAway - dif
            return np.eye(3)[1 - np.sign(dif.to_numpy()).astype(int)]

        history = df[df.season == 2025]
        league = {lg: label(g).mean(axis=0) for lg, g in history.groupby("Division")}
        events = np.stack([delta > 0, delta == 0, delta < 0])

        def predict(t, g):
            return np.einsum("nha,kha->nk", g, np.einsum("khaxy,haxy->kha", events, t))

        pred = np.zeros((len(test), 3))
        for lg, g in test.groupby("Division"):
            pred[g.index] = predict(params.table(lg), gs[g.index])
        base = predict(default_params().table(None), raw)
        out.append(record("Yarı", name, "Binom", test.MatchDate, label(test), pred, base))
        ix = test.Division.isin(league)
        out.append(
            record(
                "Yarı",
                name,
                "Lig",
                test.MatchDate[ix],
                label(test)[ix],
                pred[ix],
                np.stack(test.Division[ix].map(league)),
            )
        )
    return out


def full(data, df):
    current = df[df.season == 2026].copy()
    prior = df[df.season == 2025]
    out = []
    for market, cols, i, label in [
        ("MS 1", ["PSHome", "PSDraw", "PSAway"], 0, prior.FTHome > prior.FTAway),
        ("MS X", ["PSHome", "PSDraw", "PSAway"], 1, prior.FTHome == prior.FTAway),
        ("MS 2", ["PSHome", "PSDraw", "PSAway"], 2, prior.FTHome < prior.FTAway),
        ("2.5 Üst", ["PSOver25", "PSUnder25"], 0, prior.FTHome + prior.FTAway > 2),
        ("2.5 Alt", ["PSOver25", "PSUnder25"], 1, prior.FTHome + prior.FTAway < 3),
    ]:
        d = data[(data.season == 2026) & (data.pazar == market)].merge(
            current[KEY + cols], on=KEY, validate="one_to_one"
        )
        inv = 1 / d[cols].to_numpy(float)
        p = inv[:, i] / inv.sum(axis=1)
        league = d.Division.map(label.groupby(prior.Division).mean())
        ix = league.notna()
        for engine, prob in [("İlk", d.ilk), ("Kapanış", d.piyasa)]:
            out.append(record(engine, market, "Lig", d.MatchDate[ix], d.sonuc[ix], prob[ix], league[ix]))
            out.append(record(engine, market, "Basit piyasa", d.MatchDate, d.sonuc, prob, p))
    return out


def audit(data, df, path):
    rows = full(data, df) + halves(df) + cards()
    result = summarize(rows)
    result.to_csv(path / "kanit.csv", index=False)
    nesine_check(path)
    print(result.to_string(index=False))


def forward(snapshots, results):
    """Earliest verified full board per match & market, before applying the odds floor."""
    from quantfoot.evaluation import ileri_kayit as ik
    from quantfoot.evaluation.ileri_piyasa import MARKETS, verified_at
    from quantfoot.data.fixture_scope import excluded

    final = {}
    for row in results:
        if not row.get("ft") or excluded(row):
            continue
        value = (ik.utc(row["kickoff_utc"]), row["ft"], row.get("ht"))
        mid = row["id"]
        if mid in final and final[mid] != value:
            final[mid] = None
        else:
            final[mid] = value
    first = {}
    for row in snapshots:
        mid = row.get("id")
        stamp = verified_at(row)
        if not stamp or not final.get(mid) or excluded(row) or row.get("fiyat_eski") or not row.get("nesine_kod"):
            continue
        ko, ft, ht = final[mid]
        if ik.utc(row["kickoff_utc"]) != ko or ik.utc(row["kayit_utc"]) >= ko:
            continue
        for market, keys in MARKETS.items():
            if market != "MS" and not row.get("model_ou25_kullanildi"):
                continue
            y = ik._index(keys, ft, ht)
            if y is None:
                continue
            try:
                prices = np.array([float(row["oranlar"][k]) for k in keys])
                p = np.array([float(row["motor_p"][k]) for k in keys])
            except (TypeError, KeyError, ValueError):
                continue
            if (
                not np.isfinite(prices).all()
                or not (prices > 1).all()
                or not (p >= 0).all()
                or abs(p.sum() - 1) > 0.005
            ):
                continue
            index = (row["nesine_kod"], ko, market)
            if index in first and first[index][0] <= stamp:
                continue
            first[index] = (stamp, prices, p / p.sum(), y)
    records = []
    for (code, ko, market), (_, odds, p, y) in first.items():
        valid = odds >= 1.30
        if not valid.any():
            continue
        for method, weights in [("motor", p), ("düşük oran", 1 / odds)]:
            choice = np.where(valid, weights, -1).argmax()
            hit = int(choice == y)
            records.append(dict(pazar=market, yontem=method, gun=ko.date(), isabet=hit, net=odds[choice] * hit - 1))
    if not records:
        return pd.DataFrame(columns=["pazar", "yontem", "n", "gun", "tutan", "getiri"])
    return (
        pd.DataFrame(records)
        .groupby(["pazar", "yontem"])
        .agg(n=("net", "size"), gun=("gun", "nunique"), tutan=("isabet", "sum"), getiri=("net", "mean"))
        .reset_index()
        .round(6)
    )


def nesine_check(path):
    import json

    def read(name):
        for file in sorted((bt.ROOT / "data/ileri_kayit").glob("*/" + name + ".jsonl")):
            with file.open(encoding="utf-8") as stream:
                for line in stream:
                    if line.strip():
                        yield json.loads(line)

    forward(read("nesine"), read("sonuclar")).to_csv(path / "nesine_130.csv", index=False)
