"""Veri kesimi: ``settings.VERI_BASLANGIC`` öncesine ait maç/sezon satırlarını eler.

Kural tek yerdedir ve iki noktada uygulanır:

* **Depo**: ``scripts/veri_kesimi.py`` izlenen veri dosyalarındaki eski satırları satır satır siler (kalan satırların
  baytları değişmez). ``tests/test_veri_kesimi.py`` dosyalara eski satır geri girerse kırmızı verir.
* **Yükleyiciler**: ``load_matches``, ``load_international_history`` vb. ``min_date``'i bu sınıra sıkıştırır; böylece
  dışarıdan yeniden indirilen tam arşiv de eski satır taşımaz.

Satır kararı: tarihi olan satır tarihine göre; tarihi olmayan satır, sezon başlangıç yılı sınırın yılından küçük
değilse tutulur ("2019/20" sezonu 2019'da başladığı için tarihsizse elenir). Ne tarihi ne sezonu olan satır elenir:
zamanı kanıtlanamayan veri sızıntısız kullanılamaz.
"""

from __future__ import annotations

import re
from typing import Any

import pandas as pd

from quantfoot.settings import VERI_BASLANGIC

__all__ = ["VERI_BASLANGIC", "kesim_tarihi", "min_tarih", "satir_tutulur", "sezon_baslangic_yili", "tarihi_oku"]

_SEZON = re.compile(r"(?<!\d)(1[89]\d\d|20\d\d)(?!\d)")
_TARIH = re.compile(r"^\s*(\d{4})-(\d{2})-(\d{2})")
_FD_TARIH = re.compile(r"^\s*(\d{1,2})/(\d{1,2})/(\d{2}|\d{4})\s*$")


def kesim_tarihi() -> pd.Timestamp:
    return pd.Timestamp(VERI_BASLANGIC)


def min_tarih(istenen: Any = None) -> str:
    """İstenen ``min_date`` ile veri başlangıcından geç olanı (ISO gün) döner."""
    if istenen is None or str(istenen).strip() == "":
        return VERI_BASLANGIC
    return max(pd.Timestamp(istenen), kesim_tarihi()).strftime("%Y-%m-%d")


def tarihi_oku(metin: Any) -> tuple[int, int, int] | None:
    """``YYYY-AA-GG...`` (ISO, saatli de olabilir) ya da football-data ``GG/AA/YY(YY)`` -> (yıl, ay, gün)."""
    s = str(metin or "")
    if m := _TARIH.match(s):
        return int(m[1]), int(m[2]), int(m[3])
    if m := _FD_TARIH.match(s):
        yil = int(m[3])
        if yil < 100:
            yil += 2000 if yil < 70 else 1900
        return yil, int(m[2]), int(m[1])
    return None


def sezon_baslangic_yili(metin: Any) -> int | None:
    """"2019/20", "2019-2020", "2019" -> 2019; okunamazsa ``None``."""
    m = _SEZON.search(str(metin or ""))
    return int(m[1]) if m else None


def satir_tutulur(tarih: Any = None, sezon: Any = None) -> bool:
    sinir = kesim_tarihi()
    t = tarihi_oku(tarih)
    if t is not None:
        return t >= (sinir.year, sinir.month, sinir.day)
    yil = sezon_baslangic_yili(sezon)
    return yil is not None and yil >= sinir.year
