"""Omni-market probability engine covering all FT, 1H, 2H, HT/FT, Goal Band, BTTS, and Exact Score markets."""

from __future__ import annotations

from dataclasses import dataclass, field
import numpy as np

from quantfoot.markets.tail_goals import (
    DEFAULT_RHO,
    MARKET_RESIDUAL_LIMIT,
    MarketConstraintError,
    league_tail_regime,
    regime_score_matrix,
)

HTFT_OUTCOMES: tuple[str, ...] = (
    "1/1", "1/0", "1/2",
    "0/1", "0/0", "0/2",
    "2/1", "2/0", "2/2",
)



def _fold_tail(mat: np.ndarray, n: int) -> np.ndarray:
    """Moves the mass beyond ``n - 1`` goals onto the ``n - 1`` row / column instead of dropping it.

    The Yarı Motoru table is 0..10 goals and used to cut a bigger full-time grid there and rescale the rest,
    which moved the cut mass onto every other score: for 4.0 v 0.5 goals the omni 4.5 Üst came out 0.15 pp
    under its own input grid. Folding keeps 1X2 and every goal line up to 9.5 exactly (only a score with both
    sides above 10, ~1e-12, changes result)."""
    if mat.shape[0] <= n and mat.shape[1] <= n:
        return mat
    rows = np.minimum(np.arange(mat.shape[0]), n - 1)
    cols = np.minimum(np.arange(mat.shape[1]), n - 1)
    out = np.zeros((n, n))
    np.add.at(out, (rows[:, None], cols[None, :]), mat)
    return out


def _safe_fair_odds(prob: float) -> float:
    return round(float(1.0 / prob), 2) if prob > 1e-6 else 9999.0


@dataclass(frozen=True)
class OmniMarketBundle:
    """Complete probability distribution across all standard and derivative football betting markets."""

    mu_home: float
    mu_away: float
    expected_total: float
    exp_1h_home: float
    exp_1h_away: float
    exp_1h_total: float
    exp_2h_home: float
    exp_2h_away: float
    exp_2h_total: float
    ft_1x2: dict[str, float]
    double_chance: dict[str, float]
    ht_1x2: dict[str, float]
    h2_1x2: dict[str, float]
    ht_ft: dict[str, float]
    goal_bands: dict[str, float]
    ft_ou: dict[str, float]
    ht_ou: dict[str, float]
    h2_ou: dict[str, float]
    btts: dict[str, float]
    combos: dict[str, float]
    top_ft_scores: list[dict[str, float | str]]
    top_ht_scores: list[dict[str, float | str]]
    top2_score_cluster: dict[str, float | list[str]]
    top3_score_cluster: dict[str, float | list[str]]
    score_entropy: float
    # Coherent joint goal distribution J[h1, a1, h2, a2] (1st-half and 2nd-half goals per team).
    # Every displayed goal market is derived from these actual joint probabilities.
    joint: np.ndarray | None = field(default=None, repr=False, compare=False)

    def all_probabilities(self) -> dict[str, float]:
        """Return a flat dictionary of all market selection probabilities."""
        out: dict[str, float] = {}
        for k, v in self.ft_1x2.items():
            out[f"MS {k}"] = v
        for k, v in self.double_chance.items():
            out[f"ÇŞ {k}"] = v
        out.update(self.ht_1x2)
        out.update(self.h2_1x2)
        for k, v in self.ht_ft.items():
            out[f"İY/MS {k}"] = v
        out.update(self.goal_bands)
        out.update(self.ft_ou)
        out.update(self.ht_ou)
        out.update(self.h2_ou)
        out.update(self.btts)
        out.update(self.combos)
        return out


def compute_omni_markets(
    mu_home: float,
    mu_away: float,
    league: str | None = None,
    ft_matrix: np.ndarray | None = None,
    max_ft_goals: int = 14,
    *,
    strict: bool = False,
    high_total_rho_taper: bool | None = None,
) -> OmniMarketBundle:
    """Compute unified probabilities across all FT, 1H, 2H, HT/FT, Goal Band, BTTS, and Exact Score markets.

    The full-time score matrix is the given ``ft_matrix`` or the league tail-regime matrix for (mu_home, mu_away).
    Half-time goals come from the Yarı Motoru conditional table P(HT score | FT score) (~190k matches with
    half-time scores, shrunk to the binomial split, tilted to the recent and league first-half share), so İY/MS,
    half scores and half BTTS here are the same numbers the panel, the daily report and the Kapanış bridge show.
    (Until Dec 2026 this module had its own hand-set game-state multipliers that inflated 1/2 by ~15 %.)
    Mass beyond 10 goals is folded onto the 10-goal row / column. In strict mode a full-time matrix whose mass
    beyond 10 goals exceeds the residual limit raises MarketConstraintError instead.
    """
    from quantfoot.models import yari_motoru as ym

    mu_h = float(max(0.05, mu_home))
    mu_a = float(max(0.05, mu_away))

    # 1. Full-Time score matrix (given, or tail-preserving 15x15 league regime matrix)
    if ft_matrix is not None:
        mat_ft = np.asarray(ft_matrix, dtype=float)
        if mat_ft.ndim != 2 or np.any(mat_ft < 0) or not np.isfinite(mat_ft).all() or mat_ft.sum() <= 0:
            raise MarketConstraintError("Invalid full-time matrix for joint projection.")
        mat_ft = mat_ft / mat_ft.sum()
    else:
        com_nu, alpha_nb, shared_kappa = league_tail_regime(league)
        mat_ft = regime_score_matrix(
            mu_h,
            mu_a,
            alpha_nb=alpha_nb,
            rho=DEFAULT_RHO,
            shared_kappa=shared_kappa,
            com_nu=com_nu,
            max_goals=max_ft_goals,
            high_total_rho_taper=high_total_rho_taper,
        )
    tail = float(1.0 - mat_ft[: ym.N, : ym.N].sum())
    if strict and tail > MARKET_RESIDUAL_LIMIT:
        raise MarketConstraintError(f"Full-time mass beyond {ym.N - 1} goals {tail:.6g} exceeds the residual limit.")

    # 2. Joint J[h1, a1, h2, a2] from the single Yarı Motoru table; its FT margin is mat_ft itself.
    prm = ym.load_params()
    joint = ym.half_joint(_fold_tail(mat_ft, ym.N), division=ym.resolve_division(league, prm), params=prm)

    if not np.isfinite(joint).all() or joint.sum() <= 0:
        raise MarketConstraintError("Joint projection does not have finite positive mass.")
    mat_2h = joint.sum(axis=(0, 1))
    G = joint.shape[0]
    n_ft = 2 * G - 1
    i1g, j1g, i2g, j2g = np.indices(joint.shape)
    ft_idx = ((i1g + i2g) * n_ft + j1g + j2g).ravel()
    mat_ft = np.bincount(ft_idx, weights=joint.ravel(), minlength=n_ft * n_ft).reshape(n_ft, n_ft)
    mat_1h = joint.sum(axis=(2, 3))
    ht_code = np.sign(i1g - j1g)
    ft_code = np.sign((i1g + i2g) - (j1g + j2g))
    order = (1, 0, -1)  # rows/cols: '1', '0', '2'
    htft_aligned = np.array(
        [[float(joint[(ht_code == r) & (ft_code == c)].sum()) for c in order] for r in order]
    )
    # FT and HT markets below all read the actual fitted joint, not its input targets.
    p_ft_1 = float(np.sum(np.tril(mat_ft, k=-1)))
    p_ft_0 = float(np.trace(mat_ft))
    p_ft_2 = float(np.sum(np.triu(mat_ft, k=1)))

    # 4. Extract 1X2, Double Chance, HT 1X2, 2H 1X2, and HT/FT
    ft_1x2 = {
        "1": round(p_ft_1, 4),
        "0": round(p_ft_0, 4),
        "2": round(p_ft_2, 4),
    }
    double_chance = {
        "10": round(p_ft_1 + p_ft_0, 4),
        "12": round(p_ft_1 + p_ft_2, 4),
        "02": round(p_ft_0 + p_ft_2, 4),
    }

    p_ht_1 = float(np.sum(np.tril(mat_1h, k=-1)))
    p_ht_0 = float(np.trace(mat_1h))
    p_ht_2 = float(np.sum(np.triu(mat_1h, k=1)))
    ht_1x2 = {
        "İY 1": round(p_ht_1, 4),
        "İY 0": round(p_ht_0, 4),
        "İY 2": round(p_ht_2, 4),
    }

    p_h2_1 = float(np.sum(np.tril(mat_2h, k=-1)))
    p_h2_0 = float(np.trace(mat_2h))
    p_h2_2 = float(np.sum(np.triu(mat_2h, k=1)))
    h2_1x2 = {
        "2Y 1": round(p_h2_1, 4),
        "2Y 0": round(p_h2_0, 4),
        "2Y 2": round(p_h2_2, 4),
    }

    ht_codes = ("1", "0", "2")
    ht_ft = {
        f"{ht_codes[r]}/{ht_codes[c]}": round(float(htft_aligned[r, c]), 4)
        for r in range(3)
        for c in range(3)
    }

    # 5. Goal Bands & Over/Under (FT, 1H, 2H)
    ft_grid = np.add.outer(np.arange(mat_ft.shape[0]), np.arange(mat_ft.shape[1]))
    goal_bands = {
        "0-1 Gol": round(float(mat_ft[ft_grid <= 1].sum()), 4),
        "2-3 Gol": round(float(mat_ft[(ft_grid >= 2) & (ft_grid <= 3)].sum()), 4),
        "3-5 Gol": round(float(mat_ft[(ft_grid >= 3) & (ft_grid <= 5)].sum()), 4),
        "2-4 Gol": round(float(mat_ft[(ft_grid >= 2) & (ft_grid <= 4)].sum()), 4),
        "4-5 Gol": round(float(mat_ft[(ft_grid >= 4) & (ft_grid <= 5)].sum()), 4),
        "+6 Gol": round(float(mat_ft[ft_grid >= 6].sum()), 4),
    }

    ft_ou: dict[str, float] = {}
    for line in (1.5, 2.5, 3.5, 4.5, 5.5):
        p_ov = float(mat_ft[ft_grid > line].sum())
        ft_ou[f"{line:.1f} Üst"] = round(p_ov, 4)
        ft_ou[f"{line:.1f} Alt"] = round(1.0 - p_ov, 4)

    h1_grid = np.add.outer(np.arange(mat_1h.shape[0]), np.arange(mat_1h.shape[1]))
    ht_ou: dict[str, float] = {}
    for line in (0.5, 1.5, 2.5):
        p_ov = float(mat_1h[h1_grid > line].sum())
        ht_ou[f"İY {line:.1f} Üst"] = round(p_ov, 4)
        ht_ou[f"İY {line:.1f} Alt"] = round(1.0 - p_ov, 4)

    h2_grid = np.add.outer(np.arange(mat_2h.shape[0]), np.arange(mat_2h.shape[1]))
    h2_ou: dict[str, float] = {}
    for line in (0.5, 1.5, 2.5):
        p_ov = float(mat_2h[h2_grid > line].sum())
        h2_ou[f"2Y {line:.1f} Üst"] = round(p_ov, 4)
        h2_ou[f"2Y {line:.1f} Alt"] = round(1.0 - p_ov, 4)

    # 6. BTTS (FT, 1H, 2H, 1H & 2H) read from the SAME raked joint as every other market. (Until 21 Nov the half
    #    BTTS values came from a separate halves_btts quadrature model and disagreed with the joint that
    #    nesine_global / goal_probability price from: e.g. both-halves BTTS 5.68 % vs 5.46 % for 1.6 / 1.1.)
    p_ft_kg = float(mat_ft[1:, 1:].sum())
    p_1h_kg = float(joint[1:, 1:, :, :].sum())
    p_2h_kg = float(mat_2h[1:, 1:].sum())
    p_both_kg = float(joint[1:, 1:, 1:, 1:].sum())
    btts = {
        "KG Var": round(p_ft_kg, 4),
        "KG Yok": round(1.0 - p_ft_kg, 4),
        "1. Yarı KG Var": round(p_1h_kg, 4),
        "1. Yarı KG Yok": round(1.0 - p_1h_kg, 4),
        "2. Yarı KG Var": round(p_2h_kg, 4),
        "2. Yarı KG Yok": round(1.0 - p_2h_kg, 4),
        "1Y ve 2Y KG Var": round(p_both_kg, 4),
        "En Az Bir Devre KG Var": round(p_1h_kg + p_2h_kg - p_both_kg, 4),
    }

    # 7. Popular Combo Markets
    h_idx = np.arange(mat_ft.shape[0])[:, None]
    a_idx = np.arange(mat_ft.shape[1])[None, :]
    ms1_mask = h_idx > a_idx
    ms2_mask = a_idx > h_idx
    kg_yes_mask = (h_idx >= 1) & (a_idx >= 1)
    kg_no_mask = ~kg_yes_mask

    combos = {
        "MS 1 & 1.5 Üst": round(float(mat_ft[ms1_mask & (ft_grid >= 2)].sum()), 4),
        "MS 2 & 1.5 Üst": round(float(mat_ft[ms2_mask & (ft_grid >= 2)].sum()), 4),
        "MS 1 & 2.5 Üst": round(float(mat_ft[ms1_mask & (ft_grid >= 3)].sum()), 4),
        "MS 2 & 2.5 Üst": round(float(mat_ft[ms2_mask & (ft_grid >= 3)].sum()), 4),
        "MS 1 & KG Yok": round(float(mat_ft[ms1_mask & kg_no_mask].sum()), 4),
        "MS 2 & KG Yok": round(float(mat_ft[ms2_mask & kg_no_mask].sum()), 4),
        "2.5 Alt & KG Yok": round(float(mat_ft[(ft_grid <= 2) & kg_no_mask].sum()), 4),
        "2.5 Üst & KG Var": round(float(mat_ft[(ft_grid >= 3) & kg_yes_mask].sum()), 4),
    }

    # 8. Exact Score Ranking, Clusters, and Shannon Score Entropy
    ft_flat = [
        (f"{i}-{j}", float(mat_ft[i, j]))
        for i in range(mat_ft.shape[0])
        for j in range(mat_ft.shape[1])
    ]
    ft_flat.sort(key=lambda x: x[1], reverse=True)
    top_ft_scores = [
        {"score": sc, "prob": round(p, 4), "fair_odds": _safe_fair_odds(p)}
        for sc, p in ft_flat[:8]
    ]

    ht_flat = [
        (f"{i}-{j}", float(mat_1h[i, j]))
        for i in range(mat_1h.shape[0])
        for j in range(mat_1h.shape[1])
    ]
    ht_flat.sort(key=lambda x: x[1], reverse=True)
    top_ht_scores = [
        {"score": sc, "prob": round(p, 4), "fair_odds": _safe_fair_odds(p)}
        for sc, p in ht_flat[:6]
    ]

    p_top2 = float(sum(p for _, p in ft_flat[:2]))
    p_top3 = float(sum(p for _, p in ft_flat[:3]))
    top2_cluster = {
        "scores": [sc for sc, _ in ft_flat[:2]],
        "prob": round(p_top2, 4),
        "fair_odds": _safe_fair_odds(p_top2),
    }
    top3_cluster = {
        "scores": [sc for sc, _ in ft_flat[:3]],
        "prob": round(p_top3, 4),
        "fair_odds": _safe_fair_odds(p_top3),
    }

    nonzero = mat_ft[mat_ft > 1e-12]
    entropy = float(-np.sum(nonzero * np.log(nonzero)))

    exp_ft_h = float(np.sum(h_idx * mat_ft))
    exp_ft_a = float(np.sum(a_idx * mat_ft))
    exp_1h_h = float(np.sum(np.arange(mat_1h.shape[0])[:, None] * mat_1h))
    exp_1h_a = float(np.sum(np.arange(mat_1h.shape[1])[None, :] * mat_1h))
    exp_2h_h = float(np.sum(np.arange(mat_2h.shape[0])[:, None] * mat_2h))
    exp_2h_a = float(np.sum(np.arange(mat_2h.shape[1])[None, :] * mat_2h))

    return OmniMarketBundle(
        mu_home=round(exp_ft_h, 3),
        mu_away=round(exp_ft_a, 3),
        expected_total=round(exp_ft_h + exp_ft_a, 3),
        exp_1h_home=round(exp_1h_h, 3),
        exp_1h_away=round(exp_1h_a, 3),
        exp_1h_total=round(exp_1h_h + exp_1h_a, 3),
        exp_2h_home=round(exp_2h_h, 3),
        exp_2h_away=round(exp_2h_a, 3),
        exp_2h_total=round(exp_2h_h + exp_2h_a, 3),
        ft_1x2=ft_1x2,
        double_chance=double_chance,
        ht_1x2=ht_1x2,
        h2_1x2=h2_1x2,
        ht_ft=ht_ft,
        goal_bands=goal_bands,
        ft_ou=ft_ou,
        ht_ou=ht_ou,
        h2_ou=h2_ou,
        btts=btts,
        combos=combos,
        top_ft_scores=top_ft_scores,
        top_ht_scores=top_ht_scores,
        top2_score_cluster=top2_cluster,
        top3_score_cluster=top3_cluster,
        score_entropy=round(entropy, 4),
        joint=joint,
    )
