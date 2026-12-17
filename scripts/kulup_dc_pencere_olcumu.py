"""Kulüp Dixon-Coles penceresi: lig başına son 900 maç (eski üretim) ile daha uzun pencereler ve 2020+ geçmişin tamamı.

Dokuz varsayılan ligde 2024-01-01'den itibaren her ay başında model yalnız o tarihten önceki maçlarla yeniden kurulur
(sızıntısız) ve o ayın maçlarında 1X2 log-loss ölçülür. Kutu skoru xG vekili 2024 öncesi maçlarla kurulur.

Çalıştırma: ``PYTHONPATH=src python scripts/kulup_dc_pencere_olcumu.py`` (birkaç dakika sürer).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from quantfoot.data.loader import DEFAULT_LEAGUES, load_matches
from quantfoot.data.xg_proxy import BoxScoreXGModel
from quantfoot.models.dixon_coles import TimeDecayedDixonColes

T0 = pd.Timestamp("2024-01-01")
CONFIGS = [("son 900 maç", 900, 0.0020), ("son 1500 maç", 1500, 0.0020), ("tüm 2020+", None, 0.0020),
           ("tüm 2020+, xi 0,0015", None, 0.0015), ("tüm 2020+, xi 0,0030", None, 0.0030)]


def _outcome(h: float, a: float) -> int:
    return 0 if h > a else (1 if h == a else 2)


def main() -> None:
    df = load_matches(leagues=list(DEFAULT_LEAGUES), min_date="2020-01-01", require_odds=False,
                      include_season_history=True)
    df = df.sort_values(["MatchDate", "Division"]).reset_index(drop=True)
    xg = BoxScoreXGModel().fit(df[df["MatchDate"] < T0])
    df["hx"], df["ax"] = xg.transform(df)
    months = pd.date_range(T0, df["MatchDate"].max() + pd.offsets.MonthBegin(1), freq="MS")
    losses: dict[str, np.ndarray] = {}
    for name, window, xi in CONFIGS:
        out: list[float] = []
        for div in DEFAULT_LEAGUES:
            d = df[df["Division"] == div]
            for m0, m1 in zip(months[:-1], months[1:], strict=True):
                test = d[(d["MatchDate"] >= m0) & (d["MatchDate"] < m1)]
                if test.empty:
                    continue
                train = d[d["MatchDate"] < m0]
                if window is not None:
                    train = train.tail(window)
                days = (m0 - train["MatchDate"]).dt.days.to_numpy(float)
                model = TimeDecayedDixonColes(xi=xi, l2_reg=0.06).fit(
                    train["HomeTeam"], train["AwayTeam"], train["FTHome"], train["FTAway"], days,
                    home_xg=train["hx"], away_xg=train["ax"], xg_weight=0.25)
                for r in test.itertuples():
                    try:
                        p = np.asarray(model.predict_1x2(r.HomeTeam, r.AwayTeam), float)
                        out.append(-np.log(max(p[_outcome(r.FTHome, r.FTAway)] / p.sum(), 1e-9)))
                    except (KeyError, ValueError):
                        out.append(np.nan)
        losses[name] = np.array(out)
    base = losses[CONFIGS[0][0]]
    for name, values in losses.items():
        ok = np.isfinite(values) & np.isfinite(base)
        diff = values[ok] - base[ok]
        se = diff.std(ddof=1) / np.sqrt(ok.sum()) if ok.sum() > 1 else 0.0
        print(f"{name:22s} log-loss={values[ok].mean():.5f} fark={diff.mean():+.5f} SE={se:.5f} n={ok.sum()}")


if __name__ == "__main__":
    main()
