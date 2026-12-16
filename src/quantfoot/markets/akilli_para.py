"""Polymarket "akıllı para" sinyal motoru: likidite ağırlığı, çapraz piyasa sapması ve fiyat momentumu.

Polymarket kaydı (``data.polymarket.parse_event_to_reference``) zaten emir defteri orta fiyatını, alış-satış aralığını
(spread), ±3 sentlik derinliği (USD) ve hacmi taşır. Bu modül o kayıttan üç özellik grubu üretir:

1. **Likidite ağırlığı** (0–1): spread, derinlik ve hacimden. Sığ ya da geniş aralıklı piyasa 0'a iner; sinyal
   gürültü sayılır. Ağırlık bir güven ölçüsüdür, olasılığı değiştirmez.
2. **Çapraz sapma**: aynı maçın 1X2'sinde Polymarket ↔ keskin büro (Pinnacle/borsa, marjsız) ↔ iç model farkları
   (yüzde puan). Polymarket ile keskin fiyat arasındaki fark spread'in yarısından küçükse gürültüdür.
3. **Momentum**: son 24/6/1 saatte Polymarket olasılık kayması (``delta_24h/6h/1h``) ve yönün tutarlılığı.

**Üretim kuralı (AGENTS.md):** bu sinyaller örneklem dışı fayda ölçülene kadar olasılığa ya da tercihe karışmaz;
``polymarket_golge.jsonl`` kaydına yazılır ve ``evaluation.akilli_para_olcum`` ile sonuçlara karşı ölçülür.
"""

from __future__ import annotations

import math
from typing import Any, Mapping, Sequence

from quantfoot.data.polymarket import MAX_SPREAD, MIN_LIQUIDITY_USD, MIN_VOLUME_USD

__all__ = ["SONUCLAR", "capraz_sapma", "likidite_agirligi", "momentum", "olasilik", "sinyal"]

SONUCLAR = ("HOME", "DRAW", "AWAY")
# Doygunluk ölçekleri: taban kapının 10 katında terim ~%63'e, 30 katında ~%95'e ulaşır.
_DERINLIK_OLCEK = 10 * MIN_LIQUIDITY_USD
_HACIM_OLCEK = 10 * MIN_VOLUME_USD


def _sonlu(x: Any) -> float | None:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def likidite_agirligi(spread: Any, derinlik_usd: Any, hacim_usd: Any) -> float:
    """0–1 güven ağırlığı. Taban kapılardan (spread ≤ %4, hacim ≥ 5.000 $, derinlik ≥ 1.500 $) biri tutmazsa 0."""
    sp, de, ha = _sonlu(spread), _sonlu(derinlik_usd), _sonlu(hacim_usd)
    if sp is None or de is None or ha is None or sp < 0:
        return 0.0
    if sp > MAX_SPREAD or de < MIN_LIQUIDITY_USD or ha < MIN_VOLUME_USD:
        return 0.0
    aralik = 1.0 - sp / MAX_SPREAD * 0.5          # %0 spread -> 1, %4 -> 0,5
    derinlik = 1.0 - math.exp(-de / _DERINLIK_OLCEK)
    hacim = 1.0 - math.exp(-ha / _HACIM_OLCEK)
    return round(aralik * derinlik * hacim, 4)


def olasilik(x12_oran: Sequence[Any] | None) -> list[float] | None:
    """Polymarket kaydındaki ``x12`` (1/p, normalize) -> olasılık; bozuksa ``None``."""
    if not x12_oran or len(x12_oran) != 3:
        return None
    vals = [_sonlu(o) for o in x12_oran]
    if any(v is None or v <= 1.0 for v in vals):
        return None
    inv = [1.0 / v for v in vals]
    s = sum(inv)
    return [p / s for p in inv] if 0.9 <= s <= 1.1 else None


def capraz_sapma(poly: Sequence[float] | None, keskin: Sequence[float] | None, model: Sequence[float] | None,
                 *, spread: float | None = None) -> dict[str, Any]:
    """Sonuç başına yüzde puan farkları ve keskin fiyattan anlamlı ayrışan yön (yoksa ``None``)."""
    out: dict[str, Any] = {}
    cift = (("poly_keskin", poly, keskin), ("model_keskin", model, keskin), ("poly_model", poly, model))
    for ad, a, b in cift:
        if a is not None and b is not None and len(a) == len(b) == 3:
            out[ad] = {k: round(100.0 * (x - y), 2) for k, x, y in zip(SONUCLAR, a, b, strict=True)}
    esik = 100.0 * max((spread or 0.0) / 2.0, 0.01)  # yarım spread, en az 1 puan
    yon = None
    if "poly_keskin" in out:
        k, v = max(out["poly_keskin"].items(), key=lambda kv: abs(kv[1]))
        if abs(v) > esik:
            yon = {"sonuc": k, "fark_puan": v, "esik_puan": round(esik, 2)}
    out["akilli_para_yonu"] = yon
    return out


def momentum(deltalar: Mapping[str, Any] | None) -> dict[str, Any]:
    """``delta_24h/6h/1h`` -> puan cinsinden kayma ve yön tutarlılığı (üç pencere aynı yöndeyse ``tutarli``)."""
    d = deltalar or {}
    vals = {k: _sonlu(d.get(f"delta_{k}")) for k in ("24h", "6h", "1h")}
    out: dict[str, Any] = {k: (round(100.0 * v, 2) if v is not None else None) for k, v in vals.items()}
    dolu = [v for v in vals.values() if v is not None and v != 0]
    out["tutarli"] = len(dolu) == 3 and (all(v > 0 for v in dolu) or all(v < 0 for v in dolu))
    out["bayat"] = bool(d.get("stale_history"))
    return out


def sinyal(ref: Mapping[str, Any], *, keskin_x12: Sequence[float] | None = None,
           model_p: Sequence[float] | None = None) -> dict[str, Any]:
    """Tek Polymarket kaydı için akıllı para özellikleri (gölge kayda yazılır; olasılığa karışmaz)."""
    meta = ref.get("polymarket_meta") or {}
    steam = meta.get("steam") if isinstance(meta.get("steam"), Mapping) else {}
    derinlik = (_sonlu(meta.get("bid_depth_usd")) or 0.0) + (_sonlu(meta.get("ask_depth_usd")) or 0.0)
    spread = _sonlu(ref.get("x12_spread"))
    poly = olasilik(ref.get("x12"))
    keskin = None
    if keskin_x12 is not None and len(keskin_x12) == 3:
        from quantfoot.markets.nesine_deger import devig_power

        keskin = devig_power(keskin_x12)
    return {
        "likidite_agirligi": likidite_agirligi(spread, derinlik, meta.get("volume_usd")),
        "derinlik_usd": round(derinlik, 2),
        "poly_p": [round(p, 4) for p in poly] if poly else None,
        "sapma": capraz_sapma(poly, keskin, list(model_p) if model_p is not None else None, spread=spread),
        "momentum": {k: momentum(v) for k, v in steam.items() if k in SONUCLAR and isinstance(v, Mapping)},
    }
