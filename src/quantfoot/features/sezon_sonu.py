"""Sezon sonu: ligin son üç haftasında piyasa golü az fiyatlıyor (araştırma özelliği, motorda kapalı).

Ölçüm (reports/research/arsiv_hata_taramasi.md, 2020/21-2025/26, sızıntısız): takımların ligde en çok üç maçı
kaldığında KG Var gerçekleşmesi motordan 3,8 puan (z -4,7, altı sezonun altısında aynı yön), 2.5 Üst 2,8 puan
yüksek. Pinnacle kapanış fiyatı da 2.5 Üst'ü bu maçlarda 2,6 puan az fiyatlıyor; sezonun geri kalanında sapma yok.

``pazar_karnesi.py --sezon-sonu`` bu maçlarda KG'yi sızıntısız kaydırır. Tam karnede KG Var log-loss'u anlamlı
iyileşiyor (-12,5 ± 5,9 ×1e-5) ama toplam kazanç anlamlı değil ve birkaç skor pazarı şans payını aşacak kadar
kötüleşiyor; 2.5 Üst'ü kaydıran sürüm de geçmedi (reports/research/sezon_sonu.md). Bu yüzden canlı motor
kullanmıyor; modül ölçüm ve hata taraması içindir.

Kalan maç = ligin bir takım için toplam maç sayısı - takımın bu sezon oynadığı maç (iki takımın küçüğü). Toplam maç
sayısı ligin bir önceki sezonundaki en çok maç ile çift devre (2 x (takım sayısı - 1)) sayısının büyüğüdür
(bölünmeli ve play-off'lu ligler de doğru sayılır). Takvim yılıyla oynayan liglerde sezon yıldır; Arjantin ve
Meksika (her yıl değişen format, iki kısa turnuva) dışarıda.
"""

from __future__ import annotations

import math

import numpy as np
import pandas as pd

KALAN_ESIK = 3  # takımın bu maç dahil en çok bu kadar lig maçı kaldıysa "sezon sonu"
CEKME = 500.0  # küçük örnekte kaydırmayı sıfıra çeken sözde maç sayısı
# Takvim yılıyla oynayan ligler (sezon = yıl); formatı her yıl değişen ya da iki kısa turnuvalı ligler dışarıda
TAKVIM_YILI = frozenset({"BRA", "CHN", "JAP", "NOR", "SWE", "USA", "IRL", "FIN"})
DISARIDA = frozenset({"ARG", "MEX"})


def sezon_anahtari(div: np.ndarray, gun: np.ndarray) -> np.ndarray:
    """Lig sezonu: takvim yılıyla oynayan liglerde yıl, diğerlerinde temmuz-haziran sezonunun başladığı yıl."""
    d = pd.to_datetime(pd.Series(np.asarray(gun).astype(str)), errors="coerce")
    yil = d.dt.year.to_numpy()
    avrupa = np.where(d.dt.month.to_numpy() >= 7, yil, yil - 1)
    takvim = np.isin(np.asarray(div).astype(str), list(TAKVIM_YILI))
    return np.where(takvim, yil, avrupa)


def kalan_mac(div: np.ndarray, gun: np.ndarray, home: np.ndarray, away: np.ndarray) -> np.ndarray:
    """Her maç için iki takımın ligde kalan maç sayısının küçüğü (bu maç dahil). Girdiler aynı uzunlukta diziler,
    lig maçlarının tamamı (sonuçlu); sezon formatı belirsiz liglerde NaN."""
    n = len(div)
    lg = np.asarray(div).astype(str)
    t = pd.DataFrame({"i": np.arange(n), "lg": lg, "s": sezon_anahtari(lg, gun), "gun": np.asarray(gun).astype(str)})
    long = pd.concat([t.assign(team=np.asarray(home).astype(str)), t.assign(team=np.asarray(away).astype(str))])
    long = long.sort_values(["gun", "i"], kind="stable")
    long["gp"] = long.groupby(["lg", "s", "team"]).cumcount()
    en_cok = long.groupby(["lg", "s", "team"]).size().groupby(["lg", "s"]).max()
    takim = long.groupby(["lg", "s"]).team.nunique()
    # Önceki sezonun en çok maçı (bölünmeli/play-off'lu lig) ya da çift devre, hangisi büyükse: arşivin ilk
    # sezonu yarımdır, küçük sayı sezon ortasını "son" gösterirdi.
    toplam = {k: max(int(en_cok.get((k[0], k[1] - 1), 0)), 2 * (int(takim[k]) - 1)) for k in takim.index}
    long["kalan"] = [toplam[(a, b)] - g for a, b, g in zip(long.lg, long.s, long.gp)]
    out = long.groupby("i").kalan.min().reindex(np.arange(n)).to_numpy().astype(float)
    out[np.isin(lg, list(DISARIDA))] = np.nan
    return out


def sezon_sonu_mu(kalan: np.ndarray) -> np.ndarray:
    k = np.asarray(kalan, dtype=float)
    return np.isfinite(k) & (k >= 1) & (k <= KALAN_ESIK)


def kaydir(p_over: np.ndarray, miktar: float) -> np.ndarray:
    p = np.clip(np.asarray(p_over, dtype=float), 1e-6, 1 - 1e-6)
    return 1.0 / (1.0 + np.exp(-(np.log(p / (1 - p)) + miktar)))


def ogren(p_over: np.ndarray, y_over: np.ndarray, cekme: float = CEKME) -> float:
    """Logit kaydırmasının tek Newton adımı (sıfırdan), ``cekme`` sözde maçla sıfıra çekilmiş."""
    p = np.asarray(p_over, dtype=float)
    y = np.asarray(y_over, dtype=float)
    ok = np.isfinite(p) & np.isfinite(y)
    if not ok.any():
        return 0.0
    p, y = p[ok], y[ok]
    v = float((p * (1 - p)).sum()) + cekme * 0.25
    a = float((y - p).sum()) / v if v > 0 else 0.0
    return a if math.isfinite(a) else 0.0
