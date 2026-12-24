"""Fiyatı olmayan maçın gol beklentisi: doğrusal Poisson tabanı + LightGBM düzeltmesi.

``LigDurumu`` bir ligin maçlarını sırayla işler ve bir maçın girdilerini yalnız o ana kadar eklenenlerden üretir;
eğitim (``scripts/ilk_motor_gol.py``) ile canlı tahmin aynı sınıfı kullanır. Takımların geçmiş maçlarındaki piyasa
fiyatları da güç puanına çevrilir: bugünkü maçın fiyatı olmasa da önceki fiyatların bilgisi kullanılır.
"""

from __future__ import annotations

from collections import defaultdict
import datetime as dt
from functools import lru_cache
import json
import math
from pathlib import Path

import numpy as np

from quantfoot.data import engine_archive as ea
from quantfoot.models.kapanis_motoru import _AWAY, _BTTS, _DRAW, _HOME, _A, _H, devig_power_batch, implied_over25

MODEL = Path(__file__).resolve().parents[3] / "data" / "calibration" / "ilk_motor_duzeltme.txt"
SEVIYE = Path(__file__).resolve().parents[3] / "data" / "calibration" / "ilk_motor_seviye.json"
SEVIYE_GUN = 30  # güncel gol seviyesi: son bu kadar günde bütün liglerde atılan / beklenen gol
SEVIYE_ON = 200.0  # az maçta oranı 1'e çeken ön gol
SEVIYE_TAZE = 10  # bundan eski seviye dosyası kullanılmaz
HIZ = (0.02, 0.06)  # sonuçtan öğrenen iki güç puanının adımı
EN_AZ_FIYAT = 4
_TAKIM = ("n", "dinlen", "g5", "y5", "p5", "g12", "y12", "p12", "g50", "y50", "p50", "gy", "yy", "py", "elo", "rakip")
GIRDILER = (*(f"x{i}" for i in range(6)), "lig_n", "lig_x", "lig_kg", "r0", "r1", "q0", "q1",
            *(f"k_{t}" for t in _TAKIM), *(f"z_{t}" for t in _TAKIM), "ev", "fiyat_kendi", "fiyat_rakip")

_TOPLAM = np.linspace(0.3, 8.0, 155)
_FARK = np.linspace(-1.0, 1.0, 201)


@lru_cache(maxsize=1)
def _ters_tablo() -> tuple[np.ndarray, np.ndarray]:
    """(toplam gol → 2,5 Üst, [toplam, MS1−MS2 farkı] → evin gol payı); bağımsız Poisson."""
    k = np.arange(16)
    olgu = np.array([math.factorial(int(i)) for i in k], dtype=float)
    pay = np.linspace(0.005, 0.995, 199)
    ust = 1 - np.exp(-_TOPLAM) * (1 + _TOPLAM + _TOPLAM**2 / 2)
    ters = np.empty((len(_TOPLAM), len(_FARK)))
    isaret = np.sign(k[:, None] - k[None, :])
    for i, t in enumerate(_TOPLAM):
        ev, dep = (np.exp(-r)[:, None] * r[:, None] ** k / olgu for r in (t * pay, t * (1 - pay)))
        ters[i] = np.interp(_FARK, np.einsum("ni,ij,nj->n", ev, isaret, dep), pay)
    return ust, ters


def fiyattan_gol(oran_1x2, oran_ust_alt) -> np.ndarray:
    """Ondalık oran satırlarından ([1,X,2], [2.5 Üst, 2.5 Alt]) piyasanın (ev, deplasman) gol beklentisi; yoksa NaN."""
    p = devig_power_batch(oran_1x2)
    u = devig_power_batch(oran_ust_alt)[:, 0]
    out = np.full((len(p), 2), np.nan)
    ok = np.isfinite(p).all(axis=1)
    if not ok.any():
        return out
    p, u = p[ok], u[ok]
    ust, ters = _ters_tablo()
    t = np.interp(np.where(np.isfinite(u), u, implied_over25(p)), ust, _TOPLAM)
    i = (t - _TOPLAM[0]) / (_TOPLAM[1] - _TOPLAM[0])
    j = (p[:, 0] - p[:, 2] - _FARK[0]) / (_FARK[1] - _FARK[0])
    i0, j0 = np.minimum(i.astype(int), len(_TOPLAM) - 2), np.minimum(j.astype(int), len(_FARK) - 2)
    a, b = i - i0, j - j0
    s = ((1 - a) * ((1 - b) * ters[i0, j0] + b * ters[i0, j0 + 1])
         + a * ((1 - b) * ters[i0 + 1, j0] + b * ters[i0 + 1, j0 + 1]))
    out[ok] = np.column_stack([t * s, t * (1 - s)])
    return out


class LigDurumu:
    """Bir ligin o ana kadarki durumu. Aynı günün maçları için önce ``girdi``, sonra ``ekle`` çağrılır."""

    def __init__(self) -> None:
        self.lig: list[tuple] = []
        self.oyun: dict = defaultdict(list)
        self.saha: dict = defaultdict(list)  # (takım, evde mi) -> (atılan, yenilen)
        self.rakip: dict = defaultdict(list)
        self.elo: dict = defaultdict(float)
        self.guc = [(defaultdict(float), defaultdict(float), [0.35, 0.1]) for _ in HIZ]
        self.fiyat = (defaultdict(float), defaultdict(float), [0.35, 0.1])
        self.fiyat_n: dict = defaultdict(int)

    @staticmethod
    def _beklenen(guc, ev, dep) -> tuple[float, float]:
        hucum, savunma, mu = guc
        return mu[0] + hucum[ev] - savunma[dep], mu[1] + hucum[dep] - savunma[ev]

    def ekle(self, gun, ev, dep, hg, ag, fiyat_ev=math.nan, fiyat_dep=math.nan) -> None:
        self.lig.append((gun, hg, ag))
        self.oyun[ev].append((gun, hg, ag))
        self.oyun[dep].append((gun, ag, hg))
        self.saha[ev, True].append((hg, ag))
        self.saha[dep, False].append((ag, hg))
        self.rakip[ev].append(self.elo[dep])
        self.rakip[dep].append(self.elo[ev])
        for hiz, guc in zip(HIZ, self.guc, strict=True):
            be, bd = self._beklenen(guc, ev, dep)
            he, hd = min(hg, 5) - math.exp(min(1.6, be)), min(ag, 5) - math.exp(min(1.6, bd))
            self._ilerlet(guc, ev, dep, he, hd, hiz, hiz, 0.004)
        ea.elo_ekle(self.elo, ev, dep, hg, ag)
        if fiyat_ev == fiyat_ev and fiyat_dep == fiyat_dep:
            be, bd = self._beklenen(self.fiyat, ev, dep)
            ke, kd = (max(0.12, 0.5 / (1 + self.fiyat_n[t])) for t in (ev, dep))
            self._ilerlet(self.fiyat, ev, dep, math.log(fiyat_ev) - be, math.log(fiyat_dep) - bd, ke, kd, 0.01)
            self.fiyat_n[ev] += 1
            self.fiyat_n[dep] += 1

    @staticmethod
    def _ilerlet(guc, ev, dep, he, hd, ke, kd, kmu) -> None:
        hucum, savunma, mu = guc
        hucum[ev] += ke * he
        savunma[dep] -= kd * he
        hucum[dep] += kd * hd
        savunma[ev] -= ke * hd
        mu[0] += kmu * he
        mu[1] += kmu * hd

    def _takim(self, takim, evde, gun) -> list[float]:
        oyun = self.oyun[takim]

        def ort(g):
            if not g:
                return math.nan, math.nan, math.nan
            n = len(g)
            return (sum(x[-2] for x in g) / n, sum(x[-1] for x in g) / n,
                    sum(3 * (x[-2] > x[-1]) + (x[-2] == x[-1]) for x in g) / n)

        rakip = self.rakip[takim][-10:]
        return [min(len(oyun), 50), min((gun - oyun[-1][0]).days, 60), *ort(oyun[-5:]), *ort(oyun[-12:]),
                *ort(oyun[-50:]), *ort(self.saha[takim, evde][-12:]), self.elo[takim] / 400,
                sum(rakip) / len(rakip) / 400]

    def girdi(self, ev, dep, gun):
        """((ev tabanı, dep tabanı), 2 × ``GIRDILER`` satırı); iki takımdan birinin geçmişi yetersizse ``None``."""
        lig = self.lig[-400:]
        x = ea.gol_girdileri(self.oyun[ev][-25:], self.oyun[dep][-25:], lig, gun, self.elo[ev] - self.elo[dep])
        if x is None:
            return None
        n = len(lig)
        ortak = [n, sum(m[1] == m[2] for m in lig) / n, sum(m[1] > 0 and m[2] > 0 for m in lig) / n]
        ge, gd = zip(*(self._beklenen(g, ev, dep) for g in self.guc), strict=True)
        fe, fd = (self._beklenen(self.fiyat, ev, dep) if min(self.fiyat_n[ev], self.fiyat_n[dep]) >= EN_AZ_FIYAT
                  else (math.nan, math.nan))
        te, td = self._takim(ev, True, gun), self._takim(dep, False, gun)
        return x, ([*x[0], *ortak, *ge, *gd, *te, *td, 1, fe, fd], [*x[1], *ortak, *gd, *ge, *td, *te, 0, fd, fe])


@lru_cache(maxsize=1)
def _duzeltici():
    """LightGBM düzeltmesi; kütüphane ya da dosya yoksa ``None`` (yalnız doğrusal taban kullanılır)."""
    try:
        import lightgbm as lgb
    except ImportError:
        return None
    if not MODEL.exists():
        return None
    return lgb.Booster(model_str=MODEL.read_text(encoding="utf-8"))


def beklenti(girdi) -> tuple[float, float]:
    """``LigDurumu.girdi`` çıktısından canlı (ev, deplasman) gol beklentisi."""
    taban = np.array([ea.gol_beklentisi(k, x) for k, x in zip(ea._gol_katsayilari(), girdi[0], strict=True)])
    model = _duzeltici()
    if model is not None:
        taban = duzelt(taban, model.predict(np.array(girdi[1], dtype=float), raw_score=True, num_threads=1))
    return float(taban[0]), float(taban[1])


def duzelt(taban, ham) -> np.ndarray:
    return np.clip(taban * np.exp(ham), ea.GOL_ALT, ea.GOL_UST)


def seviye_orani(gercek, beklenen):
    """log(atılan / beklenen gol); az maçta 0'a çekilir."""
    return np.log((np.asarray(gercek, dtype=float) + SEVIYE_ON) / (np.asarray(beklenen, dtype=float) + SEVIYE_ON))


@lru_cache(maxsize=1)
def _duzeltme_katsayilari() -> tuple[tuple[float, float], tuple[float, float]] | None:
    d = json.loads(ea.GOL_KATSAYI.read_text(encoding="utf-8"))
    return (tuple(d["seviye"]), tuple(d["kg"])) if "seviye" in d and "kg" in d else None


@lru_cache(maxsize=1)
def _seviye_dosyasi() -> dict:
    try:
        return json.loads(SEVIYE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def seviye_carpani(gun: dt.date) -> float:
    """Maç gününün gol beklentisi çarpanı; güncel seviye bilinmiyorsa 1 (geçmişe dönük ölçümde de 1)."""
    d, k = _seviye_dosyasi(), _duzeltme_katsayilari()
    try:
        yas = (gun - dt.date.fromisoformat(d["gun"])).days
        x = float(seviye_orani(d["gercek"], d["beklenen"]))
    except (KeyError, TypeError, ValueError):
        return 1.0
    if k is None or not 0 <= yas <= SEVIYE_TAZE:
        return 1.0
    return float(np.clip(math.exp(k[0][0] + k[0][1] * x), 0.85, 1.15))


def kg_duzelt(tablo: np.ndarray, katsayi=None) -> np.ndarray:
    """Skor tablolarında KG Var olasılığını ölçülen düzeye getirir (``logit p' = a + b·logit p``).

    Kütle yalnız aynı MS sonucu ve aynı 1,5/2,5 Alt/Üst tarafındaki skorlar arasında taşınır; bu pazarlar değişmez.
    """
    k = katsayi or (_duzeltme_katsayilari() or (None, None))[1]
    m = np.asarray(tablo, dtype=float)
    if k is None:
        return m
    gol = _H + _A
    sinif = [s & u for s in (_HOME, _DRAW, _AWAY) for u in (gol < 2, gol == 2, gol > 2)]
    var = np.stack([(m * (c & _BTTS)).sum(axis=(1, 2)) for c in sinif], 1)
    yok = np.stack([(m * (c & ~_BTTS)).sum(axis=(1, 2)) for c in sinif], 1)
    p = np.clip(var.sum(1), 1e-6, 1 - 1e-6)
    hedef = 1 / (1 + np.exp(-(k[0] + k[1] * np.log(p / (1 - p)))))
    top = var + yok

    def yeni_var(t):  # sınıf içinde KG Var kütlesinin bahis oranı e^t ile çarpılır
        a = var * np.exp(t)[:, None]
        return top * a / np.maximum(a + yok, 1e-300)

    alt, us = np.full(len(m), -3.0), np.full(len(m), 3.0)
    for _ in range(40):
        orta = (alt + us) / 2
        az = yeni_var(orta).sum(1) < hedef
        alt, us = np.where(az, orta, alt), np.where(az, us, orta)
    v = yeni_var((alt + us) / 2)
    out = np.zeros_like(m)
    for i, c in enumerate(sinif):
        for maske, eski, yeni in ((c & _BTTS, var[:, i], v[:, i]), (c & ~_BTTS, yok[:, i], top[:, i] - v[:, i])):
            out += m * maske * (yeni / np.maximum(eski, 1e-300))[:, None, None]
    return out
