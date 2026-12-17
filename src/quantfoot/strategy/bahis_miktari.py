"""Değer listesi için bahis miktarı: ham Kelly payı.

Kesir, seçim/maç/gün tavanı ve yuvarlama kuralları kaldırıldı (17 Ara 2026); ayarlar
``quantfoot.markets.selection_policy`` içindedir ve şu an nötrdür: pay = (p × oran − 1) / (oran − 1), avantaj yoksa 0.
Bahis tavsiyesi değildir; hiçbir seçim garanti değildir.
"""

from __future__ import annotations

from collections import defaultdict
import datetime as dt
import math
from typing import Any, Iterable, Mapping

from quantfoot.markets.selection_policy import (GUN_TAVAN, KELLY_KATSAYI, MAC_TAVAN, MIKTAR_ADIM as ADIM,
                                                 SECIM_TAVAN)

TSI = dt.timezone(dt.timedelta(hours=3))


def ham_pay(prob: float, odds: float, katsayi: float = KELLY_KATSAYI, tavan: float = SECIM_TAVAN) -> float:
    """Tek seçim için Kelly payı (kasanın oranı); kesir ve tavan kural dosyasından. Avantaj yoksa ya da girdi bozuksa 0."""
    try:
        p, o = float(prob), float(odds)
    except (TypeError, ValueError):
        return 0.0
    if not (math.isfinite(p) and math.isfinite(o) and 0 < p < 1 and o > 1):
        return 0.0
    full = (p * o - 1.0) / (o - 1.0)
    return min(max(0.0, katsayi * full), tavan)


def _asagi(pay: float, adim: float = ADIM) -> float:
    if not adim:
        return pay
    return math.floor(pay / adim + 1e-9) * adim


def _gun(kickoff: Any) -> str:
    try:
        d = dt.datetime.fromisoformat(str(kickoff).replace("Z", "+00:00"))
    except ValueError:
        return "?"
    d = d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
    return d.astimezone(TSI).date().isoformat()


def miktar_ekle(rows: Iterable[Mapping[str, Any]], *, kasa: float | None = None, prob_key: str = "fair_prob",
                odds_key: str = "nesine_odds", katsayi: float = KELLY_KATSAYI, secim_tavan: float = SECIM_TAVAN,
                mac_tavan: float = MAC_TAVAN, gun_tavan: float = GUN_TAVAN, adim: float = ADIM) -> list[dict[str, Any]]:
    """Her satıra ``miktar_pay`` (kasanın oranı) ve kasa verilmişse ``miktar_tl`` ekler; sıra korunur."""
    out = [dict(r) for r in rows]
    raw = [ham_pay(r.get(prob_key), r.get(odds_key), katsayi, secim_tavan) for r in out]
    by_match: dict[tuple, list[int]] = defaultdict(list)
    for i, r in enumerate(out):
        by_match[(r.get("home"), r.get("away"), r.get("kickoff_utc"))].append(i)
    for idx in by_match.values():
        total = sum(raw[i] for i in idx)
        if total > mac_tavan:
            for i in idx:
                raw[i] *= mac_tavan / total
    by_day: dict[str, list[int]] = defaultdict(list)
    for i, r in enumerate(out):
        by_day[_gun(r.get("kickoff_utc"))].append(i)
    for idx in by_day.values():
        total = sum(raw[i] for i in idx)
        if total > gun_tavan:
            for i in idx:
                raw[i] *= gun_tavan / total
    for r, pay in zip(out, raw):
        r["miktar_pay"] = round(_asagi(pay, adim), 4)
        if kasa is not None:
            r["miktar_tl"] = int(math.floor(r["miktar_pay"] * float(kasa) + 1e-9))
    return out


def metin(row: Mapping[str, Any]) -> str:
    """Satırın miktarı için kısa Türkçe ifade."""
    pay = float(row.get("miktar_pay") or 0.0)
    if pay <= 0:
        return "miktar: 0 (avantaj yok)"
    tl = f", {row['miktar_tl']} TL" if row.get("miktar_tl") is not None else ""
    return f"miktar: kasanın %{100 * pay:.2f}{tl}"
