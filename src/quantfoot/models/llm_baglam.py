"""Yapay zekâ (LLM) bağlam ve risk katmanı (Faz 6, Katman 4): sınırlı düzeltme ve PAS bayrağı.

Araştırma ajanı (Claude, Codex, Gemini ya da elle çalışan kişi) sayısal modelin göremediği bilgileri — son dakika
kadro krizi, teknik direktör değişikliği, iç karışıklık, maç önü haberi — ``BaglamRaporu`` JSON şemasıyla verir.

Kural: ajan olasılığı keyfi ezemez.

* Her faktörün kaynağı (URL) ve yayın zamanı zorunludur; maçtan 60 dakika sonra yayımlanmış ya da kaynaksız faktör
  yok sayılır (T-60).
* Faktör başına log-odds kayması ``0,04 × şiddet`` (şiddet 0–3); toplam kayma ``±MAX_KAYMA`` ile, her olasılığın
  değişimi ``±MAX_FARK`` (3 puan) ile sınırlıdır. Bu, sınırlı bir Bayesçi ön bilgi düzeltmesidir.
* ``no_bet`` ya da yüksek risk, olasılığı değiştirmez; yalnız güven kademesini PAS yapar.
"""

from __future__ import annotations

import datetime as dt
import math
from typing import Literal

from pydantic import BaseModel, Field, field_validator

__all__ = ["MAX_FARK", "MAX_KAYMA", "BaglamFaktoru", "BaglamRaporu", "sinirli_duzeltme"]

MAX_KAYMA = 0.15
MAX_FARK = 0.03
BIRIM = 0.04


class BaglamFaktoru(BaseModel):
    tur: Literal["kadro_krizi", "teknik_direktor", "ic_karisiklik", "motivasyon", "hava_zemin", "diger"]
    etkilenen: Literal["ev", "dep", "gol"]
    yon: Literal[1, -1] = Field(description="+1: etkilenen tarafın lehine / gol artar; -1: aleyhine / gol azalır")
    siddet: int = Field(ge=0, le=3)
    kaynak_url: str
    kaynak_zamani: dt.datetime
    aciklama: str = ""

    @field_validator("kaynak_url")
    @classmethod
    def _url(cls, v: str) -> str:
        if not v.startswith(("http://", "https://")):
            raise ValueError("kaynak URL'si http(s) olmalı")
        return v


class BaglamRaporu(BaseModel):
    mac: str
    faktorler: list[BaglamFaktoru] = []
    risk: Literal["dusuk", "orta", "yuksek"] = "dusuk"
    no_bet: bool = False
    gerekce: str = ""


def _logit(p: float) -> float:
    p = min(max(p, 1e-6), 1 - 1e-6)
    return math.log(p / (1 - p))


def _sinirla(yeni: list[float], eski: list[float]) -> list[float]:
    """Her olasılığın değişimi ``MAX_FARK`` içinde kalacak kadar eskiye doğru karıştırır."""
    fark = max(abs(a - b) for a, b in zip(yeni, eski, strict=True))
    if fark <= MAX_FARK:
        return yeni
    w = MAX_FARK / fark
    return [b + w * (a - b) for a, b in zip(yeni, eski, strict=True)]


def sinirli_duzeltme(p1x2: tuple[float, float, float], p_ust25: float | None, rapor: BaglamRaporu,
                     baslama: dt.datetime) -> dict:
    """Dönüş: ``{"p1x2", "p_ust25", "kullanilan", "yok_sayilan", "pas", "kayma_taraf", "kayma_gol"}``."""
    sinir = baslama - dt.timedelta(minutes=60)
    kullanilan, yok = [], []
    taraf = gol = 0.0
    for f in rapor.faktorler:
        zaman = f.kaynak_zamani if f.kaynak_zamani.tzinfo else f.kaynak_zamani.replace(tzinfo=dt.timezone.utc)
        sinir_tz = sinir if sinir.tzinfo else sinir.replace(tzinfo=dt.timezone.utc)
        if zaman > sinir_tz:
            yok.append(f)
            continue
        kullanilan.append(f)
        s = BIRIM * f.siddet * f.yon
        if f.etkilenen == "ev":
            taraf += s
        elif f.etkilenen == "dep":
            taraf -= s
        else:
            gol += s
    taraf = max(-MAX_KAYMA, min(MAX_KAYMA, taraf))
    gol = max(-MAX_KAYMA, min(MAX_KAYMA, gol))
    h, d, a = p1x2
    yh, ya = h * math.exp(taraf / 2), a * math.exp(-taraf / 2)
    z = yh + d + ya
    yeni = _sinirla([yh / z, d / z, ya / z], [h, d, a])
    yeni_ust = None
    if p_ust25 is not None:
        u = 1 / (1 + math.exp(-(_logit(p_ust25) + gol)))
        yeni_ust = _sinirla([u], [p_ust25])[0]
    return {"p1x2": tuple(yeni), "p_ust25": yeni_ust, "kullanilan": kullanilan, "yok_sayilan": yok,
            "pas": bool(rapor.no_bet or rapor.risk == "yuksek"), "kayma_taraf": taraf, "kayma_gol": gol}
