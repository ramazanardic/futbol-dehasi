"""Global fiyat kuralı: Pinnacle'ın adil olasılığı ve piyasadaki en yüksek büro oranı.

Kural (Ramazan, 18 Ara: "İsabet ve kar olacak şekilde", "1,30 oranın üstündeki global"):
- adil olasılık: Pinnacle'ın 1X2 ya da 2,5 Alt/Üst fiyatından marjı power yöntemiyle çıkarılmış olasılık,
- seçim: olasılık ≥ ``MIN_OLASILIK`` (%55), en yüksek büro oranı ≥ ``TABAN_ORAN`` (1,30) ve
  en yüksek oran × adil olasılık > 1 (oran adil oranın üstünde).
Arşivde (``scripts/global_fiyat_karnesi.py``) 2023-07 sonrası testte 3.444 seçim %64 tuttu, ortalama oran 1,63,
getiri +%2,7 (± 2,7): sıfırdan ayrılmıyor, kâr kanıtlı değil. Bu modül olasılık ya da tahmin değiştirmez; Nesine seçimlerine karışmaz.
"""

from __future__ import annotations

from typing import Any, Mapping

MIN_OLASILIK = 0.55
TABAN_ORAN = 1.30
#: Adil oranın bu kadar üstü çoğunlukla yanlış ya da eski fiyattır (arşiv ölçümü de aynı sınırı kullanır).
EN_COK_FARK = 0.50
MS_ADLARI = ("MS 1", "MS X", "MS 2")
OU_ADLARI = ("2.5 Üst", "2.5 Alt")


def _adil(oranlar) -> list[float] | None:
    from quantfoot.markets.devig import devig

    try:
        o = [float(x) for x in oranlar]
    except (TypeError, ValueError):
        return None
    if len(o) < 2 or min(o) <= 1.0:
        return None
    try:
        return [float(p) for p in devig(o, method="power").probabilities]
    except (ValueError, ZeroDivisionError):
        return None


def secimler(en_iyi: Mapping[str, Any] | None, *, min_olasilik: float = MIN_OLASILIK,
             taban: float = TABAN_ORAN) -> list[dict[str, Any]]:
    """``en_iyi`` (``sharp_sources.best_bookmaker_prices``) içinden kurala uyan seçimler."""
    if not en_iyi:
        return []
    out = []
    for adlar, pin_k, en_k, buro_k in ((MS_ADLARI, "pinnacle_x12", "x12", "x12_buro"),
                                       (OU_ADLARI, "pinnacle_ou25", "ou25", "ou25_buro")):
        pin, en = en_iyi.get(pin_k), en_iyi.get(en_k)
        if not pin or not en or len(pin) != len(adlar) or len(en) != len(adlar):
            continue
        p = _adil(pin)
        if p is None:
            continue
        burolar = en_iyi.get(buro_k) or [None] * len(adlar)
        for ad, pi, o, b, po in zip(adlar, p, en, burolar, pin):
            fark = pi * float(o) - 1
            if pi >= min_olasilik and float(o) >= taban and 0 < fark < EN_COK_FARK:
                out.append({"secim": ad, "adil_p": round(pi, 5), "oran": round(float(o), 4), "buro": b,
                            "pinnacle_oran": round(float(po), 4), "fark": round(fark, 5)})
    return out


def sonuc(secim: str, ft) -> int | None:
    """Seçimin tutup tutmadığı (1/0); skor yoksa None."""
    try:
        h, a = int(ft[0]), int(ft[1])
    except (TypeError, ValueError, IndexError):
        return None
    return int({"MS 1": h > a, "MS X": h == a, "MS 2": h < a, "2.5 Üst": h + a > 2, "2.5 Alt": h + a < 3}[secim])
