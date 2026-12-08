"""Research-only 1X2 comparison: score-only baseline, current model, and sharp market."""

from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime, timedelta
import hashlib
import json
import math

import pandas as pd
from scipy.stats import skellam

from quantfoot.data.archive_quality import regulation_rows
from quantfoot.data.arsiv import team_key
from quantfoot.data.fixture_time import ISTANBUL, fixture_teams, recorded_kickoff, result_matches_fixture
from quantfoot.data.match_results import FINISHED
from quantfoot.evaluation.forecast_timing import aware_timestamp
from quantfoot.markets.devig import devig
from quantfoot.strategy.kupon_modu import is_known_sharp_ref

METHOD = "score_only_poisson_three_way_v1"
HISTORY_COLUMNS = ("tarih", "sezon", "yarisma", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep",
                   "durum", "ham_skor", "kaynak")
ARMS = ("independent_football", "current_model", "sharp_market")

# Explicit mappings from a verified bulletin label to the archive namespace and
# exact team variants. Never strip these prefixes globally or infer by similarity.
VERIFIED_LEAGUES = {
    "Almanya Bundesliga 2": ("espn/ger.2", {
        "Nürnberg": "1. FC Nürnberg",
        "Bochum": "VfL Bochum",
        "Karlsruhe": "Karlsruher SC",
    }),
}



def fingerprint(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=True, sort_keys=True,
                                     separators=(",", ":"), allow_nan=False).encode()).hexdigest()


class History:
    """Keep only completed regulation data; the current day and all later days are excluded."""

    def __init__(self, rows: pd.DataFrame):
        self.rows = regulation_rows(rows.loc[:, list(HISTORY_COLUMNS)])
        self.rows = self.rows.dropna(subset=["yarisma"]).copy()
        self.rows["h"] = self.rows.ev.map(team_key)
        self.rows["a"] = self.rows.dep.map(team_key)

    def predict(self, home, away, *, decision, kickoff, bulletin_league=None):
        out, _ = self.probe(home, away, decision=decision, kickoff=kickoff,
                            bulletin_league=bulletin_league)
        return out

    def probe(self, home, away, *, decision, kickoff, bulletin_league=None):
        # Date-only archives cannot prove a same-day game was already completed.
        end = min(decision, kickoff).astimezone(ISTANBUL).date()
        start = end - timedelta(days=365)
        rows = self.rows
        past = rows.loc[rows.tarih.ge(start.isoformat()) & rows.tarih.lt(end.isoformat())]
        explicit = VERIFIED_LEAGUES.get(bulletin_league) if isinstance(bulletin_league, str) else None
        if explicit:
            league, aliases = explicit
            past = past.loc[past.yarisma.eq(league)]
            h, a = (team_key(aliases.get(x, x)) if isinstance(x, str) else "" for x in (home, away))
        else:
            h, a = team_key(home), team_key(away)
        if not h or not a or h == a:
            return None, "team_identity"
        hl = set(past.loc[(past.h == h) | (past.a == h), "yarisma"])
        al = set(past.loc[(past.h == a) | (past.a == a), "yarisma"])
        if not hl or not al:
            return None, "missing_team_history"
        divisions = hl & al
        if not divisions:
            return None, "no_shared_competition"
        if len(divisions) != 1:
            return None, "ambiguous_competition"
        league = divisions.pop()
        past = past.loc[past.yarisma.eq(league)]
        hh, aa = past.loc[past.h == h], past.loc[past.a == a]
        if len(past) < 80 or min(len(hh), len(aa)) < 5:
            return None, "short_sample"
        home_mean, away_mean = float(past.hg.mean()), float(past.ag.mean())
        if min(home_mean, away_mean) <= 0:
            return None, "goal_average_unusable"
        def shrink(g, prior):
            return (float(g.sum()) + 8 * prior) / (len(g) + 8)
        home_mu = shrink(hh.hg, home_mean) * shrink(aa.hg, home_mean) / home_mean
        away_mu = shrink(aa.ag, away_mean) * shrink(hh.ag, away_mean) / away_mean
        mu = [min(5.0, max(.15, x)) for x in (home_mu, away_mu)]
        p = [float(skellam.sf(0, *mu)), float(skellam.pmf(0, *mu)), float(skellam.cdf(-1, *mu))]
        return {"p": p, "goal_rates": mu, "competition": league, "train_before": end.isoformat(),
                "league_games": len(past), "home_games": len(hh), "away_games": len(aa),
                "training_sha256": fingerprint(sorted(past[["tarih", "h", "a", "hg", "ag"]].values.tolist())),
                **({"history_rule": "verified_bundesliga2_alias_v1"} if explicit else {})}, None


def probs(value):
    if (not isinstance(value, (list, tuple)) or len(value) != 3
            or not all(type(v) in (float, int) and math.isfinite(v) and 0 < v < 1 for v in value)):
        return None
    total = math.fsum(value)
    return [v / total for v in value] if abs(total - 1) <= .001 else None


def fixture(row):
    if not isinstance(row, dict):
        return None
    code = str(row.get("code", ""))
    ko = recorded_kickoff(row)
    teams = fixture_teams(row.get("home"), row.get("away"))
    return (code, ko) if code.isascii() and code.isdecimal() and len(code) <= 19 and teams and ko else None


def freeze(matches, history, *, now, generated, revision):
    if (aware_timestamp(now) is None or aware_timestamp(generated) is None
            or not timedelta() <= now - generated <= timedelta(minutes=15)
            or not isinstance(revision, str) or len(revision) != 40
            or any(c not in "0123456789abcdef" for c in revision)):
        raise ValueError("A fresh model snapshot and an explicit 40-character revision are required")
    counts, records = Counter(), []
    seen_codes = Counter(str(m.get("code")) for m in matches if isinstance(m, dict))
    for match in matches:
        counts["input_rows"] += 1
        f = fixture(match)
        if not f or seen_codes[f[0]] != 1:
            counts["identity_unverified"] += 1
            continue
        code, ko = f
        if now >= ko:
            counts["already_started"] += 1
            continue
        captured = aware_timestamp(match.get("nesine_captured_utc"))
        model = probs(match.get("fair_1x2"))
        if match.get("status") != "fiyatlandı" or model is None or not captured or not captured <= generated:
            counts["model_unavailable"] += 1
            continue
        members = match.get("ref_1x2_members")
        member = members[0] if isinstance(members, list) and len(members) == 1 and isinstance(members[0], dict) else {}
        source, at = member.get("source"), aware_timestamp(member.get("at"))
        odds = match.get("ref_1x2")
        if (not isinstance(source, str) or "+" in source or not is_known_sharp_ref(source)
                or not at or not timedelta() <= now - at <= timedelta(minutes=15) or at > captured
                or not isinstance(odds, (list, tuple)) or len(odds) != 3
                or not all(type(o) in (float, int) and math.isfinite(o) and 1 < o <= 1000 for o in odds)):
            counts["market_unverified"] += 1
            continue
        market = probs(devig(odds, method="power").probabilities.tolist())
        independent, reason = history.probe(match["home"], match["away"], decision=now, kickoff=ko,
                                            bulletin_league=match.get("league"))
        if independent is None or probs(independent.get("p")) is None:
            counts["history_unavailable"] += 1
            counts[f"history_{reason or 'probability_unusable'}"] += 1
            continue
        if market is None:
            counts["market_unverified"] += 1
            continue
        row = {"code": code, "home": match["home"], "away": match["away"], "kickoff_iso": ko.isoformat(),
               "recorded_at": now.isoformat(), "model_generated_at": generated.isoformat(),
               "revision": revision, "market_source": source, "market_at": at.isoformat(),
               "market_odds": list(odds), "market_captured_at": captured.isoformat(),
               "history": {k: v for k, v in independent.items() if k != "p"},
               "p": dict(zip(ARMS, (independent["p"], model, market)))}
        records.append({**row, "sha256": fingerprint(row)})
        counts["captured"] += 1
    return {"method": METHOD, "counts": dict(counts), "records": records, "promotion_allowed": False}


def _valid_row(row, f):
    try:
        when = aware_timestamp(row.get("recorded_at"))
        generated = aware_timestamp(row.get("model_generated_at"))
        cap = aware_timestamp(row.get("market_captured_at"))
        at = aware_timestamp(row.get("market_at"))
        p = row.get("p")
        return (all((when, generated, cap, at)) and at <= cap <= generated <= when < f[1]
                and when - at <= timedelta(minutes=15) and isinstance(p, dict) and set(p) == set(ARMS)
                and all(probs(p[k]) is not None for k in ARMS)
                and row.get("sha256") == fingerprint({k: v for k, v in row.items() if k != "sha256"}))
    except (ValueError, TypeError, OverflowError):
        return False


def _final(row, ko):
    got = aware_timestamp(row.get("observed_at"))
    score = row.get("ft90")
    if (not got or got <= ko or row.get("status") not in FINISHED
            or row.get("result_conflict")
            or not (row.get("completed") is True or row.get("regulation_verified") is True)
            or not isinstance(score, (list, tuple)) or len(score) != 2
            or not all(type(x) is int and 0 <= x <= 50 for x in score)):
        return None
    return tuple(score)


def scorecard(records, results):
    """Always grade every arm on the same fixtures; missing or conflicting results are never losses."""
    counts, grouped, official, scored = Counter(), defaultdict(list), defaultdict(list), []
    samples = defaultdict(list)
    for row in records:
        f = fixture(row)
        if f and _valid_row(row, f):
            grouped[f].append(row)
        else:
            counts["invalid_record"] += 1
    for row in results:
        f = fixture(row)
        if f:
            value = _final(row, f[1])
            if value is not None:
                official[f].append((row, value))
    counts["eligible"] = len(grouped)
    for f, rows in grouped.items():
        first = min(aware_timestamp(row["recorded_at"]) for row in rows)
        start = [row for row in rows if aware_timestamp(row["recorded_at"]) == first]
        unique = {row["sha256"]: row for row in start}
        if len(unique) != 1 or len({fixture_teams(r.get("home"), r.get("away")) for r in rows}) != 1:
            counts["conflict"] += 1
            continue
        row, = unique.values()
        expected = official[f]
        finals = {value for evidence, value in expected if result_matches_fixture(row, evidence, require_evidence=True)}
        if len(finals) > 1:
            counts["conflict"] += 1
            continue
        if not finals:
            counts["unverified_result"] += 1
            continue
        (h, a), = finals
        y = 0 if h > a else (1 if h == a else 2)
        counts["current_same_as_market"] += int(all(abs(v-w) <= .0001 for v,w in
                                                   zip(row["p"]["current_model"], row["p"]["sharp_market"])))
        scored.append({"code": row["code"], "kickoff_iso": row["kickoff_iso"], "ft90": [h, a]})
        for k in ARMS:
            p = row["p"][k]
            top = max(range(3), key=lambda i: p[i])
            samples[k].append((-math.log(p[y]), sum((v - (i == y))**2 for i, v in enumerate(p)), top == y, p[top]))
    n = len(scored)
    metrics = {}
    for k in ARMS:
        d = {}
        for lo, hi in ((0, .5), (.5, .6), (.6, .7), (.7, .8), (.8, 1)):
            b = [v for v in samples[k] if lo <= v[3] < hi]
            d[f"{lo:g}-{hi:g}"] = {"n": len(b), "hit_rate": sum(v[2] for v in b) / len(b) if b else None,
                                    "mean_prediction": math.fsum(v[3] for v in b) / len(b) if b else None}
        metrics[k] = {"log_loss": math.fsum(v[0] for v in samples[k]) / n if n else None,
                      "brier": math.fsum(v[1] for v in samples[k]) / n if n else None,
                      "correct": sum(v[2] for v in samples[k]), "calibration": d}
    return {"method": METHOD, "scored": n, "counts": dict(counts), "metrics": metrics,
            "scored_fixtures": scored, "interpretation": "descriptive_only", "promotion_allowed": False}
