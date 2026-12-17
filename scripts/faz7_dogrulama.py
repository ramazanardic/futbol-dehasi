"""Faz 6 motorunun Faz 7 doğrulaması: kronolojik walk-forward, öncesi ve sonrası karşılaştırması.

    python scripts/ozellik_uret.py       # özellik tablosu (bir kez)
    python scripts/faz7_dogrulama.py     # taban modeller + stacking + bütün pazarlar + kademe + CLV/ROI

Rastgele bölme yoktur. Zincir:

1. Taban modeller (örneklem dışı): Dixon-Coles (lig başına aylık), LightGBM (özelliklerle, 6 aylık bloklar),
   marjsız açılış fiyatı, marjsız Pinnacle kapanışı.
2. Stacking: 3 aylık bloklar; meta model yalnız önceki blokların örneklem dışı tahminleriyle eğitilir.
3. Bütün gol ve yarı pazarları ortak matristen (``ortak_matris``) türetilir.
4. Güven kademesi eşikleri, her çeyrekte yalnız önceki çeyreklerin tahminlerinden öğrenilir; Tier A için %80
   konformal kümesinin tek elemanı olma şartı (gün kapanışlı kayan konformal).
5. CLV / ROI: açılış fiyatına karşı en az %4 avantajlı, oranı en az 1,25 ve avantajı %50'den az seçimler; sabit
   1 birim; kapanış fiyatına göre CLV.
6. Korner: LightGBM Poisson beklentisi + Negatif Binom dağılımı, mevcut takım oranı modeline karşı.

Varyantlar:

* ``oncesi_ilk_motor``: Dixon-Coles tek başına (fiyatsız maçlarda İlk Motor'un çekirdeği).
* ``oncesi_kapanis``: Pinnacle kapanışı (Kapanış Motoru'nun girdisi).
* ``referans_acilis``: marjsız açılış fiyatı tek başına (stack'in piyasa girdisi; katkıyı ayırmak için).
* ``sonrasi_t60``: DC + LightGBM + açılış fiyatı stacking'i (T-60 uyumlu; kapanış fiyatı yok).
* ``sonrasi_kapanis``: DC + LightGBM + kapanış fiyatı stacking'i (maç önü canlı fiyata en yakın üst sınır).

Çıktı: ``reports/research/faz7_dogrulama.{json,md}``.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import sys
import time

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.evaluation.konformal import KayanKonformal  # noqa: E402
from quantfoot.features.ozellik_katmani import katman_sutunlari  # noqa: E402
from quantfoot.markets.corners_cards import CornerCardRatings, CornerDistribution  # noqa: E402
from quantfoot.models.dc_walk_forward import dc_oof  # noqa: E402
from quantfoot.models.guven_kademesi import esikleri_ogren, kademe  # noqa: E402
from quantfoot.models.kapanis_motoru import devig_power_batch, score_grid_from_market  # noqa: E402
from quantfoot.models.ozellik_gbm import GbmAyar, dogrulama_arg, walk_forward_gbm  # noqa: E402
from quantfoot.models.stacking import walk_forward_stack  # noqa: E402
from quantfoot.models.yari_motoru import apply_score_factors, half_markets, joint, load_params  # noqa: E402

CACHE = ROOT / "reports" / "research" / "ozellik_cache"
OUT = ROOT / "reports" / "research" / "faz7_dogrulama"
VARYANTLAR = ("oncesi_ilk_motor", "oncesi_kapanis", "referans_acilis", "sonrasi_t60", "sonrasi_kapanis")


# ---------------------------------------------------------------- metrikler
def ikili_metrik(p: np.ndarray, y: np.ndarray) -> dict[str, float]:
    p = np.clip(np.asarray(p, float), 1e-9, 1 - 1e-9)
    y = np.asarray(y, float)
    kova = np.minimum((p * 10).astype(int), 9)
    ece = sum(abs(y[kova == b].mean() - p[kova == b].mean()) * (kova == b).mean() for b in range(10)
              if (kova == b).any())
    return {"log_loss": float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))),
            "brier": float(np.mean((p - y) ** 2)), "ece": float(ece)}


def coklu_metrik(p: np.ndarray, y: np.ndarray) -> dict[str, float]:
    p = np.clip(p, 1e-9, 1)
    oh = np.eye(p.shape[1])[y]
    pmax = p.max(1)
    dogru = (p.argmax(1) == y).astype(float)
    kova = np.minimum((pmax * 10).astype(int), 9)
    ece = sum(abs(dogru[kova == b].mean() - pmax[kova == b].mean()) * (kova == b).mean() for b in range(10)
              if (kova == b).any())
    return {"log_loss": float(-np.mean(np.log(p[np.arange(len(y)), y]))),
            "brier": float(np.mean(np.sum((p - oh) ** 2, 1))), "ece": float(ece)}


def dusus(egri: np.ndarray) -> float:
    if not len(egri):
        return 0.0
    kum = np.cumsum(egri)
    return float(np.max(np.maximum.accumulate(np.concatenate([[0.0], kum]))[1:] - kum))


# ---------------------------------------------------------------- tabanlar
def tabanlari_kur(tablo: pd.DataFrame, gbm_bas: str, yenile: bool) -> dict[str, np.ndarray]:
    yol = CACHE / "faz7_tabanlar.pkl"
    if yol.exists() and not yenile:
        return pd.read_pickle(yol)
    y1 = np.where(tablo.FTHome > tablo.FTAway, 0, np.where(tablo.FTHome == tablo.FTAway, 1, 2))
    y2 = ((tablo.FTHome + tablo.FTAway) > 2.5).astype(int).to_numpy()
    istat = [c for k in ("guc", "form", "yari", "lig") for c in katman_sutunlari(tablo.columns, k)]
    t0 = time.time()
    dc = dc_oof(tablo, gbm_bas)
    print(f"DC {time.time() - t0:.0f} sn", flush=True)
    t0 = time.time()
    g1 = walk_forward_gbm(tablo.MatchDate, tablo[istat], y1, bas=gbm_bas, adim_ay=6)
    g2 = walk_forward_gbm(tablo.MatchDate, tablo[istat], y2, bas=gbm_bas, adim_ay=6)
    print(f"GBM {time.time() - t0:.0f} sn", flush=True)
    tb = {"dc_1x2": dc[["dc_1", "dc_x", "dc_2"]].to_numpy(float),
          "dc_ou": np.column_stack([1 - dc.dc_ust25, dc.dc_ust25]).astype(float),
          "gbm_1x2": g1, "gbm_ou": g2,
          "acilis_1x2": tablo[["pz_ac_1", "pz_ac_x", "pz_ac_2"]].to_numpy(float),
          "acilis_ou": np.column_stack([1 - tablo.pz_ac_ust25, tablo.pz_ac_ust25]).astype(float),
          "kapanis_1x2": devig_power_batch(tablo[["PSCHome", "PSCDraw", "PSCAway"]].to_numpy(float))}
    kou = devig_power_batch(tablo[["PSCOver25", "PSCUnder25"]].to_numpy(float))
    tb["kapanis_ou"] = kou[:, ::-1].copy()
    pd.to_pickle(tb, yol)
    return tb


def korner_tabani(tablo: pd.DataFrame) -> np.ndarray:
    """Mevcut korner modeli (takım oranları), gün kapanışlı; (n, 2) beklenen ev/dep korner."""
    r = CornerCardRatings()
    out = np.full((len(tablo), 2), np.nan)
    bekleyen: list[tuple] = []
    gun = None
    for i, row in enumerate(tablo[["MatchDate", "Division", "HomeTeam", "AwayTeam", "HomeCorners",
                                   "AwayCorners"]].itertuples(index=False)):
        if gun is not None and row.MatchDate != gun:
            for b in bekleyen:
                r.update(*b)
            bekleyen.clear()
        gun = row.MatchDate
        e = r.expected(row.HomeTeam, row.AwayTeam, row.Division)
        out[i] = [e["corners_home"], e["corners_away"]]
        bekleyen.append((row.HomeTeam, row.AwayTeam, row.Division, float(row.HomeCorners), float(row.AwayCorners),
                         np.nan, np.nan))
    return out


# ---------------------------------------------------------------- pazarlar
def pazar_olasiliklari(p1x2: np.ndarray, pou: np.ndarray, lig: np.ndarray) -> dict[str, np.ndarray]:
    """Ortak matristen maç sonu ve yarı pazarları; (n,) diziler."""
    prm = load_params()
    n = len(p1x2)
    adlar = ("KG Var", "3.5 Üst", "4.5 Üst", "5.5 Üst", "İY 1", "İY X", "İY 2", "İY 0.5 Üst", "İY 1.5 Üst",
             "2Y 1", "2Y X", "2Y 2", "2Y 1.5 Üst", "İki Yarıda KG Var")
    out = {a: np.full(n, np.nan) for a in adlar}
    ok = np.isfinite(p1x2).all(1) & np.isfinite(pou)
    idx = np.flatnonzero(ok)
    for s in range(0, len(idx), 2000):
        parca = idx[s:s + 2000]
        grids = score_grid_from_market(p1x2[parca], pou[parca])
        for i, g in zip(parca, grids, strict=True):
            g = apply_score_factors(g, prm.score_factors)
            j = joint(g / g.sum(), prm.table(str(lig[i])))
            hm = half_markets(j / j.sum())
            ft = g / g.sum()
            h, a = np.indices(ft.shape)
            out["KG Var"][i] = ft[(h > 0) & (a > 0)].sum()
            for ad in adlar[1:]:
                out[ad][i] = hm[ad]
    return out


def sonuclar(tablo: pd.DataFrame) -> dict[str, np.ndarray]:
    h, a = tablo.FTHome.to_numpy(float), tablo.FTAway.to_numpy(float)
    h1, a1 = tablo.HTHome.to_numpy(float), tablo.HTAway.to_numpy(float)
    h2, a2 = h - h1, a - a1
    yari = np.isfinite(h1) & np.isfinite(a1)

    def ikili(kosul: np.ndarray, gecerli: np.ndarray | None = None) -> np.ndarray:
        v = kosul.astype(float)
        if gecerli is not None:
            v[~gecerli] = np.nan
        return v

    return {"KG Var": ikili((h > 0) & (a > 0)), "3.5 Üst": ikili(h + a > 3.5), "4.5 Üst": ikili(h + a > 4.5),
            "5.5 Üst": ikili(h + a > 5.5), "İY 1": ikili(h1 > a1, yari), "İY X": ikili(h1 == a1, yari),
            "İY 2": ikili(h1 < a1, yari), "İY 0.5 Üst": ikili(h1 + a1 > 0.5, yari),
            "İY 1.5 Üst": ikili(h1 + a1 > 1.5, yari), "2Y 1": ikili(h2 > a2, yari), "2Y X": ikili(h2 == a2, yari),
            "2Y 2": ikili(h2 < a2, yari), "2Y 1.5 Üst": ikili(h2 + a2 > 1.5, yari),
            "İki Yarıda KG Var": ikili((h1 > 0) & (a1 > 0) & (h2 > 0) & (a2 > 0), yari)}


# ---------------------------------------------------------------- kademe
def kademeler(tarih: pd.Series, p: np.ndarray, y: np.ndarray, tekil: np.ndarray, bas: str,
              min_n: int = 200) -> dict[str, dict[str, float]]:
    """Her çeyrekte yalnız önceki tahminlerle öğrenilen eşiklerle en olası seçimin kademesi."""
    t = pd.to_datetime(tarih).reset_index(drop=True)
    secim = p.argmax(1)
    ps = p[np.arange(len(p)), secim]
    isabet = (secim == y).astype(float)
    etiket = np.array(["-"] * len(p), dtype=object)
    ceyrekler = pd.date_range(pd.Timestamp(bas), t.max() + pd.offsets.QuarterBegin(1), freq="QS")
    for b0, b1 in zip(ceyrekler[:-1], ceyrekler[1:], strict=True):
        once = (t < b0).to_numpy() & np.isfinite(ps)
        test = ((t >= b0) & (t < b1)).to_numpy() & np.isfinite(ps)
        if once.sum() < 2000 or not test.any():
            continue
        e = esikleri_ogren(ps[once], isabet[once], min_n=min_n)
        for i in np.flatnonzero(test):
            etiket[i] = kademe(float(ps[i]), e, konformal_tekil=bool(tekil[i]) if tekil[i] >= 0 else None)
    degerlendirilen = etiket != "-"
    out = {"degerlendirilen": int(degerlendirilen.sum())}
    for k in ("A", "B", "C", "PAS"):
        m = etiket == k
        out[k] = {"n": int(m.sum()), "kapsama": float(m.sum() / max(degerlendirilen.sum(), 1)),
                  "isabet": float(isabet[m].mean()) if m.any() else None,
                  "ort_olasilik": float(ps[m].mean()) if m.any() else None}
    return out


def konformal_tekil(tarih: pd.Series, p: np.ndarray, y: np.ndarray, alpha: float = 0.2) -> np.ndarray:
    """Seçim %80 konformal kümesinin tek elemanı mı (1/0); eşik yoksa -1. Gün kapanışlı."""
    k = KayanKonformal(pencere=4000)
    out = np.full(len(p), -1, dtype=int)
    t = pd.to_datetime(tarih).to_numpy()
    gun = None
    for i in range(len(p)):
        if not np.isfinite(p[i]).all():
            continue
        if gun is not None and t[i] != gun:
            k.gunu_kapat()
        gun = t[i]
        kume = k.kume(p[i], alpha)
        if kume is not None:
            out[i] = int(len(kume) == 1 and kume[0] == int(np.argmax(p[i])))
        k.sonuc_ekle(p[i], int(y[i]))
    return out


# ---------------------------------------------------------------- CLV / ROI
def deger_testi(p: np.ndarray, oran_ac: np.ndarray, oran_kp: np.ndarray, kp_adil: np.ndarray, y: np.ndarray,
                esik: float = 0.04) -> dict[str, float]:
    """En yüksek avantajlı tek seçim/maç; açılış fiyatından sabit 1 birim."""
    avantaj = p * oran_ac - 1
    avantaj[~np.isfinite(avantaj)] = -np.inf
    avantaj[(oran_ac < 1.25) | (avantaj >= 0.5)] = -np.inf
    secim = avantaj.argmax(1)
    av = avantaj[np.arange(len(p)), secim]
    m = av >= esik
    if not m.any():
        return {"n": 0}
    i = np.flatnonzero(m)
    s = secim[m]
    o_ac, o_kp = oran_ac[i, s], oran_kp[i, s]
    kazanc = np.where(y[i] == s, o_ac - 1, -1.0)
    clv = o_ac / o_kp - 1
    clv_adil = kp_adil[i, s] * o_ac - 1
    ok = np.isfinite(clv)
    return {"n": int(m.sum()), "roi": float(kazanc.mean()), "kar_birim": float(kazanc.sum()),
            "max_dusus_birim": dusus(kazanc), "ort_clv": float(np.nanmean(clv[ok])) if ok.any() else None,
            "ort_clv_adil": float(np.nanmean(clv_adil[ok])) if ok.any() else None,
            "pozitif_clv_orani": float((clv[ok] > 0).mean()) if ok.any() else None,
            "isabet": float((y[i] == s).mean()), "ort_oran": float(o_ac.mean())}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--gbm-bas", default="2022-01-01")
    ap.add_argument("--bas", default="2023-01-01", help="stacking ve değerlendirme başlangıcı")
    ap.add_argument("--yenile", action="store_true", help="taban model önbelleğini yeniden üret")
    args = ap.parse_args(argv)
    tablo = pd.read_pickle(CACHE / "ozellikler.pkl").sort_values("MatchDate", kind="stable").reset_index(drop=True)
    tablo["MatchDate"] = pd.to_datetime(tablo["MatchDate"])
    y1 = np.where(tablo.FTHome > tablo.FTAway, 0, np.where(tablo.FTHome == tablo.FTAway, 1, 2))
    y2 = ((tablo.FTHome + tablo.FTAway) > 2.5).astype(int).to_numpy()
    tb = tabanlari_kur(tablo, args.gbm_bas, args.yenile)
    t0 = time.time()
    st = {}
    for ad, piyasa in (("sonrasi_t60", "acilis"), ("sonrasi_kapanis", "kapanis")):
        st[(ad, "1x2")], st[(ad, "1x2_kume")] = walk_forward_stack(
            tablo.MatchDate, {"dc": tb["dc_1x2"], "gbm": tb["gbm_1x2"], piyasa: tb[f"{piyasa}_1x2"]}, y1, bas=args.bas)
        st[(ad, "ou")], _ = walk_forward_stack(
            tablo.MatchDate, {"dc": tb["dc_ou"], "gbm": tb["gbm_ou"], piyasa: tb[f"{piyasa}_ou"]}, y2, bas=args.bas)
    print(f"stacking {time.time() - t0:.0f} sn", flush=True)
    p1 = {"oncesi_ilk_motor": tb["dc_1x2"], "oncesi_kapanis": tb["kapanis_1x2"], "referans_acilis": tb["acilis_1x2"],
          "sonrasi_t60": st[("sonrasi_t60", "1x2")], "sonrasi_kapanis": st[("sonrasi_kapanis", "1x2")]}
    pou = {"oncesi_ilk_motor": tb["dc_ou"], "oncesi_kapanis": tb["kapanis_ou"], "referans_acilis": tb["acilis_ou"],
           "sonrasi_t60": st[("sonrasi_t60", "ou")], "sonrasi_kapanis": st[("sonrasi_kapanis", "ou")]}
    test = (tablo.MatchDate >= args.bas).to_numpy()
    ortak = test.copy()
    for v in VARYANTLAR:
        ortak &= np.isfinite(p1[v]).all(1) & np.isfinite(pou[v]).all(1)
    print("ortak maç", int(ortak.sum()), flush=True)
    sonuc: dict = {"tarih": dt.date.today().isoformat(), "bas": args.bas, "gbm_bas": args.gbm_bas,
                   "ortak_mac": int(ortak.sum()), "pazarlar": {}, "lig": {}, "kademe": {}, "deger": {},
                   "korner": {}, "stack_kume_payi": {}}
    sonuc["pazarlar"]["MS 1X2"] = {v: coklu_metrik(p1[v][ortak], y1[ortak]) for v in VARYANTLAR}
    sonuc["pazarlar"]["2.5 Üst"] = {v: ikili_metrik(pou[v][ortak, 1], y2[ortak]) for v in VARYANTLAR}
    # ortak matristen türetilen pazarlar
    t0 = time.time()
    gercek = sonuclar(tablo)
    idx = np.flatnonzero(ortak)
    turev = {v: pazar_olasiliklari(p1[v][idx], pou[v][idx, 1], tablo.Division.to_numpy()[idx]) for v in VARYANTLAR}
    print(f"ortak matris pazarları {time.time() - t0:.0f} sn", flush=True)
    for ad in turev[VARYANTLAR[0]]:
        yv = gercek[ad][idx]
        ok = np.isfinite(yv)
        for v in VARYANTLAR:
            ok &= np.isfinite(turev[v][ad])
        sonuc["pazarlar"][ad] = {v: {**ikili_metrik(turev[v][ad][ok], yv[ok]), "n": int(ok.sum())}
                                 for v in VARYANTLAR}
    # lig kırılımı
    for lig in sorted(tablo.Division[ortak].unique()):
        m = ortak & (tablo.Division == lig).to_numpy()
        if m.sum() >= 300:
            sonuc["lig"][lig] = {"n": int(m.sum()),
                                 **{v: round(coklu_metrik(p1[v][m], y1[m])["log_loss"], 5) for v in VARYANTLAR}}
    # kademe
    for v in ("oncesi_ilk_motor", "oncesi_kapanis", "sonrasi_t60", "sonrasi_kapanis"):
        tek = konformal_tekil(tablo.MatchDate, p1[v], y1)
        sonuc["kademe"][f"{v}|MS 1X2"] = kademeler(tablo.MatchDate[ortak], p1[v][ortak], y1[ortak], tek[ortak],
                                                    bas="2023-07-01")
        tek2 = konformal_tekil(tablo.MatchDate, pou[v], y2)
        sonuc["kademe"][f"{v}|2.5"] = kademeler(tablo.MatchDate[ortak], pou[v][ortak], y2[ortak], tek2[ortak],
                                                 bas="2023-07-01")
    # fiyatsız maç senaryosu: piyasa girdisi olmadan DC + LightGBM stacking'i, DC'ye karşı (bütün test maçları)
    fs, _ = walk_forward_stack(tablo.MatchDate, {"dc": tb["dc_1x2"], "gbm": tb["gbm_1x2"]}, y1, bas=args.bas,
                               gerekli=("dc", "gbm"))
    fs_ou, _ = walk_forward_stack(tablo.MatchDate, {"dc": tb["dc_ou"], "gbm": tb["gbm_ou"]}, y2, bas=args.bas,
                                  gerekli=("dc", "gbm"))
    fm = test & np.isfinite(fs).all(1) & np.isfinite(tb["dc_1x2"]).all(1)
    fm_ou = test & np.isfinite(fs_ou).all(1) & np.isfinite(tb["dc_ou"]).all(1)
    sonuc["fiyatsiz"] = {"MS 1X2": {"n": int(fm.sum()), "oncesi_ilk_motor": coklu_metrik(tb["dc_1x2"][fm], y1[fm]),
                                    "sonrasi_dc_gbm": coklu_metrik(fs[fm], y1[fm])},
                         "2.5 Üst": {"n": int(fm_ou.sum()),
                                     "oncesi_ilk_motor": ikili_metrik(tb["dc_ou"][fm_ou, 1], y2[fm_ou]),
                                     "sonrasi_dc_gbm": ikili_metrik(fs_ou[fm_ou, 1], y2[fm_ou])}}
    # üretim dosyası: Kapanış Motoru olasılıkları için kademe eşikleri (bütün geçmişten)
    kademe_dosyasi_yaz(tablo, tb, y1, y2, sonuc["kademe"])
    # değer, CLV, ROI (açılış Pinnacle fiyatı alınabilir fiyat sayılır)
    ac_oran = tablo[["PSHome", "PSDraw", "PSAway"]].to_numpy(float)
    kp_oran = tablo[["PSCHome", "PSCDraw", "PSCAway"]].to_numpy(float)
    dm = ortak & np.isfinite(ac_oran).all(1) & np.isfinite(kp_oran).all(1)
    for v in ("oncesi_ilk_motor", "sonrasi_t60"):
        sonuc["deger"][f"{v}|MS 1X2"] = deger_testi(p1[v][dm], ac_oran[dm], kp_oran[dm], tb["kapanis_1x2"][dm], y1[dm])
    kume = pd.Series(st[("sonrasi_t60", "1x2_kume")])[test]
    sonuc["stack_kume_payi"] = {str(k): round(float(v), 4) for k, v in kume.value_counts(normalize=True).items()}
    # korner
    sonuc["korner"] = korner_degerlendir(tablo, args.gbm_bas, args.bas)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.with_suffix(".json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=1, default=float) + "\n",
                                        encoding="utf-8")
    OUT.with_suffix(".md").write_text(rapor(sonuc), encoding="utf-8")
    print(rapor(sonuc))
    return 0


def kademe_dosyasi_yaz(tablo: pd.DataFrame, tb: dict[str, np.ndarray], y1: np.ndarray, y2: np.ndarray,
                       olcum: dict) -> None:
    """``data/calibration/guven_kademesi.json``: Kapanış Motoru olasılıkları için eşik ve konformal nicelik.

    Eşikler marjsız Pinnacle kapanışından (Kapanış Motoru'nun girdisi) bütün geçmiş maçlarla öğrenilir; konformal
    nicelik son 4.000 maçın uyumsuzluk puanından. KG olasılığı aynı skor tablosundan türetilir.
    """
    from quantfoot.evaluation.konformal import lac_esigi
    from quantfoot.models.kapanis_motoru import market_probabilities

    p1, pou = tb["kapanis_1x2"], tb["kapanis_ou"]
    ok1 = np.isfinite(p1).all(1)
    ok2 = ok1 & np.isfinite(pou).all(1)
    kg = np.full(len(tablo), np.nan)
    idx = np.flatnonzero(ok2)
    for s in range(0, len(idx), 5000):
        parca = idx[s:s + 5000]
        kg[parca] = market_probabilities(score_grid_from_market(p1[parca], pou[parca, 1]))["KG Var"]
    ykg = ((tablo.FTHome > 0) & (tablo.FTAway > 0)).astype(int).to_numpy()
    pkg = np.column_stack([1 - kg, kg])
    pazarlar = {}
    for ad, p, y, ok in (("MS", p1, y1, ok1), ("2.5", pou, y2, ok2), ("KG", pkg, ykg, ok2)):
        pp, yy = p[ok], y[ok]
        secim = pp.argmax(1)
        e = esikleri_ogren(pp[np.arange(len(pp)), secim], (secim == yy).astype(float))
        puan = 1 - pp[np.arange(len(pp)), yy]
        pazarlar[ad] = {"A": e.A, "B": e.B, "C": e.C, "konformal_q80": lac_esigi(puan[-4000:], 0.2), "n": int(ok.sum())}
    dosya = {"aciklama": "Güven kademesi eşikleri (Kapanış Motoru olasılıkları için). Değer onayı değildir; "
                         "scripts/faz7_dogrulama.py üretir.",
             "egitim_bitis": str(tablo.MatchDate.max().date()), "hedefler": {"A": 0.75, "B": 0.65, "C": 0.55},
             "pazarlar": {k: {kk: (None if isinstance(vv, float) and not np.isfinite(vv) else vv)
                              for kk, vv in v.items()} for k, v in pazarlar.items()},
             "walk_forward_olcum": {k: v for k, v in olcum.items() if k.startswith("oncesi_kapanis")}}
    yol = ROOT / "data" / "calibration" / "guven_kademesi.json"
    yol.write_text(json.dumps(dosya, ensure_ascii=False, indent=1, default=float) + "\n", encoding="utf-8")


def korner_degerlendir(tablo: pd.DataFrame, gbm_bas: str, bas: str) -> dict:
    hc, ac = tablo.HomeCorners.to_numpy(float), tablo.AwayCorners.to_numpy(float)
    taban = korner_tabani(tablo)
    X = tablo[[c for k in ("guc", "form", "yari", "lig") for c in katman_sutunlari(tablo.columns, k)]].copy()
    X["kor_taban_ev"], X["kor_taban_dep"] = taban[:, 0], taban[:, 1]
    maske = np.isfinite(hc) & np.isfinite(ac)
    ayar = GbmAyar(n_estimators=400)
    tahmin = {}
    for ad, hedef in (("ev", hc), ("dep", ac)):
        tahmin[ad] = _gbm_poisson_wf(tablo.MatchDate, X, hedef, maske, gbm_bas, ayar)
    test = (tablo.MatchDate >= bas).to_numpy() & maske & np.isfinite(tahmin["ev"]) & np.isfinite(taban).all(1)
    idx = np.flatnonzero(test)
    lig = tablo.Division.to_numpy()
    out: dict = {"n": int(len(idx))}
    for cizgi in (8.5, 9.5, 10.5):
        y = (hc[idx] + ac[idx] > cizgi).astype(float)
        pt = np.array([CornerDistribution.from_expectations(taban[i, 0], taban[i, 1], lig[i]).prob(
            f"Korner {cizgi} Üst") for i in idx])
        pg = np.array([CornerDistribution.from_expectations(tahmin["ev"][i], tahmin["dep"][i], lig[i]).prob(
            f"Korner {cizgi} Üst") for i in idx])
        out[f"{cizgi} Üst"] = {"oncesi_takim_orani": ikili_metrik(pt, y), "sonrasi_gbm_nb": ikili_metrik(pg, y)}
    return out


def _gbm_poisson_wf(tarih: pd.Series, X: pd.DataFrame, y: np.ndarray, maske: np.ndarray, bas: str,
                    ayar: GbmAyar) -> np.ndarray:
    import lightgbm as lgb

    from quantfoot.evaluation.zaman_kapisi import egitim_kesimi_dogrula

    t = pd.to_datetime(tarih).reset_index(drop=True)
    out = np.full(len(X), np.nan)
    sinirlar = pd.date_range(pd.Timestamp(bas), t.max() + pd.offsets.MonthBegin(1), freq="6MS")
    for b0, b1 in zip(sinirlar[:-1], sinirlar[1:], strict=True):
        test = ((t >= b0) & (t < b1)).to_numpy()
        egit = (t < b0).to_numpy() & maske
        if not test.any() or egit.sum() < 5000:
            continue
        egitim_kesimi_dogrula(t[egit], b0, etiket="korner GBM")
        idx = np.flatnonzero(egit)
        kes = int(len(idx) * 0.9)
        m = lgb.LGBMRegressor(objective="poisson", num_leaves=ayar.num_leaves, learning_rate=ayar.learning_rate,
                              n_estimators=ayar.n_estimators, min_child_samples=ayar.min_child_samples,
                              colsample_bytree=ayar.colsample_bytree, subsample=ayar.subsample, subsample_freq=1,
                              reg_lambda=ayar.reg_lambda, n_jobs=ayar.n_jobs, verbose=-1, random_state=7)
        m.fit(X.iloc[idx[:kes]], y[idx[:kes]], **dogrulama_arg(m, X.iloc[idx[kes:]], y[idx[kes:]]),
              callbacks=[lgb.early_stopping(ayar.erken_durdurma, verbose=False)])
        out[test] = m.predict(X[test])
    return out


def rapor(s: dict) -> str:
    ad = {"oncesi_ilk_motor": "Öncesi: İlk Motor (DC)", "oncesi_kapanis": "Öncesi: Pinnacle kapanışı",
          "referans_acilis": "Referans: açılış fiyatı",
          "sonrasi_t60": "Sonrası: stack T-60", "sonrasi_kapanis": "Sonrası: stack + kapanış"}
    md = [f"# Faz 7 doğrulaması ({s['tarih']})", "",
          f"Walk-forward: taban modeller {s['gbm_bas']}, stacking ve değerlendirme {s['bas']} sonrası. "
          f"Ortak maç: {s['ortak_mac']}. Rastgele bölme yok; her model yalnız önceki maçlarla eğitildi.", "",
          "## Pazar bazında log-loss (düşük iyi)", "", "| Pazar | n | " + " | ".join(ad[v] for v in VARYANTLAR) + " |",
          "|---|---:|" + "---:|" * len(VARYANTLAR)]
    for pazar, v in s["pazarlar"].items():
        n = v[VARYANTLAR[0]].get("n", s["ortak_mac"])
        md.append(f"| {pazar} | {n} | " + " | ".join(f"{v[k]['log_loss']:.5f}" for k in VARYANTLAR) + " |")
    md += ["", "## Brier ve ECE (MS 1X2 ve 2,5)", "", "| Pazar | Varyant | Brier | ECE |", "|---|---|---:|---:|"]
    for pazar in ("MS 1X2", "2.5 Üst"):
        for k in VARYANTLAR:
            v = s["pazarlar"][pazar][k]
            md.append(f"| {pazar} | {ad[k]} | {v['brier']:.5f} | {v['ece']:.4f} |")
    md += ["", "## Güven kademesi (2023-07 sonrası, eşikler yalnız geçmişten)", "",
           "| Model / pazar | Kademe | n | Kapsama | İsabet | Ort. olasılık |", "|---|---|---:|---:|---:|---:|"]
    for k, v in s["kademe"].items():
        for kd in ("A", "B", "C", "PAS"):
            x = v[kd]
            isb = f"{x['isabet']:.1%}" if x["isabet"] is not None else "-"
            po = f"{x['ort_olasilik']:.1%}" if x["ort_olasilik"] is not None else "-"
            md.append(f"| {k} | {kd} | {x['n']} | {x['kapsama']:.1%} | {isb} | {po} |")
    md += ["", "## Değer testi: açılış fiyatına karşı %4+ avantaj, 1 birim sabit", "",
           "| Model | Seçim | İsabet | Ort. oran | ROI | Kâr (birim) | En büyük düşüş | Ort. CLV | Adil CLV | CLV>0 |",
           "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for k, v in s["deger"].items():
        if not v.get("n"):
            md.append(f"| {k} | 0 | - | - | - | - | - | - | - | - |")
            continue
        md.append(f"| {k} | {v['n']} | {v['isabet']:.1%} | {v['ort_oran']:.2f} | {v['roi']:+.1%} | "
                  f"{v['kar_birim']:+.1f} | {v['max_dusus_birim']:.1f} | {v['ort_clv']:+.2%} | "
                  f"{v['ort_clv_adil']:+.2%} | {v['pozitif_clv_orani']:.1%} |")
    md += ["", "## Lig kırılımı (MS 1X2 log-loss, ≥300 maç)", "",
           "| Lig | n | " + " | ".join(ad[v] for v in VARYANTLAR) + " | Stack T-60 − DC |",
           "|---|---:|" + "---:|" * (len(VARYANTLAR) + 1)]
    for lig, v in sorted(s["lig"].items(), key=lambda kv: kv[1]["sonrasi_t60"] - kv[1]["oncesi_ilk_motor"]):
        md.append(f"| {lig} | {v['n']} | " + " | ".join(f"{v[k]:.4f}" for k in VARYANTLAR)
                  + f" | {v['sonrasi_t60'] - v['oncesi_ilk_motor']:+.4f} |")
    if s.get("fiyatsiz"):
        md += ["", "## Fiyatsız maç senaryosu (piyasa girdisi yok)", "",
               "| Pazar | n | İlk Motor (DC) | DC + LightGBM stacking |", "|---|---:|---:|---:|"]
        for pazar, v in s["fiyatsiz"].items():
            md.append(f"| {pazar} | {v['n']} | {v['oncesi_ilk_motor']['log_loss']:.5f} | "
                      f"{v['sonrasi_dc_gbm']['log_loss']:.5f} |")
    md += ["", f"## Korner Alt/Üst ({s['korner'].get('n', 0)} maç)", "", "| Çizgi | Model | Log-loss | Brier | ECE |",
           "|---|---|---:|---:|---:|"]
    for cizgi, v in s["korner"].items():
        if cizgi == "n":
            continue
        for k, x in v.items():
            md.append(f"| {cizgi} | {k} | {x['log_loss']:.5f} | {x['brier']:.5f} | {x['ece']:.4f} |")
    md += ["", "Stack T-60'ın kullandığı taban kümeleri (pay): "
           + ", ".join(f"{k} {v:.1%}" for k, v in s["stack_kume_payi"].items())]
    return "\n".join(md) + "\n"


if __name__ == "__main__":
    raise SystemExit(main())
