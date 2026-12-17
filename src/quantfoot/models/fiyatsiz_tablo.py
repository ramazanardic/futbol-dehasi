"""Fiyatsız maçta İlk Motor skor tablosunun geçmişten öğrenilmiş düzeltmesi.

Keskin fiyatı olmayan maçta İlk Motor'un maç sonu tablosu takım gücü modellerinden gelir ve iki yönde
şaşar: 2,5 Üst ve KG olasılığı gerçekleşenden uzak durur (eğim ve seviye), gol kuyrukları da fazla dardır.
Düzeltme üç adımdır ve maç sonu 1X2'yi değiştirmez:

1. 2,5 Üst ve KG Var olasılığı logit ölçeğinde ``a + b · logit(p)`` ile yeniden kalibre edilir.
2. Tablo, 1X2 aynı kalmak üzere bu iki hedefe en küçük (KL) değişiklikle oturtulur (``rake_grid``).
3. Yarı Motoru'nun skor hücresi çarpanları (26 hücre) uygulanır; çarpanlar fiyatsız tablolardan öğrenilir
   ve 1X2 / 2,5 / KG yine korunur.

Parametreler ``scripts/fiyatsiz_tablo_kalibre.py`` ile üretim İlk Motor'u ay ay yeniden oynatılarak, yalnız
geçmiş maçlardan öğrenilir (``data/calibration/fiyatsiz_tablo.json``). Dosya yoksa düzeltme yapılmaz.
Ölçüm: ``reports/research/fiyatsiz_tablo.md``.
"""

from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any, Mapping, Sequence

import numpy as np

from quantfoot.models import yari_motoru as ym

ROOT = Path(__file__).resolve().parents[3]
PARAMS_PATH = ROOT / "data" / "calibration" / "fiyatsiz_tablo.json"

# Yeniden oynatma (kalibrasyonun kendisi) düzeltilmemiş tabloyu görmeli; betik bunu kapatır.
ETKIN = True

_H, _A = np.indices((ym.N, ym.N))
_O25 = (_H + _A) >= 3
_BTTS = (_H > 0) & (_A > 0)
_PARTS = (_H > _A, _H == _A, _H < _A)


@dataclass(frozen=True)
class FiyatsizParams:
    ust25: tuple[float, float]  # (a, b): logit(p') = a + b · logit(p)
    kg: tuple[float, float]
    skor_carpani: np.ndarray | None  # (ym.N_CELL_GROUPS,)

    def to_json(self) -> dict[str, Any]:
        return {"ust25_logit": [round(float(x), 6) for x in self.ust25],
                "kg_logit": [round(float(x), 6) for x in self.kg],
                "skor_carpani": None if self.skor_carpani is None else [round(float(x), 5) for x in self.skor_carpani]}

    @classmethod
    def from_json(cls, d: Mapping[str, Any]) -> "FiyatsizParams":
        sf = d.get("skor_carpani")
        return cls(tuple(map(float, d["ust25_logit"])), tuple(map(float, d["kg_logit"])),  # type: ignore[arg-type]
                   None if sf is None else np.asarray(sf, float))


def _logit(p: np.ndarray) -> np.ndarray:
    p = np.clip(np.asarray(p, float), 1e-6, 1 - 1e-6)
    return np.log(p / (1 - p))


def _sigmoid(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-z))


def fit_logit(p: np.ndarray, y: np.ndarray, iterations: int = 30) -> tuple[float, float]:
    """``y ~ sigmoid(a + b · logit(p))`` en çok olabilirlik (Newton)."""
    x, y = _logit(p), np.asarray(y, float)
    a, b = 0.0, 1.0
    for _ in range(iterations):
        q = _sigmoid(a + b * x)
        w = q * (1 - q) + 1e-12
        g = np.array([(y - q).sum(), ((y - q) * x).sum()])
        h = np.array([[w.sum(), (w * x).sum()], [(w * x).sum(), (w * x * x).sum()]])
        step = np.linalg.solve(h, g)
        a, b = a + step[0], b + step[1]
        if np.abs(step).max() < 1e-10:
            break
    return float(a), float(b)


def _mass(g: np.ndarray, mask: np.ndarray) -> np.ndarray:
    return (g * mask).sum(axis=(-2, -1))


def recalibrate(grids: np.ndarray, ust25: Sequence[float], kg: Sequence[float]) -> np.ndarray:
    """Adım 1-2: 2,5 Üst ve KG yeniden kalibre, tablo 1X2 korunarak bu hedeflere oturtulur. (n, N, N)."""
    g = np.asarray(grids, float)
    p1x2 = np.stack([_mass(g, m) for m in _PARTS], axis=1)
    o = _sigmoid(ust25[0] + ust25[1] * _logit(_mass(g, _O25)))
    k = _sigmoid(kg[0] + kg[1] * _logit(_mass(g, _BTTS)))
    return ym.rake_grid(g, p1x2, o, k)


def correct_batch(grids: np.ndarray, params: FiyatsizParams) -> np.ndarray:
    out = recalibrate(grids, params.ust25, params.kg)
    return ym.apply_score_factors(out, params.skor_carpani)


def fit(grids: np.ndarray, home_goals: np.ndarray, away_goals: np.ndarray, *,
        score_prior: float = 100.0) -> FiyatsizParams:
    """Geçmiş maçların düzeltilmemiş fiyatsız tablosu ve gerçek skorundan parametreler."""
    g = np.asarray(grids, float)
    hg, ag = np.asarray(home_goals, int), np.asarray(away_goals, int)
    ust25 = fit_logit(_mass(g, _O25), (hg + ag) >= 3)
    kg = fit_logit(_mass(g, _BTTS), (hg > 0) & (ag > 0))
    sf = ym.fit_score_factors(recalibrate(g, ust25, kg), hg, ag, prior=score_prior)
    return FiyatsizParams(ust25, kg, sf)


def load_params(path: Path | None = None) -> FiyatsizParams | None:
    p = path or PARAMS_PATH
    if not p.exists():
        return None
    return FiyatsizParams.from_json(json.loads(p.read_text(encoding="utf-8")))


def correct(grid: Sequence[Sequence[float]], params: FiyatsizParams | None = None) -> list[list[float]] | None:
    """Tek tablo (herhangi boyut); 11×11 düzeltilmiş tablo ya da parametre yoksa ``None``."""
    prm = params if params is not None else load_params()
    if prm is None or not ETKIN:
        return None
    g = ym.fit_to_engine_grid(grid)
    return correct_batch(g[None], prm)[0].tolist()
