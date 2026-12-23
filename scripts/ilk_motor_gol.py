"""Fiyatsız maçın gol modelini (``models/gol_modeli.py``) ileri yürüyerek ölçer ve öğrenir.

Her lig arşivi 2020'den gün gün oynatılır; bir maçın girdileri yalnız önceki günlerden gelir. Her altı aylık test
bloğunun modeli yalnız önceki maçlardan öğrenilir. Fiyatı bilinen eski maçlarda öğretmen, piyasanın gol
beklentisidir (``FIYAT_PAYI``); test maçının kendi fiyatı girdi değildir. Karşılaştırma: yalnız doğrusal Poisson.

    python scripts/ilk_motor_gol.py          # ölçüm -> reports/research/ilk_motor_gol.md
    python scripts/ilk_motor_gol.py --fit    # ayrıca bütün maçlarla data/calibration/ilk_motor_{gol.json,duzeltme.txt}
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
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


def oynat(arg: tuple[str, pd.DataFrame]) -> list[tuple]:
    div, d = arg
    out, durum = [], gol.LigDurumu()
    for gun, maclar in d.groupby("MatchDate"):
        g = gun.date()
        satirlar = [tuple(r) for r in maclar[[*ea.FIELDS[2:], *ea.FIYAT]].itertuples(index=False)]
        for ev, dep, hg, ag, *fiyat in satirlar:
            x = durum.girdi(ev, dep, g)
            if x is not None:
                out.append((div, gun, hg, ag, *fiyat, *x[1][0], *x[1][1]))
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


def olasilik(lh: np.ndarray, la: np.ndarray) -> dict[str, np.ndarray]:
    p = market_probabilities(np.concatenate([_grid(lh[i:i + 4000], la[i:i + 4000], DEFAULT_RHO)
                                             for i in range(0, len(lh), 4000)]))
    return {k: np.stack([p[s] for s in v], 1) for k, v in PAZARLAR.items()}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fit", action="store_true")
    args = ap.parse_args(argv)
    now = dt.datetime.now(dt.timezone.utc)
    gruplar = sorted(ea.history(ROOT / "data", now.date(), now, ilk_yil=2020).items(), key=lambda kv: -len(kv[1]))
    with Pool(5) as p:
        satir = [r for parca in p.map(oynat, gruplar, chunksize=1) for r in parca]
    df = pd.DataFrame(satir).rename(columns=dict(enumerate(["div", "gun", "hg", "ag"])))
    df = df.sort_values("gun", kind="stable").reset_index(drop=True)
    y, fiyat = df[["hg", "ag"]].to_numpy(float), df[[4, 5]].to_numpy(float)
    x = df[list(range(6, df.shape[1]))].to_numpy(float).reshape(len(df), 2, -1)

    eski, yeni = np.full((2, len(df), 2), np.nan)
    sinir = [*pd.date_range("2024-07-01", df.gun.max(), freq="6MS"), df.gun.max() + pd.Timedelta(days=1)]

    def blok(aralik):
        once, test = (df.gun < aralik[0]).to_numpy(), df.gun.between(*aralik, inclusive="left").to_numpy()
        eski[test], yeni[test] = tahmin(egit(x[once], y[once], fiyat[once], df.gun[once]), x[test])

    with ThreadPoolExecutor(3) as havuz:
        list(havuz.map(blok, zip(sinir[:-1], sinir[1:], strict=True)))
        son = havuz.submit(egit, x, y, fiyat, df.gun) if args.fit else None
    m = np.isfinite(yeni[:, 0])
    t = df[m]
    eski, yeni_p = olasilik(*eski[m].T), olasilik(*yeni[m].T)
    h, a = t.hg.to_numpy(), t.ag.to_numpy()
    sonuc = {"MS": np.where(h > a, 0, np.where(h == a, 1, 2)), "2.5 Alt/Üst": (h + a > 2).astype(int),
             "KG": ((h > 0) & (a > 0)).astype(int)}
    ana = t["div"].str.match(r"^[A-Z0-9]{2,3}$").to_numpy()
    _, hafta = np.unique(t.gun.dt.to_period("W").astype(str), return_inverse=True)
    rng = np.random.default_rng(1)
    md = [f"# Fiyatsız maç gol beklentisi ({now.date().isoformat()})", "",
          f"{len(t)} test maçı, {t['div'].nunique()} lig, {t.gun.min().date()} … {t.gun.max().date()}. Model her altı "
          "aylık blokta yalnız önceki maçlardan öğrenilir. Eski = yalnız doğrusal Poisson; kazanç = eski − yeni log-loss (artı iyi); aralık haftalık "
          "yeniden örneklemeyle %95.", "",
          "| Ligler | Pazar | Maç | Eski | Yeni | Kazanç [%95] | İsabet eski → yeni |", "|---|---|---:|---:|---:|---|---|"]
    for ad, maske in (("Fiyatı genelde olan ana ligler", ana), ("Öbür ligler", ~ana)):
        for k, y in sonuc.items():
            le, ly = (-np.log(np.clip(p[k][np.arange(len(y)), y], 1e-9, 1))[maske] for p in (eski, yeni_p))
            top, adet = np.bincount(hafta[maske], le - ly), np.bincount(hafta[maske])
            b = rng.integers(0, len(adet), (2000, len(adet)))
            lo, hi = np.percentile(top[b].sum(1) / adet[b].sum(1), [2.5, 97.5])
            ie, iy = ((p[k].argmax(1) == y)[maske].mean() for p in (eski, yeni_p))
            md.append(f"| {ad} | {k} | {maske.sum()} | {le.mean():.4f} | {ly.mean():.4f} | {(le - ly).mean():+.4f} "
                      f"[{lo:+.4f}, {hi:+.4f}] | %{100 * ie:.1f} → %{100 * iy:.1f} |")
    RAPOR.write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    if args.fit:
        katsayi, agac = son.result()
        ea.GOL_KATSAYI.write_text(json.dumps(
            {"girdiler": ["sabit", *ea.GOL_GIRDI], "ev": katsayi[0], "dep": katsayi[1], "mac": len(df),
             "son_tarih": str(df.gun.max().date())}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        gol.MODEL.write_text(agac.model_to_string(), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
