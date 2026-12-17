"""Kulüp slate topluluğunun ağırlıkları: Kalman 0,45 / Dixon-Coles 0,35 / Weibull-Frank 0,20 ile karışımlar.

`quantfoot slate --mode clubs` ile aynı kurulum: Kalman tüm piramit liglerinde maç maç güncellenir (her maçtan önce
tahmin alınır), Dixon-Coles dokuz varsayılan ligde her ay başında yalnız önceki maçlarla lig başına kurulur (tüm 2020+,
xi 0,0020), Weibull-Frank Kalman'ın beklenen golleriyle kurulur. 2024+ maçlarda 1X2, 2,5 Alt/Üst ve KG log-loss'u
bootstrap %95 aralıkla karşılaştırılır.

    PYTHONPATH=src python scripts/kulup_topluluk_agirligi_olcumu.py
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from quantfoot.data.loader import DEFAULT_LEAGUES, load_matches
from quantfoot.data.xg_proxy import BoxScoreXGModel
from quantfoot.models.dixon_coles import TimeDecayedDixonColes
from quantfoot.models.kalman import KalmanPoissonModel
from quantfoot.models.pyramid import PYRAMID_DIVISIONS
from quantfoot.models.weibull_copula import frank_copula_score_matrix, weibull_alpha_table, weibull_count_pmf

TEST = pd.Timestamp("2024-01-01")
ADLAR = ("Kalman", "DC", "Weibull")
ADAYLAR = {"eski 0,45/0,35/0,20": (0.45, 0.35, 0.20),
           "Kalman 0,30 / DC 0,70": (0.30, 0.70, 0.0),
           "Kalman 0,40 / DC 0,60": (0.40, 0.60, 0.0),
           "Kalman 0,50 / DC 0,50": (0.50, 0.50, 0.0),
           "yalnız DC": (0.0, 1.0, 0.0),
           "yalnız Kalman": (1.0, 0.0, 0.0)}


def _ozet(m: np.ndarray) -> np.ndarray:
    m = m / m.sum()
    i, j = np.indices(m.shape)
    return np.array([m[i > j].sum(), m[i == j].sum(), m[i < j].sum(), m[i + j > 2].sum(),
                     m[(i > 0) & (j > 0)].sum()])


def _kayip(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    eps = 1e-9
    l1 = -np.log(np.clip(p[:, :3][np.arange(len(y)), y[:, 0]], eps, 1))
    l2 = -np.log(np.clip(np.where(y[:, 1] == 1, p[:, 3], 1 - p[:, 3]), eps, 1))
    l3 = -np.log(np.clip(np.where(y[:, 2] == 1, p[:, 4], 1 - p[:, 4]), eps, 1))
    return np.stack([l1, l2, l3], axis=1)


def topla() -> tuple[np.ndarray, np.ndarray, pd.DataFrame]:
    df = load_matches(leagues=list(PYRAMID_DIVISIONS), min_date="2020-01-01", require_odds=False,
                      include_season_history=True)
    df = df.sort_values(["MatchDate", "Division"]).reset_index(drop=True)
    df["hx"], df["ax"] = BoxScoreXGModel().fit(df[df["MatchDate"] < TEST]).transform(df)
    alpha_w = weibull_alpha_table(1.08, max_n=8)
    kalman = KalmanPoissonModel()
    dc_cache: dict[tuple[str, pd.Timestamp], TimeDecayedDixonColes | None] = {}
    bil, ys, satir = [], [], []
    for r in df.itertuples(index=False):
        div = str(r.Division)
        if r.MatchDate >= TEST and div in DEFAULT_LEAGUES:
            ay = r.MatchDate.to_period("M").to_timestamp()
            if (div, ay) not in dc_cache:
                tr = df[(df["Division"] == div) & (df["MatchDate"] < ay)]
                dc_cache[(div, ay)] = None if len(tr) < 120 else TimeDecayedDixonColes(xi=0.0020, l2_reg=0.06).fit(
                    tr["HomeTeam"], tr["AwayTeam"], tr["FTHome"], tr["FTAway"],
                    (ay - tr["MatchDate"]).dt.days.to_numpy(float),
                    home_xg=tr["hx"], away_xg=tr["ax"], xg_weight=0.25)
            dc = dc_cache[(div, ay)]
            try:
                if dc is None:
                    raise KeyError(div)
                m_dc = dc.score_matrix(r.HomeTeam, r.AwayTeam)
                m_k = kalman.score_matrix(r.HomeTeam, r.AwayTeam, match_date=r.MatchDate, div=div)
                lam, mu = kalman.expected_goals(r.HomeTeam, r.AwayTeam, match_date=r.MatchDate, div=div)
                m_w = frank_copula_score_matrix(weibull_count_pmf(lam, 1.08, max_n=8, alpha_table=alpha_w),
                                                weibull_count_pmf(mu, 1.08, max_n=8, alpha_table=alpha_w),
                                                theta=-0.18)
                bil.append(np.stack([_ozet(m_k), _ozet(m_dc), _ozet(m_w)]))
                h, a = int(r.FTHome), int(r.FTAway)
                ys.append([0 if h > a else (1 if h == a else 2), int(h + a > 2), int(h > 0 and a > 0)])
                satir.append((r.MatchDate, div))
            except (KeyError, ValueError):
                pass
        hs = float(r.HomeTarget) if pd.notna(getattr(r, "HomeTarget", np.nan)) else 4.2
        as_ = float(r.AwayTarget) if pd.notna(getattr(r, "AwayTarget", np.nan)) else 4.2
        kalman.update(r.HomeTeam, r.AwayTeam, float(r.FTHome), float(r.FTAway), hxg=float(r.hx), axg=float(r.ax),
                      hsot=hs, asot=as_, match_date=r.MatchDate, div=div)
    return np.array(bil), np.array(ys), pd.DataFrame(satir, columns=["MatchDate", "Division"])


def main() -> None:
    bil, y, meta = topla()
    rng = np.random.default_rng(7)
    boot = rng.integers(0, len(y), size=(2000, len(y)))
    base = _kayip(np.einsum("k,nkp->np", np.array(ADAYLAR["eski 0,45/0,35/0,20"]), bil), y)
    print(f"2024+ n={len(y):,}; eski log-loss: 1X2 {base[:, 0].mean():.5f}, 2,5 {base[:, 1].mean():.5f}, "
          f"KG {base[:, 2].mean():.5f}")
    for ad, w in ADAYLAR.items():
        d = _kayip(np.einsum("k,nkp->np", np.array(w), bil), y) - base
        parca = []
        for k, pazar in enumerate(("1X2", "2,5", "KG")):
            b = d[boot, k].mean(axis=1)
            parca.append(f"{pazar} {d[:, k].mean():+.5f} [{np.quantile(b, .025):+.5f}, {np.quantile(b, .975):+.5f}]")
        print(f"{ad:24s} " + " | ".join(parca))
    yil = meta["MatchDate"].dt.year.clip(upper=2025)
    for ad in ("Kalman 0,40 / DC 0,60", "Kalman 0,30 / DC 0,70"):
        d = _kayip(np.einsum("k,nkp->np", np.array(ADAYLAR[ad]), bil), y)[:, 0] - base[:, 0]
        print(ad, "yıla göre 1X2:", ", ".join(f"{int(k)}{'+' if k == 2025 else ''} {v:+.5f}"
                                            for k, v in pd.Series(d).groupby(yil.to_numpy()).mean().items()))


if __name__ == "__main__":
    main()
