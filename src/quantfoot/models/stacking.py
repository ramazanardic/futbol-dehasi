"""Stacking meta-öğrenici ve kalibrasyon (Faz 6, Katman 3).

Taban modeller (Dixon-Coles, özellik LightGBM'i, marjsız piyasa) walk-forward ile örneklem dışı olasılık üretir.
Meta-öğrenici bu olasılıkların logaritmaları üzerinde L2 cezalı çok sınıflı lojistik regresyondur. Bu, Dirichlet
kalibrasyonunun (Kull ve ark. 2019) çok girdili hâlidir: tek adımda hem ağırlıklandırır hem kalibre eder.

Zaman kuralı: test bloğunun meta modeli yalnız bloğun başından önceki örneklem dışı tahminlerle eğitilir. Bir
satırda taban eksikse (ör. fiyat yok, yeni çıkan takım), mevcut tabanların en geniş alt kümesiyle eğitilmiş meta
model kullanılır; hiçbiri yoksa tahmin NaN kalır (uydurulmaz).
"""

from __future__ import annotations

import inspect
from itertools import combinations
from typing import Mapping, Sequence

import numpy as np
import pandas as pd

from quantfoot.evaluation.zaman_kapisi import egitim_kesimi_dogrula

__all__ = ["StackMeta", "walk_forward_stack"]

EPS = 1e-6


def _girdi(tabanlar: Sequence[np.ndarray]) -> np.ndarray:
    return np.column_stack([np.log(np.clip(p, EPS, 1.0)) for p in tabanlar])


class StackMeta:
    """Log-olasılık girdili çok sınıflı lojistik meta model."""

    def __init__(self, C: float = 1.0) -> None:
        self.C = C
        self._m = None

    def fit(self, tabanlar: Sequence[np.ndarray], y: np.ndarray) -> "StackMeta":
        from sklearn.linear_model import LogisticRegression

        if "alpha" in inspect.signature(LogisticRegression).parameters:  # scikit-learn ≥ 1.10
            self._m = LogisticRegression(alpha=1.0 / self.C, max_iter=2000)
        else:
            self._m = LogisticRegression(C=self.C, max_iter=2000)
        self._m.fit(_girdi(tabanlar), np.asarray(y, int))
        return self

    def predict_proba(self, tabanlar: Sequence[np.ndarray]) -> np.ndarray:
        if self._m is None:
            raise RuntimeError("önce fit")
        return self._m.predict_proba(_girdi(tabanlar))

    @property
    def katsayilar(self) -> np.ndarray:
        return np.asarray(self._m.coef_)


def walk_forward_stack(tarih: pd.Series, tabanlar: Mapping[str, np.ndarray], y: np.ndarray, *, bas: str,
                       adim_ay: int = 3, min_egitim: int = 3000, C: float = 1.0,
                       gerekli: Sequence[str] = ()) -> tuple[np.ndarray, list[str | None]]:
    """Blok blok meta model; dönüş (olasılıklar, satır başına kullanılan taban kümesi adı).

    ``gerekli`` içindeki tabanlar her alt kümede bulunur (ör. istatistik tabanı olmadan tahmin yapılmasın).
    """
    t = pd.to_datetime(tarih).reset_index(drop=True)
    y = np.asarray(y)
    adlar = list(tabanlar)
    var = {a: np.isfinite(np.asarray(tabanlar[a])).all(1) for a in adlar}
    k = int(np.nanmax(y)) + 1
    out = np.full((len(t), k), np.nan)
    kume_adi: list[str | None] = [None] * len(t)
    altkumeler = [c for r in range(len(adlar), 0, -1) for c in combinations(adlar, r) if set(gerekli) <= set(c)]
    sinirlar = pd.date_range(pd.Timestamp(bas), t.max() + pd.offsets.MonthBegin(1), freq=f"{adim_ay}MS")
    for b0, b1 in zip(sinirlar[:-1], sinirlar[1:], strict=True):
        test = ((t >= b0) & (t < b1)).to_numpy()
        once = (t < b0).to_numpy()
        kalan = test.copy()
        for alt in altkumeler:
            if not kalan.any():
                break
            mevcut = np.logical_and.reduce([var[a] for a in alt])
            egit = once & mevcut
            hedef = kalan & mevcut
            if not hedef.any() or egit.sum() < min_egitim:
                continue
            egitim_kesimi_dogrula(t[egit], b0, etiket="stacking meta")
            meta = StackMeta(C).fit([np.asarray(tabanlar[a])[egit] for a in alt], y[egit])
            out[hedef] = meta.predict_proba([np.asarray(tabanlar[a])[hedef] for a in alt])
            ad = "+".join(alt)
            for i in np.flatnonzero(hedef):
                kume_adi[i] = ad
            kalan &= ~hedef
    return out, kume_adi
