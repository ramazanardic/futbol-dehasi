"""Milli maç Dixon-Coles ve çift değişkenli Poisson: sabit 900 günlük pencere mi, 2020+ geçmişin tamamı mı?

``data/international_results.csv`` (kadın maçları ayıklanır) üzerinde 2024+ ileriye dönük 1X2 log-loss. Her ay
yalnız o aydan önceki maçlarla yeniden kurulur. Referans: eski üretim ayarı (900 gün, xi 0,0018). Fark = hâl −
referans (negatif: hâl iyi), bootstrap %95 aralık.

    PYTHONPATH=src python scripts/milli_dc_pencere_olcumu.py
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from quantfoot.models.bivariate_poisson import DiagonalBivariatePoisson
from quantfoot.models.dixon_coles import TimeDecayedDixonColes

TEST_START = pd.Timestamp("2024-01-01")
TUM = 100_000


def load() -> pd.DataFrame:
    h = pd.read_csv("data/international_results.csv")
    h["date"] = pd.to_datetime(h.date)
    h = h.dropna(subset=["home_score", "away_score"]).sort_values("date", kind="stable")
    kadin = h.home_team.str.contains("women", case=False) | h.tournament.str.contains("women", case=False)
    h = h[~kadin].copy()
    h["neutral"] = h.neutral.astype(str).str.upper().eq("TRUE")
    return h.reset_index(drop=True)


def _y(hg: float, ag: float) -> int:
    return 0 if hg > ag else (1 if hg == ag else 2)


def _ll(p: np.ndarray, hg: float, ag: float) -> float:
    return float(-np.log(max(p[_y(hg, ag)] / p.sum(), 1e-9)))


def kos(h: pd.DataFrame, model: str, pencere: int, xi: float) -> np.ndarray:
    out = []
    months = pd.date_range(TEST_START, h.date.max() + pd.offsets.MonthBegin(1), freq="MS")
    for m0, m1 in zip(months[:-1], months[1:]):
        tr = h[(h.date < m0) & (h.date >= m0 - pd.Timedelta(days=pencere))]
        te = h[(h.date >= m0) & (h.date < m1)]
        if te.empty:
            continue
        gun = (m0 - tr.date).dt.days.to_numpy(float)
        if model == "dc":
            dc = TimeDecayedDixonColes(xi=xi, l2_reg=0.15).fit(
                tr.home_team, tr.away_team, tr.home_score, tr.away_score, gun, neutral_venue=tr.neutral, goal_cap=5.0)
            out += [_ll(np.asarray(dc.predict_1x2(r.home_team, r.away_team, neutral=r.neutral), float),
                        r.home_score, r.away_score) for r in te.itertuples()]
        else:
            bp = DiagonalBivariatePoisson(xi=xi, l2_reg=0.18).fit(
                tr.home_team, tr.away_team, np.minimum(tr.home_score, 5.0), np.minimum(tr.away_score, 5.0), gun)
            for r in te.itertuples():
                m = np.asarray(bp.score_matrix(r.home_team, r.away_team), float)
                out.append(_ll(np.array([np.tril(m, -1).sum(), np.trace(m), np.triu(m, 1).sum()]),
                               r.home_score, r.away_score))
    return np.array(out)


def main() -> None:
    h = load()
    rng = np.random.default_rng(0)
    for model, ad in (("dc", "Dixon-Coles"), ("bp", "Çift değişkenli Poisson")):
        ref = kos(h, model, 900, 0.0018)
        print(f"{ad}: 900 gün, xi 0,0018 = {ref.mean():.5f} (n={len(ref)})")
        for xi in (0.0008, 0.0012, 0.0018, 0.0025):
            r = kos(h, model, TUM, xi)
            d = r - ref
            boot = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(2000)]
            lo, hi = np.percentile(boot, [2.5, 97.5])
            print(f"  tüm 2020+, xi {xi}: {r.mean():.5f} fark {d.mean():+.5f} [{lo:+.5f}, {hi:+.5f}]")


if __name__ == "__main__":
    main()
