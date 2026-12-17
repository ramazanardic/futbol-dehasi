"""Çevrimiçi milli maç modelleri (GAS, Kalman) için 2020-01-01 başlangıç durumu.

Depo 2020 öncesi maç tutmaz. GAS ve Kalman her maçla durumunu güncelleyen modeller olduğundan, eski geçmişin bütün
etkisi 2019-12-31'deki durumlarında saklıdır: o durumla başlamak, eski maçları yeniden oynatmakla aynı sonucu verir.
Bu modül yalnız o durumu (takım saldırı/savunma, belirsizlik, son maç tarihi, uyarlanan ortalamalar) JSON'a yazar ve
geri yükler; hiçbir maç satırı taşımaz. Durumu ``scripts/milli_baslangic_2020.py kur`` üretir.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd

from quantfoot.models.gas_poisson import GASPoissonModel
from quantfoot.models.kalman import KalmanPoissonModel

VARSAYILAN = Path(__file__).resolve().parents[3] / "data" / "milli_baslangic_2020.json"

# Modelin kurucu ayarları değil, yalnız maçlarla değişen durumu taşınır; ayarlar her zaman çağıranın kurduğu gibi kalır.
_SOZLUKLER = {
    "gas": ("att", "defn", "last_date"),
    "kalman": ("att", "defn", "p_att", "p_def", "last_date", "last_div", "div_mu0", "div_hfa"),
}
_SAYILAR = {"gas": ("mu0", "home_adv"), "kalman": ()}


def _tur(model: Any) -> str:
    if isinstance(model, GASPoissonModel):
        return "gas"
    if isinstance(model, KalmanPoissonModel):
        return "kalman"
    raise TypeError(f"Başlangıç durumu desteklenmeyen model: {type(model).__name__}")


def durum(model: Any) -> dict[str, Any]:
    """Modelin maçlarla değişen durumu, JSON'a yazılabilir biçimde (tarihler ISO gün)."""
    tur = _tur(model)
    out: dict[str, Any] = {}
    for ad in _SOZLUKLER[tur]:
        sozluk = getattr(model, ad)
        out[ad] = {str(k): (pd.Timestamp(v).date().isoformat() if ad == "last_date" else
                            (str(v) if ad == "last_div" else round(float(v), 6)))
                   for k, v in sozluk.items()}
    for ad in _SAYILAR[tur]:
        out[ad] = round(float(getattr(model, ad)), 6)
    return out


def yukle(model: Any, veri: dict[str, Any]) -> Any:
    """``durum`` çıktısını modele yükler (modeli yerinde değiştirir ve döndürür)."""
    tur = _tur(model)
    for ad in _SOZLUKLER[tur]:
        sozluk = veri.get(ad) or {}
        if ad == "last_date":
            setattr(model, ad, {str(k): pd.Timestamp(v) for k, v in sozluk.items()})
        elif ad == "last_div":
            setattr(model, ad, {str(k): str(v) for k, v in sozluk.items()})
        else:
            setattr(model, ad, {str(k): float(v) for k, v in sozluk.items()})
    for ad in _SAYILAR[tur]:
        if ad in veri:
            setattr(model, ad, float(veri[ad]))
    return model


def milli_baslangic_yukle(gas: GASPoissonModel | None = None, kalman: KalmanPoissonModel | None = None,
                          path: Path | None = None) -> bool:
    """``data/milli_baslangic_2020.json`` varsa GAS ve Kalman'ı 2020-01-01 durumuyla başlatır; yüklendiyse True."""
    fp = path if path is not None else VARSAYILAN
    try:
        veri = json.loads(fp.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    if gas is not None and isinstance(veri.get("gas"), dict):
        yukle(gas, veri["gas"])
    if kalman is not None and isinstance(veri.get("kalman"), dict):
        yukle(kalman, veri["kalman"])
    return True
