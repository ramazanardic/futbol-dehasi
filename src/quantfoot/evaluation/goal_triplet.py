"""Research-only full-time O/U 2.5 and BTTS benchmarks with separate direct market evidence."""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import timedelta
import math
import re

from scipy.stats import poisson

from quantfoot.data.fixture_time import fixture_teams, result_matches_fixture
from quantfoot.evaluation.forecast_timing import aware_timestamp
from quantfoot.evaluation.matchday_triplet import ARMS, _final, fingerprint, fixture
from quantfoot.markets.devig import devig
from quantfoot.strategy.kupon_modu import is_known_sharp_ref

METHOD = "score_only_poisson_goals_three_way_v1"
LABELS = {"ft_ou_2_5": ("2.5 Üst", "2.5 Alt"), "ft_btts": ("KG Var", "KG Yok")}
WINDOW = timedelta(minutes=15)


def _prob(p):
    return type(p) in (int, float) and math.isfinite(p) and 0 < p < 1


def _source(s):
    return isinstance(s, str) and "+" not in s and is_known_sharp_ref(s)


def _market(quote, generated, now):
    """Both sides of the same direct 90-minute market, from one provider, in fixed order."""
    source = quote.get("source")
    at = aware_timestamp(quote.get("quote_at"))
    cap = aware_timestamp(quote.get("captured_at"))
    odds = quote.get("odds")
    if (quote.get("origin") != "direct_two_way" or not _source(source)
            or not at or not cap or not at <= cap <= now
            or not timedelta() <= now - at <= WINDOW or abs(at - generated) > WINDOW
            or not isinstance(odds, list) or len(odds) != 2
            or not all(type(o) in (int, float) and math.isfinite(o) and 1 < o <= 1000 for o in odds)):
        return None
    p = float(devig(odds, method="power").probabilities[0])
    return p if _prob(p) else None


def _current(match, labels, generated, now):
    pair = []
    for label in labels:
        r = [x for x in (match.get("selections") or []) if isinstance(x, dict) and x.get("name") == label]
        if len(r) != 1 or not _prob(r[0].get("fair_prob")):
            return None
        sources = r[0].get("reference_members")
        if not isinstance(sources, list) or not sources:
            return None
        for q in sources:
            at = aware_timestamp(q.get("at")) if isinstance(q, dict) else None
            if not at or not at <= generated or not timedelta() <= now - at <= WINDOW:
                return None
        pair.append(r[0]["fair_prob"])
    return pair[0] / sum(pair) if abs(sum(pair) - 1) <= .001 else None


def freeze_goals(matches, quotes, history, *, now, generated, revision):
    if (not aware_timestamp(now) or not aware_timestamp(generated) or not timedelta() <= now-generated <= WINDOW
            or not isinstance(revision, str) or not re.fullmatch(r"[a-f0-9]{40}", revision)):
        raise ValueError("Fresh analysis and explicit model revision required")
    index = defaultdict(list)
    for q in quotes:
        f = fixture(q)
        if f and q.get("market") in LABELS:
            index[(f, q["market"])].append(q)
    out, counts = [], {k: Counter() for k in LABELS}
    codes = Counter(str(x.get("code")) for x in matches if isinstance(x, dict))
    for match in matches:
        f = fixture(match)
        if not f or codes[f[0]] != 1 or now >= f[1]:
            for count in counts.values():
                count["late_or_identity_unverified"] += 1
            continue
        archive = None
        for market, labels in LABELS.items():
            c = counts[market]
            c["fixtures_seen"] += 1
            if match.get("status") != "fiyatlandı" or match.get("goal_constraint_error") or match.get("derivatives_priced") is False:
                c["current_unverified"] += 1
                continue
            found = index[(f, market)]
            if (len(found) != 1 or fixture_teams(found[0].get("home"), found[0].get("away"))
                    != fixture_teams(match.get("home"), match.get("away"))):
                c["market_unverified"] += 1
                continue
            quote, = found
            p_market = _market(quote, generated, now)
            if p_market is None:
                c["market_unverified"] += 1
                continue
            p_current = _current(match, labels, generated, now)
            if p_current is None:
                c["current_unverified"] += 1
                continue
            if archive is None:
                archive = history.predict(match["home"], match["away"], decision=now, kickoff=f[1]) or {}
            if not archive:
                c["history_unavailable"] += 1
                continue
            h, a = archive["goal_rates"]
            p_archive = (float(poisson.sf(2, h + a)) if market == "ft_ou_2_5"
                         else -math.expm1(-h) * -math.expm1(-a))
            if not _prob(p_archive):
                c["history_unavailable"] += 1
                continue
            evidence = {k: quote[k] for k in ("origin", "source", "quote_at", "captured_at", "odds")}
            row = {"code": f[0], "home": match["home"], "away": match["away"], "kickoff_iso": f[1].isoformat(),
                   "recorded_at": now.isoformat(), "model_generated_at": generated.isoformat(),
                   "revision": revision, "market": market, "market_evidence": evidence,
                   "history": {k: v for k, v in archive.items() if k != "p"},
                   "p": dict(zip(ARMS, (p_archive, p_current, p_market)))}
            out.append({**row, "sha256": fingerprint(row)})
            c["captured"] += 1
    return {"method": METHOD, "counts": {k: dict(v) for k, v in counts.items()}, "records": out,
            "promotion_allowed": False}


def goal_scorecard(records, results):
    eligible, official = defaultdict(list), defaultdict(list)
    counts = {k: Counter() for k in LABELS}
    for row in records:
        f = fixture(row)
        scope = row.get("market") if f else None
        if scope not in LABELS:
            continue
        now, built = (aware_timestamp(row.get(k)) for k in ("recorded_at", "model_generated_at"))
        p = row.get("p")
        q = row.get("market_evidence")
        try:
            valid = (now and built and built <= now < f[1] and now-built <= WINDOW
                     and isinstance(p, dict) and set(p) == set(ARMS) and all(_prob(v) for v in p.values())
                     and isinstance(q, dict) and math.isclose(_market(q, built, now), p["sharp_market"], rel_tol=1e-9, abs_tol=1e-12)
                     and row.get("sha256") == fingerprint({k: v for k, v in row.items() if k != "sha256"}))
        except (ValueError, TypeError, ArithmeticError):
            valid = False
        if valid:
            eligible[(f, scope)].append(row)
        else:
            counts[scope]["invalid_record"] += 1
    for row in results:
        f = fixture(row)
        if f and (ft := _final(row, f[1])) is not None:
            official[f].append((row, ft))
    scored = {k: [] for k in LABELS}
    for (f, scope), rows in eligible.items():
        c = counts[scope]
        c["eligible"] += 1
        first = min(aware_timestamp(r["recorded_at"]) for r in rows)
        unique = {r["sha256"]: r for r in rows if aware_timestamp(r["recorded_at"]) == first}
        if len(unique) != 1 or len({fixture_teams(r["home"], r["away"]) for r in rows}) != 1:
            c["conflict"] += 1
            continue
        row, = unique.values()
        final = {score for r, score in official[f] if result_matches_fixture(row, r, require_evidence=True)}
        if len(final) != 1:
            c["conflict" if final else "unverified_result"] += 1
            continue
        (h, a), = final
        p = row["p"]
        event = h + a >= 3 if scope == "ft_ou_2_5" else min(h, a) >= 1
        c["current_same_as_market"] += int(abs(p["current_model"] - p["sharp_market"]) <= .0001)
        scored[scope].append((event, p))
    report = {}
    for k, rows in scored.items():
        metrics = {}
        n = len(rows)
        for arm in ARMS:
            calibration = {}
            for lo, hi in ((0, .2), (.2, .4), (.4, .6), (.6, .8), (.8, 1)):
                band = [(y, p[arm]) for y, p in rows if lo <= p[arm] < hi]
                calibration[f"{lo:g}-{hi:g}"] = {
                    "n": len(band), "observed_rate": sum(y for y, _ in band) / len(band) if band else None,
                    "mean_prediction": math.fsum(p for _, p in band) / len(band) if band else None}
            metrics[arm] = {"correct": sum((p[arm] >= .5) == y for y, p in rows),
                            "brier": math.fsum((p[arm]-y)**2 for y,p in rows)/n if n else None,
                            "log_loss": -math.fsum(math.log(p[arm] if y else 1-p[arm]) for y,p in rows)/n if n else None,
                            "calibration": calibration}
        report[k] = {"scored": n, "counts": dict(counts[k]), "metrics": metrics}
    return {"method": METHOD, "markets": report, "promotion_allowed": False, "interpretation": "descriptive_only"}
