#!/usr/bin/env python3
"""Skor hücresi çarpanlarının büzülmesi ve geçmiş penceresi: arşivde sızıntısız, iç içe seçimli deneme.

Canlı motorda skor çarpanları (``yari_motoru.fit_score_factors``) tüm geçmişten, sabit öncülle (yarı pazarları 100,
maç sonu 175 sözde maç) öğrenilir. Seçenekler:

* ``oncul_x{m}``: iki öncül de m ile çarpılır (m ∈ 0,5 / 2 / 4); m = 1 canlı motor (``temel``).
* ``pencere3``: çarpanlar yalnız son üç sezondan (öncül aynı).
* ``ms_oncul_x{m}``: yalnız maç sonu pazarlarının çarpan öncülü m ile çarpılır (m ∈ 2 / 4); yarı çarpanı aynı.
* ``ic_ice``: her test sezonu için yukarıdakilerden (temel dahil), o sezondan önceki test sezonlarında toplam
  log-loss'u en düşük olan seçilir; ilk test sezonunda temel. Test sezonu seçime girmez.

Toplam log-loss ``karne_kiyas.py`` ile aynı: her maçta pazar gruplarının ve grubu olmayan tekil pazarların log-loss
toplamı. Her seçenek .npz yazar; kıyas ``karne_kiyas.py temel.npz <secenek>.npz``.

    python scripts/skor_oncul_olcum.py --cikti DIZIN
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

ONCUL = (100.0, 175.0)  # yari_motoru.fit_params varsayılanları (yarı, maç sonu)
SECENEK = {"temel": (1.0, None, False), "oncul_x0.5": (0.5, None, False), "oncul_x2": (2.0, None, False),
           "oncul_x4": (4.0, None, False), "pencere3": (1.0, 3, False), "ms_oncul_x2": (2.0, None, True),
           "ms_oncul_x4": (4.0, None, True)}


def toplam_ll(P: np.ndarray, Y: np.ndarray, names: list[str], groups: dict) -> np.ndarray:
    col = {n: i for i, n in enumerate(names)}
    grouped = {n for m in groups.values() for n in m}
    t = np.zeros(len(P))
    for n, i in col.items():
        if n not in grouped:
            t += kk.binary_ll(P[:, i], Y[:, i])
    for members in groups.values():
        ix = [col[n] for n in members]
        t += kk.group_ll(P[:, ix], Y[:, ix])
    return t


def run(out: Path, first_test: int = 2020, secenekler: list[str] | None = None) -> dict:
    secenek = {k: v for k, v in SECENEK.items() if k == "temel" or not secenekler or k in secenekler}
    names, ev, groups = pk.build_markets()
    evf = ev.astype(float)
    ft = pk.full_time_only(ev)
    df = pk.load_archive()
    priced, grids = yb.priced_grids(df)
    P = {k: [] for k in secenek}
    Y, tests = [], []
    for season in sorted(s for s in priced.season.unique() if s >= first_test):
        g_season, _ = pk.btts_calibrated_grids(priced, grids, season)
        prm = yb.fit_upto(df, priced, g_season, season)
        m = (priced.season == season).to_numpy()
        te = priced[m]
        div = te.Division.to_numpy().astype(str)
        gt = g_season[m]
        tum = np.ones(len(te), bool)
        for k, (mult, win, ms_only) in secenek.items():
            if k == "temel":
                fs, fm = prm.score_factors, prm.full_score_factors
            else:
                ps = priced.season.to_numpy()
                h = (ps < season) & ((ps >= season - win) if win else True)
                fh, fa = priced.FTHome.to_numpy()[h], priced.FTAway.to_numpy()[h]
                fs = (prm.score_factors if ms_only
                      else ym.fit_score_factors(g_season[h], fh, fa, prior=ONCUL[0] * mult))
                fm = ym.fit_score_factors(g_season[h], fh, fa, prior=ONCUL[1] * mult)
            gc, gm = ym.apply_score_factors(gt, fs), ym.apply_score_factors(gt, fm)
            P[k].append(bc._predict(evf, ft, prm, div, gc, gm, lambda lg: [(tum, prm.table(lg))]))
        Y.append(pk.outcome_matrix(te, ev))
        tests.append(te)
        print(f"{season}/{season + 1 - 2000:02d}: {len(te)} maç", flush=True)
    te = pd.concat(tests).reset_index(drop=True)
    sezon = te.season.to_numpy()
    Yc = np.concatenate(Y)
    Pc = {k: np.concatenate(v) for k, v in P.items()}
    T = {k: toplam_ll(v, Yc, names, groups) for k, v in Pc.items()}
    nested, secim = Pc["temel"].copy(), {}
    for z in np.unique(sezon):
        gecmis = sezon < z
        k = "temel" if not gecmis.any() else min(T, key=lambda kk_: T[kk_][gecmis].mean())
        nested[sezon == z] = Pc[k][sezon == z]
        secim[f"{int(z)}/{int(z) + 1 - 2000:02d}"] = k
    Pc["ic_ice"] = nested
    gun = te.MatchDate.dt.strftime("%Y-%m-%d").to_numpy()
    mac = (gun + "|" + te.HomeTeam.astype(str).to_numpy() + "|" + te.AwayTeam.astype(str).to_numpy()).astype(str)
    out.mkdir(parents=True, exist_ok=True)
    for k, v in Pc.items():
        np.savez_compressed(out / f"{k}.npz", P=v, Y=Yc.astype(np.int8), gun=gun.astype(str), mac=mac,
                            names=np.array(names), gruplar=json.dumps(groups, ensure_ascii=False))
    bilgi = {"ic_ice_secim": secim,
             "toplam_ll": {k: {f"{int(z)}": round(float(t[sezon == z].mean()), 5) for z in np.unique(sezon)}
                           for k, t in T.items()}}
    (out / "bilgi.json").write_text(json.dumps(bilgi, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(bilgi, ensure_ascii=False, indent=1))
    return bilgi


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cikti", type=Path, required=True)
    ap.add_argument("--ilk-test", type=int, default=2020)
    ap.add_argument("--secenek", nargs="*", default=None, help="yalnız bu seçenekler (temel her zaman)")
    a = ap.parse_args(argv)
    run(a.cikti, a.ilk_test, a.secenek)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
