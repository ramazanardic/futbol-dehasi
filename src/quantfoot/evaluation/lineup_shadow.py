"""Opt-in, prospective comparison of the existing lineup heuristic. Never a bet signal."""

from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Mapping
from datetime import timedelta
import hashlib
import json
import math

from scipy.stats import skellam

from quantfoot.data.match_results import confirmed_result_scores
from quantfoot.data.fixture_time import fixture_teams, result_matches_fixture
from quantfoot.markets.devig import devig
from quantfoot.evaluation.forecast_timing import aware_timestamp
from quantfoot.markets.match_intelligence import evaluate_match_lineup_shock
from quantfoot.strategy.kupon_modu import is_known_sharp_ref

METHOD = "paired_lineup_poisson_1x2_v1"


def _key(row):
    if not isinstance(row, Mapping):
        return None
    code = str(row.get("code", ""))
    kickoff = aware_timestamp(row.get("kickoff_iso"))
    return (code, kickoff) if code.isascii() and code.isdecimal() and kickoff else None


def _token(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=True).encode()).hexdigest()


def _probs(home, away):
    # Same score model for both arms. The lineup multiplier is the only changed input.
    return [float(skellam.sf(0, home, away)), float(skellam.pmf(0, home, away)),
            float(skellam.cdf(-1, home, away))]


def freeze(match, xi, research, first_seen, observed, now):
    """Capture the first paired estimate, bounded by the actual first observed (not release) time."""
    key = _key(match)
    if not key or match.get("status") != "fiyatlandı" or not isinstance(research, Mapping):
        return None
    code, kickoff = key
    market_at = aware_timestamp(match.get("nesine_captured_utc"))
    generated = aware_timestamp(match.get("analysis_generated_at"))
    if (not market_at or not generated or not market_at <= generated < first_seen <= observed <= now < kickoff
            or first_seen - market_at > timedelta(hours=3)):
        return None
    old_research = match.get("research") or {}
    old_teams = old_research.get("teams") or {}
    if any((old_teams.get(side) or {}).get("lineup_announced") for side in ("home", "away")):
        return None
    event = str(old_research.get("espn_event") or "")
    if not event or str(research.get("espn_event")) != event:
        return None
    if not isinstance(xi, (tuple, list)) or len(xi) != 2:
        return None
    ids = [tuple(map(str, side)) for side in xi]
    if any(len(side) != 11 or len(set(side)) != 11 or not all(side) for side in ids) or set(ids[0]) & set(ids[1]):
        return None
    teams = research.get("teams") or {}
    for side in ("home", "away"):
        data = teams.get(side) or {}
        evidence = data.get("lineup_evidence") or {}
        if (evidence.get("source") != "espn" or str(evidence.get("event_id")) != event
                or evidence.get("current_xi_complete") is not True
                or type(evidence.get("valid_historical_xis")) is not int
                or not 3 <= evidence["valid_historical_xis"] <= 5):
            return None

    members = match.get("reference_members")
    if not isinstance(members, list) or not members:
        return None
    for member in members:
        if not isinstance(member, Mapping) or not isinstance(member.get("source"), str):
            return None
        stamp = aware_timestamp(member.get("at"))
        if not (stamp and timedelta(0) <= market_at - stamp <= timedelta(hours=3)
                and is_known_sharp_ref(member["source"])):
            return None
    mh, ma = match.get("mu_home"), match.get("mu_away")
    if not all(type(v) in (int, float) and .05 <= v <= 10 for v in (mh, ma)):
        return None
    # Only the confirmed ESPN team evidence enters this candidate. Retain the
    # theoretical multipliers as a hypothesis, never as a live adjustment.
    shock = evaluate_match_lineup_shock(mh, ma, {"teams": teams})
    adjusted = [mh, ma] if shock is None else [mh * shock.theoretical_home_mult, ma * shock.theoretical_away_mult]
    return {
        "method": METHOD, "code": code, "kickoff_iso": kickoff.isoformat(),
        "home": match.get("home"), "away": match.get("away"),
        "market_at": market_at.isoformat(), "analysis_generated_at": generated.isoformat(),
        "lineup_first_seen": first_seen.isoformat(),
        "lineup_observed_at": observed.isoformat(), "recorded_at": now.isoformat(),
        "espn_event": event, "lineup_hash": _token([sorted(side) for side in ids]),
        "base_mu": [mh, ma], "lineup_mu": adjusted,
        "base_p": _probs(mh, ma), "lineup_p": _probs(*adjusted),
        "lineup_shift": any(abs(x-y) > 1e-12 for x, y in zip((mh, ma), adjusted)),
    }


def _valid_pair(row, kickoff):
    if row.get("method") != METHOD:
        return False
    times = [aware_timestamp(row.get(k)) for k in ("market_at", "analysis_generated_at", "lineup_first_seen", "lineup_observed_at", "recorded_at")]
    if not all(times) or not times[0] <= times[1] < times[2] <= times[3] <= times[4] < kickoff:
        return False
    if times[2] - times[0] > timedelta(hours=3):
        return False
    for mu_field, p_field in (("base_mu", "base_p"), ("lineup_mu", "lineup_p")):
        mu, p = row.get(mu_field), row.get(p_field)
        if not (isinstance(mu, list) and len(mu) == 2 and all(type(v) in (int, float) and .044 <= v <= 11.2 for v in mu)
                and isinstance(p, list) and len(p) == 3 and all(type(v) in (int, float) and 0 < v < 1 for v in p)
                and all(abs(x-y) <= 1e-9 for x, y in zip(p, _probs(*mu)))):
            return False
    return all(.88 - 1e-10 <= y/x <= 1.12 + 1e-10 for x, y in zip(row["base_mu"], row["lineup_mu"]))


def _market_prob(odds):
    if (not isinstance(odds, list) or len(odds) != 3
            or not all(type(o) in (int, float) and math.isfinite(o) and 1 < o <= 1000 for o in odds)):
        return None
    try:
        out = [float(v) for v in devig(odds, method="power").probabilities]
    except (ArithmeticError, ValueError):
        return None
    return out if all(math.isfinite(v) and 0 < v < 1 for v in out) and abs(sum(out) - 1) <= 1e-8 else None


def _post_market_is_valid(row, kickoff):
    post = row.get("post_market")
    source = post.get("source") if isinstance(post, dict) else None
    if not isinstance(source, str) or "+" in source or not is_known_sharp_ref(source):
        return False
    paired, quote, capture, saved = (aware_timestamp(v) for v in (
        row.get("recorded_at"), post.get("quote_at"), post.get("captured_at"), post.get("recorded_at")))
    if not all((paired, quote, capture, saved)) or not paired <= quote <= capture <= saved < kickoff:
        return False
    if saved - paired > timedelta(minutes=10):
        return False
    rebuilt = _market_prob(post.get("odds"))
    p = post.get("p")
    return (rebuilt is not None and isinstance(p, list) and len(p) == 3
            and all(type(x) in (int, float) and abs(x - y) <= 1e-10 for x, y in zip(p, rebuilt)))


def attach_post_lineup_market(pair, fresh, now):
    """Attach the third arm without altering either of the two existing estimates."""
    key = _key(pair)
    if not key or key != _key(fresh) or fresh.get("status") != "fiyatlandı":
        return None
    teams = fixture_teams(pair.get("home"), pair.get("away"))
    if not teams or teams != fixture_teams(fresh.get("home"), fresh.get("away")):
        return None
    members = fresh.get("ref_1x2_members")
    if not isinstance(members, list) or len(members) != 1 or not isinstance(members[0], Mapping):
        return None
    odds = fresh.get("ref_1x2")
    p = _market_prob(odds)
    if p is None:
        return None
    out = {**pair, "post_market": {"odds": list(odds), "p": p, "source": members[0].get("source"),
           "quote_at": members[0].get("at"), "captured_at": fresh.get("nesine_captured_utc"),
           "recorded_at": now.isoformat()}}
    return out if _valid_pair(pair, key[1]) and _post_market_is_valid(out, key[1]) else None


def score(pairs, results):
    """One earliest, truly paired observation per fixture. Missing final results stay unscored."""
    grouped, outcomes, finals = defaultdict(list), defaultdict(set), defaultdict(list)
    counts = Counter()
    for row in pairs:
        key = _key(row)
        if key and _valid_pair(row, key[1]):
            grouped[key].append(row)
        else:
            counts["invalid_pairs"] += 1
    for row in results:
        key = _key(row)
        stamp = aware_timestamp(row.get("result_observed_at")) if key else None
        value = confirmed_result_scores(row) if key else None
        if key and stamp and stamp > key[1] and value and row.get("status") in ("MS", "FT"):
            outcomes[key].add(value[1])
            if fixture_teams(row.get("home"), row.get("away")):
                finals[key].append(row)
    delta, triple_delta = [], []
    for key, observations in grouped.items():
        earliest = min(aware_timestamp(v["recorded_at"]) for v in observations)
        tied = [v for v in observations if aware_timestamp(v["recorded_at"]) == earliest]
        if len({_token(v) for v in tied}) != 1 or len(outcomes[key]) > 1:
            counts["conflicting_fixtures"] += 1
            continue
        if not outcomes[key]:
            counts["missing_final_result"] += 1
            continue
        h, a = next(iter(outcomes[key]))
        actual = 0 if h > a else 1 if h == a else 2
        base, lineup = tied[0]["base_p"], tied[0]["lineup_p"]
        brier = lambda p: sum((x - (i == actual)) ** 2 for i, x in enumerate(p))
        delta.append((math.log(base[actual]) - math.log(lineup[actual]), brier(lineup) - brier(base)))
        counts["shifted_scored"] += int(base != lineup)
        if (_post_market_is_valid(tied[0], key[1]) and finals[key]
                and all(result_matches_fixture(tied[0], official, require_evidence=True) for official in finals[key])):
            market = tied[0]["post_market"]["p"]
            triple_delta.append((math.log(base[actual]) - math.log(lineup[actual]),
                                 math.log(market[actual]) - math.log(lineup[actual]),
                                 brier(lineup) - brier(market)))
    n = len(delta)
    m = len(triple_delta)
    comparison = {"scored": m, "lineup_minus_base_logloss": math.fsum(x[0] for x in triple_delta) / m if m else None,
                  "lineup_minus_market_logloss": math.fsum(x[1] for x in triple_delta) / m if m else None,
                  "lineup_minus_market_brier": math.fsum(x[2] for x in triple_delta) / m if m else None}
    return {"method": METHOD, "eligible_fixtures": len(grouped), "scored": n, "shifted_scored": counts["shifted_scored"],
            "invalid_pairs": counts["invalid_pairs"], "missing_final_result": counts["missing_final_result"],
            "conflicting_fixtures": counts["conflicting_fixtures"],
            "mean_logloss_delta": math.fsum(x[0] for x in delta)/n if n else None,
            "mean_brier_delta": math.fsum(x[1] for x in delta)/n if n else None,
            "market_comparison": comparison, "promotion_allowed": False, "interpretation": "descriptive_only"}
