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
VENUE_ALPHA = 0.10
LEAGUE_ALPHA = 0.005
LEAGUE_CARD_ALPHA = 0.02  # kart eğilimi sezonlar arasında hızlı değişiyor (hakem talimatları)
LEAGUE_FOUL_ALPHA = 0.02
MIN_VENUE_MATCHES = 3
MIN_LEAGUE_MATCHES = 50
MIN_LEAGUE_FOUL_MATCHES = 30
TARGETS = ("hc", "ac", "hk", "ak")
OPTIONAL_STAT_COLS = ("HomeShots", "AwayShots", "HomeTarget", "AwayTarget", "HomeFouls", "AwayFouls")
FEATURES = [
    "p_h", "p_d", "p_a", "p_o", "sup", "abs_sup", "closeness",
    "h_cf_e", "h_ca_e", "a_cf_e", "a_ca_e",
    "h_yf_e", "h_ya_e", "a_yf_e", "a_ya_e",
    "h_venue_cf", "a_venue_cf", "h_venue_yf", "a_venue_yf",
    "h_sf_e", "h_st_e", "h_fl_e", "a_sf_e", "a_st_e", "a_fl_e",
    "h_n", "a_n", "lg_c", "lg_y", "lg_fl",
]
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
    out["abs_sup"] = np.abs(out["sup"])
    out["closeness"] = 1.0 - np.maximum(out["p_h"], out["p_a"])
    return out


def _opt_col(df: pd.DataFrame, col: str) -> pd.Series:
    if col in df:
        return pd.to_numeric(df[col], errors="coerce")
    return pd.Series(np.nan, index=df.index, dtype=float)


def history_features(df: pd.DataFrame) -> pd.DataFrame:
    """Her maç için takımın ve ligin YALNIZ önceki maçlarından üstel ortalamalar (df tarih sıralı olmalı)."""
    d = df.reset_index(drop=True)
    idx = np.arange(len(d))
    hk = d.HomeYellow + d.HomeRed.fillna(0)
    ak = d.AwayYellow + d.AwayRed.fillna(0)
    hs, as_ = _opt_col(d, "HomeShots"), _opt_col(d, "AwayShots")
    hst, ast = _opt_col(d, "HomeTarget"), _opt_col(d, "AwayTarget")
    hfl, afl = _opt_col(d, "HomeFouls"), _opt_col(d, "AwayFouls")
    long = pd.concat([
        pd.DataFrame({"i": idx, "team": d.HomeTeam, "cf": d.HomeCorners, "ca": d.AwayCorners, "yf": hk, "ya": ak,
                      "sf": hs, "st": hst, "fl": hfl, "home": 1}),
        pd.DataFrame({"i": idx, "team": d.AwayTeam, "cf": d.AwayCorners, "ca": d.HomeCorners, "yf": ak, "ya": hk,
                      "sf": as_, "st": ast, "fl": afl, "home": 0}),
    ]).sort_values(["i", "home"], ascending=[True, False], kind="stable")
    g = long.groupby("team", sort=False)
    for c in ("cf", "ca", "yf", "ya", "sf", "st", "fl"):
        long[c + "_e"] = g[c].transform(lambda s: s.shift().ewm(alpha=TEAM_ALPHA, min_periods=1, ignore_na=True).mean())
    long["n"] = g.cumcount()
    out = pd.DataFrame(index=d.index)
    for side, flag in (("h", 1), ("a", 0)):
        part = long[long.home == flag].set_index("i")
        for c in ("cf_e", "ca_e", "yf_e", "ya_e", "sf_e", "st_e", "fl_e", "n"):
            out[f"{side}_{c}"] = part[c].reindex(idx).to_numpy()
    out["h_venue_cf"] = d.HomeCorners.groupby(d.HomeTeam, sort=False).transform(
        lambda s: s.shift().ewm(alpha=VENUE_ALPHA, min_periods=MIN_VENUE_MATCHES, ignore_na=True).mean()).to_numpy()
    out["h_venue_yf"] = hk.groupby(d.HomeTeam, sort=False).transform(
        lambda s: s.shift().ewm(alpha=VENUE_ALPHA, min_periods=MIN_VENUE_MATCHES, ignore_na=True).mean()).to_numpy()
    out["a_venue_cf"] = d.AwayCorners.groupby(d.AwayTeam, sort=False).transform(
        lambda s: s.shift().ewm(alpha=VENUE_ALPHA, min_periods=MIN_VENUE_MATCHES, ignore_na=True).mean()).to_numpy()
    out["a_venue_yf"] = ak.groupby(d.AwayTeam, sort=False).transform(
        lambda s: s.shift().ewm(alpha=VENUE_ALPHA, min_periods=MIN_VENUE_MATCHES, ignore_na=True).mean()).to_numpy()
    for name, src, alpha, mp in (
        ("lg_c", d.HomeCorners + d.AwayCorners, LEAGUE_ALPHA, MIN_LEAGUE_MATCHES),
        ("lg_y", hk + ak, LEAGUE_CARD_ALPHA, MIN_LEAGUE_MATCHES),
        ("lg_fl", hfl + afl, LEAGUE_FOUL_ALPHA, MIN_LEAGUE_FOUL_MATCHES),
    ):
        out[name] = src.groupby(d.Division).transform(
            lambda s, a=alpha, m=mp: s.shift().ewm(alpha=a, min_periods=m, ignore_na=True).mean()).to_numpy()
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


# Toplam korner sınıfı (i + j) için tek-sıcak eşleme: (K*K, 2K-1).
_TOPLAM = (K[:, None] + K[None, :]).ravel()[:, None] == np.arange(2 * len(K) - 1)[None, :]
ORTAK_TUR, ORTAK_TOL = 200, 1e-6


def ortak_korner(ph: np.ndarray, pa: np.ndarray, pt: np.ndarray) -> np.ndarray:
    """Ev/deplasman korner dağılımlarını ve toplam dağılımını birlikte taşıyan ortak tablo (n, K, K).

    Bağımsız çarpımdan başlar; satır, sütun ve toplam (i + j) marjinallerine dönüşümlü ölçekler (IPF).
    Toplam yayılımı takım yayılımından dar olduğu için tablo iki takımın kornerlerini ters bağlar
    (artık korelasyonu 2023-26 testinde −0,18); 1/X/2 bu tablodan gelince toplam ve takım çizgileriyle tutarlı olur."""
    n, k = len(ph), len(K)
    hedef = np.zeros((n, 2 * k - 1))
    hedef[:, :pt.shape[1]] = pt[:, :2 * k - 1]
    # kesilmiş (0-30) dağılımların kütlesiyle aynı ölçek: satır, sütun ve toplam hedefleri çelişmesin
    hedef *= (ph.sum(1) * pa.sum(1) / hedef.sum(1))[:, None]
    m = ph[:, :, None] * pa[:, None, :]
    for _ in range(ORTAK_TUR):
        tot = m.reshape(n, -1) @ _TOPLAM
        m = m * np.where(tot > 0, hedef / np.maximum(tot, 1e-300), 0.0)[:, (K[:, None] + K[None, :])]
        m *= (ph / np.maximum(m.sum(2), 1e-300))[:, :, None]
        m *= (pa / np.maximum(m.sum(1), 1e-300))[:, None, :]
        if np.abs(m.reshape(n, -1) @ _TOPLAM - hedef).max() < ORTAK_TOL:
            break
    return m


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
    features: list[str] = field(default_factory=lambda: list(FEATURES))

    def expected(self, X: pd.DataFrame) -> dict[str, np.ndarray]:
        return {t: np.asarray(self.boosters[t].predict(X[self.features])) for t in TARGETS}

    def line_probs(self, X: pd.DataFrame, kart_carpani: Any = 1.0) -> pd.DataFrame:
        """``kart_carpani``: maç başına kart beklentisi çarpanı (hakem; ``markets.hakem_kart``), varsayılan 1."""
        mu = self.expected(X)
        c = np.broadcast_to(np.asarray(kart_carpani, float), mu["hk"].shape)
        if not (np.isfinite(c).all() and (c > 0).all()):
            raise ValueError("kart çarpanı pozitif ve sonlu olmalı")
        mu["hk"], mu["ak"] = mu["hk"] * c, mu["ak"] * c
        ph, pa = _nb_pmf(mu["hc"], self.corner_ratio), _nb_pmf(mu["ac"], self.corner_ratio)
        # toplam korner: ortalama korunur, yayılım ayrı (iki takımın kornerleri birbirine ters bağlı)
        tot = _nb_pmf(mu["hc"] + mu["ac"], self.total_corner_ratio)
        kh, ka = poisson.pmf(K[None, :], mu["hk"][:, None]), poisson.pmf(K[None, :], mu["ak"][:, None])
        kt = _convolve(kh, ka)
        out = {"Beklenen korner": mu["hc"] + mu["ac"], "Beklenen kart": mu["hk"] + mu["ak"],
               # pazar kitabı tüm korner/kart ailesini aynı beklenti ve yayılımla kursun diye (denetim K5)
               "Beklenen ev korner": mu["hc"], "Beklenen dep korner": mu["ac"],
               "Beklenen ev kart": mu["hk"], "Beklenen dep kart": mu["ak"],
               "Beklenen korner yayılımı": np.full_like(mu["hc"], self.total_corner_ratio, dtype=float),
               "Beklenen takım korner yayılımı": np.full_like(mu["hc"], self.corner_ratio, dtype=float)}
        for line in (7.5, 8.5, 9.5, 10.5, 11.5, 12.5):
            out[f"Korner {line} Üst"] = tot[:, int(line) + 1:].sum(1)
        for line in (3.5, 4.5, 5.5):
            out[f"Ev Korner {line} Üst"] = ph[:, int(line) + 1:].sum(1)
            out[f"Dep Korner {line} Üst"] = pa[:, int(line) + 1:].sum(1)
        # 1/X/2 ortak tablodan: bağımsız çarpım 2023-26 testinde Korner 2'yi 1 puan düşük veriyordu (denetim O31).
        ortak = ortak_korner(ph, pa, tot)
        out["Korner 1"] = (ortak * (K[:, None] > K[None, :])).sum((1, 2))
        out["Korner 2"] = (ortak * (K[:, None] < K[None, :])).sum((1, 2))
        korner_x = (ortak * (K[:, None] == K[None, :])).sum((1, 2))
        for line in (2.5, 3.5, 4.5, 5.5, 6.5):
            out[f"Kart {line} Üst"] = kt[:, int(line) + 1:].sum(1)
        for line in (0.5, 1.5, 2.5):
            out[f"Ev Kart {line} Üst"] = kh[:, int(line) + 1:].sum(1)
            out[f"Dep Kart {line} Üst"] = ka[:, int(line) + 1:].sum(1)
        # Alt ve eşitlik aynı dağılımdan: ayrı modelden gelirse Alt+Üst 1 etmez, ikisi birden "değerli" görünür.
        for k in [k for k in out if k.endswith(" Üst")]:
            out[k.removesuffix("Üst") + "Alt"] = 1.0 - out[k]
        out["Korner X"] = korner_x
        return pd.DataFrame(out, index=X.index)

    def save(self, directory: Path = MODEL_DIR) -> None:
        directory.mkdir(parents=True, exist_ok=True)
        for t, b in self.boosters.items():
            booster = getattr(b, "booster_", b)
            (directory / f"{t}.txt").write_text(booster.model_to_string(), encoding="utf-8", newline="\n")
        meta = {"corner_ratio": self.corner_ratio, "total_corner_ratio": self.total_corner_ratio,
                **self.extra, "trained_until": self.trained_until, "features": self.features}
        (directory / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")


def load(directory: Path = MODEL_DIR) -> KornerKartModel:
    import lightgbm as lgb

    meta = json.loads((directory / "meta.json").read_text(encoding="utf-8"))
    boosters = {t: lgb.Booster(model_str=(directory / f"{t}.txt").read_text(encoding="utf-8").replace("\r", ""))
                for t in TARGETS}
    return KornerKartModel(
        boosters, meta["corner_ratio"], meta["total_corner_ratio"], meta["trained_until"],
        features=list(meta.get("features") or FEATURES),
    )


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


def _ewm_push(acc: dict[str, list[float]], key: str, val: Any, alpha: float) -> None:
    try:
        v = float(val)
    except (TypeError, ValueError):
        return
    if not np.isfinite(v):
        return
    num, den = acc.get(key, [0.0, 0.0])
    num = (1.0 - alpha) * num + v
    den = (1.0 - alpha) * den + 1.0
    acc[key] = [num, den]


def team_state(d: pd.DataFrame) -> dict[str, Any]:
    """Canlı tahmin için her takımın ve ligin son üstel ortalamaları (``prepare`` çıktısından)."""
    acc: dict[str, dict[str, list[float]]] = {}
    counts: dict[str, dict[str, int]] = {}
    has_hs, has_as = "HomeShots" in d, "AwayShots" in d
    has_ht, has_at = "HomeTarget" in d, "AwayTarget" in d
    has_hf, has_af = "HomeFouls" in d, "AwayFouls" in d
    for idx, row in enumerate(d.itertuples(index=False)):
        hs = d.HomeShots.iat[idx] if has_hs else np.nan
        as_ = d.AwayShots.iat[idx] if has_as else np.nan
        hst = d.HomeTarget.iat[idx] if has_ht else np.nan
        ast = d.AwayTarget.iat[idx] if has_at else np.nan
        hfl = d.HomeFouls.iat[idx] if has_hf else np.nan
        afl = d.AwayFouls.iat[idx] if has_af else np.nan
        for is_home, team, cf, ca, yf, ya, sf, st, fl in (
            (True, row.HomeTeam, row.hc, row.ac, row.hk, row.ak, hs, hst, hfl),
            (False, row.AwayTeam, row.ac, row.hc, row.ak, row.hk, as_, ast, afl),
        ):
            t_acc = acc.setdefault(team, {})
            t_cnt = counts.setdefault(team, {"n": 0, "hn": 0, "an": 0})
            for k, v in (("cf_e", cf), ("ca_e", ca), ("yf_e", yf), ("ya_e", ya), ("sf_e", sf), ("st_e", st), ("fl_e", fl)):
                _ewm_push(t_acc, k, v, TEAM_ALPHA)
            t_cnt["n"] += 1
            if is_home:
                _ewm_push(t_acc, "home_cf", cf, VENUE_ALPHA)
                _ewm_push(t_acc, "home_yf", yf, VENUE_ALPHA)
                t_cnt["hn"] += 1
            else:
                _ewm_push(t_acc, "away_cf", cf, VENUE_ALPHA)
                _ewm_push(t_acc, "away_yf", yf, VENUE_ALPHA)
                t_cnt["an"] += 1
    teams: dict[str, dict[str, float]] = {}
    for team, t_acc in acc.items():
        t_cnt = counts[team]
        st_dict: dict[str, float] = {k: (t_acc[k][0] / t_acc[k][1] if k in t_acc else np.nan)
                                     for k in ("cf_e", "ca_e", "yf_e", "ya_e", "sf_e", "st_e", "fl_e")}
        st_dict["n"] = t_cnt["n"]
        st_dict["home_cf"] = (t_acc["home_cf"][0] / t_acc["home_cf"][1]) if t_cnt["hn"] >= MIN_VENUE_MATCHES and "home_cf" in t_acc else np.nan
        st_dict["home_yf"] = (t_acc["home_yf"][0] / t_acc["home_yf"][1]) if t_cnt["hn"] >= MIN_VENUE_MATCHES and "home_yf" in t_acc else np.nan
        st_dict["away_cf"] = (t_acc["away_cf"][0] / t_acc["away_cf"][1]) if t_cnt["an"] >= MIN_VENUE_MATCHES and "away_cf" in t_acc else np.nan
        st_dict["away_yf"] = (t_acc["away_yf"][0] / t_acc["away_yf"][1]) if t_cnt["an"] >= MIN_VENUE_MATCHES and "away_yf" in t_acc else np.nan
        teams[team] = st_dict
    leagues = {}
    for div, g in d.groupby("Division"):
        def latest(values, alpha):
            series = pd.to_numeric(values, errors="coerce")
            return float(series.ewm(alpha=alpha, min_periods=MIN_LEAGUE_MATCHES, ignore_na=True).mean().iloc[-1])
        lg_fl = np.nan
        if "HomeFouls" in g and "AwayFouls" in g:
            fl_vals = (pd.to_numeric(g["HomeFouls"], errors="coerce") + pd.to_numeric(g["AwayFouls"], errors="coerce")).dropna().to_numpy(float)
            if len(fl_vals) >= MIN_LEAGUE_FOUL_MATCHES:
                wf = (1 - LEAGUE_FOUL_ALPHA) ** np.arange(len(fl_vals))[::-1]
                lg_fl = float((wf * fl_vals).sum() / wf.sum())
        leagues[div] = {"lg_c": latest(g.hc + g.ac, LEAGUE_ALPHA),
                        "lg_y": latest(g.hk + g.ak, LEAGUE_CARD_ALPHA), "lg_fl": lg_fl}
    return {"teams": teams, "leagues": leagues}


def live_row(state: Mapping[str, Any], home: str, away: str, division: str, x12: list[float],
             ou25: list[float] | None = None) -> pd.DataFrame:
    """Tek maç girdisi. ``x12`` keskin MS oranı, ``ou25`` [Üst, Alt]. Bilinmeyen takım LightGBM'de boş kalır."""
    p = _devig_power(np.array([x12], dtype=float))[0]
    po = _devig_power(np.array([ou25], dtype=float))[0][0] if ou25 else np.nan
    sup = float(np.log(p[0] / p[2]))
    row: dict[str, float] = {
        "p_h": p[0], "p_d": p[1], "p_a": p[2], "p_o": po,
        "sup": sup, "abs_sup": abs(sup), "closeness": float(1.0 - max(p[0], p[2])),
    }
    for side, team in (("h", home), ("a", away)):
        s = state["teams"].get(team) or {}
        for k in ("cf_e", "ca_e", "yf_e", "ya_e", "sf_e", "st_e", "fl_e", "n"):
            row[f"{side}_{k}"] = s.get(k, np.nan if k != "n" else 0)
        if side == "h":
            row["h_venue_cf"] = s.get("home_cf", np.nan)
            row["h_venue_yf"] = s.get("home_yf", np.nan)
        else:
            row["a_venue_cf"] = s.get("away_cf", np.nan)
            row["a_venue_yf"] = s.get("away_yf", np.nan)
    lg = state["leagues"].get(division) or {}
    row["lg_c"] = lg.get("lg_c", np.nan)
    row["lg_y"] = lg.get("lg_y", np.nan)
    row["lg_fl"] = lg.get("lg_fl", np.nan)
    return pd.DataFrame([row])[FEATURES]
