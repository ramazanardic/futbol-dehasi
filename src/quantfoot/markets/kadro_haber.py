"""Eksik oyuncunun fiyata etkisi: ilk 11 güncellemesinin kullandığı hesaplar.

Fiyatın marjsız olasılıkları (``devig_power``), eksik düzenli oyuncuların gol oranına etkisi (``load_effects``) ve
bu etkiyle kaydırılmış 1X2 ve 2,5 olasılıkları (``adjust``). Eskiden Transfermarkt sakat listelerinden haber sinyali
de üretiyordu; o kısım ve dosyalar 11 Aralık 2026'da silindi. Bugün ``markets/ilk11_guncelleme.py`` kullanır.

Etki büyüklükleri ``reports/research/ilk11_piyasa.json`` ölçümünden gelir (açılış fiyatına göre sürpriz eksik
düzenli oyuncunun gol oranına etkisi, %). Tahmin standart hatasına göre küçültülerek kullanılır, böylece
anlamsız etkiler (orta saha, forvet) neredeyse sıfıra iner. Bahis tavsiyesi değildir.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Iterable

import numpy as np

from quantfoot.models.probability_fusion import devig_power as _canonical_devig_power

ROOT = Path(__file__).resolve().parents[3]
EFFECTS_PATH = ROOT / "reports" / "research" / "ilk11_piyasa.json"
GROUPS = ("GK", "DEF", "MID", "FWD")
MAX_GOALS = 12

#: Önem etiketi -> "düzenli oyuncu" ağırlığı. Etki katsayıları düzenli oyuncu (ilk 11 payı >= 0,5) içindir.
IMPORTANCE_WEIGHT = {"GK1": 1.0, "TOP_SCORER": 1.0, "TOP_ASSIST": 1.0, "CORE": 1.0, "ROT": 0.3, "BENCH": 0.0}
UNKNOWN_WEIGHT = 0.5
UNKNOWN_GK_WEIGHT = 0.3   # TM listesindeki kalecilerin çoğu yedek kaleci


# --------------------------------------------------------------------------- oyuncu ve etki
def _fold(text: Any) -> str:
    table = str.maketrans("İIıŞşĞğÜüÖöÇç", "iiissgguuoocc")
    return str(text or "").translate(table).lower()


def position_group(pos: Any, is_gk: bool = False) -> str | None:
    """Transfermarkt mevkisini (Türkçe ya da İngilizce) GK/DEF/MID/FWD grubuna çevirir."""
    p = _fold(pos)
    if is_gk or "kaleci" in p or "goalkeeper" in p:
        return "GK"
    if "on libero" in p or "defensive mid" in p:
        return "MID"
    if any(w in p for w in ("stoper", "bek", "defans", "libero", "back", "defen")):
        return "DEF"
    if any(w in p for w in ("santrafor", "santrfor", "forvet", "kanat", "on numara", "hucum", "wing",
                             "forward", "striker", "attacking")):
        return "FWD"
    if any(w in p for w in ("orta saha", "midfield", "merkez")):
        return "MID"
    return None


def regular_weight(item: dict) -> float:
    """Oyuncunun "düzenli ilk 11 oyuncusu" sayılma ağırlığı (0..1), TM önem etiketinden."""
    imp = str(item.get("importance") or "UNKNOWN")
    if imp == "UNKNOWN":
        return UNKNOWN_GK_WEIGHT if item.get("is_gk") or position_group(item.get("pos")) == "GK" else UNKNOWN_WEIGHT
    best = 0.0
    for tag in imp.split("+"):
        best = max(best, IMPORTANCE_WEIGHT.get(tag.split("(")[0], 0.0))
    return best


def missing_by_group(items: Iterable[dict]) -> dict[str, float]:
    out = dict.fromkeys(GROUPS, 0.0)
    for it in items:
        g = position_group(it.get("pos"), bool(it.get("is_gk")))
        if g:
            out[g] += regular_weight(it)
    return out


def load_effects(path: Path | None = None, kind: str = "opening") -> dict[str, float]:
    """Eksik düzenli oyuncu başına gol oranı çarpanı farkı: {'own_GK': +0.004, 'opp_GK': +0.056, ...}.

    Ölçülen yüzde etki, ``tahmin² / (tahmin² + se²)`` ile küçültülür (gürültülü etki sıfıra çekilir)."""
    data = json.loads((path or EFFECTS_PATH).read_text(encoding="utf-8"))
    raw = data[kind]["goals"]["pct_goal_rate_per_missing_regular"]
    out = {}
    for key, (est, se) in raw.items():
        shrink = est * est / (est * est + se * se) if se > 0 else 1.0
        out[key] = est * shrink / 100.0
    return out


# --------------------------------------------------------------------------- fiyat
def devig_power(odds: Iterable[float]) -> np.ndarray:
    """Power devig (tek kanonik uygulama: ``probability_fusion.devig_power``), dizi olarak."""
    return np.asarray(_canonical_devig_power(list(odds)), dtype=float)


def _pois(lam: float) -> np.ndarray:
    k = np.arange(MAX_GOALS + 1)
    logp = k * math.log(lam) - lam - np.array([math.lgamma(i + 1) for i in k])
    return np.exp(logp)


def score_probs(lam_h: float, lam_a: float) -> dict[str, float]:
    m = np.outer(_pois(lam_h), _pois(lam_a))
    m /= m.sum()
    i = np.arange(MAX_GOALS + 1)
    tot = i[:, None] + i[None, :]
    return {"1": float(np.tril(m, -1).sum()), "X": float(np.trace(m)), "2": float(np.triu(m, 1).sum()),
            "U2.5": float(m[tot > 2.5].sum()), "A2.5": float(m[tot < 2.5].sum())}


def implied_rates(p1: float, p2: float, p_over: float) -> tuple[float, float]:
    from quantfoot.models.market_ratings import implied_goal_rates

    lh, la = implied_goal_rates([p1], [p2], [p_over])
    return float(lh[0]), float(la[0])


def price_probs(ref: dict) -> dict[str, float] | None:
    """Referans kaydından (``x12`` ve 2,5 ``ou``) adil olasılıklar."""
    x12 = ref.get("x12")
    if not x12 or len(x12) != 3 or min(x12) <= 1:
        return None
    try:
        p = devig_power(x12)
    except (TypeError, ValueError):
        return None  # NaN/sonsuz fiyat: sessizce NaN olasılık üretme
    out = {"1": float(p[0]), "X": float(p[1]), "2": float(p[2])}
    ou = ref.get("ou")
    if ou and len(ou) == 2 and abs(float(ou[0]) - 2.5) < 1e-9 and len(ou[1]) == 2 and min(ou[1]) > 1:
        try:
            po = devig_power(ou[1])
        except (TypeError, ValueError):
            return out
        out["U2.5"], out["A2.5"] = float(po[0]), float(po[1])
    return out


def adjust(probs: dict[str, float], home_missing: dict[str, float], away_missing: dict[str, float],
           effects: dict[str, float]) -> dict[str, Any]:
    """Fiyatın ima ettiği gol oranlarını yeni eksiklere göre kaydırır, yeni 1X2 ve 2,5 olasılıklarını verir."""
    p_over = probs.get("U2.5")
    if p_over is None:
        # 2,5 fiyatı yoksa lig ortalamasına yakın bir toplam varsayılır; yalnızca yön için kullanılır.
        p_over = 0.52
    lh, la = implied_rates(probs["1"], probs["2"], p_over)
    mult_h = 1.0 + sum(effects.get(f"own_{g}", 0.0) * home_missing.get(g, 0.0)
                       + effects.get(f"opp_{g}", 0.0) * away_missing.get(g, 0.0) for g in GROUPS)
    mult_a = 1.0 + sum(effects.get(f"own_{g}", 0.0) * away_missing.get(g, 0.0)
                       + effects.get(f"opp_{g}", 0.0) * home_missing.get(g, 0.0) for g in GROUPS)
    base = score_probs(lh, la)
    new = score_probs(lh * max(mult_h, 0.5), la * max(mult_a, 0.5))
    shift = {k: new[k] - base[k] for k in new}
    return {"lam": (lh, la), "lam_new": (lh * mult_h, la * mult_a), "base": base, "new": new, "shift": shift}
