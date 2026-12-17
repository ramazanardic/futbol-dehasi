"""Kayan pencereli konformal tahmin kümeleri (Faz 4): olasılığa dağılımdan bağımsız kapsama güvencesi.

Bir modelin sonuç olasılıkları ``p`` verildiğinde konformal tahmin, ``1 − α`` kapsamalı bir sonuç **kümesi** üretir
(ör. %80 güvenle {MS 1} ya da {MS 1, MS X}). Yöntem LAC'tir (en küçük ortalama küme): uyumsuzluk puanı
``s = 1 − p[gerçek sonuç]``; geçmiş puanların ``⌈(n+1)(1−α)⌉/n`` niceliği ``q`` ile küme
``{k : p_k ≥ 1 − q}`` olur. Değiş-tokuş edilebilirlik altında kapsama ``≥ 1 − α`` güvencelidir.

Zaman kuralı: bir günün kümeleri yalnız **önceki günlerin** puanlarıyla kurulur; sonuçlar gün kapanınca eklenir
(``gunu_kapat``). Pencere kayar (son ``pencere`` puan), böylece rejim değişimine uyum sağlar. İsteğe bağlı Mondrian
grupları (ör. lig) kendi puanlarıyla ayrı eşik alır; az örnekli grup genel eşiğe düşer.

Tek elemanlı küme, modelin o güven düzeyinde tek sonucu dışlayamadığı değil, **diğer sonuçları dışladığı** maçtır:
güven kademesinin (Faz 6) ölçülebilir tabanıdır.
"""

from __future__ import annotations

from collections import defaultdict, deque
import math
from typing import Hashable, Sequence

__all__ = ["KayanKonformal", "lac_esigi", "tahmin_kumesi"]


def lac_esigi(puanlar: Sequence[float], alpha: float) -> float | None:
    """Sonlu örneklem düzeltmeli konformal nicelik; örneklem yetersizse ``None``."""
    if not 0.0 < alpha < 1.0:
        raise ValueError("alpha (0, 1) aralığında olmalı")
    n = len(puanlar)
    sira = math.ceil((n + 1) * (1.0 - alpha))
    if n == 0 or sira > n:
        return None
    return sorted(puanlar)[sira - 1]


def tahmin_kumesi(p: Sequence[float], q: float) -> tuple[int, ...]:
    """``p_k ≥ 1 − q`` olan sonuç indisleri; boşsa en olası sonuç (küme asla boş değildir)."""
    kume = tuple(k for k, v in enumerate(p) if v >= 1.0 - q - 1e-12)
    return kume or (max(range(len(p)), key=lambda k: p[k]),)


class KayanKonformal:
    """Günlük kapanışlı, kayan pencereli LAC konformal tahminci (isteğe bağlı Mondrian grupları)."""

    def __init__(self, *, pencere: int = 4000, grup_pencere: int = 1500, min_grup: int = 300) -> None:
        self.pencere, self.grup_pencere, self.min_grup = pencere, grup_pencere, min_grup
        self._genel: deque[float] = deque(maxlen=pencere)
        self._grup: dict[Hashable, deque[float]] = defaultdict(lambda: deque(maxlen=grup_pencere))
        self._bekleyen: list[tuple[Hashable | None, float]] = []

    def esik(self, alpha: float, grup: Hashable | None = None) -> tuple[float | None, str]:
        """(eşik, kaynak) — kaynak ``grup`` ya da ``genel``; örneklem yoksa (None, "yok")."""
        if grup is not None and len(self._grup[grup]) >= self.min_grup:
            return lac_esigi(self._grup[grup], alpha), "grup"
        q = lac_esigi(self._genel, alpha)
        return q, ("genel" if q is not None else "yok")

    def kume(self, p: Sequence[float], alpha: float, grup: Hashable | None = None) -> tuple[int, ...] | None:
        q, _ = self.esik(alpha, grup)
        return None if q is None else tahmin_kumesi(p, q)

    def sonuc_ekle(self, p: Sequence[float], y: int, grup: Hashable | None = None) -> None:
        """Sonucu bekletir; ``gunu_kapat`` çağrılana kadar eşikleri etkilemez (aynı gün sızıntısı yok)."""
        if not 0 <= y < len(p):
            raise ValueError("sonuç indisi geçersiz")
        self._bekleyen.append((grup, 1.0 - float(p[y])))

    def gunu_kapat(self) -> int:
        n = len(self._bekleyen)
        for grup, s in self._bekleyen:
            self._genel.append(s)
            if grup is not None:
                self._grup[grup].append(s)
        self._bekleyen.clear()
        return n
