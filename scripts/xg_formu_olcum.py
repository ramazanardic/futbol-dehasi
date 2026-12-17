#!/usr/bin/env python3
"""xG formu kaydırmasının sızıntısız ileri-yürüyen ölçümü (``quantfoot.markets.xg_formu``).

Her test sezonu yalnız önceki sezonlarda öğrenilen katsayıyla ölçülür; fiyat Pinnacle bet-time (``PS*``, karnenin
fiyatı) ve kapanış (``PSC*``). Ham fiyata göre 1X2 log-loss ve RPS farkı, gün kümelenmiş bootstrap aralığıyla.

    python scripts/xg_formu_olcum.py           # ölçüm → reports/research/xg_formu.md / .json
    python scripts/xg_formu_olcum.py --fit     # canlı katsayı (tüm sezonlar, PS*)
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.markets import xg_formu as xf  # noqa: E402
from quantfoot.models.kapanis_motoru import devig_power_batch  # noqa: E402

OUT_JSON = ROOT / "reports" / "research" / "xg_formu.json"
OUT_MD = ROOT / "reports" / "research" / "xg_formu.md"
FIYAT = {"acilis": ["PSHome", "PSDraw", "PSAway"], "kapanis": ["PSCHome", "PSCDraw", "PSCAway"]}


def veri(max_gun: int) -> pd.DataFrame:
    m = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False,
                    usecols=["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTResult"] + sum(FIYAT.values(), []))
    m = m[(m.MatchDate >= "2020-07-01") & m.FTResult.isin(["H", "D", "A"])].reset_index(drop=True)
    m["fark"] = xf.form_farklari(m.Division, m.HomeTeam, m.AwayTeam, m.MatchDate, max_gun=max_gun)
    m["y"] = m.FTResult.map({"H": 0, "D": 1, "A": 2})
    d = pd.to_datetime(m.MatchDate)
    m["sezon"] = np.where(d.dt.month >= 7, d.dt.year, d.dt.year - 1)
    return m


def _rps(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    o = np.eye(3)[y]
    c = np.cumsum(p, 1)[:, :2] - np.cumsum(o, 1)[:, :2]
    return (c ** 2).sum(1) / 2


def _ci(v: np.ndarray, days: np.ndarray, reps: int = 2000) -> list[float]:
    rng = np.random.default_rng(7)
    u, inv = np.unique(days, return_inverse=True)
    s, n = np.bincount(inv, v), np.bincount(inv)
    b = [s[k].sum() / n[k].sum() for k in (rng.integers(0, len(u), len(u)) for _ in range(reps))]
    return [round(float(x), 5) for x in np.percentile(b, [2.5, 97.5])]


def ileri_yuruyen(m: pd.DataFrame, cols: list[str], ilk: int = 2022) -> dict:
    p = devig_power_batch(m[cols].to_numpy(float))
    ok = np.isfinite(p).all(1)
    m, p = m[ok].reset_index(drop=True), p[ok]
    has = np.isfinite(m.fark.to_numpy())
    D_ll, D_rps, days, per = [], [], [], {}
    for z in sorted(s for s in m.sezon.unique() if s >= ilk):
        tr, te = (m.sezon < z).to_numpy() & has, (m.sezon == z).to_numpy() & has
        if te.sum() == 0:
            continue
        k = xf.katsayi_ogren(p[tr], m.fark.to_numpy()[tr], m.y.to_numpy()[tr])
        q = xf.kaydir(p[te], m.fark.to_numpy()[te], k)
        y = m.y.to_numpy()[te]
        dll = -np.log(q[np.arange(len(y)), y]) + np.log(p[te][np.arange(len(y)), y])
        drps = _rps(q, y) - _rps(p[te], y)
        D_ll.append(dll), D_rps.append(drps), days.append(m.MatchDate.to_numpy()[te])
        per[f"{z}/{z + 1 - 2000:02d}"] = {"mac": int(te.sum()), "katsayi": round(k, 4),
                                           "logloss_fark": round(float(dll.mean()), 5),
                                           "rps_fark": round(float(drps.mean()), 5)}
    dll, drps, dd = np.concatenate(D_ll), np.concatenate(D_rps), np.concatenate(days)
    te_all = m[(m.sezon >= ilk).to_numpy() & has]
    lig = {}
    for div in sorted(te_all.Division.unique()):
        mm = (te_all.Division == div).to_numpy()
        lig[div] = {"mac": int(mm.sum()), "logloss_fark": round(float(dll[mm].mean()), 5)}
    return {"mac": int(len(dll)), "logloss_fark": round(float(dll.mean()), 5), "logloss_ci95": _ci(dll, dd),
            "rps_fark": round(float(drps.mean()), 5), "rps_ci95": _ci(drps, dd), "sezonlar": per, "ligler": lig}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--fit", action="store_true", help="canlı katsayıyı tüm sezonlardan öğren ve yaz")
    ap.add_argument("--max-gun", type=int, nargs="*", default=[xf.MAX_GUN])
    a = ap.parse_args(argv)
    if a.fit:
        m = veri(xf.MAX_GUN)
        p = devig_power_batch(m[FIYAT["acilis"]].to_numpy(float))
        ok = np.isfinite(p).all(1)
        k = xf.katsayi_ogren(p[ok], m.fark.to_numpy()[ok], m.y.to_numpy()[ok])
        print(f"KATSAYI = {k:.4f} ({int((ok & np.isfinite(m.fark.to_numpy())).sum())} maç)")
        return 0
    out = {}
    for mg in a.max_gun:
        m = veri(mg)
        out[str(mg)] = {lbl: ileri_yuruyen(m, cols) for lbl, cols in FIYAT.items()}
        for lbl in FIYAT:
            r = out[str(mg)][lbl]
            print(mg, lbl, r["mac"], r["logloss_fark"], r["logloss_ci95"], r["rps_fark"], r["rps_ci95"], flush=True)
    if a.max_gun == [xf.MAX_GUN]:
        OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
