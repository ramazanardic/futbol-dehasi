#!/usr/bin/env python3
"""Sezon içi son-maç formu pazar olasılığına bilgi katıyor mu? (son 2 sezon, ileri-yürüyen)

    python scripts/form_etki_olcum.py

Her arşiv maçı için (``backtest_cache_bahis_aileleri.npz`` + ``data/matches.csv`` eşlemesi) iki takımın AYNI SEZONDA,
maçtan ÖNCEKİ son 6 lig maçından gol ortalamaları hesaplanır (en az 4 maç). Özellik = form beklentisi − piyasa/model
beklentisi (ör. toplam gol için (ev at+yedi + dep at+yedi)/2 − (μ_ev+μ_dep)).
Model: y ~ a + b·logit(P) [taban] ve y ~ a + b·logit(P) + c·özellik [form]; ikisi de 2024/25'te kurulur, 2025-07+'da
test edilir. Form ancak log-loss farkının %95 bootstrap GA üst ucu < 0 ise "kazandırıyor" sayılır.
Ayrıca P ≥ 0,70 diliminde form çelişkisi (özellik en kötü üçte birlik) olan maçların isabeti raporlanır.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
CACHE = ROOT / "reports" / "research" / "backtest_cache_bahis_aileleri.npz"
OUT_MD = ROOT / "reports" / "research" / "form_etki_2026-11-29.md"
OUT_JSON = ROOT / "reports" / "research" / "form_etki_2026-11-29.json"
START, SPLIT, LAST = "2024-07-01", "2025-07-01", 6

# seçim -> (özellik adı, yön: +1 = özellik büyüdükçe seçim lehine)
SECIMLER = {
    "3.5 Alt": ("toplam", -1), "2.5 Alt": ("toplam", -1), "2.5 Üst": ("toplam", +1), "1.5 Üst": ("toplam", +1),
    "3.5 Üst": ("toplam", +1), "KG Var": ("min_gol", +1), "Ev 0.5 Üst": ("ev", +1), "Ev 1.5 Üst": ("ev", +1),
    "Dep 0.5 Üst": ("dep", +1), "Dep 1.5 Üst": ("dep", +1), "MS 1": ("fark", +1), "MS 2": ("fark", -1),
    "İY 0.5 Üst": ("toplam", +1), "MS 1 & 1.5 Üst": ("fark", +1),
}


def season(d: pd.Series) -> pd.Series:
    return np.where(d.dt.month >= 7, d.dt.year, d.dt.year - 1)


def team_form(df: pd.DataFrame) -> pd.DataFrame:
    """Her maç için ev/dep takımının sezon içi son-6 attığı/yediği (maç öncesi)."""
    long = pd.concat([
        pd.DataFrame({"i": df.index, "d": df.MatchDate, "s": df.S, "t": df.Division + "|" + df.HomeTeam, "gf": df.FTHome, "ga": df.FTAway, "h": 1}),
        pd.DataFrame({"i": df.index, "d": df.MatchDate, "s": df.S, "t": df.Division + "|" + df.AwayTeam, "gf": df.FTAway, "ga": df.FTHome, "h": 0}),
    ]).sort_values(["t", "d"])
    g = long.groupby(["t", "s"])
    for c in ("gf", "ga"):
        long[c + "6"] = g[c].transform(lambda x: x.shift(1).rolling(LAST, min_periods=4).mean())
    long["n"] = g.cumcount()
    h = long[long.h == 1].set_index("i")[["gf6", "ga6"]].add_prefix("h_")
    a = long[long.h == 0].set_index("i")[["gf6", "ga6"]].add_prefix("a_")
    return df.join(h).join(a)


def logit(p):
    p = np.clip(p, 1e-4, 1 - 1e-4)
    return np.log(p / (1 - p))


def ll(p, y):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))


def main() -> None:
    from quantfoot.models.sklearn_compat import logistic_regression
    z = np.load(CACHE)
    sel = [str(s) for s in z["sel"]]
    keep = z["date"] >= "2023-07-01"
    cache = pd.DataFrame({"Division": z["div"][keep], "d": z["date"][keep], "FTHome": z["goals"][keep][:, 2],
                          "FTAway": z["goals"][keep][:, 3], "o": np.round(z["odds"][keep][:, 0], 2),
                          "mu_h": z["X"][keep][:, 0], "mu_a": z["X"][keep][:, 1], "row": np.nonzero(keep)[0]})
    m = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"],
                    usecols=["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "OddHome"])
    m = m[m.MatchDate >= "2023-07-01"].dropna(subset=["FTHome", "FTAway"]).reset_index(drop=True)
    m["S"] = season(m.MatchDate)
    m = team_form(m)
    m["d"] = m.MatchDate.dt.strftime("%Y-%m-%d")
    m["o"] = np.round(m.OddHome, 2)
    j = cache.merge(m[["Division", "d", "FTHome", "FTAway", "o", "h_gf6", "h_ga6", "a_gf6", "a_ga6"]],
                    on=["Division", "d", "FTHome", "FTAway", "o"], how="inner").drop_duplicates("row")
    j = j[(j.d >= START)].dropna(subset=["h_gf6", "a_gf6"]).reset_index(drop=True)
    mu = j.mu_h + j.mu_a
    feats = {
        "toplam": (j.h_gf6 + j.h_ga6 + j.a_gf6 + j.a_ga6) / 2 - mu,
        "ev": (j.h_gf6 + j.a_ga6) / 2 - j.mu_h,
        "dep": (j.a_gf6 + j.h_ga6) / 2 - j.mu_a,
        "min_gol": np.minimum((j.h_gf6 + j.a_ga6) / 2, (j.a_gf6 + j.h_ga6) / 2) - np.minimum(j.mu_h, j.mu_a),
        "fark": ((j.h_gf6 - j.h_ga6) - (j.a_gf6 - j.a_ga6)) / 2 - (j.mu_h - j.mu_a),
    }
    rows_idx = j.row.to_numpy()
    tr = (j.d < SPLIT).to_numpy()
    te = ~tr
    rng = np.random.default_rng(6)
    out = []
    for name, (fk, yon) in SECIMLER.items():
        k = sel.index(name) if name in sel else None
        if k is None:
            comp = {"3.5 Alt": "3.5 Üst", "2.5 Alt": "2.5 Üst"}[name]
            k2 = sel.index(comp)
            p = 1 - z["P"][rows_idx, k2].astype(float)
            y = 1 - z["Y"][rows_idx, k2].astype(float)
        else:
            p = z["P"][rows_idx, k].astype(float)
            y = z["Y"][rows_idx, k].astype(float)
        f = feats[fk].to_numpy(float)
        X0, X1 = logit(p)[:, None], np.c_[logit(p), f]
        b0 = logistic_regression(C=1e4).fit(X0[tr], y[tr])
        b1 = logistic_regression(C=1e4).fit(X1[tr], y[tr])
        d = ll(b1.predict_proba(X1[te])[:, 1], y[te]) - ll(b0.predict_proba(X0[te])[:, 1], y[te])
        bs = d[rng.integers(0, len(d), (400, len(d)))].mean(1)
        lo, hi = np.percentile(bs, [2.5, 97.5])
        # banko dilimi: P≥0,70'te forma göre üçte birlikler (test dönemi)
        band = te & (p >= 0.70)
        rec = {"secim": name, "ozellik": fk, "n_test": int(te.sum()), "katsayi_form": round(float(b1.coef_[0][1]), 4),
               "ll_fark": round(float(d.mean()), 6), "ga": [round(float(lo), 6), round(float(hi), 6)],
               "kazandiriyor": bool(hi < 0), "banko_dilimi": {}}
        if band.sum() >= 90:
            fb = f[band] * yon
            q1, q2 = np.quantile(fb, [1 / 3, 2 / 3])
            for lbl, mm in (("form aleyhte", fb <= q1), ("nötr", (fb > q1) & (fb < q2)), ("form lehte", fb >= q2)):
                rec["banko_dilimi"][lbl] = {"n": int(mm.sum()), "isabet": round(float(y[band][mm].mean()), 4),
                                            "ort_p": round(float(p[band][mm].mean()), 4)}
        out.append(rec)
    OUT_JSON.write_text(json.dumps({"n_mac": int(len(j)), "satirlar": out}, ensure_ascii=False, indent=1), encoding="utf-8")
    L = [f"# Sezon içi son-{LAST} maç formu — ileri-yürüyen etki ölçümü (2026-11-29)", "",
         f"Eşleşen maç: {len(j)} (2024-07+, iki takımın da sezon içi ≥4 maçı var). Kurulum 2024/25, test 2025-07+.", "",
         "| Seçim | Özellik | form katsayısı | log-loss farkı (test) | %95 GA | Kazandırıyor mu | P≥.70 form aleyhte: n / isabet / ort.P | nötr | form lehte |",
         "|---|---|---|---|---|---|---|---|---|"]

    def c(x):
        return "—" if not x else f"{x['n']} / %{100 * x['isabet']:.1f} / %{100 * x['ort_p']:.1f}"
    for r in out:
        b = r["banko_dilimi"]
        L.append(f"| {r['secim']} | {r['ozellik']} | {r['katsayi_form']:+.3f} | {r['ll_fark']:+.6f} | "
                 f"{r['ga'][0]:+.6f} .. {r['ga'][1]:+.6f} | {'EVET' if r['kazandiriyor'] else 'hayır'} | "
                 f"{c(b.get('form aleyhte'))} | {c(b.get('nötr'))} | {c(b.get('form lehte'))} |")
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    sys.exit(main())
