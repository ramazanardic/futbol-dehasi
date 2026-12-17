"""Same-game combinations (Bet Builder / Kombine) priced from one coherent model.

Bookmakers price same-game combos from a joint model, not by multiplying leg prices,
because legs within one match are correlated (e.g. "MS 1" and "2.5 Üst" for a strong
favourite).  Following Rana et al. (2026, "ParlayMarket", arXiv:2603.22596), every combo
price here is a marginal of a single joint distribution:

* Goal legs (any name accepted by `goal_markets.goal_event_mask`) are an exact AND over the
  joint goal tensor J[h1, a1, h2, a2].
* "İlk Gol Ev/Dep" and "Son Gol Ev/Dep" use P(team scores first | final score h-a) = h / (h + a),
  exact when both teams' goal intensities share the same time profile.
* Scorer legs ("<oyuncu>: Gol Atar", "...: 2+ Gol", "...: Hat-trick", "...: İlk Golü Atar")
  are priced conditionally on the team's goal count in each joint state by multinomial
  allocation of the team's goals, so "MS 1 & Kane: Gol Atar" is coherent.
* Assist legs are thinned conditionally on team goals, independently of the scorer legs
  (approximation).  Shots / passes / player-card legs are treated as independent of goals.
* Corner legs and card legs are each exact ANDs inside their own joint distributions.
  Corners follow the game state: a trailing side wins more corners, so each team's corners are
  tilted by the final goal difference (`OYUN_DURUMU_KORNER`) while the corner distribution summed
  over goal differences stays exactly the book's.  Card legs stay independent of goals and of corners
  (corr(total yellows, goals) = -0.04, corr(corners, yellows) = -0.04 in 2018+; conditioning cards on
  the result did not improve out-of-sample combos, audit O33).
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product as iproduct
from math import factorial
import re

import numpy as np

from quantfoot.markets.corners_cards import CardDistribution, CornerDistribution
from quantfoot.markets.goal_markets import GoalGrid, goal_event_mask, goal_probability
from quantfoot.markets.goal_timing import GoalTimingModel
from quantfoot.markets.player_markets import PlayerProfile, on_pitch_fraction, price_player_markets

_SCORER_MIN = {"Gol Atar": 1, "2+ Gol": 2, "Hat-trick": 3}

# Final goal difference (home - away, clipped to -3..+3) -> mean multiplier of (home, away) corners against
# the pre-match expectation (same league, same 1X2 strength bin). Estimated on matches.csv 2018-07..2023-06
# (25.471 matches); the 2023-07+ test reproduces it (home at -1: 1.068 vs 1.096, at +2: 0.920 vs 0.915).
# Out of sample (2023-07+, 6.000 matches) seven of eight result x corner combinations improve,
# e.g. "MS 1 & Korner 1" log-loss -0.00155 [-0.00277, -0.00033], "MS 2 & Dep Korner 4.5 Üst" -0.00194.
OYUN_DURUMU_KORNER = (
    (1.005, 1.068, 1.070, 1.036, 0.945, 0.920, 0.929),
    (0.930, 0.917, 0.949, 1.000, 1.059, 1.057, 1.002),
)
_GD_MIN, _GD_MAX = -3, 3


def _egik(log_pmf: np.ndarray, ch: np.ndarray, ca: np.ndarray, hedef_h: float, hedef_a: float) -> np.ndarray:
    """Exponential tilt of a (home, away) pmf so the means become ``hedef_h`` and ``hedef_a``."""
    th = ta = 0.0
    for _ in range(60):
        z = log_pmf + th * ch + ta * ca
        w = np.exp(z - z.max())
        w /= w.sum()
        eh, ea = float((w * ch).sum()), float((w * ca).sum())
        if abs(eh - hedef_h) < 1e-9 and abs(ea - hedef_a) < 1e-9:
            break
        th = float(np.clip(th + 0.7 * np.log(hedef_h / max(eh, 1e-12)), -1.0, 1.0))
        ta = float(np.clip(ta + 0.7 * np.log(hedef_a / max(ea, 1e-12)), -1.0, 1.0))
    return w


def oyun_durumu_korner(pmf: np.ndarray, p_gd: np.ndarray) -> np.ndarray:
    """Corner pmf conditional on each final goal difference -3..+3, shape (7, H, A).

    ``p_gd`` is the match's probability of each goal difference. The tilted tables are raked so that
    ``sum_v p_gd[v] * out[v]`` equals ``pmf`` exactly: a corner leg alone keeps the book's price."""
    p_gd = np.asarray(p_gd, float)
    ch, ca = np.indices(pmf.shape)
    log_pmf = np.log(np.maximum(pmf, 1e-300))
    mh, ma = (np.asarray(m, float) for m in OYUN_DURUMU_KORNER)
    eh0, ea0 = float((pmf * ch).sum()), float((pmf * ca).sum())
    mh, ma = mh / float(p_gd @ mh), ma / float(p_gd @ ma)  # the mixture keeps the expected corners
    out = np.stack([_egik(log_pmf, ch, ca, eh0 * mh[v], ea0 * ma[v]) for v in range(len(p_gd))])
    var = p_gd > 0
    for _ in range(50):
        mix = np.tensordot(p_gd, out, axes=1)
        out *= np.divide(pmf, mix, out=np.zeros_like(pmf), where=mix > 0)[None]
        out[var] /= out[var].sum(axis=(1, 2), keepdims=True)
        if np.abs(np.tensordot(p_gd, out, axes=1) - pmf).max() < 1e-12:
            break
    return out


@dataclass(frozen=True)
class BetBuilderQuote:
    """Fair price of a same-game combination."""

    selections: tuple[str, ...]
    probability: float
    fair_odds: float
    independent_product: float  # what naive multiplication of the legs would give
    correlation_ratio: float    # probability / independent_product (>1: legs reinforce each other)
    offered_odds: float | None = None
    ev: float | None = None


def _multinomial_condition(k: int, conds: list[tuple[float, int]]) -> float:
    """P(each listed player i scores >= n_i of k team goals), goals allocated with probs q_i."""
    if not conds:
        return 1.0
    qs = [q for q, _ in conds]
    share = sum(qs)
    if not all(np.isfinite(q) and 0.0 <= q <= 1.0 for q in qs) or share > 1.0 + 1e-12:
        raise ValueError("Bir takımın golcü olasılık payları toplamı 1'i aşamaz.")
    rest = max(0.0, 1.0 - share)
    need = [n for _, n in conds]
    if sum(need) > k:
        return 0.0
    total = 0.0
    for alloc in iproduct(*[range(n, k + 1) for n in need]):
        used = sum(alloc)
        if used > k:
            continue
        coef = factorial(k) / (np.prod([factorial(x) for x in alloc]) * factorial(k - used))
        total += coef * np.prod([q**x for q, x in zip(qs, alloc)]) * rest ** (k - used)
    return float(total)


def goal_order_share(g: GoalGrid, which: str, team: str) -> np.ndarray:
    """P(`team` scores the match's first ('İlk') / last ('Son') goal | joint state), goals exchangeable WITHIN a half.

    The first goal is in the first half whenever the first half had one (the last goal in the second half whenever
    it had one). Until 21 Nov the share was taken from full-time totals (h / (h + a)), which is wrong for
    same-match combinations: 1H 0-1 then 2H 2-0 gave 'İlk Gol Ev' weight 2/3 although the away side scored first."""
    own1, own2 = (g.h1, g.h2) if team == "Ev" else (g.a1, g.a2)
    t1, t2 = (g.h1 + g.a1).astype(float), (g.h2 + g.a2).astype(float)
    s1 = np.divide(own1, t1, out=np.zeros_like(t1), where=t1 > 0)
    s2 = np.divide(own2, t2, out=np.zeros_like(t2), where=t2 > 0)
    if which == "İlk":
        return np.where(t1 > 0, s1, s2)
    return np.where(t2 > 0, s2, s1)


def price_bet_builder(
    selections: list[str],
    joint: np.ndarray,
    players: dict[str, PlayerProfile] | None = None,
    corners: CornerDistribution | None = None,
    cards: CardDistribution | None = None,
    timing: GoalTimingModel | None = None,
    offered_odds: float | None = None,
) -> BetBuilderQuote:
    """Price an AND-combination of selections from one match."""
    selections = list(dict.fromkeys(sel.strip() for sel in selections))
    if not selections or not all(selections):
        raise ValueError("En az bir seçim gerekli.")
    players = players or {}
    timing = timing or GoalTimingModel.from_joint(joint)
    g = GoalGrid(joint)
    weight = g.p.copy()
    singles: list[float] = []
    corner_legs: list[str] = []
    card_legs: list[str] = []
    indep_factor = 1.0
    scorer_conds: dict[str, dict[str, tuple[float, int]]] = {"Ev": {}, "Dep": {}}
    timing_conds: dict[str, tuple[str, str | None]] = {}
    incompatible = False

    def add_timing(phase, team, name=None):
        nonlocal incompatible
        prior = timing_conds.get(phase)
        if prior and (prior[0] != team or (prior[1] and name and prior[1] != name)):
            incompatible = True
        elif not prior or name:
            timing_conds[phase] = (team, name)

    assist_conds: dict[str, dict[str, float]] = {"Ev": {}, "Dep": {}}
    goal_or_assist: dict[str, dict[str, float]] = {"Ev": {}, "Dep": {}}
    player_book: dict[str, dict[str, float]] | None = None

    for raw in selections:
        sel = raw.strip()
        m = re.fullmatch(r"(.+?): (.+)", sel)
        if m:
            name, prop = m.group(1).strip(), m.group(2).strip()
            if name not in players:
                raise KeyError(f"Oyuncu profili yok: {name!r}")
            pl = players[name]
            if player_book is None:
                player_book = price_player_markets(joint, list(players.values()), timing)
            if prop not in player_book[name]:
                raise KeyError(f"Bilinmeyen oyuncu pazarı: {prop!r}")
            singles.append(player_book[name][prop])
            q = pl.goal_share * on_pitch_fraction(pl, timing)
            if prop in _SCORER_MIN:
                previous = scorer_conds[pl.team].get(name, (q, 0))
                scorer_conds[pl.team][name] = (q, max(previous[1], _SCORER_MIN[prop]))
            elif prop == "İlk Golü Atar":
                add_timing("İlk", pl.team, name)
            elif prop == "Son Golü Atar":
                add_timing("Son", pl.team, name)
            elif prop == "Asist Yapar":
                assist_conds[pl.team][name] = pl.assist_share * on_pitch_fraction(pl, timing)
            elif prop == "Gol veya Asist":  # depends on the team's goal count, like the single market
                goal_or_assist[pl.team][name] = min(1.0, q + pl.assist_share * on_pitch_fraction(pl, timing))
            else:  # shots / passes / player cards: independent of the score
                indep_factor *= player_book[name][prop]
            continue
        m = re.fullmatch(r"(İlk|Son) Gol (Ev|Dep)", sel)
        if m:
            add_timing(m.group(1), m.group(2))
            singles.append(float(timing.markets()[f"{m.group(1)} Golü Atan Takım"][sel]))
            continue
        if "Korner" in sel:
            if corners is None:
                raise ValueError("Korner seçimi için CornerDistribution gerekli.")
            corner_legs.append(sel)
            singles.append(corners.prob(sel))
            continue
        if "Kart" in sel:
            if cards is None:
                raise ValueError("Kart seçimi için CardDistribution gerekli.")
            card_legs.append(sel)
            singles.append(cards.prob(sel))
            continue
        weight = weight * goal_event_mask(sel, g)
        singles.append(goal_probability(sel, joint))

    if set(timing_conds) == {"İlk", "Son"}:
        raise ValueError("İlk ve son golün ortak sırası bu modelde doğrulanmış değil.")
    if timing_conds and any(scorer_conds.values()):
        raise ValueError("Zamanlı golcü ile gol adedi ortak olayı bu modelde doğrulanmış değil.")
    for phase, (team, player) in timing_conds.items():
        share = 1.0
        if player:
            # The player's share of the team's first/last goals, taken from the single market so a late
            # substitute is limited to the minutes he is actually on the pitch.
            bins = timing.first_goal_team_bins(team) if phase == "İlk" else timing.last_goal_team_bins(team)
            team_p = float(bins.sum())
            share = player_book[player][f"{phase} Golü Atar"] / team_p if team_p > 0 else 0.0
        weight *= goal_order_share(g, phase, team) * share
    if incompatible:
        weight.fill(0.0)

    # A scorer (including a named first/last scorer) or an assister
    # has already satisfied the broader goal-or-assist condition.
    timed_scorers = {p for _, p in timing_conds.values() if p is not None}
    # Scorer / assist conditions depend on the team's goal count in each joint state.
    for team, goals in (("Ev", g.fh), ("Dep", g.fa)):
        covered = scorer_conds[team].keys() | assist_conds[team].keys() | timed_scorers
        assist_q = list(assist_conds[team].values())
        assist_q.extend(q for name, q in goal_or_assist[team].items() if name not in covered)
        if scorer_conds[team] or assist_q:
            kmax = int(goals.max())
            table = np.ones(kmax + 1)
            for k in range(kmax + 1):
                table[k] = _multinomial_condition(k, list(scorer_conds[team].values()))
                for qa in assist_q:
                    table[k] *= 1.0 - (1.0 - qa) ** k
            weight = weight * table[goals]

    if corner_legs:
        mask = np.ones_like(corners.pmf, dtype=bool)
        for leg in corner_legs:
            mask &= corners.event_mask(leg)
        gd = np.clip(g.fh - g.fa, _GD_MIN, _GD_MAX) - _GD_MIN
        p_gd = np.bincount(gd.ravel(), g.p.ravel(), minlength=_GD_MAX - _GD_MIN + 1)
        by_gd = oyun_durumu_korner(corners.pmf, p_gd)[:, mask].sum(axis=1)
        weight = weight * by_gd[gd]
    prob = float(weight.sum()) * indep_factor
    if card_legs:
        mask = np.ones_like(cards.pmf, dtype=bool)
        for leg in card_legs:
            mask &= cards.event_mask(leg)
        prob *= float(cards.pmf[mask].sum())

    indep = float(np.prod(singles))
    return BetBuilderQuote(
        selections=tuple(selections),
        probability=prob,
        fair_odds=float("inf") if prob <= 1e-12 else 1.0 / prob,
        independent_product=indep,
        correlation_ratio=prob / indep if indep > 0 else float("nan"),
        offered_odds=offered_odds,
        ev=None if offered_odds is None else prob * offered_odds - 1.0,
    )
