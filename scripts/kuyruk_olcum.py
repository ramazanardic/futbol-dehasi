#!/usr/bin/env python3
"""6+ gol (5.5 Üst) kuyruğu: teşhis ve lig başına sızıntısız kuyruk çarpanı denemesi (arşiv, pazar karnesi A kurulumu).

Teşhis: tüm test maçlarında 5.5 Üst bant kalibrasyonu (Wilson %95) ve lig başına gözlenen / beklenen.
Deneme: skor tablosunda toplam ≥ 6 hücreleri lig çarpanıyla çarpılır, tablo 1X2 / 2.5 Üst / KG'ye geri oturtulur
(``yari_motoru.rake_grid``; ana pazarlar değişmez). Çarpan c = (gözlenen + a) / (beklenen + a); gözlenen ve beklenen
yalnız test sezonundan önceki maçlardan (beklenen: aynı sezonun canlı skor çarpanlı tablosu). Seçenekler:
``genel`` (tüm ligler tek çarpan), ``lig_a{a}`` (a ∈ 30, 100, 300 sözde olay, lig çarpanı genele büzülür) ve
``ic_ice`` (her sezon için önceki test sezonlarında 5.5 Üst + gol aralığı + skor log-loss'u en düşük seçenek).

    python scripts/kuyruk_olcum.py --cikti DIZIN     # DIZIN/<secenek>.npz, teshis.json; kıyas karne_kiyas.py ile
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import baglam_carpani_olcum as bc  # noqa: E402
import karne_kiyas as kk  # noqa: E402
import pazar_karnesi as pk  # noqa: E402
import yari_motoru_backtest as yb  # noqa: E402
from quantfoot.models import yari_motoru as ym  # noqa: E402

N = ym.N
_H, _A = np.indices((N, N))
KUYRUK = (_H + _A) >= 6
_P1 = (_H > _A, _H == _A, _H < _A)
_O25, _BTTS = (_H + _A) > 2.5, (_H > 0) & (_A > 0)
SECENEK = ("temel", "genel", "lig_a30", "lig_a100", "lig_a300")
BANTLAR = (0.0, 0.05, 0.10, 0.20, 1.01)


def _kuyruk(g: np.ndarray) -> np.ndarray:
    return (g * KUYRUK).sum(axis=(1, 2))


def carpanli(g: np.ndarray, c: np.ndarray) -> np.ndarray:
    """Toplam ≥ 6 hücreleri satır başına c ile çarpar, 1X2 / 2.5 Üst / KG'yi korur."""
    if np.allclose(c, 1.0):
        return g
    p1x2 = np.stack([(g * m).sum(axis=(1, 2)) for m in _P1], axis=1)
    o, b = (g * _O25).sum(axis=(1, 2)), (g * _BTTS).sum(axis=(1, 2))
    out = g * np.where(KUYRUK, c[:, None, None], 1.0)
    out /= out.sum(axis=(1, 2), keepdims=True)
    return ym.rake_grid(out, p1x2, o, b)


def wilson(k: float, n: int) -> tuple[float, float]:
    if n == 0:
        return float("nan"), float("nan")
    p, z = k / n, 1.96
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return float(c - h), float(c + h)


def bant(p: np.ndarray, y: np.ndarray) -> list[dict]:
    out = []
    for lo, hi in zip(BANTLAR[:-1], BANTLAR[1:]):
        s = (p >= lo) & (p < hi)
        if s.any():
            w = wilson(float(y[s].sum()), int(s.sum()))
            out.append({"bant": f"%{100 * lo:.0f}-{100 * min(hi, 1):.0f}", "n": int(s.sum()),
                        "tahmin": round(float(p[s].mean()), 4), "gercek": round(float(y[s].mean()), 4),
                        "wilson": [round(w[0], 4), round(w[1], 4)]})
    return out


def run(out: Path, first_test: int = 2020) -> dict:
    names, ev, groups = pk.build_markets()
    evf = ev.astype(float)
    ft = pk.full_time_only(ev)
    df = pk.load_archive()
    priced, grids = yb.priced_grids(df)
    P = {k: [] for k in SECENEK}
    Y, tests, carp = [], [], {}
    ps, pdiv = priced.season.to_numpy(), priced.Division.to_numpy().astype(str)
    alti = (priced.FTHome.to_numpy() + priced.FTAway.to_numpy()) >= 6
    for season in sorted(s for s in priced.season.unique() if s >= first_test):
        g_season, _ = pk.btts_calibrated_grids(priced, grids, season)
        prm = yb.fit_upto(df, priced, g_season, season)
        m, h = ps == season, ps < season
        te = priced[m]
        div = pdiv[m]
        gt = g_season[m]
        e_h = _kuyruk(ym.apply_score_factors(g_season[h], prm.full_score_factors))
        o_h, d_h = alti[h].astype(float), pdiv[h]
        c_gen = (o_h.sum() + 1.0) / (e_h.sum() + 1.0)
        tum = np.ones(len(te), bool)
        carp[int(season)] = {"genel": round(float(c_gen), 4)}
        for k in SECENEK:
            if k == "temel":
                c = np.ones(len(te))
            elif k == "genel":
                c = np.full(len(te), c_gen)
            else:
                a = float(k.split("_a")[1])
                c = np.full(len(te), c_gen)
                for lg in np.unique(div):
                    s = d_h == lg
                    c[div == lg] = (o_h[s].sum() + a * c_gen) / (e_h[s].sum() + a)
                if k == "lig_a100":
                    carp[int(season)]["lig_a100"] = {lg: round(float(c[div == lg][0]), 3) for lg in np.unique(div)}
            gc = carpanli(ym.apply_score_factors(gt, prm.score_factors), c)
            gm = carpanli(ym.apply_score_factors(gt, prm.full_score_factors), c)
            P[k].append(bc._predict(evf, ft, prm, div, gc, gm, lambda lg: [(tum, prm.table(lg))]))
        Y.append(pk.outcome_matrix(te, ev))
        tests.append(te)
        print(f"{season}/{season + 1 - 2000:02d}: {len(te)} maç, genel çarpan {c_gen:.4f}", flush=True)
    te = pd.concat(tests).reset_index(drop=True)
    sezon = te.season.to_numpy()
    Yc = np.concatenate(Y)
    Pc = {k: np.concatenate(v) for k, v in P.items()}
    col = {n: i for i, n in enumerate(names)}
    j = col["5.5 Üst"]

    def hedef(Pm: np.ndarray) -> np.ndarray:
        t = kk.binary_ll(Pm[:, j], Yc[:, j])
        for g in ("Gol aralığı", "MS skoru"):
            ix = [col[n] for n in groups[g]]
            t = t + kk.group_ll(Pm[:, ix], Yc[:, ix])
        return t

    T = {k: hedef(v) for k, v in Pc.items()}
    nested, secim = Pc["temel"].copy(), {}
    for z in np.unique(sezon):
        gecmis = sezon < z
        k = "temel" if not gecmis.any() else min(T, key=lambda x: T[x][gecmis].mean())
        nested[sezon == z] = Pc[k][sezon == z]
        secim[str(int(z))] = k
    Pc["ic_ice"] = nested
    gun = te.MatchDate.dt.strftime("%Y-%m-%d").to_numpy()
    mac = (gun + "|" + te.HomeTeam.astype(str).to_numpy() + "|" + te.AwayTeam.astype(str).to_numpy()).astype(str)
    out.mkdir(parents=True, exist_ok=True)
    y = Yc[:, j]
    teshis = {"mac": int(len(y)), "gercek": round(float(y.mean()), 4), "ic_ice_secim": secim, "carpanlar": carp,
              "secenekler": {}}
    for k, v in Pc.items():
        np.savez_compressed(out / f"{k}.npz", P=v, Y=Yc.astype(np.int8), gun=gun.astype(str), mac=mac,
                            names=np.array(names), gruplar=json.dumps(groups, ensure_ascii=False))
        p = v[:, j]
        d = kk.binary_ll(p, y) - kk.binary_ll(Pc["temel"][:, j], y)
        mm, se = kk.clustered_mean(d, gun)
        teshis["secenekler"][k] = {"log_loss": round(float(kk.binary_ll(p, y).mean()), 5),
                                   "brier": round(float(((p - y) ** 2).mean()), 5),
                                   "fark_temel": [mm, mm - 1.96 * se, mm + 1.96 * se], "bant": bant(p, y)}
    lig = pd.DataFrame({"lg": pd.concat(tests).Division.astype(str).to_numpy(), "p": Pc["temel"][:, j], "y": y})
    g = lig.groupby("lg").agg(n=("y", "size"), beklenen=("p", "sum"), gozlenen=("y", "sum"))
    g["z"] = (g.gozlenen - g.beklenen) / np.sqrt(g.beklenen * (1 - g.beklenen / g.n))
    teshis["lig"] = {lg: {k: round(float(v), 2) for k, v in r.items()} for lg, r in g.iterrows()}
    teshis["lig_ki_kare"] = [round(float((g.z ** 2).sum()), 1), int(len(g))]
    (out / "teshis.json").write_text(json.dumps(teshis, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in teshis.items() if k != "carpanlar"}, ensure_ascii=False, indent=1))
    return teshis


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cikti", type=Path, required=True)
    ap.add_argument("--ilk-test", type=int, default=2020)
    a = ap.parse_args(argv)
    run(a.cikti, a.ilk_test)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
