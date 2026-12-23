"""Fiyatsız maçın (``engine_archive.rates``) gol beklentisi katsayılarını ileri yürüyerek ölçer ve öğrenir.

Her lig arşivi gün gün oynatılır; bir maçın girdileri yalnız önceki günlerden gelir. Her altı aylık test bloğunun
katsayıları yalnız önceki maçlardan öğrenilir. Karşılaştırma: katsayısız eski çarpım (ev ort. × hücum × savunma).

    python scripts/ilk_motor_gol.py          # ölçüm -> reports/research/ilk_motor_gol.md
    python scripts/ilk_motor_gol.py --fit    # ayrıca bütün maçlarla data/calibration/ilk_motor_gol.json
"""

from __future__ import annotations

import argparse
from collections import defaultdict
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
from quantfoot.models.kapanis_motoru import DEFAULT_RHO, _grid, market_probabilities  # noqa: E402

RAPOR = ROOT / "reports" / "research" / "ilk_motor_gol.md"
PAZARLAR = {"MS": ("MS 1", "MS X", "MS 2"), "2.5 Alt/Üst": ("2.5 Alt", "2.5 Üst"), "KG": ("KG Yok", "KG Var")}


def oynat(arg: tuple[str, pd.DataFrame]) -> list[tuple]:
    div, d = arg
    out, lig, takim, elo = [], [], defaultdict(list), defaultdict(float)
    for gun, maclar in d.groupby("MatchDate"):
        g = gun.date()
        for r in maclar.itertuples():
            x = ea.gol_girdileri(takim[r.HomeTeam][-25:], takim[r.AwayTeam][-25:], lig[-400:], g,
                                 elo[r.HomeTeam] - elo[r.AwayTeam])
            if x is not None:
                out.append((div, gun, int(r.FTHome), int(r.FTAway), *x[0], *x[1]))
        for r in maclar.itertuples():
            hg, ag = int(r.FTHome), int(r.FTAway)
            lig.append((g, hg, ag))
            takim[r.HomeTeam].append((g, hg, ag))
            takim[r.AwayTeam].append((g, ag, hg))
            ea.elo_ekle(elo, r.HomeTeam, r.AwayTeam, hg, ag)
    return out


def ogren(x: np.ndarray, y: np.ndarray) -> list[float]:
    from sklearn.linear_model import PoissonRegressor

    m = PoissonRegressor(alpha=1e-4, max_iter=500).fit(x, y)
    return [round(float(v), 5) for v in (m.intercept_, *m.coef_)]


def olasilik(lh: np.ndarray, la: np.ndarray) -> dict[str, np.ndarray]:
    p = market_probabilities(np.concatenate([_grid(lh[i:i + 4000], la[i:i + 4000], DEFAULT_RHO)
                                             for i in range(0, len(lh), 4000)]))
    return {k: np.stack([p[s] for s in v], 1) for k, v in PAZARLAR.items()}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fit", action="store_true")
    args = ap.parse_args(argv)
    now = dt.datetime.now(dt.timezone.utc)
    gruplar = sorted(ea.history(ROOT / "data", now.date(), now).items(), key=lambda kv: -len(kv[1]))
    with Pool(4) as p:
        satir = [r for parca in p.map(oynat, gruplar, chunksize=1) for r in parca]
    n = len(ea.GOL_GIRDI)
    df = pd.DataFrame(satir, columns=["div", "gun", "hg", "ag", *(f"e{i}" for i in range(n)), *(f"d{i}" for i in range(n))])
    df = df.sort_values("gun", kind="stable").reset_index(drop=True)
    xe, xd = (df[[f"{k}{i}" for i in range(n)]].to_numpy() for k in "ed")
    hg, ag = df.hg.to_numpy(), df.ag.to_numpy()

    yeni = np.full((len(df), 2), np.nan)
    sinir = [*pd.date_range("2024-07-01", df.gun.max(), freq="6MS"), df.gun.max() + pd.Timedelta(days=1)]
    for b0, b1 in zip(sinir[:-1], sinir[1:], strict=True):
        egit, test = (df.gun < b0).to_numpy(), ((df.gun >= b0) & (df.gun < b1)).to_numpy()
        yeni[test] = np.column_stack([ea.gol_beklentisi(ogren(x[egit], y[egit]), x[test]) for x, y in ((xe, hg), (xd, ag))])
    m = np.isfinite(yeni[:, 0])
    t = df[m]
    # log girdilerin toplamı = eski çarpım (Elo hariç)
    eski = olasilik(*(np.clip(np.exp(x[m][:, :3].sum(1)), ea.GOL_ALT, ea.GOL_UST) for x in (xe, xd)))
    yeni_p = olasilik(yeni[m, 0], yeni[m, 1])
    h, a = t.hg.to_numpy(), t.ag.to_numpy()
    sonuc = {"MS": np.where(h > a, 0, np.where(h == a, 1, 2)), "2.5 Alt/Üst": (h + a > 2).astype(int),
             "KG": ((h > 0) & (a > 0)).astype(int)}
    ana = t["div"].str.match(r"^[A-Z0-9]{2,3}$").to_numpy()
    _, hafta = np.unique(t.gun.dt.to_period("W").astype(str), return_inverse=True)
    rng = np.random.default_rng(1)
    md = [f"# Fiyatsız maç gol beklentisi ({now.date().isoformat()})", "",
          f"{len(t)} test maçı, {t['div'].nunique()} lig, {t.gun.min().date()} … {t.gun.max().date()}. Katsayılar her altı "
          "aylık blokta yalnız önceki maçlardan öğrenilir. Kazanç = eski − yeni log-loss (artı iyi); aralık haftalık "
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
        ea.GOL_KATSAYI.write_text(json.dumps(
            {"girdiler": ["sabit", *ea.GOL_GIRDI], "ev": ogren(xe, hg), "dep": ogren(xd, ag), "mac": len(df),
             "son_tarih": str(df.gun.max().date())}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
