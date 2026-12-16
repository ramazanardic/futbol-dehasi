"""Maç tablolarının katı şeması (Pydantic) ve sıfır gürültü kuralları.

İki tablo için satır şeması vardır:

* :class:`MacSatiri` — ``data/matches.csv`` (Elo/form/istatistik/oran özellikli ana tablo).
* :class:`ArsivMaci` — ``data/arsiv/maclar.csv.gz`` (genişletilmiş sonuç arşivi).

Bir satır şunlardan biri varsa **bozuk** sayılır ve sisteme alınmaz:

* veri başlangıcından (``VERI_BASLANGIC``) önce ya da geçersiz tarih; takım adı boş/``nan``; ev = deplasman,
* eksik, negatif, 15'ten büyük ya da sonuç koduyla çelişen skor; ilk yarı skoru maç sonundan büyük,
* isabetli şut toplam şuttan fazla; şut/korner/kart negatif,
* 1X2 oranı 1,01 altı ya da toplam marjı %97–%125 dışında (bayat/karışık fiyat).

Tabloda aynı maç (anahtar) iki kez geçerse **mükerrer** sayılır. ``tablo_hatalari`` hepsini satır numarasıyla
raporlar; ``tests/test_sema.py`` izlenen dosyalarda sıfır hata bekler, ``load_matches`` bozuk satırı atar.
"""

from __future__ import annotations

import datetime as dt
import math
from typing import TYPE_CHECKING, Any, Iterable, Literal, Mapping

from pydantic import BaseModel, ConfigDict, ValidationError, field_validator, model_validator

from quantfoot.data.veri_kesimi import satir_tutulur

if TYPE_CHECKING:
    import pandas as pd

__all__ = ["ArsivMaci", "MacSatiri", "MAX_GOL", "gecersiz_mac_maskesi", "satir_hatasi", "tablo_hatalari"]

MAX_GOL = 15
MARJ_ARALIGI = (0.97, 1.25)
_GECERSIZ_AD = {"", "nan", "none", "null", "<na>"}


def _bos(v: Any) -> bool:
    return v is None or (isinstance(v, float) and math.isnan(v)) or (isinstance(v, str) and v.strip() == "")


def _sayi(v: Any) -> float | None:
    if _bos(v):
        return None
    x = float(v)
    if not math.isfinite(x):
        raise ValueError("sonlu sayı değil")
    return x


def _gol(v: Any, alan: str) -> int:
    x = _sayi(v)
    if x is None:
        raise ValueError(f"{alan} eksik")
    if x < 0 or x > MAX_GOL or x != int(x):
        raise ValueError(f"{alan} geçersiz: {v!r}")
    return int(x)


def _ad(v: Any) -> str:
    s = "" if _bos(v) else str(v).strip()
    if s.casefold() in _GECERSIZ_AD:
        raise ValueError("takım adı boş")
    return s


class _Taban(BaseModel):
    model_config = ConfigDict(extra="ignore", frozen=True)


class MacSatiri(_Taban):
    Division: str
    MatchDate: dt.date
    HomeTeam: str
    AwayTeam: str
    FTHome: int
    FTAway: int
    FTResult: Literal["H", "D", "A"]
    HTHome: int | None = None
    HTAway: int | None = None
    HomeShots: float | None = None
    AwayShots: float | None = None
    HomeTarget: float | None = None
    AwayTarget: float | None = None
    HomeCorners: float | None = None
    AwayCorners: float | None = None
    HomeYellow: float | None = None
    AwayYellow: float | None = None
    HomeRed: float | None = None
    AwayRed: float | None = None
    OddHome: float | None = None
    OddDraw: float | None = None
    OddAway: float | None = None

    @field_validator("Division", mode="before")
    @classmethod
    def _lig(cls, v: Any) -> str:
        if _bos(v):
            raise ValueError("lig eksik")
        return str(v).strip()

    @field_validator("HomeTeam", "AwayTeam", mode="before")
    @classmethod
    def _takim(cls, v: Any) -> str:
        return _ad(v)

    @field_validator("MatchDate", mode="before")
    @classmethod
    def _tarih(cls, v: Any) -> dt.date:
        s = str(v or "")[:10]
        if not satir_tutulur(s):
            raise ValueError(f"tarih veri başlangıcından önce ya da geçersiz: {v!r}")
        return dt.date.fromisoformat(s)

    @field_validator("FTHome", "FTAway", mode="before")
    @classmethod
    def _ms(cls, v: Any, info) -> int:
        return _gol(v, info.field_name)

    @field_validator("HTHome", "HTAway", mode="before")
    @classmethod
    def _iy(cls, v: Any, info) -> int | None:
        return None if _bos(v) else _gol(v, info.field_name)

    @field_validator("FTResult", mode="before")
    @classmethod
    def _sonuc(cls, v: Any) -> Any:
        return None if _bos(v) else str(v).strip()

    @field_validator("HomeShots", "AwayShots", "HomeTarget", "AwayTarget", "HomeCorners", "AwayCorners",
                     "HomeYellow", "AwayYellow", "HomeRed", "AwayRed", "OddHome", "OddDraw", "OddAway", mode="before")
    @classmethod
    def _istatistik(cls, v: Any, info) -> float | None:
        x = _sayi(v)
        if x is not None and x < 0:
            raise ValueError(f"{info.field_name} negatif")
        return x

    @model_validator(mode="after")
    def _tutarlilik(self) -> "MacSatiri":
        if self.HomeTeam.casefold() == self.AwayTeam.casefold():
            raise ValueError("ev sahibi ile deplasman aynı")
        beklenen = "H" if self.FTHome > self.FTAway else "A" if self.FTHome < self.FTAway else "D"
        if self.FTResult != beklenen:
            raise ValueError(f"FTResult {self.FTResult} skorla ({self.FTHome}-{self.FTAway}) çelişiyor")
        if (self.HTHome is None) != (self.HTAway is None):
            raise ValueError("ilk yarı skoru yarım")
        if self.HTHome is not None and (self.HTHome > self.FTHome or self.HTAway > self.FTAway):
            raise ValueError("ilk yarı skoru maç sonundan büyük")
        for sut, isabet in ((self.HomeShots, self.HomeTarget), (self.AwayShots, self.AwayTarget)):
            if sut is not None and isabet is not None and isabet > sut:
                raise ValueError("isabetli şut toplam şuttan fazla")
        oranlar = (self.OddHome, self.OddDraw, self.OddAway)
        if all(o is not None for o in oranlar):
            if min(oranlar) < 1.01:
                raise ValueError("1X2 oranı 1,01 altında")
            marj = sum(1.0 / o for o in oranlar)
            if not MARJ_ARALIGI[0] <= marj <= MARJ_ARALIGI[1]:
                raise ValueError(f"1X2 marjı bozuk ({marj:.3f})")
        return self


class ArsivMaci(_Taban):
    tarih: dt.date | None = None
    sezon: str
    yarisma: str
    ev: str
    dep: str
    hg: int
    ag: int
    iy_ev: int | None = None
    iy_dep: int | None = None
    durum: Literal["FT", "AET", "PEN"]
    kaynak: str

    @field_validator("ev", "dep", mode="before")
    @classmethod
    def _takim(cls, v: Any) -> str:
        return _ad(v)

    @field_validator("sezon", "yarisma", "kaynak", mode="before")
    @classmethod
    def _zorunlu(cls, v: Any, info) -> str:
        if _bos(v):
            raise ValueError(f"{info.field_name} eksik")
        return str(v).strip()

    @field_validator("tarih", mode="before")
    @classmethod
    def _tarih(cls, v: Any) -> dt.date | None:
        return None if _bos(v) else dt.date.fromisoformat(str(v)[:10])

    @field_validator("hg", "ag", mode="before")
    @classmethod
    def _ms(cls, v: Any, info) -> int:
        return _gol(v, info.field_name)

    @field_validator("iy_ev", "iy_dep", mode="before")
    @classmethod
    def _iy(cls, v: Any, info) -> int | None:
        return None if _bos(v) else _gol(v, info.field_name)

    @model_validator(mode="after")
    def _tutarlilik(self) -> "ArsivMaci":
        if not satir_tutulur(self.tarih.isoformat() if self.tarih else None, self.sezon):
            raise ValueError("veri başlangıcından önce ya da zamanı belirsiz")
        if self.ev.casefold() == self.dep.casefold():
            raise ValueError("ev sahibi ile deplasman aynı")
        if (self.iy_ev is None) != (self.iy_dep is None):
            raise ValueError("ilk yarı skoru yarım")
        if self.iy_ev is not None and (self.iy_ev > self.hg or self.iy_dep > self.ag):
            raise ValueError("ilk yarı skoru maç sonundan büyük")
        return self


ANAHTARLAR: dict[type[_Taban], tuple[str, ...]] = {
    MacSatiri: ("Division", "MatchDate", "HomeTeam", "AwayTeam"),
    ArsivMaci: ("tarih", "ev", "dep"),
}


def satir_hatasi(model: type[_Taban], satir: Mapping[str, Any]) -> str | None:
    """Satır geçerliyse ``None``; değilse ilk hatanın kısa açıklaması."""
    try:
        model.model_validate(dict(satir))
    except ValidationError as exc:
        err = exc.errors()[0]
        yer = ".".join(str(x) for x in err.get("loc", ())) or "satır"
        return f"{yer}: {err.get('msg', 'geçersiz')}"
    return None


def tablo_hatalari(model: type[_Taban], satirlar: Iterable[Mapping[str, Any]], *, en_fazla: int = 50) -> dict:
    """Bütün tabloyu doğrular: bozuk satırlar ve mükerrer anahtarlar (tarihsiz arşiv satırı anahtarsızdır)."""
    anahtar = ANAHTARLAR[model]
    gorulen: dict[tuple, int] = {}
    bozuk: list[tuple[int, str]] = []
    mukerrer: list[tuple[int, int]] = []
    n = 0
    for i, satir in enumerate(satirlar):
        n += 1
        if (hata := satir_hatasi(model, satir)) is not None:
            bozuk.append((i, hata))
            continue
        k = tuple(str(satir.get(a) or "").strip().casefold() for a in anahtar)
        if not k[0]:
            continue
        if k in gorulen:
            mukerrer.append((gorulen[k], i))
        else:
            gorulen[k] = i
    return {"satir": n, "bozuk": len(bozuk), "mukerrer": len(mukerrer),
            "bozuk_ornek": bozuk[:en_fazla], "mukerrer_ornek": mukerrer[:en_fazla]}


def gecersiz_mac_maskesi(df: "pd.DataFrame") -> "pd.Series":
    """``MacSatiri`` kurallarının vektörel hâli (yükleyicide satır satır Pydantic çok yavaş): True = bozuk satır.

    ``tests/test_sema.py`` bu maskenin Pydantic şemasıyla aynı satırları işaretlediğini sınar.
    """
    import numpy as np
    import pandas as pd

    def num(col: str) -> pd.Series:
        return pd.to_numeric(df[col], errors="coerce") if col in df else pd.Series(np.nan, index=df.index)

    def ad_bos(col: str) -> pd.Series:
        s = df[col].astype("string").str.strip().str.casefold() if col in df else pd.Series(pd.NA, index=df.index)
        return s.isna() | s.isin(list(_GECERSIZ_AD))

    fh, fa, hh, ha = num("FTHome"), num("FTAway"), num("HTHome"), num("HTAway")
    tarih = pd.to_datetime(df["MatchDate"], errors="coerce")
    from quantfoot.data.veri_kesimi import kesim_tarihi

    bozuk = tarih.isna() | (tarih < kesim_tarihi()) | ad_bos("HomeTeam") | ad_bos("AwayTeam") | ad_bos("Division")
    bozuk |= df["HomeTeam"].astype(str).str.strip().str.casefold() == df["AwayTeam"].astype(str).str.strip().str.casefold()
    for g in (fh, fa):
        bozuk |= g.isna() | (g < 0) | (g > MAX_GOL) | (g % 1 != 0)
    for g in (hh, ha):
        bozuk |= g.notna() & ((g < 0) | (g > MAX_GOL) | (g % 1 != 0))
    bozuk |= hh.isna() != ha.isna()
    bozuk |= (hh > fh) | (ha > fa)
    beklenen = np.where(fh > fa, "H", np.where(fh < fa, "A", "D"))
    bozuk |= df["FTResult"].astype("string").str.strip().fillna("") != beklenen
    for col in ("HomeShots", "AwayShots", "HomeTarget", "AwayTarget", "HomeCorners", "AwayCorners",
                "HomeYellow", "AwayYellow", "HomeRed", "AwayRed", "OddHome", "OddDraw", "OddAway"):
        bozuk |= num(col) < 0
    bozuk |= (num("HomeTarget") > num("HomeShots")) | (num("AwayTarget") > num("AwayShots"))
    o1, ox, o2 = num("OddHome"), num("OddDraw"), num("OddAway")
    tam = o1.notna() & ox.notna() & o2.notna()
    marj = 1 / o1 + 1 / ox + 1 / o2
    bozuk |= tam & ((np.minimum(np.minimum(o1, ox), o2) < 1.01) | (marj < MARJ_ARALIGI[0]) | (marj > MARJ_ARALIGI[1]))
    return bozuk.fillna(True).astype(bool)
