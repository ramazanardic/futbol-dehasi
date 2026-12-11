"""Canlı (in-play) gol modeli: kalan süredeki gol yoğunluğu → maç sonu pazarlarının adil olasılığı.

Model (her parametre açıkça varsayımdır, ileri-yürüyen testle doğrulanmadı):
* Maç öncesi gol beklentileri (λ_ev, λ_dep) maç öncesi fiyattan (1X2 + 2,5 Alt/Üst) Poisson ile uydurulur.
* Gol yoğunluğu maç boyunca artar (Dixon & Robinson 1998): r(t) ∝ 1 + k·t/90, k = 0.4. Kalan pay
  F(t) = ∫_t^T r / ∫_0^T r, T = 90 + uzatma (varsayılan 4 dk).
* Kırmızı kart: eksik takımın yoğunluğu × 0.72, rakibin × 1.34 (kart başına) — varsayım.
* Skor durumu: geride olan takım × 1.10, önde olan × 0.95 (son 30 dk'da) — varsayım.
* Baskı (xG vekili): isabetli şut × 0.30 + isabetsiz şut × 0.04 (+ korner × 0.02). Gözlenen vekilin, maç
  öncesi beklentinin geçen süreye düşen payına oranı, beklenen değere eşit ağırlıklı bir önselle büzülür
  ve [0.75, 1.35] aralığına kırpılır.
Canlı keskin referans varsa (API-Football canlı oranları) kalan yoğunluklar doğrudan ona uydurulur.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import math

import numpy as np
from scipy.optimize import minimize
from scipy.stats import poisson

INTENSITY_SLOPE = 0.4
RED_SELF, RED_OPP = 0.72, 1.34
TRAIL_BOOST, LEAD_DAMP = 1.10, 0.95
TRAIL_BOOST_2, LEAD_DAMP_2 = 1.18, 0.90  # Maia et al. (2023): 2+ goal deficit urgency
HAWKES_ALPHA_SCORER = 0.14               # Ayana et al. (2025): short-term post-goal burst
HAWKES_ALPHA_CONCEDER = 0.08
HAWKES_HALF_LIFE_MIN = 7.0
DEFAULT_INPLAY_RHO = -0.08
MAX_GOALS = 12


@dataclass
class LiveState:
    minute: float
    home_goals: int = 0
    away_goals: int = 0
    home_red: int = 0
    away_red: int = 0
    stoppage: float = 4.0
    stats: dict[str, dict[str, float]] = field(default_factory=dict)  # {"home": {"sot":..,"shots":..,"corners":..}, "away": ...}
    last_goal_minute: float | None = None
    last_goal_side: str | None = None  # "home" | "away"
    finished: bool = False


def hawkes_goal_boost(
    minute: float,
    last_goal_minute: float | None,
    last_goal_side: str | None,
    *,
    half_life: float = HAWKES_HALF_LIFE_MIN,
) -> tuple[float, float]:
    """Exponentially-decaying Hawkes self-excitation multiplier after a recent goal (Ayana et al. 2025)."""
    if last_goal_minute is None or last_goal_side not in ("home", "away"):
        return 1.0, 1.0
    dt = float(minute) - float(last_goal_minute)
    if dt < 0.0 or dt > 25.0:
        return 1.0, 1.0
    decay = math.exp(-math.log(2.0) * dt / max(half_life, 1.0))
    if last_goal_side == "home":
        return 1.0 + HAWKES_ALPHA_SCORER * decay, 1.0 + HAWKES_ALPHA_CONCEDER * decay
    return 1.0 + HAWKES_ALPHA_CONCEDER * decay, 1.0 + HAWKES_ALPHA_SCORER * decay


def next_goal_probabilities(lh_rem: float, la_rem: float, rho: float = DEFAULT_INPLAY_RHO) -> dict[str, float]:
    """Allocate first-goal mass by goal counts, assuming exchangeable goal order in the remaining period."""
    G = _grid(lh_rem, la_rem, rho=rho)
    h = np.arange(G.shape[0])[:, None]
    a = np.arange(G.shape[1])[None, :]
    total = h + a
    denominator = np.maximum(total, 1)
    return {
        "Sıradaki Gol Ev": float((G * h / denominator).sum()),
        "Sıradaki Gol Dep": float((G * a / denominator).sum()),
        "Sıradaki Gol Yok": float(G[0, 0]),
    }


def live_minutes_left(minute: float, stoppage: float) -> float:
    """Announced added time is a minimum. Allow one estimated minute while play continues."""
    return max(1.0, 90.0 + max(0.0, stoppage) - minute)


def remaining_share(minute: float, stoppage: float = 4.0, k: float = INTENSITY_SLOPE) -> float:
    t = max(minute, 0.0)
    T = t + live_minutes_left(t, stoppage)

    def cum(x: float) -> float:
        return x + k * x * x / 180.0

    return max(0.0, (cum(T) - cum(t)) / cum(T))


def _grid(lh: float, la: float, rho: float = DEFAULT_INPLAY_RHO) -> np.ndarray:
    lh_safe = max(float(lh), 0.0)
    la_safe = max(float(la), 0.0)
    g = np.arange(MAX_GOALS + 1)
    G = np.outer(poisson.pmf(g, lh_safe), poisson.pmf(g, la_safe))
    # Dixon-Coles low-score correlation scaled smoothly by remaining goal mass
    if rho != 0.0 and (lh_safe + la_safe) > 0.05:
        rho_eff = float(rho) * min(1.0, (lh_safe + la_safe) / 2.5)
        tau00 = max(0.05, 1.0 - lh_safe * la_safe * rho_eff)
        tau10 = max(0.05, 1.0 + la_safe * rho_eff)
        tau01 = max(0.05, 1.0 + lh_safe * rho_eff)
        tau11 = max(0.05, 1.0 - rho_eff)
        G[0, 0] *= tau00
        G[1, 0] *= tau10
        G[0, 1] *= tau01
        G[1, 1] *= tau11
    tot = float(G.sum())
    return G / tot if tot > 0.0 else G


def final_probabilities(lh_rem: float, la_rem: float, hg: int = 0, ag: int = 0,
                        lines: tuple[float, ...] = (0.5, 1.5, 2.5, 3.5, 4.5, 5.5)) -> dict[str, float]:
    """Kalan gol yoğunluklarından maç SONU pazarları (mevcut skor dahil)."""
    G = _grid(lh_rem, la_rem)
    g = np.arange(MAX_GOALS + 1)
    H = hg + g[:, None]
    A = ag + g[None, :]
    tot = H + A
    p1 = float(G[H > A].sum())
    px = float(G[H == A].sum())
    p2 = float(G[H < A].sum())
    out = {
        "MS 1": p1,
        "MS X": px,
        "MS 2": p2,
        "ÇŞ 1X": p1 + px,
        "ÇŞ 12": p1 + p2,
        "ÇŞ X2": px + p2,
        "KG Var": float(G[(H > 0) & (A > 0)].sum()),
    }
    out["KG Yok"] = 1.0 - out["KG Var"]
    for ln in lines:
        o = float(G[tot > ln].sum())
        out[f"{ln} Üst"], out[f"{ln} Alt"] = o, 1.0 - o
    return out


def live_market_name(name: str) -> str:
    """Use the scanner's legacy MS X label at the numerical-model boundary."""
    key = " ".join(name.split()).replace(",", ".")
    return {
        "MS 0": "MS X", "MS 0 (beraberlik)": "MS X", "0": "MS X",
        "X": "MS X", "1": "MS 1", "2": "MS 2",
    }.get(key, key)


def fit_lambdas(targets: dict[str, float], hg: int = 0, ag: int = 0, x0: tuple[float, float] = (1.4, 1.1)) -> tuple[float, float]:
    """Hedef olasılıklara (ör. {"MS 1":..,"MS X":..,"2.5 Üst":..}) en yakın (λ_ev, λ_dep)."""
    supported = final_probabilities(0.0, 0.0, hg, ag)
    canonical: dict[str, float] = {}
    for key, prob in targets.items():
        label = live_market_name(key)
        if label not in supported or prob is None:
            continue
        if isinstance(prob, (bool, np.bool_)) or not math.isfinite(prob) or not 0.0 <= prob <= 1.0:
            raise ValueError(f"geçersiz hedef olasılık: {key}")
        if label in canonical and not math.isclose(canonical[label], prob, rel_tol=0.0, abs_tol=1e-12):
            raise ValueError(f"çelişen hedef olasılıklar: {label}")
        canonical[label] = prob
    if not canonical:
        raise ValueError("desteklenen hedef olasılık yok")

    def loss(x: np.ndarray) -> float:
        xc = np.clip(x, -6.0, 2.5)
        lh, la = np.exp(xc)
        p = final_probabilities(lh, la, hg, ag)
        return sum((p[k] - value) ** 2 for k, value in canonical.items())

    res = minimize(loss, np.log(np.maximum(x0, 0.05)), method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-9, "maxiter": 400})
    lh, la = np.exp(np.clip(res.x, -6.0, 2.5))
    return float(lh), float(la)


def xg_proxy(st: dict[str, float] | None) -> float | None:
    if not st:
        return None
    if st.get("xg") is not None:   # gerçek canlı xG (FotMob) varsa onu kullan
        return float(st["xg"])
    sot, shots = st.get("sot"), st.get("shots")
    if sot is None and shots is None:
        return None
    sot = float(sot or 0.0)
    off = max(0.0, float(shots or 0.0) - sot)
    return 0.30 * sot + 0.04 * off + 0.02 * float(st.get("corners") or 0.0)


def pressure_multiplier(observed: float | None, expected_so_far: float) -> float:
    if observed is None or expected_so_far <= 0:
        return 1.0
    m = (observed + expected_so_far) / (2.0 * expected_so_far)  # eşit ağırlıklı önsel
    return float(min(1.35, max(0.75, m)))


def remaining_lambdas(lh: float, la: float, s: LiveState) -> tuple[float, float, list[str]]:
    """Maç öncesi λ'lardan kalan süre yoğunlukları + uygulanan ayarların açıklaması."""
    share = 0.0 if s.finished else remaining_share(s.minute, s.stoppage)
    rh, ra = lh * share, la * share
    notes = [f"kalan pay {share:.2f}"]
    dr = s.home_red - s.away_red
    if dr:
        fh = (RED_SELF if dr > 0 else RED_OPP) ** abs(dr)
        fa = (RED_OPP if dr > 0 else RED_SELF) ** abs(dr)
        rh, ra = rh * fh, ra * fa
        notes.append(f"kırmızı kart farkı {dr:+d}")
    goal_diff = s.home_goals - s.away_goals
    if abs(goal_diff) >= 2 and s.minute >= 55:
        if goal_diff < 0:
            rh, ra = rh * TRAIL_BOOST_2, ra * LEAD_DAMP_2
        else:
            rh, ra = rh * LEAD_DAMP_2, ra * TRAIL_BOOST_2
        notes.append(f"2+ fark skor durumu ({goal_diff:+d})")
    elif abs(goal_diff) == 1 and s.minute >= 60:
        if goal_diff < 0:
            rh, ra = rh * TRAIL_BOOST, ra * LEAD_DAMP
        else:
            rh, ra = rh * LEAD_DAMP, ra * TRAIL_BOOST
        notes.append("skor durumu")
    hk_h, hk_a = hawkes_goal_boost(s.minute, s.last_goal_minute, s.last_goal_side)
    if hk_h > 1.0 + 1e-6 or hk_a > 1.0 + 1e-6:
        rh, ra = rh * hk_h, ra * hk_a
        notes.append(f"Hawkes gol ivmesi (ev ×{hk_h:.2f}, dep ×{hk_a:.2f})")
    played = 1.0 - share
    for side, lam in (("home", lh), ("away", la)):
        m = pressure_multiplier(xg_proxy(s.stats.get(side)), lam * played)
        if abs(m - 1.0) > 1e-9:
            if side == "home":
                rh *= m
            else:
                ra *= m
            notes.append(f"baskı {'ev' if side == 'home' else 'dep'} ×{m:.2f}")
    return rh, ra, notes


def devig_power(odds: list[float]) -> list[float] | None:
    if any(isinstance(o, (bool, np.bool_)) for o in odds):
        return None
    try:
        prices = np.asarray(odds, dtype=float)
    except (TypeError, ValueError):
        return None
    if prices.ndim != 1 or not prices.size or not (np.isfinite(prices) & (prices > 1.0)).all():
        return None
    from quantfoot.markets.devig import devig

    return list(float(x) for x in devig(prices, method="power").probabilities)


def kelly_stake(prob: float, odds: float, bankroll: float, multiplier: float = 0.25, cap_frac: float = 0.2,
                step: float = 5.0, min_stake: float = 5.0) -> float:
    if bankroll <= 0 or odds <= 1.0:
        return 0.0
    f = (prob * odds - 1.0) / (odds - 1.0)
    if f <= 0:
        return 0.0
    amt = min(multiplier * f, cap_frac) * bankroll
    amt = math.floor(amt / step) * step
    return float(amt) if amt >= min_stake else 0.0
