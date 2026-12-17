"""Fiyatsız maç skor tablosu: üretim İlk Motor'unu ay ay yeniden oynat, düzeltmeyi ileri yürüyerek ölç ve öğren.

Yeniden oynatma: her lig ve ay için ``forecast_from_league_data`` (fiyatsız, Elo'suz, Kapanış kapalı) yalnız aynı
sezonun o aydan önceki maçlarıyla eğitilir; üretimdeki gibi sezon içi gözlem kullanılır. Her maçın son skor tablosu
düzeltilmeden alınır (``fiyatsiz_tablo.ETKIN = False``).

Ölçüm: her test sezonu için parametreler yalnız önceki sezonların tablolarından öğrenilir; yarı pazarları için Yarı
Motoru parametreleri de yalnız önceki sezonlardan kurulur. Kadın futbolu arşivden çıkarılır.

    python scripts/fiyatsiz_tablo_kalibre.py                  # ölçüm -> reports/research/fiyatsiz_tablo.{json,md}
    python scripts/fiyatsiz_tablo_kalibre.py --fit            # ayrıca tüm sezonlarla data/calibration/fiyatsiz_tablo.json
    python scripts/fiyatsiz_tablo_kalibre.py --onbellek F.pkl # yeniden oynatmayı dosyada sakla / oradan oku
"""

from __future__ import annotations

import argparse
import json
import logging
from multiprocessing import Pool
from pathlib import Path
import pickle
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import yari_motoru_backtest as bt  # noqa: E402
from quantfoot import predictor as P  # noqa: E402
from quantfoot.data.fixture_scope import is_women_match  # noqa: E402
from quantfoot.models import fiyatsiz_tablo as ft  # noqa: E402
from quantfoot.models import yari_motoru as ym  # noqa: E402

N = ym.N
ILK_SEZON = 2020
_CAP: list[np.ndarray] = []


def _capture(mat, league=""):
    _CAP.append(ym.fit_to_engine_grid(mat))
    return None  # yarı pazarları burada gerekmez


def _league_job(arg: tuple[str, pd.DataFrame]) -> dict[int, np.ndarray]:
    from quantfoot.data.open_matchday import OpenMatchdayFixture, forecast_from_league_data
    from quantfoot.models.xg_dixon_coles import MatchObservation

    logging.disable(logging.WARNING)
    ft.ETKIN = False
    P._half_markets_from_grid = _capture
    div, d = arg
    out: dict[int, np.ndarray] = {}
    for s, sd in d.groupby("season"):
        if s < ILK_SEZON:
            continue
        months = pd.date_range(sd.MatchDate.min().to_period("M").to_timestamp(),
                               sd.MatchDate.max() + pd.offsets.MonthBegin(1), freq="MS")
        for b0, b1 in zip(months[:-1], months[1:]):
            tr, te = sd[sd.MatchDate < b0], sd[(sd.MatchDate >= b0) & (sd.MatchDate < b1)]
            if len(tr) < 30 or te.empty:
                continue
            obs = [MatchObservation(r.HomeTeam, r.AwayTeam, r.FTHome, r.FTAway, r.MatchDate.date())
                   for r in tr.itertuples()]
            known = {o.home for o in obs} | {o.away for o in obs}
            te = te[te.HomeTeam.isin(known) & te.AwayTeam.isin(known)]
            for i in range(0, len(te), 40):
                ch = te.iloc[i:i + 40]
                fx = [OpenMatchdayFixture(None, str(r.MatchDate.date()), "15:00", r.HomeTeam, r.AwayTeam)
                      for r in ch.itertuples()]
                _CAP.clear()
                try:
                    res = forecast_from_league_data(div, div, f"{s % 100:02d}{(s + 1) % 100:02d}", obs, {}, {}, fx,
                                                    limit=40, use_kapanis=False)
                except (ValueError, ZeroDivisionError, np.linalg.LinAlgError):
                    continue
                fs = res["fixtures"]
                if len(_CAP) != len(fs):
                    continue
                key = {(r.HomeTeam, r.AwayTeam, str(r.MatchDate.date())): idx for idx, r in zip(ch.index, ch.itertuples())}
                for f, g in zip(fs, _CAP):
                    k = (f["home_team"], f["away_team"], f["date"])
                    if k in key:
                        out[int(key[k])] = g
    return out


def replay(df: pd.DataFrame, workers: int = 4) -> dict[int, np.ndarray]:
    jobs = [(div, g.sort_values("MatchDate")) for div, g in df.groupby("Division")]
    jobs.sort(key=lambda x: -len(x[1]))
    with Pool(workers) as p:
        parts = p.map(_league_job, jobs, chunksize=1)
    out: dict[int, np.ndarray] = {}
    for x in parts:
        out.update(x)
    return out


# ---------------------------------------------------------------- pazarlar
_H1, _A1, _H2, _A2, _V = ym._H1, ym._A1, ym._H2, ym._A2, ym._VALID
_EV = {f"iyms{k}": ym._HTFT == k for k in range(9)}
for _x in range(3):
    for _y in range(3):
        _EV[f"iy{_x}{_y}"] = (_H1 == _x) & (_A1 == _y)
        _EV[f"y2{_x}{_y}"] = (_H2 == _x) & (_A2 == _y)
_EV.update({"iy_d": ~((_H1 <= 2) & (_A1 <= 2)), "y2_d": ~((_H2 <= 2) & (_A2 <= 2)),
            "iy1": _H1 > _A1, "iyx": _H1 == _A1, "iy2": _H1 < _A1, "y21": _H2 > _A2, "y2x": _H2 == _A2,
            "y22": _H2 < _A2, "iy05": (_H1 + _A1) >= 1, "iy15": (_H1 + _A1) >= 2, "y215": (_H2 + _A2) >= 2,
            "ikikg": (_H1 > 0) & (_A1 > 0) & (_H2 > 0) & (_A2 > 0)})
_EVN = list(_EV)
_EVA = np.stack([_EV[k] & _V for k in _EVN])
_hi, _ai = np.indices((N, N))
PAZARLAR = {"iyms": "İY/MS", "iy_skor": "İY skoru", "2y_skor": "2. yarı skoru", "ms_skor": "Maç skoru",
            "iy_1x2": "İY 1X2", "2y_1x2": "2Y 1X2", "ust1.5": "1,5 Üst", "ust2.5": "2,5 Üst", "ust3.5": "3,5 Üst",
            "ust4.5": "4,5 Üst", "ust5.5": "5,5 Üst", "kg": "KG Var", "ev15": "Ev 1,5 Üst", "dep15": "Dep 1,5 Üst",
            "iy05": "İY 0,5 Üst", "iy15": "İY 1,5 Üst", "2y15": "2Y 1,5 Üst", "ikikg": "İki yarıda KG"}


def outcomes(t: pd.DataFrame) -> dict[str, np.ndarray]:
    fh, fa, hh, ha = (t[c].to_numpy() for c in ("FTHome", "FTAway", "HTHome", "HTAway"))
    h2, a2 = fh - hh, fa - ha

    def cls3(x, y):
        return np.where((x <= 2) & (y <= 2), x * 3 + y, 9)

    y = {"iyms": (1 - np.sign(hh - ha)) * 3 + (1 - np.sign(fh - fa)), "iy_skor": cls3(hh, ha), "2y_skor": cls3(h2, a2),
         "ms_skor": ym._CELL_GROUP[np.clip(fh, 0, N - 1), np.clip(fa, 0, N - 1)],
         "iy_1x2": 1 - np.sign(hh - ha), "2y_1x2": 1 - np.sign(h2 - a2)}
    for line in (1.5, 2.5, 3.5, 4.5, 5.5):
        y[f"ust{line}"] = ((fh + fa) > line).astype(int)
    y.update({"kg": ((fh > 0) & (fa > 0)).astype(int), "ev15": (fh >= 2).astype(int), "dep15": (fa >= 2).astype(int),
              "iy05": ((hh + ha) >= 1).astype(int), "iy15": ((hh + ha) >= 2).astype(int),
              "2y15": ((h2 + a2) >= 2).astype(int), "ikikg": ((hh > 0) & (ha > 0) & (h2 > 0) & (a2 > 0)).astype(int)})
    return y


def probabilities(g: np.ndarray, t: pd.DataFrame, yari: dict[int, ym.YariParams]) -> dict[str, np.ndarray]:
    hp = np.zeros((len(g), len(_EVN)))
    seasons, divs = t.season.to_numpy(), t.Division.to_numpy().astype(str)
    for s in np.unique(seasons):
        prm = yari[int(s)]
        for lg in np.unique(divs[seasons == s]):
            idx = np.where((seasons == s) & (divs == lg))[0]
            tab = prm.table(lg if lg in prm.league_shares else None)
            hp[idx] = np.einsum("nha,eha->ne", g[idx], np.einsum("ehaxy,haxy->eha", _EVA, tab))
    c = {k: hp[:, i] for i, k in enumerate(_EVN)}
    tot = _hi + _ai
    p = {"iyms": hp[:, :9],
         "iy_skor": np.column_stack([c[f"iy{x}{y}"] for x in range(3) for y in range(3)] + [c["iy_d"]]),
         "2y_skor": np.column_stack([c[f"y2{x}{y}"] for x in range(3) for y in range(3)] + [c["y2_d"]]),
         "ms_skor": np.stack([g[:, ym._CELL_GROUP == k].sum(1) for k in range(ym.N_CELL_GROUPS)], 1),
         "iy_1x2": np.column_stack([c["iy1"], c["iyx"], c["iy2"]]),
         "2y_1x2": np.column_stack([c["y21"], c["y2x"], c["y22"]])}
    for line in (1.5, 2.5, 3.5, 4.5, 5.5):
        p[f"ust{line}"] = g[:, tot > line].sum(1)
    p.update({"kg": g[:, (_hi > 0) & (_ai > 0)].sum(1), "ev15": g[:, _hi >= 2].sum(1), "dep15": g[:, _ai >= 2].sum(1),
              "iy05": c["iy05"], "iy15": c["iy15"], "2y15": c["y215"], "ikikg": c["ikikg"]})
    return p


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fit", action="store_true", help="tüm sezonlarla data/calibration/fiyatsiz_tablo.json yaz")
    ap.add_argument("--onbellek", type=Path, help="yeniden oynatma önbelleği (pickle)")
    ap.add_argument("--isci", type=int, default=4)
    args = ap.parse_args(argv)

    df = bt.load()
    women = np.array([is_women_match(d, h, a) for d, h, a in zip(df.Division, df.HomeTeam, df.AwayTeam)])
    df = df[~women]
    if args.onbellek and args.onbellek.exists():
        grids = pickle.loads(args.onbellek.read_bytes())
    else:
        grids = replay(df[df.season >= ILK_SEZON], args.isci)
        if args.onbellek:
            args.onbellek.write_bytes(pickle.dumps(grids))
    idx = [i for i in sorted(grids) if i in df.index]
    t = df.loc[idx].reset_index(drop=True)
    g0 = np.stack([grids[i] for i in idx])
    seasons = t.season.to_numpy()
    fh, fa = t.FTHome.to_numpy(), t.FTAway.to_numpy()
    print(f"yeniden oynatılan maç: {len(t)}", flush=True)

    test = seasons > seasons.min()
    g1 = g0.copy()
    params_by_season = {}
    for s in np.unique(seasons[test]):
        tr, te = seasons < s, seasons == s
        prm = ft.fit(g0[tr], fh[tr], fa[tr])
        params_by_season[int(s)] = prm.to_json()
        g1[te] = ft.correct_batch(g0[te], prm)

    priced, pgrids = bt.priced_grids(df)
    yari = {int(s): bt.fit_upto(df, priced, pgrids, int(s)) for s in np.unique(seasons[test])}
    tt = t[test].reset_index(drop=True)
    y = outcomes(tt)
    p0, p1 = probabilities(g0[test], tt, yari), probabilities(g1[test], tt, yari)
    rows = []
    for key, name in PAZARLAR.items():
        l0, l1 = bt.losses(p0[key], y[key]), bt.losses(p1[key], y[key])
        m, lo, hi = bt.bootstrap_diff(l1, l0)
        row = {"pazar": name, "anahtar": key, "once": round(float(l0.mean()), 5), "sonra": round(float(l1.mean()), 5),
               "fark": round(m, 5), "ci95": [round(lo, 5), round(hi, 5)]}
        if p0[key].ndim == 1:
            row["sapma_puan_once"] = round(100 * float(p0[key].mean() - y[key].mean()), 2)
            row["sapma_puan_sonra"] = round(100 * float(p1[key].mean() - y[key].mean()), 2)
        rows.append(row)
        print(row, flush=True)
    worse = [r["pazar"] for r in rows if r["ci95"][0] > 0]
    out = {"maç": int(test.sum()), "sezonlar": sorted(int(s) for s in np.unique(seasons[test])), "pazarlar": rows,
           "kotulesen": worse, "sezon_parametreleri": params_by_season}
    rep = ROOT / "reports" / "research"
    (rep / "fiyatsiz_tablo.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    lines = ["# Fiyatsız maç skor tablosu: ileri yürüyen ölçüm", "",
             f"Üretim İlk Motor'u (fiyatsız, Elo'suz) ay ay yeniden oynatıldı; {int(test.sum())} test maçı, sezonlar "
             f"{out['sezonlar'][0]}/{out['sezonlar'][0] + 1}–{out['sezonlar'][-1]}/{out['sezonlar'][-1] + 1}. Her sezonun "
             "düzeltmesi yalnız önceki sezonlardan öğrenildi. Log-loss, düşük iyi; fark sonra − önce, %95 bootstrap.", "",
             "| Pazar | Önce | Sonra | Fark | %95 aralık | Sapma önce → sonra (puan) |", "|---|---:|---:|---:|---|---|"]
    for r in rows:
        sp = (f"{r['sapma_puan_once']:+.2f} → {r['sapma_puan_sonra']:+.2f}" if "sapma_puan_once" in r else "")
        lines.append(f"| {r['pazar']} | {r['once']:.5f} | {r['sonra']:.5f} | {r['fark']:+.5f} | "
                     f"[{r['ci95'][0]:+.5f}, {r['ci95'][1]:+.5f}] | {sp} |")
    lines += ["", "Kötüleşen pazar: " + (", ".join(worse) if worse else "yok") + ".", "",
              "Maç sonu 1X2 düzeltmeden etkilenmez (tablo 1X2'ye geri oturtulur).", ""]
    (rep / "fiyatsiz_tablo.md").write_text("\n".join(lines), encoding="utf-8")
    if args.fit:
        prm = ft.fit(g0, fh, fa)
        body = {"aciklama": "Fiyatsız maç İlk Motor tablosu düzeltmesi; scripts/fiyatsiz_tablo_kalibre.py --fit",
                "mac": int(len(t)), "sezonlar": [int(seasons.min()), int(seasons.max())], **prm.to_json()}
        ft.PARAMS_PATH.write_text(json.dumps(body, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"yazıldı: {ft.PARAMS_PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
