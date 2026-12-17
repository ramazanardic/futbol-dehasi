"""Unified bookmaker-agnostic match forecasting pipeline (QuantFoot Pro Engine).

Combines up to 6 independent probabilistic signals:
1. Hybrid Goals + xG Time-Decayed Dixon-Coles expected goals & scoreline matrix
2. Correlated Diagonal-Inflated Bivariate Poisson (Karlis & Ntzoufras)
3. Online Score-Driven State-Space GAS-Poisson (Koopman & Lit 2019)
4. Dynamic Pi-Ratings (Constantinou & Fenton 2013)
5. Cross-League ClubElo prior + Confirmed Absence / Rest-Days Fatigue multipliers
6. Sharp Global Market Power-Devig + Out-of-Sample Calibrated Log-Opinion-Pool + Temperature Scaling
"""

from __future__ import annotations

from quantfoot.data.fixture_scope import is_women_match
from dataclasses import dataclass, field
import datetime as dt
import logging
import math
from typing import Any, Mapping, Sequence

from quantfoot.config import DEFAULT_CONFIG
from quantfoot.data.shot_xg_lineup import PlayerImpact, compute_lineup_adjustments, elo_to_1x2
from quantfoot.models.bivariate_poisson import BivariatePoissonModel, bivariate_poisson_matrix
from quantfoot.models.dynamic_gas_poisson import DynamicGASPoissonModel
from quantfoot.models.pi_ratings import PiRatingsModel
from quantfoot.models.probability_fusion import (
    TemperatureCalibrator,
    devig_power,
    log_opinion_pool,
    predictability_profile,
)
from quantfoot.models.xg_dixon_coles import (
    DEFAULT_MAX_GOALS,
    HybridXGDixonColes,
    derive_markets_from_matrix,
    score_matrix,
)
from quantfoot.strategy.bahis_miktari import SECIM_TAVAN


@dataclass(frozen=True)
class MatchForecastInput:
    """All pre-match inputs for predicting a single football match."""

    home: str
    away: str
    league: str = ""
    home_xg: float | None = None
    away_xg: float | None = None
    # Score-grid shape. The final grid is raked to the fused 1X2, so the low-score correction no longer has to
    # produce the draw; on 2023+ closing prices rho 0 with a 0.30 bivariate-Poisson share gave the lowest
    # correct-score log-loss (reports/research/motor_denetimi.md). A fitted Dixon-Coles model's rho still wins.
    rho: float = 0.0
    bivariate_lambda3: float = 0.10
    bivariate_weight: float = 0.30
    # Total-goal tail correction (COM-Poisson-style tilt, 0 = off). Poisson-shaped grids put too much mass on
    # 0 and 6+ goals; 0.08 was chosen on pre-2023 closing prices and cut 2023+ total-goal log-loss
    # (reports/research/motor_denetimi.md). The rake below keeps 1X2 and over 2.5 unchanged.
    goal_dispersion: float = 0.08
    neutral: bool = False
    home_promoted: bool = False
    away_promoted: bool = False
    home_elo: float | None = None
    away_elo: float | None = None
    sharp_1x2_odds: tuple[float, float, float] | None = None
    sharp_ou25_odds: tuple[float, float] | None = None
    market_weight: float = DEFAULT_CONFIG.fusion.market_weight
    elo_weight: float = 0.15
    home_absences: Sequence[PlayerImpact] = field(default_factory=tuple)
    away_absences: Sequence[PlayerImpact] = field(default_factory=tuple)
    home_rest_days: float | None = None
    away_rest_days: float | None = None
    home_european_midweek: bool = False
    away_european_midweek: bool = False
    temperature: float = 1.0
    # Kick-off day; lets date-aware models (dynamic GAS) decay ratings over the gap since each team last played.
    match_date: dt.date | None = None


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


def _rake_matrix(
    mat: Sequence[Sequence[float]],
    target_1x2: Sequence[float],
    target_over25: float | None = None,
    *,
    iterations: int = 50,
) -> list[list[float]]:
    """Scale a score grid so its 1X2 (and over 2.5, when given) equal the targets exactly.

    Two goal rates cannot match three outcome probabilities, so the reconciled grid keeps the draw its
    shape implies and loses the price's draw information. Iterative proportional fitting over the
    {home, draw, away} and {under, over 2.5} cells is the smallest change (in KL divergence) that
    honours both targets; the shape inside each cell group is kept.
    """
    out = [[max(0.0, float(v)) for v in row] for row in mat]
    n = len(out)

    def side(h: int, a: int) -> int:
        return 0 if h > a else 1 if h == a else 2

    for _ in range(iterations):
        sums = [0.0, 0.0, 0.0]
        for h in range(n):
            for a in range(n):
                sums[side(h, a)] += out[h][a]
        f = [float(t) / s if s > 0 else 1.0 for t, s in zip(target_1x2, sums)]
        for h in range(n):
            for a in range(n):
                out[h][a] *= f[side(h, a)]
        if target_over25 is None:
            break
        over = sum(out[h][a] for h in range(n) for a in range(n) if h + a >= 3)
        under = sum(out[h][a] for h in range(n) for a in range(n) if h + a < 3)
        fo = target_over25 / over if over > 0 else 1.0
        fu = (1.0 - target_over25) / under if under > 0 else 1.0
        for h in range(n):
            for a in range(n):
                out[h][a] *= fo if h + a >= 3 else fu
        if max(abs(x - 1.0) for x in (*f, fo, fu)) < 1e-9:
            break
    total = sum(map(sum, out)) or 1.0
    return [[v / total for v in row] for row in out]


def _tilt_total_goals(mat: Sequence[Sequence[float]], delta: float) -> list[list[float]]:
    """Narrow the total-goal distribution around its mean, COM-Poisson style.

    Each cell is weighted by ``(mu^t / t!)^delta`` where ``t = h + a`` and ``mu`` is the grid's expected total,
    so a Poisson total becomes a Conway-Maxwell-Poisson total with ``nu = 1 + delta`` (under-dispersed for
    ``delta > 0``). Only the total's shape changes; the caller rakes the grid back to its 1X2 and over 2.5.
    """
    if delta == 0.0:
        return [list(map(float, row)) for row in mat]
    n = len(mat)
    total = sum(map(sum, mat)) or 1.0
    mu = sum(mat[h][a] * (h + a) for h in range(n) for a in range(n)) / total
    if mu <= 0.0:
        return [list(map(float, row)) for row in mat]
    log_mu = math.log(mu)
    lw = [delta * (t * log_mu - math.lgamma(t + 1)) for t in range(2 * n - 1)]
    top = max(lw)
    w = [math.exp(x - top) for x in lw]
    out = [[float(mat[h][a]) * w[h + a] for a in range(n)] for h in range(n)]
    s = sum(map(sum, out)) or 1.0
    return [[v / s for v in row] for row in out]


def _over25(mat: Sequence[Sequence[float]]) -> float:
    n = len(mat)
    return sum(mat[h][a] for h in range(n) for a in range(n) if h + a >= 3) / (sum(map(sum, mat)) or 1.0)


log = logging.getLogger(__name__)

# Uzlaştırma döngüleri son tabloyla aynı gol sınırında çalışır (önceden 8'de kesiliyordu, son tablo 10'da).
GRID_MAX_GOALS = DEFAULT_MAX_GOALS

HT_FT_LABELS = ("1/1", "1/X", "1/2", "X/1", "X/X", "X/2", "2/1", "2/X", "2/2")


def _half_markets_from_grid(mat: Sequence[Sequence[float]], league: str = "") -> dict[str, Any] | None:
    """İY satırları ve İY/MS (9 hücre) Yarı Motoru'ndan, bu maçın son skor tablosuyla.

    Önceden İY 1X2 sabit 0.44 paylı bağımsız Poisson'dan, İY/MS ise ``yuksek_oran_modeli`` tohumu + IPF'den
    geliyordu; aynı skor tablosunda 2/1 Yarı Motoru'ndan %14 farklı çıkıyordu. Artık panel, günlük rapor ve
    Kapanış köprüsü aynı koşullu tabloyu (P(İY | MS), 190 bin maç) kullanır; maç sonu 1X2 birebir korunur.
    numpy yoksa ``None`` (yalnız bu pazarlar düşer).
    """
    try:
        from quantfoot.models import yari_motoru as ym
    except ImportError:
        log.warning("Yarı Motoru yüklenemedi (numpy yok); İY/MS ve İY pazarları atlandı.")
        return None
    try:
        prm = ym.load_params()
        return ym.site_half_markets(mat, division=ym.resolve_division(league, prm), params=prm)
    except ValueError as exc:
        log.warning("İY/MS hesaplanamadı: %s", exc)
        return None


def _unpriced_grid_correction(mat: Sequence[Sequence[float]]) -> list[list[float]] | None:
    """Fiyatsız maçta skor tablosunun geçmişten öğrenilmiş düzeltmesi (``quantfoot.models.fiyatsiz_tablo``).

    Parametre dosyası yoksa ya da numpy yüklenemezse ``None``; tablo olduğu gibi kalır.
    """
    try:
        from quantfoot.models import fiyatsiz_tablo
    except ImportError:
        return None
    try:
        return fiyatsiz_tablo.correct(mat)
    except ValueError as exc:
        log.warning("Fiyatsız tablo düzeltmesi atlandı: %s", exc)
        return None


def _grid_means(mat: Sequence[Sequence[float]]) -> tuple[float, float]:
    """Expected home and away goals of a score grid."""
    n = len(mat)
    total = sum(map(sum, mat)) or 1.0
    return (sum(h * mat[h][a] for h in range(n) for a in range(n)) / total,
            sum(a * mat[h][a] for h in range(n) for a in range(n)) / total)


def _reconcile_lambdas_to_1x2(
    lam_h: float,
    lam_a: float,
    target_1x2: Sequence[float],
    *,
    rho: float,
    bivariate_lambda3: float = 0.10,
    bivariate_diag_inflation: float = 0.02,
    bivariate_weight: float = 0.30,
) -> tuple[float, float]:
    """Shift (lam_h, lam_a) while preserving total goals so blended DC+BP 1X2 aligns with consensus."""
    total = max(0.3, lam_h + lam_a)
    target_margin = float(target_1x2[0]) - float(target_1x2[2])
    lo, hi = 0.05, 0.95
    for _ in range(26):
        mid = 0.5 * (lo + hi)
        ch, ca = total * mid, total * (1.0 - mid)
        m_dc = score_matrix(ch, ca, rho=rho, max_goals=GRID_MAX_GOALS)
        if bivariate_weight > 0.0:
            m_bp = bivariate_poisson_matrix(
                ch,
                ca,
                lambda3=bivariate_lambda3,
                diag_inflation=bivariate_diag_inflation,
                max_goals=GRID_MAX_GOALS,
            )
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
    bp_model: BivariatePoissonModel | None = None,
    gas_model: DynamicGASPoissonModel | None = None,
    pi_model: PiRatingsModel | None = None,
    mr_model: Any | None = None,
    model_weights: Mapping[str, float] | None = None,
) -> dict[str, Any]:
    """Run the complete end-to-end bookmaker-agnostic match prediction pipeline."""
    if is_women_match(inp.league, inp.home, inp.away):
        raise ValueError("Karşılaşma tahmin kapsamı dışında.")
    # 1. Base expected goals from fitted Hybrid xG Dixon-Coles or explicit inputs
    unknown_teams: list[str] = []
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
        unknown_teams = [t for t in (inp.home, inp.away) if t not in getattr(dc_model, "attack", {})]
        if unknown_teams:
            # Denetim O11: modelde maçı olmayan takım lig ortalaması (terfi öncülü işaretliyse o) alır; sessiz kalmasın.
            log.warning("%s - %s: modelde maçı olmayan takım %s; lig ortalaması/terfi öncülü kullanıldı.",
                        inp.home, inp.away, ", ".join(unknown_teams))
    else:
        base_h, base_a = (1.35, 1.35) if inp.neutral else (1.50, 1.15)
        rho = float(inp.rho)
        base_source = "league_neutral_prior"
        log.warning("%s - %s: takım modeli yok, sabit lig öncülüne (%.2f/%.2f) düşüldü.", inp.home, inp.away, base_h, base_a)

    # 2. Confirmed lineup, absence & rest-days fatigue multipliers
    lineup_adj = compute_lineup_adjustments(
        inp.home_absences,
        inp.away_absences,
        home_rest_days=inp.home_rest_days,
        away_rest_days=inp.away_rest_days,
        home_european_midweek=inp.home_european_midweek,
        away_european_midweek=inp.away_european_midweek,
    )
    h_mult = lineup_adj["home_xg_mult"]
    a_mult = lineup_adj["away_xg_mult"]
    adj_h = base_h * h_mult
    adj_a = base_a * a_mult

    # 3. Dixon-Coles & Bivariate Poisson components (both lineup-adjusted)
    dc_mat = score_matrix(adj_h, adj_a, rho=rho)
    dc_markets = derive_markets_from_matrix(dc_mat, adj_h, adj_a, rho=rho)
    dc_1x2_vec = [dc_markets["1x2"]["home"], dc_markets["1x2"]["draw"], dc_markets["1x2"]["away"]]

    if bp_model is not None and inp.home_xg is None and inp.away_xg is None:
        bp_h, bp_a = bp_model.predict_lambdas(inp.home, inp.away, neutral=inp.neutral)
        bp_adj_h, bp_adj_a = bp_h * h_mult, bp_a * a_mult
        bp_lam3 = bp_model.lambda3
        bp_diag = bp_model.diag_inflation
    else:
        bp_adj_h, bp_adj_a = adj_h, adj_a
        bp_lam3 = inp.bivariate_lambda3
        bp_diag = 0.02

    bp_mat = bivariate_poisson_matrix(bp_adj_h, bp_adj_a, lambda3=bp_lam3, diag_inflation=bp_diag)
    bp_markets = derive_markets_from_matrix(bp_mat, bp_adj_h, bp_adj_a, rho=0.0)
    bp_1x2_vec = [bp_markets["1x2"]["home"], bp_markets["1x2"]["draw"], bp_markets["1x2"]["away"]]

    # 4. Dynamic Score-Driven State-Space GAS-Poisson (lineup-adjusted)
    gas_1x2_vec: list[float] | None = None
    gas_xg: tuple[float, float] | None = None
    if gas_model is not None:
        gh, ga = gas_model.expected_goals(inp.home, inp.away, neutral=inp.neutral, match_date=inp.match_date)
        gh_adj, ga_adj = gh * h_mult, ga * a_mult
        gas_xg = (gh_adj, ga_adj)
        gas_mat = score_matrix(gh_adj, ga_adj, rho=gas_model.rho)
        gas_markets = derive_markets_from_matrix(gas_mat, gh_adj, ga_adj, rho=gas_model.rho)
        gas_1x2_vec = [gas_markets["1x2"]["home"], gas_markets["1x2"]["draw"], gas_markets["1x2"]["away"]]

    # 5. Pi-Ratings, Cross-League ClubElo, and Sharp Market Power-Devig
    pi_1x2_vec: list[float] | None = None
    if pi_model is not None:
        pm = pi_model.predict_match(inp.home, inp.away, neutral=inp.neutral)["1x2"]
        pi_1x2_vec = [pm["home"], pm["draw"], pm["away"]]

    # Market-implied ratings (fitted on past matches' sharp prices): the strongest price-free model
    mr_1x2_vec: list[float] | None = None
    if mr_model is not None and getattr(mr_model, "coverage", 0.0) > 0.0:
        mh, ma = mr_model.expected_goals(inp.home, inp.away, neutral=inp.neutral)
        mr_mk = derive_markets_from_matrix(score_matrix(mh * h_mult, ma * a_mult, rho=rho), mh * h_mult,
                                           ma * a_mult, rho=rho)["1x2"]
        mr_1x2_vec = [mr_mk["home"], mr_mk["draw"], mr_mk["away"]]

    elo_1x2_vec: list[float] | None = None
    if inp.home_elo is not None and inp.away_elo is not None:
        e = elo_to_1x2(inp.home_elo, inp.away_elo, neutral=inp.neutral)
        elo_1x2_vec = [e["home"], e["draw"], e["away"]]

    from quantfoot.markets.selection_policy import valid_market_odds

    market_1x2_vec: list[float] | None = None
    if (inp.market_weight > 0 and inp.sharp_1x2_odds is not None
            and valid_market_odds(inp.sharp_1x2_odds, 3)):
        market_1x2_vec = devig_power(inp.sharp_1x2_odds)

    # 6. Multi-Model Logarithmic Opinion Pool (using OOS-learned weights when supplied)
    sources_used = [base_source, "bivariate_poisson"]
    if gas_1x2_vec is not None:
        sources_used.append("dynamic_gas_poisson")
    if pi_1x2_vec is not None:
        sources_used.append("pi_ratings")
    if mr_1x2_vec is not None:
        sources_used.append("market_ratings")
    if elo_1x2_vec is not None:
        sources_used.append("club_elo")
    if market_1x2_vec is not None:
        sources_used.append("sharp_market_power_devig")

    mw = dict(model_weights or {})
    default_w = {
        "dixon_coles": 0.35 if gas_1x2_vec is not None else 0.52,
        "bivariate_poisson": 0.25 if gas_1x2_vec is not None else 0.30,
        "gas_poisson": 0.25,
        "pi_ratings": 0.15 if gas_1x2_vec is not None else 0.18,
    }
    raw_fund_items: list[tuple[str, list[float], float]] = [
        ("dixon_coles", dc_1x2_vec, max(0.02, float(mw.get("dixon_coles", default_w["dixon_coles"])))),
        ("bivariate_poisson", bp_1x2_vec, max(0.02, float(mw.get("bivariate_poisson", default_w["bivariate_poisson"])))),
    ]
    if gas_1x2_vec is not None:
        raw_fund_items.append(
            ("gas_poisson", gas_1x2_vec, max(0.02, float(mw.get("gas_poisson", default_w["gas_poisson"]))))
        )
    if pi_1x2_vec is not None:
        raw_fund_items.append(
            ("pi_ratings", pi_1x2_vec, max(0.02, float(mw.get("pi_ratings", default_w["pi_ratings"]))))
        )
    if mr_1x2_vec is not None:
        share = DEFAULT_CONFIG.market_ratings.ensemble_prior_weight
        if "market_ratings" in mw:
            mr_w = max(0.02, float(mw["market_ratings"]))
        else:  # no learned weights: give it its prior share of the fundamental pool
            others = sum(w for _, _, w in raw_fund_items)
            mr_w = others * share / max(1e-9, 1.0 - share)
        raw_fund_items.append(("market_ratings", mr_1x2_vec, mr_w))

    fund_w_sum = sum(w for _, _, w in raw_fund_items) or 1.0
    fund_1x2 = log_opinion_pool(
        [vec for _, vec, _ in raw_fund_items],
        [w / fund_w_sum for _, _, w in raw_fund_items],
    )

    w_mkt = (max(0.0, min(DEFAULT_CONFIG.fusion.max_market_weight, float(inp.market_weight)))
             if market_1x2_vec is not None else 0.0)
    elo_share = max(0.0, min(0.35, float(inp.elo_weight))) if elo_1x2_vec is not None else 0.0
    # Elo and the fundamental models share what the sharp price leaves; the price weight is not diluted.
    w_elo = (1.0 - w_mkt) * elo_share
    w_fund_budget = (1.0 - w_mkt) * (1.0 - elo_share)

    components: list[list[float]] = []
    weights: list[float] = []
    weights_report: dict[str, float] = {}

    for name, vec, raw_w in raw_fund_items:
        eff_w = w_fund_budget * (raw_w / fund_w_sum)
        components.append(vec)
        weights.append(eff_w)
        weights_report[name] = eff_w

    if elo_1x2_vec is not None:
        components.append(elo_1x2_vec)
        weights.append(w_elo)
        weights_report["club_elo"] = w_elo
    if market_1x2_vec is not None:
        components.append(market_1x2_vec)
        weights.append(w_mkt)
        weights_report["sharp_market"] = w_mkt

    tot_w = sum(weights) or 1.0
    weights_report = {k: round(v / tot_w, 4) for k, v in weights_report.items()}

    fused_1x2 = log_opinion_pool(components, weights)

    # 7. Out-of-sample Temperature Calibration
    cal = TemperatureCalibrator(temperature=inp.temperature)
    cal_1x2 = cal.transform_one(fused_1x2)

    # 8. Blend total-goal intensity anchor across DC + BP + GAS before reconciling to calibrated 1X2
    anchor_h = adj_h
    anchor_a = adj_a
    if gas_xg is not None and inp.home_xg is None and inp.away_xg is None:
        w_gas_xg = min(0.35, weights_report.get("gas_poisson", 0.20) / max(0.25, w_fund_budget))
        anchor_h = (1.0 - w_gas_xg) * adj_h + w_gas_xg * gas_xg[0]
        anchor_a = (1.0 - w_gas_xg) * adj_a + w_gas_xg * gas_xg[1]

    final_h, final_a = _reconcile_lambdas_to_1x2(
        anchor_h,
        anchor_a,
        cal_1x2,
        rho=rho,
        bivariate_lambda3=bp_lam3,
        bivariate_diag_inflation=bp_diag,
        bivariate_weight=inp.bivariate_weight,
    )
    target_over25: float | None = None
    p_over25_mkt: float | None = None
    # The O/U price keeps its own weight: market_weight even when no 1X2 price exists, so a model-only
    # run (market_weight=0) no longer publishes the market's over 2.5 while its goal rates ignore it.
    w_ou = (w_mkt if market_1x2_vec is not None
            else max(0.0, min(DEFAULT_CONFIG.fusion.max_market_weight, float(inp.market_weight))))
    if w_ou > 0 and inp.sharp_ou25_odds is not None and valid_market_odds(inp.sharp_ou25_odds, 2):
        p_over25_mkt = devig_power(inp.sharp_ou25_odds)[0]
        lo_s, hi_s = 0.55, 1.55
        for _ in range(22):
            mid = 0.5 * (lo_s + hi_s)
            ch, ca = final_h * mid, final_a * mid
            m_dc = score_matrix(ch, ca, rho=rho, max_goals=GRID_MAX_GOALS)
            m_bp = bivariate_poisson_matrix(ch, ca, lambda3=bp_lam3, diag_inflation=bp_diag, max_goals=GRID_MAX_GOALS)
            mat = _blend_matrices(m_dc, m_bp, inp.bivariate_weight)
            p_o25 = sum(mat[h][a] for h in range(len(mat)) for a in range(len(mat)) if h + a >= 3)
            if p_o25 < p_over25_mkt:
                lo_s = mid
            else:
                hi_s = mid
        scale_mkt = 0.5 * (lo_s + hi_s)
        blend_scale = 1.0 + w_ou * (scale_mkt - 1.0)
        final_h *= blend_scale
        final_a *= blend_scale
        final_h, final_a = _reconcile_lambdas_to_1x2(
            final_h,
            final_a,
            cal_1x2,
            rho=rho,
            bivariate_lambda3=bp_lam3,
            bivariate_diag_inflation=bp_diag,
            bivariate_weight=inp.bivariate_weight,
        )

    final_dc_mat = score_matrix(final_h, final_a, rho=rho)
    final_bp_mat = bivariate_poisson_matrix(final_h, final_a, lambda3=bp_lam3, diag_inflation=bp_diag)
    final_mat = _blend_matrices(final_dc_mat, final_bp_mat, inp.bivariate_weight)
    if p_over25_mkt is not None:
        p_o25_model = sum(final_mat[h][a] for h in range(len(final_mat)) for a in range(len(final_mat)) if h + a >= 3)
        target_over25 = w_ou * p_over25_mkt + (1.0 - w_ou) * p_o25_model
    if inp.goal_dispersion:
        if target_over25 is None:  # keep the over 2.5 that a 1X2-only rake would give
            target_over25 = _over25(_rake_matrix(final_mat, cal_1x2))
        final_mat = _tilt_total_goals(final_mat, inp.goal_dispersion)
    final_mat = _rake_matrix(final_mat, cal_1x2, target_over25)
    # Fiyatsız maç: 2,5 Üst / KG kalibrasyonu ve skor hücresi çarpanı (geçmişten öğrenildi; 1X2 aynı kalır).
    unpriced_corrected = False
    if market_1x2_vec is None and p_over25_mkt is None:
        corrected = _unpriced_grid_correction(final_mat)
        if corrected is not None:
            final_mat, unpriced_corrected = corrected, True
    # xG and the first-half markets follow the raked grid, not the pre-rake rates (they differed by up to
    # ~0.03 goals once the price had moved the grid).
    final_markets = derive_markets_from_matrix(final_mat, *_grid_means(final_mat), rho=rho)
    final_1x2 = [final_markets["1x2"]["home"], final_markets["1x2"]["draw"], final_markets["1x2"]["away"]]
    halves = _half_markets_from_grid(final_mat, inp.league)
    if halves is not None:
        final_markets["first_half"] = halves["first_half"]
        final_markets["ht_ft"] = halves["ht_ft"]

    # 9. Uncertainty / Confidence profile + Cross-model Ensemble Agreement + Market Edge
    uncertainty = predictability_profile(final_1x2, market_1x2=market_1x2_vec)

    agree_vecs = [vec for _, vec, _ in raw_fund_items]
    if elo_1x2_vec is not None:
        agree_vecs.append(elo_1x2_vec)
    n_agree = len(agree_vecs)
    if n_agree >= 2:
        stds: list[float] = []
        for idx_c in range(3):
            vals = [v[idx_c] for v in agree_vecs]
            mu_c = sum(vals) / n_agree
            var_c = sum((x - mu_c) ** 2 for x in vals) / n_agree
            stds.append(math.sqrt(var_c))
        max_std = max(stds)
        mean_std = sum(stds) / 3.0
        agree_score = max(0.0, min(1.0, 1.0 - max_std / 0.15))
        verdict = (
            "Güçlü Uzlaşı"
            if max_std <= 0.04
            else ("Dengeli Uzlaşı" if max_std <= 0.08 else "Model Ayrışması")
        )
    else:
        max_std = 0.0
        mean_std = 0.0
        agree_score = 1.0
        verdict = "Tek Model"

    ensemble_agreement = {
        "model_count": n_agree,
        "max_std": round(max_std, 4),
        "mean_std": round(mean_std, 4),
        "agreement_score": round(agree_score, 4),
        "verdict": verdict,
    }

    market_edge_1x2: dict[str, Any] | None = None
    if market_1x2_vec is not None and inp.sharp_1x2_odds is not None:
        sides = ("home", "draw", "away")
        edge_rows: dict[str, dict[str, float]] = {}
        best_side: str | None = None
        best_edge = 0.0
        for idx_s, side in enumerate(sides):
            odds_val = float(inp.sharp_1x2_odds[idx_s])
            p_cal = float(final_1x2[idx_s])
            p_fund = float(fund_1x2[idx_s])
            p_mkt = float(market_1x2_vec[idx_s])
            edge_pp = p_cal - p_mkt
            fund_edge_pp = p_fund - p_mkt
            ev = p_cal * odds_val - 1.0
            full_kelly = max(0.0, ev / max(0.01, odds_val - 1.0))
            q_kelly = min(SECIM_TAVAN, 0.25 * full_kelly)
            edge_rows[side] = {
                "odds": round(odds_val, 3),
                "market_prob": round(p_mkt, 4),
                "model_prob": round(p_cal, 4),
                "edge_pp": round(edge_pp, 4),
                "fundamental_edge_pp": round(fund_edge_pp, 4),
                "ev": round(ev, 4),
                "quarter_kelly": round(q_kelly, 4),
            }
            if edge_pp > best_edge:
                best_edge = edge_pp
                best_side = side
        market_edge_1x2 = {
            **edge_rows,
            "best_side": best_side if best_edge >= 0.015 else None,
            "best_edge_pp": round(best_edge, 4) if best_edge > 0.0 else 0.0,
        }

    # Headline shows the main outcomes; double chance and the rest stay in the full market list.
    headline = [
        ("Ev Galibiyeti (1)", final_markets["1x2"]["home"]),
        ("Beraberlik (X)", final_markets["1x2"]["draw"]),
        ("Deplasman Galibiyeti (2)", final_markets["1x2"]["away"]),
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
        "fallback_prior": base_source == "league_neutral_prior",
        "unknown_teams": unknown_teams,
        "ensemble_weights_used": weights_report,
        "temperature": round(float(inp.temperature), 4),
        "unpriced_grid_correction": unpriced_corrected,
        "base_xg": {"home": round(base_h, 4), "away": round(base_a, 4)},
        "lineup_adjustment": lineup_adj,
        "final_xg": final_markets["expected_goals"],
        "xpts": final_markets["xpts"],
        "model_components": {
            "dixon_coles_1x2": {k: round(v, 4) for k, v in dc_markets["1x2"].items()},
            "bivariate_poisson_1x2": {k: round(v, 4) for k, v in bp_markets["1x2"].items()},
            "gas_poisson_1x2": (
                {"home": round(gas_1x2_vec[0], 4), "draw": round(gas_1x2_vec[1], 4), "away": round(gas_1x2_vec[2], 4)}
                if gas_1x2_vec is not None
                else None
            ),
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
        "ensemble_agreement": ensemble_agreement,
        "market_edge_1x2": market_edge_1x2,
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
    ]
    htft = res["markets"].get("ht_ft")
    if htft:
        top = sorted(htft.items(), key=lambda kv: kv[1], reverse=True)[:3]
        lines.append(
            "- **İY/MS:** "
            + ", ".join(f"{k} (%{v * 100:.1f})" for k, v in top)
            + f" · Geri dönüş 2/1 `%{htft['2/1'] * 100:.1f}` · 1/2 `%{htft['1/2'] * 100:.1f}`"
        )
    lines += [
        f"- **Tahmin Güveni:** **{u['tier']}** (Güven: `%{u['confidence_score'] * 100:.1f}` · Entropi: `{u['normalized_entropy']:.2f}`)",
    ]
    return "\n".join(lines)
