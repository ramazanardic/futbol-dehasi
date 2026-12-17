"""Lig kuyruk rejimlerini (tail_goals._DEFAULT_LEAGUE_REGIMES) arşiv skorlarında CLUB_REGIME ile ölçer.

Her yarışmada takım hücum/savunma gücü ileriye dönük (yalnız maç öncesi skorlarla, EWMA) tahmin edilir; her
rejim belirtecinin maçlarında elle rejimin skor log-olabilirliği CLUB_REGIME ile karşılaştırılır (maç başı fark,
bootstrap %95 aralık). Kontrol: aynı aşırı yayılım parametreleri belirteçsiz kulüp liglerinde de denenir; gürültülü
ortalama tahmini aşırı yayılımı kendiliğinden ödüllendirdiği için belirteç kazancı bu kontrolü aşmalıdır.

    PYTHONPATH=src python scripts/kuyruk_rejim_olcumu.py
"""

from __future__ import annotations

from collections import defaultdict

import numpy as np
import pandas as pd

from quantfoot.markets.tail_goals import _DEFAULT_LEAGUE_REGIMES as REGIMES
from quantfoot.markets.tail_goals import CLUB_REGIME, DEFAULT_RHO
from quantfoot.markets.tail_goals import negative_binomial_score_matrix as score_matrix

EWMA = 0.15
MIN_TEAM_GAMES = 5
MIN_COMP_GAMES = 30


def rated_matches(path: str = "data/arsiv/maclar.csv.gz") -> pd.DataFrame:
    d = pd.read_csv(path, usecols=["tarih", "yarisma", "ev", "dep", "hg", "ag"]).dropna()
    d = d[(d.hg >= 0) & (d.ag >= 0) & (d.hg <= 14) & (d.ag <= 14)].sort_values("tarih")
    rows = []
    for comp, g in d.groupby("yarisma", sort=False):
        att: dict = defaultdict(lambda: None)
        de: dict = defaultdict(lambda: None)
        n: dict = defaultdict(int)
        hs: list[float] = []
        aw: list[float] = []
        for r in g.itertuples():
            if len(hs) >= MIN_COMP_GAMES and n[r.ev] >= MIN_TEAM_GAMES and n[r.dep] >= MIN_TEAM_GAMES:
                mh, ma = np.mean(hs[-300:]), np.mean(aw[-300:])
                avg = (mh + ma) / 2
                mu_h = mh * (att[r.ev] / avg) * (de[r.dep] / avg)
                mu_a = ma * (att[r.dep] / avg) * (de[r.ev] / avg)
                slug = str(comp).split("/")[-1].lower()
                rows.append((comp, slug, float(np.clip(mu_h, 0.1, 5)), float(np.clip(mu_a, 0.1, 5)), int(r.hg), int(r.ag)))
            for team, gf, ga in ((r.ev, r.hg, r.ag), (r.dep, r.ag, r.hg)):
                att[team] = max(0.05, gf if att[team] is None else (1 - EWMA) * att[team] + EWMA * gf)
                de[team] = max(0.05, ga if de[team] is None else (1 - EWMA) * de[team] + EWMA * ga)
                n[team] += 1
            hs.append(r.hg)
            aw.append(r.ag)
    x = pd.DataFrame(rows, columns=["comp", "slug", "mh", "ma", "hg", "ag"])
    x["tok"] = [next((t for t, _ in REGIMES if t in s), None) for s in x.slug]
    return x


def loglik(df: pd.DataFrame, params: tuple[float, float, float]) -> np.ndarray:
    nu, alpha, kappa = params
    out = []
    for r in df.itertuples():
        m = score_matrix(r.mh, r.ma, alpha_nb=alpha, rho=DEFAULT_RHO, shared_kappa=kappa, com_nu=nu, max_goals=14)
        out.append(np.log(max(m[r.hg, r.ag] / m.sum(), 1e-12)))
    return np.array(out)


def report(label: str, diff: np.ndarray, rng: np.random.Generator) -> None:
    boot = [diff[rng.integers(0, len(diff), len(diff))].mean() for _ in range(1000)]
    lo, hi = np.percentile(boot, [2.5, 97.5])
    print(f"{label:40s} n={len(diff):5d} rejim-kulüp {diff.mean():+.4f} [{lo:+.4f}, {hi:+.4f}]")


def main() -> None:
    x = rated_matches()
    rng = np.random.default_rng(0)
    for token, params in REGIMES:
        s = x[x.tok == token]
        if len(s) < 50:
            print(f"{token:40s} n={len(s):5d} (yetersiz)")
            continue
        report(f"{token} {params}", loglik(s, params) - loglik(s, CLUB_REGIME), rng)
    control = x[x.tok.isna()].sample(min(6000, int(x.tok.isna().sum())), random_state=1)
    base = loglik(control, CLUB_REGIME)
    for params in sorted({p for _, p in REGIMES}):
        report(f"KONTROL kulüp {params}", loglik(control, params) - base, rng)


if __name__ == "__main__":
    main()
