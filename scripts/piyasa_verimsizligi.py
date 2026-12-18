#!/usr/bin/env python3
"""Lig/segment düzeyinde piyasa verimsizliği: motor keskin kapanıştan ölçülebilir biçimde daha iyi mi?

Araştırma betiği; canlı motoru değiştirmez. Kapsam: ``data/matches.csv``'deki 2020-07-01 sonrası bütün ligler
(22 ana Avrupa ligi ve football-data "yeni ligler" dosyasından 16 lig), kadın futbolu filtrelenir.

Motor: ``pazar_karnesi.py`` A bölümünün kurulumu (``yari_motoru_backtest.priced_grids``): girdi fiyatından marjsız
1X2 ve 2.5 Üst, ``score_grid_from_market`` ile skor tablosu; MS ve 2.5 tablodan okunur. Tabloya sonradan uygulanan
sızıntısız adımlar (KG kalibrasyonu, önceki sezonlardan skor çarpanları) tabloyu 1X2 ve 2.5 Üst'e geri oturttuğu
için (``rake_grid``) motorun MS ve 2.5 olasılığı girdi fiyatının kendisidir; betik bunu her koşuda ölçer ve
``--tahmin`` verilirse ``pazar_karnesi.py --tahmin-kaydet`` çıktısıyla maç maç karşılaştırır. Bu sayede tahmin
ilk yarı skoru eksik maçlara da (16 ek ligin yaklaşık yarısı) genişler; MS ve 2.5 için ilk yarı gerekmez.
Girdi fiyatı (kaynak her satırda tutulur):

- ana ligler: Pinnacle ``PS*`` (football-data'nın toplandığı an, açılışa yakın), yoksa arşivin genel oranı
  (Bet365 / piyasa ortalaması, aynı an) - ``pazar_karnesi.fill_missing_prices`` ile aynı kural;
- 16 ek lig: arşivde yalnız kapanış oranı var (``OddHome`` = piyasa ortalaması kapanışı ``AvgC``); motor girdisi
  de kapanıştır, yani bu liglerde karşılaştırma "ortalama kapanış − keskin kapanış"tır, motorun bilgisi değil.
  2.5 fiyatı bu liglerde hiç yok.

Keskin kapanış referansı: Pinnacle kapanışı (``PSC*``) varsa o; yoksa ``data/arsiv/keskin_borsa_2527.csv.gz``
Betfair borsa kapanışı (``bfec*``, lig/tarih/ev/deplasmanla eşlenir). İkisi de yoksa ortalama kapanış "zayıf
referans" olarak ayrıca sayılır ve başarı ölçütüne girmez.

Ölçüt maç başına marjsız log-loss farkı ``d = LL(motor) − LL(kapanış)``; negatifse motor daha iyi. Kapanış power
yöntemiyle marjından arındırılır (motorla aynı yöntem). Segmentler: her lig; lig grupları; Pinnacle kapanış
marjının beşte birlik dilimleri (sınırlar yalnız keşif sezonlarından). Keşif sezonları (2020/21–2022/23; takvim-yılı
liglerinde 2020–2022) segment seçer (ölçüt önceden konmuş: keşif ortalaması sıfırın altında), doğrulama sezonları
seçilenleri tek yönlü (H1: d < 0) sınar, seçilenler arasında Holm. Tüm dönem ve tüm segmentler için
Benjamini-Hochberg. %95 aralıklar maç kümeli bootstrap (her satır bir maç).

    python scripts/piyasa_verimsizligi.py [--tahmin <pazar_karnesi --tahmin-kaydet çıktısı.npz>]

Yazar: ``reports/research/piyasa_verimsizligi.md`` ve ``.json``.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from quantfoot.data.fixture_scope import kadin_disi  # noqa: E402
from quantfoot.models.kapanis_motoru import (  # noqa: E402
    devig_power_batch, market_probabilities, score_grid_from_market,
)

OUT_JSON = ROOT / "reports" / "research" / "piyasa_verimsizligi.json"
OUT_MD = ROOT / "reports" / "research" / "piyasa_verimsizligi.md"
BORSA = ROOT / "data" / "arsiv" / "keskin_borsa_2527.csv.gz"
BASLANGIC = "2020-07-01"
ANA = ("E0", "D1", "I1", "SP1", "F1", "N1", "B1", "P1", "T1", "G1", "SC0", "E1", "D2", "I2", "SP2", "F2", "SC1",
       "E2", "E3", "EC", "SC2", "SC3")
TAKVIM = ("ARG", "BRA", "CHN", "FIN", "IRL", "JAP", "NOR", "SWE", "USA")
GRUPLAR = {
    "Büyük beş": ("E0", "D1", "I1", "SP1", "F1"),
    "Diğer 1. ligler": ("N1", "B1", "P1", "T1", "G1", "SC0", "AUT", "DEN", "POL", "ROM", "RUS", "SUI", "FIN", "IRL",
                        "NOR", "SWE"),
    "2. ligler": ("E1", "D2", "I2", "SP2", "F2", "SC1"),
    "Alt ligler": ("E2", "E3", "EC", "SC2", "SC3"),
    "Avrupa dışı ligler": ("ARG", "BRA", "CHN", "JAP", "MEX", "USA"),
    "Takvim-yılı ligleri": TAKVIM,
}
PS_COLS = ["PSHome", "PSDraw", "PSAway", "PSOver25", "PSUnder25"]
YEDEK_COLS = ["OddHome", "OddDraw", "OddAway", "Over25", "Under25"]
PSC_COLS = ["PSCHome", "PSCDraw", "PSCAway", "PSCOver25", "PSCUnder25"]
BF_COLS = ["bfech", "bfecd", "bfeca", "bfec_o25", "bfec_u25"]
GUCLU = ("Pinnacle kapanış", "Betfair kapanış")
PSC_SON_DONEM = "2025-07-01"  # bu tarihten sonra arşivdeki Pinnacle kapanışı ortalama kapanıştan belirgin ayrışıyor
EPS = 1e-12


# ------------------------------------------------------------------------------------------------ istatistik
def boot(d: np.ndarray, reps: int = 2000, seed: int = 7, parca: int = 100) -> tuple[float, float, float]:
    """Ortalama ve maç kümeli bootstrap %95 aralığı (her satır bir maç; bellek için parça parça)."""
    d = np.asarray(d, float)
    rng = np.random.default_rng(seed)
    m = np.concatenate([d[rng.integers(0, len(d), size=(min(parca, reps - s), len(d)))].mean(axis=1)
                        for s in range(0, reps, parca)])
    return float(d.mean()), float(np.quantile(m, 0.025)), float(np.quantile(m, 0.975))


def p_tek(d: np.ndarray) -> float:
    """H1: ortalama < 0 için tek yönlü p (normal yaklaşım; maçlar bağımsız)."""
    d = np.asarray(d, float)
    se = d.std(ddof=1) / math.sqrt(len(d))
    if se == 0:
        return 0.5
    return float(0.5 * math.erfc(-(d.mean() / se) / math.sqrt(2)))


def holm(p: list[float]) -> list[float]:
    order = np.argsort(p)
    m, out, run = len(p), [0.0] * len(p), 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (m - r) * p[i]))
        out[i] = run
    return out


def bh(p: list[float]) -> list[float]:
    order = np.argsort(p)[::-1]
    m, out, run = len(p), [0.0] * len(p), 1.0
    for r, i in enumerate(order):
        run = min(run, p[i] * m / (m - r))
        out[i] = run
    return out


# ------------------------------------------------------------------------------------------------ veri
def sezon(div: np.ndarray, tarih: pd.Series) -> np.ndarray:
    """Avrupa takvimi: Temmuz'da başlayan sezonun başlangıç yılı. Takvim-yılı ligleri: yıl; Brezilya ve Arjantin'in
    2020 sezonları (salgın) Ocak–Şubat 2021'e taştı, o maçlar 2020 sezonudur. Japonya Ağustos 2026'da Avrupa
    takvimine geçti; 2026/27 maçları da 2026 etiketini alır (iki tanımda aynı)."""
    yil, ay = tarih.dt.year.to_numpy(), tarih.dt.month.to_numpy()
    s = yil - (ay < 7)
    cal = np.isin(div, TAKVIM)
    s = np.where(cal, yil, s)
    tasma = np.isin(div, ("ARG", "BRA")) & (tarih >= "2021-01-01").to_numpy() & (tarih < "2021-03-01").to_numpy()
    return np.where(tasma, 2020, s)


def _num(df: pd.DataFrame, cols: list[str]) -> np.ndarray:
    return df[cols].apply(pd.to_numeric, errors="coerce").to_numpy(float)


def _tam(a: np.ndarray) -> np.ndarray:
    return (np.isfinite(a) & (a > 1)).all(axis=1)


def motor_olasiliklari(p1x2: np.ndarray, p_o25: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Pazar karnesi A kurulumunun tablosu: girdi fiyatından skor tablosu, MS ve 2.5 Üst tablodan."""
    ms, ust = np.full_like(p1x2, np.nan), np.full(len(p1x2), np.nan)
    ok = np.isfinite(p1x2).all(axis=1)
    for has_o in (True, False):
        idx = np.where(ok & (np.isfinite(p_o25) == has_o))[0]
        for s in range(0, len(idx), 4000):
            i = idx[s:s + 4000]
            g = score_grid_from_market(p1x2[i], p_o25[i] if has_o else None, btts_calibration=None)
            mp = market_probabilities(g)
            ms[i] = np.column_stack([mp["MS 1"], mp["MS X"], mp["MS 2"]])
            ust[i] = mp["2.5 Üst"]
    return ms, ust


def borsa_esle(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    b = pd.read_csv(BORSA, low_memory=False)
    b["MatchDate"] = pd.to_datetime(b.tarih, errors="coerce")
    b = b.rename(columns={"div": "Division", "ev": "HomeTeam", "dep": "AwayTeam"})
    b = b.drop_duplicates(["Division", "MatchDate", "HomeTeam", "AwayTeam"], keep=False)
    key = ["Division", "MatchDate", "HomeTeam", "AwayTeam"]
    out = df.merge(b[key + BF_COLS + ["hg", "ag"]], on=key, how="left")
    eslesen = out.hg.notna()
    skor_uyumsuz = eslesen & ((out.hg != out.FTHome) | (out.ag != out.FTAway))
    out.loc[skor_uyumsuz, BF_COLS] = np.nan  # skor tutmuyorsa eşleşme güvenilmez
    son = (df.MatchDate >= b.MatchDate.min()).to_numpy()
    info = {"dosya_satiri": int(len(pd.read_csv(BORSA, usecols=["div"]))), "eslesen_satir": int(eslesen.sum()),
            "skor_uyumsuz": int(skor_uyumsuz.sum()), "donem": [str(b.MatchDate.min().date()), str(b.MatchDate.max().date())],
            "arsiv_mac_donemde": int(son.sum()), "arsiv_mac_donemde_eslesen": int((eslesen & ~skor_uyumsuz)[son].sum())}
    info["dosyadan_eslesme_orani"] = info["eslesen_satir"] / info["dosya_satiri"]
    info["arsivden_eslesme_orani"] = info["arsiv_mac_donemde_eslesen"] / max(info["arsiv_mac_donemde"], 1)
    out = out.drop(columns=["hg", "ag"])
    return out, info


def load() -> tuple[pd.DataFrame, dict]:
    """Maç başına motor ve keskin kapanış olasılıkları, kaynakları, sonuç ve log-loss farkları."""
    cols = ["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "HomeElo", "AwayElo"]
    df = pd.read_csv(ROOT / "data" / "matches.csv", usecols=cols + PS_COLS + YEDEK_COLS + PSC_COLS,
                     low_memory=False)
    df["MatchDate"] = pd.to_datetime(df.MatchDate, errors="coerce")
    for c in ("FTHome", "FTAway"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df[(df.MatchDate >= BASLANGIC) & df.FTHome.ge(0) & df.FTAway.ge(0)]
    n_ham = len(df)
    df = kadin_disi(df)
    key = ["Division", "MatchDate", "HomeTeam", "AwayTeam"]
    df = df.drop_duplicates(key, keep=False).sort_values("MatchDate").reset_index(drop=True)
    df, borsa = borsa_esle(df)
    div = df.Division.to_numpy().astype(str)
    df["season"] = sezon(div, df.MatchDate)
    ana = np.isin(div, ANA)

    # motor girdi fiyatı
    ps, yed, psc, bf = _num(df, PS_COLS), _num(df, YEDEK_COLS), _num(df, PSC_COLS), _num(df, BF_COLS)
    ps_tam, yed_tam, yed3 = _tam(ps), _tam(yed), _tam(yed[:, :3])
    kaynak = np.select([ana & ps_tam, ana & yed_tam, ~ana & yed3],
                       ["Pinnacle açılış", "Yedek açılış", "Ort. kapanış"], "Yok")
    # ek liglerde ortalama kapanış yoksa arşiv PSC'yi koymuş: motor = referans, fark tanım gereği sıfır
    ayni = (kaynak == "Ort. kapanış") & _tam(psc[:, :3]) & (np.abs(yed[:, :3] - psc[:, :3]) < 1e-9).all(axis=1)
    kaynak = np.where(ayni, "Kapanış = Pinnacle (aynı)", kaynak)
    gir = np.where((kaynak == "Pinnacle açılış")[:, None], ps, yed)
    p_in = devig_power_batch(gir[:, :3])
    o_in = devig_power_batch(gir[:, 3:5])[:, 0]
    o_in = np.where(kaynak == "Ort. kapanış", np.nan, o_in)  # ek liglerde 2.5 fiyatı yok
    p_in[kaynak == "Yok"] = np.nan
    ms, ust = motor_olasiliklari(p_in, o_in)
    ust = np.where(np.isfinite(o_in), ust, np.nan)  # fiyatsız 2.5 tahmini ölçülmez (referans da yok)
    dogrulama_tablo = {"ms_max_abs": float(np.nanmax(np.abs(ms - p_in))),
                       "ust_max_abs": float(np.nanmax(np.abs(ust - o_in)))}
    df["kaynak"] = kaynak
    df[["m1", "mx", "m2"]] = ms
    df["mo"] = ust

    # keskin kapanış referansı
    psc3, psc2, bf3, bf2 = _tam(psc[:, :3]), _tam(psc[:, 3:]), _tam(bf[:, :3]), _tam(bf[:, 3:])
    ref_ms = np.select([psc3, bf3, ~ana & yed3], ["Pinnacle kapanış", "Betfair kapanış", "Zayıf: ort. kapanış"], "Yok")
    ref_25 = np.select([psc2, bf2], ["Pinnacle kapanış", "Betfair kapanış"], "Yok")
    c3 = np.where(psc3[:, None], psc[:, :3], np.where(bf3[:, None], bf[:, :3], yed[:, :3]))
    c2 = np.where(psc2[:, None], psc[:, 3:], bf[:, 3:])
    df["ref_ms"], df["ref_25"] = ref_ms, ref_25
    df[["c1", "cx", "c2"]] = devig_power_batch(c3)
    df["co"] = devig_power_batch(c2)[:, 0]
    df["marj"] = np.where(psc3, (1.0 / psc[:, :3]).sum(axis=1) - 1.0, np.nan)
    # aynı maçta iki keskin kapanış: referansların birbirine tutarlılığı
    both3, both2 = psc3 & bf3, psc2 & bf2
    pb3, pb2 = devig_power_batch(bf[:, :3]), devig_power_batch(bf[:, 3:])[:, 0]

    sonuc = np.where(df.FTHome > df.FTAway, 0, np.where(df.FTHome == df.FTAway, 1, 2))
    i = np.arange(len(df))
    ust_mu = ((df.FTHome + df.FTAway) > 2.5).to_numpy()

    def ll3(p: np.ndarray) -> np.ndarray:
        return -np.log(np.clip(p[i, sonuc], EPS, 1))

    def ll2(p: np.ndarray) -> np.ndarray:
        return -np.log(np.clip(np.where(ust_mu, p, 1 - p), EPS, 1))

    ll_m3, ll_c3 = ll3(ms), ll3(df[["c1", "cx", "c2"]].to_numpy())
    ll_m2, ll_c2 = ll2(df.mo.to_numpy()), ll2(df.co.to_numpy())
    gecerli = ~np.isin(kaynak, ("Yok", "Kapanış = Pinnacle (aynı)"))
    df["d_ms"] = np.where(gecerli & np.isin(ref_ms, GUCLU), ll_m3 - ll_c3, np.nan)
    df["d_ms_zayif"] = np.where(gecerli & (ref_ms == "Zayıf: ort. kapanış"), ll_m3 - ll_c3, np.nan)
    df["d_25"] = np.where(gecerli & np.isin(ref_25, GUCLU), ll_m2 - ll_c2, np.nan)
    df["d_ref_ms"] = np.where(both3, ll3(pb3) - ll3(devig_power_batch(psc[:, :3])), np.nan)
    df["d_ref_25"] = np.where(both2, ll2(pb2) - ll2(devig_power_batch(psc[:, 3:])[:, 0]), np.nan)
    df["mac"] = (df.MatchDate.dt.strftime("%Y-%m-%d") + "|" + df.HomeTeam.astype(str) + "|" + df.AwayTeam.astype(str))
    meta = {"n_ham": int(n_ham), "n": int(len(df)), "lig": int(df.Division.nunique()), "borsa": borsa,
            "tablo_girdi_sapmasi": dogrulama_tablo,
            "donem": [str(df.MatchDate.min().date()), str(df.MatchDate.max().date())]}
    return df, meta


def npz_karsilastir(df: pd.DataFrame, npz_path: Path) -> dict:
    """``pazar_karnesi.py --tahmin-kaydet`` motor tahminleri ile bu betiğin motor olasılıkları maç maç."""
    z = np.load(npz_path, allow_pickle=False)
    names = [str(n) for n in z["names"]]
    col = {n: i for i, n in enumerate(names)}
    P = z["P"]
    t = pd.DataFrame({"mac": z["mac"].astype(str), "t1": P[:, col["MS 1"]], "tx": P[:, col["MS X"]],
                      "t2": P[:, col["MS 2"]], "to": P[:, col["2.5 Üst"]]}).drop_duplicates("mac", keep=False)
    m = df.merge(t, on="mac", how="inner")
    out: dict = {"npz_mac": int(len(t)), "ortak_mac": int(len(m)), "kaynak": {}}
    for k, g in m.groupby("kaynak"):
        out["kaynak"][str(k)] = {"n": int(len(g)),
                                 "ms_max_abs": float(np.nanmax(np.abs(g[["m1", "mx", "m2"]].to_numpy()
                                                                      - g[["t1", "tx", "t2"]].to_numpy()))),
                                 "ust_max_abs": float(np.nanmax(np.abs(g.mo - g.to)))}
    return out


# ------------------------------------------------------------------------------------------------ ölçüm
def satir(d: np.ndarray) -> dict:
    d = np.asarray(d, float)
    d = d[np.isfinite(d)]
    if len(d) < 30:
        return {"n": int(len(d))}
    m, lo, hi = boot(d)
    return {"n": int(len(d)), "fark": m, "lo": lo, "hi": hi, "p": p_tek(d)}


def segments(df: pd.DataFrame, kesif: np.ndarray) -> dict[str, np.ndarray]:
    seg: dict[str, np.ndarray] = {}
    div = df.Division.to_numpy().astype(str)
    for lg in sorted(np.unique(div)):
        seg[f"lig {lg}"] = div == lg
    for g, ligler in GRUPLAR.items():
        seg[f"grup {g}"] = np.isin(div, ligler)
    pin = (df.ref_ms == "Pinnacle kapanış").to_numpy()
    marj = df.marj.to_numpy()
    sinir = np.quantile(marj[kesif & pin], [0.2, 0.4, 0.6, 0.8])
    dilim = np.searchsorted(sinir, np.nan_to_num(marj, nan=np.inf))
    for k in range(5):
        seg[f"Pinnacle marj dilimi {k + 1}/5"] = pin & (dilim == k)
    return seg


def verimsizlik(df: pd.DataFrame, kesif_son: int) -> dict:
    seas = df.season.to_numpy()
    kesif, dogrulama = seas <= kesif_son, seas > kesif_son
    seg = segments(df, kesif)
    out: dict = {"kesif_sezonlari": sorted(int(s) for s in np.unique(seas[kesif])),
                 "dogrulama_sezonlari": sorted(int(s) for s in np.unique(seas[dogrulama])), "pazarlar": {}}
    for paz in ("ms", "25"):
        d = df[f"d_{paz}"].to_numpy()
        ok = np.isfinite(d)
        rows = []
        for name, m in seg.items():
            rows.append({"segment": name, "tum": satir(d[m & ok]), "kesif": satir(d[m & ok & kesif]),
                         "dogrulama": satir(d[m & ok & dogrulama])})
        tp = [r for r in rows if "p" in r["tum"]]
        for r, q in zip(tp, bh([r["tum"]["p"] for r in tp])):
            r["tum"]["q_bh"] = q
        sec = [r for r in rows if r["kesif"].get("fark", 1) < 0 and "p" in r["dogrulama"]]
        for r, q in zip(sec, holm([r["dogrulama"]["p"] for r in sec])):
            r["secildi"] = True
            r["dogrulama"]["p_holm"] = q
        for r in sec:
            r["gecti"] = bool(r["dogrulama"]["p_holm"] < 0.05 and r["dogrulama"]["hi"] < 0)
            if r["gecti"]:  # duyarlılık: sezon sezon, referansa göre, Pinnacle'ın son aylarını çıkarınca
                m = seg[r["segment"]] & ok & dogrulama
                ref_s = df[f"ref_{paz}"].to_numpy()
                gec = (ref_s == "Pinnacle kapanış") & (df.MatchDate >= PSC_SON_DONEM).to_numpy()
                r["duyarlilik"] = {"sezon": {int(s): satir(d[m & (seas == s)]) for s in np.unique(seas[m])},
                                   "referans": {rf: satir(d[m & (ref_s == rf)]) for rf in GUCLU},
                                   "psc_son_donem_haric": satir(d[m & ~gec])}
        ref = df[f"ref_{paz}"].to_numpy()
        src = df.kaynak.to_numpy()
        kaynaga_gore = []
        for (k, rf), _ in df[ok].groupby(["kaynak", f"ref_{paz}"]):
            mm = ok & (src == k) & (ref == rf)
            kaynaga_gore.append({"motor": str(k), "referans": str(rf), "tum": satir(d[mm]), "kesif": satir(d[mm & kesif]),
                                 "dogrulama": satir(d[mm & dogrulama])})
        out["pazarlar"][paz] = {"genel": {"tum": satir(d[ok]), "kesif": satir(d[ok & kesif]),
                                          "dogrulama": satir(d[ok & dogrulama])},
                                "kaynaga_gore": kaynaga_gore,
                                "segmentler": rows, "secilen": len(sec),
                                "gecen": [r["segment"] for r in sec if r["gecti"]]}
    return out


def odak(df: pd.DataFrame) -> dict:
    """Avrupa dışı ligler ve Betfair referanslı 2025/26–2026/27 maçları ayrıca."""
    div = df.Division.to_numpy().astype(str)
    out: dict = {"avrupa_disi": {}, "betfair": {}}
    for paz in ("ms", "25"):
        d = df[f"d_{paz}"].to_numpy()
        ref = df[f"ref_{paz}"].to_numpy()
        ad = np.isin(div, GRUPLAR["Avrupa dışı ligler"])
        out["avrupa_disi"][paz] = {lg: {rf: satir(d[(div == lg) & (ref == rf)]) for rf in GUCLU}
                                   for lg in GRUPLAR["Avrupa dışı ligler"]}
        out["avrupa_disi"][paz]["toplam"] = {rf: satir(d[ad & (ref == rf)]) for rf in GUCLU}
        bf = ref == "Betfair kapanış"
        tab = {"tum": satir(d[bf])}
        for k in np.unique(df.kaynak[bf]):
            tab[f"motor {k}"] = satir(d[bf & (df.kaynak.to_numpy() == k)])
        for g, ligler in GRUPLAR.items():
            tab[f"grup {g}"] = satir(d[bf & np.isin(div, ligler)])
        out["betfair"][paz] = tab
    return out


def kapsam(df: pd.DataFrame) -> dict:
    out = {}
    for lg, g in df.groupby("Division"):
        out[str(lg)] = {"n": int(len(g)), "motor": g.kaynak.value_counts().to_dict(),
                        "ref_ms": g.ref_ms.value_counts().to_dict(), "ref_25": g.ref_25.value_counts().to_dict(),
                        "analiz_ms": int(g.d_ms.notna().sum()), "analiz_25": int(g.d_25.notna().sum()),
                        "donem": [str(g.MatchDate.min().date()), str(g.MatchDate.max().date())]}
    tot = {"n": int(len(df)), "motor": df.kaynak.value_counts().to_dict(), "ref_ms": df.ref_ms.value_counts().to_dict(),
           "ref_25": df.ref_25.value_counts().to_dict(), "analiz_ms": int(df.d_ms.notna().sum()),
           "analiz_25": int(df.d_25.notna().sum()), "zayif_ms": satir(df.d_ms_zayif.to_numpy()),
           "ref_tutarlilik_ms": satir(df.d_ref_ms.to_numpy()), "ref_tutarlilik_25": satir(df.d_ref_25.to_numpy())}
    # Pinnacle kapanışının kalitesi: ek liglerde ortalama kapanış ile Pinnacle kapanışı arasındaki en büyük fark
    ek = df[(df.kaynak == "Ort. kapanış") & (df.ref_ms == "Pinnacle kapanış")]
    fark = np.abs(ek[["m1", "mx", "m2"]].to_numpy() - ek[["c1", "cx", "c2"]].to_numpy()).max(axis=1)
    son = (ek.MatchDate >= PSC_SON_DONEM).to_numpy()
    tot["psc_ort_kapanis_farki"] = {"once": {"n": int((~son).sum()), "ort": float(fark[~son].mean())},
                                    "sonra": {"n": int(son.sum()), "ort": float(fark[son].mean())}}
    return {"lig": out, "toplam": tot}


def elo_yon(df: pd.DataFrame, kesif_son: int) -> dict:
    """Bağımsız sinyal (ClubElo farkı): açılışın içermediği ve kapanışın sonradan aldığı bilgi var mı?

    Yalnız motor girdisi açılış fiyatı olan (ana lig) ve keskin kapanışı bulunan maçlar. Elo farkından ev sahibi
    galibiyet olasılığı lojistik modelle yalnız keşif sezonlarında uydurulur; doğrulama sezonlarında
    x = Elo olasılığı − açılış, y = kapanış − açılış."""
    acilis = df.kaynak.isin(["Pinnacle açılış", "Yedek açılış"]).to_numpy() & df.ref_ms.isin(GUCLU).to_numpy()
    he = pd.to_numeric(df.HomeElo, errors="coerce").to_numpy()
    ae = pd.to_numeric(df.AwayElo, errors="coerce").to_numpy()
    o1, c1 = df.m1.to_numpy(), df.c1.to_numpy()
    seas = df.season.to_numpy()
    ok = acilis & np.isfinite(he) & np.isfinite(ae) & np.isfinite(o1) & np.isfinite(c1)
    z = (he - ae) / 400.0
    ev = (df.FTHome > df.FTAway).to_numpy().astype(float)
    fit = ok & (seas <= kesif_son)
    w = np.zeros(2)
    X = np.column_stack([np.ones(fit.sum()), z[fit]])
    for _ in range(25):  # Newton, iki parametreli lojistik
        pr = 1 / (1 + np.exp(-X @ w))
        g = X.T @ (ev[fit] - pr)
        H = (X * (pr * (1 - pr))[:, None]).T @ X
        w += np.linalg.solve(H, g)
    pe = 1 / (1 + np.exp(-(w[0] + w[1] * z)))
    m = ok & (seas > kesif_son)
    x = pe[m] - o1[m]
    y = c1[m] - o1[m]
    rng = np.random.default_rng(4)
    idx = rng.integers(0, len(x), size=(1000, len(x)))
    eg = np.array([np.polyfit(x[i], y[i], 1)[0] for i in idx])
    kr = np.array([np.corrcoef(x[i], y[i])[0, 1] for i in idx])
    buyuk = np.abs(x) >= 0.05
    return {"n": int(m.sum()), "katsayi": [float(w[0]), float(w[1])], "kor": float(np.corrcoef(x, y)[0, 1]),
            "kor_lo": float(np.quantile(kr, 0.025)), "kor_hi": float(np.quantile(kr, 0.975)),
            "egim": float(np.polyfit(x, y, 1)[0]), "egim_lo": float(np.quantile(eg, 0.025)),
            "egim_hi": float(np.quantile(eg, 0.975)), "n_buyuk": int(buyuk.sum()),
            "yon_isabeti_buyuk": float((np.sign(x[buyuk]) == np.sign(y[buyuk])).mean()) if buyuk.any() else None,
            "ort_hareket_buyuk": float((np.sign(x[buyuk]) * y[buyuk]).mean()) if buyuk.any() else None}


# ------------------------------------------------------------------------------------------------ rapor
def _f(r: dict, k: float = 1.0) -> str:
    if "fark" not in r:
        return f"n={r['n']}"
    return f"{r['fark'] * k:+.4f} [{r['lo'] * k:+.4f}, {r['hi'] * k:+.4f}]"


def _sayim(d: dict) -> str:
    return ", ".join(f"{k} {v}" for k, v in sorted(d.items(), key=lambda kv: -kv[1]))


def render(meta: dict, kp: dict, v: dict, od: dict, e: dict, npz: dict | None) -> str:
    b, t = meta["borsa"], kp["toplam"]
    L = ["# Piyasa verimsizliği: motor keskin kapanıştan daha iyi olduğu bir segment var mı?", "",
         "Üreten: `scripts/piyasa_verimsizligi.py`. Ölçüt: maç başına marjsız log-loss farkı motor − keskin kapanış "
         "(negatif = motor iyi). Aralıklar %95, maç kümeli bootstrap. Kadın futbolu filtrelenir.", "",
         "## Kapsam", "",
         f"`data/matches.csv`, {meta['donem'][0]} – {meta['donem'][1]}: {meta['lig']} lig, {t['n']} maç "
         f"(kadın filtresi ve yinelenen kayıt ayıklamasından önce {meta['n_ham']}).", "",
         f"- Motor girdi fiyatı: {_sayim(t['motor'])}.",
         f"- MS referansı: {_sayim(t['ref_ms'])}.",
         f"- 2.5 referansı: {_sayim(t['ref_25'])}.",
         f"- Başarı ölçümüne giren (keskin referanslı) maç: MS {t['analiz_ms']}, 2.5 {t['analiz_25']}.",
         f"- Betfair borsa dosyası ({b['donem'][0]} – {b['donem'][1]}): {b['dosya_satiri']} satırın {b['eslesen_satir']}'i "
         f"lig/tarih/ev/deplasmanla arşive eşlendi (%{100 * b['dosyadan_eslesme_orani']:.2f}; skoru tutmayan "
         f"{b['skor_uyumsuz']}). Arşivde bu dönemdeki {b['arsiv_mac_donemde']} maçın {b['arsiv_mac_donemde_eslesen']}'i "
         f"Betfair satırı aldı (%{100 * b['arsivden_eslesme_orani']:.1f}; RUS dosyada yok).", "",
         "Motor: `pazar_karnesi.py` A kurulumunun skor tablosu. Tabloya sonradan uygulanan sızıntısız adımlar (önceki "
         "sezonlardan KG kalibrasyonu ve skor çarpanları) tabloyu 1X2 ve 2.5 Üst'e geri oturttuğu için motorun MS ve "
         "2.5 olasılığı girdi fiyatının marjsız hâlidir: bu koşuda tablo ile girdi arasındaki en büyük fark MS "
         f"{meta['tablo_girdi_sapmasi']['ms_max_abs']:.1e}, 2.5 {meta['tablo_girdi_sapmasi']['ust_max_abs']:.1e}."]
    if npz:
        L.append("`pazar_karnesi.py --tahmin-kaydet` çıktısıyla maç maç (ortak "
                 f"{npz['ortak_mac']} maç): " + "; ".join(
                     f"{k} n={r['n']}, MS en büyük fark {r['ms_max_abs']:.1e}, 2.5 {r['ust_max_abs']:.1e}"
                     for k, r in npz["kaynak"].items()) + ".")
    L += ["",
          "**Motor girdisi ile referansın zamanı aynı olan durumlar.** Ana liglerde motor girdisi football-data'nın "
          "toplandığı anın fiyatıdır (Pinnacle `PS*`, yoksa Bet365/piyasa ortalaması), referans kapanış; yani fark "
          "açılış ile kapanış arasındaki bilgidir, motorun kendi bilgisi değil. 16 ek ligde (ARG, AUT, BRA, CHN, DEN, "
          "FIN, IRL, JAP, MEX, NOR, POL, ROM, RUS, SUI, SWE, USA) arşivde açılış oranı yok; motor girdisi piyasa "
          "ortalamasının kapanışıdır (`AvgC`), referans Pinnacle ya da Betfair kapanışı. Bu liglerdeki fark iki kapanış "
          "fiyatının farkıdır; bir segment geçse bile bu motorun bilgisi sayılmaz. 2.5 fiyatı bu liglerde hiç yok, 2.5 "
          "ölçümü yalnız 22 ana lig. Ortalama kapanışı eksik olup arşive Pinnacle kapanışı yazılmış "
          f"{t['motor'].get('Kapanış = Pinnacle (aynı)', 0)} maç (motor = referans) ölçüme alınmadı.", "",
          "**Zayıf referans.** Keskin kapanışı olmayan maçlarda geriye yalnız piyasa ortalaması kapanışı kalır; bu ek "
          "liglerde motor girdisinin kendisidir (fark tanım gereği "
          f"{_f(t['zayif_ms'])}, n={t['zayif_ms']['n']}), ana liglerde arşivde kapanış ortalaması yok. Başarı ölçütünde "
          "kullanılmadı.", "",
          "**Referans tutarlılığı.** Aynı maçta iki keskin kapanış varsa (2025 yazı–Ekim 2025) LL(Betfair) − "
          f"LL(Pinnacle): MS {_f(t['ref_tutarlilik_ms'])} (n={t['ref_tutarlilik_ms']['n']}), 2.5 "
          f"{_f(t['ref_tutarlilik_25'])} (n={t['ref_tutarlilik_25']['n']}). Ek liglerde ortalama kapanış ile "
          "Pinnacle kapanışı arasındaki ortalama en büyük olasılık farkı "
          f"{t['psc_ort_kapanis_farki']['once']['ort']:.4f} ({PSC_SON_DONEM} öncesi, "
          f"n={t['psc_ort_kapanis_farki']['once']['n']}), {t['psc_ort_kapanis_farki']['sonra']['ort']:.4f} (sonrası, "
          f"n={t['psc_ort_kapanis_farki']['sonra']['n']}): arşivdeki Pinnacle kapanışı Pinnacle verisinin bittiği "
          "son aylarda belirgin biçimde ayrışıyor; bu dönemin Pinnacle referansı şüphelidir (veri kalitesi, "
          "doğrulanmadı).", "",
          "| Lig | maç | motor girdisi | MS referansı | 2.5 referansı | ölçülen MS / 2.5 |",
          "|---|---:|---|---|---|---|"]
    for lg, r in kp["lig"].items():
        L.append(f"| {lg} | {r['n']} | {_sayim(r['motor'])} | {_sayim(r['ref_ms'])} | {_sayim(r['ref_25'])} | "
                 f"{r['analiz_ms']} / {r['analiz_25']} |")
    L += ["", "## Sonuç", ""]
    for paz, ad in (("ms", "MS"), ("25", "2.5")):
        pv = v["pazarlar"][paz]
        L.append(f"- {ad}: keşifte seçilen {pv['secilen']} segment, doğrulamada başarı ölçütünü geçen: "
                 + (", ".join(f"{s} (motor girdisi: {_sayim(kp['lig'][s[4:]]['motor'])})" if s.startswith("lig ")
                              else s for s in pv["gecen"]) if pv["gecen"] else "yok") + ".")
    L += ["- Ek liglerde motor girdisi ortalama kapanıştır; orada geçen bir segment motorun Pinnacle/Betfair "
          "kapanışını önceden bildiğini değil, iki kapanış fiyatının o ligde ayrıştığını gösterir. Duyarlılık "
          "satırları ilgili pazar bölümünde.", "", "## Yöntem", "",
          f"Keşif sezonları {v['kesif_sezonlari']}, doğrulama sezonları {v['dogrulama_sezonlari']} (sezon = başlangıç "
          "yılı; takvim-yılı liglerinde ARG, BRA, CHN, FIN, IRL, JAP, NOR, SWE, USA takvim yılı, Brezilya ve "
          "Arjantin'in Ocak–Şubat 2021'e taşan maçları 2020 sezonu, Japonya'nın Ağustos 2026 sonrası 2026). Keşif "
          "Avrupa liglerinde Haziran 2023'te, takvim-yılı liglerinde Aralık 2022'de biter. Keşifte ortalaması sıfırın "
          "altında kalan segment seçilir; doğrulamada tek yönlü sınama ve seçilenler arasında Holm. Başarı: Holm p < "
          "0,05 ve %95 aralık sıfırın altında. Tüm dönem, tüm segmentler: BH. Marj dilimleri yalnız Pinnacle kapanışı "
          "referanslı maçlarda (Betfair marjı farklı ölçekte), sınırlar keşiften.", ""]
    for paz, ad in (("ms", "MS (1X2)"), ("25", "2.5 Alt/Üst")):
        pv = v["pazarlar"][paz]
        g = pv["genel"]
        L += [f"## {ad}", "",
              f"Genel: tüm dönem {_f(g['tum'])} (n={g['tum']['n']}), keşif {_f(g['kesif'])} (n={g['kesif']['n']}), "
              f"doğrulama {_f(g['dogrulama'])} (n={g['dogrulama']['n']}).", "",
              f"Keşifte seçilen segment: {pv['secilen']}; doğrulamada geçen: "
              f"{', '.join(pv['gecen']) if pv['gecen'] else 'yok'}.", ""]
        for r in pv["segmentler"]:
            if not r.get("gecti"):
                continue
            du = r["duyarlilik"]
            L += [f"Duyarlılık, {r['segment']} (doğrulama): sezon sezon "
                  + "; ".join(f"{s} {_f(x)} (n={x['n']})" for s, x in du["sezon"].items())
                  + ". Referansa göre: " + "; ".join(f"{rf} {_f(x)} (n={x['n']})" for rf, x in du["referans"].items())
                  + f". {PSC_SON_DONEM} sonrası Pinnacle referanslı maçlar çıkarılınca {_f(du['psc_son_donem_haric'])} "
                  f"(n={du['psc_son_donem_haric']['n']}, p tek y. {du['psc_son_donem_haric'].get('p', float('nan')):.3f}).",
                  ""]
        L += ["Kaynağa göre:", "",
              "| Motor girdisi | Referans | keşif n | keşif fark %95 | doğrulama n | doğrulama fark %95 |",
              "|---|---|---:|---|---:|---|"]
        for r in pv["kaynaga_gore"]:
            L.append(f"| {r['motor']} | {r['referans']} | {r['kesif']['n']} | {_f(r['kesif'])} | "
                     f"{r['dogrulama']['n']} | {_f(r['dogrulama'])} |")
        L += ["", "| Segment | keşif n | keşif fark %95 | doğrulama n | doğrulama fark %95 | p (tek y.) | Holm p | "
              "tüm dönem fark %95 | BH q |",
              "|---|---:|---|---:|---|---:|---:|---|---:|"]
        for r in pv["segmentler"]:
            if r["tum"]["n"] == 0:
                continue
            dg = r["dogrulama"]
            holm_p = f"{dg['p_holm']:.3f}" if "p_holm" in dg else "seçilmedi"
            q = f"{r['tum']['q_bh']:.3f}" if "q_bh" in r["tum"] else ""
            pp = f"{dg['p']:.3f}" if "p" in dg else ""
            L.append(f"| {r['segment']} | {r['kesif']['n']} | {_f(r['kesif'])} | {dg['n']} | {_f(dg)} | {pp} | "
                     f"{holm_p} | {_f(r['tum'])} | {q} |")
        L.append("")
    L += ["## Avrupa dışı ligler (motor = ortalama kapanış)", "",
          "| Lig | Pinnacle kapanışına fark %95 (n) | Betfair kapanışına fark %95 (n) |", "|---|---|---|"]
    for lg, r in od["avrupa_disi"]["ms"].items():
        L.append(f"| {lg} | {_f(r['Pinnacle kapanış'])} ({r['Pinnacle kapanış']['n']}) | "
                 f"{_f(r['Betfair kapanış'])} ({r['Betfair kapanış']['n']}) |")
    L += ["", "MS. 2.5 fiyatı bu liglerde yok.", "",
          "## Betfair borsa kapanışı referanslı maçlar (2025/26–2026/27)", "",
          "Pinnacle kapanışı Ekim 2025'te bittiği için bu dönemin keskin referansı. Hepsi doğrulama döneminde.", "",
          "| Kırılım | MS fark %95 | MS n | 2.5 fark %95 | 2.5 n |", "|---|---|---:|---|---:|"]
    for k in od["betfair"]["ms"]:
        a, c = od["betfair"]["ms"][k], od["betfair"]["25"].get(k, {"n": 0})
        L.append(f"| {k} | {_f(a)} | {a['n']} | {_f(c)} | {c['n']} |")
    L += ["", "## Bağımsız sinyal: ClubElo farkı (fiyat dışı girdi)", "",
          "Yalnız motor girdisi açılış fiyatı olan ana lig maçları (keskin kapanışlı). Elo farkından ev sahibi olasılığı "
          f"yalnız keşif sezonlarında uyduruldu (katsayılar {e['katsayi'][0]:+.3f}, {e['katsayi'][1]:+.3f}); "
          f"doğrulamada x = Elo olasılığı − açılış, y = kapanış − açılış (MS 1), n = {e['n']}.", "",
          f"- Korelasyon {e['kor']:+.3f} [{e['kor_lo']:+.3f}, {e['kor_hi']:+.3f}], eğim {e['egim']:+.4f} "
          f"[{e['egim_lo']:+.4f}, {e['egim_hi']:+.4f}].",
          f"- abs(x) ≥ 0,05 olan {e['n_buyuk']} maçta yön isabeti "
          + (f"{e['yon_isabeti_buyuk']:.3f}, Elo yönünde ortalama kapanış hareketi {e['ort_hareket_buyuk']:+.4f}."
             if e["yon_isabeti_buyuk"] is not None else "yok."), ""]
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    for akis in (sys.stdout, sys.stderr):
        if akis is not None and hasattr(akis, "reconfigure"):
            try:
                akis.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tahmin", type=Path, default=None,
                    help="isteğe bağlı: pazar_karnesi.py --tahmin-kaydet çıktısı (.npz), motor olasılıklarını sınar")
    ap.add_argument("--kesif-son", type=int, default=2022, help="keşif döneminin son sezonu (başlangıç yılı)")
    args = ap.parse_args(argv)
    df, meta = load()
    npz = npz_karsilastir(df, args.tahmin) if args.tahmin else None
    kp = kapsam(df)
    v = verimsizlik(df, args.kesif_son)
    od = odak(df)
    e = elo_yon(df, args.kesif_son)
    OUT_JSON.write_text(json.dumps({"meta": meta, "npz_karsilastirma": npz, "kapsam": kp, "verimsizlik": v,
                                    "odak": od, "elo": e}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    OUT_MD.write_text(render(meta, kp, v, od, e, npz), encoding="utf-8")
    print("kapsam", kp["toplam"]["n"], kp["toplam"]["ref_ms"], "npz", npz)
    for paz in ("ms", "25"):
        print(paz, "genel", v["pazarlar"][paz]["genel"], "geçen:", v["pazarlar"][paz]["gecen"])
    print(f"yazıldı: {OUT_MD.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
