"""Zaman kapısı: eğitim ve tahmin girdilerinde geleceğe bakma (look-ahead) sızıntısını otomatik durdurur.

İki kural vardır:

* **Eğitim kesimi**: bir modeli ``kesim`` anındaki bir maç için eğitirken kullanılan her satırın tarihi
  ``kesim``'den kesin olarak önce olmalıdır. Aynı gün oynanan maçlar da dışarıda kalır (gün çözünürlüklü
  veride saat bilinmez; aynı günün sonucu tahmin anında bilinmiyor olabilir).
* **Tahmin anı**: bir tahminin girdisi (fiyat, kadro, haber) başlama saatinden en az ``pay_dk`` dakika önce
  alınmış olmalıdır. Varsayılan pay 0'dır (başlamadan önce); şartnamenin T-60 kuralı ``pay_dk=60`` ile denetlenir.

Kapı ihlalde :class:`ZamanSizintisi` (``AssertionError`` alt sınıfı) yükseltir; sessizce düzeltmez, çünkü
sızıntılı bir ölçüm ancak hata ile görünür olur.
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Iterable

import pandas as pd

__all__ = ["ZamanSizintisi", "egitim_kesimi_dogrula", "tahmin_ani_dogrula", "zaman_damgasi"]


class ZamanSizintisi(AssertionError):
    """Eğitim/tahmin girdisi kesim anından sonraya ait."""


def zaman_damgasi(deger: Any) -> pd.Timestamp:
    """Tarih/saat değerini UTC ``Timestamp``'e çevirir; saat dilimsiz değer UTC kabul edilir."""
    ts = pd.Timestamp(deger)
    if pd.isna(ts):
        raise ValueError(f"Geçersiz zaman: {deger!r}")
    return ts.tz_localize("UTC") if ts.tzinfo is None else ts.tz_convert("UTC")


def _tarih_dizisi(tarihler: Iterable[Any]) -> pd.DatetimeIndex:
    idx = pd.DatetimeIndex(pd.to_datetime(list(tarihler)))
    return idx.tz_localize("UTC") if idx.tz is None else idx.tz_convert("UTC")


def egitim_kesimi_dogrula(tarihler: Iterable[Any], kesim: Any, *, etiket: str = "eğitim") -> int:
    """Her eğitim tarihinin ``kesim``'den kesin olarak önce olduğunu doğrular; satır sayısını döner.

    Boş eğitim kümesi geçerlidir (0 döner). Eksik (NaT) tarih sızıntı sayılır: zamanı bilinmeyen satır
    kesimden önce olduğu kanıtlanamaz.
    """
    idx = _tarih_dizisi(tarihler)
    if len(idx) == 0:
        return 0
    if idx.isna().any():
        raise ZamanSizintisi(
            f"{etiket}: {int(idx.isna().sum())} satırın tarihi yok; kesimden önce olduğu kanıtlanamaz."
        )
    sinir = zaman_damgasi(kesim)
    en_gec = idx.max()
    if en_gec >= sinir:
        sayi = int((idx >= sinir).sum())
        raise ZamanSizintisi(
            f"{etiket}: {sayi} satır kesimden ({sinir.isoformat()}) sonra/aynı anda; en geç {en_gec.isoformat()}."
        )
    return len(idx)


def tahmin_ani_dogrula(girdi_ani: Any, baslama: Any, *, pay_dk: float = 0.0, etiket: str = "tahmin") -> float:
    """Girdinin başlama saatinden en az ``pay_dk`` dakika önce alındığını doğrular; kalan dakikayı döner."""
    if pay_dk < 0:
        raise ValueError("pay_dk negatif olamaz.")
    once_dk = (zaman_damgasi(baslama) - zaman_damgasi(girdi_ani)) / dt.timedelta(minutes=1)
    if once_dk < pay_dk or (pay_dk == 0 and once_dk <= 0):
        raise ZamanSizintisi(f"{etiket}: girdi başlamadan {once_dk:.1f} dk önce; en az {pay_dk:g} dk gerekir.")
    return float(once_dk)
