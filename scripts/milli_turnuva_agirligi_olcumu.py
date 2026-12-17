"""Milli maç turnuva ağırlığı (eski elle değerler: hazırlık 0,45, büyük turnuva 1,25) eşit ağırlığa karşı.

``data/international_results.csv`` üzerinde 2022+ ileriye dönük 1X2 log-loss: GAS ve Kalman maç maç güncellenir,
Dixon-Coles her ay yalnız o aydan önceki 900 günle yeniden kurulur. Fark = eski ağırlık − eşit (negatif: eski iyi),
bootstrap %95 aralık.

    PYTHONPATH=src python scripts/milli_turnuva_agirligi_olcumu.py
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from quantfoot.models.dixon_coles import TimeDecayedDixonColes
from quantfoot.models.gas_poisson import GASPoissonModel
from quantfoot.models.kalman import KalmanPoissonModel

TEST_START = pd.Timestamp("2022-01-01")


def eski_agirlik(tournament: str) -> float:
    t = str(tournament).lower()
    if "friendly" in t:
        return 0.45
    if any(k in t for k in ("world cup", "euro", "copa américa", "copa america", "african cup")):
        return 1.25
    return 1.0


def esit(_: str) -> float:
    return 1.0


def load() -> pd.DataFrame:
    h = pd.read_csv("data/international_results.csv")
    h["date"] = pd.to_datetime(h.date)
    h = h.dropna(subset=["home_score", "away_score"]).sort_values("date")
    h["neutral"] = h.neutral.astype(str).str.upper().eq("TRUE")
    return h


def _y(hg: float, ag: float) -> int:
    return 0 if hg > ag else (1 if hg == ag else 2)


def online(h: pd.DataFrame, weight) -> dict[str, np.ndarray]:
    gas = GASPoissonModel(mu0=0.10, home_adv=0.22, persist=0.985, k_att=0.06, k_def=0.06, offseason_days=60, offseason_reversion=0.82)
    kal = KalmanPoissonModel(mu0=0.10, home_adv=0.22, offseason_days=60, reversion=0.85)
    out: dict[str, list[float]] = {"GAS": [], "Kalman": []}
    for r in h.itertuples():
        hg, ag = float(r.home_score), float(r.away_score)
        if r.date >= TEST_START:
            for name, model in (("GAS", gas), ("Kalman", kal)):
                p = np.asarray(model.predict_1x2(r.home_team, r.away_team, neutral=r.neutral, match_date=r.date), float)
                out[name].append(-np.log(max(p[_y(hg, ag)] / p.sum(), 1e-9)))
        cw = weight(r.tournament)
        gas.update(r.home_team, r.away_team, min(hg, 5), min(ag, 5), neutral=r.neutral, match_date=r.date, comp_weight=cw)
        kal.update(r.home_team, r.away_team, min(hg, 5), min(ag, 5), match_date=r.date, neutral=r.neutral, comp_weight=cw)
    return {k: np.array(v) for k, v in out.items()}


def monthly_dc(h: pd.DataFrame, weight) -> np.ndarray:
    out = []
    months = pd.date_range(TEST_START, h.date.max() + pd.offsets.MonthBegin(1), freq="MS")
    for m0, m1 in zip(months[:-1], months[1:]):
        tr = h[(h.date < m0) & (h.date >= m0 - pd.Timedelta(days=900))]
        te = h[(h.date >= m0) & (h.date < m1)]
        if te.empty:
            continue
        dc = TimeDecayedDixonColes(xi=0.0018, l2_reg=0.15).fit(
            tr.home_team, tr.away_team, tr.home_score, tr.away_score, (m0 - tr.date).dt.days.to_numpy(float),
            neutral_venue=tr.neutral, sample_weights=tr.tournament.map(weight).to_numpy(float), goal_cap=5.0,
        )
        for r in te.itertuples():
            p = np.asarray(dc.predict_1x2(r.home_team, r.away_team, neutral=r.neutral), float)
            out.append(-np.log(max(p[_y(r.home_score, r.away_score)] / p.sum(), 1e-9)))
    return np.array(out)


def main() -> None:
    h = load()
    rng = np.random.default_rng(0)
    old, eq = online(h, eski_agirlik), online(h, esit)
    old["Dixon-Coles"], eq["Dixon-Coles"] = monthly_dc(h, eski_agirlik), monthly_dc(h, esit)
    for name in old:
        d = old[name] - eq[name]
        d = d[np.isfinite(d)]
        boot = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(2000)]
        lo, hi = np.percentile(boot, [2.5, 97.5])
        print(f"{name:12s} n={len(d)} eski={np.nanmean(old[name]):.4f} eşit={np.nanmean(eq[name]):.4f} fark={d.mean():+.5f} [{lo:+.5f}, {hi:+.5f}]")


if __name__ == "__main__":
    main()
