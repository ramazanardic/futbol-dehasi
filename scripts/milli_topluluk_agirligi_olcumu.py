"""Milli maç CLI topluluğunun ağırlıkları: eski 0,30/0,25/0,25/0,10/0,10 ile Dixon-Coles ağırlıklı karışımlar.

2022'den itibaren her maç için beş bileşenin (Dixon-Coles, Kalman, GAS, çift değişkenli Poisson, Weibull-Frank)
skor tablosu sızıntısız kurulur: DC ve BP her ay başında yalnız önceki maçlarla (tüm 2020+, xi 0,0012), GAS ve Kalman
2020-01-01 başlangıç durumundan maç maç. 2024+ maçlarda 1X2, 2,5 Alt/Üst ve KG log-loss'u karşılaştırılır; ayrıca
ağırlıkları her ay son 24 ayda yeniden öğrenen ileriye dönük yöntem raporlanır.

    PYTHONPATH=src python scripts/milli_topluluk_agirligi_olcumu.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

import milli_baslangic_2020 as mb  # noqa: E402

from quantfoot.models.baslangic_durumu import milli_baslangic_yukle  # noqa: E402
from quantfoot.models.bivariate_poisson import DiagonalBivariatePoisson  # noqa: E402
from quantfoot.models.dixon_coles import TimeDecayedDixonColes  # noqa: E402
from quantfoot.models.weibull_copula import frank_copula_score_matrix, weibull_alpha_table, weibull_count_pmf  # noqa: E402

BASLA = pd.Timestamp("2022-01-01")
TEST = pd.Timestamp("2024-01-01")
ADLAR = ("DC", "Kalman", "GAS", "BP", "Weibull")
ADAYLAR = {"eski 0,30/0,25/0,25/0,10/0,10": (0.30, 0.25, 0.25, 0.10, 0.10),
           "DC 0,80 / Kalman 0,20": (0.80, 0.20, 0.0, 0.0, 0.0),
           "yalnız DC": (1.0, 0.0, 0.0, 0.0, 0.0)}


def _ozet(m: np.ndarray) -> np.ndarray:
    m = m / m.sum()
    i, j = np.indices(m.shape)
    return np.array([np.tril(m, -1).sum(), np.trace(m), np.triu(m, 1).sum(), m[(i + j) > 2.5].sum(),
                     m[(i > 0) & (j > 0)].sum()])


def bilesenler() -> tuple[pd.DataFrame, np.ndarray]:
    df = mb.oku(ROOT / "data" / "international_results.csv")
    df = df[df["date"] >= mb.KESIM].reset_index(drop=True)
    gas, kalman = mb.modeller()
    milli_baslangic_yukle(gas, kalman)
    alpha = weibull_alpha_table(1.06, max_n=8)
    satir, olas = [], []
    ay = dc = bp = None
    for r in df.itertuples(index=False):
        if r.date >= BASLA:
            m0 = r.date.to_period("M").to_timestamp()
            if m0 != ay:
                ay = m0
                tr = df[df["date"] < m0]
                gun = (tr["date"].max() - tr["date"]).dt.days.to_numpy(float)
                dc = TimeDecayedDixonColes(xi=0.0012, l2_reg=0.15).fit(
                    tr["home_team"], tr["away_team"], tr["home_score"], tr["away_score"], gun,
                    neutral_venue=tr["is_neutral"], goal_cap=5.0)
                bp = DiagonalBivariatePoisson(xi=0.0012, l2_reg=0.18).fit(
                    tr["home_team"], tr["away_team"], np.minimum(tr["home_score"], 5.0),
                    np.minimum(tr["away_score"], 5.0), gun)
            try:  # cli._run_intl_slate ile aynı çağrılar
                lam, mu = dc.expected_goals(r.home_team, r.away_team)
                mats = (dc.score_matrix(r.home_team, r.away_team),
                        kalman.score_matrix(r.home_team, r.away_team, match_date=r.date),
                        gas.score_matrix(r.home_team, r.away_team, match_date=r.date),
                        bp.score_matrix(r.home_team, r.away_team),
                        frank_copula_score_matrix(weibull_count_pmf(lam, 1.06, max_n=8, alpha_table=alpha),
                                                  weibull_count_pmf(mu, 1.06, max_n=8, alpha_table=alpha), theta=-0.15))
            except (KeyError, ValueError):
                mats = None
            if mats is not None:
                hg, ag = float(r.home_score), float(r.away_score)
                satir.append({"date": r.date, "s": 0 if hg > ag else (1 if hg == ag else 2),
                              "ust": int(hg + ag > 2.5), "kg": int(hg > 0 and ag > 0)})
                olas.append(np.stack([_ozet(m) for m in mats]))
        mb.oynat(gas, kalman, pd.DataFrame([r._asdict()]))
    return pd.DataFrame(satir), np.stack(olas)  # olas: (maç, bileşen, [H, D, A, Üst, KG])


def kayiplar(w: np.ndarray, olas: np.ndarray, y: pd.DataFrame) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    p = np.tensordot(olas, np.asarray(w, float), axes=([1], [0]))  # (maç, 5)
    s = y["s"].to_numpy()
    x12 = p[:, :3] / p[:, :3].sum(1, keepdims=True)
    l12 = -np.log(np.clip(x12[np.arange(len(s)), s], 1e-12, 1))
    out = []
    for k, col in ((3, "ust"), (4, "kg")):
        q = np.clip(p[:, k], 1e-9, 1 - 1e-9)
        t = y[col].to_numpy()
        out.append(-(t * np.log(q) + (1 - t) * np.log(1 - q)))
    return l12, out[0], out[1]


def ogren(olas: np.ndarray, y: pd.DataFrame) -> np.ndarray:
    def f(z: np.ndarray) -> float:
        w = np.exp(z - z.max())
        return float(kayiplar(w / w.sum(), olas, y)[0].mean())
    z = minimize(f, np.zeros(len(ADLAR)), method="Nelder-Mead", options={"maxiter": 3000}).x
    w = np.exp(z - z.max())
    return w / w.sum()


def _ci(d: np.ndarray) -> str:
    rng = np.random.default_rng(0)
    bs = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(2000)]
    return f"{d.mean():+.5f} [{np.percentile(bs, 2.5):+.5f}, {np.percentile(bs, 97.5):+.5f}]"


def main() -> None:
    y, olas = bilesenler()
    test = (y["date"] >= TEST).to_numpy()
    yt, ot = y[test].reset_index(drop=True), olas[test]
    eski = kayiplar(np.array(ADAYLAR["eski 0,30/0,25/0,25/0,10/0,10"]), ot, yt)
    print(f"2024+ n={len(yt):,}; eski ağırlık log-loss: 1X2 {eski[0].mean():.5f}, 2,5 {eski[1].mean():.5f}, "
          f"KG {eski[2].mean():.5f}")
    for ad, w in ADAYLAR.items():
        x = kayiplar(np.array(w), ot, yt)
        print(f"{ad:32s} 1X2 {_ci(x[0] - eski[0])} | 2,5 {_ci(x[1] - eski[1])} | KG {_ci(x[2] - eski[2])}")
    yuvarlanan = []
    for donem in sorted(yt["date"].dt.to_period("M").unique()):
        t0 = donem.to_timestamp()
        ogr = ((y["date"] < t0) & (y["date"] >= t0 - pd.Timedelta(days=730))).to_numpy()
        w = ogren(olas[ogr], y[ogr].reset_index(drop=True))
        sec = (yt["date"].dt.to_period("M") == donem).to_numpy()
        yuvarlanan.append(kayiplar(w, ot[sec], yt[sec].reset_index(drop=True))[0])
    print(f"{'son 24 ayda öğrenilen (aylık)':32s} 1X2 {_ci(np.concatenate(yuvarlanan) - eski[0])}")
    son = (y["date"] >= y["date"].max() - pd.Timedelta(days=730)).to_numpy()
    w = ogren(olas[son], y[son].reset_index(drop=True))
    print("bugün son 24 ayda öğrenilen ağırlık: " + ", ".join(f"{a} {v:.2f}" for a, v in zip(ADLAR, w, strict=True)))


if __name__ == "__main__":
    main()
