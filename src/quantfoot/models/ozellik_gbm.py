"""Özellik tablosu üzerinde kronolojik walk-forward LightGBM (Faz 5 ablasyonu ve Faz 6 stacking tabanı).

Rastgele bölme yoktur: test dönemleri ``adim_ay`` aylık bloklardır; her blok için model yalnız bloğun
başlangıcından **önceki** maçlarla eğitilir (``egitim_kesimi_dogrula`` denetler). Erken durdurma için eğitim
kümesinin zamanca son %10'u ayrılır; test bloğu erken durdurmayı hiç görmez.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np
import pandas as pd

from quantfoot.evaluation.zaman_kapisi import egitim_kesimi_dogrula

__all__ = ["GbmAyar", "dogrulama_arg", "gbm_egit", "walk_forward_gbm"]


@dataclass(frozen=True)
class GbmAyar:
    num_leaves: int = 15
    learning_rate: float = 0.03
    n_estimators: int = 600
    min_child_samples: int = 200
    colsample_bytree: float = 0.7
    subsample: float = 0.8
    reg_lambda: float = 5.0
    erken_durdurma: int = 50
    n_jobs: int = 4


def dogrulama_arg(model, X_dog, y_dog) -> dict:
    """LightGBM ≥ 4.7 ``eval_X``/``eval_y`` ister; eski sürümler ``eval_set``."""
    import inspect

    if "eval_X" in inspect.signature(model.fit).parameters:
        return {"eval_X": (X_dog,), "eval_y": (y_dog,)}
    return {"eval_set": [(X_dog, y_dog)]}


def gbm_egit(X: pd.DataFrame, y: np.ndarray, ayar: GbmAyar = GbmAyar(), seed: int = 7):
    """Zamana göre sıralı ``X`` ile eğitir; son %10 erken durdurma doğrulaması."""
    import lightgbm as lgb

    n = len(X)
    kes = int(n * 0.9)
    k = int(np.max(y)) + 1
    model = lgb.LGBMClassifier(
        objective="multiclass" if k > 2 else "binary", num_leaves=ayar.num_leaves, learning_rate=ayar.learning_rate,
        n_estimators=ayar.n_estimators, min_child_samples=ayar.min_child_samples,
        colsample_bytree=ayar.colsample_bytree, subsample=ayar.subsample, subsample_freq=1,
        reg_lambda=ayar.reg_lambda, n_jobs=ayar.n_jobs, random_state=seed, verbose=-1)
    model.fit(X.iloc[:kes], y[:kes], **dogrulama_arg(model, X.iloc[kes:], y[kes:]),
              callbacks=[lgb.early_stopping(ayar.erken_durdurma, verbose=False)])
    return model


def walk_forward_gbm(tarih: pd.Series, X: pd.DataFrame, y: np.ndarray, *, bas: str, adim_ay: int = 6,
                     min_egitim: int = 5000, pencere_gun: int | None = None, ayar: GbmAyar = GbmAyar(),
                     maske: Sequence[bool] | None = None) -> np.ndarray:
    """Her test bloğu için önceki maçlarla eğitip olasılık üretir; tahmin edilmeyen satırlar NaN.

    ``maske`` verilirse yalnız maskeli satırlar eğitime girer (ör. hedefi bilinen maçlar); tahmin bütün test
    satırları için yapılır.
    """
    t = pd.to_datetime(tarih).reset_index(drop=True)
    X = X.reset_index(drop=True)
    y = np.asarray(y)
    egitilebilir = np.ones(len(X), bool) if maske is None else np.asarray(maske, bool)
    k = int(np.nanmax(y[egitilebilir])) + 1
    out = np.full((len(X), k), np.nan)
    sinirlar = pd.date_range(pd.Timestamp(bas), t.max() + pd.offsets.MonthBegin(1), freq=f"{adim_ay}MS")
    if len(sinirlar) < 2 or sinirlar[-1] <= t.max():
        sinirlar = sinirlar.append(pd.DatetimeIndex([t.max() + pd.Timedelta(days=1)]))
    sira = np.argsort(t.to_numpy(), kind="stable")
    for b0, b1 in zip(sinirlar[:-1], sinirlar[1:], strict=True):
        test = ((t >= b0) & (t < b1)).to_numpy()
        egit = ((t < b0).to_numpy()) & egitilebilir
        if pencere_gun is not None:
            egit &= (t >= b0 - pd.Timedelta(days=pencere_gun)).to_numpy()
        if not test.any() or egit.sum() < min_egitim:
            continue
        egitim_kesimi_dogrula(t[egit], b0, etiket="walk-forward GBM")
        idx = sira[egit[sira]]  # zamana göre sıralı eğitim satırları
        model = gbm_egit(X.iloc[idx], y[idx].astype(int), ayar)
        out[test] = model.predict_proba(X[test])
    return out
