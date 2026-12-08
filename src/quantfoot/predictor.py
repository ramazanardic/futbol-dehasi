"""Unified bookmaker-agnostic match forecasting pipeline (QuantFoot Pro Engine).

Combines:
1. Hybrid Goals + xG Time-Decayed Dixon-Coles expected goals & scoreline matrix
2. Confirmed Starting XI / Absence & Rest-Days Fatigue lambda adjustments
3. Optional ClubElo / rating 1X2 prior
4. Optional Sharp Global Market Power-Devig + Logarithmic Opinion Pool fusion
5. Out-of-sample Temperature Calibration
6. Shannon Entropy & Model-vs-Market Agreement predictability profile
"""

from __future__ import annotations

from dataclasses import dataclass, field
import math
from typing import Any, Sequence

from quantfoot.data.shot_xg_lineup import PlayerImpact, compute_lineup_adjustments, elo_to_1x2
from quantfoot.models.bivariate_poisson import bivariate_poisson_matrix
from quantfoot.models.pi_ratings import PiRatingsModel
from quantfoot.models.probability_fusion import (
    TemperatureCalibrator,
    devig_power,
    log_opinion_pool,
    predictability_profile,
)
from quantfoot.models.xg_dixon_coles import (
    HybridXGDixonColes,
    derive_markets_from_matrix,
    derive_match_markets,
    score_matrix,
)


@dataclass(frozen=True)
class MatchForecastInput:
    """All pre-match inputs for predicting a single football match."""

    home: str
    away: str
    league: str = ""
    home_xg: float | None = None
    away_xg: float | None = None
    rho: float = -0.10
    bivariate_lambda3: float = 0.10
    bivariate_weight: float = 0.35
    neutral: bool = False
    home_promoted: bool = False
    away_promoted: bool = False
    home_elo: float | None = None
    away_elo: float | None = None
    sharp_1x2_odds: tuple[float, float, float] | None = None
    sharp_ou25_odds: tuple[float, float] | None = None
    market_weight: float = 0.45
    elo_weight: float = 0.15
    home_absences: Sequence[PlayerImpact] = field(default_factory=tuple)
    away_absences: Sequence[PlayerImpact] = field(default_factory=tuple)
    home_rest_days: float | None = None
    away_rest_days: float | None = None
    home_european_midweek: bool = False
    away_european_midweek: bool = False
    temperature: float = 1.0


def _blend_matrices(mat_a: Sequence[Sequence[float]], mat_b: Sequence[Sequence[float]], w_b: float) -> list[list[float]]:
    wb = max(0.0, min(1.0, float(w_b)))
    wa = 1.0 - wb
    size = min(len(mat_a), len(mat_b))
    out: list[list[float]] = []
    tot = 0.0
    for h in range(size):
        row = [max(0.0, wa * mat_a[h][a] + wb * mat_b[h][a]) for a in range(size)]
        tot += sum(row)
        out.append(row)
    if tot <= 0.0:
        return [list(r) for r in mat_a]
    return [[v / tot for v in row] for row in out]


def _reconcile_lambdas_to_1x2(
    lam_h: float,
    lam_a: float,
    target_1x2: Sequence[float],
    *,
    rho: float,
    bivariate_lambda3: float = 0.10,
    bivariate_weight: float = 0.35,
) -> tuple[float, float]:
    """Shift (lam_h, lam_a) while preserving total goals so blended DC+BP 1X2 aligns with consensus."""
    total = max(0.3, lam_h + lam_a)
    target_margin = float(target_1x2[0]) - float(target_1x2[2])
    lo, hi = 0.05, 0.95
    for _ in range(26):
        mid = 0.5 * (lo + hi)
        ch, ca = total * mid, total * (1.0 - mid)
        m_dc = score_matrix(ch, ca, rho=rho, max_goals=8)
        if bivariate_weight > 0.0:
            m_bp = bivariate_poisson_matrix(ch, ca, lambda3=bivariate_lambda3, diag_inflation=0.02, max_goals=8)
            mat = _blend_matrices(m_dc, m_bp, bivariate_weight)
        else:
            mat = m_dc
        p_home = sum(mat[h][a] for h in range(len(mat)) for a in range(len(mat)) if h > a)
        p_away = sum(mat[h][a] for h in range(len(mat)) for a in range(len(mat)) if h < a)
        if (p_home - p_away) < target_margin:
            lo = mid
        else:
            hi = mid
    s = 0.5 * (lo + hi)
    return total * s, total * (1.0 - s)


def predict_match(
    inp: MatchForecastInput,
    *,
    dc_model: HybridXGDixonColes | None = None,
    pi_model: PiRatingsModel | None = None,
) -> dict[str, Any]:
    """Run the complete end-to-end bookmaker-agnostic match prediction pipeline."""
    # 1. Base expected goals from fitted Hybrid xG Dixon-Coles or explicit inputs
    if inp.home_xg is not None and inp.away_xg is not None:
        base_h, base_a = float(inp.home_xg), float(inp.away_xg)
        rho = float(inp.rho)
        base_source = "manual_or_external_xg"
    elif dc_model is not None:
        base_h, base_a = dc_model.expected_goals(
            inp.home,
            inp.away,
            neutral=inp.neutral,
            home_promoted=inp.home_promoted,
            away_promoted=inp.away_promoted,
        )
        rho = dc_model.rho
        base_source = "hybrid_xg_dixon_coles"
    else:
        base_h, base_a = (1.35, 1.35) if inp.neutral else (1.50, 1.15)
        rho = float(inp.rho)
        base_source = "league_neutral_prior"

    # 2. Confirmed lineup, absence & rest-days fatigue multipliers
    lineup_adj = compute_lineup_adjustments(
        inp.home_absences,
        inp.away_absences,
        home_rest_days=inp.home_rest_days,
        away_rest_days=inp.away_rest_days,
        home_european_midweek=inp.home_european_midweek,
        away_european_midweek=inp.away_european_midweek,
    )
    adj_h = base_h * lineup_adj["home_xg_mult"]
    adj_a = base_a * lineup_adj["away_xg_mult"]

    # 3. Fundamental Dixon-Coles + Bivariate Poisson ensemble
    dc_mat = score_matrix(adj_h, adj_a, rho=rho)
    bp_mat = bivariate_poisson_matrix(adj_h, adj_a, lambda3=inp.bivariate_lambda3, diag_inflation=0.02)
    dc_markets = derive_markets_from_matrix(dc_mat, adj_h, adj_a, rho=rho)
    bp_markets = derive_markets_from_matrix(bp_mat, adj_h, adj_a, rho=0.0)
    ens_mat = _blend_matrices(dc_mat, bp_mat, inp.bivariate_weight)
    fund_markets = derive_markets_from_matrix(ens_mat, adj_h, adj_a, rho=rho)
    fund_1x2 = [fund_markets["1x2"]["home"], fund_markets["1x2"]["draw"], fund_markets["1x2"]["away"]]

    # 4. Multi-model (DC+Bivariate, optional Pi-Ratings, optional ClubElo) + Sharp Market Log-Pool
    components: list[list[float]] = [fund_1x2]
    sources_used = [base_source, "bivariate_poisson"]

    pi_1x2_vec: list[float] | None = None
    if pi_model is not None:
        pm = pi_model.predict_match(inp.home, inp.away, neutral=inp.neutral)["1x2"]
        pi_1x2_vec = [pm["home"], pm["draw"], pm["away"]]
        sources_used.append("pi_ratings")

    elo_1x2_vec: list[float] | None = None
    if inp.home_elo is not None and inp.away_elo is not None:
        e = elo_to_1x2(inp.home_elo, inp.away_elo, neutral=inp.neutral)
        elo_1x2_vec = [e["home"], e["draw"], e["away"]]
        sources_used.append("club_elo")

    market_1x2_vec: list[float] | None = None
    if inp.sharp_1x2_odds is not None:
        market_1x2_vec = devig_power(inp.sharp_1x2_odds)
        sources_used.append("sharp_market_power_devig")

    w_mkt = max(0.0, min(0.85, float(inp.market_weight))) if market_1x2_vec is not None else 0.0
    w_elo = max(0.0, min(0.35, float(inp.elo_weight))) if elo_1x2_vec is not None else 0.0
    w_pi = 0.15 if pi_1x2_vec is not None else 0.0
    w_fund = max(0.10, 1.0 - w_mkt - w_elo - w_pi)

    weights = [w_fund]
    if pi_1x2_vec is not None:
        components.append(pi_1x2_vec)
        weights.append(w_pi)
    if elo_1x2_vec is not None:
        components.append(elo_1x2_vec)
        weights.append(w_elo)
    if market_1x2_vec is not None:
        components.append(market_1x2_vec)
        weights.append(w_mkt)

    fused_1x2 = log_opinion_pool(components, weights)

    # 5. Out-of-sample Temperature Calibration
    cal = TemperatureCalibrator(temperature=inp.temperature)
    cal_1x2 = cal.transform_one(fused_1x2)

    # 6. Reconcile final scoreline matrix to fused 1X2 + optional sharp O/U 2.5 total anchor
    final_h, final_a = _reconcile_lambdas_to_1x2(
        adj_h,
        adj_a,
        cal_1x2,
        rho=rho,
        bivariate_lambda3=inp.bivariate_lambda3,
        bivariate_weight=inp.bivariate_weight,
    )
    if inp.sharp_ou25_odds is not None:
        p_over25_mkt = devig_power(inp.sharp_ou25_odds)[0]
        lo_s, hi_s = 0.55, 1.55
        for _ in range(22):
            mid = 0.5 * (lo_s + hi_s)
            ch, ca = final_h * mid, final_a * mid
            m_dc = score_matrix(ch, ca, rho=rho, max_goals=8)
            m_bp = bivariate_poisson_matrix(ch, ca, lambda3=inp.bivariate_lambda3, diag_inflation=0.02, max_goals=8)
            mat = _blend_matrices(m_dc, m_bp, inp.bivariate_weight)
            p_o25 = sum(mat[h][a] for h in range(len(mat)) for a in range(len(mat)) if h + a >= 3)
            if p_o25 < p_over25_mkt:
                lo_s = mid
            else:
                hi_s = mid
        scale_mkt = 0.5 * (lo_s + hi_s)
        blend_scale = 1.0 + w_mkt * (scale_mkt - 1.0)
        final_h *= blend_scale
        final_a *= blend_scale
        # Re-align 1X2 margin at the new scaled total goals so 1X2 & O/U 2.5 remain mutually coherent
        final_h, final_a = _reconcile_lambdas_to_1x2(
            final_h,
            final_a,
            cal_1x2,
            rho=rho,
            bivariate_lambda3=inp.bivariate_lambda3,
            bivariate_weight=inp.bivariate_weight,
        )

    final_dc_mat = score_matrix(final_h, final_a, rho=rho)
    final_bp_mat = bivariate_poisson_matrix(final_h, final_a, lambda3=inp.bivariate_lambda3, diag_inflation=0.02)
    final_mat = _blend_matrices(final_dc_mat, final_bp_mat, inp.bivariate_weight)
    final_markets = derive_markets_from_matrix(final_mat, final_h, final_a, rho=rho)
    final_1x2 = [final_markets["1x2"]["home"], final_markets["1x2"]["draw"], final_markets["1x2"]["away"]]

    # 7. Uncertainty / Confidence profile
    uncertainty = predictability_profile(final_1x2, market_1x2=market_1x2_vec)

    # Top headline outcomes ranked by probability
    headline = [
        ("Ev Galibiyeti (1)", final_markets["1x2"]["home"]),
        ("Beraberlik (X)", final_markets["1x2"]["draw"]),
        ("Deplasman Galibiyeti (2)", final_markets["1x2"]["away"]),
        ("Çifte Şans 1X", final_markets["double_chance"]["1X"]),
        ("Çifte Şans X2", final_markets["double_chance"]["X2"]),
        ("2.5 Üst", final_markets["over_under"]["2.5"]["over"]),
        ("2.5 Alt", final_markets["over_under"]["2.5"]["under"]),
        ("KG Var", final_markets["btts"]["yes"]),
        ("KG Yok", final_markets["btts"]["no"]),
    ]
    headline.sort(key=lambda x: x[1], reverse=True)

    return {
        "match": f"{inp.home} - {inp.away}",
        "league": inp.league,
        "sources": sources_used,
        "base_xg": {"home": round(base_h, 4), "away": round(base_a, 4)},
        "lineup_adjustment": lineup_adj,
        "final_xg": final_markets["expected_goals"],
        "xpts": final_markets["xpts"],
        "model_components": {
            "dixon_coles_1x2": {k: round(v, 4) for k, v in dc_markets["1x2"].items()},
            "bivariate_poisson_1x2": {k: round(v, 4) for k, v in bp_markets["1x2"].items()},
            "pi_ratings_1x2": (
                {"home": round(pi_1x2_vec[0], 4), "draw": round(pi_1x2_vec[1], 4), "away": round(pi_1x2_vec[2], 4)}
                if pi_1x2_vec is not None
                else None
            ),
            "elo_1x2": (
                {"home": round(elo_1x2_vec[0], 4), "draw": round(elo_1x2_vec[1], 4), "away": round(elo_1x2_vec[2], 4)}
                if elo_1x2_vec is not None
                else None
            ),
        },
        "fundamental_1x2": {"home": round(fund_1x2[0], 4), "draw": round(fund_1x2[1], 4), "away": round(fund_1x2[2], 4)},
        "market_1x2": (
            {"home": round(market_1x2_vec[0], 4), "draw": round(market_1x2_vec[1], 4), "away": round(market_1x2_vec[2], 4)}
            if market_1x2_vec is not None
            else None
        ),
        "calibrated_1x2": {
            "home": round(final_1x2[0], 4),
            "draw": round(final_1x2[1], 4),
            "away": round(final_1x2[2], 4),
        },
        "markets": {k: v for k, v in final_markets.items() if k != "matrix"},
        "uncertainty": uncertainty,
        "top_probabilities": [{"outcome": k, "prob": round(v, 4)} for k, v in headline[:5]],
    }


def format_forecast_markdown(res: dict[str, Any]) -> str:
    """Render a clean Turkish Markdown summary of a match forecast."""
    c = res["calibrated_1x2"]
    ou = res["markets"]["over_under"]
    btts = res["markets"]["btts"]
    u = res["uncertainty"]
    scores = ", ".join(f"{s['score']} (%{s['prob'] * 100:.1f})" for s in res["markets"]["top_scores"][:5])
    lines = [
        f"## {res['match']}" + (f" — {res['league']}" if res.get("league") else ""),
        f"- **Beklenen Gol (xG):** {res['final_xg']['home']:.2f} – {res['final_xg']['away']:.2f} (Toplam: {res['final_xg']['total']:.2f})",
        f"- **1X2 Olasılıkları:** Ev `%{c['home'] * 100:.1f}` · Beraberlik `%{c['draw'] * 100:.1f}` · Dep `%{c['away'] * 100:.1f}`",
        f"- **Alt/Üst 2.5 & KG:** 2.5 Üst `%{ou['2.5']['over'] * 100:.1f}` / 2.5 Alt `%{ou['2.5']['under'] * 100:.1f}` · KG Var `%{btts['yes'] * 100:.1f}`",
        f"- **En Olası Skorlar:** {scores}",
        f"- **Tahmin Güveni:** **{u['tier']}** (Güven: `%{u['confidence_score'] * 100:.1f}` · Entropi: `{u['normalized_entropy']:.2f}`)",
    ]
    return "\n".join(lines)
