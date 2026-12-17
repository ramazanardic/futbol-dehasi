#!/usr/bin/env python3
"""Hakem kart tablosunu kurar ve çarpanın gücünü (beta) üretim kart modelinin örneklem dışı tahminlerinde ölçer.

1. 2020+ football-data sezon dosyaları (İngiltere E0–E3, EC; İskoçya SC0–SC3): depodaki son iki sezon, eskiler
   ``.cache/fd`` altına indirilir.
2. Üretim kart modeli (``korner_kart_piyasa``) her sezon başında yalnız geçmişle eğitilir; maç başına beklenen kart.
3. Hakem oranı gün kapanışlı, yalnız önceki maçlardan. ``kart ~ Poisson(mu_üretim · exp(b0 + beta·x))``.
   Ölçüm: 2023/24'te öğren, 2024/25+ test; hakemsiz yeniden kalibrasyonla karşılaştırılır.
4. ``data/calibration/hakem_kart.json`` (tablo + tüm sezonlarla öğrenilen beta) yalnız testte iyileşme anlamlıysa
   (t ≤ −2) yazılır; aksi halde beta 0 kalır ve çarpan uygulanmaz.

    python scripts/hakem_kart_tablo.py      # -> reports/research/hakem_kart.{json,md}
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from scipy.optimize import minimize
from scipy.stats import poisson

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.markets import hakem_kart as H  # noqa: E402

LIGLER = ("E0", "E1", "E2", "E3", "EC", "SC0", "SC1", "SC2", "SC3")
ESKI_SEZONLAR = ("2021", "2122", "2223", "2324", "2425")
OUT = ROOT / "reports" / "research"


def kaynaklar() -> list[tuple[str, bytes]]:
    out = []
    for sz in ESKI_SEZONLAR:
        for lig in LIGLER:
            yol = ROOT / ".cache" / "fd" / sz / f"{lig}.csv"
            if not yol.exists():
                for deneme in range(4):
                    try:
                        r = requests.get(f"https://www.football-data.co.uk/mmz4281/{sz}/{lig}.csv", timeout=60,
                                         headers={"User-Agent": "quantfoot-research/1.0"})
                        if r.status_code == 200 and r.content:
                            yol.parent.mkdir(parents=True, exist_ok=True)
                            yol.write_bytes(r.content)
                        break
                    except requests.RequestException:
                        time.sleep(2 * (deneme + 1))
            if yol.exists():
                out.append((f"{sz}/{lig}", yol.read_bytes()))
    for klasor in sorted((ROOT / "data" / "global_odds" / "latest").glob("season_*")):
        for yol in sorted(klasor.glob("*.csv")):
            if yol.stem in LIGLER:
                out.append((f"{klasor.name}/{yol.stem}", yol.read_bytes()))
    return out


def zaman_ici_x(df: pd.DataFrame) -> np.ndarray:
    """Her maç için yalnız önceki günlerin maçlarıyla hakem log oranı (bilinmiyorsa NaN)."""
    t = H.HakemTablosu()
    x = np.full(len(df), np.nan)
    for gun, grp in df.groupby("t", sort=True):
        for i, r in zip(grp.index, grp.itertuples(index=False), strict=True):
            o = t.log_oran(r.Division, r.Referee)
            x[i] = o[0] if o else np.nan
        t.ekle(grp)
    return x


def uretim_beklenen(gerekli: pd.DataFrame) -> pd.DataFrame:
    from quantfoot.markets import korner_kart_piyasa as kk

    tum = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"])
    d = kk.prepare(tum.dropna(subset=["FTHome"]))
    bas = ["2023-07-01", "2024-07-01", "2025-07-01", "2099-01-01"]
    parca = []
    for a, b in zip(bas, bas[1:]):
        model = kk.train(d, a, str((pd.Timestamp(a) - pd.DateOffset(years=1)).date()))
        p = d[(d.MatchDate >= a) & (d.MatchDate < b)]
        if len(p):
            mu = model.expected(p)
            parca.append(pd.DataFrame({"Division": p.Division, "t": p.MatchDate, "HomeTeam": p.HomeTeam,
                                       "mu": mu["hk"] + mu["ak"]}, index=p.index))
    return pd.concat(parca).merge(gerekli, on=["Division", "t", "HomeTeam"], how="inner")


def fit(mu: np.ndarray, x: np.ndarray, y: np.ndarray, hakemli: bool) -> np.ndarray:
    def f(w):
        eta = np.log(mu) + w[0] + (w[1] * x if hakemli else 0.0)
        m = np.exp(eta)
        g0 = (m - y).mean()
        return float((m - y * eta).mean()), np.array([g0, ((m - y) * x).mean() if hakemli else 0.0])

    return minimize(f, np.zeros(2), jac=True, method="L-BFGS-B").x


def ll(mu: np.ndarray, x: np.ndarray, y: np.ndarray, w: np.ndarray) -> np.ndarray:
    return -poisson.logpmf(y, mu * np.exp(w[0] + w[1] * x))


def main() -> int:
    df = H.sezon_satirlari(kaynaklar())
    df["x"] = zaman_ici_x(df)
    v = uretim_beklenen(df).dropna(subset=["x", "mu"])
    v = v[v.mu > 0]
    sezon = np.where(v.t.dt.month >= 7, v.t.dt.year, v.t.dt.year - 1)
    egit, test = sezon == 2023, sezon >= 2024
    mu, x, y = v.mu.to_numpy(), v.x.to_numpy(), v.kart.to_numpy()
    w0 = fit(mu[egit], x[egit], y[egit], False)
    w1 = fit(mu[egit], x[egit], y[egit], True)
    a, b = ll(mu[test], x[test], y[test], w0), ll(mu[test], x[test], y[test], w1)
    d = b - a
    t_ist = float(d.mean() / (d.std(ddof=1) / np.sqrt(len(d))))
    sonuc = {"mac_tablo": int(len(df)), "hakem": int(df.Referee.replace("", np.nan).nunique()),
             "olcum_mac": int(len(v)), "test_mac": int(test.sum()), "egitim_beta": float(w1[1]),
             "test_ll_hakemsiz": float(a.mean()), "test_ll_hakemli": float(b.mean()), "fark": float(d.mean()),
             "t": t_ist}
    tum_w = fit(mu, x, y, True)
    beta = float(tum_w[1]) if t_ist <= -2 else 0.0
    sonuc.update({"beta": beta, "b0_tum": float(tum_w[0])})
    kesim = str((df.t.max() + pd.Timedelta(days=1)).date())
    tablo = H.tablo_kur(df, kesim, beta)
    H.TABLO_YOLU.write_text(json.dumps(tablo.to_json(), ensure_ascii=False, indent=0, sort_keys=True) + "\n",
                            encoding="utf-8")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "hakem_kart.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=1), encoding="utf-8")
    md = ["# Hakem kart çarpanı", "",
          f"Tablo: {sonuc['mac_tablo']} maç, {sonuc['hakem']} hakem (İngiltere ve İskoçya, 2020+), kesim {kesim}.", "",
          "Ölçüm: üretim kart modeli her sezon başında yalnız geçmişle eğitildi; hakem oranı yalnız önceki günlerden. "
          "2023/24'te öğrenildi, 2024/25+ test edildi. Referans: hakemsiz yeniden kalibrasyon.", "",
          "| Test maçı | Hakemsiz log-loss | Hakemli | Fark | t | Eğitim beta | Yayımlanan beta |",
          "|---:|---:|---:|---:|---:|---:|---:|",
          f"| {sonuc['test_mac']} | {sonuc['test_ll_hakemsiz']:.5f} | {sonuc['test_ll_hakemli']:.5f} | "
          f"{sonuc['fark']:+.5f} | {t_ist:.2f} | {sonuc['egitim_beta']:.3f} | {beta:.3f} |", "",
          "Beta yalnız t ≤ −2 ise yayımlanır; çarpan "
          f"[{H.CARPAN_SINIRI[0]}, {H.CARPAN_SINIRI[1]}] aralığında sınırlanır. Hakemi bilinmeyen maçta çarpan 1."]
    (OUT / "hakem_kart.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
