"""Versioned, research-only pre-match receipts. No production or betting side effects."""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import timedelta
import math
import re

from scipy.optimize import linprog
from scipy.stats import poisson

from quantfoot.data.fixture_time import fixture_teams, result_matches_fixture
from quantfoot.evaluation.forecast_timing import aware_timestamp
from quantfoot.evaluation.goal_triplet import LABELS, _current, _market
from quantfoot.evaluation.matchday_triplet import VERIFIED_LEAGUES, _final, fingerprint, fixture, probs
from quantfoot.evaluation.v35_ablation import ArchiveAblation, paired_report
from quantfoot.evaluation.v35_replacement import attacking_replacement
from quantfoot.markets.devig import devig
from quantfoot.strategy.kupon_modu import is_known_sharp_ref

METHOD = "v35_research_snapshots_v1"
WINDOWS = {"t24": timedelta(hours=24), "t60": timedelta(hours=1)}
MAX_AGE = timedelta(minutes=15)
CORE = ("ft_1x2", "ft_ou_2_5", "ft_btts")
ARMS = ("football", "market", "combined")
FOOTBALL_WEIGHT = 0.25


def cut_for(kickoff, captured, window):
    """First/last observations may differ; do not relabel a late run as a fixed cutoff."""
    if window not in WINDOWS:
        raise ValueError("unknown snapshot window")
    cutoff = kickoff - WINDOWS[window]
    return cutoff if cutoff - MAX_AGE <= captured <= cutoff else None


def research_market_gate(market):
    """This release has no validated, dedicated side-market research model."""
    if market in CORE:
        return None
    return {"p": None, "status": "veri yok", "reason": "dedicated_market_evidence_not_validated"}


def _side(value):
    return [float(value), 1.0 - float(value)] if value is not None and 0 < value < 1 else None


def _vector(p, n):
    return (isinstance(p, list) and len(p) == n
            and all(type(v) in (int, float) and math.isfinite(v) and 0 < v < 1 for v in p)
            and abs(math.fsum(p) - 1) < 1e-6)


def _paired_market_vectors_fit(p):
    """Check whether all core marginals can share one nonnegative score distribution.

    A 0..4 grid contains representatives of every event partition for these markets.
    Its feasibility tells us about the partition only, not about correct-score prices.
    """
    rows = [[1.0] * 25]
    for predicate in (lambda h, a: h > a, lambda h, a: h == a,
                      lambda h, a: h + a > 2, lambda h, a: h > 0 and a > 0):
        rows.append([float(predicate(h, a)) for h in range(5) for a in range(5)])
    target = [1, *p["ft_1x2"][:2], p["ft_ou_2_5"][0], p["ft_btts"][0]]
    return bool(linprog([0.] * 25, A_eq=rows, b_eq=target, bounds=(0, None), method="highs").success)


def _source_url(url):
    return isinstance(url, str) and url.startswith("https://") and len(url) <= 2048


def _evidence(row, match, now):
    if not row or fixture(row) != fixture(match):
        return None
    observed = aware_timestamp(row.get("observed_at"))
    if (row.get("status") != "scheduled" or not _source_url(row.get("url"))
            or not observed or observed > now
            or fixture_teams(row.get("home"), row.get("away")) != fixture_teams(match.get("home"), match.get("away"))):
        return None
    return {"url": row["url"], "observed_at": observed.isoformat()}


def _archive(history, match, now, ko):
    base, reason = history.probe(match["home"], match["away"], decision=now, kickoff=ko,
                                 bulletin_league=match.get("league"))
    tournament = match.get("league")
    expected_league = VERIFIED_LEAGUES.get(tournament, (tournament, None))[0] if isinstance(tournament, str) else None
    if not base or not probs(base.get("p")):
        return {}, {}, reason or "history_unavailable"
    if not expected_league or base.get("competition") != expected_league:
        return {}, {}, "archive_competition_not_verified"
    h, a = base["goal_rates"]
    return ({"ft_1x2": probs(base["p"]), "ft_ou_2_5": _side(poisson.sf(2, h + a)),
             "ft_btts": _side(-math.expm1(-h) * -math.expm1(-a))},
            {k: v for k, v in base.items() if k != "p"}, None)


def _current_1x2(match, generated, now):
    captured = aware_timestamp(match.get("nesine_captured_utc"))
    if not captured or not captured <= generated or not timedelta() <= now - captured <= MAX_AGE:
        return None
    members = match.get("ref_1x2_members")
    if not members and match.get("price_tier") != "dusuk_guven":
        return None
    if members:
        if not isinstance(members, list):
            return None
        for member in members:
            at = aware_timestamp(member.get("at")) if isinstance(member, dict) else None
            if not at or at > generated or now - at > MAX_AGE:
                return None
    return probs(match.get("fair_1x2"))


def _market_1x2(match, generated, now):
    members = match.get("ref_1x2_members")
    if not isinstance(members, list) or len(members) != 1 or not isinstance(members[0], dict):
        return None, None
    member = members[0]
    source, at = member.get("source"), aware_timestamp(member.get("at"))
    odds = match.get("ref_1x2")
    if (not isinstance(source, str) or "+" in source or not is_known_sharp_ref(source)
            or not at or at > generated or not timedelta() <= now - at <= MAX_AGE
            or not isinstance(odds, (tuple, list)) or len(odds) != 3
            or not all(type(v) in (int, float) and math.isfinite(v) and 1 < v <= 1000 for v in odds)):
        return None, None
    p = probs(devig(odds, method="power").probabilities.tolist())
    return p, {"source": source, "quote_at": at.isoformat(), "odds": list(odds), "method": "power"} if p else None


def _index(rows):
    groups = defaultdict(list)
    for row in rows:
        f = fixture(row)
        if f is not None:
            groups[f].append(row)
    return groups


def capture(matches, fixture_evidence, odds_evidence, history, *, now, generated, revision, window, xg_rows=(), lineup_rows=()):
    now, generated = aware_timestamp(now), aware_timestamp(generated)
    if (window not in WINDOWS or now is None or generated is None
            or not timedelta() <= now - generated <= MAX_AGE or not isinstance(revision, str)
            or not re.fullmatch(r"[a-f0-9]{40}", revision)):
        raise ValueError("fresh analysis, explicit timezone, revision and v35 window required")
    fixtures, quotes = _index(fixture_evidence), _index(odds_evidence)
    proof_versions = Counter(f[0] for f in fixtures)
    variants = ArchiveAblation(history, xg_rows=xg_rows)
    lineups = _index(lineup_rows)
    duplicate_codes = Counter(str(m.get("code")) for m in matches if isinstance(m, dict))
    records, counts = [], Counter()
    for match in matches:
        counts["input_rows"] += 1
        f = fixture(match)
        if not f or duplicate_codes[f[0]] != 1:
            counts["identity_unverified"] += 1
            continue
        code, ko = f
        cutoff = cut_for(ko, now, window)
        if cutoff is None:
            counts["outside_window" if now < ko else "already_started"] += 1
            continue
        proof = _evidence(fixtures[f][0], match, now) if len(fixtures[f]) == 1 and proof_versions[code] == 1 else None
        if not proof:
            counts["fixture_evidence_missing_or_conflicting"] += 1
        football, provenance, why = _archive(history, match, now, ko) if proof else ({}, {}, "fixture_unverified")
        staged = (variants.predict(match["home"], match["away"], decision=now, kickoff=ko,
                                   bulletin_league=match.get("league")) if proof else None)
        lineup_rows_for_match = [q for q in lineups[f]
                                 if fixture_teams(q.get("home"), q.get("away")) ==
                                 fixture_teams(match["home"], match["away"])]
        lineup = (attacking_replacement(lineup_rows_for_match[0], decision=now,
                                        goal_rates=provenance.get("goal_rates"))
                  if proof and window == "t60" and len(lineup_rows_for_match) == 1 else None)
        market, current, evidence = {}, {}, {}
        if proof:
            market[CORE[0]], evidence[CORE[0]] = _market_1x2(match, generated, now)
            current[CORE[0]] = _current_1x2(match, generated, now)
            for name, labels in LABELS.items():
                if not match.get("goal_constraint_error") and match.get("derivatives_priced") is not False:
                    current[name] = _side(_current(match, labels, generated, now))
                same = [q for q in quotes[f] if q.get("market") == name
                        and fixture_teams(q.get("home"), q.get("away")) == fixture_teams(match["home"], match["away"])]
                if len(same) == 1:
                    q = same[0]
                    market[name] = _side(_market(q, generated, now))
                    if market[name]:
                        evidence[name] = {k: q[k] for k in ("source", "quote_at", "captured_at", "odds", "origin")}
        full_market = all(market.get(k) for k in CORE)
        coherent_market = full_market and _paired_market_vectors_fit(market)
        if full_market and not coherent_market:
            counts["market_marginals_incompatible"] += 1
        for name in CORE:
            fp, mp, cp = football.get(name), market.get(name), current.get(name)
            n = 3 if name == CORE[0] else 2
            fp = fp if _vector(fp, n) else None
            mix = ([FOOTBALL_WEIGHT * x + (1.0 - FOOTBALL_WEIGHT) * y for x, y in zip(fp, mp)]
                   if fp and mp and coherent_market else None)
            reasons = []
            if not proof:
                reasons.append("fixture_unverified")
            if fp is None:
                reasons.append(why or "football_unavailable")
            if mp is None:
                reasons.append("fresh_direct_market_unavailable")
            if not coherent_market:
                reasons.append("incompatible_market_marginals" if full_market else "incomplete_core_market")
            if mix is not None:
                counts["complete_arms"] += 1
            else:
                counts["incomplete_arms"] += 1
            key = "1x2" if name == CORE[0] else name
            stages = {stage: values.get(key) for stage, values in (staged or {}).get("markets", {}).items()}
            if name == CORE[0]:
                stages.update((staged or {}).get("stages", {}))
            if lineup:
                stages["lineup_replacement"] = lineup["markets"][name]
            if fp:
                stages.setdefault("archive_poisson", fp)
            row = {"code": code, "home": match["home"], "away": match["away"], "league": match.get("league"),
                   "kickoff_iso": ko.isoformat(), "recorded_at": now.isoformat(), "cutoff_at": cutoff.isoformat(),
                   "model_generated_at": generated.isoformat(), "revision": revision, "window": window,
                   "market": name, "p": {"football": fp, "market": mp, "combined": mix, "current_model": cp},
                   "quality": {"fixture": proof, "market": evidence.get(name),
                               "current_source": match.get("reference") if cp else None,
                               "current_tier": match.get("price_tier") if cp else None,
                               "lineup": lineup["evidence"] if lineup else "no_qualified_official_replacement_evidence",
                               "missing": reasons}, "history": provenance,
                   "stages": stages, "stage_training": {k: v for k, v in (staged or {}).items() if k not in {"stages", "markets"}},
                   "combined_method": "fixed_market_and_score_model_mix_not_calibrated"}
            records.append({**row, "sha256": fingerprint(row)})
    return {"method": METHOD, "counts": dict(counts), "records": records, "promotion_allowed": False}


def _verified(row):
    f = fixture(row)
    if not f or row.get("market") not in CORE or row.get("window") not in WINDOWS:
        return False
    ts, generated = (aware_timestamp(row.get(k)) for k in ("recorded_at", "model_generated_at"))
    if ts is None or generated is None or not timedelta() <= ts - generated <= MAX_AGE:
        return False
    cut = cut_for(f[1], ts, row["window"])
    return (cut is not None and cut == aware_timestamp(row.get("cutoff_at"))
            and row.get("sha256") == fingerprint({k: v for k, v in row.items() if k != "sha256"}))


def _outcome(name, score):
    h, a = score
    return ((0 if h > a else 1 if h == a else 2) if name == CORE[0]
            else int(not (h + a > 2 if name == CORE[1] else h > 0 and a > 0)))


def _metrics(vectors):
    n = len(vectors)
    if not n:
        return {"n": 0, "brier": None, "log_loss": None, "calibration": []}
    cal = []
    for j in range(5):
        z = [(p, v) for vector, y in vectors for i, p in enumerate(vector)
             if j == min(4, math.floor(5 * p)) for v in [i == y]]
        cal.append({"range": [j / 5, (j + 1) / 5], "n": len(z),
                    "mean_probability": math.fsum(p for p, _ in z) / len(z) if z else None,
                    "observed_rate": sum(v for _, v in z) / len(z) if z else None})
    return {"n": n, "brier": math.fsum(sum((p - (i == y)) ** 2 for i, p in enumerate(vector))
                                      for vector, y in vectors) / n,
            "log_loss": math.fsum(-math.log(vector[y]) for vector, y in vectors) / n, "calibration": cal}


def report(records, results):
    group, resolved, counts = defaultdict(list), _index(results), Counter()
    for r in records:
        if _verified(r):
            f = fixture(r)
            group[(*f, r["window"], r["market"])].append(r)
        else:
            counts["invalid_record"] += 1
    out, measured_stages = {}, []
    for (code, ko, window, market), rows in group.items():
        score_group = out.setdefault(window + "/" + market, {"counts": Counter(), "paired": [], "against_current": []})
        c = score_group["counts"]
        by_team = {fixture_teams(r["home"], r["away"]) for r in rows}
        first_at = min(aware_timestamp(r["recorded_at"]) for r in rows)
        first = {r["sha256"]: r for r in rows if aware_timestamp(r["recorded_at"]) == first_at}
        if len(by_team) != 1 or len(first) != 1:
            c["conflicting_receipt"] += 1
            continue
        row, = first.values()
        p = row.get("p") or {}
        size = 3 if market == CORE[0] else 2
        finals = {x for r in resolved[(code, ko)] if result_matches_fixture(row, r, require_evidence=True)
                  if (x := _final(r, ko)) is not None}
        if len(finals) != 1:
            c["missing_or_conflicting_result"] += 1
            continue
        y = _outcome(market, next(iter(finals)))
        measured_stages.append({"window": window, "market": "1x2" if market == CORE[0] else market,
                                "outcome": y, "fixture_id": f"{code}|{ko.isoformat()}",
                                "p": {**(row.get("stages") or {}), "combined": p.get("combined"),
                                      "current_model": p.get("current_model"), "sharp_market": p.get("market")}})
        if not all(_vector(p.get(k), size) for k in ARMS):
            c["incomplete_arms"] += 1
            continue
        score_group["paired"].append((p, y))
        c["combined_same_as_market"] += int(all(abs(a - b) <= .0001 for a, b in zip(p["combined"], p["market"])))
        if _vector(p.get("current_model"), size):
            score_group["against_current"].append((p, y))
    for g in out.values():
        paired = g.pop("paired")
        current = g.pop("against_current")
        g["metrics"] = {k: _metrics([(p[k], y) for p, y in paired]) for k in ARMS}
        g["matched_current_comparison"] = {k: _metrics([(p[k], y) for p, y in current])
                                           for k in (*ARMS, "current_model")}
    return {"method": METHOD, "coverage": dict(counts), "groups": out, "ablation": paired_report(measured_stages), "promotion_allowed": False}
