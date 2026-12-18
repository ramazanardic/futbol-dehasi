#!/usr/bin/env python3
"""Yarı Motoru tablosunun büzülme ayarları: arşivde sızıntısız, iç içe seçimli deneme.

İY | MS koşullu tablosu (``yari_motoru.fit_params``) üç sabit büzülmeyle kurulur: ``kappa`` (sayımlar → binom öncel,
20 sözde maç), ``htft_prior`` (İY/MS çarpanı, 50) ve ``league_prior_goals`` (lig İY payı → genel pay, 3200 gol).
Seçenekler bunlardan birini 0,5 / 2 / 4 ile çarpar; skor çarpanları canlı motordaki gibi kalır. ``ic_ice``: her test
sezonu için o sezondan önceki test sezonlarında toplam log-loss'u en düşük seçenek (ilk sezonda temel).

    python scripts/yari_oncul_olcum.py --cikti DIZIN     # DIZIN/<secenek>.npz; kıyas karne_kiyas.py ile
"""

from __future__ import annotations

import argparse
import dataclasses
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
import pazar_karnesi as pk  # noqa: E402
import skor_oncul_olcum as so  # noqa: E402
import yari_motoru_backtest as yb  # noqa: E402
from quantfoot.models import yari_motoru as ym  # noqa: E402

TEMEL = {"kappa": 20.0, "htft_prior": 50.0, "league_prior_goals": 3200.0}  # fit_params varsayılanları
SECENEK = {"temel": {}} | {f"{k}_x{m:g}": {k: v * m} for k, v in TEMEL.items() for m in (0.5, 2.0, 4.0)}


def run(out: Path, first_test: int = 2020) -> dict:
    names, ev, groups = pk.build_markets()
    evf = ev.astype(float)
    ft = pk.full_time_only(ev)
    df = pk.load_archive()
    priced, grids = yb.priced_grids(df)
    P = {k: [] for k in SECENEK}
    Y, tests = [], []
    for season in sorted(s for s in priced.season.unique() if s >= first_test):
        g_season, _ = pk.btts_calibrated_grids(priced, grids, season)
        prm = yb.fit_upto(df, priced, g_season, season)
        m = (priced.season == season).to_numpy()
        te = priced[m]
        div = te.Division.to_numpy().astype(str)
        gc = ym.apply_score_factors(g_season[m], prm.score_factors)
        gm = ym.apply_score_factors(g_season[m], prm.full_score_factors)
        tum = np.ones(len(te), bool)
        h = df[df.season < season]
        for k, kw in SECENEK.items():
            pr = prm
            if kw:
                t = ym.fit_params(h.FTHome.values, h.FTAway.values, h.HTHome.values, h.HTAway.values,
                                  h.season.values, h.Division.values, **kw)
                pr = dataclasses.replace(t, score_factors=prm.score_factors, ms_score_factors=prm.ms_score_factors)
            P[k].append(bc._predict(evf, ft, pr, div, gc, gm, lambda lg, pr=pr: [(tum, pr.table(lg))]))
        Y.append(pk.outcome_matrix(te, ev))
        tests.append(te)
        print(f"{season}/{season + 1 - 2000:02d}: {len(te)} maç", flush=True)
    te = pd.concat(tests).reset_index(drop=True)
    sezon = te.season.to_numpy()
    Yc = np.concatenate(Y)
    Pc = {k: np.concatenate(v) for k, v in P.items()}
    T = {k: so.toplam_ll(v, Yc, names, groups) for k, v in Pc.items()}
    nested, secim = Pc["temel"].copy(), {}
    for z in np.unique(sezon):
        gecmis = sezon < z
        k = "temel" if not gecmis.any() else min(T, key=lambda x: T[x][gecmis].mean())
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
    a = ap.parse_args(argv)
    run(a.cikti, a.ilk_test)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
