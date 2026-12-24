"""Walk-forward measurement of the Kapanış Motoru against the market (reports/research/kapanis_motoru.md).

Every number is out of sample: each season is predicted only with parameters fitted on earlier seasons, and
team states are released one whole day at a time. Prices: PS* = Pinnacle at football-data's collection time
(the bet-time price), PSC* = Pinnacle closing, Odd*/Over25 = Bet365 (stand-in for a soft book such as Nesine).

    python scripts/kapanis_motoru_backtest.py                 # report
    python scripts/kapanis_motoru_backtest.py --fit           # print BTTS calibration on all seasons
    python scripts/kapanis_motoru_backtest.py --eski-motor 3000   # also score predict_match on a 2023+ sample
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import datetime as dt
import json
import math
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.models.kapanis_motoru import (  # noqa: E402
    calibrate_btts,
    devig_power_batch,
    market_probabilities,
    raise_btts,
    score_grid_from_market,
)

TEST_FROM = 2023
REPORT_MD = ROOT / "reports" / "research" / "kapanis_motoru.md"
REPORT_JSON = ROOT / "reports" / "research" / "kapanis_motoru.json"


def load(path: Path) -> pd.DataFrame:
    d = pd.read_csv(path, low_memory=False)
    d["MatchDate"] = pd.to_datetime(d["MatchDate"])
    d = d[d["FTResult"].isin(["H", "D", "A"])].sort_values("MatchDate", kind="stable").reset_index(drop=True)
    return d


def ll3(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    return -np.log(np.clip(p[np.arange(len(y)), y], 1e-12, 1.0))


def rps3(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    o = np.eye(3)[y]
    return 0.5 * ((np.cumsum(p, 1) - np.cumsum(o, 1))[:, :2] ** 2).sum(1)


def brier3(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    return ((p - np.eye(3)[y]) ** 2).sum(1)


def ll2(p: np.ndarray, o: np.ndarray) -> np.ndarray:
    p = np.clip(p, 1e-12, 1 - 1e-12)
    return -(o * np.log(p) + (1 - o) * np.log(1 - p))


def boot_ci(x: np.ndarray, reps: int = 2000, seed: int = 7) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(x), size=(reps, len(x)))
    means = x[idx].mean(1)
    return float(np.quantile(means, 0.025)), float(np.quantile(means, 0.975))


# ---------------------------------------------------------------- 1X2: can anything beat the sharp price?
def causal_features(d: pd.DataFrame, p_close: np.ndarray, p_soft: np.ndarray) -> np.ndarray:
    """Team signals known before each match day: market ratings from past closing prices, pi-ratings, form."""
    n = len(d)
    market_rating: dict = defaultdict(float)
    league_hfa: dict = defaultdict(lambda: 0.35)
    pi: dict = defaultdict(lambda: [0.0, 0.0])
    out = np.full((n, 2), np.nan)
    div, ht, at = d["Division"].to_numpy(), d["HomeTeam"].to_numpy(), d["AwayTeam"].to_numpy()
    fh, fa = d["FTHome"].to_numpy(float), d["FTAway"].to_numpy(float)
    dates = d["MatchDate"].to_numpy()

    def g(r: float) -> float:
        return (10 ** (abs(r) / 3.0) - 1.0) * math.copysign(1.0, r)

    i = 0
    while i < n:
        j = i
        while j < n and dates[j] == dates[i]:
            j += 1
        for k in range(i, j):
            h, a = (div[k], ht[k]), (div[k], at[k])
            out[k, 0] = league_hfa[div[k]] + market_rating[h] - market_rating[a]
            out[k, 1] = g(pi[h][0]) - g(pi[a][1])
        for k in range(i, j):  # results and closing prices are released after the whole day
            h, a = (div[k], ht[k]), (div[k], at[k])
            p = p_close[k] if np.isfinite(p_close[k]).all() else p_soft[k]
            if np.isfinite(p).all():
                err = math.log(p[0] / p[2]) - (league_hfa[div[k]] + market_rating[h] - market_rating[a])
                market_rating[h] += 0.12 * err
                market_rating[a] -= 0.12 * err
                league_hfa[div[k]] += 0.002 * err
            err = (fh[k] - fa[k]) - (g(pi[h][0]) - g(pi[a][1]))
            w = 3.0 * math.log10(1.0 + abs(err)) * math.copysign(1.0, err)
            pi[h][0] += 0.035 * w
            pi[h][1] += 0.035 * 0.7 * w
            pi[a][1] -= 0.035 * w
            pi[a][0] -= 0.035 * 0.7 * w
        i = j
    return out


def fit_offset_logit(x: np.ndarray, offset: np.ndarray, y: np.ndarray, l2: float) -> tuple[np.ndarray, np.ndarray]:
    """Multinomial logistic correction on top of log market probabilities (draw is the reference class)."""
    k = x.shape[1]
    rows = np.arange(len(y))

    def f(w: np.ndarray) -> tuple[float, np.ndarray]:
        coef = np.column_stack([w[:k], np.zeros(k), w[k:2 * k]])
        z = offset + x @ coef + np.array([w[2 * k], 0.0, w[2 * k + 1]])
        z -= z.max(1, keepdims=True)
        lse = np.log(np.exp(z).sum(1))
        loss = -(z[rows, y] - lse).mean() + l2 * (w[:2 * k] ** 2).sum()
        grad_z = np.exp(z - lse[:, None])
        grad_z[rows, y] -= 1.0
        grad_z /= len(y)
        gw = x.T @ grad_z
        gb = grad_z.sum(0)
        grad = np.concatenate([gw[:, 0] + 2 * l2 * w[:k], gw[:, 2] + 2 * l2 * w[k:2 * k], [gb[0], gb[2]]])
        return loss, grad

    w = minimize(f, np.zeros(2 * k + 2), jac=True, method="L-BFGS-B").x
    return np.column_stack([w[:k], np.zeros(k), w[k:2 * k]]), np.array([w[2 * k], 0.0, w[2 * k + 1]])


def softmax(z: np.ndarray) -> np.ndarray:
    z = z - z.max(1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(1, keepdims=True)


def section_1x2(d: pd.DataFrame, px: dict[str, np.ndarray], y: np.ndarray, year: np.ndarray) -> dict:
    feats = causal_features(d, px["PSC"], px["B365"])
    lps = np.log(px["PS"])
    sup = lps[:, 0] - lps[:, 2]
    soft = np.log(px["B365"] / px["PS"])
    best = np.log(px["MAX"] / px["PS"])
    ou = px["PS_O25"]
    x = np.column_stack([
        feats[:, 0] - sup, feats[:, 1] / 2.0, (d["HomeElo"] - d["AwayElo"]).to_numpy(float) / 400.0,
        soft[:, 0] - soft[:, 2], soft[:, 1], best[:, 0] - best[:, 2], best[:, 1],
        np.where(np.isfinite(ou), ou - 0.5, 0.0), np.isfinite(ou).astype(float), np.abs(sup),
    ])
    x = np.nan_to_num(x)
    base = np.isfinite(px["PS"]).all(1) & np.isfinite(px["PSC"]).all(1) & np.isfinite(px["B365"]).all(1)
    base &= np.isfinite(px["MAX"]).all(1) & (year >= 2012)
    model = np.full((len(d), 3), np.nan)
    flb = np.full((len(d), 3), np.nan)
    for season in range(2019, int(year.max()) + 1):
        tr, te = base & (year < season), base & (year == season)
        if not te.any() or tr.sum() < 1000:  # arşiv 2020'de başlar: ilk sezonun öğrenecek geçmişi yok
            continue
        xs = (x - x[tr].mean(0)) / (x[tr].std(0) + 1e-9)  # ölçek de yalnız önceki sezonlardan
        coef, b = fit_offset_logit(xs[tr], lps[tr], y[tr], 1e-4)
        model[te] = softmax(lps[te] + xs[te] @ coef + b)
        # favourite-longshot / draw correction alone: z_c = a_c log p_c + b_c, last six seasons
        tr6 = tr & (year >= season - 6)

        def f(w: np.ndarray, tr6: np.ndarray = tr6) -> float:
            z = lps[tr6] * w[:3] + np.array([w[3], 0.0, w[4]])
            return float(ll3(softmax(z), y[tr6]).mean())

        w = minimize(f, np.array([1.0, 1.0, 1.0, 0.0, 0.0]), method="L-BFGS-B").x
        flb[te] = softmax(lps[te] * w[:3] + np.array([w[3], 0.0, w[4]]))
    te = base & (year >= TEST_FROM) & np.isfinite(model).all(1)
    if not te.any():
        raise SystemExit("1X2 ölçümü için önceki sezonu olan test maçı yok")
    rows = {}
    for name, p in (("Pinnacle (bahis anı)", px["PS"][te]), ("Bet365", px["B365"][te]),
                    ("Kalibre piyasa (FLB)", flb[te]), ("Piyasa + model düzeltmesi", model[te]),
                    ("Pinnacle kapanış", px["PSC"][te])):
        rows[name] = {"log_loss": float(ll3(p, y[te]).mean()), "rps": float(rps3(p, y[te]).mean()),
                      "brier": float(brier3(p, y[te]).mean())}
    diff_model = ll3(model[te], y[te]) - ll3(px["PS"][te], y[te])
    diff_flb = ll3(flb[te], y[te]) - ll3(px["PS"][te], y[te])
    diff_close = ll3(px["PSC"][te], y[te]) - ll3(px["PS"][te], y[te])
    return {
        "n": int(te.sum()),
        "rows": rows,
        "delta_ll_vs_ps": {
            "model": [float(diff_model.mean()), *boot_ci(diff_model)],
            "flb": [float(diff_flb.mean()), *boot_ci(diff_flb)],
            "kapanis": [float(diff_close.mean()), *boot_ci(diff_close)],
        },
    }


# ---------------------------------------------------------------- derived goal markets
def section_goals(d: pd.DataFrame, px: dict[str, np.ndarray], year: np.ndarray, fit_only: bool) -> dict:
    ok = np.isfinite(px["PS"]).all(1) & np.isfinite(px["PS_O25"]) & (year >= 2016)
    idx = np.where(ok)[0]
    raw = score_grid_from_market(px["PS"][idx], px["PS_O25"][idx], btts_calibration=None)
    mk_raw = market_probabilities(raw)
    fh, fa = d["FTHome"].to_numpy(float)[idx], d["FTAway"].to_numpy(float)[idx]
    yy = year[idx]
    btts = ((fh > 0) & (fa > 0)).astype(float)
    p_raw = np.clip(mk_raw["KG Var"], 1e-6, 1 - 1e-6)
    zr = np.log(p_raw / (1 - p_raw))

    def fit(mask: np.ndarray) -> tuple[float, float]:
        def f(w: np.ndarray) -> float:
            return float(ll2(1 / (1 + np.exp(-(w[0] * zr[mask] + w[1]))), btts[mask]).mean())
        w = minimize(f, np.array([1.0, 0.0]), method="L-BFGS-B").x
        return float(w[0]), float(w[1])

    if fit_only:
        return {"btts_calibration_all_seasons": fit(np.ones(len(idx), bool))}
    cal = np.full(len(idx), np.nan)
    params = {}
    for season in range(int(yy.min()) + 1, int(yy.max()) + 1):
        te = yy == season
        if te.any() and (yy < season).sum() >= 500:  # Pinnacle goal prices start in 2019
            params[season] = fit(yy < season)
            cal[te] = calibrate_btts(p_raw[te], params[season])
    test = yy >= TEST_FROM
    # grid raked to the walk-forward calibrated BTTS: does it also help other goal markets?
    tidx = np.where(test)[0]
    raked = score_grid_from_market(px["PS"][idx][tidx], px["PS_O25"][idx][tidx], btts_calibration=None)
    raked = raise_btts(raked, px["PS"][idx][tidx], px["PS_O25"][idx][tidx], cal[tidx])
    mk_new = market_probabilities(raked)
    outcome = {
        "KG Var": btts[test], "1.5 Üst": (fh + fa >= 2)[test].astype(float),
        "2.5 Üst": (fh + fa >= 3)[test].astype(float), "3.5 Üst": (fh + fa >= 4)[test].astype(float),
        "4.5 Üst": (fh + fa >= 5)[test].astype(float), "Ev 1.5 Üst": (fh >= 2)[test].astype(float),
        "Dep 1.5 Üst": (fa >= 2)[test].astype(float),
    }
    rows = {}
    for market, o in outcome.items():
        a, b = mk_raw[market][test], mk_new[market]
        diff = ll2(b, o) - ll2(a, o)
        rows[market] = {"actual": float(o.mean()), "grid": float(a.mean()), "kapanis_motoru": float(b.mean()),
                        "ll_grid": float(ll2(a, o).mean()), "ll_kapanis_motoru": float(ll2(b, o).mean()),
                        "delta_ll": [float(diff.mean()), *boot_ci(diff)]}
    psc_ok = np.isfinite(px["PSC_O25"][idx][test])
    o25 = outcome["2.5 Üst"][psc_ok]
    rows["2.5 Üst"]["ll_pinnacle_kapanis"] = float(ll2(px["PSC_O25"][idx][test][psc_ok], o25).mean())
    rows["2.5 Üst"]["ll_bet_time_same_rows"] = float(ll2(px["PS_O25"][idx][test][psc_ok], o25).mean())
    return {"n": int(test.sum()), "rows": rows, "btts_params": {str(k): v for k, v in params.items()},
            "idx": idx[test], "markets": mk_new}


# ---------------------------------------------------------------- picks
def section_picks(d: pd.DataFrame, px: dict[str, np.ndarray], y: np.ndarray, year: np.ndarray, goals: dict) -> dict:
    """Safest pick among 1X2 and 2.5 goals offered by Bet365 (no fixed minimum price); value picks against Bet365 with CLV."""
    idx = goals["idx"]
    mk = goals["markets"]
    fh, fa = d["FTHome"].to_numpy(float)[idx], d["FTAway"].to_numpy(float)[idx]
    names = ["MS 1", "MS X", "MS 2", "2.5 Üst", "2.5 Alt"]
    prob = np.column_stack([mk[n] for n in names])
    odds = np.column_stack([d[c].to_numpy(float)[idx] for c in ("OddHome", "OddDraw", "OddAway", "Over25", "Under25")])
    won = np.column_stack([y[idx] == 0, y[idx] == 1, y[idx] == 2, fh + fa >= 3, fh + fa < 3])
    close = np.column_stack([px["PSC"][idx], px["PSC_O25"][idx], 1 - px["PSC_O25"][idx]])
    avail = np.isfinite(odds) & (odds > 1.0)
    rows_all = np.arange(len(idx))
    pick = np.where(avail, prob, -1).argmax(1)
    has = avail.any(1)
    p, o, w = prob[rows_all, pick][has], odds[rows_all, pick][has], won[rows_all, pick][has]
    safest = []
    for lo, hi in ((0.0, 0.5), (0.5, 0.6), (0.6, 0.7), (0.7, 0.8)):
        m = (p >= lo) & (p < hi)
        if m.sum() >= 50:
            ret = np.where(w[m], o[m] - 1, -1.0)
            safest.append({"band": f"{lo:.0%}-{hi:.0%}", "n": int(m.sum()), "predicted": float(p[m].mean()),
                           "hit": float(w[m].mean()), "roi_bet365": float(ret.mean())})
    value = []
    for edge in (0.02, 0.04, 0.06):
        ev = prob * odds - 1
        m = avail & (ev >= edge)
        r, c = np.where(m)
        if len(r) < 10:
            value.append({"edge": edge, "n": int(len(r))})
            continue
        ret = np.where(won[r, c], odds[r, c] - 1, -1.0)
        clv = odds[r, c] * close[r, c] - 1
        clv = clv[np.isfinite(clv)]
        value.append({"edge": edge, "n": int(len(r)), "roi": float(ret.mean()),
                      "roi_se": float(ret.std() / math.sqrt(len(r))), "clv": float(clv.mean()) if len(clv) else None})
    return {"safest": safest, "value": value, "matches": int(has.sum())}


# ---------------------------------------------------------------- old engine (optional, slow)
def _old_one(row: tuple) -> list[float]:
    from quantfoot.predictor import MatchForecastInput, predict_match
    r = predict_match(MatchForecastInput(str(row[0]), str(row[1]), sharp_1x2_odds=row[2:5], sharp_ou25_odds=row[5:7]))
    m = r["markets"]
    return [m["1x2"]["home"], m["1x2"]["draw"], m["1x2"]["away"], m["btts"]["yes"], m["over_under"]["1.5"]["over"],
            m["over_under"]["3.5"]["over"], m["over_under"]["4.5"]["over"]]


def section_old_engine(d: pd.DataFrame, goals: dict, sample: int) -> dict:
    from multiprocessing import Pool
    idx = goals["idx"]
    rng = np.random.default_rng(11)
    pick = np.sort(rng.choice(len(idx), size=min(sample, len(idx)), replace=False))
    sub = d.iloc[idx[pick]]
    rows = list(zip(sub.HomeTeam, sub.AwayTeam, sub.PSHome, sub.PSDraw, sub.PSAway, sub.PSOver25, sub.PSUnder25))
    with Pool() as pool:
        old = np.array(pool.map(_old_one, rows, chunksize=200))
    fh, fa = sub["FTHome"].to_numpy(float), sub["FTAway"].to_numpy(float)
    mk = goals["markets"]
    out = {}
    for market, col, o in (("KG Var", 3, (fh > 0) & (fa > 0)), ("1.5 Üst", 4, fh + fa >= 2),
                           ("3.5 Üst", 5, fh + fa >= 4), ("4.5 Üst", 6, fh + fa >= 5)):
        o = o.astype(float)
        a, b = old[:, col], mk[market][pick]
        diff = ll2(b, o) - ll2(a, o)
        out[market] = {"actual": float(o.mean()), "mevcut_motor": float(a.mean()), "kapanis_motoru": float(b.mean()),
                       "delta_ll": [float(diff.mean()), *boot_ci(diff)]}
    return {"n": len(pick), "rows": out}


def render(res: dict) -> str:
    one, goals, picks = res["1x2"], res["goals"], res["picks"]
    lines = [
        "# Kapanış Motoru: piyasaya karşı ölçüm",
        "",
        f"Üretildi: {res['generated']} · Test: {TEST_FROM}+ sezonları · Her sezon yalnız önceki sezonlarla fit "
        "edildi, takım durumları gün sonunda güncellendi (sızıntı yok). Düşük log-loss/RPS daha iyidir.",
        "",
        "Fiyatlar: Pinnacle (bahis anı) = football-data'nın topladığı Pinnacle fiyatı (PS*); Pinnacle kapanış = PSC*; "
        "Bet365, Nesine gibi bir yumuşak büronun yerine kullanıldı.",
        "",
        "## 1. Maç sonucu: piyasayı geçen bir şey var mı?",
        "",
        f"{one['n']:,} maç.",
        "",
        "| Tahmin | Log-loss | RPS | Brier |",
        "|---|---:|---:|---:|",
    ]
    for name, r in one["rows"].items():
        lines.append(f"| {name} | {r['log_loss']:.5f} | {r['rps']:.5f} | {r['brier']:.5f} |")
    dl = one["delta_ll_vs_ps"]
    lines += [
        "",
        "Bahis anı Pinnacle'a göre log-loss farkı (negatif = daha iyi), %95 bootstrap aralığı:",
        "",
        f"- Piyasa + model düzeltmesi: {dl['model'][0]:+.5f} [{dl['model'][1]:+.5f}, {dl['model'][2]:+.5f}]",
        f"- Kalibre piyasa (favori-sürpriz düzeltmesi): {dl['flb'][0]:+.5f} [{dl['flb'][1]:+.5f}, {dl['flb'][2]:+.5f}]",
        f"- Pinnacle kapanış (ulaşılamaz tavan): {dl['kapanis'][0]:+.5f} [{dl['kapanis'][1]:+.5f}, {dl['kapanis'][2]:+.5f}]",
        "",
        "Model düzeltmesi 10 sinyal kullanır: geçmiş kapanış fiyatlarından piyasa reytingi, pi-ratings, Elo, "
        "Bet365 ve en iyi oranın Pinnacle'dan sapması, 2,5 gol fiyatı, favori gücü. Hiçbiri bahis anı fiyatının "
        "üstüne güvenilir bilgi eklemiyor. Motor bu yüzden 1X2'yi en taze Pinnacle fiyatından olduğu gibi alır.",
        "",
        "## 2. Türetilmiş gol pazarları",
        "",
        f"{goals['n']:,} maç. 'Izgara' = Pinnacle 1X2 + 2,5 gol fiyatına oturtulmuş skor tablosu; 'Kapanış Motoru' = "
        "aynı tablo, KG olasılığı geçmiş sezonlardan öğrenilen düzeltmeyle ayarlanıp yeniden oturtulmuş hâli.",
        "",
        "| Pazar | Gerçek | Izgara | Kapanış Motoru | Δ log-loss [%95] |",
        "|---|---:|---:|---:|---:|",
    ]
    for market, r in goals["rows"].items():
        dlt = r["delta_ll"]
        lines.append(f"| {market} | {r['actual']:.3f} | {r['grid']:.3f} | {r['kapanis_motoru']:.3f} | "
                     f"{dlt[0]:+.5f} [{dlt[1]:+.5f}, {dlt[2]:+.5f}] |")
    r25 = goals["rows"]["2.5 Üst"]
    lines += ["", f"2,5 gol üstü log-loss: bahis anı Pinnacle {r25['ll_bet_time_same_rows']:.5f}, "
              f"Pinnacle kapanış {r25['ll_pinnacle_kapanis']:.5f}."]
    if "old" in res:
        old = res["old"]
        lines += ["", f"### Mevcut motorla kıyas ({old['n']:,} maçlık örneklem, aynı Pinnacle girdisi)", "",
                  "| Pazar | Gerçek | Mevcut motor | Kapanış Motoru | Δ log-loss [%95] |", "|---|---:|---:|---:|---:|"]
        for market, r in old["rows"].items():
            dlt = r["delta_ll"]
            lines.append(f"| {market} | {r['actual']:.3f} | {r['mevcut_motor']:.3f} | {r['kapanis_motoru']:.3f} | "
                         f"{dlt[0]:+.5f} [{dlt[1]:+.5f}, {dlt[2]:+.5f}] |")
    lines += ["", "## 3. Tercihler", "",
              f"{picks['matches']:,} maç; adaylar Bet365'in fiyat verdiği MS 1/X/2 ve 2,5 Alt/Üst.", "",
              "**En güvenli tercih** (en yüksek olasılıklı aday): tahmin edilen ve gerçekleşen isabet.", "",
              "| Olasılık bandı | Maç | Tahmin | Gerçek | Bet365 getirisi |", "|---|---:|---:|---:|---:|"]
    for r in picks["safest"]:
        lines.append(f"| {r['band']} | {r['n']:,} | {r['predicted']:.1%} | {r['hit']:.1%} | {r['roi_bet365']:+.1%} |")
    lines += ["", "**Değerli tercih** (olasılık × Bet365 oranı − 1 ≥ eşik): getiri ve kapanışa göre fiyat avantajı (CLV).",
              "", "| Eşik | Bahis | Getiri ± SH | CLV |", "|---:|---:|---:|---:|"]
    for r in picks["value"]:
        if "roi" in r:
            clv = "—" if r["clv"] is None else f"{r['clv']:+.1%}"
            lines.append(f"| {r['edge']:.0%} | {r['n']:,} | {r['roi']:+.1%} ± {r['roi_se']:.1%} | {clv} |")
        else:
            lines.append(f"| {r['edge']:.0%} | {r['n']} | yetersiz | — |")
    lines += [
        "",
        "## Sonuç",
        "",
        "- Ücretsiz veriyle Pinnacle fiyatını maç sonucunda geçen bir model bulunamadı; dünyadaki en iyi yayınlanmış "
        "modeller de (Dixon-Coles, pi-ratings + CatBoost, Elo, xG) kapanış fiyatının gerisinde kalıyor. En büyük "
        "kazanç fiyatın tazeliğinde: bahis anı ile kapanış arasındaki fark, herhangi bir modelin katkısından büyük.",
        "- Gerçek ve ölçülen iyileştirme türetilmiş pazarlarda: KG'deki sistematik düşük tahmin düzeltildi ve "
        "kombinasyonlar aynı tablodan tutarlı fiyatlanıyor.",
        "- En güvenli tercih isabet oranı tahminle uyumlu, ama yüksek olasılık marj yüzünden kâr demek değil. "
        "Değerli tercih sayısı az ve getiri aralığı sıfırı kapsıyor. Hiçbir tercih garanti değildir.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", default=str(ROOT / "data" / "matches.csv"))
    ap.add_argument("--fit", action="store_true", help="print the BTTS calibration fitted on all seasons and exit")
    ap.add_argument("--eski-motor", type=int, default=0, help="score predict_match on this many 2023+ matches")
    ap.add_argument("--no-write", action="store_true")
    args = ap.parse_args()

    d = load(Path(args.data))
    y = d["FTResult"].map({"H": 0, "D": 1, "A": 2}).to_numpy()
    year = d["MatchDate"].dt.year.to_numpy()
    px = {
        "PS": devig_power_batch(d[["PSHome", "PSDraw", "PSAway"]].to_numpy(float)),
        "PSC": devig_power_batch(d[["PSCHome", "PSCDraw", "PSCAway"]].to_numpy(float)),
        "B365": devig_power_batch(d[["OddHome", "OddDraw", "OddAway"]].to_numpy(float)),
        "MAX": devig_power_batch(d[["MaxHome", "MaxDraw", "MaxAway"]].to_numpy(float)),
        "PS_O25": devig_power_batch(d[["PSOver25", "PSUnder25"]].to_numpy(float))[:, 0],
        "PSC_O25": devig_power_batch(d[["PSCOver25", "PSCUnder25"]].to_numpy(float))[:, 0],
    }
    if args.fit:
        print(section_goals(d, px, year, fit_only=True))
        return
    res: dict = {"generated": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()}
    res["1x2"] = section_1x2(d, px, y, year)
    goals = section_goals(d, px, year, fit_only=False)
    res["picks"] = section_picks(d, px, y, year, goals)
    if args.eski_motor:
        res["old"] = section_old_engine(d, goals, args.eski_motor)
    res["goals"] = {k: v for k, v in goals.items() if k not in ("idx", "markets")}
    md = render(res)
    print(md)
    if not args.no_write:
        REPORT_MD.write_text(md, encoding="utf-8")
        REPORT_JSON.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
