"""Prematch attacking replacement experiment; never used by the live engine."""
from __future__ import annotations

import math

from scipy.stats import poisson, skellam

from quantfoot.evaluation.forecast_timing import aware_timestamp

MIN_MINUTES = 450
MAX_SHIFT = 0.12
ROLE = {"forward", "winger", "attacking_midfield"}


def _number(x, lo, hi):
    return type(x) in (int, float) and math.isfinite(x) and lo <= x <= hi


def attacking_replacement(data, *, decision, goal_rates):
    """Conservative linear sensitivity; observed player rates are not causal effects.

    Each side's one explicitly evidenced absence and actual starter is compared at
    equal expected minutes. Defensive/keeping effects are deliberately unestimated.
    """
    decision = aware_timestamp(decision)
    if not isinstance(data, dict) or not decision or data.get("status") != "official":
        return None
    published, observed = (aware_timestamp(data.get(k)) for k in ("published_at", "observed_at"))
    url = data.get("url")
    if not published or not observed or not published <= observed <= decision or not (
        isinstance(url, str) and url.startswith("https://")
    ):
        return None
    if (not isinstance(goal_rates, (list, tuple)) or len(goal_rates) != 2
            or not all(_number(x, .05, 10) for x in goal_rates)):
        return None
    comparison = []
    for i, side in enumerate(("home", "away")):
        item = data.get(side + "_replacement")
        if item is None:
            continue
        if not isinstance(item, dict):
            return None
        a, b = item.get("absent"), item.get("replacement")
        lineup = item.get("starter_ids")
        exp = item.get("expected_minutes")
        if (not isinstance(a, dict) or not isinstance(b, dict)
                or not _number(exp, 1, 90) or not isinstance(lineup, list)
                or len(lineup) != 11 or not all(isinstance(k, str) and k for k in lineup)
                or len(set(lineup)) != 11 or a.get("id") in lineup or b.get("id") not in lineup
                or not isinstance(a.get("role"), str) or a.get("role") not in ROLE or b.get("role") != a.get("role")):
            return None
        for player in (a, b):
            pa = aware_timestamp(player.get("available_at"))
            if (not isinstance(player.get("id"), str) or not player["id"]
                    or not pa or pa > decision or not _number(player.get("minutes"), MIN_MINUTES, 20000)
                    or not _number(player.get("npxg_per90"), 0, 3)):
                return None
        support = min(a["minutes"], b["minutes"])
        raw = (b["npxg_per90"] - a["npxg_per90"]) * (exp / 90) * support / (support + 900)
        delta = max(-MAX_SHIFT * goal_rates[i], min(MAX_SHIFT * goal_rates[i], raw))
        comparison.append((i, delta, {"side": side, "absent_id": a["id"], "starter_id": b["id"],
                                      "delta_goals": delta, "minutes_support": support}))
    if not comparison:
        return None
    adj = list(goal_rates)
    for i, delta, _ in comparison:
        adj[i] += delta
    h, a = adj
    ou = float(poisson.sf(2, h + a))
    kg = -math.expm1(-h) * -math.expm1(-a)
    return {
        "method": "attacking_role_npxg_sensitivity_unvalidated",
        "evidence": {"url": url, "published_at": published.isoformat(), "observed_at": observed.isoformat(),
                     "changes": [meta for _, _, meta in comparison]},
        "markets": {"ft_1x2": [float(skellam.sf(0, h, a)), float(skellam.pmf(0, h, a)),
                               float(skellam.cdf(-1, h, a))],
                    "ft_ou_2_5": [ou, 1 - ou], "ft_btts": [kg, 1 - kg]},
    }
