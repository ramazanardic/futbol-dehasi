"""Value bet identification across sharp-reference and multi-market fundamental modes."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.special import softmax

from quantfoot.markets.devig import DevigMethod, book_problem, devig
from quantfoot.markets.pricing import expected_ah_ev, price_all_markets
from quantfoot.markets.tail_goals import matrix_over_split
from quantfoot.strategy.kelly import baker_mchale_kelly_fraction, kelly_fraction
from quantfoot.strategy.bahis_miktari import SECIM_TAVAN


@dataclass(frozen=True)
class BetOpportunity:
    """Structured recommendation for a positive expected-value betting opportunity."""

    market: str
    selection: str
    model_prob: float
    fair_odds: float
    offered_odds: float
    expected_value: float
    kelly_stake: float


def bayesian_log_odds_blend(
    p_market: np.ndarray,
    p_fundamental: np.ndarray,
    fundamental_weight: float = 0.0,
) -> np.ndarray:
    """Combine market prior and fundamental model in log-odds space."""
    w = float(np.clip(fundamental_weight, 0.0, 1.0))
    log_m = np.log(np.clip(p_market, 1e-7, 1.0))
    log_f = np.log(np.clip(p_fundamental, 1e-7, 1.0))
    return softmax((1.0 - w) * log_m + w * log_f, axis=-1)


def evaluate_1x2_value(
    fair_probs: np.ndarray | list[float],
    offered_odds: np.ndarray | list[float],
    min_ev: float = 0.015,
    min_odds: float = 1.0,
    max_odds: float = 3.50,
    kelly_mult: float = 0.25,
    max_stake: float = SECIM_TAVAN,
) -> BetOpportunity | None:
    """Pick the single highest-+EV 1X2 side passing odds bounds (avoiding longshot bias)."""
    probs = np.asarray(fair_probs, dtype=float)
    odds = np.asarray(offered_odds, dtype=float)
    labels = ("Home (1)", "Draw (X)", "Away (2)")

    best: BetOpportunity | None = None
    for idx in range(3):
        o = float(odds[idx])
        p = float(probs[idx])
        if o < min_odds or o > max_odds or o <= 1.0:
            continue
        ev = p * o - 1.0
        if ev < min_ev:
            continue
        stake = kelly_fraction(p, o, multiplier=kelly_mult, max_stake=max_stake)
        if best is None or ev > best.expected_value:
            best = BetOpportunity(
                market="1X2",
                selection=labels[idx],
                model_prob=p,
                fair_odds=1.0 / max(p, 1e-9),
                offered_odds=o,
                expected_value=float(ev),
                kelly_stake=stake,
            )
    return best


def _append_binary_opportunities(
    opps: list[BetOpportunity],
    market: str,
    sides: tuple[tuple[str, float, float], ...],
    min_ev: float,
    min_odds: float,
    max_odds: float,
    kelly_mult: float,
    max_stake: float,
    prob_std: float = 0.0,
    settled: float = 1.0,
) -> None:
    """Append qualifying +EV binary market legs using shared EV & Kelly sizing.

    ``p_val`` is the push-excluded win probability; ``settled`` is the share of the stake that is not refunded, so
    EV per unit stake is ``settled * (p * o - 1)``. Kelly on the push-excluded probability is already exact.
    """
    for sel, p_val, o_val in sides:
        o = float(o_val)
        p = float(p_val)
        if not (min_odds <= o <= max_odds) or o <= 1.0:
            continue
        ev = settled * (p * o - 1.0)
        if ev < min_ev:
            continue
        stake = (
            baker_mchale_kelly_fraction(p, o, prob_std=prob_std, multiplier=kelly_mult, max_stake=max_stake)
            if prob_std > 0.0
            else kelly_fraction(p, o, multiplier=kelly_mult, max_stake=max_stake)
        )
        opps.append(
            BetOpportunity(
                market=market,
                selection=sel,
                model_prob=p,
                fair_odds=1.0 / max(p, 1e-9),
                offered_odds=o,
                expected_value=float(ev),
                kelly_stake=stake,
            )
        )


def evaluate_multimarket_value(
    score_matrix: np.ndarray,
    offered_1x2: list[float] | None = None,
    sharp_1x2: list[float] | None = None,
    offered_ou25: list[float] | None = None,
    offered_ah: tuple[float, float, float] | None = None,
    offered_btts: list[float] | None = None,
    offered_alt_ou: list[tuple[float, list[float]]] | None = None,
    devig_method: DevigMethod = "power",
    min_ev: float = 0.02,
    min_odds: float = 1.0,
    max_odds: float = 3.50,
    kelly_mult: float = 0.25,
    max_stake: float = SECIM_TAVAN,
    fundamental_1x2_override: np.ndarray | None = None,
) -> list[BetOpportunity]:
    """Scan 1X2, O/U 2.5, Alt O/U, BTTS, and Asian Handicap for +EV opportunities."""
    priced = price_all_markets(score_matrix)
    opps: list[BetOpportunity] = []

    if offered_1x2 is not None and len(offered_1x2) == 3:
        # Y9: eksik ya da toplamı bozuk keskin bülten referans olmaz; model referansına düşülür.
        if sharp_1x2 is not None and book_problem(sharp_1x2, n_outcomes=3) is None:
            p_ref = devig(sharp_1x2, method=devig_method).probabilities
        elif fundamental_1x2_override is not None:
            p_ref = np.asarray(fundamental_1x2_override, dtype=float)
        else:
            p1 = priced["1x2"]
            p_ref = np.array([p1["H"], p1["D"], p1["A"]], dtype=float)
        opp_1x2 = evaluate_1x2_value(
            p_ref,
            offered_1x2,
            min_ev=min_ev,
            min_odds=min_odds,
            max_odds=max_odds,
            kelly_mult=kelly_mult,
            max_stake=max_stake,
        )
        if opp_1x2 is not None:
            opps.append(opp_1x2)

    if offered_ou25 is not None and len(offered_ou25) == 2:
        _append_binary_opportunities(
            opps,
            market="O/U 2.5",
            sides=(
                ("Over 2.5", float(priced["over_under"]["over_2.5"]), float(offered_ou25[0])),
                ("Under 2.5", float(priced["over_under"]["under_2.5"]), float(offered_ou25[1])),
            ),
            min_ev=min_ev,
            min_odds=min_odds,
            max_odds=max_odds,
            kelly_mult=kelly_mult,
            max_stake=max_stake,
        )

    if offered_alt_ou is not None:
        for line, pair in offered_alt_ou:
            if len(pair) != 2:
                continue
            p_over, settled = matrix_over_split(score_matrix, float(line))
            _append_binary_opportunities(
                opps,
                market=f"O/U {float(line):.1f}",
                sides=(
                    (f"Over {float(line):.1f}", p_over, float(pair[0])),
                    (f"Under {float(line):.1f}", 1.0 - p_over, float(pair[1])),
                ),
                min_ev=min_ev,
                min_odds=min_odds,
                max_odds=max_odds,
                kelly_mult=kelly_mult,
                max_stake=max_stake,
                settled=settled,
            )

    if offered_btts is not None and len(offered_btts) == 2:
        btts_p = priced["btts"]
        _append_binary_opportunities(
            opps,
            market="BTTS",
            sides=(
                ("BTTS Yes", float(btts_p["yes"]), float(offered_btts[0])),
                ("BTTS No", float(btts_p["no"]), float(offered_btts[1])),
            ),
            min_ev=min_ev,
            min_odds=min_odds,
            max_odds=max_odds,
            kelly_mult=kelly_mult,
            max_stake=max_stake,
        )

    if offered_ah is not None and len(offered_ah) == 3:
        line, o_home, o_away = float(offered_ah[0]), float(offered_ah[1]), float(offered_ah[2])
        for is_home, label, o_val in (
            (True, f"Home AH ({line:+.2f})", o_home),
            (False, f"Away AH ({-line:+.2f})", o_away),
        ):
            if min_odds <= o_val <= max_odds:
                ev = expected_ah_ev(score_matrix, line, o_val, is_home=is_home)
                if ev >= min_ev:
                    p_eff = (ev + 1.0) / o_val
                    opps.append(
                        BetOpportunity(
                            market="Asian Handicap",
                            selection=label,
                            model_prob=float(p_eff),
                            fair_odds=float(1.0 / max(p_eff, 1e-9)),
                            offered_odds=o_val,
                            expected_value=float(ev),
                            kelly_stake=ah_kelly_fraction(
                                score_matrix,
                                line,
                                o_val,
                                is_home=is_home,
                                multiplier=kelly_mult,
                                max_stake=max_stake,
                            ),
                        )
                    )

    opps.sort(key=lambda x: x.expected_value, reverse=True)
    return opps


def ah_kelly_fraction(
    score_matrix: np.ndarray,
    line: float,
    decimal_odds: float,
    *,
    is_home: bool = True,
    multiplier: float = 0.25,
    max_stake: float = SECIM_TAVAN,
) -> float:
    """Exact multi-outcome fractional Kelly stake for Asian Handicap (accounts for push and quarter-line half outcomes)."""
    import math

    if decimal_odds <= 1.0 or not math.isfinite(decimal_odds) or multiplier <= 0.0 or max_stake <= 0.0:
        return 0.0
    m = score_matrix.shape[0]
    if abs(line * 4 - round(line * 4)) > 1e-6:
        ev = expected_ah_ev(score_matrix, line, decimal_odds, is_home=is_home)
        return kelly_fraction((ev + 1.0) / decimal_odds, decimal_odds, multiplier=multiplier, max_stake=max_stake)

    # Quarter-lines split stake 50/50 across (line - 0.25) and (line + 0.25)
    frac = abs(line) % 0.5
    sub_lines = (line - 0.25, line + 0.25) if abs(frac - 0.25) < 1e-6 else (line,)
    w_sub = 1.0 / len(sub_lines)
    net_win = decimal_odds - 1.0

    returns_probs: dict[float, float] = {}
    for h in range(m):
        for a in range(m):
            p = float(score_matrix[h, a])
            if p <= 0.0:
                continue
            gd = (h - a) if is_home else (a - h)
            r = 0.0
            for sl in sub_lines:
                eff = gd + (sl if is_home else -sl)
                if eff > 1e-9:
                    r += w_sub * net_win
                elif eff < -1e-9:
                    r -= w_sub
            r_key = round(r, 8)
            returns_probs[r_key] = returns_probs.get(r_key, 0.0) + p

    ev = sum(r * p for r, p in returns_probs.items())
    if ev <= 0.0:
        return 0.0

    # Strictly concave 1D log-growth E[log(1 + f*R)] over f in [0, f_max)
    min_r = min(returns_probs)
    f_hi = 0.99 / abs(min_r) if min_r < 0.0 else 1.0
    f_hi = min(f_hi, 0.99)
    f_lo = 0.0
    phi = (math.sqrt(5.0) - 1.0) / 2.0

    def _growth(f: float) -> float:
        return sum(p * math.log1p(f * r) for r, p in returns_probs.items())

    for _ in range(60):
        c = f_hi - phi * (f_hi - f_lo)
        d = f_lo + phi * (f_hi - f_lo)
        if _growth(c) < _growth(d):
            f_lo = c
        else:
            f_hi = d
    full_f = 0.5 * (f_lo + f_hi)
    return float(min(multiplier * max(0.0, full_f), max_stake))


def evaluate_halves_btts_value(
    mu_home: float,
    mu_away: float,
    league_slug: str | None = None,
    offered_1h_btts: list[float] | None = None,
    offered_2h_btts: list[float] | None = None,
    offered_both_halves: list[float] | None = None,
    min_ev: float = 0.02,
    min_odds: float = 1.0,
    max_odds: float = 15.0,
    kelly_mult: float = 0.25,
    max_stake: float = SECIM_TAVAN,
    prob_std: float = 0.015,
) -> list[BetOpportunity]:
    """Identify +EV opportunities across 1H BTTS, 2H BTTS, and Both-Halves BTTS."""
    # Yarı KG olasılıkları omni pazar motorunun ortak dağılımından, o da Yarı Motoru'nun koşullu tablosundan
    # gelir; önceden ayrı bir Gamma-Poisson modeli (halves_btts) iki yarı KG'yi omni'den farklı veriyordu.
    from quantfoot.markets.omni_markets import compute_omni_markets

    kg = compute_omni_markets(mu_home, mu_away, league=league_slug).btts
    opps: list[BetOpportunity] = []
    specs = (
        ("1H BTTS", "1H BTTS Yes", "1H BTTS No", kg["1. Yarı KG Var"], offered_1h_btts),
        ("2H BTTS", "2H BTTS Yes", "2H BTTS No", kg["2. Yarı KG Var"], offered_2h_btts),
        ("Both-Halves BTTS", "Both Halves Yes", "Both Halves No", kg["1Y ve 2Y KG Var"], offered_both_halves),
    )
    for mkt, y_lbl, n_lbl, p_yes, pair in specs:
        if pair is not None and len(pair) == 2:
            _append_binary_opportunities(
                opps,
                market=mkt,
                sides=((y_lbl, p_yes, float(pair[0])), (n_lbl, 1.0 - p_yes, float(pair[1]))),
                min_ev=min_ev,
                min_odds=min_odds,
                max_odds=max_odds,
                kelly_mult=kelly_mult,
                max_stake=max_stake,
                prob_std=prob_std,
            )
    opps.sort(key=lambda x: x.expected_value, reverse=True)
    return opps
