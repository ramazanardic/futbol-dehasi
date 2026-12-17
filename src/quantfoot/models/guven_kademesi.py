"""Güven kademesi (Faz 6): Tier A / B / C / PAS — ölçülmüş isabete dayalı.

Kademe bir **güven** etiketidir, değer onayı değildir. Resmî kasa onayı ``AGENTS.md`` kuralları (taze keskin fiyat,
pazara bağlı en az %4 / %5 avantaj, en az 1,25 oran) ile ayrıca verilir; kademe bu kuralları gevşetmez.

Eşikler geçmiş örneklem dışı tahminlerden öğrenilir: isabetin olasılığa göre izotonik eğrisinin hedefi geçtiği
en küçük olasılık (A %75, B %65, C %55); üstteki seçimlerin toplu isabetinin Wilson alt sınırı da hedefi geçmeli.
Ek koşullar:

* Tier A için seçim, %80 konformal kümesinin tek elemanı olmalıdır (verilmişse).
* LLM ``no_bet`` / yüksek risk, yetersiz veri (ör. bir takımın 5 maçtan az geçmişi) → PAS.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Mapping

import numpy as np

__all__ = ["HEDEFLER", "KademeEsikleri", "esikleri_ogren", "kademe", "wilson_alt"]

HEDEFLER: Mapping[str, float] = {"A": 0.75, "B": 0.65, "C": 0.55}


def wilson_alt(isabet: float, n: int, z: float = 1.645) -> float:
    if n <= 0:
        return 0.0
    p = isabet / n
    pay = p + z * z / (2 * n) - z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return pay / (1 + z * z / n)


@dataclass(frozen=True)
class KademeEsikleri:
    A: float = math.inf
    B: float = math.inf
    C: float = math.inf


def esikleri_ogren(p: np.ndarray, isabet: np.ndarray, hedefler: Mapping[str, float] = HEDEFLER,
                   min_n: int = 200) -> KademeEsikleri:
    """Kademe eşikleri: isabetin olasılığa göre izotonik (monoton) eğrisi hedefi geçtiği en küçük olasılık.

    Eğri yerel isabeti verir (o olasılık civarındaki seçimlerin isabeti); eşik üstünde en az ``min_n`` seçim ve
    üstteki seçimlerin toplu isabetinin Wilson alt sınırı hedefi geçmesi de şarttır. Sağlanmazsa kademe boştur.
    """
    from sklearn.isotonic import IsotonicRegression

    p = np.asarray(p, float)
    isabet = np.asarray(isabet, float)
    ok = np.isfinite(p) & np.isfinite(isabet)
    p, isabet = p[ok], isabet[ok]
    out = dict.fromkeys(hedefler, math.inf)
    if len(p) >= min_n:
        egri = IsotonicRegression(out_of_bounds="clip").fit(p, isabet).predict(p)
        sira = np.argsort(-p)
        ps, es, hs = p[sira], egri[sira], np.cumsum(isabet[sira])
        for ad, hedef in hedefler.items():
            uygun = np.flatnonzero(es >= hedef)
            if not len(uygun):
                continue
            i = int(uygun.max())  # eğrinin hedefi geçtiği en düşük olasılıklı seçim
            if i + 1 >= min_n and wilson_alt(hs[i], i + 1) >= hedef:
                out[ad] = float(ps[i])
    b = min(out["B"], out["A"]) if math.isfinite(out["A"]) else out["B"]
    c = min(out["C"], b) if math.isfinite(b) else out["C"]
    return KademeEsikleri(A=out["A"], B=b, C=c)


def kademe(p: float, esikler: KademeEsikleri, *, konformal_tekil: bool | None = None, pas: bool = False,
           veri_yeterli: bool = True) -> str:
    if pas or not veri_yeterli or not math.isfinite(p):
        return "PAS"
    if p >= esikler.A and konformal_tekil is not False:
        return "A"
    if p >= esikler.B:
        return "B"
    if p >= esikler.C:
        return "C"
    return "PAS"
