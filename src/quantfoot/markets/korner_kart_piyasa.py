"""Piyasa bilgili korner ve kart modeli.

Takımların korner/kart beklentisini, maç oranlarının söylediği güç farkı ve gol beklentisiyle birleştirir:
favori takım daha çok korner kazanır, gol beklentisi yüksek maçta korner artar. Her takım için bir LightGBM
Poisson regresyonu (ev korner, deplasman korner, ev kart, deplasman kart). Dağılım: korner negatif binom (aşırı
yayılım doğrulama döneminden), kart Poisson; toplam çizgiler iki takımın evrişimi, toplam korner için ayrı yayılım.

Girdiler yalnız maçtan önce bilinenler: oranlar (Pinnacle, yoksa Bet365), takımın önceki maçlarındaki üstel
ağırlıklı korner/kart ortalaması, ligin önceki maçlardaki ortalaması. Ölçüm: ``reports/research/korner_kart.md``.
Arşivde korner/kart oranı yok: kalibrasyon ve log-loss ölçülür, piyasaya karşı kâr ölçülemez.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import json
from pathlib import Path
from typing import Any, Mapping

import numpy as np
import pandas as pd
from scipy.stats import nbinom, poisson

MODEL_DIR = Path(__file__).resolve().parents[3] / "data" / "calibration" / "korner_kart"
TEAM_ALPHA = 0.08
LEAGUE_ALPHA = 0.005
LEAGUE_CARD_ALPHA = 0.02  # kart eğilimi sezonlar arasında hızlı değişiyor (hakem talimatları)
TARGETS = ("hc", "ac", "hk", "ak")
FEATURES = ["p_h", "p_d", "p_a", "p_o", "sup", "h_cf_e", "h_ca_e", "a_cf_e", "a_ca_e", "h_yf_e", "h_ya_e",
            "a_yf_e", "a_ya_e", "h_n", "a_n", "lg_c", "lg_y"]
LGB_PARAMS = dict(objective="poisson", learning_rate=0.03, num_leaves=31, min_child_samples=200, subsample=0.8,
                  subsample_freq=1, colsample_bytree=0.8, verbose=-1, random_state=7)
STAT_COLS = ["HomeCorners", "AwayCorners", "HomeYellow", "AwayYellow", "HomeRed", "AwayRed"]
K = np.arange(0, 31)


def _devig_power(odds: np.ndarray) -> np.ndarray:
    from quantfoot.models.kapanis_motoru import devig_power_batch

    return devig_power_batch(np.asarray(odds, dtype=float))


def market_features(df: pd.DataFrame) -> pd.DataFrame:
    """Maç oranlarından olasılıklar (Pinnacle ön kapanış, yoksa Bet365)."""
    x12 = pd.DataFrame({a: df[a].fillna(df[b]) if a in df else df[b]
                        for a, b in zip(("PSHome", "PSDraw", "PSAway"), ("OddHome", "OddDraw", "OddAway"))})
    ou = pd.DataFrame({a: df[a].fillna(df[b]) if a in df else df[b]
                       for a, b in zip(("PSOver25", "PSUnder25"), ("Over25", "Under25"))})
    p = _devig_power(x12.to_numpy(float))
    po = _devig_power(ou.to_numpy(float))
    out = pd.DataFrame({"p_h": p[:, 0], "p_d": p[:, 1], "p_a": p[:, 2], "p_o": po[:, 0]}, index=df.index)
    out["sup"] = np.log(out.p_h / out.p_a)
    return out


def history_features(df: pd.DataFrame) -> pd.DataFrame:
    """Her maç için takımın ve ligin YALNIZ önceki maçlarından üstel ortalamalar (df tarih sıralı olmalı)."""
    d = df.reset_index(drop=True)
    idx = np.arange(len(d))
    hk = d.HomeYellow + d.HomeRed.fillna(0)
    ak = d.AwayYellow + d.AwayRed.fillna(0)
    long = pd.concat([
        pd.DataFrame({"i": idx, "team": d.HomeTeam, "cf": d.HomeCorners, "ca": d.AwayCorners, "yf": hk, "ya": ak,
                      "home": 1}),
        pd.DataFrame({"i": idx, "team": d.AwayTeam, "cf": d.AwayCorners, "ca": d.HomeCorners, "yf": ak, "ya": hk,
                      "home": 0}),
    ]).sort_values(["i", "home"], ascending=[True, False], kind="stable")
    g = long.groupby("team", sort=False)
    for c in ("cf", "ca", "yf", "ya"):
        long[c + "_e"] = g[c].transform(lambda s: s.shift().ewm(alpha=TEAM_ALPHA, min_periods=1).mean())
    long["n"] = g.cumcount()
    out = pd.DataFrame(index=d.index)
    for side, flag in (("h", 1), ("a", 0)):
        part = long[long.home == flag].set_index("i")
        for c in ("cf_e", "ca_e", "yf_e", "ya_e", "n"):
            out[f"{side}_{c}"] = part[c].reindex(idx).to_numpy()
    for name, src, alpha in (("lg_c", d.HomeCorners + d.AwayCorners, LEAGUE_ALPHA), ("lg_y", hk + ak, LEAGUE_CARD_ALPHA)):
        out[name] = src.groupby(d.Division).transform(
            lambda s, a=alpha: s.shift().ewm(alpha=a, min_periods=50).mean()).to_numpy()
    return out


def prepare(df: pd.DataFrame) -> pd.DataFrame:
    d = df.dropna(subset=STAT_COLS[:4]).sort_values(["MatchDate", "MatchTime"], kind="stable").reset_index(drop=True)
    feats = pd.concat([market_features(d), history_features(d)], axis=1)
    d = pd.concat([d, feats], axis=1)
    d["hc"], d["ac"] = d.HomeCorners, d.AwayCorners
    d["hk"], d["ak"] = d.HomeYellow + d.HomeRed.fillna(0), d.AwayYellow + d.AwayRed.fillna(0)
    return d


def _nb_pmf(mu: np.ndarray, ratio: float) -> np.ndarray:
    mu = np.asarray(mu, dtype=float)
    if ratio <= 1.0001:
        return poisson.pmf(K[None, :], mu[:, None])
    n = mu / (ratio - 1.0)
    return nbinom.pmf(K[None, :], n[:, None], (n / (n + mu))[:, None])


def _convolve(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    out = np.zeros((a.shape[0], 2 * len(K) - 1))
    for i in range(len(K)):
        out[:, i:i + len(K)] += a[:, [i]] * b
    return out


@dataclass
class KornerKartModel:
    boosters: dict[str, Any]
    corner_ratio: float = 1.4
    total_corner_ratio: float = 1.2
    trained_until: str = ""
    extra: dict[str, Any] = field(default_factory=dict)

    def expected(self, X: pd.DataFrame) -> dict[str, np.ndarray]:
        return {t: np.asarray(self.boosters[t].predict(X[FEATURES])) for t in TARGETS}

    def line_probs(self, X: pd.DataFrame) -> pd.DataFrame:
        mu = self.expected(X)
        ph, pa = _nb_pmf(mu["hc"], self.corner_ratio), _nb_pmf(mu["ac"], self.corner_ratio)
        # toplam korner: ortalama korunur, yayılım ayrı (iki takımın kornerleri birbirine ters bağlı)
        tot = _nb_pmf(mu["hc"] + mu["ac"], self.total_corner_ratio)
        kh, ka = poisson.pmf(K[None, :], mu["hk"][:, None]), poisson.pmf(K[None, :], mu["ak"][:, None])
        kt = _convolve(kh, ka)
        out = {"Beklenen korner": mu["hc"] + mu["ac"], "Beklenen kart": mu["hk"] + mu["ak"]}
        for line in (7.5, 8.5, 9.5, 10.5, 11.5, 12.5):
            out[f"Korner {line} Üst"] = tot[:, int(line) + 1:].sum(1)
        for line in (3.5, 4.5, 5.5):
            out[f"Ev Korner {line} Üst"] = ph[:, int(line) + 1:].sum(1)
            out[f"Dep Korner {line} Üst"] = pa[:, int(line) + 1:].sum(1)
        out["Korner 1"] = (ph[:, :, None] * pa[:, None, :] * (K[:, None] > K[None, :])).sum((1, 2))
        out["Korner 2"] = (ph[:, :, None] * pa[:, None, :] * (K[:, None] < K[None, :])).sum((1, 2))
        for line in (2.5, 3.5, 4.5, 5.5, 6.5):
            out[f"Kart {line} Üst"] = kt[:, int(line) + 1:].sum(1)
        for line in (0.5, 1.5, 2.5):
            out[f"Ev Kart {line} Üst"] = kh[:, int(line) + 1:].sum(1)
            out[f"Dep Kart {line} Üst"] = ka[:, int(line) + 1:].sum(1)
        return pd.DataFrame(out, index=X.index)

    def save(self, directory: Path = MODEL_DIR) -> None:
        directory.mkdir(parents=True, exist_ok=True)
        for t, b in self.boosters.items():
            booster = getattr(b, "booster_", b)
            (directory / f"{t}.txt").write_text(booster.model_to_string(), encoding="utf-8", newline="\n")
        meta = {"corner_ratio": self.corner_ratio, "total_corner_ratio": self.total_corner_ratio,
                "trained_until": self.trained_until, "features": FEATURES, **self.extra}
        (directory / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")


def load(directory: Path = MODEL_DIR) -> KornerKartModel:
    import lightgbm as lgb

    meta = json.loads((directory / "meta.json").read_text(encoding="utf-8"))
    boosters = {t: lgb.Booster(model_str=(directory / f"{t}.txt").read_text(encoding="utf-8").replace("\r", ""))
                for t in TARGETS}
    return KornerKartModel(boosters, meta["corner_ratio"], meta["total_corner_ratio"], meta["trained_until"])


def _dispersion(y: np.ndarray, mu: np.ndarray) -> float:
    return float(max(((y - mu) ** 2).mean() / mu.mean(), 1.0))


def train(d: pd.DataFrame, until: str, valid_from: str | None = None) -> KornerKartModel:
    """``prepare`` çıktısıyla ``until`` öncesi eğitim. Ağaç sayısı ve yayılım ``valid_from``..``until`` aralığında
    seçilir; ardından model tüm ``until`` öncesiyle yeniden eğitilir."""
    import lightgbm as lgb

    d = d[d.MatchDate < until]
    valid_from = valid_from or str((pd.Timestamp(until) - pd.DateOffset(years=1)).date())
    tr, va = d[d.MatchDate < valid_from], d[d.MatchDate >= valid_from]
    boosters, ratios, trees = {}, {}, {}
    # Yerel lgb.train: sklearn sarmalayıcısının eval_set argümanı LightGBM 4.7'de kullanımdan kalkıyor.
    for t in TARGETS:
        dtr = lgb.Dataset(tr[FEATURES], tr[t])
        dva = lgb.Dataset(va[FEATURES], va[t], reference=dtr)
        m = lgb.train(LGB_PARAMS, dtr, num_boost_round=1000, valid_sets=[dva],
                      callbacks=[lgb.early_stopping(50, verbose=False)])
        trees[t] = int(m.best_iteration or 300)
        ratios[t] = m.predict(va[FEATURES], num_iteration=trees[t])
    corner_ratio = _dispersion(np.r_[va.hc, va.ac], np.r_[ratios["hc"], ratios["ac"]])
    total_ratio = _dispersion((va.hc + va.ac).to_numpy(), ratios["hc"] + ratios["ac"])
    for t in TARGETS:
        boosters[t] = lgb.train(LGB_PARAMS, lgb.Dataset(d[FEATURES], d[t]), num_boost_round=trees[t])
    return KornerKartModel(boosters, round(corner_ratio, 3), round(total_ratio, 3), until, {"trees": trees})


def team_state(d: pd.DataFrame) -> dict[str, Any]:
    """Canlı tahmin için her takımın ve ligin son üstel ortalamaları (``prepare`` çıktısından)."""
    teams: dict[str, dict[str, float]] = {}
    for row in d.itertuples(index=False):
        for team, cf, ca, yf, ya in ((row.HomeTeam, row.hc, row.ac, row.hk, row.ak),
                                     (row.AwayTeam, row.ac, row.hc, row.ak, row.hk)):
            s = teams.get(team)
            if s is None:
                teams[team] = {"cf_e": float(cf), "ca_e": float(ca), "yf_e": float(yf), "ya_e": float(ya), "n": 1}
                continue
            for k, v in (("cf_e", cf), ("ca_e", ca), ("yf_e", yf), ("ya_e", ya)):
                s[k] = (1 - TEAM_ALPHA) * s[k] + TEAM_ALPHA * float(v)
            s["n"] += 1
    leagues = {}
    for div, g in d.groupby("Division"):
        tc, ty = (g.hc + g.ac).to_numpy(float), (g.hk + g.ak).to_numpy(float)
        w = (1 - LEAGUE_ALPHA) ** np.arange(len(g))[::-1]
        wy = (1 - LEAGUE_CARD_ALPHA) ** np.arange(len(g))[::-1]
        leagues[div] = {"lg_c": float((w * tc).sum() / w.sum()), "lg_y": float((wy * ty).sum() / wy.sum())}
    return {"teams": teams, "leagues": leagues}


def live_row(state: Mapping[str, Any], home: str, away: str, division: str, x12: list[float],
             ou25: list[float] | None = None) -> pd.DataFrame:
    """Tek maç girdisi. ``x12`` keskin MS oranı, ``ou25`` [Üst, Alt]. Bilinmeyen takım LightGBM'de boş kalır."""
    p = _devig_power(np.array([x12], dtype=float))[0]
    po = _devig_power(np.array([ou25], dtype=float))[0][0] if ou25 else np.nan
    row: dict[str, float] = {"p_h": p[0], "p_d": p[1], "p_a": p[2], "p_o": po, "sup": float(np.log(p[0] / p[2]))}
    for side, team in (("h", home), ("a", away)):
        s = state["teams"].get(team) or {}
        for k in ("cf_e", "ca_e", "yf_e", "ya_e", "n"):
            row[f"{side}_{k}"] = s.get(k, np.nan if k != "n" else 0)
    lg = state["leagues"].get(division) or {}
    row["lg_c"], row["lg_y"] = lg.get("lg_c", np.nan), lg.get("lg_y", np.nan)
    return pd.DataFrame([row])[FEATURES]
