#!/usr/bin/env python3
"""Faz 6 tablo modeli seçimi: LightGBM, XGBoost ve CatBoost aynı walk-forward düzeninde (araştırma).

Girdi: Faz 5 özellik önbelleği (``scripts/ozellik_uret.py``) ve Faz 7 taban önbelleği (``scripts/faz7_dogrulama.py``;
DC ve LightGBM walk-forward tahminleri). Üç model aynı istatistik özelliklerle (güç, form, yarı, lig katmanları),
aynı 6 aylık bloklarla ve aynı zamanca son %10 erken durdurma kuralıyla eğitilir. Ölçüm, bütün modellerin tahmin
ürettiği ortak maçlarda yapılır; ayrıca her biri DC ile stacking'e sokulur (fiyatsız maç senaryosu).

XGBoost ve CatBoost üretim bağımlılığı değildir; bu betik için ayrıca kurulur (``pip install xgboost catboost``).

    python scripts/gbm_kiyas.py        # -> reports/research/gbm_kiyas.{json,md}
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation.zaman_kapisi import egitim_kesimi_dogrula  # noqa: E402
from quantfoot.features.ozellik_katmani import katman_sutunlari  # noqa: E402
from quantfoot.models.ozellik_gbm import GbmAyar, gbm_egit  # noqa: E402
from quantfoot.models.stacking import walk_forward_stack  # noqa: E402

CACHE = ROOT / "reports" / "research" / "ozellik_cache"
OUT = ROOT / "reports" / "research"


def _xgb_egit(X: pd.DataFrame, y: np.ndarray, seed: int = 7):
    import xgboost as xgb

    kes = int(len(X) * 0.9)
    k = int(np.max(y)) + 1
    model = xgb.XGBClassifier(
        n_estimators=600, learning_rate=0.03, max_depth=4, min_child_weight=50, subsample=0.8,
        colsample_bytree=0.7, reg_lambda=5.0, tree_method="hist", n_jobs=4, random_state=seed,
        objective="multi:softprob" if k > 2 else "binary:logistic", eval_metric="mlogloss" if k > 2 else "logloss",
        early_stopping_rounds=50)
    model.fit(X.iloc[:kes], y[:kes], eval_set=[(X.iloc[kes:], y[kes:])], verbose=False)
    return model


def _cb_egit(X: pd.DataFrame, y: np.ndarray, seed: int = 7):
    from catboost import CatBoostClassifier

    kes = int(len(X) * 0.9)
    k = int(np.max(y)) + 1
    model = CatBoostClassifier(
        iterations=800, learning_rate=0.05, depth=6, l2_leaf_reg=5.0, loss_function="MultiClass" if k > 2 else "Logloss",
        random_seed=seed, thread_count=4, verbose=False, od_type="Iter", od_wait=50, allow_writing_files=False)
    model.fit(X.iloc[:kes], y[:kes], eval_set=(X.iloc[kes:], y[kes:]), use_best_model=True)
    return model


EGITICI = {"lightgbm": lambda X, y: gbm_egit(X, y, GbmAyar()), "xgboost": _xgb_egit, "catboost": _cb_egit}


def walk_forward(tarih: pd.Series, X: pd.DataFrame, y: np.ndarray, egit, *, bas: str, adim_ay: int = 6,
                 min_egitim: int = 5000) -> np.ndarray:
    t = pd.to_datetime(tarih).reset_index(drop=True)
    X = X.reset_index(drop=True)
    k = int(np.max(y)) + 1
    out = np.full((len(X), k), np.nan)
    sinirlar = pd.date_range(pd.Timestamp(bas), t.max() + pd.offsets.MonthBegin(1), freq=f"{adim_ay}MS")
    if sinirlar[-1] <= t.max():
        sinirlar = sinirlar.append(pd.DatetimeIndex([t.max() + pd.Timedelta(days=1)]))
    sira = np.argsort(t.to_numpy(), kind="stable")
    for b0, b1 in zip(sinirlar[:-1], sinirlar[1:], strict=True):
        test = ((t >= b0) & (t < b1)).to_numpy()
        egit_m = (t < b0).to_numpy()
        if not test.any() or egit_m.sum() < min_egitim:
            continue
        egitim_kesimi_dogrula(t[egit_m], b0, etiket="GBM kıyası")
        idx = sira[egit_m[sira]]
        out[test] = egit(X.iloc[idx], y[idx].astype(int)).predict_proba(X[test])
    return out


def metrik(p: np.ndarray, y: np.ndarray) -> dict[str, float]:
    n = len(y)
    pc = np.clip(p, 1e-12, 1)
    oh = np.eye(p.shape[1])[y]
    conf = p.max(1)
    hit = (p.argmax(1) == y).astype(float)
    kova = np.minimum((conf * 10).astype(int), 9)
    ece = sum(abs(hit[kova == b].mean() - conf[kova == b].mean()) * (kova == b).sum() for b in range(10)
              if (kova == b).any()) / n
    return {"n": n, "logloss": float(-np.log(pc[np.arange(n), y]).mean()),
            "brier": float(((p - oh) ** 2).sum(1).mean()), "ece": float(ece)}


def fark_t(p_a: np.ndarray, p_b: np.ndarray, y: np.ndarray) -> dict[str, float]:
    """b − a satır log-loss farkı; negatif b'nin daha iyi olduğunu gösterir."""
    n = len(y)
    d = -np.log(np.clip(p_b[np.arange(n), y], 1e-12, 1)) + np.log(np.clip(p_a[np.arange(n), y], 1e-12, 1))
    return {"fark": float(d.mean()), "t": float(d.mean() / (d.std(ddof=1) / np.sqrt(n)))}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--gbm-bas", default="2022-01-01")
    ap.add_argument("--bas", default="2023-01-01")
    args = ap.parse_args(argv)
    tablo = pd.read_pickle(CACHE / "ozellikler.pkl").sort_values("MatchDate", kind="stable").reset_index(drop=True)
    tablo["MatchDate"] = pd.to_datetime(tablo["MatchDate"])
    tb = pd.read_pickle(CACHE / "faz7_tabanlar.pkl")
    y1 = np.where(tablo.FTHome > tablo.FTAway, 0, np.where(tablo.FTHome == tablo.FTAway, 1, 2))
    y2 = ((tablo.FTHome + tablo.FTAway) > 2.5).astype(int).to_numpy()
    istat = [c for k in ("guc", "form", "yari", "lig") for c in katman_sutunlari(tablo.columns, k)]
    X = tablo[istat].astype(float)
    taban = {"lightgbm": {"1x2": tb["gbm_1x2"], "ou": tb["gbm_ou"]}}
    sure = {}
    for ad in ("xgboost", "catboost"):
        yol = CACHE / f"gbm_kiyas_{ad}.pkl"
        if yol.exists():
            taban[ad], sure[ad] = pd.read_pickle(yol)
            continue
        t0 = time.time()
        taban[ad] = {"1x2": walk_forward(tablo.MatchDate, X, y1, EGITICI[ad], bas=args.gbm_bas),
                     "ou": walk_forward(tablo.MatchDate, X, y2, EGITICI[ad], bas=args.gbm_bas)}
        sure[ad] = round(time.time() - t0)
        pd.to_pickle((taban[ad], sure[ad]), yol)
        print(f"{ad}: {sure[ad]} sn", flush=True)
    dc = {"1x2": tb["dc_1x2"], "ou": tb["dc_ou"]}
    sonuc: dict = {"sure_sn": sure, "taban": {}, "stack": {}}
    test = (tablo.MatchDate >= args.bas).to_numpy()
    for pazar, y in (("1x2", y1), ("ou", y2)):
        ortak = test & np.isfinite(dc[pazar]).all(1)
        for ad in taban:
            ortak &= np.isfinite(taban[ad][pazar]).all(1)
        sonuc["taban"][pazar] = {ad: metrik(taban[ad][pazar][ortak], y[ortak]) for ad in taban}
        sonuc["taban"][pazar]["dc"] = metrik(dc[pazar][ortak], y[ortak])
        stack = {}
        for ad in taban:
            p, _ = walk_forward_stack(tablo.MatchDate, {"dc": dc[pazar], "gbm": taban[ad][pazar]}, y, bas=args.bas,
                                      gerekli=("dc", "gbm"))
            stack[f"dc+{ad}"] = p
        p, _ = walk_forward_stack(tablo.MatchDate, {"dc": dc[pazar], **{a: taban[a][pazar] for a in taban}}, y,
                                  bas=args.bas, gerekli=("dc", "lightgbm", "xgboost", "catboost"))
        stack["dc+hepsi"] = p
        s_ortak = ortak.copy()
        for p in stack.values():
            s_ortak &= np.isfinite(p).all(1)
        sonuc["stack"][pazar] = {ad: metrik(p[s_ortak], y[s_ortak]) for ad, p in stack.items()}
        ref = stack["dc+lightgbm"][s_ortak]
        for ad, p in stack.items():
            if ad != "dc+lightgbm":
                sonuc["stack"][pazar][ad]["lightgbm_e_gore"] = fark_t(ref, p[s_ortak], y[s_ortak])
    (OUT / "gbm_kiyas.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=1), encoding="utf-8")
    L = ["# Tablo modeli kıyası: LightGBM, XGBoost, CatBoost", "",
         f"Aynı özellikler, aynı 6 aylık walk-forward blokları ({args.gbm_bas}+), aynı erken durdurma kuralı. "
         f"Ölçüm {args.bas}+ ortak maçlarda. Log-loss, Brier ve ECE'de küçük değer daha iyidir. "
         "Fark: satır log-loss farkının ortalaması; t ≤ −2 anlamlı iyileşme sayılır.", ""]
    for pazar, baslik in (("1x2", "MS 1X2"), ("ou", "2,5 Alt/Üst")):
        L += [f"## {baslik}: tek model", "", "| Model | Maç | Log-loss | Brier | ECE |", "|---|---:|---:|---:|---:|"]
        for ad, m in sonuc["taban"][pazar].items():
            L.append(f"| {ad} | {m['n']} | {m['logloss']:.5f} | {m['brier']:.5f} | {m['ece']:.4f} |")
        L += ["", f"## {baslik}: DC ile stacking (fiyatsız maç motoru)", "",
              "| Birleşim | Maç | Log-loss | Brier | ECE | dc+lightgbm'e göre fark (t) |", "|---|---:|---:|---:|---:|---|"]
        for ad, m in sonuc["stack"][pazar].items():
            f = m.get("lightgbm_e_gore")
            L.append(f"| {ad} | {m['n']} | {m['logloss']:.5f} | {m['brier']:.5f} | {m['ece']:.4f} | "
                     + (f"{f['fark']:+.5f} ({f['t']:.2f})" if f else "referans") + " |")
        L.append("")
    L.append(f"Süre (walk-forward, iki pazar): {sure}.")
    (OUT / "gbm_kiyas.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
