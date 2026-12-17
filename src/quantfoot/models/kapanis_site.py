"""Panel (site) tahmini için Kapanış Motoru + Yarı Motoru köprüsü.

Panelin lig tahmini ekranı, bir maçın hem 1X2 hem de 2.5 Üst fiyatı varsa olasılıkları Kapanış Motoru'ndan
alır: tam maç pazarları fiyata oturtulmuş skor tablosundan, İY ve İY/MS Yarı Motoru'ndan gelir. Çıktı, ilk
motorun (``quantfoot.predictor.predict_match``) pazar sözlüğüyle aynı biçimdedir, böylece Open-Matchday değişmeden okur.

Neden yalnızca gol fiyatı olduğunda (karşılaştırma, 22.425 maç, 22 lig, 2023-01 → 2026-01, gün kümeli bootstrap):

* 1X2 + tek taraflı en iyi 2.5 Üst fiyatı (open-matchday'in verdiği biçim): Kapanış Motoru gol pazarlarının
  hepsinde ilk motordan anlamlı olarak daha iyi (2.5 Üst log-loss −0.012, KG −0.009, 1.5/3.5/4.5 Üst,
  Ev/Dep 1.5 Üst de öyle); 1X2'de fark yok.
* Yalnız 1X2 fiyatı varken (gol fiyatı yok): Kapanış Motoru gol pazarlarında ilk motordan daha iyi değil
  (3.5 Üst'te anlamlı olarak daha kötü), bu yüzden o maçlar ilk motorda kalır.
"""

from __future__ import annotations

import math
from typing import Any, Sequence

import numpy as np

from quantfoot.models import yari_motoru as ym
from quantfoot.models.kapanis_motoru import DEFAULT_RHO, devig_power_batch, score_grid_from_market
from quantfoot.models.xg_dixon_coles import derive_markets_from_matrix

ENGINE_NAME = "Kapanış Motoru"


def _valid_odds(values: Sequence[Any] | None, n: int) -> list[float] | None:
    if values is None or len(values) != n:
        return None
    out: list[float] = []
    for v in values:
        if v is None or isinstance(v, bool):
            return None
        try:
            f = float(v)
        except (TypeError, ValueError):
            return None
        if not math.isfinite(f) or f <= 1.0:
            return None
        out.append(f)
    return out


def over25_probability(over25_odds: Any = None, under25_odds: Any = None) -> float | None:
    """2.5 Üst olasılığı: iki taraf varsa marjı atılmış (power), yalnız Üst varsa 1/oran.

    Yalnız Üst oranı genellikle birçok bürodan en iyi fiyattır (open-matchday). 1/en iyi Üst oranı ortalamada
    gerçek Üst oranından yaklaşık 1 puan yüksek, ama önceki yıllardan öğrenilen logit kayması ya da ölçek
    log-loss'u anlamlı biçimde iyileştirmiyor (46.497 maç, 2021-2026, fark -0.00018, gün kümeli %95 aralık
    sıfırı içeriyor), bu yüzden düzeltme yok. Ölçüm: ``scripts/ust_tek_taraf_olcum.py``
    (reports/research/ust_tek_taraf.md); karar değişirse buradaki dönüşüm de değişmeli.
    """
    two = _valid_odds([over25_odds, under25_odds], 2)
    if two is not None:
        p = float(devig_power_batch(np.array([two]))[0, 0])
        return p if math.isfinite(p) else None
    one = _valid_odds([over25_odds], 1)
    if one is None:
        return None
    return min(0.97, max(0.03, 1.0 / one[0]))


def kapanis_site_forecast(
    sharp_1x2_odds: Sequence[Any] | None,
    over25_odds: Any = None,
    under25_odds: Any = None,
    *,
    division: str | None = None,
    params: ym.YariParams | None = None,
) -> dict[str, Any] | None:
    """Kapanış Motoru tahmini; 1X2 ya da 2.5 gol fiyatı eksikse ``None`` (çağıran ilk motora döner)."""
    odds = _valid_odds(sharp_1x2_odds, 3)
    if odds is None:
        return None
    p_over = over25_probability(over25_odds, under25_odds)
    if p_over is None:
        return None
    p1x2 = devig_power_batch(np.array([odds]))
    if not np.isfinite(p1x2).all():
        return None
    prm = params if params is not None else ym.load_params()
    # Skor çarpanları uygulanmış ve 1X2 / 2.5 Üst / KG'ye geri oturtulmuş tablolar. Tam maç pazarları (3.5,
    # 5.5 Üst, skorlar) maç sonu çarpanlı tablodan, İY ve İY/MS yarı çarpanlı tablodan çıkar; her pazar tek
    # kaynaktan gelir (1X2, 2.5 Üst ve KG iki tabloda aynı). Ayrı çarpanın ölçümü: reports/research/pazar_karnesi.md.
    raw = score_grid_from_market(p1x2, np.array([p_over]))[0]
    grid = ym.apply_score_factors(raw, prm.full_score_factors)  # maç sonu pazarları: kendi skor çarpanı
    n = grid.shape[0]
    lam_h = float((grid.sum(axis=1) * np.arange(n)).sum())
    lam_a = float((grid.sum(axis=0) * np.arange(n)).sum())
    markets = derive_markets_from_matrix(grid.tolist(), lam_h, lam_a, rho=DEFAULT_RHO)
    markets.pop("matrix", None)

    halves = ym.site_half_markets(ym.apply_score_factors(raw, prm.score_factors),
                                  division=ym.resolve_division(division, prm), params=prm)
    markets["first_half"] = halves["first_half"]
    markets["ht_ft"] = halves["ht_ft"]

    p = p1x2[0]
    return {
        "engine": ENGINE_NAME,
        "final_xg": {"home": round(lam_h, 4), "away": round(lam_a, 4)},
        "1x2": {"home": float(p[0]), "draw": float(p[1]), "away": float(p[2])},
        "over25_probability": p_over,
        "markets": markets,
    }
