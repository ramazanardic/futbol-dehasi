"""Erken oran → kapanış oranı kaymasını tahmin eder ve erken giriş sinyali verir.

Hedef: keskin piyasanın (Pinnacle) marjsız olasılığının erken fiyattan kapanışa logit kayması. Girdi yalnız erken
anda bilinenler: erken keskin fiyat, yumuşak büro (Bet365) ve piyasa en yüksek oranının keskin fiyattan sapması,
marjlar, Elo farkı ve Elo'nun piyasadan sapması, form farkı, ay. Model LightGBM (her sonuç için ayrı regresyon);
Elo/form canlıda eksik olabileceği için eğitimde rastgele %20 satırda boş bırakılır.

Sinyal: tahmin edilen kayma eğitim döneminin üst çeyreğindeyse "erken al" (olasılık artacak, oran düşecek),
alt çeyreğindeyse "bekle" (oran uzayacak), arada "nötr". Ölçüm: ``reports/research/oran_kaymasi.md``.
"""

from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any, Mapping, Sequence

import numpy as np
import pandas as pd

from quantfoot.evaluation.zaman_kapisi import egitim_kesimi_dogrula

MODEL_DIR = Path(__file__).resolve().parents[3] / "data" / "calibration" / "oran_kaymasi"

MARKETS: dict[str, dict[str, Any]] = {
    "MS": {"labels": ("MS 1", "MS X", "MS 2"), "early": ["PSHome", "PSDraw", "PSAway"],
           "close": ["PSCHome", "PSCDraw", "PSCAway"], "soft": ["OddHome", "OddDraw", "OddAway"],
           "best": ["MaxHome", "MaxDraw", "MaxAway"]},
    "2,5": {"labels": ("2,5 Üst", "2,5 Alt"), "early": ["PSOver25", "PSUnder25"],
            "close": ["PSCOver25", "PSCUnder25"], "soft": ["Over25", "Under25"],
            "best": ["MaxOver25", "MaxUnder25"]},
}
LGB_PARAMS = dict(n_estimators=300, learning_rate=0.02, num_leaves=15, min_child_samples=500, reg_lambda=5.0,
                  subsample=0.8, subsample_freq=1, colsample_bytree=0.8, verbose=-1, random_state=7)
MISSING_SHARE = 0.20


def _devig_power(odds: np.ndarray) -> np.ndarray:
    inv = 1.0 / np.asarray(odds, dtype=float)
    out = np.full_like(inv, np.nan)
    ok = np.all(np.isfinite(inv), axis=1) & np.all(inv > 0, axis=1) & np.all(inv < 1, axis=1)
    if not ok.any():
        return out
    v = inv[ok]
    lo, hi = np.full(len(v), 0.5), np.full(len(v), 3.0)
    for _ in range(60):
        k = 0.5 * (lo + hi)
        s = (v ** k[:, None]).sum(1)
        lo = np.where(s > 1, k, lo)
        hi = np.where(s > 1, hi, k)
    p = v ** (0.5 * (lo + hi))[:, None]
    out[ok] = p / p.sum(1, keepdims=True)
    return out


def _logit(p: np.ndarray) -> np.ndarray:
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return np.log(p / (1 - p))


def build_features(early: np.ndarray, soft: np.ndarray, best: np.ndarray | None, elo_diff: np.ndarray | None = None,
                   form_diff: np.ndarray | None = None, month: np.ndarray | None = None) -> pd.DataFrame:
    """Erken anda bilinen girdiler. ``early``/``soft``/``best``: (n, k) ondalık oranlar.

    ``best`` piyasanın en yüksek oranıdır (tüm bürolar); bilinmiyorsa ``None`` verilir ve sapması boş kalır.
    """
    early, soft = (np.asarray(a, dtype=float) for a in (early, soft))
    n, k = early.shape
    pe = _devig_power(early)
    ps = _devig_power(soft)
    if best is None:
        pb = np.full((n, k), np.nan)
    else:
        pb = 1.0 / np.asarray(best, dtype=float)
        pb = pb / pb.sum(1, keepdims=True)
    f: dict[str, np.ndarray] = {}
    for j in range(k):
        f[f"lo_{j}"] = _logit(pe[:, j])
        f[f"gap_soft_{j}"] = _logit(ps[:, j]) - _logit(pe[:, j])
        f[f"gap_best_{j}"] = _logit(pb[:, j]) - _logit(pe[:, j])
    f["ovr_early"] = (1.0 / early).sum(1) - 1
    f["ovr_soft"] = (1.0 / soft).sum(1) - 1
    elo = np.full(n, np.nan) if elo_diff is None else np.asarray(elo_diff, dtype=float)
    f["elo"] = elo
    f["elo_gap"] = np.full(n, np.nan)
    if k == 3:
        home_strength = pe[:, 0] + 0.5 * pe[:, 1]
        f["elo_gap"] = 1.0 / (1.0 + 10 ** (-(elo + 60.0) / 400.0)) - home_strength
    f["form"] = np.full(n, np.nan) if form_diff is None else np.asarray(form_diff, dtype=float)
    f["month"] = np.full(n, np.nan) if month is None else np.asarray(month, dtype=float)
    return pd.DataFrame(f)


def frame_features(df: pd.DataFrame, market: str) -> pd.DataFrame:
    spec = MARKETS[market]
    return build_features(df[spec["early"]].to_numpy(float), df[spec["soft"]].to_numpy(float),
                          df[spec["best"]].to_numpy(float), (df.HomeElo - df.AwayElo).to_numpy(float),
                          (df.Form5Home - df.Form5Away).to_numpy(float), df.MatchDate.dt.month.to_numpy(float))


def frame_target(df: pd.DataFrame, market: str) -> np.ndarray:
    spec = MARKETS[market]
    return _logit(_devig_power(df[spec["close"]].to_numpy(float))) - _logit(_devig_power(df[spec["early"]].to_numpy(float)))


def usable(df: pd.DataFrame, market: str) -> pd.DataFrame:
    spec = MARKETS[market]
    return df.dropna(subset=spec["early"] + spec["close"] + spec["soft"] + spec["best"])


@dataclass
class DriftModel:
    market: str
    boosters: list[Any]
    cut_low: list[float]
    cut_high: list[float]
    trained_until: str

    def predict(self, X: pd.DataFrame) -> np.ndarray:
        return np.column_stack([b.predict(X) for b in self.boosters])

    def signals(self, X: pd.DataFrame) -> list[dict[str, Any]]:
        pred = self.predict(X)
        labels = MARKETS[self.market]["labels"]
        out = []
        for row in pred:
            item = {}
            for j, lab in enumerate(labels):
                v = float(row[j])
                action = "erken al" if v >= self.cut_high[j] else "bekle" if v <= self.cut_low[j] else "nötr"
                item[lab] = {"kayma_logit": round(v, 4), "sinyal": action}
            out.append(item)
        return out

    def save(self, directory: Path = MODEL_DIR) -> None:
        directory.mkdir(parents=True, exist_ok=True)
        tag = "ms" if self.market == "MS" else "ou25"
        for j, b in enumerate(self.boosters):
            (directory / f"{tag}_{j}.txt").write_text(b.booster_.model_to_string(), encoding="utf-8", newline="\n")
        meta = {"market": self.market, "cut_low": self.cut_low, "cut_high": self.cut_high,
                "trained_until": self.trained_until, "n_outcomes": len(self.boosters)}
        (directory / f"{tag}_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")


class _LoadedBooster:
    def __init__(self, booster):
        self.booster_ = booster

    def predict(self, X):
        return self.booster_.predict(X)


def load(market: str = "MS", directory: Path = MODEL_DIR) -> DriftModel:
    import lightgbm as lgb

    tag = "ms" if market == "MS" else "ou25"
    meta = json.loads((directory / f"{tag}_meta.json").read_text(encoding="utf-8"))
    boosters = [_LoadedBooster(lgb.Booster(model_str=(directory / f"{tag}_{j}.txt").read_text(encoding="utf-8").replace("\r", "")))
                for j in range(meta["n_outcomes"])]
    return DriftModel(market, boosters, meta["cut_low"], meta["cut_high"], meta["trained_until"])


def train(df: pd.DataFrame, market: str, until: str, seed: int = 7) -> DriftModel:
    """``until`` tarihinden ÖNCEKİ maçlarla eğitir (sızıntısız)."""
    import lightgbm as lgb

    d = usable(df[df.MatchDate < until], market)
    egitim_kesimi_dogrula(d["MatchDate"], until, etiket=f"oran kayması {market} eğitimi")
    X = frame_features(d, market)
    y = frame_target(d, market)
    rng = np.random.default_rng(seed)
    mask = rng.random(len(X)) < MISSING_SHARE
    X.loc[mask, ["elo", "elo_gap", "form"]] = np.nan
    # Canlıda piyasa en yüksek oranı çoğu zaman bilinmez: model o girdisiz satırları da görerek eğitilir.
    best_cols = [c for c in X.columns if c.startswith("gap_best_")]
    X.loc[rng.random(len(X)) < MISSING_SHARE, best_cols] = np.nan
    ok = np.all(np.isfinite(y), axis=1)
    boosters, lo, hi = [], [], []
    for j in range(y.shape[1]):
        m = lgb.LGBMRegressor(**LGB_PARAMS).fit(X[ok], y[ok, j])
        p = m.predict(X[ok])
        boosters.append(m)
        lo.append(float(np.quantile(p, 0.25)))
        hi.append(float(np.quantile(p, 0.75)))
    return DriftModel(market, boosters, lo, hi, until)


def live_features(sharp_early: Sequence[float], books: Mapping[str, Sequence[float]], elo_diff: float | None = None,
                  form_diff: float | None = None, month: int | None = None,
                  best: Sequence[float] | None = None) -> pd.DataFrame:
    """Canlı tek maç: ``books`` örn. references.json ``books_x12`` (Bet365 = ``B365``).

    ``best``: piyasanın tüm bürolardaki en yüksek oranı (eğitimdeki ``Max*`` ile aynı anlam). Birkaç büronun
    en yükseği onun yerine geçmez; verilmezse bu girdi boş kalır (model eğitimde bunu da gördü).
    """
    early = np.array([sharp_early], dtype=float)
    soft = np.array([books.get("B365") or books.get("Avg") or sharp_early], dtype=float)
    best_arr = None if best is None else np.array([best], dtype=float)
    return build_features(early, soft, best_arr, None if elo_diff is None else np.array([elo_diff]),
                          None if form_diff is None else np.array([form_diff]),
                          None if month is None else np.array([month]))
