"""Ortak olasılık matrisi (Faz 6, Katman 1): bütün gol ve sonuç pazarları tek dağılımdan.

Girdi herhangi bir kalibre 1X2 olasılığı ve (varsa) 2,5 Üst olasılığıdır: keskin fiyat (Kapanış Motoru) ya da
fiyatı olmayan maçta topluluk modeli (Katman 3). Bu iki marjinal, Dixon-Coles düzeltmeli maç sonu skor tablosuna
oturtulur (``score_grid_from_market``); yarılar Yarı Motoru'nun veriden öğrenilmiş koşullu tablosuyla eklenir:

    P(MS=(H, A), İY=(h1, a1)) = P(MS) · P(İY | MS)

Koşullu tablo skor durumuna göre tempo değişimini (geride olanın 2. yarıda daha çok atması) taşır; ikinci yarı skoru
``(H − h1, A − a1)`` olduğundan 1. ve 2. yarı matrisleri ile maç sonucu aynı 4 boyutlu dağılımın kenarlarıdır.
Bu yüzden pazarlar arasında çapraz tutarsızlık yapısal olarak sıfırdır; ``tutarlilik_hatasi`` bunu denetler.
"""

from __future__ import annotations

from typing import Mapping

import numpy as np

from quantfoot.models.kapanis_motoru import market_probabilities, score_grid_from_market
from quantfoot.models.yari_motoru import YariParams, apply_score_factors, half_markets, joint, load_params

__all__ = ["en_olasi_skorlar", "ortak_dagilim", "tum_pazarlar", "tutarlilik_hatasi"]


def ortak_dagilim(p1x2: tuple[float, float, float] | np.ndarray, p_ust25: float | None = None, *,
                  division: str | None = None, params: YariParams | None = None) -> np.ndarray:
    """(N, N, N, N) ortak dağılım: MS ev, MS dep, İY ev, İY dep."""
    p = np.asarray(p1x2, dtype=float).reshape(1, 3)
    if not np.isfinite(p).all() or (p <= 0).any():
        raise ValueError("1X2 olasılıkları pozitif ve sonlu olmalı")
    p = p / p.sum()
    over = np.array([np.nan if p_ust25 is None else float(p_ust25)])
    prm = params if params is not None else load_params()
    grid = apply_score_factors(score_grid_from_market(p, over)[0], prm.score_factors)
    j = joint(grid / grid.sum(), prm.table(division))
    return j / j.sum()


def en_olasi_skorlar(j: np.ndarray, n: int = 3) -> list[tuple[str, float]]:
    ft = np.asarray(j).sum(axis=(2, 3))
    sira = np.argsort(ft.ravel())[::-1][:n]
    return [(f"{i // ft.shape[1]}-{i % ft.shape[1]}", float(ft.ravel()[i])) for i in sira]


def tum_pazarlar(j: np.ndarray) -> dict[str, float]:
    """Maç sonu pazarları (Kapanış Motoru adları) + yarı pazarları (Yarı Motoru adları) + 5,5 Üst."""
    ft = np.asarray(j).sum(axis=(2, 3))
    out = {k: float(v[0]) for k, v in market_probabilities(ft).items()}
    out.update(half_markets(j))
    return out


def tutarlilik_hatasi(p: Mapping[str, float]) -> float:
    """Pazar kimliklerinin en büyük ihlali (0 = tam tutarlı)."""
    hatalar = [
        abs(p["MS 1"] + p["MS X"] + p["MS 2"] - 1),
        abs(p["İY 1"] + p["İY X"] + p["İY 2"] - 1),
        abs(p["2Y 1"] + p["2Y X"] + p["2Y 2"] - 1),
        abs(p["2.5 Alt"] + p["2.5 Üst"] - 1),
        abs(p["KG Var"] + p["KG Yok"] - 1),
        abs(sum(p[f"İY/MS {x}"] for x in ("1/1", "1/0", "1/2", "0/1", "0/0", "0/2", "2/1", "2/0", "2/2")) - 1),
        abs(p["İY/MS 1/1"] + p["İY/MS 0/1"] + p["İY/MS 2/1"] - p["MS 1"]),
        abs(p["İY/MS 1/1"] + p["İY/MS 1/0"] + p["İY/MS 1/2"] - p["İY 1"]),
        max(0.0, p["3.5 Üst"] - p["2.5 Üst"]), max(0.0, p["4.5 Üst"] - p["3.5 Üst"]),
        max(0.0, p["5.5 Üst"] - p["4.5 Üst"]), max(0.0, p["İY 1.5 Üst"] - p["İY 0.5 Üst"]),
        max(0.0, p["İki Yarıda KG Var"] - min(p["İY KG Var"], p["2Y KG Var"])),
        max(0.0, p["KG Var"] - p["1.5 Üst"]),
        max(0.0, p["MS 1 + 2.5 Üst"] - min(p["MS 1"], p["2.5 Üst"])),
    ]
    return float(max(hatalar))
