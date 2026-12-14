"""2026/27 paired out-of-season checks, run via motor_kor_test.py --kanit."""

import numpy as np
import pandas as pd
import yari_motoru_backtest as bt
from korner_kart_olcum import LINES
from quantfoot.markets import korner_kart_piyasa as kk
from quantfoot.data.fixture_scope import is_women_match
from quantfoot.models.kapanis_motoru import MIN_ODDS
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


def cards(cache=None):
    data = card_data()
    past = data[(data.MatchDate < CUT) & (data.MatchDate >= "2025-07-01")]
    test = data[data.MatchDate >= CUT]
    model = kk.train(data[data.MatchDate < CUT], "2026-07-01", "2025-07-01")
    pred = model.line_probs(test)
    if cache is not None:
        cache["card_test"] = test
        cache["card_pred"] = pred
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


def halves(df, cache=None):
    priced, grids = bt.priced_grids(df)
    params = bt.fit_upto(df, priced, grids, 2026)
    test = priced[priced.season == 2026].reset_index(drop=True)
    raw = grids[priced.season == 2026]
    gs = apply_score_factors(raw, params.score_factors)
    if cache is not None:
        cache["half_priced"] = priced
        cache["half_params"] = params
        cache["half_test"] = test
        cache["half_mkt_grid"] = gs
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
    cache = {}
    rows = full(data, df) + halves(df, cache=cache) + cards(cache=cache)
    result = summarize(rows)
    result.to_csv(path / "kanit.csv", index=False)
    nesine_check(path)
    halves_26 = _stat_half_predictions_2627(df, cache=cache)
    detay = evaluate_detailed_metrics(data, df, cache=cache, halves_26=halves_26)
    detay.to_csv(path / "detay_metrikler.csv", index=False)
    af = evaluate_odds_bands(data)
    af.to_csv(path / "oran_gruplari_af.csv", index=False)
    corr = error_correlations(data, df, halves_26=halves_26)
    corr.to_csv(path / "hata_korelasyonu.csv", index=False)
    print(result.to_string(index=False))


ODDS_BANDS_BINS = [MIN_ODDS, 1.50, 1.70, 2.00, 2.50, 3.00, np.inf]
ODDS_BANDS_LABELS = [
    f"A ({MIN_ODDS:.2f}-1.49)",
    "B (1.50-1.69)",
    "C (1.70-1.99)",
    "D (2.00-2.49)",
    "E (2.50-2.99)",
    "F (3.00+)",
]


def _ece_1d(p, y, bins=10):
    edges = np.linspace(0.0, 1.0, bins + 1)
    ece = 0.0
    n = len(p)
    for lo, hi in zip(edges[:-1], edges[1:]):
        mask = (p >= lo) & (p < hi if hi < 1.0 else p <= hi)
        cnt = int(mask.sum())
        if cnt:
            ece += (cnt / n) * abs(float(p[mask].mean()) - float(y[mask].mean()))
    return float(ece)


def compute_metrics_block(y, p, odds=None, clv=None):
    """10 standart olasılık ve bahis metriğini hesaplar: isabet, roi, brier, logloss, rps, ece, clv, max_dd, n, %95 GA."""
    y_arr = np.asarray(y, dtype=float)
    p_arr = np.asarray(p, dtype=float)
    n = len(y_arr)
    if n == 0:
        return dict(
            n=0,
            secilen_n=0,
            isabet=np.nan,
            gerceklesme=np.nan,
            roi=np.nan,
            pasif_roi=np.nan,
            brier=np.nan,
            logloss=np.nan,
            rps=np.nan,
            ece=np.nan,
            clv=np.nan,
            max_dd=np.nan,
            ci95_alt=np.nan,
            ci95_ust=np.nan,
        )
    if y_arr.ndim == 2:
        k = y_arr.shape[1]
        p_norm = p_arr / np.clip(p_arr.sum(axis=1, keepdims=True), 1e-12, None)
        pred_cls = p_norm.argmax(axis=1)
        true_cls = y_arr.argmax(axis=1)
        isabet = float((pred_cls == true_cls).mean())
        gercek = np.nan
        brier_vec = ((p_norm - y_arr) ** 2).sum(axis=1)
        brier = float(brier_vec.mean())
        logloss = float((-np.log(np.clip(p_norm[np.arange(n), true_cls], 1e-12, 1.0))).mean())
        if k == 3:
            cp = np.cumsum(p_norm, axis=1)[:, :-1]
            cy = np.cumsum(y_arr, axis=1)[:, :-1]
            rps = float((((cp - cy) ** 2).sum(axis=1) / (k - 1)).mean())
        else:
            rps = brier / k
        ece = _ece_1d(p_norm.max(axis=1), (pred_cls == true_cls).astype(float))
    else:
        isabet = float(((p_arr >= 0.5) == (y_arr > 0.5)).mean())
        gercek = float(y_arr.mean())
        brier_vec = (p_arr - y_arr) ** 2
        brier = float(brier_vec.mean())
        p_c = np.clip(p_arr, 1e-12, 1.0 - 1e-12)
        logloss = float(-(y_arr * np.log(p_c) + (1.0 - y_arr) * np.log(1.0 - p_c)).mean())
        rps = brier
        ece = _ece_1d(p_arr, y_arr)

    if n > 1:
        half_ci = 1.96 * float(brier_vec.std(ddof=1)) / np.sqrt(n)
        ci_lo, ci_hi = brier - half_ci, brier + half_ci
    else:
        ci_lo, ci_hi = np.nan, np.nan

    roi = np.nan
    pasif_roi = np.nan
    secilen_n = 0
    max_dd = np.nan
    if odds is not None:
        o_arr = np.asarray(odds, dtype=float)
        valid_o = np.isfinite(o_arr) & (o_arr > 1.0)
        if valid_o.any():
            y_win = (y_arr.argmax(axis=1) == p_arr.argmax(axis=1)).astype(float) if y_arr.ndim == 2 else y_arr
            net_all = y_win[valid_o] * o_arr[valid_o] - 1.0
            pasif_roi = float(net_all.mean())
            if p_arr.ndim == 2:
                p_sel = p_arr.max(axis=1)
            else:
                p_sel = p_arr
            pos_ev = valid_o & (p_sel * o_arr >= 1.0)
            secilen_n = int(pos_ev.sum())
            net = (y_win[pos_ev] * o_arr[pos_ev] - 1.0) if secilen_n else net_all
            roi = float((y_win[pos_ev] * o_arr[pos_ev] - 1.0).mean()) if secilen_n else np.nan
            cum = np.cumsum(net)
            peak = np.maximum.accumulate(np.insert(cum, 0, 0.0))[1:]
            max_dd = float(np.max(np.maximum(0.0, peak - cum)))

    clv_val = np.nan
    if clv is not None:
        c_arr = np.asarray(clv, dtype=float)
        c_valid = c_arr[np.isfinite(c_arr)]
        if len(c_valid):
            clv_val = float(c_valid.mean())

    return dict(
        n=int(n),
        secilen_n=secilen_n,
        isabet=isabet,
        gerceklesme=gercek,
        roi=roi,
        pasif_roi=pasif_roi,
        brier=brier,
        logloss=logloss,
        rps=rps,
        ece=ece,
        clv=clv_val,
        max_dd=max_dd,
        ci95_alt=ci_lo,
        ci95_ust=ci_hi,
    )


def _stat_half_predictions_2627(df, cache=None):
    """2026/27 ortak maçlarında keskin fiyattan bağımsız İlk Motor istatistiksel yarı olasılıkları."""
    from collections import defaultdict, deque
    from quantfoot.data.engine_archive import rates
    from quantfoot.models.kapanis_motoru import _grid, DEFAULT_RHO

    if cache and "half_test" in cache and "half_params" in cache and "half_mkt_grid" in cache:
        params = cache["half_params"]
        test = cache["half_test"]
        mkt_full = cache["half_mkt_grid"]
    else:
        priced, raw_grids = bt.priced_grids(df)
        params = bt.fit_upto(df, priced, raw_grids, 2026)
        test = priced[priced.season == 2026].reset_index(drop=True)
        mkt_full = apply_score_factors(raw_grids[priced.season == 2026], params.score_factors)
    # Kronolojik takım ve lig geçmişi yalnızca önceki maçlardan (leakage yok)
    test_keys = set(zip(test.Division, test.MatchDate, test.HomeTeam, test.AwayTeam))
    mus = {}
    for div, part in df.groupby("Division"):
        league = deque(maxlen=400)
        teams = defaultdict(lambda: deque(maxlen=25))
        for day, games in part.sort_values("MatchDate").groupby("MatchDate"):
            for x in games.itertuples():
                if (div, day, x.HomeTeam, x.AwayTeam) in test_keys:
                    mu = rates(teams[x.HomeTeam], teams[x.AwayTeam], league, day)
                    if mu:
                        mus[(div, day, x.HomeTeam, x.AwayTeam)] = mu
            for x in games.itertuples():
                league.append((day, x.FTHome, x.FTAway))
                teams[x.HomeTeam].append((day, x.FTHome, x.FTAway))
                teams[x.AwayTeam].append((day, x.FTAway, x.FTHome))

    idx_ok = [i for i, x in enumerate(test.itertuples()) if (x.Division, x.MatchDate, x.HomeTeam, x.AwayTeam) in mus]
    if not idx_ok:
        return None
    sub = test.iloc[idx_ok].reset_index(drop=True)
    lh = np.array([mus[(x.Division, x.MatchDate, x.HomeTeam, x.AwayTeam)][0] for x in sub.itertuples()])
    la = np.array([mus[(x.Division, x.MatchDate, x.HomeTeam, x.AwayTeam)][1] for x in sub.itertuples()])
    stat_grid = _grid(lh, la, DEFAULT_RHO)

    # Piyasa Yarı Motoru (aynı eşleşen alt küme)
    mkt_grid = mkt_full[idx_ok]
    h, a, x, y = np.indices((mkt_grid.shape[-1],) * 4)

    out = {"test": sub}
    for name, delta, ht in [("İY", x - y, True), ("2Y", h - a - x + y, False)]:
        dif = (sub.HTHome - sub.HTAway) if ht else (sub.FTHome - sub.FTAway - (sub.HTHome - sub.HTAway))
        ymat = np.eye(3)[1 - np.sign(dif.to_numpy()).astype(int)]
        events = np.stack([delta > 0, delta == 0, delta < 0])
        p_stat = np.zeros((len(sub), 3))
        p_mkt = np.zeros((len(sub), 3))
        for lg, g in sub.groupby("Division"):
            kern = np.einsum("khaxy,haxy->kha", events, params.table(lg))
            p_stat[g.index] = np.einsum("nha,kha->nk", stat_grid[g.index], kern)
            p_mkt[g.index] = np.einsum("nha,kha->nk", mkt_grid[g.index], kern)
        out[name] = (ymat, p_stat, p_mkt)
    return out


def _forward_clv_rows():
    """data/ileri_kayit kapanış fiyatına göre canlı ileri CLV ve ROI kayıtları."""
    from quantfoot.evaluation import ileri_kayit as ik

    root = bt.ROOT / "data/ileri_kayit"
    if not root.exists():
        return []
    led = ik.Ledger(root)
    tahminler, sonuclar, fiyatlar, secimler = led.read_canonical("tahminler", "sonuclar", "fiyatlar", "secimler")
    res_map = {r["id"]: r for r in sonuclar if r.get("ft") is not None}
    kickoffs = {t["id"]: t["kickoff_utc"] for t in tahminler if t.get("kickoff_utc")}
    closing = ik.closing_prices(fiyatlar, kickoffs)
    fair_close = {mid: ik.fair_from_prices(row) for mid, row in closing.items()}
    rows = []
    seen = set()
    for s in sorted(secimler, key=lambda r: str(r.get("kayit_utc") or "")):
        if s.get("tur") not in ("deger", "motor_deger", "yari_deger"):
            continue
        mid = s.get("id")
        sel = ik.norm_market(s.get("secim", ""))
        key = (mid, s.get("tur"), sel)
        if key in seen or mid not in res_map:
            continue
        seen.add(key)
        res = res_map[mid]
        won = ik.outcome(sel, res.get("ft"), res.get("ht"))
        if won is None:
            continue
        p = s.get("adil_p")
        odds = s.get("oran")
        if p is None or odds is None:
            continue
        c_p = (fair_close.get(mid) or {}).get(sel)
        clv = (float(odds) * float(c_p) - 1.0) if c_p else np.nan
        rows.append(dict(motor="İleri Kayıt (" + str(s["tur"]) + ")", sezon="2026/27", pazar="Tümü",
                         y=float(won), p=float(p), oran=float(odds), clv=clv))
    return rows


def evaluate_detailed_metrics(data, df, cache=None, halves_26=None):
    """Her motor × sezon × pazar için 10 ölçütlü detaylı performans tablosu."""
    records = []
    # 1. Tam maç: İlk Motor & Kapanış Motoru
    for season_val, s_label in [(2025, "2025/26"), (2026, "2026/27")]:
        ds = data[data.season == season_val].sort_values("MatchDate", kind="stable")
        if ds.empty:
            continue
        for engine, col in [("İlk Motor", "ilk"), ("Kapanış Motoru", "piyasa")]:
            m_all = compute_metrics_block(ds.sonuc, ds[col], ds.oran)
            records.append(dict(motor=engine, sezon=s_label, pazar=f"Tümü (1X2+2.5 ≥{MIN_ODDS:.2f})", **m_all))
            for pazar, g in ds.groupby("pazar"):
                m_p = compute_metrics_block(g.sonuc, g[col], g.oran)
                records.append(dict(motor=engine, sezon=s_label, pazar=pazar, **m_p))

    # 2. Yarı Motoru (Piyasa vs İstatistiksel/İlk) — 2026/27
    if halves_26 is None:
        halves_26 = _stat_half_predictions_2627(df, cache=cache)
    if halves_26:
        for name in ("İY", "2Y"):
            ymat, p_stat, p_mkt = halves_26[name]
            for engine, pred in [("Yarı Motoru (Piyasa)", p_mkt), ("Yarı Motoru (İstatistik)", p_stat)]:
                m_h = compute_metrics_block(ymat, pred)
                records.append(dict(motor=engine, sezon="2026/27", pazar=name, **m_h))

    # 3. Korner/Kart LightGBM v2 — 2026/27
    if cache and "card_test" in cache and "card_pred" in cache:
        test, cpred = cache["card_test"], cache["card_pred"]
    else:
        cdata = card_data()
        test = cdata[cdata.MatchDate >= CUT].sort_values("MatchDate", kind="stable")
        if not test.empty:
            model = kk.train(cdata[cdata.MatchDate < CUT], "2026-07-01", "2025-07-01")
            cpred = model.line_probs(test)
        else:
            cpred = None
    if not test.empty and cpred is not None:
        for name, target in LINES.items():
            y_c = target(test).astype(float)
            m_c = compute_metrics_block(y_c, cpred.loc[test.index, name])
            records.append(dict(motor="Korner/Kart LightGBM v2", sezon="2026/27", pazar=name, **m_c))

    # 4. İleri Kayıt Canlı Değer Seçimleri (CLV dahil)
    fwd_rows = _forward_clv_rows()
    if fwd_rows:
        fdf = pd.DataFrame(fwd_rows)
        for motor_name, g in fdf.groupby("motor"):
            m_f = compute_metrics_block(g.y, g.p, g.oran, g.clv)
            records.append(dict(motor=motor_name, sezon="2026/27", pazar="Canlı Değer Seçimleri", **m_f))

    return pd.DataFrame(records).round(6)


def evaluate_odds_bands(data):
    """A..F oran gruplarına göre İlk Motor ve Kapanış Motoru başarı ölçümü (2025/26 ve 2026/27 ayrı)."""
    d = data.copy()
    d["oran_grubu"] = pd.cut(d.oran, bins=ODDS_BANDS_BINS, right=False, labels=ODDS_BANDS_LABELS)
    records = []
    for season_val, s_label in [(2025, "2025/26"), (2026, "2026/27")]:
        ds = d[d.season == season_val].sort_values("MatchDate", kind="stable")
        if ds.empty:
            continue
        for band, gb in ds.groupby("oran_grubu", observed=True):
            for engine, col in [("İlk Motor", "ilk"), ("Kapanış Motoru", "piyasa")]:
                m_all = compute_metrics_block(gb.sonuc, gb[col], gb.oran)
                records.append(dict(motor=engine, sezon=s_label, oran_grubu=str(band), pazar="Tümü", **m_all))
                for pazar, gp in gb.groupby("pazar"):
                    m_p = compute_metrics_block(gp.sonuc, gp[col], gp.oran)
                    records.append(dict(motor=engine, sezon=s_label, oran_grubu=str(band), pazar=pazar, **m_p))
    return pd.DataFrame(records).round(6)


def error_correlations(data, df, halves_26=None):
    """Motorlar arasındaki (p - y) tahmin hata korelasyonlarını ölçer (Pearson & Spearman)."""
    records = []
    for season_val, s_label in [(2025, "2025/26"), (2026, "2026/27")]:
        ds = data[data.season == season_val]
        if ds.empty:
            continue
        for pazar, g in ds.groupby("pazar"):
            e1 = pd.Series((g.ilk - g.sonuc).to_numpy(float))
            e2 = pd.Series((g.piyasa - g.sonuc).to_numpy(float))
            records.append(
                dict(
                    sezon=s_label,
                    pazar=pazar,
                    karsilastirma="İlk Motor vs Kapanış Motoru",
                    n=len(g),
                    pearson_r=float(e1.corr(e2, method="pearson")),
                    spearman_r=float(e1.corr(e2, method="spearman")),
                )
            )
    if halves_26 is None:
        halves_26 = _stat_half_predictions_2627(df)
    if halves_26:
        for name in ("İY", "2Y"):
            ymat, p_stat, p_mkt = halves_26[name]
            for idx, side in enumerate(("1", "X", "2")):
                e_stat = pd.Series(p_stat[:, idx] - ymat[:, idx])
                e_mkt = pd.Series(p_mkt[:, idx] - ymat[:, idx])
                records.append(
                    dict(
                        sezon="2026/27",
                        pazar=f"{name} {side}",
                        karsilastirma="Yarı İstatistik vs Yarı Piyasa",
                        n=len(e_stat),
                        pearson_r=float(e_stat.corr(e_mkt, method="pearson")),
                        spearman_r=float(e_stat.corr(e_mkt, method="spearman")),
                    )
                )
        # Ortak piyasa girdisi bağımlılığı: Kapanış MS 1 hatası vs Yarı Piyasa İY 1 hatası
        sub = halves_26["test"]
        sub_iy = halves_26["İY"]
        ms_26 = data[(data.season == 2026) & (data.pazar == "MS 1")].copy()
        joined = sub[KEY].assign(e_iy1=sub_iy[2][:, 0] - sub_iy[0][:, 0]).merge(
            ms_26[KEY + ["piyasa", "sonuc"]], on=KEY, how="inner"
        )
        if not joined.empty:
            e_ms1 = pd.Series((joined.piyasa - joined.sonuc).to_numpy(float))
            e_iy1 = pd.Series(joined.e_iy1.to_numpy(float))
            records.append(
                dict(
                    sezon="2026/27",
                    pazar="MS 1 vs İY 1",
                    karsilastirma="Kapanış Motoru vs Yarı Motoru (Ortak Piyasa Bağımlılığı)",
                    n=len(joined),
                    pearson_r=float(e_ms1.corr(e_iy1, method="pearson")),
                    spearman_r=float(e_ms1.corr(e_iy1, method="spearman")),
                )
            )
    return pd.DataFrame(records).round(6)


def _norm_nesine_kod(value):
    if value is None or isinstance(value, bool):
        return None
    text = str(value).strip()
    return text or None


def forward(snapshots, results, errors=None):
    """Earliest verified full board per match & market, before applying the odds floor."""
    from quantfoot.evaluation import ileri_kayit as ik
    from quantfoot.evaluation.ileri_piyasa import MARKETS, verified_at
    from quantfoot.data.fixture_scope import excluded

    final = {}
    for row in results:
        if not isinstance(row, dict):
            if errors is not None:
                errors.append({"kaynak": "sonuclar", "id": None, "neden": "gecersiz_satir"})
            continue
        if not row.get("ft") or excluded(row):
            continue
        mid = row.get("id")
        if mid is None:
            if errors is not None:
                errors.append({"kaynak": "sonuclar", "id": None, "neden": "eksik_id"})
            continue
        try:
            value = (ik.utc(row["kickoff_utc"]), row["ft"], row.get("ht"))
        except (KeyError, TypeError, ValueError):
            if errors is not None:
                errors.append({"kaynak": "sonuclar", "id": mid, "neden": "gecersiz_sonuc_veya_tarih"})
            continue
        if mid in final and final[mid] != value:
            final[mid] = None
        else:
            final[mid] = value
    first = {}
    for row in snapshots:
        if not isinstance(row, dict):
            if errors is not None:
                errors.append({"kaynak": "nesine", "id": None, "neden": "gecersiz_satir"})
            continue
        if excluded(row) or row.get("fiyat_eski"):
            continue
        mid = row.get("id")
        code = _norm_nesine_kod(row.get("nesine_kod"))
        if not code:
            continue
        try:
            rec_ko = ik.utc(row["kickoff_utc"])
            rec_at = ik.utc(row["kayit_utc"])
        except (KeyError, TypeError, ValueError):
            if errors is not None:
                errors.append({"kaynak": "nesine", "id": mid, "nesine_kod": code, "neden": "gecersiz_tarih"})
            continue
        stamp = verified_at(row)
        if not stamp or not final.get(mid):
            continue
        ko, ft, ht = final[mid]
        if rec_ko != ko or rec_at >= ko:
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
            index = (code, ko, market)
            if index in first and first[index][0] <= stamp:
                continue
            first[index] = (stamp, prices, p / p.sum(), y)
    records = []
    for (code, ko, market), (_, odds, p, y) in first.items():
        valid = odds >= MIN_ODDS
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

    errors = []

    def read(name):
        for file in sorted((bt.ROOT / "data/ileri_kayit").glob("*/" + name + ".jsonl")):
            with file.open(encoding="utf-8") as stream:
                for line in stream:
                    if not line.strip():
                        continue
                    try:
                        yield json.loads(line)
                    except ValueError:
                        errors.append({"kaynak": name, "dosya": file.name, "neden": "bozuk_json"})

    df = forward(read("nesine"), read("sonuclar"), errors=errors)
    df.to_csv(path / f"nesine_{round(MIN_ODDS * 100)}.csv", index=False)
    (path / "nesine_hatalar.json").write_text(
        json.dumps({"bozuk_kayit_sayisi": len(errors), "kayitlar": errors[:200]}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return df
