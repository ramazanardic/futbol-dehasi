"""Zamana sadık maç özellik katmanı (Faz 5): tek geçiş, gün kapanışlı, canlı ve geçmiş için aynı kod.

Bir maçın özellikleri yalnız **o günden önce** biten maçlardan hesaplanır: bir günün bütün maçlarının özellikleri
çıkarılır, sonuçlar ancak gün bitince duruma eklenir (aynı gün sızıntısı yok). Canlı tahmin aynı ``OzellikDurumu``
nesnesinin ``ozellik`` yöntemini kullanır, böylece eğitim ile üretim arasında kayma olmaz.

Katmanlar (sütun ön ekleri):

1. ``gc_`` Dinamik güç: lig kademesi ve ev avantajı ayarlı Elo, Pi, Glicko-2 (belirsizlik dahil); hücum/savunma
   katsayısı (lig ortalamasına göre zaman ağırlıklı gol oranı).
2. ``fm_`` Zaman ağırlıklı form: son 3/5/10/20 maç, ağırlık ``0,85^i``; gol, şut vekili xG (``0,30·isabetli +
   0,035·isabetsiz``; ölçülmüş xG değildir), isabetli şut, korner üretim/izin, tempo (iki takımın toplam şutu),
   faul (pres vekili), puan. İç saha formu ev sahibi, dış saha formu deplasman için ayrıca.
   Favori yanılgısına karşı: güçlü rakibe (Elo'su yüksek) karşı yenilen gol ve izin verilen isabetli şut, iki
   takım için de simetrik hesaplanır.
3. ``yr_`` Yarı tempo profili: 1. ve 2. yarı attığı/yediği gol (2. yarıya 1. yarı golleri katılmaz), ilk 15
   dakika ve son 15 dakika gol oranı (gol dakikası verisi eşleşen maçlarda; yoksa boş).
4. ``lg_`` Lig, motivasyon, yorgunluk: puan sırası, maç başı puan, lidere / ilk 4'e / düşme hattına uzaklık
   (kalan maçın 3 katına bölünmüş), sezon ilerlemesi, hedefsizlik bayrağı; son 7/14 günde maç sayısı ve dinlenme
   günü (kupa ve Avrupa maçları dahil, ``arsiv/maclar``).
5. ``kh_`` Kadro, hakem, hava: geçmiş arşivde yok; canlı tahminde ``canli`` sözlüğüyle doldurulur. Geçmişte boş
   kalır; bu yüzden olasılığa model içinden değil Faz 6'nın sınırlı düzeltme katmanından etki eder.
6. ``pz_`` Piyasa: açılış (Pinnacle, yoksa ortalama) 1X2 ve 2,5 fiyatının power yöntemiyle marjsız olasılığı.
   ``pz_kp_`` (kapanış) ve ``pz_hareket_`` (kapanış − açılış) T-60 kuralını ihlal eder; ``T60_DISI`` kümesindedir
   ve T-60 özellik setine girmez.

Bulunamayan değer ``NaN`` kalır, uydurulmaz. Yolculuk mesafesi ve derbi bilgisi arşivde olmadığından yoktur.
"""

from __future__ import annotations

from bisect import bisect_left
from collections import defaultdict, deque
from functools import partial
from dataclasses import dataclass, field
import math
from typing import Any, Iterable, Mapping

import numpy as np
import pandas as pd

from quantfoot.models.glicko2 import FootballGlicko2
from quantfoot.models.kapanis_motoru import devig_power_batch
from quantfoot.models.ratings import CausalRatingEngine

__all__ = [
    "CANLI_ALANLAR",
    "KATMANLAR",
    "T60_DISI",
    "OzellikDurumu",
    "katman_sutunlari",
    "ozellik_tablosu",
    "sezon_kimligi",
    "t60_sutunlari",
    "takim_eslemesi",
    "takvim_yili_ligleri",
]

PENCERELER = (3, 5, 10, 20)
AZALMA = 0.85
TAM_STAT = ("gf", "ga", "xgf", "xga", "sotf", "sota", "cf", "ca", "tempo", "faul", "pts")
KISA_STAT = ("gf", "ga", "pts")
YARI_STAT = ("ht_gf", "ht_ga", "h2_gf", "h2_ga", "erken_gf", "erken_ga", "gec_gf", "gec_ga")
CANLI_ALANLAR = ("kh_eksik_kilit_ev", "kh_eksik_kilit_dep", "kh_hakem_kart_ort", "kh_hakem_penalti_ort",
                 "kh_yagis_mm", "kh_ruzgar_kmh")
KATMANLAR = {"guc": "gc_", "form": "fm_", "yari": "yr_", "lig": "lg_", "kadro_hakem_hava": "kh_", "piyasa": "pz_"}
T60_DISI_ONEK = ("pz_kp_", "pz_hareket_")


def katman_sutunlari(sutunlar: Iterable[str], katman: str) -> list[str]:
    onek = KATMANLAR[katman]
    return [c for c in sutunlar if c.startswith(onek)]


def t60_sutunlari(sutunlar: Iterable[str]) -> list[str]:
    """Maçtan 60 dakika önce bilinebilen özellik sütunları (kapanış fiyatı ve hareketi hariç)."""
    return [c for c in sutunlar if c[:3] in {v for v in KATMANLAR.values()} and not c.startswith(T60_DISI_ONEK)]


T60_DISI = T60_DISI_ONEK


def takvim_yili_ligleri(maclar: pd.DataFrame, esik: float = 0.10) -> set[str]:
    """Aralık–şubat maç payı ``esik`` altındaki ligler (İskandinav, Brezilya...) takvim yılı sezonu oynar."""
    ay = pd.to_datetime(maclar["MatchDate"]).dt.month
    kis = ay.isin([12, 1, 2]).groupby(maclar["Division"]).mean()
    return set(kis[kis < esik].index)


def sezon_kimligi(lig: str, tarih: pd.Timestamp, takvim: set[str]) -> int:
    if lig in takvim:
        return int(tarih.year)
    return int(tarih.year if tarih.month >= 7 else tarih.year - 1)


def takim_eslemesi(maclar: pd.DataFrame, diger: pd.DataFrame, *, tarih: str, ev: str, dep: str, hg: str, ag: str,
                   esik: float = 0.6, en_az_oy: int = 2) -> dict[tuple[str, str], str]:
    """``(lig, takım)`` → diğer veri setindeki takım adı; aynı gün ve aynı skorlu maçlarda isim benzerliği oylaması."""
    from quantfoot.data.fixture_identity import fixture_similarity

    d = diger[[tarih, ev, dep, hg, ag]].dropna().copy()
    d["_t"] = pd.to_datetime(d[tarih], errors="coerce").dt.strftime("%Y-%m-%d")
    indeks: dict[tuple[str, int, int], list[tuple[str, str]]] = defaultdict(list)
    for t, e, de, h, a in zip(d["_t"], d[ev], d[dep], d[hg], d[ag], strict=True):
        indeks[(t, int(h), int(a))].append((str(e), str(de)))
    oylar: dict[tuple[str, str], dict[str, int]] = defaultdict(lambda: defaultdict(int))
    tarihler = pd.to_datetime(maclar["MatchDate"]).dt.strftime("%Y-%m-%d")
    for lig, t, e, de, h, a in zip(maclar["Division"], tarihler, maclar["HomeTeam"], maclar["AwayTeam"],
                                   maclar["FTHome"], maclar["FTAway"], strict=True):
        aday = indeks.get((t, int(h), int(a)))
        if not aday:
            continue
        en_iyi, secim = 0.0, None
        for ce, cd in aday:
            v = min(fixture_similarity(e, ce), fixture_similarity(de, cd))
            if v > en_iyi:
                en_iyi, secim = v, (ce, cd)
        if secim is not None and en_iyi >= esik:
            oylar[(lig, e)][secim[0]] += 1
            oylar[(lig, de)][secim[1]] += 1
    return {k: max(v, key=v.get) for k, v in oylar.items() if max(v.values()) >= en_az_oy}


def _agirlikli(degerler: list[float], n: int) -> float:
    toplam = agirlik = 0.0
    w = 1.0
    for v in degerler[:n]:
        if v == v:  # NaN değil
            toplam += w * v
            agirlik += w
        w *= AZALMA
    return toplam / agirlik if agirlik else math.nan


def _sayi(x: Any) -> float:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return math.nan
    return v if math.isfinite(v) else math.nan


def _devig(fiyatlar: list[float]) -> list[float]:
    arr = np.array([fiyatlar], dtype=float)
    return [float(v) for v in devig_power_batch(arr)[0]]


def _dort_sifir() -> list[float]:
    return [0.0, 0.0, 0.0, 0.0]


@dataclass
class _Tablo:
    # fabrikalar modül düzeyinde: durum pickle ile önbelleğe yazılabilsin (Faz 6 gölge kaydı)
    puan: dict[str, list[float]] = field(default_factory=partial(defaultdict, _dort_sifir))


class OzellikDurumu:
    """Takım durumlarını tutar; ``ozellik`` maç öncesi vektörü, ``gun_sonu`` biten günün sonuçlarını işler."""

    def __init__(self, *, takvim: set[str] | None = None, takim_sayisi: Mapping[tuple[str, int], int] | None = None,
                 fikstur_takvimi: Mapping[str, np.ndarray] | None = None,
                 arsiv_adi: Mapping[tuple[str, str], str] | None = None) -> None:
        self.elo = CausalRatingEngine()
        self.glicko = FootballGlicko2()
        self.takvim = takvim or set()
        self.takim_sayisi = dict(takim_sayisi or {})
        self.fikstur = dict(fikstur_takvimi or {})
        self.arsiv_adi = dict(arsiv_adi or {})
        self.gecmis: dict[str, deque[dict[str, float]]] = defaultdict(partial(deque, maxlen=20))
        self.yer_gecmis: dict[tuple[str, str], deque[dict[str, float]]] = defaultdict(partial(deque, maxlen=10))
        self.lig_gol: dict[str, deque[float]] = defaultdict(partial(deque, maxlen=600))
        self.tablolar: dict[tuple[str, int], _Tablo] = defaultdict(_Tablo)
        self._bekleyen: list[tuple[Mapping[str, Any], dict[str, float]]] = []

    # ---- katmanlar -------------------------------------------------------------------------------------------
    def _guc(self, lig: str, ev: str, dep: str, t: pd.Timestamp) -> dict[str, float]:
        f = self.elo.pre_match_features(ev, dep, t, div=lig)
        g = self.glicko.pre_match_features(ev, dep, t, div=lig)
        lig_ort = float(np.mean(self.lig_gol[lig])) if len(self.lig_gol[lig]) >= 50 else math.nan
        out = {"gc_elo_fark": f["elo_diff"], "gc_elo_bekl_ev": f["elo_exp_h"], "gc_pi_fark_yer": f["pi_diff_venue"],
               "gc_pi_fark": f["pi_diff_overall"], "gc_pi_bekl_gf": f["pi_exp_gd"], "gc_glicko_fark": g["glicko_diff"],
               "gc_glicko_belirsizlik": g["glicko_uncert"], "gc_glicko_bekl_ev": g["glicko_exp_h"]}
        for ad, takim in (("ev", ev), ("dep", dep)):
            gs = [m["gf"] for m in self.gecmis[takim]]
            gy = [m["ga"] for m in self.gecmis[takim]]
            out[f"gc_hucum_{ad}"] = _agirlikli(gs, 20) / lig_ort if lig_ort == lig_ort and lig_ort > 0 else math.nan
            out[f"gc_savunma_{ad}"] = _agirlikli(gy, 20) / lig_ort if lig_ort == lig_ort and lig_ort > 0 else math.nan
        return out

    def _form(self, ev: str, dep: str) -> dict[str, float]:
        out: dict[str, float] = {}
        for ad, takim in (("ev", ev), ("dep", dep)):
            g = list(self.gecmis[takim])
            for n in PENCERELER:
                for s in (KISA_STAT if n <= 5 else TAM_STAT):
                    out[f"fm_{s}_{n}_{ad}"] = _agirlikli([m[s] for m in g], n)
            guclu = [m for m in g if m["rakip_elo"] > m["kendi_elo"]]
            out[f"fm_guclu_rakip_ga_{ad}"] = _agirlikli([m["ga"] for m in guclu], 10)
            out[f"fm_guclu_rakip_sota_{ad}"] = _agirlikli([m["sota"] for m in guclu], 10)
            out[f"fm_mac_sayisi_{ad}"] = float(len(g))
        yer_ev = list(self.yer_gecmis[(ev, "ev")])
        yer_dep = list(self.yer_gecmis[(dep, "dep")])
        for s in ("gf", "ga", "pts"):
            out[f"fm_ic_saha_{s}_ev"] = _agirlikli([m[s] for m in yer_ev], 10)
            out[f"fm_dis_saha_{s}_dep"] = _agirlikli([m[s] for m in yer_dep], 10)
        for s in ("gf", "ga", "xgf", "xga", "pts"):
            out[f"fm_fark_{s}_10"] = out[f"fm_{s}_10_ev"] - out[f"fm_{s}_10_dep"]
        return out

    def _yari(self, ev: str, dep: str) -> dict[str, float]:
        out: dict[str, float] = {}
        for ad, takim in (("ev", ev), ("dep", dep)):
            g = list(self.gecmis[takim])
            for s in YARI_STAT:
                out[f"yr_{s}_{ad}"] = _agirlikli([m[s] for m in g], 10)
        return out

    def _tablo_ozellik(self, lig: str, sezon: int, takim: str) -> dict[str, float]:
        tablo = self.tablolar[(lig, sezon)].puan
        n = self.takim_sayisi.get((lig, sezon), 0)
        kendi = tablo.get(takim, [0.0, 0.0, 0.0, 0.0])
        sirali = sorted(tablo.values(), key=lambda v: (v[0], v[1] - v[2], v[1]), reverse=True)
        puanlar = [v[0] for v in sirali] + [0.0] * max(n - len(sirali), 0)
        oynanan = kendi[3]
        if n < 6 or not tablo:
            return {"lg_sira_oran": math.nan, "lg_mac_basi_puan": kendi[0] / oynanan if oynanan else math.nan,
                    "lg_lider_fark": math.nan, "lg_ilk4_fark": math.nan, "lg_dusme_fark": math.nan,
                    "lg_ilerleme": math.nan, "lg_hedefsiz": math.nan}
        sira = 1 + sum(1 for p in puanlar if p > kendi[0])
        kalan = max(2 * (n - 1) - oynanan, 0.0)
        olcek = 3.0 * kalan + 1.0
        lider = puanlar[0] - kendi[0]
        ilk4 = puanlar[3] - kendi[0]
        besinciye = kendi[0] - puanlar[4]
        dusme = kendi[0] - puanlar[n - 3]
        ilerleme = oynanan / (2 * (n - 1))
        hedefsiz = float(ilerleme > 0.6 and kalan > 0 and lider > 3 * kalan and dusme > 3 * kalan
                         and (ilk4 > 3 * kalan or besinciye > 3 * kalan))
        return {"lg_sira_oran": sira / n, "lg_mac_basi_puan": kendi[0] / oynanan if oynanan else math.nan,
                "lg_lider_fark": lider / olcek, "lg_ilk4_fark": ilk4 / olcek, "lg_dusme_fark": dusme / olcek,
                "lg_ilerleme": ilerleme, "lg_hedefsiz": hedefsiz}

    def _yorgunluk(self, lig: str, takim: str, t: pd.Timestamp) -> dict[str, float]:
        ad = self.arsiv_adi.get((lig, takim))
        tarihler = self.fikstur.get(ad) if ad else None
        if tarihler is None:
            son = [m["tarih"] for m in self.gecmis[takim]]
            tarihler = np.array(sorted(son), dtype="datetime64[D]") if son else None
        if tarihler is None or not len(tarihler):
            return {"lg_mac_7g": math.nan, "lg_mac_14g": math.nan, "lg_dinlenme": math.nan}
        g = np.datetime64(t.date(), "D")
        i = bisect_left(tarihler, g)
        once = tarihler[:i]
        dinlenme = float(min((g - once[-1]).astype(int), 21)) if len(once) else math.nan
        return {"lg_mac_7g": float(np.sum(once >= g - np.timedelta64(7, "D"))),
                "lg_mac_14g": float(np.sum(once >= g - np.timedelta64(14, "D"))), "lg_dinlenme": dinlenme}

    def _lig(self, lig: str, ev: str, dep: str, t: pd.Timestamp) -> dict[str, float]:
        sezon = sezon_kimligi(lig, t, self.takvim)
        out: dict[str, float] = {}
        for ad, takim in (("ev", ev), ("dep", dep)):
            for k, v in {**self._tablo_ozellik(lig, sezon, takim), **self._yorgunluk(lig, takim, t)}.items():
                out[f"{k}_{ad}"] = v
        out["lg_dinlenme_fark"] = out["lg_dinlenme_ev"] - out["lg_dinlenme_dep"]
        return out

    @staticmethod
    def _piyasa(mac: Mapping[str, Any]) -> dict[str, float]:
        def ilk(*gruplar: tuple[str, ...]) -> tuple[list[float], str]:
            for i, g in enumerate(gruplar):
                f = [_sayi(mac.get(c)) for c in g]
                if all(v == v and v > 1.0 for v in f):
                    return f, str(i)
            return [math.nan] * len(gruplar[0]), "yok"

        ac, kaynak = ilk(("PSHome", "PSDraw", "PSAway"), ("OddHome", "OddDraw", "OddAway"))
        ou, _ = ilk(("PSOver25", "PSUnder25"), ("Over25", "Under25"))
        kp, _ = ilk(("PSCHome", "PSCDraw", "PSCAway"))
        kou, _ = ilk(("PSCOver25", "PSCUnder25"))
        p_ac = _devig(ac) if kaynak != "yok" else [math.nan] * 3
        p_ou = _devig(ou) if ou[0] == ou[0] else [math.nan, math.nan]
        p_kp = _devig(kp) if kp[0] == kp[0] else [math.nan] * 3
        p_kou = _devig(kou) if kou[0] == kou[0] else [math.nan, math.nan]
        out = {"pz_ac_1": p_ac[0], "pz_ac_x": p_ac[1], "pz_ac_2": p_ac[2], "pz_ac_ust25": p_ou[0],
               "pz_ac_keskin": float(kaynak == "0") if kaynak != "yok" else math.nan,
               "pz_ac_marj": float(sum(1 / v for v in ac)) if kaynak != "yok" else math.nan,
               "pz_kp_1": p_kp[0], "pz_kp_x": p_kp[1], "pz_kp_2": p_kp[2], "pz_kp_ust25": p_kou[0]}
        out["pz_hareket_1"] = out["pz_kp_1"] - out["pz_ac_1"]
        out["pz_hareket_ust25"] = out["pz_kp_ust25"] - out["pz_ac_ust25"]
        return out

    # ---- genel arayüz ------------------------------------------------------------------------------------------
    def ozellik(self, mac: Mapping[str, Any], canli: Mapping[str, float] | None = None) -> dict[str, float]:
        """Maç öncesi özellik vektörü; ``mac`` en az Division, MatchDate, HomeTeam, AwayTeam içerir."""
        lig, ev, dep = str(mac["Division"]), str(mac["HomeTeam"]), str(mac["AwayTeam"])
        t = pd.Timestamp(mac["MatchDate"])
        out = {**self._guc(lig, ev, dep, t), **self._form(ev, dep), **self._yari(ev, dep), **self._lig(lig, ev, dep, t),
               **self._piyasa(mac)}
        for k in CANLI_ALANLAR:
            out[k] = _sayi((canli or {}).get(k))
        return out

    def sonuc_ekle(self, mac: Mapping[str, Any], gol_dk: Mapping[str, float] | None = None) -> None:
        """Biten maçı bekletir; ``gun_sonu`` çağrılana kadar hiçbir özelliği etkilemez."""
        self._bekleyen.append((mac, dict(gol_dk or {})))

    def gun_sonu(self) -> int:
        n = len(self._bekleyen)
        for mac, gol_dk in self._bekleyen:
            self._isle(mac, gol_dk)
        self._bekleyen.clear()
        return n

    def _isle(self, mac: Mapping[str, Any], gol_dk: Mapping[str, float]) -> None:
        lig, ev, dep = str(mac["Division"]), str(mac["HomeTeam"]), str(mac["AwayTeam"])
        t = pd.Timestamp(mac["MatchDate"])
        hg, ag = float(mac["FTHome"]), float(mac["FTAway"])
        hth, hta = _sayi(mac.get("HTHome")), _sayi(mac.get("HTAway"))
        hs, as_ = _sayi(mac.get("HomeShots")), _sayi(mac.get("AwayShots"))
        hst, ast = _sayi(mac.get("HomeTarget")), _sayi(mac.get("AwayTarget"))
        elo_ev = self.elo.get_elo(ev, div=lig, match_date=t)
        elo_dep = self.elo.get_elo(dep, div=lig, match_date=t)

        def xg(sut: float, isabet: float) -> float:
            return 0.30 * isabet + 0.035 * (sut - isabet) if sut == sut and isabet == isabet else math.nan

        hxg, axg = xg(hs, hst), xg(as_, ast)
        tempo = hs + as_ if hs == hs and as_ == as_ else math.nan
        for ad, takim, gf, ga, sf, sa, xf, xa, cf, ca, fa, htf, hta_, kendi, rakip in (
            ("ev", ev, hg, ag, hst, ast, hxg, axg, mac.get("HomeCorners"), mac.get("AwayCorners"),
             mac.get("HomeFouls"), hth, hta, elo_ev, elo_dep),
            ("dep", dep, ag, hg, ast, hst, axg, hxg, mac.get("AwayCorners"), mac.get("HomeCorners"),
             mac.get("AwayFouls"), hta, hth, elo_dep, elo_ev),
        ):
            kayit = {"tarih": np.datetime64(t.date(), "D"), "gf": gf, "ga": ga, "xgf": xf, "xga": xa, "sotf": sf,
                     "sota": sa, "cf": _sayi(cf), "ca": _sayi(ca), "tempo": tempo, "faul": _sayi(fa),
                     "pts": 3.0 if gf > ga else (1.0 if gf == ga else 0.0), "ht_gf": htf, "ht_ga": hta_,
                     "h2_gf": gf - htf if htf == htf else math.nan, "h2_ga": ga - hta_ if hta_ == hta_ else math.nan,
                     "kendi_elo": kendi, "rakip_elo": rakip}
            for s in ("erken", "gec"):
                kayit[f"{s}_gf"] = _sayi(gol_dk.get(f"{s}_{ad}"))
                kayit[f"{s}_ga"] = _sayi(gol_dk.get(f"{s}_{'dep' if ad == 'ev' else 'ev'}"))
            self.gecmis[takim].appendleft(kayit)
            self.yer_gecmis[(takim, ad)].appendleft(kayit)
        self.lig_gol[lig].extend([hg, ag])
        sezon = sezon_kimligi(lig, t, self.takvim)
        tablo = self.tablolar[(lig, sezon)].puan
        for takim, gf, ga in ((ev, hg, ag), (dep, ag, hg)):
            r = tablo[takim]
            r[0] += 3.0 if gf > ga else (1.0 if gf == ga else 0.0)
            r[1] += gf
            r[2] += ga
            r[3] += 1.0
        self.elo.update(ev, dep, hg, ag, hxg if hxg == hxg else hg, axg if axg == axg else ag,
                        hst if hst == hst else 0.0, ast if ast == ast else 0.0, hs if hs == hs else 0.0,
                        as_ if as_ == as_ else 0.0, t, div=lig, ht_gd=(hth - hta) if hth == hth else 0.0)
        self.glicko.update(ev, dep, hg, ag, t, div=lig)


def _gol_dakika_ozeti(gol: pd.DataFrame) -> dict[tuple[str, str, str], dict[str, float]]:
    """(tarih, ev, dep) → erken (≤15') ve geç (≥76') gol sayıları.

    Dakika ``"90+2"`` biçiminde olabilir; ana dakika alınır (``45+2`` ne erken ne geç sayılır). Kayıtlı gol sayısı
    skordaki golle tutmayan maç atlanır. Golsüz maç dosyada yer almaz; onu ``ozellik_tablosu`` sıfır olarak ekler.
    """
    g = gol.copy()
    g["_dk"] = pd.to_numeric(g["dakika"].astype(str).str.extract(r"^(\d+)")[0], errors="coerce")
    ozet: dict[tuple[str, str, str], dict[str, float]] = {}
    for (t, e, d), grp in g.groupby(["tarih", "ev", "dep"], sort=False):
        dk = grp["_dk"]
        if dk.isna().any() or len(grp) != int(grp["hg"].iloc[0]) + int(grp["ag"].iloc[0]):
            continue
        ev_mi = grp["gol_takim"].astype(str) == str(e)
        if int(ev_mi.sum()) != int(grp["hg"].iloc[0]):
            continue
        ozet[(str(t), str(e), str(d))] = {"erken_ev": float(((dk <= 15) & ev_mi).sum()),
                                           "erken_dep": float(((dk <= 15) & ~ev_mi).sum()),
                                           "gec_ev": float(((dk >= 76) & ev_mi).sum()),
                                           "gec_dep": float(((dk >= 76) & ~ev_mi).sum())}
    return ozet


def _fikstur_tarihleri(grp: pd.DataFrame) -> np.ndarray | None:
    """Bir takımın bütün maç tarihleri; aynı rakiple 3 gün içindeki kopya (saat dilimi) tek sayılır.

    İki farklı maç arasında 1 günden az boşluk varsa ad birden çok kulübü kapsıyordur (ör. Santos / Santos Laguna);
    o zaman ``None`` döner ve yorgunluk takımın kendi lig geçmişinden hesaplanır.
    """
    g = grp.sort_values("t")
    tutulan: list[tuple[np.datetime64, str]] = []
    for tarih, rakip in zip(g["t"].to_numpy().astype("datetime64[D]"), g["rakip"].astype(str), strict=True):
        if any(r == rakip and abs((tarih - t0).astype(int)) <= 3 for t0, r in tutulan[-3:]):
            continue
        tutulan.append((tarih, rakip))
    tarihler = np.array([x[0] for x in tutulan], dtype="datetime64[D]")
    if len(tarihler) > 1 and (np.diff(tarihler).astype(int) <= 1).any():
        return None
    return tarihler


def ozellik_tablosu(maclar: pd.DataFrame, *, arsiv: pd.DataFrame | None = None, gol: pd.DataFrame | None = None,
                    durum_dondur: bool = False) -> pd.DataFrame | tuple[pd.DataFrame, OzellikDurumu]:
    """Bütün maçlar için gün kapanışlı tek geçiş özellik tablosu (indeks ``maclar`` ile aynı sırada)."""
    df = maclar.copy()
    df["MatchDate"] = pd.to_datetime(df["MatchDate"])
    df = df.sort_values(["MatchDate", "Division", "HomeTeam"], kind="stable")
    takvim = takvim_yili_ligleri(df)
    sezonlar = [sezon_kimligi(lg, t, takvim) for lg, t in zip(df["Division"], df["MatchDate"], strict=True)]
    takim_sayisi: dict[tuple[str, int], int] = {}
    for (lg, sz), grp in df.assign(_s=sezonlar).groupby(["Division", "_s"]):
        takim_sayisi[(lg, int(sz))] = len(set(grp["HomeTeam"]) | set(grp["AwayTeam"]))
    fikstur: dict[str, np.ndarray] = {}
    arsiv_adi: dict[tuple[str, str], str] = {}
    if arsiv is not None and len(arsiv):
        arsiv_adi = takim_eslemesi(df, arsiv, tarih="tarih", ev="ev", dep="dep", hg="hg", ag="ag")
        a = arsiv.dropna(subset=["tarih"])
        t = pd.to_datetime(a["tarih"], errors="coerce")
        uzun = pd.concat([pd.DataFrame({"ad": a["ev"], "rakip": a["dep"], "t": t}),
                          pd.DataFrame({"ad": a["dep"], "rakip": a["ev"], "t": t})]).dropna()
        istenen = set(arsiv_adi.values())
        uzun = uzun[uzun["ad"].isin(istenen)].drop_duplicates()
        for ad, grp in uzun.groupby("ad"):
            fikstur_ = _fikstur_tarihleri(grp)
            if fikstur_ is not None:
                fikstur[str(ad)] = fikstur_
    gol_ozet: dict[tuple[str, str, str], dict[str, float]] = {}
    gol_adi: dict[tuple[str, str], str] = {}
    if gol is not None and len(gol):
        gol_ozet = _gol_dakika_ozeti(gol)
        gm = gol.drop_duplicates(["tarih", "ev", "dep"])
        gol_adi = takim_eslemesi(df, gm, tarih="tarih", ev="ev", dep="dep", hg="hg", ag="ag")
    durum = OzellikDurumu(takvim=takvim, takim_sayisi=takim_sayisi, fikstur_takvimi=fikstur, arsiv_adi=arsiv_adi)
    kayitlar = df.to_dict("records")
    indeks = df.index.to_numpy()
    satirlar: list[dict[str, float]] = []
    gun = None
    for mac in kayitlar:
        if gun is not None and mac["MatchDate"] != gun:
            durum.gun_sonu()
        gun = mac["MatchDate"]
        satirlar.append(durum.ozellik(mac))
        lg = str(mac["Division"])
        anahtar = (gun.strftime("%Y-%m-%d"), gol_adi.get((lg, mac["HomeTeam"]), ""),
                   gol_adi.get((lg, mac["AwayTeam"]), ""))
        dk = gol_ozet.get(anahtar)
        if dk is None and all(anahtar[1:]) and float(mac["FTHome"]) + float(mac["FTAway"]) == 0:
            dk = {"erken_ev": 0.0, "erken_dep": 0.0, "gec_ev": 0.0, "gec_dep": 0.0}
        durum.sonuc_ekle(mac, dk)
    durum.gun_sonu()
    tablo = pd.DataFrame(satirlar, index=indeks).reindex(maclar.index)
    return (tablo, durum) if durum_dondur else tablo
