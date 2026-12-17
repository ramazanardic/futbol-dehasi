"""Gerçek xG (Understat) Dixon-Coles tahminini iyileştiriyor mu? Kronolojik walk-forward, sızıntısız.

Aynı hibrit Dixon-Coles (``quantfoot.models.xg_dixon_coles``) üç girdiyle karşılaştırılır:
  * ``gol``      : yalnız gol (xg_weight etkisiz),
  * ``sut``      : bugünkü üretim girdisi, şut + isabetli şuttan türetilen tahmini xG (football-data),
  * ``xg``       : Understat gerçek xG'si (eşleşmeyen maçta şut tahmini, o da yoksa gol).
Her lig için tahmin günü öncesindeki maçlarla haftada bir yeniden kurulur, o haftanın maçları tahmin edilir.
``xg`` için xg_weight doğrulama sezonlarında (2019/20-2020/21) seçilir, ölçüm 2021/22 ve sonrasıdır.

Ölçütler: 1X2 RPS, gol log-olabilirliği (bağımsız Poisson), 2.5 Alt/Üst log-loss; piyasa ile havuzlama:
p ∝ piyasa^(1-w)·model^w, w doğrulamada öğrenilir, ölçümde Pinnacle erken ve kapanış fiyatına karşı RPS farkı.

    python scripts/xg_etki_olcum.py            # -> reports/research/xg_etki.json
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import datetime as dt
import json
import math
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from scipy.stats import poisson

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.fixture_scope import kadin_disi  # noqa: E402

from quantfoot.data.open_matchday import estimate_shot_proxy_xg  # noqa: E402
from quantfoot.data.xg_arsiv import LEAGUES, read_xg, team_lookup  # noqa: E402
from quantfoot.models.xg_dixon_coles import HybridXGDixonColes, MatchObservation  # noqa: E402

OUT = ROOT / "reports" / "research" / "xg_etki.json"
VAL_START, TEST_START = "2019-07-01", "2021-07-01"
HISTORY_DAYS = 3 * 365
XG_WEIGHTS = (0.3, 0.45, 0.6, 0.75, 0.9)
OPEN_1X2, CLOSE_1X2 = ["PSHome", "PSDraw", "PSAway"], ["PSCHome", "PSCDraw", "PSCAway"]


def _num(x) -> int | None:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return int(v) if math.isfinite(v) else None


def observations(d: pd.DataFrame, xg: dict, variant: str) -> list[MatchObservation]:
    out = []
    for r in d.itertuples():
        day = dt.date.fromisoformat(r.MatchDate[:10])
        hx = ax = None
        if variant in ("sut", "xg"):
            hx = estimate_shot_proxy_xg(_num(r.HomeShots), _num(r.HomeTarget))
            ax = estimate_shot_proxy_xg(_num(r.AwayShots), _num(r.AwayTarget))
        if variant == "xg":
            hit = xg.get((r.Division, r.MatchDate[:10], r.HomeTeam, r.AwayTeam))
            if hit:
                hx, ax = hit
        out.append(MatchObservation(r.HomeTeam, r.AwayTeam, float(r.FTHome), float(r.FTAway), day,
                                    home_xg=hx, away_xg=ax))
    return out


def walk_forward(d: pd.DataFrame, obs: list[MatchObservation], xg_weight: float) -> np.ndarray:
    """Her maç için (λ_ev, λ_dep); yalnız değerlendirme dönemindeki maçlar dolu, diğerleri NaN."""
    lam = np.full((len(d), 2), np.nan)
    dates = pd.to_datetime(d.MatchDate).dt.date.to_numpy()
    start = dt.date.fromisoformat(VAL_START)
    idx = np.flatnonzero(dates >= start)
    if not len(idx):
        return lam
    week0 = dates[idx[0]]
    i = 0
    while i < len(idx):
        cut = dates[idx[i]]
        week_end = cut + dt.timedelta(days=7 - ((cut - week0).days % 7))
        block = [j for j in idx[i:] if dates[j] < week_end]
        train = [o for o in obs if cut - dt.timedelta(days=HISTORY_DAYS) <= o.date < cut]
        model = HybridXGDixonColes(xg_weight=xg_weight).fit(train, as_of=cut - dt.timedelta(days=1))
        seen = set(model.attack)
        for j in block:
            o = obs[j]
            lam[j] = model.expected_goals(o.home, o.away, home_promoted=o.home not in seen,
                                          away_promoted=o.away not in seen)
        i += len(block)
    return lam


def probs_1x2(lh: np.ndarray, la: np.ndarray, rho: float = -0.1, n: int = 11) -> np.ndarray:
    k = np.arange(n)
    ph, pa = poisson.pmf(k[None, :], lh[:, None]), poisson.pmf(k[None, :], la[:, None])
    j = ph[:, :, None] * pa[:, None, :]
    # Dixon-Coles düşük skor düzeltmesi
    j[:, 0, 0] *= 1 - lh * la * rho
    j[:, 0, 1] *= 1 + lh * rho
    j[:, 1, 0] *= 1 + la * rho
    j[:, 1, 1] *= 1 - rho
    j /= j.sum((1, 2), keepdims=True)
    home = np.tril(np.ones((n, n)), -1)
    p = np.stack([(j * home).sum((1, 2)), np.trace(j, axis1=1, axis2=2), (j * home.T).sum((1, 2))], 1)
    over = 1 - sum(j[:, a, b] for a in range(3) for b in range(3) if a + b <= 2)
    return p, over


def rps(p, y):
    cum = np.cumsum(p, 1)[:, :2]
    obs = np.cumsum(np.eye(3)[y], 1)[:, :2]
    return ((cum - obs) ** 2).sum(1) / 2


def fair(odds):
    q = 1.0 / odds
    return q / q.sum(1, keepdims=True)


def pool(m, p, w):
    z = (1 - w) * np.log(np.clip(m, 1e-9, 1)) + w * np.log(np.clip(p, 1e-9, 1))
    z = np.exp(z - z.max(1, keepdims=True))
    return z / z.sum(1, keepdims=True)


def _ci(v, seed=0):
    rng = np.random.default_rng(seed)
    b = v[rng.integers(0, len(v), (2000, len(v)))].mean(1)
    return [round(float(x), 5) for x in np.percentile(b, [2.5, 97.5])]


def run_league(job) -> pd.DataFrame:
    div, d, xg = job
    res = d[["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "FTResult"]
            + OPEN_1X2 + CLOSE_1X2].copy()
    res["xg_eslesti"] = [(div, r.MatchDate[:10], r.HomeTeam, r.AwayTeam) in xg for r in d.itertuples()]
    for variant, weights in (("gol", (0.0,)), ("sut", (0.6,)), ("xg", XG_WEIGHTS)):
        obs = observations(d, xg, variant)
        for w in weights:
            lam = walk_forward(d, obs, w)
            res[f"{variant}_{w}_lh"], res[f"{variant}_{w}_la"] = lam[:, 0], lam[:, 1]
    return res[res.MatchDate >= VAL_START]


def evaluate(df: pd.DataFrame, cols: list[str]) -> dict:
    y = df.FTResult.map({"H": 0, "D": 1, "A": 2}).to_numpy()
    gh, ga = df.FTHome.to_numpy(float), df.FTAway.to_numpy(float)
    over = (gh + ga > 2.5).astype(float)
    val = (df.MatchDate < TEST_START).to_numpy()
    te = ~val
    out = {"n_dogrulama": int(val.sum()), "n_olcum": int(te.sum()),
           "xg_kapsam_olcum_%": round(100 * float(df.xg_eslesti[te].mean()), 1)}
    scores, probs = {}, {}
    for c in cols:
        lh, la = df[f"{c}_lh"].to_numpy(float), df[f"{c}_la"].to_numpy(float)
        p, po = probs_1x2(lh, la)
        probs[c] = p
        scores[c] = {"rps": rps(p, y), "gol_ll": poisson.logpmf(gh, lh) + poisson.logpmf(ga, la),
                     "ou_ll": over * np.log(np.clip(po, 1e-9, 1)) + (1 - over) * np.log(np.clip(1 - po, 1e-9, 1))}
    xg_cols = [c for c in cols if c.startswith("xg_")]
    best_xg = min(xg_cols, key=lambda c: scores[c]["rps"][val].mean() - 0.1 * scores[c]["gol_ll"][val].mean())
    out["secilen_xg_agirligi"] = float(best_xg.split("_")[1])
    out["dogrulama_xg_agirliklari"] = {c: round(float(scores[c]["rps"][val].mean()), 5) for c in xg_cols}
    base = "sut_0.6"
    for c in ("gol_0.0", base, best_xg):
        s = scores[c]
        row = {"rps": round(float(s["rps"][te].mean()), 5), "gol_ll": round(float(s["gol_ll"][te].mean()), 5),
               "ou25_ll": round(float(s["ou_ll"][te].mean()), 5)}
        if c != base:
            d_rps = s["rps"][te] - scores[base]["rps"][te]
            d_gll = s["gol_ll"][te] - scores[base]["gol_ll"][te]
            d_ou = s["ou_ll"][te] - scores[base]["ou_ll"][te]
            row |= {"rps_fark_sut": round(float(d_rps.mean()), 5), "rps_ci95": _ci(d_rps),
                    "gol_ll_fark_sut": round(float(d_gll.mean()), 5), "gol_ll_ci95": _ci(d_gll),
                    "ou25_ll_fark_sut": round(float(d_ou.mean()), 5), "ou25_ll_ci95": _ci(d_ou)}
        out[c] = row
    # piyasa ile havuzlama
    for label, oc in (("erken", OPEN_1X2), ("kapanis", CLOSE_1X2)):
        o = df[oc].to_numpy(float)
        ok = np.isfinite(o).all(1) & (o > 1).all(1)
        m = np.full_like(o, np.nan)
        m[ok] = fair(o[ok])
        res = {}
        for c in (base, best_xg):
            vm, tm = val & ok, te & ok
            fit = minimize_scalar(lambda w: rps(pool(m[vm], probs[c][vm], w), y[vm]).mean(), bounds=(0, 0.6),
                                  method="bounded")
            w = float(fit.x)
            d = rps(pool(m[tm], probs[c][tm], w), y[tm]) - rps(m[tm], y[tm])
            res[c] = {"w": round(w, 3), "rps_piyasa": round(float(rps(m[tm], y[tm]).mean()), 5),
                      "rps_fark": round(float(d.mean()), 5), "ci95": _ci(d)}
        out[f"piyasa_{label}"] = res
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--ligler", nargs="*", default=list(LEAGUES.values()))
    ap.add_argument("--is", type=int, default=4, dest="workers")
    args = ap.parse_args(argv)
    xg_rows = read_xg()
    if not xg_rows:
        print("data/xg/understat_maclar.csv.gz yok: önce scripts/xg_guncelle.py --hepsi")
        return 1
    xg = team_lookup(xg_rows)
    m = kadin_disi(pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False))
    m = m[m.Division.isin(args.ligler) & (m.MatchDate >= "2015-07-01")].dropna(subset=["FTHome", "FTAway", "FTResult"])
    m = m.sort_values(["MatchDate", "MatchTime"], na_position="first", kind="stable")
    jobs = [(div, g.reset_index(drop=True), {k: v for k, v in xg.items() if k[0] == div}) for div, g in m.groupby("Division")]
    with ProcessPoolExecutor(args.workers) as ex:
        parts = list(ex.map(run_league, jobs))
    df = pd.concat(parts, ignore_index=True)
    cols = sorted({c[:-3] for c in df.columns if c.endswith("_lh")})
    result = {"ligler": {div: int((g.MatchDate >= TEST_START).sum()) for div, g in df.groupby("Division")},
              "dogrulama": [VAL_START, TEST_START], "toplam": evaluate(df, cols)}
    for div, g in df.groupby("Division"):
        if (g.MatchDate >= TEST_START).sum() > 200:
            e = evaluate(g.reset_index(drop=True), cols)
            sel = f"xg_{e['secilen_xg_agirligi']}"
            result[div] = {"n_olcum": e["n_olcum"], "xg_kapsam_olcum_%": e["xg_kapsam_olcum_%"],
                           "secilen_xg_agirligi": e["secilen_xg_agirligi"],
                           "rps_fark_sut": e[sel]["rps_fark_sut"], "gol_ll_fark_sut": e[sel]["gol_ll_fark_sut"]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
