"""Yarı Motoru: İY/MS, iki yarıda KG, 5.5 / 6.5 Üst, İY skoru ve 2. yarı skoru tek ortak dağılımdan.

Neden bu yapı (reports/research/yari_motoru.md):

* **Maç skoru Kapanış Motoru'ndan.** Pinnacle 1X2 ve 2.5 Alt/Üst fiyatına oturtulmuş skor tablosu
  (`kapanis_motoru.score_grid_from_market`) maç sonucunun ücretsiz en iyi olasılığıdır. Bu tablo 2-2'yi az, 0-0 ile
  3-1/4-1'i ve 5.5 Üst'ü fazla gösteriyor (2020+ maçlarda 5.5 Üst %6.1 tahmin, %5.5 gerçek). Geçmiş sezonlardan
  öğrenilen skor hücresi çarpanları uygulanır, sonra tablo yine Pinnacle 1X2, 2.5 Üst ve kalibre KG'ye
  oturtulur; bu üç pazar Kapanış Motoru'yla birebir aynı kalır.
* **Maç sonu ve yarı pazarlarına ayrı skor çarpanı.** Aynı çarpanlar iki ayrı sözde-maç önceliyle öğrenilir:
  yarı pazarları (İY, 2Y, İY/MS ...) 100 ile, yalnız maç skoruna bağlı pazarlar (MS skoru, alt/üst, gol
  aralığı, kombine) 175 ile. Arşivde (2020+, 50 bin maç) 175 maç sonu pazarlarında daha iyi (MS skoru grubu
  log-loss -0,00012, MS + 4.5 grubu -0,00004), ama aynı tablo yarılara verilince 2Y alt/üst ve 2Y skoru
  kötüleşiyor; ayrı çarpanla iki taraf da en iyi hâlinde kalır. 150'de toplam kazanç şans payını aşmıyor,
  300 MS skorunda daha iyi ama MS 2 + 2.5 Alt kötüleşiyor (scripts/karne_kiyas.py).
* **Yarılar veriden.** Maç skoru (H, A) bilindiğinde İY skorunun dağılımı P(İY=(h1,a1) | MS=(H,A)) doğrudan
  ~190 bin İY'li maçtan sayılır ve binom bölüşüme (iki yarı bağımsız Poisson) doğru büzülür. Bu tablo
  "geride kapatan 2. yarıda daha çok atar" gibi durum etkilerini (Dixon & Robinson 1998; Heuer & Rubner 2012)
  ayrı bir model kurmadan kendiliğinden taşır.
* **Dönem ve lig.** İY gol payı son sezonlarda arttı (2018: %43.1, 2022+: ~%44.8) ve geri dönüşler (1/2, 2/1)
  eski veride az. Tablo son 3 sezonun payına ve lig payına üstel eğilimle (binom payını değiştiren tam dönüşüm)
  taşınır; İY/MS hücreleri son 3 sezonun gerçek frekansına, maç skoru korunarak çarpanla oturtulur.

Bu pazarlarda bayi marjı yüksek ve isabet oranı düşük; çıktılar olasılıktır, garanti değildir.
"""

from __future__ import annotations

from dataclasses import dataclass
import json
import math
from pathlib import Path
from typing import Any, Mapping, Sequence

import numpy as np

from quantfoot.markets.selection_policy import HALF_MIN_EDGE
from quantfoot.models.kapanis_motoru import devig_power_batch, score_grid_from_market

ROOT = Path(__file__).resolve().parents[3]
PARAMS_PATH = ROOT / "data" / "calibration" / "yari_motoru.json"

N = 11  # maç skoru tablosu 0..10 (Kapanış Motoru ile aynı)
TABLE_GOALS = 8  # koşullu tablo veriden H, A < 8 için; üstü binom
CELL_MAX = 4  # skor hücresi çarpanı: ev, dep <= 4 tek tek, kalanı tek grup
DEFAULT_SHARE = 0.445
YARI_MIN_EDGE = HALF_MIN_EDGE  # Backward-compatible alias; selection policy is shared.

HTFT_LABELS = ("1/1", "1/0", "1/2", "0/1", "0/0", "0/2", "2/1", "2/0", "2/2")  # Nesine gösterimi: 0 = beraberlik
HALF_SCORE_MAX = 3  # İY ve 2Y skoru çıktısı 0..3, kalanı "Diğer"

_H, _A = np.indices((N, N))
_TOT = _H + _A
_PART = (_H > _A, _H == _A, _H < _A)
_O25 = _TOT >= 3
_BTTS = (_H > 0) & (_A > 0)
_CELL_GROUP = np.where((_H <= CELL_MAX) & (_A <= CELL_MAX), _H * (CELL_MAX + 1) + _A, (CELL_MAX + 1) ** 2)
N_CELL_GROUPS = (CELL_MAX + 1) ** 2 + 1

# 4 boyutlu indisler: MS ev, MS dep, İY ev, İY dep
_FH, _FA, _H1, _A1 = np.indices((N, N, N, N))
_H2, _A2 = _FH - _H1, _FA - _A1
_VALID = (_H2 >= 0) & (_A2 >= 0)
_HTFT = (1 - np.sign(_H1 - _A1)) * 3 + (1 - np.sign(_FH - _FA))  # HTFT_LABELS sırası


# ----------------------------------------------------------------------------------------------
# Yardımcılar
# ----------------------------------------------------------------------------------------------
def _mass(m: np.ndarray, mask: np.ndarray) -> np.ndarray:
    return (m * mask).sum(axis=(-2, -1))


def binomial_table(share_home: float, share_away: float | None = None) -> np.ndarray:
    """(N, N, N, N): iki yarı bağımsız Poisson iken P(İY=(h1,a1) | MS=(H,A)) = Binom(H, p_e)·Binom(A, p_d)."""
    sa = share_home if share_away is None else share_away

    def binom(p: float) -> np.ndarray:
        out = np.zeros((N, N))
        for total in range(N):
            k = np.arange(total + 1)
            logc = np.array([math.lgamma(total + 1) - math.lgamma(x + 1) - math.lgamma(total - x + 1) for x in k])
            out[total, : total + 1] = np.exp(logc + k * math.log(p) + (total - k) * math.log1p(-p))
        return out

    bh, ba = binom(share_home), binom(sa)
    return bh[:, None, :, None] * ba[None, :, None, :]


def _normalise_table(t: np.ndarray) -> np.ndarray:
    t = t * _VALID
    return t / np.clip(t.sum(axis=(-2, -1), keepdims=True), 1e-300, None)


def tilt_share(table: np.ndarray, base_share: float, new_share: float) -> np.ndarray:
    """İY gol payını ``base_share``'dan ``new_share``'a taşır (binom tabloda bire bir pay değişimi; veride kalan
    durum etkilerini korur)."""
    if not (0.0 < base_share < 1.0 and 0.0 < new_share < 1.0):
        raise ValueError("First-half shares must lie strictly between 0 and 1.")
    r, q = new_share / base_share, (1.0 - new_share) / (1.0 - base_share)
    w = r ** (_H1 + _A1).astype(float) * q ** np.clip(_FH + _FA - _H1 - _A1, 0, None).astype(float)
    return _normalise_table(table * w)


def apply_htft_factors(table: np.ndarray, factors: Sequence[float]) -> np.ndarray:
    """İY/MS hücre çarpanları; her maç skoru içinde yeniden normalize edilir, yani maç skoru dağılımı değişmez."""
    f = np.asarray(factors, dtype=float)
    if f.shape != (9,) or not np.isfinite(f).all() or (f <= 0).any():
        raise ValueError("HT/FT factors must be nine positive numbers.")
    return _normalise_table(table * f[_HTFT])


def empirical_table(counts: np.ndarray, prior: np.ndarray, kappa: float) -> np.ndarray:
    """Sayımlar (H, A, h1, a1; H, A < TABLE_GOALS) + kappa sözde-maçla binom öncele büzülmüş koşullu tablo."""
    c = np.asarray(counts, dtype=float)
    k = c.shape[0]
    t = prior.copy()
    t[:k, :k, :k, :k] = (c + kappa * prior[:k, :k, :k, :k]) / (c.sum(axis=(2, 3), keepdims=True) + kappa)
    return _normalise_table(t)


def rake_grid(m: np.ndarray, p1x2: np.ndarray, p_over25: np.ndarray, p_btts: np.ndarray, iterations: int = 40) -> np.ndarray:
    """Tabloyu 1X2, 2.5 Üst ve KG hedeflerine en küçük (KL) değişiklikle oturtur. Satır: maç."""
    for _ in range(iterations):
        f = [p1x2[:, i] / np.maximum(_mass(m, _PART[i]), 1e-15) for i in range(3)]
        m = m * sum(_PART[i] * f[i][:, None, None] for i in range(3))
        for mask, tgt in ((_O25, p_over25), (_BTTS, p_btts)):
            cur = _mass(m, mask)
            up = tgt / np.maximum(cur, 1e-15)
            down = (1.0 - tgt) / np.maximum(1.0 - cur, 1e-15)
            m = m * (mask * up[:, None, None] + (~mask) * down[:, None, None])
    return m / m.sum(axis=(1, 2), keepdims=True)


def apply_score_factors(grids: np.ndarray, factors: Sequence[float] | None) -> np.ndarray:
    """Skor hücresi çarpanları, ardından 1X2 / 2.5 Üst / KG eski değerlerine geri oturtma."""
    g = np.asarray(grids, dtype=float)
    single = g.ndim == 2
    if single:
        g = g[None]
    if factors is None:
        return g[0] if single else g
    f = np.asarray(factors, dtype=float)
    if f.shape != (N_CELL_GROUPS,) or not np.isfinite(f).all() or (f <= 0).any():
        raise ValueError("Score factors have the wrong shape or are not positive.")
    p1x2 = np.stack([_mass(g, k) for k in _PART], axis=1)
    out = g * f[_CELL_GROUP]
    out /= out.sum(axis=(1, 2), keepdims=True)
    out = rake_grid(out, p1x2, _mass(g, _O25), _mass(g, _BTTS))
    return out[0] if single else out


def fit_score_factors(grids: np.ndarray, home_goals: np.ndarray, away_goals: np.ndarray, *, prior: float = 100.0,
                      passes: int = 4) -> np.ndarray:
    """Geçmiş maçların tahmin tablosu ve gerçek skorundan hücre çarpanı (gözlenen + a) / (beklenen + a)."""
    hg = np.clip(np.asarray(home_goals, int), 0, N - 1)
    ag = np.clip(np.asarray(away_goals, int), 0, N - 1)
    obs = np.bincount(_CELL_GROUP[hg, ag], minlength=N_CELL_GROUPS).astype(float)
    f = np.ones(N_CELL_GROUPS)
    for _ in range(passes):
        m = apply_score_factors(grids, f)
        pred = np.bincount(np.broadcast_to(_CELL_GROUP, m.shape).ravel(), weights=m.ravel(), minlength=N_CELL_GROUPS)
        f = f * (obs + prior) / (pred + prior)
    return f


# ----------------------------------------------------------------------------------------------
# Parametreler
# ----------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class YariParams:
    counts: np.ndarray  # (8, 8, 8, 8) İY|MS sayımları
    table_share: float  # sayımların geldiği dönemin İY payı (binom önceli)
    kappa: float
    recent_share: float  # son sezonların İY payı
    league_shares: Mapping[str, float]
    htft_factors: np.ndarray  # (9,)
    score_factors: np.ndarray | None  # (N_CELL_GROUPS,) yarı pazarları için
    ms_score_factors: np.ndarray | None = None  # yalnız maç skoruna bağlı pazarlar için; yoksa score_factors

    @property
    def full_score_factors(self) -> np.ndarray | None:
        """Maç sonu pazarlarının skor çarpanı (ayrı öğrenilmemişse yarılarınkiyle aynı)."""
        return self.score_factors if self.ms_score_factors is None else self.ms_score_factors

    def table(self, division: str | None = None) -> np.ndarray:
        base = empirical_table(self.counts, binomial_table(self.table_share), self.kappa)
        base = apply_htft_factors(tilt_share(base, self.table_share, self.recent_share), self.htft_factors)
        share = self.league_shares.get(division or "", self.recent_share)
        return tilt_share(base, self.recent_share, share) if share != self.recent_share else base

    def to_json(self) -> dict[str, Any]:
        idx = np.argwhere(self.counts > 0)
        return {
            "kosullu_tablo": {
                "max_gol": int(self.counts.shape[0] - 1),
                "temel_pay": round(float(self.table_share), 5),
                "kappa": float(self.kappa),
                "sayimlar": [[*map(int, i), round(float(self.counts[tuple(i)]), 3)] for i in idx],
            },
            "iy_payi": {"son_sezonlar": round(float(self.recent_share), 5),
                        "lig": {k: round(float(v), 5) for k, v in sorted(self.league_shares.items())}},
            "iyms_carpani": [round(float(x), 5) for x in self.htft_factors],
            "skor_carpani": None if self.score_factors is None else [round(float(x), 5) for x in self.score_factors],
            "skor_carpani_ms": None if self.ms_score_factors is None
            else [round(float(x), 5) for x in self.ms_score_factors],
        }

    @classmethod
    def from_json(cls, d: Mapping[str, Any]) -> "YariParams":
        kt = d["kosullu_tablo"]
        k = int(kt["max_gol"]) + 1
        c = np.zeros((k, k, k, k))
        for h, a, x, y, v in kt["sayimlar"]:
            c[h, a, x, y] = v
        sf, sm = d.get("skor_carpani"), d.get("skor_carpani_ms")
        return cls(c, float(kt["temel_pay"]), float(kt["kappa"]), float(d["iy_payi"]["son_sezonlar"]),
                   dict(d["iy_payi"].get("lig", {})), np.asarray(d["iyms_carpani"], float),
                   None if sf is None else np.asarray(sf, float), None if sm is None else np.asarray(sm, float))


def _ht_share(hh: np.ndarray, ha: np.ndarray, fh: np.ndarray, fa: np.ndarray) -> float:
    goals = float(fh.sum() + fa.sum())
    return float(hh.sum() + ha.sum()) / goals if goals > 0 else DEFAULT_SHARE


def fit_htft_factors(table: np.ndarray, ft_home: np.ndarray, ft_away: np.ndarray, ht_home: np.ndarray,
                     ht_away: np.ndarray, *, prior: float = 50.0, passes: int = 6) -> np.ndarray:
    """Gerçek maç skorları verildiğinde İY/MS hücre frekansını tutturan çarpanlar (maç skoru korunur)."""
    fh, fa = np.clip(ft_home, 0, N - 1), np.clip(ft_away, 0, N - 1)
    obs = np.bincount(((1 - np.sign(ht_home - ht_away)) * 3 + (1 - np.sign(ft_home - ft_away))).astype(int),
                      minlength=9).astype(float)
    events = np.stack([(_HTFT == k) & _VALID for k in range(9)])
    f = np.ones(9)
    for _ in range(passes):
        cell = np.einsum("ehaxy,haxy->eha", events, apply_htft_factors(table, f))
        pred = cell[:, fh, fa].sum(axis=1)
        f = f * (obs + prior) / (pred + prior)
    return f


def _goal_array(x: Any) -> np.ndarray:
    """Gol sütununu tam sayı diziye çevirir; eksik, kesirli ya da negatif değer hata verir (O18)."""
    a = np.asarray(x, dtype=float)
    if not np.isfinite(a).all() or (a < 0).any() or (a != np.round(a)).any():
        raise ValueError("Goal counts must be finite non-negative integers.")
    return a.astype(int)


def fit_params(ft_home: np.ndarray, ft_away: np.ndarray, ht_home: np.ndarray, ht_away: np.ndarray,
               season: np.ndarray, division: np.ndarray, *, grids: np.ndarray | None = None,
               grid_ft_home: np.ndarray | None = None, grid_ft_away: np.ndarray | None = None,
               kappa: float = 20.0, recent_seasons: int = 3, league_prior_goals: float = 3200.0,
               htft_prior: float = 50.0, score_prior: float = 100.0, ms_score_prior: float = 175.0) -> YariParams:
    """Parametreleri yalnız verilen (geçmiş) maçlardan kurar. Satırlar İY skoru olan, İY <= MS maçlar olmalı.

    grids / grid_ft_*: aynı dönemde Pinnacle'dan kurulmuş Kapanış tabloları ve gerçek skorları (skor çarpanı için).
    """
    fh, fa, hh, ha = (_goal_array(x) for x in (ft_home, ft_away, ht_home, ht_away))
    if not (len(fh) == len(fa) == len(hh) == len(ha) == len(season) == len(division)):
        raise ValueError("All input arrays must have the same length.")
    try:
        # Denetim O18: sezon "2024" gibi metin de gelebilir; sayıya çevrilmezse anlamlı hata ver.
        season = np.asarray(season).astype(int)
    except (TypeError, ValueError) as exc:
        raise ValueError("Season must be an integer start year (e.g. 2024).") from exc
    division = np.asarray(division).astype(str)
    if ((hh > fh) | (ha > fa)).any():
        raise ValueError("Half-time goals cannot exceed full-time goals.")
    k = TABLE_GOALS
    sel = (fh < k) & (fa < k)
    counts = np.zeros((k,) * 4)
    np.add.at(counts, (fh[sel], fa[sel], hh[sel], ha[sel]), 1.0)
    table_share = _ht_share(hh, ha, fh, fa)
    rec = season > season.max() - recent_seasons
    recent_share = _ht_share(hh[rec], ha[rec], fh[rec], fa[rec])
    leagues: dict[str, float] = {}
    for lg in np.unique(division[rec]):
        s = rec & (division == lg)
        g = float(fh[s].sum() + fa[s].sum())
        leagues[str(lg)] = (float(hh[s].sum() + ha[s].sum()) + league_prior_goals * recent_share) / (g + league_prior_goals)
    base = tilt_share(empirical_table(counts, binomial_table(table_share), kappa), table_share, recent_share)
    htft = fit_htft_factors(base, fh[rec], fa[rec], hh[rec], ha[rec], prior=htft_prior)
    score = ms_score = None
    if grids is not None and grid_ft_home is not None and grid_ft_away is not None and len(grids):
        score = fit_score_factors(grids, grid_ft_home, grid_ft_away, prior=score_prior)
        ms_score = fit_score_factors(grids, grid_ft_home, grid_ft_away, prior=ms_score_prior)
    return YariParams(counts, table_share, kappa, recent_share, leagues, htft, score, ms_score)


def default_params() -> YariParams:
    """Veri dosyası yoksa: bağımsız yarılar (binom), çarpansız."""
    return YariParams(np.zeros((TABLE_GOALS,) * 4), DEFAULT_SHARE, 1.0, DEFAULT_SHARE, {}, np.ones(9), None)


def load_params(path: Path | None = None) -> YariParams:
    p = path or PARAMS_PATH
    if not p.exists():
        return default_params()
    return YariParams.from_json(json.loads(p.read_text(encoding="utf-8")))


# ----------------------------------------------------------------------------------------------
# Ortak dağılım ve pazarlar
# ----------------------------------------------------------------------------------------------
def joint(grid: np.ndarray, table: np.ndarray) -> np.ndarray:
    """P(MS=(H,A), İY=(h1,a1)) = P(MS) · P(İY | MS). grid (N, N) ya da (n, N, N)."""
    g = np.asarray(grid, dtype=float)
    return g[..., None, None] * table


_SCORES = [(x, y) for x in range(HALF_SCORE_MAX + 1) for y in range(HALF_SCORE_MAX + 1)]


def half_markets(j: np.ndarray) -> dict[str, float]:
    """Tek maçın ortak dağılımından (N, N, N, N) tüm yarı pazarları. Adlar Nesine'ye yakın."""
    j = np.asarray(j, dtype=float) * _VALID
    j = j / j.sum()
    out: dict[str, float] = {}
    htft = np.bincount(_HTFT.ravel(), weights=j.ravel(), minlength=9)
    for lab, v in zip(HTFT_LABELS, htft):
        out[f"İY/MS {lab}"] = float(v)
    both = float(j[(_H1 > 0) & (_A1 > 0) & (_H2 > 0) & (_A2 > 0)].sum())
    out["İki Yarıda KG Var"] = both
    out["İki Yarıda KG Yok"] = 1.0 - both
    over_both = float(j[(_H1 + _A1 > 1) & (_H2 + _A2 > 1)].sum())
    out["İki Yarıda 1.5 Üst"] = over_both
    out["İki Yarıda 1.5 Üst Değil"] = 1.0 - over_both
    ft = j.sum(axis=(2, 3))
    for line in (3.5, 4.5, 5.5, 6.5):
        over = float(ft[_TOT > line].sum())
        out[f"{line} Üst"] = over
        out[f"{line} Alt"] = 1.0 - over
    ht = j.sum(axis=(0, 1))  # (h1, a1)
    # Partition the same HT distribution; multiplying the two margins loses dependence.
    for side, mask in (("1", _H > _A), ("X", _H == _A), ("2", _H < _A)):
        out[f"İY {side} & İY 1.5 Üst"] = float(ht[mask & (_TOT >= 2)].sum())
    h2 = np.zeros((N, N))
    np.add.at(h2, (_H2[_VALID], _A2[_VALID]), j[_VALID])
    for name, m in (("İY", ht), ("2Y", h2)):
        for x, y in _SCORES:
            out[f"{name} Skor {x}-{y}"] = float(m[x, y])
        out[f"{name} Skor Diğer"] = float(1.0 - sum(m[x, y] for x, y in _SCORES))
        out[f"{name} 1"] = float(m[_H > _A].sum())
        out[f"{name} X"] = float(m[_H == _A].sum())
        out[f"{name} 2"] = float(m[_H < _A].sum())
        out[f"{name} ÇŞ 1X"] = out[f"{name} 1"] + out[f"{name} X"]
        out[f"{name} ÇŞ 12"] = out[f"{name} 1"] + out[f"{name} 2"]
        out[f"{name} ÇŞ X2"] = out[f"{name} X"] + out[f"{name} 2"]
        even = float(m[_TOT % 2 == 0].sum())
        out[f"{name} Çift"] = even
        out[f"{name} Tek"] = 1.0 - even
        for line in (0.5, 1.5):
            under = float(m[_TOT < line].sum())
            out[f"{name} {line} Alt"] = under
            out[f"{name} {line} Üst"] = 1.0 - under
        kg = float(m[(_H > 0) & (_A > 0)].sum())
        out[f"{name} KG Var"] = kg
        out[f"{name} KG Yok"] = 1.0 - kg
    return out


def score_grid(sharp_1x2_odds: Sequence[float], sharp_ou25_odds: Sequence[float] | None = None,
               params: YariParams | None = None, *, full_time: bool = False) -> np.ndarray:
    """Kapanış Motoru tablosu + skor hücresi düzeltmesi (1X2, 2.5 Üst, KG değişmez).

    ``full_time=False``: yarı pazarlarının tablosu; ``True``: maç sonu pazarlarının tablosu (ayrı çarpan).
    """
    from quantfoot.markets.selection_policy import valid_market_odds

    if not valid_market_odds(sharp_1x2_odds, 3):
        raise ValueError("1X2 price has invalid odds or margin")
    if sharp_ou25_odds is not None and not valid_market_odds(sharp_ou25_odds, 2):
        raise ValueError("2.5 price has invalid odds or margin")
    p = devig_power_batch(np.array([sharp_1x2_odds], dtype=float))
    if not np.isfinite(p).all():
        raise ValueError("A valid 1X2 price (three decimal odds above 1) is required.")
    over = np.array([np.nan])
    if sharp_ou25_odds is not None:
        over = devig_power_batch(np.array([sharp_ou25_odds], dtype=float))[:, 0]
    grid = score_grid_from_market(p, over)[0]
    prm = params if params is not None else load_params()
    return apply_score_factors(grid, prm.full_score_factors if full_time else prm.score_factors)


def predict_from_grid(grid: np.ndarray, *, division: str | None = None, params: YariParams | None = None,
                      apply_factors: bool = False) -> dict[str, float]:
    """Herhangi bir (N, N) maç sonu skor tablosundan (Kapanış veya İlk Motor) tüm yarı pazarlarının olasılıkları."""
    g = np.asarray(grid, dtype=float)
    if g.shape != (N, N) or not np.isfinite(g).all() or g.sum() <= 0:
        raise ValueError("Score grid must be a positive finite (N, N) matrix.")
    g = g / g.sum()
    prm = params if params is not None else load_params()
    if apply_factors:
        g = apply_score_factors(g, prm.score_factors)
    return half_markets(joint(g, prm.table(division)))


def fit_to_engine_grid(grid: Sequence[Sequence[float]] | np.ndarray) -> np.ndarray:
    """Herhangi boyuttaki maç sonu skor tablosunu motorun (N, N) tablosuna taşır.

    Küçük tablo sıfırla doldurulur; büyük tablonun 10 golü aşan kuyruğu (ihmal edilir, 1e-5 düzeyi) atılır ve
    tablo yeniden 1'e ölçeklenir. Böylece İlk Motor (11×11), omni (15×15) ve Kapanış (11×11) aynı girişi verir.
    """
    g = np.asarray(grid, dtype=float)
    if g.ndim != 2 or g.size == 0 or not np.isfinite(g).all() or (g < 0).any():
        raise ValueError("Score grid must be a finite, non-negative 2-D matrix.")
    out = np.zeros((N, N))
    r, c = min(N, g.shape[0]), min(N, g.shape[1])
    out[:r, :c] = g[:r, :c]
    total = out.sum()
    if total <= 0:
        raise ValueError("Score grid has no mass.")
    return out / total


# Lig adı → football-data kodu. Open-Matchday kodları (panel) ve sık kullanılan adlar; geri kalanı
# soccerdata / Nesine eşlemesinden. Bilinmeyen lig son sezonların genel İY payını alır.
_LEAGUE_ALIASES: dict[str, str] = {
    "TUR_1_super-lig": "T1", "ENG_1_premier-league": "E0", "ENG_2_championship": "E1",
    "ESP_1_la-liga": "SP1", "ITA_1_serie-a": "I1", "GER_1_bundesliga": "D1", "FRA_1_ligue-1": "F1",
    "NED_1_eredivisie": "N1", "POR_1_primeira-liga": "P1", "BEL_1_pro-league": "B1",
    "SCO_1_premiership": "SC0", "BRA_1_serie-a": "BRA",
    "Türkiye Süper Lig": "T1", "Premier League": "E0", "Championship": "E1", "La Liga": "SP1",
    "Serie A": "I1", "Bundesliga": "D1", "Ligue 1": "F1", "Eredivisie": "N1", "Primeira Liga": "P1",
    "Belçika Pro League": "B1", "İskoçya Premiership": "SC0", "Brezilya Serie A": "BRA",
    "bra.1": "BRA", "arg.1": "ARG", "usa.1": "USA", "mex.1": "MEX", "jpn.1": "JAP", "chn.1": "CHN",
    "aut.1": "AUT", "den.1": "DEN", "fin.1": "FIN", "irl.1": "IRL", "nor.1": "NOR", "pol.1": "POL",
    "rou.1": "ROM", "rus.1": "RUS", "sui.1": "SUI", "swe.1": "SWE",
}


def resolve_division(league: str | None, params: YariParams | None = None) -> str | None:
    """Herhangi bir lig gösterimini (E0, eng.1, Open-Matchday kodu, Nesine adı) Yarı Motoru lig koduna çevirir.

    Kod Yarı Motoru'nun lig payları arasında değilse ``None`` (genel pay). Eşleme tablosu yoksa ya da yüklenemezse
    de ``None``; bu yalnız lig İY payını etkiler, olasılıklar yine tutarlıdır.
    """
    if not league:
        return None
    known = (params if params is not None else load_params()).league_shares
    key = str(league).strip()
    candidates = [key, key.upper(), _LEAGUE_ALIASES.get(key), _LEAGUE_ALIASES.get(key.lower())]
    try:  # geç içe aktarma: veri katmanı pandas ister, motorun kendisi istemez
        from quantfoot.data.soccerdata_bridge import to_quantfoot_division

        candidates.append(to_quantfoot_division(key))
    except Exception:  # eşleme isteğe bağlı
        pass
    try:
        from quantfoot.data.engine_archive import primary_division

        candidates.append(primary_division(key))
    except Exception:
        pass
    for code in candidates:
        if code and code in known:
            return code
    return None


def half_joint(grid: Sequence[Sequence[float]] | np.ndarray, *, division: str | None = None,
               params: YariParams | None = None) -> np.ndarray:
    """Yarı gol ortak dağılımı J[h1, a1, h2, a2] (her eksen 0..N-1); maç sonu marjı ``grid``'in kendisi.

    omni pazar motoru ve iki yarı KG gibi her yarı pazarı bu tek dağılımdan okunur.
    """
    prm = params if params is not None else load_params()
    j = joint(fit_to_engine_grid(grid), prm.table(division)) * _VALID
    j = j / j.sum()
    out = np.zeros((N, N, N, N))
    v = _VALID
    np.add.at(out, (_H1[v], _A1[v], _H2[v], _A2[v]), j[v])
    return out


def site_half_markets(grid: Sequence[Sequence[float]] | np.ndarray, *, division: str | None = None,
                      params: YariParams | None = None) -> dict[str, Any]:
    """Panel / İlk Motor biçimi: ``first_half`` satırları ve ``ht_ft`` (X = beraberlik) Yarı Motoru'ndan."""
    halves = predict_from_grid(fit_to_engine_grid(grid), division=division, params=params)
    return {
        "first_half": {
            "1x2": {"home": halves["İY 1"], "draw": halves["İY X"], "away": halves["İY 2"]},
            "over_0_5": 1.0 - halves["İY Skor 0-0"],
            "over_1_5": halves["İY 1.5 Üst"],
        },
        "ht_ft": {lab.replace("0", "X"): halves[f"İY/MS {lab}"] for lab in HTFT_LABELS},
        "halves": halves,
    }


def predict_from_odds(sharp_1x2_odds: Sequence[float], sharp_ou25_odds: Sequence[float] | None = None, *,
                      division: str | None = None, params: YariParams | None = None) -> dict[str, float]:
    """Tek maç: keskin (Pinnacle) 1X2 ve varsa 2.5 Alt/Üst fiyatından tüm yarı pazarlarının adil olasılıkları.

    ``division``: football-data lig kodu (E0, T1 …); lig İY payını seçer, bilinmiyorsa son sezonların genel payı.
    """
    prm = params if params is not None else load_params()
    grid = score_grid(sharp_1x2_odds, sharp_ou25_odds, prm)
    return half_markets(joint(grid, prm.table(division)))


GROUPS: dict[str, tuple[str, ...]] = {
    "İY/MS": tuple(f"İY/MS {x}" for x in HTFT_LABELS),
    "İY Skor": tuple(f"İY Skor {x}-{y}" for x, y in _SCORES) + ("İY Skor Diğer",),
    "2Y Skor": tuple(f"2Y Skor {x}-{y}" for x, y in _SCORES) + ("2Y Skor Diğer",),
    "İki Yarıda KG": ("İki Yarıda KG Var", "İki Yarıda KG Yok"),
    "5.5 Gol": ("5.5 Üst", "5.5 Alt"),
    "6.5 Gol": ("6.5 Üst", "6.5 Alt"),
}


def summary(probs: Mapping[str, float], top: int = 3) -> dict[str, list[tuple[str, float, float]]]:
    """Her pazar grubunda en olası ``top`` seçim: (seçim, olasılık, adil oran)."""
    out: dict[str, list[tuple[str, float, float]]] = {}
    for group, names in GROUPS.items():
        ranked = sorted(((n, probs[n]) for n in names if n in probs and not n.endswith("Diğer")),
                        key=lambda x: x[1], reverse=True)[:top]
        out[group] = [(n, round(p, 4), round(1.0 / p, 2) if p > 0 else math.inf) for n, p in ranked]
    return out


def second_half_at_break(sharp_1x2_odds: Sequence[float], sharp_ou25_odds: Sequence[float],
                         halftime: tuple[int, int], *, division: str | None = None,
                         params: YariParams | None = None) -> dict[str, float]:
    """Devre arasında gözlenen skora koşullu 2Y olasılıkları. Maç önü kayıtlarına yazılmaz."""
    if len(halftime) != 2 or any(type(g) is not int or not 0 <= g < N for g in halftime):
        raise ValueError("Devre skoru model sınırları dışında.")
    if sharp_ou25_odds is None or len(sharp_ou25_odds) != 2 or not all(
            np.isfinite(v) and v > 1 for v in sharp_ou25_odds):
        raise ValueError("Geçerli maç önü 2.5 gol fiyatı gerekli.")
    prm = params if params is not None else load_params()
    x, y = halftime
    grid = score_grid(sharp_1x2_odds, sharp_ou25_odds, prm)
    weighted = grid * prm.table(division)[:, :, x, y]
    mass = weighted.sum()
    if not np.isfinite(mass) or mass <= 0:
        raise ValueError("Bu devre skoru için destek yok.")
    h, a = np.indices(grid.shape)
    diff = (h - x) - (a - y)
    return {label: float(weighted[mask].sum() / mass)
            for label, mask in zip(("2Y 1", "2Y X", "2Y 2"), (diff > 0, diff == 0, diff < 0))}
