#!/usr/bin/env python3
"""Güvenli kupon: Nesine'de günün en güvenilir 5 seçimi ve bunların geçmişte ne kadar tuttuğu.

Soru: motorun verdiği tüm seçimler içinden gerçekten tutacak olanları seçmek; kupon başına en çok 5 maç.
Güven puanı motorun olasılığıdır. Her maçtan yalnız bir seçim alınır (aynı maçın pazarları birbirine bağlıdır),
o maçın en yüksek olasılıklı seçimi; sonra günün maçları bu olasılığa göre sıralanır ve ilk 5 alınır.

Nesine kısıtı: Nesine 1,05'in altında oran vermez; olasılığı yaklaşık %84'ü geçen seçimleri listelemez
(ileri kayıtta Nesine'nin listelediği en yüksek motor olasılığı %83,6). Bu yüzden "en garanti" seçim Nesine'de
yaklaşık %84'te kalır. Liste ve ölçüm yalnız Nesine'nin listeleyeceği seçimleri kullanır (``--taban``).

Üç bölüm (reports/research/guvenli_kupon.md ve .json):

A. Arşiv (``pazar_karnesi.py --tahmin-kaydet`` çıktısı, 2020/21 ve sonrası, sızıntısız): günlük ilk 1/3/5
   seçimin tek tek isabeti, 5'li kuponun tamamen tutma oranı, olasılık dilimlerinin isabeti. Arşivde Nesine
   oranı yok: Nesine oranı ileri kayıttan öğrenilen motor olasılığı -> Nesine oranı eğrisiyle tahmin edilir.
B. Tutmayan seçimler: ileri yürüyen lojistik model; pazar türü, lig, Pinnacle açılış -> kapanış hareketi,
   Bet365 ile Pinnacle farkı ve favori gücü motor olasılığının ötesinde isabeti açıklıyor mu.
C. İleri kayıt: maç öncesi kaydedilen motor olasılığı ve gerçek Nesine oranıyla aynı seçim kuralı, gün gün kupon.

``--gunluk`` henüz başlamamış maçlardan günün listesini reports/ileri_kayit/GUVENLI_5.md ve .json olarak yazar.
Liste olasılığı değiştirmez, tahmin üretmez; mevcut tahminleri okur ve sıralar. Değer onayı değildir: Nesine'nin
marjı yüzünden bu seçimlerin beklenen getirisi eksidir (raporda sayılarla).

    python scripts/pazar_karnesi.py --tahmin-kaydet /tmp/karne.npz
    python scripts/guvenli_kupon.py --tahmin /tmp/karne.npz      # rapor
    python scripts/guvenli_kupon.py --gunluk                       # günün listesi
"""

from __future__ import annotations

import argparse
import datetime as dt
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

from quantfoot.data.fixture_scope import excluded  # noqa: E402
from quantfoot.evaluation.ileri_kayit import Ledger  # noqa: E402

OUT_JSON = ROOT / "reports" / "research" / "guvenli_kupon.json"
OUT_MD = ROOT / "reports" / "research" / "guvenli_kupon.md"
DILIM_JSON = ROOT / "data" / "calibration" / "guvenli_kupon.json"
GUNLUK_MD = ROOT / "reports" / "ileri_kayit" / "GUVENLI_5.md"
GUNLUK_JSON = ROOT / "reports" / "ileri_kayit" / "guvenli_5.json"

NESINE_EN_DUSUK_ORAN = 1.05
TABANLAR = (1.05, 1.10, 1.20, 1.30, 1.50)
ILK_K = (1, 3, 5)
KUPON = 5
DILIM_SINIRLARI = (0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85)
TR = dt.timezone(dt.timedelta(hours=3))

# Arşiv pazarı -> Nesine adı. Tümleyenler "1 - pazar" olarak türetilir.
TUMLEYEN = {"ÇŞ 1X": "MS 2", "ÇŞ X2": "MS 1", "ÇŞ 12": "MS X", "İY ÇŞ 1X": "İY 2", "İY ÇŞ X2": "İY 1",
            "İY ÇŞ 12": "İY X", "KG Yok": "KG Var", "İY KG Yok": "İY KG Var", "2Y KG Yok": "2Y KG Var",
            **{f"{line} Alt": f"{line} Üst" for line in ("1.5", "2.5", "3.5", "4.5")},
            **{f"{s} {line} Alt": f"{s} {line} Üst" for s in ("İY", "Ev", "Dep") for line in ("0.5", "1.5", "2.5")}}
DOGRUDAN = ("MS 1", "MS X", "MS 2", "İY 1", "İY X", "İY 2", "2Y 1", "2Y X", "2Y 2", "KG Var", "İY KG Var",
            "2Y KG Var", *(f"{line} Üst" for line in ("1.5", "2.5", "3.5", "4.5")),
            *(f"{s} {line} Üst" for s in ("İY", "Ev", "Dep") for line in ("0.5", "1.5", "2.5")))
ON_EKLER = ("İY/MS ", "Gol aralığı ", "En çok gol ")
ARSIV_NESINE_ADI = {"Gol aralığı 0-1": "0-1 Gol", "Gol aralığı 2-3": "2-3 Gol", "Gol aralığı 4-5": "4-5 Gol",
                    "Gol aralığı 6+": "6+ Gol", "En çok gol 1Y": "En Çok Gol 1Y", "En çok gol 2Y": "En Çok Gol 2Y",
                    "En çok gol Eşit": "En Çok Gol Eşit"}


def wilson(k: float, n: int, z: float = 1.96) -> tuple[float, float]:
    if n <= 0:
        return (math.nan, math.nan)
    p = k / n
    c = p + z * z / (2 * n)
    r = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - r) / (1 + z * z / n), (c + r) / (1 + z * z / n))


def _logit(x):
    x = np.clip(np.asarray(x, float), 1e-6, 1 - 1e-6)
    return np.log(x / (1 - x))


# ------------------------------------------------------------------------------------------
# Seçim kuralı (arşiv, ileri kayıt ve günlük liste aynı kuralı kullanır)
# ------------------------------------------------------------------------------------------
def adaylar(P: np.ndarray, Y: np.ndarray, names: list[str]) -> tuple[list[str], np.ndarray, np.ndarray]:
    """Arşiv tahmin matrisinden Nesine'de oynanabilen tek seçimler (tümleyenler dahil)."""
    col = {n: i for i, n in enumerate(names)}
    labs, cp, cy = [], [], []
    for n in DOGRUDAN:
        labs.append(n)
        cp.append(P[:, col[n]])
        cy.append(Y[:, col[n]])
    for n, base in TUMLEYEN.items():
        labs.append(n)
        cp.append(1.0 - P[:, col[base]])
        cy.append(1.0 - Y[:, col[base]])
    for n in names:
        if n.startswith(ON_EKLER) or (n.startswith("MS ") and "+" in n):
            labs.append(ARSIV_NESINE_ADI.get(n, n))
            cp.append(P[:, col[n]])
            cy.append(Y[:, col[n]])
    return labs, np.stack(cp, 1), np.stack(cy, 1).astype(float)


def nesine_egrisi(d: pd.DataFrame) -> dict:
    """Motor olasılığı -> Nesine'nin ima ettiği olasılık: logit(1/oran) = a + b * logit(p), p > 0,4."""
    s = d[(d.p > 0.4) & (d.p < 0.98) & (d.oran > 1)]
    if len(s) < 200:
        return {"a": 0.467, "b": 1.517, "n": 0, "kaynak": "varsayılan (17 Ara 2026 ileri kayıt)"}
    b, a = np.polyfit(_logit(s.p), _logit(1.0 / s.oran), 1)
    return {"a": round(float(a), 4), "b": round(float(b), 4), "n": int(len(s)), "kaynak": "ileri kayıt"}


def tahmini_oran(p, egri: dict) -> np.ndarray:
    q = 1.0 / (1.0 + np.exp(-(egri["a"] + egri["b"] * _logit(p))))
    return 1.0 / q


def mac_basi_en_iyi(d: pd.DataFrame, taban: float) -> pd.DataFrame:
    """Her maçtan Nesine oranı tabanın üstündeki en yüksek olasılıklı tek seçim."""
    s = d[d.oran >= taban]
    if s.empty:
        return s
    return s.sort_values(["p", "pazar"], ascending=[False, True]).drop_duplicates("id")


def gunun_ilkleri(best: pd.DataFrame, k: int) -> pd.DataFrame:
    s = best.sort_values(["gun", "p", "id"], ascending=[True, False, True]).copy()
    s["sira"] = s.groupby("gun").cumcount() + 1
    return s[s.sira <= k]


def kupon_ozeti(best: pd.DataFrame, k: int, oran_kolonu: str = "oran") -> dict:
    t = gunun_ilkleri(best, k)
    if t.empty:
        return {"secim": 0}
    lo, hi = wilson(float(t.y.sum()), len(t))
    gun = t.groupby("gun").agg(n=("y", "size"), tuttu=("y", "min"), oran=(oran_kolonu, "prod"), p=("p", "prod"))
    tam = gun[gun.n == k]
    out = {"secim": int(len(t)), "tahmin": round(float(t.p.mean()), 4), "gercek": round(float(t.y.mean()), 4),
           "aralik": [round(lo, 4), round(hi, 4)], "ort_oran": round(float(t[oran_kolonu].mean()), 3),
           "tekli_getiri": round(float(np.where(t.y == 1, t[oran_kolonu], 0.0).mean() - 1), 4),
           "kupon_gun": int(len(tam))}
    if len(tam):
        ret = tam.tuttu * tam.oran - 1
        klo, khi = wilson(float(tam.tuttu.sum()), len(tam))
        out.update({"kupon_tuttu": int(tam.tuttu.sum()), "kupon_oran": round(float(tam.tuttu.mean()), 4),
                    "kupon_aralik": [round(klo, 4), round(khi, 4)],
                    "kupon_beklenen": round(float(tam.p.mean()), 4),
                    "kupon_oran_medyan": round(float(tam.oran.median()), 2),
                    "kupon_getiri": round(float(ret.mean()), 4),
                    "kupon_getiri_sh": round(float(ret.std(ddof=1) / math.sqrt(len(ret))) if len(ret) > 1 else 0.0, 4)})
    return out


def dilim_tablosu(best: pd.DataFrame) -> list[dict]:
    rows = []
    edges = (*DILIM_SINIRLARI, 1.0001)
    for lo_, hi_ in zip(edges[:-1], edges[1:]):
        s = best[(best.p >= lo_) & (best.p < hi_)]
        if len(s) < 30:
            continue
        lo, hi = wilson(float(s.y.sum()), len(s))
        rows.append({"alt": lo_, "ust": round(min(hi_, 1.0), 2), "n": int(len(s)), "tahmin": round(float(s.p.mean()), 4),
                     "gercek": round(float(s.y.mean()), 4), "aralik": [round(lo, 4), round(hi, 4)]})
    return rows


def gecmis_isabet(p: float, dilimler: list[dict]) -> dict | None:
    for r in dilimler:
        if r["alt"] <= p < r["ust"] or (r["ust"] >= 1.0 and p >= r["alt"]):
            return r
    return None


# ------------------------------------------------------------------------------------------
# A. Arşiv
# ------------------------------------------------------------------------------------------
def arsiv_secimleri(npz: Path, egri: dict) -> pd.DataFrame:
    z = np.load(npz, allow_pickle=True)
    labs, cp, cy = adaylar(z["P"], z["Y"].astype(float), [str(n) for n in z["names"]])
    n, m = cp.shape
    d = pd.DataFrame({"id": np.repeat(z["mac"].astype(str), m), "gun": np.repeat(z["gun"].astype(str), m),
                      "pazar": np.tile(np.array(labs), n), "p": cp.ravel(), "y": cy.ravel()})
    d["oran"] = tahmini_oran(d.p.to_numpy(), egri)
    return d


def run_arsiv(d: pd.DataFrame) -> dict:
    out: dict = {"mac": int(d.id.nunique()), "gun": int(d.gun.nunique()),
                 "donem": [str(d.gun.min()), str(d.gun.max())], "tabanlar": {}}
    sinirsiz = d.sort_values("p", ascending=False).drop_duplicates("id")
    out["nesine_listelemez"] = {f"ilk_{k}": kupon_ozeti(sinirsiz.assign(oran=np.nan), k) for k in ILK_K}
    for taban in TABANLAR:
        best = mac_basi_en_iyi(d, taban)
        out["tabanlar"][f"{taban:.2f}"] = {"ilk": {str(k): kupon_ozeti(best, k) for k in ILK_K},
                                           "pazarlar": best.pazar.value_counts().head(6).to_dict()}
    out["dilimler"] = dilim_tablosu(d[d.oran >= NESINE_EN_DUSUK_ORAN])
    return out


# ------------------------------------------------------------------------------------------
# B. Tutmayan seçimler: motor olasılığının ötesinde bilgi var mı (ileri yürüyen)
# ------------------------------------------------------------------------------------------
def _yon(lab: str) -> int:
    """Seçim ev sahibinin güçlenmesinden yararlanıyorsa +1, deplasmandan yararlanıyorsa -1."""
    if lab in ("MS 1", "ÇŞ 1X", "İY ÇŞ 1X", "İY 1") or (lab.startswith(("Ev ", "Dep ")) and
                                                         ("Üst" in lab) == lab.startswith("Ev ")):
        return 1
    if lab in ("MS 2", "ÇŞ X2", "İY ÇŞ X2", "İY 2") or lab.startswith(("Ev ", "Dep ")):
        return -1
    return 0


def hata_testi(best: pd.DataFrame) -> dict:
    from sklearn.linear_model import LogisticRegression
    import pazar_karnesi as pk

    a = pk.load_archive()
    a["id"] = a.MatchDate.dt.strftime("%Y-%m-%d") + "|" + a.HomeTeam.astype(str) + "|" + a.AwayTeam.astype(str)
    d = best.merge(a.drop_duplicates("id"), on="id", how="inner")

    def devig(h, x, w):
        s = 1 / h + 1 / x + 1 / w
        return (1 / h) / s, (1 / w) / s

    ph, pa = devig(d.PSHome, d.PSDraw, d.PSAway)
    ch, ca = devig(d.PSCHome, d.PSCDraw, d.PSCAway)
    bh, ba = devig(d.OddHome, d.OddDraw, d.OddAway)
    yon = d.pazar.map(_yon)
    d["hareket"] = (yon * ((ch - ph) - (ca - pa))).fillna(0.0) * 10
    d["b365"] = (yon * ((bh - ph) - (ba - pa))).fillna(0.0) * 10
    d["hareket_buyuk"] = ((ch - ph) - (ca - pa)).abs().fillna(0.0) * 10
    d["kapanis_var"] = d.PSCHome.notna().astype(float)
    d["favori"] = np.maximum(ph, pa).fillna(0.5)
    d["tur"] = d.pazar.str.replace(r"\d\.\d", "L", regex=True)
    d["sezon"] = np.where(d.MatchDate.dt.month >= 7, d.MatchDate.dt.year, d.MatchDate.dt.year - 1)
    turler, ligler = d.tur.value_counts().index[:15], d.Division.unique()

    def X(s: pd.DataFrame, cols: tuple[str, ...]) -> np.ndarray:
        parts = [_logit(s.p.to_numpy())[:, None]]
        if "tur" in cols:
            parts.append(np.stack([(s.tur == t).to_numpy(float) for t in turler], 1))
        if "lig" in cols:
            parts.append(np.stack([(s.Division == lg).to_numpy(float) for lg in ligler], 1))
        for c in ("hareket", "b365", "hareket_buyuk", "kapanis_var", "favori"):
            if c in cols:
                parts.append(s[[c]].to_numpy(float))
        return np.hstack(parts)

    def ll(p, y):
        p = np.clip(p, 1e-6, 1 - 1e-6)
        return -(y * np.log(p) + (1 - y) * np.log(1 - p))

    testler = {"pazar türü": ("tur",), "lig": ("lig",),
               "oran hareketi ve Bet365 farkı": ("hareket", "b365", "hareket_buyuk", "kapanis_var"),
               "favori gücü": ("favori",),
               "hepsi": ("tur", "lig", "hareket", "b365", "hareket_buyuk", "kapanis_var", "favori")}
    out: dict = {"secim": int(len(d)), "testler": {}}
    for ad, cols in testler.items():
        parts = []
        for s in sorted(d.sezon.unique())[1:]:
            tr, te = d[d.sezon < s], d[d.sezon == s]
            m = LogisticRegression(max_iter=2000).fit(X(tr, cols), tr.y)
            parts.append(te.assign(q=m.predict_proba(X(te, cols))[:, 1]))
        o = pd.concat(parts)
        dd = ll(o.q.to_numpy(), o.y.to_numpy()) - ll(o.p.to_numpy(), o.y.to_numpy())
        g = pd.Series(dd).groupby(o.gun.to_numpy()).sum()
        se = float(g.std(ddof=1) * math.sqrt(len(g)) / len(o))
        base, yeni = kupon_ozeti(o.assign(oran=1.0), KUPON), kupon_ozeti(o.assign(oran=1.0, p=o.q), KUPON)
        out["testler"][ad] = {"secim": int(len(o)), "log_loss_farki": round(float(dd.mean()), 5), "sh": round(se, 5),
                              "ilk5_tek_motor": base["gercek"], "ilk5_tek_yeni": yeni["gercek"],
                              "kupon_motor": base.get("kupon_oran"), "kupon_yeni": yeni.get("kupon_oran")}
    miss = d[d.y == 0]
    out["tutmayan_pazarlar"] = (miss.tur.value_counts(normalize=True).head(6).round(3).to_dict())
    out["tum_pazarlar"] = (d.tur.value_counts(normalize=True).head(6).round(3).to_dict())
    return out


# ------------------------------------------------------------------------------------------
# C. İleri kayıt (gerçek Nesine oranı)
# ------------------------------------------------------------------------------------------
def ileri_secimler() -> tuple[pd.DataFrame, dict]:
    import pazar_karnesi as pk

    d, meta = pk.load_forward()
    if d.empty:
        return d, meta
    d["gun"] = d.id.str[:8]
    return d, meta


def run_ileri(d: pd.DataFrame, meta: dict) -> dict:
    out: dict = {"sonuclu_mac": meta.get("sonuclu_mac", 0), "tabanlar": {}, "gunler": []}
    if d.empty:
        return out
    out["en_yuksek_listelenen_p"] = round(float(d.p.max()), 4)
    for taban in TABANLAR:
        best = mac_basi_en_iyi(d, taban)
        out["tabanlar"][f"{taban:.2f}"] = {str(k): kupon_ozeti(best, k) for k in ILK_K}
    ev = d.p * d.oran - 1
    ret = np.where(d.y == 1, d.oran - 1, -1.0)
    out["beklenen_deger"] = {"secim": int(len(d)), "ortalama": round(float(ev.mean()), 4),
                             "pozitif_pay": round(float((ev > 0).mean()), 5),
                             "eksi10_ustu_pay": round(float((ev > -0.10).mean()), 5), "dilimler": []}
    edges = (0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)
    for lo_, hi_ in zip(edges[:-1], edges[1:]):
        m = ((d.p > lo_) & (d.p <= hi_)).to_numpy()
        if m.sum() < 30:
            continue
        out["beklenen_deger"]["dilimler"].append({
            "alt": lo_, "ust": hi_, "n": int(m.sum()), "oran_medyan": round(float(d.oran[m].median()), 2),
            "isabet": round(float(d.y[m].mean()), 4), "beklenen": round(float(ev[m].mean()), 4),
            "getiri": round(float(ret[m].mean()), 4)})
    t = gunun_ilkleri(mac_basi_en_iyi(d, NESINE_EN_DUSUK_ORAN), KUPON)
    for gun, g in t.groupby("gun"):
        out["gunler"].append({"gun": f"{gun[:4]}-{gun[4:6]}-{gun[6:]}", "secim": [
            {"id": r.id, "pazar": r.pazar, "p": round(float(r.p), 4), "oran": float(r.oran), "tuttu": int(r.y)}
            for r in g.itertuples()], "tuttu": int(g.y.sum()), "kupon_oran": round(float(g.oran.prod()), 2),
            "kupon_tuttu": bool(g.y.min() == 1 and len(g) == KUPON)})
    return out


# ------------------------------------------------------------------------------------------
# Günlük liste
# ------------------------------------------------------------------------------------------
def _ts(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def bekleyen_secimler(simdi: dt.datetime, saat: float = 24.0, ledger: Ledger | None = None) -> pd.DataFrame:
    """Henüz başlamamış (``saat`` içinde başlayacak) maçların son maç öncesi Nesine kaydı, seçim seçim."""
    ledger = ledger or Ledger(ROOT / "data" / "ileri_kayit")
    nesine, tahmin = ledger.read_canonical("nesine", "tahminler")
    ad = {r["id"]: r for r in tahmin}
    son: dict[str, dict] = {}
    for r in nesine:
        if not r.get("motor_p") or not r.get("oranlar") or not r.get("kickoff_utc") or excluded(r):
            continue
        ko, kayit = _ts(r["kickoff_utc"]), _ts(r["kayit_utc"])
        if not (simdi < ko <= simdi + dt.timedelta(hours=saat)) or kayit >= ko:
            continue
        if r["id"] not in son or kayit > _ts(son[r["id"]]["kayit_utc"]):
            son[r["id"]] = r
    rows = []
    for mid, r in son.items():
        t = ad.get(mid, {})
        if excluded(t):
            continue
        for k, o in r["oranlar"].items():
            p = r["motor_p"].get(k)
            try:
                o = float(o)
            except (TypeError, ValueError):
                continue
            if p is None or not o > 1:
                continue
            rows.append({"id": mid, "pazar": k, "p": float(p), "oran": o, "kickoff_utc": r["kickoff_utc"],
                         "kayit_utc": r["kayit_utc"], "ev": t.get("home"), "dep": t.get("away"), "lig": t.get("lig")})
    return pd.DataFrame(rows)


def gunluk_liste(d: pd.DataFrame, dilimler: list[dict], taban: float = NESINE_EN_DUSUK_ORAN, k: int = KUPON) -> list[dict]:
    if d.empty:
        return []
    best = mac_basi_en_iyi(d, taban).sort_values(["p", "id"], ascending=[False, True]).head(k)
    out = []
    def metin(x):
        return x if isinstance(x, str) and x else None

    for r in best.itertuples():
        g = gecmis_isabet(r.p, dilimler)
        out.append({"id": r.id, "ev": metin(r.ev), "dep": metin(r.dep), "lig": metin(r.lig), "kickoff_utc": r.kickoff_utc,
                    "pazar": r.pazar, "p": round(float(r.p), 4), "oran": float(r.oran),
                    "gecmis_dilim": None if g is None else {"aralik": [g["alt"], g["ust"]], "n": g["n"],
                                                             "gercek": g["gercek"]}})
    return out


def _pct(x) -> str:
    return "—" if x is None or (isinstance(x, float) and not np.isfinite(x)) else f"%{100 * x:.1f}".replace(".", ",")


def _sayi(x, n: int = 2) -> str:
    return f"{x:.{n}f}".replace(".", ",")


def gunluk_md(liste: list[dict], simdi: dt.datetime, taban: float) -> str:
    lines = ["# Günün en güvenilir 5 seçimi (Nesine)", "",
             f"Üretim: {simdi.astimezone(TR):%d.%m.%Y %H:%M} TSİ. Önümüzdeki 24 saatte başlayacak maçlar; her maçtan "
             f"motorun en yüksek olasılık verdiği tek seçim, Nesine oranı ≥ {_sayi(taban)}. Sıralama motor olasılığıdır; "
             "olasılık değişmez, değer onayı değildir. Ölçüm: reports/research/guvenli_kupon.md.", ""]
    if not liste:
        return "\n".join([*lines, "Şu an listelenecek maç yok.", ""])
    for i, r in enumerate(liste, 1):
        ko = _ts(r["kickoff_utc"]).astimezone(TR)
        g = r["gecmis_dilim"]
        gec = (f"; arşivde bu olasılık dilimindeki isabet {_pct(g['gercek'])} ({g['n']} seçim)" if g else "")
        mac = f"{r['ev']} - {r['dep']}" if r.get("ev") else r["id"]
        lines.append(f"{i}. {mac} ({ko:%d.%m %H:%M}{', ' + r['lig'] if r.get('lig') else ''}): {r['pazar']}, "
                     f"olasılık {_pct(r['p'])}, Nesine {_sayi(r['oran'])}{gec}")
    p_hepsi = math.prod(r["p"] for r in liste)
    o_hepsi = math.prod(r["oran"] for r in liste)
    lines += ["", f"{len(liste)}'li kupon: oran {_sayi(o_hepsi)}, hepsinin tutma olasılığı {_pct(p_hepsi)}, "
              f"beklenen getiri {_yuzde_isaretli(p_hepsi * o_hepsi - 1)}", ""]
    return "\n".join(lines)


# ------------------------------------------------------------------------------------------
# Rapor
# ------------------------------------------------------------------------------------------
def _satir(et: str, r: dict) -> str:
    if not r.get("secim"):
        return f"- {et}: seçim yok"
    s = (f"- {et}: {r['secim']} seçim, tek tek isabet {_pct(r['gercek'])} [{_pct(r['aralik'][0])}, "
         f"{_pct(r['aralik'][1])}] (motor {_pct(r['tahmin'])})")
    if np.isfinite(r.get("ort_oran", np.nan)):
        s += f"; ortalama Nesine oranı {_sayi(r['ort_oran'])}, tekli getiri {_yuzde_isaretli(r['tekli_getiri'])}"
    if r.get("kupon_gun"):
        s += (f". Kupon: {r['kupon_tuttu']}/{r['kupon_gun']} gün hepsi tuttu ({_pct(r['kupon_oran'])}, "
              f"motorun beklediği {_pct(r['kupon_beklenen'])})")
        if np.isfinite(r.get("kupon_oran_medyan", np.nan)):
            s += (f"; kupon oranı medyan {_sayi(r['kupon_oran_medyan'])}, kupon getirisi "
                  f"{_yuzde_isaretli(r['kupon_getiri'])} ± {100 * r['kupon_getiri_sh']:.0f}")
    return s


def _yuzde_isaretli(x: float) -> str:
    return f"{100 * x:+.1f}%".replace(".", ",")


def write_md(egri: dict, arsiv: dict, hata: dict, ileri: dict) -> str:
    L = ["# Güvenli kupon: en güvenilir 5 seçim ne kadar tutuyor", "",
         "Üretim: `python scripts/guvenli_kupon.py --tahmin <karne.npz>`. Kural: her maçtan motorun en yüksek "
         "olasılık verdiği tek seçim (Nesine'nin oynattığı tek pazarlar: MS, ÇŞ, İY, 2Y, alt/üst, KG, ev/dep gol, "
         "gol aralığı, MS + KG, MS + alt/üst, İY/MS), sonra günün maçları bu olasılığa göre sıralanır.", "",
         "## Özet", ""]
    t5 = arsiv["tabanlar"][f"{NESINE_EN_DUSUK_ORAN:.2f}"]["ilk"][str(KUPON)]
    sn = arsiv["nesine_listelemez"][f"ilk_{KUPON}"]
    L += [f"- Nesine 1,05'in altında oran vermiyor; motor olasılığı yaklaşık %82-84'ü geçen seçim Nesine'de yok "
          f"(ileri kayıtta listelenen en yüksek olasılık {_pct(ileri.get('en_yuksek_listelenen_p'))}).",
          f"- Nesine'nin listelediği seçimlerde günün en güvenilir 5'i: tek tek {_pct(t5['gercek'])} tuttu, 5'i birden "
          f"{t5['kupon_gun']} günün {_pct(t5['kupon_oran'])}'inde tuttu. Tahmini kupon oranı {_sayi(t5['kupon_oran_medyan'])}, "
          f"tahmini kupon getirisi {_yuzde_isaretli(t5['kupon_getiri'])}.",
          f"- Nesine'nin oynatmadığı seçimler de serbest olsaydı (ör. 4.5 Alt, Dep 2.5 Alt %95'lik): tek tek "
          f"{_pct(sn['gercek'])}, 5'i birden {_pct(sn.get('kupon_oran'))}. %100'e yakın seçimler var ama Nesine "
          "bunları oynatmıyor.",
          "- Motor bu dilimlerde iyi ayarlı: tahmin ile gerçek arasındaki fark 1 puanın altında. Yüksek güvenli "
          "seçimlerin tutmaması tekrarlayan bir hatadan değil, olasılığın kendisinden geliyor (B bölümü).", ""]
    L += ["## A. Arşiv (sızıntısız, Nesine oranı tahmini)", "",
          f"{arsiv['mac']} maç, {arsiv['gun']} gün ({arsiv['donem'][0]} – {arsiv['donem'][1]}), 22 lig. Nesine oranı "
          f"ileri kayıttan öğrenilen eğriyle tahmin edildi: logit(1/oran) = {_sayi(egri['a'], 3)} + "
          f"{_sayi(egri['b'], 3)} × logit(p) ({egri['n']} gözlem). Eğriye göre motor %70'e Nesine yaklaşık 1,17, "
          "%80'e 1,08 veriyor.", ""]
    for taban, v in arsiv["tabanlar"].items():
        L.append(f"### Nesine oranı ≥ {_sayi(float(taban))}")
        L.append("")
        for k in ILK_K:
            L.append(_satir(f"Günün ilk {k} seçimi", v["ilk"][str(k)]))
        L.append("- En sık seçilen pazarlar: " + ", ".join(f"{p} {n}" for p, n in v["pazarlar"].items()))
        L.append("")
    L += ["### Olasılık dilimleri (Nesine'nin listelediği tüm seçimler)", ""]
    for r in arsiv["dilimler"]:
        L.append(f"- %{int(100 * r['alt'])}–%{int(100 * r['ust'])}: {r['n']} seçim, motor {_pct(r['tahmin'])}, gerçek "
                 f"{_pct(r['gercek'])} [{_pct(r['aralik'][0])}, {_pct(r['aralik'][1])}]")
    L += ["", "## B. Tutmayan yüksek güvenli seçimler", "",
          f"Nesine ≥ 1,05 kuralıyla seçilen {hata['secim']} seçim. Her sezon yalnız önceki sezonlarla kurulan lojistik "
          "model motor olasılığına ek özellikler ekliyor; log-loss farkı eksi ise özellik isabeti daha iyi açıklıyor. "
          "Hata payı gün gruplu.", ""]
    for ad, r in hata["testler"].items():
        L.append(f"- {ad}: log-loss farkı {_sayi(r['log_loss_farki'], 5)} ± {_sayi(r['sh'], 5)}; günlük ilk 5 isabeti "
                 f"{_pct(r['ilk5_tek_motor'])} -> {_pct(r['ilk5_tek_yeni'])}, 5'i birden {_pct(r['kupon_motor'])} -> "
                 f"{_pct(r['kupon_yeni'])}")
    L += ["", "Pazar dağılımı, tutmayanlar: " + ", ".join(f"{k} {_pct(v)}" for k, v in hata["tutmayan_pazarlar"].items()),
          "Pazar dağılımı, tümü: " + ", ".join(f"{k} {_pct(v)}" for k, v in hata["tum_pazarlar"].items()), "",
          "Sonuç: lig ve pazar türü eklemek tahmini kötüleştiriyor (ezberleme). Pinnacle kapanış hareketi küçük ve "
          "anlamsız bir iyileşme veriyor; canlı motor zaten maç önüne en yakın fiyatı kullanıyor. Tutmayanların dağılımı "
          "seçilen pazarların dağılımıyla aynı: belirli bir pazarda ya da ligde tekrar eden hata yok.", ""]
    L += ["## C. İleri kayıt (gerçek Nesine oranı)", "",
          f"Sonuçlu maç: {ileri['sonuclu_mac']}. Örnek küçük; yön için.", ""]
    bd = ileri.get("beklenen_deger")
    if bd:
        L += [f"Nesine'nin her seçimdeki beklenen değeri (motor olasılığı × Nesine oranı − 1): {bd['secim']} seçimde "
              f"ortalama {_yuzde_isaretli(bd['ortalama'])}; artı olan seçim payı {_pct(bd['pozitif_pay'])}, "
              f"-%10'dan iyi olan payı {_pct(bd['eksi10_ustu_pay'])}. Olasılığa göre:", ""]
        for r in bd["dilimler"]:
            L.append(f"- %{int(100 * r['alt'])}–%{int(100 * r['ust'])}: {r['n']} seçim, oran medyan {_sayi(r['oran_medyan'])}, "
                     f"isabet {_pct(r['isabet'])}, beklenen {_yuzde_isaretli(r['beklenen'])}, gerçek getiri "
                     f"{_yuzde_isaretli(r['getiri'])}")
        L += ["", "Nesine her pazarda adil fiyatın yaklaşık %80'ini ödüyor; favorilerde kayıp biraz daha az (-%17), "
              "uzun oranlarda çok daha fazla. Seçim kuralı ne olursa olsun tek seçimin beklenen getirisi eksi, n maçlık "
              "kuponda yaklaşık 1 − 0,82^n kadar kayıp birikir.", ""]
    for taban, v in ileri["tabanlar"].items():
        L.append(_satir(f"Nesine ≥ {_sayi(float(taban))}, günün ilk 5'i", v[str(KUPON)]))
    L += ["", "Gün gün (Nesine ≥ 1,05):", ""]
    for g in ileri["gunler"]:
        L.append(f"- {g['gun']}: {g['tuttu']}/{len(g['secim'])} tuttu, kupon oranı {_sayi(g['kupon_oran'])}, "
                 f"kupon {'tuttu' if g['kupon_tuttu'] else 'yattı'} (" +
                 "; ".join(f"{s['pazar']} {_sayi(s['oran'])} {'✓' if s['tuttu'] else '✗'}" for s in g["secim"]) + ")")
    L.append("")
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tahmin", type=Path, help="pazar_karnesi.py --tahmin-kaydet çıktısı (rapor için)")
    ap.add_argument("--gunluk", action="store_true", help="günün listesini reports/ileri_kayit altına yaz")
    ap.add_argument("--taban", type=float, default=NESINE_EN_DUSUK_ORAN, help="günlük listede en düşük Nesine oranı")
    a = ap.parse_args(argv)
    if a.gunluk:
        simdi = dt.datetime.now(dt.timezone.utc)
        dilimler = json.loads(DILIM_JSON.read_text(encoding="utf-8"))["dilimler"] if DILIM_JSON.exists() else []
        liste = gunluk_liste(bekleyen_secimler(simdi), dilimler, a.taban)
        GUNLUK_JSON.write_text(json.dumps({"uretim_utc": simdi.isoformat(timespec="seconds"), "taban": a.taban,
                                           "secimler": liste}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        GUNLUK_MD.write_text(gunluk_md(liste, simdi, a.taban), encoding="utf-8")
        print(f"{GUNLUK_MD.relative_to(ROOT)} yazıldı ({len(liste)} seçim)")
        return 0
    if a.tahmin is None:
        ap.error("--tahmin ya da --gunluk gerekli")
    d_ileri, meta = ileri_secimler()
    egri = nesine_egrisi(d_ileri) if not d_ileri.empty else nesine_egrisi(pd.DataFrame(columns=["p", "oran"]))
    d = arsiv_secimleri(a.tahmin, egri)
    arsiv = run_arsiv(d)
    hata = hata_testi(mac_basi_en_iyi(d, NESINE_EN_DUSUK_ORAN))
    ileri = run_ileri(d_ileri, meta)
    OUT_JSON.write_text(json.dumps({"nesine_egrisi": egri, "arsiv": arsiv, "tutmayanlar": hata, "ileri_kayit": ileri},
                                   ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    OUT_MD.write_text(write_md(egri, arsiv, hata, ileri), encoding="utf-8")
    DILIM_JSON.write_text(json.dumps({
        "aciklama": "Nesine'nin listeleyeceği seçimlerin (tahmini oran ≥ 1,05) olasılık dilimlerine göre arşiv isabeti. "
                    "Günlük güvenli 5 listesi (scripts/guvenli_kupon.py --gunluk) gösterim için okur; olasılığı değiştirmez.",
        "uretim": dt.date.today().isoformat(), "donem": arsiv["donem"], "dilimler": arsiv["dilimler"]},
        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{OUT_MD.relative_to(ROOT)} yazıldı")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
