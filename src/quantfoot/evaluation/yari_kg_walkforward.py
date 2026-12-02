"""Gün-bazlı, sızıntısız walk-forward: 2Y KG (second_half_btts) ve iki yarıda KG.

İskelet GFI'nin Football Charts denemesinden esinlenir (lig ampirik, yarı-Poisson,
empirik Bayes karışımı; gün bittikten sonra sayaç güncellemesi) ama veri
`data/matches.csv`dır. GFI'nin ham maçları veya kodu kopyalanmaz.

Aynı gün içindeki maçlar birbirinin sonucunu görmez.
"""

from __future__ import annotations

import math
from collections import defaultdict

import numpy as np
import pandas as pd

from quantfoot.evaluation.kabul_kapisi import decide

POISSON_ALPHA = 10.0
EB_ALPHA = 12.0
BLEND_W = 0.65
MIN_LEAGUE_WARMUP = 20
MIN_TEAM_WARMUP = 5
MARKETS = ("second_half_btts", "both_halves_btts")
MODELS = ("league_empirical", "poisson_split", "eb_poisson_blend")
HOLDOUT_FROM = "2026-01-01"
DEV_FROM = "2016-01-01"


def _clip(p: float) -> float:
    return min(max(float(p), 1e-12), 1.0 - 1e-12)


def load_half_matches(path, *, min_date: str | None = None) -> pd.DataFrame:
    """İY+MS'si tutarlı maçlar: ikinci yarı golü negatif olmaz."""
    df = pd.read_csv(
        path,
        usecols=["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "HTHome", "HTAway"],
    )
    df["MatchDate"] = pd.to_datetime(df["MatchDate"])
    if min_date:
        df = df[df["MatchDate"] >= min_date]
    for c in ("FTHome", "FTAway", "HTHome", "HTAway"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    ok = (
        df["FTHome"].notna()
        & df["FTAway"].notna()
        & df["HTHome"].notna()
        & df["HTAway"].notna()
        & (df["FTHome"] >= df["HTHome"])
        & (df["FTAway"] >= df["HTAway"])
        & df["Division"].notna()
        & df["HomeTeam"].notna()
        & df["AwayTeam"].notna()
    )
    df = df.loc[ok].copy()
    df["h2h"] = df["FTHome"] - df["HTHome"]
    df["h2a"] = df["FTAway"] - df["HTAway"]
    df["day"] = df["MatchDate"].dt.strftime("%Y-%m-%d")
    return df.sort_values(["day", "Division", "HomeTeam", "AwayTeam"]).reset_index(drop=True)


def _metric_summary(pairs: list[tuple[float, int]]) -> dict:
    n = len(pairs)
    if n == 0:
        return {"n": 0, "base_rate": None, "brier": None, "logloss": None}
    p = np.array([x[0] for x in pairs], dtype=float)
    y = np.array([x[1] for x in pairs], dtype=float)
    p = np.clip(p, 1e-12, 1.0 - 1e-12)
    return {
        "n": n,
        "base_rate": round(float(y.mean()), 6),
        "brier": round(float(np.mean((p - y) ** 2)), 6),
        "logloss": round(float(np.mean(-(y * np.log(p) + (1.0 - y) * np.log(1.0 - p)))), 6),
    }


def _prepare(df: pd.DataFrame) -> pd.DataFrame:
    """load_half_matches çıktısı veya ham çerçeveyi değerlendirilebilir hale getir."""
    out = df.copy()
    if "MatchDate" in out.columns:
        out["MatchDate"] = pd.to_datetime(out["MatchDate"])
    if "day" not in out.columns:
        out["day"] = out["MatchDate"].dt.strftime("%Y-%m-%d")
    if "h2h" not in out.columns:
        out["h2h"] = out["FTHome"] - out["HTHome"]
        out["h2a"] = out["FTAway"] - out["HTAway"]
    return out.sort_values(["day", "Division", "HomeTeam", "AwayTeam"]).reset_index(drop=True)


def evaluate(df: pd.DataFrame) -> dict:
    """Sıralı gün gruplarında önceki istatistikle tahmin et, gün sonunda güncelle."""
    df = _prepare(df)
    lg_n: dict[str, int] = defaultdict(int)
    lg_g: dict[str, list[float]] = defaultdict(lambda: [0.0, 0.0, 0.0, 0.0])  # h1h,h1a,h2h,h2a
    lg_mk: dict[str, list[int]] = defaultdict(lambda: [0, 0])  # sh_btts, both_btts
    tm_side_n = {"h": defaultdict(int), "a": defaultdict(int)}
    tm_side_g = {"h": defaultdict(lambda: [0.0, 0.0, 0.0, 0.0]), "a": defaultdict(lambda: [0.0, 0.0, 0.0, 0.0])}
    tm_mk: dict[tuple, list[int]] = defaultdict(lambda: [0, 0, 0])  # n, sh, both

    preds: dict[str, dict[str, dict[str, list]]] = {
        cohort: {mkt: {mdl: [] for mdl in MODELS} for mkt in MARKETS}
        for cohort in ("dev_2016_2025", "holdout_2026")
    }
    warmup = 0
    holdout_fixtures = []
    evaluated = {"dev_2016_2025": 0, "holdout_2026": 0}

    days = df["day"].to_numpy()
    i = 0
    n = len(df)
    cols = df[["Division", "HomeTeam", "AwayTeam", "HTHome", "HTAway", "h2h", "h2a"]].to_numpy()

    while i < n:
        j = i + 1
        while j < n and days[j] == days[i]:
            j += 1
        day = days[i]
        cohort = "holdout_2026" if day >= HOLDOUT_FROM else "dev_2016_2025"
        # 1) tahmin
        for k in range(i, j):
            lg, home, away, hh, ha, sh, sa = cols[k]
            lg = str(lg)
            hk, ak = (lg, str(home)), (lg, str(away))
            ln = lg_n[lg]
            if ln < MIN_LEAGUE_WARMUP or tm_mk[hk][0] < MIN_TEAM_WARMUP or tm_mk[ak][0] < MIN_TEAM_WARMUP:
                warmup += 1
                continue
            if day < DEV_FROM:
                # 2016 öncesi yalnız ısınma (sayaç güncellemesi aşağıda).
                continue
            evaluated[cohort] += 1
            if cohort == "holdout_2026":
                holdout_fixtures.append((day, lg, str(home), str(away)))
            lg_rates = [c / ln for c in lg_mk[lg]]
            lg_means = [s / ln for s in lg_g[lg]]
            hn_h, an_a = tm_side_n["h"][hk], tm_side_n["a"][ak]
            hg, ag = tm_side_g["h"][hk], tm_side_g["a"][ak]
            denom = hn_h + an_a + POISSON_ALPHA
            l1h = (hg[0] + ag[1] + POISSON_ALPHA * lg_means[0]) / denom
            l1a = (ag[0] + hg[1] + POISSON_ALPHA * lg_means[1]) / denom
            l2h = (hg[2] + ag[3] + POISSON_ALPHA * lg_means[2]) / denom
            l2a = (ag[2] + hg[3] + POISSON_ALPHA * lg_means[3]) / denom
            p_h1 = (1.0 - math.exp(-l1h)) * (1.0 - math.exp(-l1a))
            p_h2 = (1.0 - math.exp(-l2h)) * (1.0 - math.exp(-l2a))
            p_pois = [p_h2, p_h1 * p_h2]
            hn_tot, an_tot = tm_mk[hk][0], tm_mk[ak][0]
            p_blend = []
            for idx in range(2):
                eb_h = (tm_mk[hk][idx + 1] + EB_ALPHA * lg_rates[idx]) / (hn_tot + EB_ALPHA)
                eb_a = (tm_mk[ak][idx + 1] + EB_ALPHA * lg_rates[idx]) / (an_tot + EB_ALPHA)
                p_blend.append(BLEND_W * p_pois[idx] + (1.0 - BLEND_W) * 0.5 * (eb_h + eb_a))
            y_sh = int(sh > 0 and sa > 0)
            y_both = int(hh > 0 and ha > 0 and sh > 0 and sa > 0)
            targets = (y_sh, y_both)
            model_preds = {
                "league_empirical": lg_rates,
                "poisson_split": p_pois,
                "eb_poisson_blend": p_blend,
            }
            for m_idx, mkt in enumerate(MARKETS):
                y = targets[m_idx]
                for mdl, vec in model_preds.items():
                    preds[cohort][mkt][mdl].append((_clip(vec[m_idx]), y))
        # 2) gün sonu güncelleme
        for k in range(i, j):
            lg, home, away, hh, ha, sh, sa = cols[k]
            lg = str(lg)
            hk, ak = (lg, str(home)), (lg, str(away))
            y_sh = int(sh > 0 and sa > 0)
            y_both = int(hh > 0 and ha > 0 and sh > 0 and sa > 0)
            lg_n[lg] += 1
            lg_g[lg][0] += float(hh)
            lg_g[lg][1] += float(ha)
            lg_g[lg][2] += float(sh)
            lg_g[lg][3] += float(sa)
            lg_mk[lg][0] += y_sh
            lg_mk[lg][1] += y_both
            tm_side_n["h"][hk] += 1
            tm_side_g["h"][hk][0] += float(hh)
            tm_side_g["h"][hk][1] += float(ha)
            tm_side_g["h"][hk][2] += float(sh)
            tm_side_g["h"][hk][3] += float(sa)
            tm_side_n["a"][ak] += 1
            tm_side_g["a"][ak][0] += float(ha)
            tm_side_g["a"][ak][1] += float(hh)
            tm_side_g["a"][ak][2] += float(sa)
            tm_side_g["a"][ak][3] += float(sh)
            for tk, _y_unused in ((hk, None), (ak, None)):
                tm_mk[tk][0] += 1
                tm_mk[tk][1] += y_sh
                tm_mk[tk][2] += y_both
        i = j

    metrics = {
        cohort: {mkt: {mdl: _metric_summary(preds[cohort][mkt][mdl]) for mdl in MODELS} for mkt in MARKETS}
        for cohort in preds
    }
    gates: list[dict] = []
    for mkt in MARKETS:
        pairs = preds["holdout_2026"][mkt]
        base_pairs = pairs["league_empirical"]
        if not base_pairs:
            continue
        y = [t[1] for t in base_pairs]
        p_base = [t[0] for t in base_pairs]
        for mdl in MODELS:
            if mdl == "league_empirical":
                continue
            cand = pairs[mdl]
            if len(cand) != len(base_pairs):
                continue
            d = decide(
                np.asarray(p_base),
                np.asarray([t[0] for t in cand]),
                np.asarray(y),
                fixtures=holdout_fixtures,
                source=f"holdout_2026:{mkt}:{mdl}",
            )
            gates.append(d.to_dict())
    return {
        "total_rows": int(n),
        "warmup_excluded": int(warmup),
        "evaluated": evaluated,
        "parameters": {
            "poisson_alpha": POISSON_ALPHA,
            "eb_alpha": EB_ALPHA,
            "blend_w": BLEND_W,
            "min_league_warmup": MIN_LEAGUE_WARMUP,
            "min_team_warmup": MIN_TEAM_WARMUP,
            "dev_from": DEV_FROM,
            "holdout_from": HOLDOUT_FROM,
        },
        "metrics": metrics,
        "gate": gates,
        "any_promote": any(g.get("promote") for g in gates),
    }
