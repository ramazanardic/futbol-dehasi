"""Fiyatsız maçın gol modelini (``models/gol_modeli.py``) ileri yürüyerek ölçer ve öğrenir.

Her lig arşivi 2020'den gün gün oynatılır; bir maçın girdileri yalnız önceki günlerden gelir. Her altı aylık test
bloğunun modeli yalnız önceki maçlardan öğrenilir. Fiyatı bilinen eski maçlarda öğretmen, piyasanın gol
beklentisidir (``FIYAT_PAYI``); test maçının kendi fiyatı girdi değildir. Karşılaştırma: yalnız doğrusal Poisson.

Son düzeltme iki katsayı çiftidir ve yine yalnız önceki blokların ileri tahminlerinden öğrenilir: güncel gol seviyesi
(son 30 günde bütün liglerde atılan / beklenen gol) beklentiyi, lojistik düzeltme KG Var olasılığını ayarlar.

    python scripts/ilk_motor_gol.py          # ölçüm -> reports/research/ilk_motor_gol.md
    python scripts/ilk_motor_gol.py --fit    # ayrıca bütün maçlarla data/calibration/ilk_motor_{gol.json,duzeltme.txt}
    python scripts/ilk_motor_gol.py --seviye # yalnız güncel gol seviyesi -> data/calibration/ilk_motor_seviye.json
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
from functools import lru_cache
import json
from multiprocessing import Pool
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data import engine_archive as ea  # noqa: E402
from quantfoot.models import gol_modeli as gol  # noqa: E402
from quantfoot.models.kapanis_motoru import DEFAULT_RHO, _grid, market_probabilities  # noqa: E402

RAPOR = ROOT / "reports" / "research" / "ilk_motor_gol.md"
PAZARLAR = {"MS": ("MS 1", "MS X", "MS 2"), "2.5 Alt/Üst": ("2.5 Alt", "2.5 Üst"), "KG": ("KG Yok", "KG Var")}
N = len(ea.GOL_GIRDI)
FIYAT_PAYI = 0.8  # fiyatı bilinen eğitim maçında hedef: payı kadar piyasa beklentisi, kalanı gerçek gol
AYAR = {"objective": "poisson", "learning_rate": 0.05, "num_leaves": 15, "min_data_in_leaf": 400,
        "feature_fraction": 0.5, "bagging_fraction": 0.7, "bagging_freq": 1, "lambda_l2": 20, "num_threads": 3,
        "deterministic": True, "force_row_wise": True, "verbose": -1, "seed": 1}


def oynat(arg: tuple[str, pd.DataFrame], baslangic: pd.Timestamp | None = None) -> list[tuple]:
    div, d = arg
    out, durum = [], gol.LigDurumu()
    for gun, maclar in d.groupby("MatchDate"):
        g = gun.date()
        satirlar = [tuple(r) for r in maclar[[*ea.FIELDS[2:], *ea.FIYAT]].itertuples(index=False)]
        for ev, dep, hg, ag, *fiyat in satirlar if baslangic is None or gun >= baslangic else ():
            x = durum.girdi(ev, dep, g)
            if x is not None:
                out.append((div, gun, ev, dep, hg, ag, *fiyat, *x[1][0], *x[1][1]))
        for r in satirlar:
            durum.ekle(g, *r)
    return out


def ogren(x: np.ndarray, y: np.ndarray) -> list[float]:
    from sklearn.linear_model import PoissonRegressor

    m = PoissonRegressor(alpha=1e-4, max_iter=500).fit(x, y)
    return [round(float(v), 5) for v in (m.intercept_, *m.coef_)]


def egit(x: np.ndarray, y: np.ndarray, fiyat: np.ndarray, gun: pd.Series):
    """(ev, dep) doğrusal katsayılar + LightGBM düzeltmesi. ``x``/``y``/``fiyat``: [maç, ev|dep, ...]."""
    import lightgbm as lgb

    katsayi = [ogren(x[:, i, :N], y[:, i]) for i in (0, 1)]
    taban = np.log(np.column_stack([ea.gol_beklentisi(k, x[:, i, :N]) for i, k in enumerate(katsayi)]))
    hedef = np.where(np.isfinite(fiyat), FIYAT_PAYI * np.nan_to_num(fiyat) + (1 - FIYAT_PAYI) * y, y)
    son = (gun >= gun.max() - pd.DateOffset(months=6)).to_numpy()

    def kume(m, h):
        return lgb.Dataset(np.concatenate([x[m, 0], x[m, 1]]), np.concatenate([h[m, 0], h[m, 1]]),
                           init_score=np.concatenate([taban[m, 0], taban[m, 1]]), feature_name=list(gol.GIRDILER))

    tur = lgb.train(AYAR, kume(~son, hedef), 1500, valid_sets=[kume(son, y)],
                    callbacks=[lgb.early_stopping(60, verbose=False)]).best_iteration
    return katsayi, lgb.train(AYAR, kume(np.ones(len(x), bool), hedef), max(20, int(tur * 1.1)))


def tahmin(model, x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(yalnız doğrusal, düzeltilmiş) gol beklentisi."""
    katsayi, agac = model
    taban = np.column_stack([ea.gol_beklentisi(k, x[:, i, :N]) for i, k in enumerate(katsayi)])
    return taban, gol.duzelt(taban, np.column_stack([agac.predict(x[:, i], raw_score=True) for i in (0, 1)]))


def olasilik(lh: np.ndarray, la: np.ndarray, kg=(0.0, 1.0)) -> dict[str, np.ndarray]:
    parca = [market_probabilities(gol.kg_duzelt(_grid(lh[i:i + 4000], la[i:i + 4000], DEFAULT_RHO), kg))
             for i in range(0, len(lh), 4000)]
    return {k: np.stack([np.concatenate([p[s] for p in parca]) for s in v], 1) for k, v in PAZARLAR.items()}


def seviye_serisi(gun: pd.Series, gercek: np.ndarray, beklenen: np.ndarray) -> np.ndarray:
    """Her maç için, kendi gününden önceki ``SEVIYE_GUN`` günde bütün liglerin atılan / beklenen gol oranı (log)."""
    g = gun.to_numpy().astype("datetime64[D]").astype(int)
    g = g - g.min()
    cg, cb = (np.r_[0, np.cumsum(np.bincount(g, v))] for v in (gercek, beklenen))
    once = np.maximum(0, g - gol.SEVIYE_GUN)
    return gol.seviye_orani(cg[g] - cg[once], cb[g] - cb[once])


def son_duzeltme(seviye: np.ndarray, beklenti: np.ndarray, y: np.ndarray):
    """İleri tahminlerden (seviye katsayıları, KG katsayıları)."""
    from sklearn.linear_model import PoissonRegressor

    from quantfoot.models.fiyatsiz_tablo import fit_logit

    top = beklenti.sum(1)
    m = PoissonRegressor(alpha=1e-6, max_iter=500).fit(seviye[:, None], y.sum(1) / top, sample_weight=top)
    sev = [round(float(m.intercept_), 5), round(float(m.coef_[0]), 5)]
    p = olasilik(*(beklenti * np.exp(sev[0] + sev[1] * seviye)[:, None]).T)["KG"][:, 1]
    return sev, [round(v, 5) for v in fit_logit(p, (y > 0).all(1))]


def seviye_yaz(gruplar, bugun: dt.date) -> None:
    from functools import partial

    bas = pd.Timestamp(bugun) - pd.Timedelta(days=gol.SEVIYE_GUN)
    with Pool() as p:
        satir = [r for parca in p.map(partial(oynat, baslangic=bas), gruplar, chunksize=1) for r in parca]
    df = pd.DataFrame(satir)
    x = df[list(range(8, df.shape[1]))].to_numpy(float).reshape(len(df), 2, -1)
    import lightgbm as lgb

    model = ea._gol_katsayilari(), lgb.Booster(model_file=str(gol.MODEL))
    d = {"gun": bugun.isoformat(), "gun_sayisi": gol.SEVIYE_GUN, "mac": len(df),
         "gercek": int(df[4].sum() + df[5].sum()), "beklenen": round(float(tahmin(model, x)[1].sum()), 1)}
    gol.SEVIYE.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(d, ensure_ascii=False))


def arsiv_gruplari(now: dt.datetime, yil: int):
    return sorted(ea.history(ROOT / "data", now.date(), now, ilk_yil=yil).items(), key=lambda kv: -len(kv[1]))


def ileri_tahminler(now: dt.datetime, fit: bool = False):
    """Bütün arşivi 2020'den oynatır ve 2023-07'den beri her altı aylık bloğu yalnız önceki maçlarla tahmin eder.

    (tablo, [doğrusal, ağaçlı, son] beklentiler, bloklar, [blok KG katsayısı], seviye, ``fit`` ise bütün maçlarla model).
    ``son`` canlı motorun yoludur; ilk iki blokta (son düzeltmenin öğrenme dönemi) boştur.
    """
    with Pool(5) as p:
        satir = [r for parca in p.map(oynat, arsiv_gruplari(now, 2020), chunksize=1) for r in parca]
    df = pd.DataFrame(satir).rename(columns=dict(enumerate(["div", "gun", "ev", "dep", "hg", "ag"])))
    df = df.sort_values("gun", kind="stable").reset_index(drop=True)
    y, fiyat = df[["hg", "ag"]].to_numpy(float), df[[6, 7]].to_numpy(float)
    x = df[list(range(8, df.shape[1]))].to_numpy(float).reshape(len(df), 2, -1)
    df = df[["div", "gun", "ev", "dep", "hg", "ag"]]

    dogrusal, agacli, son = np.full((3, len(df), 2), np.nan)
    sinir = [*pd.date_range("2023-07-01", df.gun.max(), freq="6MS"), df.gun.max() + pd.Timedelta(days=1)]
    bloklar = [df.gun.between(a, b, inclusive="left").to_numpy() for a, b in zip(sinir[:-1], sinir[1:], strict=True)]

    def blok(test):
        once = (df.gun < df.gun[test].min()).to_numpy()
        dogrusal[test], agacli[test] = tahmin(egit(x[once], y[once], fiyat[once], df.gun[once]), x[test])

    with ThreadPoolExecutor(3) as havuz:
        list(havuz.map(blok, bloklar))
        model = havuz.submit(egit, x, y, fiyat, df.gun) if fit else None
    ileri = np.isfinite(agacli[:, 0])
    seviye = np.zeros(len(df))
    seviye[ileri] = seviye_serisi(df.gun[ileri], y[ileri].sum(1), agacli[ileri].sum(1))
    kg = [(0.0, 1.0)] * 2
    for i, test in enumerate(bloklar[2:], 2):
        once = np.logical_or.reduce(bloklar[:i])
        sev, k = son_duzeltme(seviye[once], agacli[once], y[once])
        son[test] = np.clip(agacli[test] * np.exp(sev[0] + sev[1] * seviye[test])[:, None], ea.GOL_ALT, ea.GOL_UST)
        kg.append(tuple(k))
    return df, (dogrusal, agacli, son), bloklar, kg, seviye, model.result() if fit else None


@lru_cache(maxsize=1)
def canli_yol_tablolari() -> dict[tuple, np.ndarray]:
    """2024-07'den beri her maçın, o altı aydan önce öğrenilmiş canlı motorla skor tablosu: (lig, gün, ev, dep) -> tablo."""
    df, (_, _, son), bloklar, kg, _, _ = ileri_tahminler(dt.datetime.now(dt.timezone.utc))
    out = {}
    for test, k in zip(bloklar[2:], kg[2:], strict=True):
        t = df[test]
        tablo = np.concatenate([gol.kg_duzelt(_grid(*son[test][i:i + 4000].T, DEFAULT_RHO), k)
                                for i in range(0, len(t), 4000)]).astype(np.float32)
        out.update(zip(zip(t["div"], t.gun, t.ev, t.dep), tablo))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fit", action="store_true")
    ap.add_argument("--seviye", action="store_true", help="yalnız güncel gol seviyesini yaz")
    args = ap.parse_args(argv)
    now = dt.datetime.now(dt.timezone.utc)
    if args.seviye:
        seviye_yaz(arsiv_gruplari(now, 2023), now.date())
        return 0
    df, (dogrusal, agacli, yeni), bloklar, kgler, seviye, son = ileri_tahminler(now, fit=args.fit)
    y = df[["hg", "ag"]].to_numpy(float)
    # İlk iki blok yalnız son düzeltmenin öğrenmesi içindir; rapor üçüncü bloktan başlar.
    p_dog, p_agac, p_son = ({k: np.full((len(df), len(v)), np.nan) for k, v in PAZARLAR.items()} for _ in range(3))
    for test, kg in zip(bloklar[2:], kgler[2:], strict=True):
        for hedef, p in ((p_dog, olasilik(*dogrusal[test].T)), (p_agac, olasilik(*agacli[test].T)),
                         (p_son, olasilik(*yeni[test].T, kg))):
            for k in PAZARLAR:
                hedef[k][test] = p[k]
    m = np.isfinite(p_son["MS"][:, 0])
    t = df[m]
    p_dog, p_agac, p_son = ({k: v[m] for k, v in p.items()} for p in (p_dog, p_agac, p_son))
    h, a = t.hg.to_numpy(), t.ag.to_numpy()
    sonuc = {"MS": np.where(h > a, 0, np.where(h == a, 1, 2)), "2.5 Alt/Üst": (h + a > 2).astype(int),
             "KG": ((h > 0) & (a > 0)).astype(int)}
    ana = t["div"].str.match(r"^[A-Z0-9]{2,3}$").to_numpy()
    _, hafta = np.unique(t.gun.dt.to_period("W").astype(str), return_inverse=True)
    rng = np.random.default_rng(1)
    md = [f"# Fiyatsız maç gol beklentisi ({now.date().isoformat()})", "",
          f"{len(t)} test maçı, {t['div'].nunique()} lig, {t.gun.min().date()} … {t.gun.max().date()}. Model her altı "
          "aylık blokta yalnız önceki maçlardan öğrenilir. Sütunlar log-loss (küçük iyi): yalnız doğrusal Poisson, ağaç "
          "düzeltmeli model, güncel gol seviyesi ve KG düzeltmesi eklenmiş son model. Kazanç = ağaç − son (artı iyi); "
          "aralık haftalık yeniden örneklemeyle %95.", "",
          "| Ligler | Pazar | Maç | Doğrusal | Ağaç | Son | Kazanç [%95] | İsabet ağaç → son |",
          "|---|---|---:|---:|---:|---:|---|---|"]
    for ad, maske in (("Fiyatı genelde olan ana ligler", ana), ("Öbür ligler", ~ana)):
        for k, s in sonuc.items():
            ld, la_, ls = (-np.log(np.clip(p[k][np.arange(len(s)), s], 1e-9, 1))[maske] for p in (p_dog, p_agac, p_son))
            top, adet = np.bincount(hafta[maske], la_ - ls), np.bincount(hafta[maske])
            b = rng.integers(0, len(adet), (2000, len(adet)))
            lo, hi = np.percentile(top[b].sum(1) / np.maximum(adet[b].sum(1), 1), [2.5, 97.5])
            ie, iy = ((p[k].argmax(1) == s)[maske].mean() for p in (p_agac, p_son))
            md.append(f"| {ad} | {k} | {maske.sum()} | {ld.mean():.4f} | {la_.mean():.4f} | {ls.mean():.4f} | "
                      f"{(la_ - ls).mean():+.5f} [{lo:+.5f}, {hi:+.5f}] | %{100 * ie:.1f} → %{100 * iy:.1f} |")
    md += ["", "## Ortalama olasılık ile gerçekleşen", "",
           "Sapma: modelin ortalama olasılığı − gerçekleşen oran (puan). Eksi = model az söylüyor.", "",
           "| Dönem | Maç | 2.5 Üst gerçek | ağaç | son | KG Var gerçek | ağaç | son |",
           "|---|---:|---:|---:|---:|---:|---:|---:|"]
    donem = (t.gun.dt.year.astype(str) + np.where(t.gun.dt.month < 7, " ilk yarı", " ikinci yarı")).to_numpy()
    for d in [*dict.fromkeys(donem), "Toplam"]:
        q = (donem == d) | (d == "Toplam")
        hucre = []
        for k in ("2.5 Alt/Üst", "KG"):
            g = 100 * sonuc[k][q].mean()
            hucre += [f"%{g:.1f}", *(f"{100 * p[k][q, 1].mean() - g:+.1f}" for p in (p_agac, p_son))]
        md.append(f"| {d} | {q.sum()} | " + " | ".join(hucre) + " |")
    RAPOR.write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    if args.fit:
        katsayi, agac = son
        ileri = np.isfinite(agacli[:, 0])
        sev, kg = son_duzeltme(seviye[ileri], agacli[ileri], y[ileri])
        ea.GOL_KATSAYI.write_text(json.dumps(
            {"girdiler": ["sabit", *ea.GOL_GIRDI], "ev": katsayi[0], "dep": katsayi[1], "seviye": sev, "kg": kg,
             "mac": len(df), "son_tarih": str(df.gun.max().date())}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        gol.MODEL.write_text(agac.model_to_string(), encoding="utf-8", newline="\n")
        ea._gol_katsayilari.cache_clear()
        seviye_yaz(arsiv_gruplari(now, 2023), now.date())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
