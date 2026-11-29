"""Eksik ligler (HK / IDN / KOR / TPE / J2 …) için son 2 sezon tavanı.

Ramazan, 29 Kas 2026: bu liglerden veri toplanacaksa yalnız son 2 sezon alınır,
daha eski yasaktır. Toplama, 38 liglik matches.csv eğitim setine ekleme değildir;
modele alınma ayrı walk-forward şartına bağlıdır.
"""

from __future__ import annotations

import datetime as dt
import re

# Takvim ligi (K-League, J2, TPE): yıl = sezon. Sezonluk lig (HK, IDN): Temmuz–Haziran.
_SPLIT_RE = re.compile(r"^(19|20)\d{2}\s*[/_\-]\s*(?:\d{2}|20\d{2})$")
_YEAR_RE = re.compile(r"^(19|20)\d{2}$")


def son_2_sezon_baslangic(bugun: dt.date, *, takvim_ligi: bool) -> dt.date:
    """İzinli en erken maç tarihi (dahil). Daha eski satır alınmaz."""
    y = bugun.year
    if takvim_ligi:
        return dt.date(y - 1, 1, 1)
    if bugun.month >= 7:
        return dt.date(y - 1, 7, 1)
    return dt.date(y - 2, 7, 1)


def izinli_sezon_yillari(bugun: dt.date, *, takvim_ligi: bool) -> tuple[int, int]:
    """Son 2 sezonun başlangıç yılları (takvim: 2025 ve 2026; sezonluk: 2025/26 ve 2026/27 → 2025, 2026)."""
    bas = son_2_sezon_baslangic(bugun, takvim_ligi=takvim_ligi)
    if takvim_ligi:
        return bas.year, bugun.year
    # sezonluk: bas.year/(bas.year+1) ve bir sonraki
    return bas.year, bas.year + 1


def tarih_izinli(tarih: dt.date | str | None, bugun: dt.date, *, takvim_ligi: bool) -> bool:
    """Tarihsiz satır (Wikipedia matrisi) son 2 sezon sayılmaz — walk-forward için tarih şart."""
    if tarih is None or tarih == "":
        return False
    if isinstance(tarih, str):
        try:
            tarih = dt.date.fromisoformat(tarih[:10])
        except ValueError:
            return False
    return tarih >= son_2_sezon_baslangic(bugun, takvim_ligi=takvim_ligi) and tarih <= bugun


def _sezon_baslangic_yili(sezon: str) -> int | None:
    s = (sezon or "").strip()
    if _YEAR_RE.match(s):
        return int(s)
    if _SPLIT_RE.match(s):
        return int(re.match(r"^\d{4}", s).group(0))
    return None


def sezon_etiketi_izinli(sezon: str, bugun: dt.date, *, takvim_ligi: bool) -> bool:
    y = _sezon_baslangic_yili(sezon)
    if y is None:
        return False
    lo, hi = izinli_sezon_yillari(bugun, takvim_ligi=takvim_ligi)
    return lo <= y <= hi
