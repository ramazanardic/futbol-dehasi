#!/usr/bin/env python3
"""Bağlama göre skor ve İY payı düzeltmesi: arşivde sızıntısız deneme (pazar karnesi A ile aynı kurulum).

Canlı motorda skor hücresi çarpanları (``yari_motoru.fit_score_factors``) ve İY gol payı (lig başına) tüm maçlar
için tektir. İki deneme:

* ``skor``: skor çarpanları maçın favori dengesine göre ayrı öğrenilir. Bağlam: Kapanış tablosundan
  P(ev) − P(dep); dilim sınırları test sezonundan önceki maçların üçte birlik dilimleri. Her dilimin çarpanı yalnız
  önceki sezonlardaki aynı dilim maçlarından (aynı öncül: yarı 100, maç sonu 175 sözde maç).
* ``iy``: İY gol payı maçın beklenen toplam golüne göre ayarlanır. Dilimler: önceki sezonların beşte birlik
  dilimleri; her dilimin payı / tüm maçların payı oranı (100 sözde golle 1'e büzülür) yalnız önceki sezonlardan.
  Ligin İY payı bu oranla çarpılır (``yari_motoru.tilt_share``).

Her deneme ``pazar_karnesi.py --tahmin-kaydet`` biçiminde .npz yazar; karşılaştırma ``karne_kiyas.py`` ile.

    python scripts/baglam_carpani_olcum.py --cikti DIZIN     # DIZIN/temel.npz, skor.npz, iy.npz
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import pazar_karnesi as pk  # noqa: E402
import yari_motoru_backtest as yb  # noqa: E402
from quantfoot.models import yari_motoru as ym  # noqa: E402

N = ym.N
_H, _A = np.indices((N, N))
IY_ONCUL_GOL = 100.0


def _edges(x: np.ndarray, k: int) -> np.ndarray:
    return np.quantile(x, np.linspace(0, 1, k + 1)[1:-1])


def _favori(g: np.ndarray) -> np.ndarray:
    return (g * (_H > _A)).sum(axis=(1, 2)) - (g * (_H < _A)).sum(axis=(1, 2))


def _toplam(g: np.ndarray) -> np.ndarray:
    return (g * (_H + _A)).sum(axis=(1, 2))


def _predict(evf, ft, prm, div, gc, gm, tables) -> np.ndarray:
    """``tables(lg)`` → [(satır maskesi, tablo)]; pazar karnesi A'daki tahminle aynı hesap."""
    pred = np.zeros((len(div), evf.shape[0]))
    for lg in np.unique(div):
        for sel, tab in tables(lg):
            i = np.where((div == lg) & sel)[0]
            if not len(i):
                continue
            cell = np.einsum("ehaxy,haxy->eha", evf, tab)
            pred[i] = np.einsum("nha,eha->ne", gc[i], cell)
            pred[np.ix_(i, ft)] = np.einsum("nha,eha->ne", gm[i], cell[ft])
    return pred


def run(out: Path, first_test: int = 2020) -> None:
    names, ev, groups = pk.build_markets()
    evf = ev.astype(float)
    ft = pk.full_time_only(ev)
    df = pk.load_archive()
    priced, grids = yb.priced_grids(df)
    P = {"temel": [], "skor": [], "iy": []}
    Y, tests, bilgi = [], [], {}
    for season in sorted(s for s in priced.season.unique() if s >= first_test):
        g_season, _ = pk.btts_calibrated_grids(priced, grids, season)
        prm = yb.fit_upto(df, priced, g_season, season)
        m = (priced.season == season).to_numpy()
        h = (priced.season < season).to_numpy()
        te = priced[m]
        div = te.Division.to_numpy().astype(str)
        gt = g_season[m]
        gc = ym.apply_score_factors(gt, prm.score_factors)
        gm = ym.apply_score_factors(gt, prm.full_score_factors)
        tum = np.ones(len(te), bool)

        def lig_tablo(lg):
            return [(tum, prm.table(lg))]

        P["temel"].append(_predict(evf, ft, prm, div, gc, gm, lig_tablo))

        # skor: favori dengesine göre çarpan
        fh, fa = priced.FTHome.to_numpy()[h], priced.FTAway.to_numpy()[h]
        gh = g_season[h]
        e = _edges(_favori(gh), 3)
        bh, bt = np.digitize(_favori(gh), e), np.digitize(_favori(gt), e)
        gc2, gm2 = gc.copy(), gm.copy()
        car = {}
        for b in range(3):
            sh, st = bh == b, bt == b
            fs = ym.fit_score_factors(gh[sh], fh[sh], fa[sh], prior=100.0)
            fm = ym.fit_score_factors(gh[sh], fh[sh], fa[sh], prior=175.0)
            gc2[st] = ym.apply_score_factors(gt[st], fs)
            gm2[st] = ym.apply_score_factors(gt[st], fm)
            car[b] = [round(float(x), 3) for x in fm]
        P["skor"].append(_predict(evf, ft, prm, div, gc2, gm2, lig_tablo))

        # iy: beklenen toplam gole göre İY payı
        hh, ha = priced.HTHome.to_numpy()[h], priced.HTAway.to_numpy()[h]
        lam_h, lam_t = _toplam(gh), _toplam(gt)
        e2 = _edges(lam_h, 5)
        bh2, bt2 = np.digitize(lam_h, e2), np.digitize(lam_t, e2)
        s_all = (hh.sum() + ha.sum()) / max(fh.sum() + fa.sum(), 1)
        oran = []
        for b in range(5):
            s = bh2 == b
            g_ = float(fh[s].sum() + fa[s].sum())
            sb = (float(hh[s].sum() + ha[s].sum()) + IY_ONCUL_GOL * s_all) / (g_ + IY_ONCUL_GOL)
            oran.append(sb / s_all)

        def iy_tablo(lg):
            base = prm.table(lg)
            sl = prm.league_shares.get(lg, prm.recent_share)
            return [(bt2 == b, ym.tilt_share(base, sl, float(np.clip(sl * oran[b], 0.05, 0.95)))) for b in range(5)]

        P["iy"].append(_predict(evf, ft, prm, div, gc, gm, iy_tablo))
        bilgi[int(season)] = {"skor_dilim_sinir": [round(float(x), 3) for x in e], "skor_carpani_ms": car,
                              "iy_dilim_sinir": [round(float(x), 3) for x in e2],
                              "iy_pay_orani": [round(float(x), 4) for x in oran]}
        Y.append(pk.outcome_matrix(te, ev))
        tests.append(te)
        print(f"{season}/{season + 1 - 2000:02d}: {len(te)} maç, iy oranı {bilgi[int(season)]['iy_pay_orani']}",
              flush=True)
    import pandas as pd

    te = pd.concat(tests).reset_index(drop=True)
    gun = te.MatchDate.dt.strftime("%Y-%m-%d").to_numpy()
    mac = (gun + "|" + te.HomeTeam.astype(str).to_numpy() + "|" + te.AwayTeam.astype(str).to_numpy()).astype(str)
    Yc = np.concatenate(Y).astype(np.int8)
    out.mkdir(parents=True, exist_ok=True)
    for k, v in P.items():
        np.savez_compressed(out / f"{k}.npz", P=np.concatenate(v), Y=Yc, gun=gun.astype(str), mac=mac,
                            names=np.array(names), gruplar=json.dumps(groups, ensure_ascii=False))
    (out / "bilgi.json").write_text(json.dumps(bilgi, ensure_ascii=False, indent=1), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cikti", type=Path, required=True)
    ap.add_argument("--ilk-test", type=int, default=2020)
    a = ap.parse_args(argv)
    run(a.cikti, a.ilk_test)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
