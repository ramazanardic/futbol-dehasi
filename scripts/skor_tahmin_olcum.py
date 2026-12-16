#!/usr/bin/env python3
"""Skor tahmini ve beraberlik ölçümü: zamana göre ayrık test (2019-2022 öğren, 2023+ sına).

    python scripts/skor_tahmin_olcum.py            # ölçüm, reports/research/skor_tahmini.json
    python scripts/skor_tahmin_olcum.py --fit      # tüm veriden kapanis_motoru.IMPLIED_OVER25 katsayıları

Veri: data/matches.csv içindeki Pinnacle kapanış 1X2 ve 2.5 Alt/Üst fiyatı olan maçlar. Üç skor tablosu karşılaştırılır:

* ``fiyatli``: 1X2 + 2.5 fiyatı (günlük raporda 2.5 fiyatı olan maçlar).
* ``sabit_265``: 2.5 fiyatı yokmuş gibi, eski kural (toplam 2.65 gol).
* ``turetilen``: 2.5 fiyatı yokmuş gibi, yeni kural (2.5 Üst olasılığı MS fiyatındaki beraberlik oranından;
  katsayılar yalnız 2019-2022'den öğrenilir).

Ölçütler: maç sonu skoru log-loss, en olası skor isabeti (top1) ve ilk 3; ilk yarı skoru top1/top2; MS ve İY
beraberlik olasılığının gerçek orana uyumu; 2.5 Üst log-loss. Skor hücresi çarpanı ve İY tablosu da yalnız eğitim
döneminden kurulur (sızıntı yok).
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
from quantfoot.data.archive_quality import valid_half_score_rows  # noqa: E402
from quantfoot.models import kapanis_motoru as km  # noqa: E402
from quantfoot.models import yari_motoru as ym  # noqa: E402

N = km.GRID_GOALS
TEST_SEASON = 2023
OUT = ROOT / "reports" / "research" / "skor_tahmini.json"


def load() -> tuple[pd.DataFrame, np.ndarray, np.ndarray]:
    cols = ["Division", "MatchDate", "FTHome", "FTAway", "HTHome", "HTAway",
            "PSCHome", "PSCDraw", "PSCAway", "PSCOver25", "PSCUnder25"]
    df = pd.read_csv(ROOT / "data" / "matches.csv", usecols=cols, low_memory=False)
    df["MatchDate"] = pd.to_datetime(df.MatchDate, errors="coerce")
    df = df.dropna(subset=["MatchDate", "FTHome", "FTAway", "PSCHome", "PSCOver25"])
    df["season"] = df.MatchDate.dt.year - (df.MatchDate.dt.month < 7)
    p = km.devig_power_batch(df[["PSCHome", "PSCDraw", "PSCAway"]].to_numpy(float))
    o = km.devig_power_batch(df[["PSCOver25", "PSCUnder25"]].to_numpy(float))[:, 0]
    ok = np.isfinite(p).all(axis=1) & np.isfinite(o)
    return df[ok].reset_index(drop=True), p[ok], o[ok]


def fit_implied(p: np.ndarray, over: np.ndarray, iters: int = 50) -> np.ndarray:
    """logit P(2.5 Üst) = a + b·logit P(X) + c·|log(P1/P2)|; Newton ile en çok olabilirlik."""
    d = np.clip(p[:, 1], 1e-6, 1 - 1e-6)
    x = np.column_stack([np.ones(len(p)), np.log(d / (1 - d)), np.abs(np.log(p[:, 0] / p[:, 2]))])
    w = np.zeros(3)
    for _ in range(iters):
        q = 1 / (1 + np.exp(-x @ w))
        hess = x.T @ (x * (q * (1 - q))[:, None])
        w += np.linalg.solve(hess, x.T @ (over - q))
    return w


def grids(p: np.ndarray, over: np.ndarray | None, **kw) -> np.ndarray:
    kw.setdefault("btts_calibration", None)  # Geçmiş testte tüm sezonlardan öğrenilmiş katsayı yok.
    return np.concatenate([km.score_grid_from_market(p[i:i + 4000], None if over is None else over[i:i + 4000], **kw)
                           for i in range(0, len(p), 4000)])


def ft_metrics(g: np.ndarray, h: np.ndarray, a: np.ndarray) -> dict[str, float]:
    n = len(g)
    flat = g.reshape(n, -1)
    order = np.argsort(-flat, axis=1, kind="stable")
    y = np.minimum(h, N - 1) * N + np.minimum(a, N - 1)
    goals = np.arange(N)[:, None] + np.arange(N)[None, :]
    return {"log_loss": float(-np.log(np.maximum(flat[np.arange(n), y], 1e-12)).mean()),
            "top1": float((order[:, 0] == y).mean()), "top3": float((order[:, :3] == y[:, None]).any(1).mean()),
            "gol_tahmin": float((g * goals).sum(axis=(1, 2)).mean()), "gol_gercek": float((h + a).mean())}


def ht_metrics(g: np.ndarray, prm: ym.YariParams, div: np.ndarray, hh: np.ndarray, ha: np.ndarray) -> dict[str, float]:
    if not len(g):
        return {}
    top1 = top2 = 0
    draw_pred = 0.0
    for i in range(len(g)):
        ht = ym.joint(g[i], prm.table(div[i])).sum(axis=(0, 1))
        flat = ht[:4, :4].ravel()
        order = np.argsort(-flat, kind="stable")
        if hh[i] < 4 and ha[i] < 4:
            y = hh[i] * 4 + ha[i]
            top1 += order[0] == y
            top2 += y in order[:2]
        draw_pred += float(np.trace(ht))
    n = len(g)
    return {"iy_top1": top1 / n, "iy_top2": top2 / n, "iy_beraberlik_tahmin": draw_pred / n,
            "iy_beraberlik_gercek": float((hh == ha).mean())}


def run() -> dict:
    df, p, o = load()
    h, a = df.FTHome.to_numpy(int), df.FTAway.to_numpy(int)
    over = (h + a >= 3).astype(float)
    train = (df.season < TEST_SEASON).to_numpy()
    test = ~train
    coef = fit_implied(p[train], over[train])
    q = km.implied_over25(p, coef)

    priced = grids(p, o)
    factors = ym.fit_score_factors(priced[train], h[train], a[train])
    tables = {"fiyatli": priced, "sabit_265": grids(p, None, implied_total=False), "turetilen": grids(p, q)}
    tables = {k: ym.apply_score_factors(v, factors) for k, v in tables.items()}

    ht_valid = valid_half_score_rows(df[["FTHome", "FTAway"]], df[["HTHome", "HTAway"]]).to_numpy()
    htr = df.loc[ht_valid & train]
    prm = None
    if not htr.empty:
        prm = ym.fit_params(htr.FTHome.to_numpy(int), htr.FTAway.to_numpy(int), htr.HTHome.to_numpy(int),
                            htr.HTAway.to_numpy(int), htr.season.to_numpy(), htr.Division.to_numpy(),
                            grids=priced[train], grid_ft_home=h[train], grid_ft_away=a[train])
    ht_test = test & ht_valid
    halves = df.loc[ht_test, ["HTHome", "HTAway"]].to_numpy(int)

    out: dict = {"egitim": "2019-2022 sezonları", "test": f"{TEST_SEASON}+ sezonları", "test_mac": int(test.sum()),
                 "iy_egitim_mac": len(htr), "iy_test_mac": len(halves) if prm is not None else 0,
                 "turetilen_katsayi": [round(float(c), 4) for c in coef],
                 "gol_tablosu_kalibrasyonu": "canli_kg_katsayisi_kullanilmadi", "tablolar": {}}
    for name, g in tables.items():
        r = ft_metrics(g[test], h[test], a[test])
        if prm is not None:
            r.update(ht_metrics(g[ht_test], prm, df.Division.to_numpy()[ht_test], halves[:, 0], halves[:, 1]))
        out["tablolar"][name] = {k: round(v, 4) for k, v in r.items()}
    clip = lambda x: np.clip(x, 1e-6, 1 - 1e-6)  # noqa: E731
    ll = lambda x: float(-(over[test] * np.log(clip(x[test])) + (1 - over[test]) * np.log(1 - clip(x[test]))).mean())  # noqa: E731
    out["ust25_log_loss"] = {"fiyat": round(ll(o), 4), "turetilen": round(ll(q), 4),
                             "sabit_265": round(ll(km._mass(tables["sabit_265"], km._OVER25)), 4)}
    draw = h == a
    bins = []
    for lo, hi in ((0, .22), (.22, .25), (.25, .28), (.28, .31), (.31, 1)):
        m = test & (p[:, 1] >= lo) & (p[:, 1] < hi)
        bins.append({"aralik": f"{lo:.2f}-{hi:.2f}", "mac": int(m.sum()), "tahmin": round(float(p[m, 1].mean()), 4),
                     "gercek": round(float(draw[m].mean()), 4)})
    out["ms_beraberlik"] = {"tahmin": round(float(p[test, 1].mean()), 4), "gercek": round(float(draw[test].mean()), 4),
                            "dilimler": bins}
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--fit", action="store_true", help="tüm veriden IMPLIED_OVER25 katsayılarını yaz")
    args = ap.parse_args(argv)
    if args.fit:
        df, p, _ = load()
        coef = fit_implied(p, (df.FTHome + df.FTAway >= 3).to_numpy(float))
        print("IMPLIED_OVER25 =", tuple(round(float(c), 4) for c in coef))
        return 0
    res = run()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
