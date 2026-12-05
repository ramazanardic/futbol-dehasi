"""Research-only point-in-time football baselines and paired stage diagnostics."""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from functools import lru_cache
import math

import numpy as np
from scipy.stats import skellam

from quantfoot.data.arsiv import team_key
from quantfoot.data.fixture_time import ISTANBUL
from quantfoot.evaluation.forecast_timing import aware_timestamp
from quantfoot.evaluation.matchday_triplet import VERIFIED_LEAGUES, fingerprint
from quantfoot.models.dixon_coles import TimeDecayedDixonColes

STAGES = ("archive_poisson", "elo", "dixon_coles", "dc_xg_control", "xg", "form", "form_with_xg", "lineup_replacement", "combined")
PAIRS = (
    ("archive_poisson", "elo"), ("archive_poisson", "dixon_coles"),
    ("elo", "dixon_coles"), ("dc_xg_control", "xg"), ("xg", "form_with_xg"),
    ("dixon_coles", "form"), ("archive_poisson", "lineup_replacement"),
    ("archive_poisson", "combined"),
    ("sharp_market", "combined"), ("current_model", "combined"),
)
ARITIES = {"1x2": 3, "ft_ou_2_5": 2, "ft_btts": 2}


def _elo(rating_delta):
    return 1 / (1 + 10 ** (-rating_delta / 400))


def _outcomes(matrix):
    return {
        "1x2": [float(np.tril(matrix, -1).sum()), float(np.trace(matrix)), float(np.triu(matrix, 1).sum())],
        "ft_ou_2_5": [float(matrix[np.indices(matrix.shape).sum(axis=0) >= 3].sum()),
                      float(matrix[np.indices(matrix.shape).sum(axis=0) <= 2].sum())],
        "ft_btts": [float(matrix[1:, 1:].sum()), float(matrix[0].sum() + matrix[1:, 0].sum())],
    }


class ArchiveAblation:
    """The dated regulation archive supplies scores only; it does not supply xG or XIs."""

    def __init__(self, history, *, xg_rows=()):
        self.history = history
        self.xg_rows = defaultdict(list)
        for row in xg_rows:
            if not isinstance(row, dict):
                continue
            raw = [row.get(k) for k in ("competition", "date", "home", "away", "source", "source_match_id")]
            values = [row.get(k) for k in ("home_npxg", "away_npxg")]
            seen = aware_timestamp(row.get("observed_at"))
            known = aware_timestamp(row.get("available_at"))
            if not all(isinstance(x, str) and x.strip() for x in raw) or not (known and seen and known <= seen):
                continue
            try:
                day = date.fromisoformat(raw[1])
            except ValueError:
                continue
            if known.astimezone(ISTANBUL).date() < day:
                continue
            if not all(type(x) in (int, float) and math.isfinite(x) and 0 <= x <= 20 for x in values):
                continue
            k = raw[0], day.isoformat(), team_key(raw[2]), team_key(raw[3])
            if not k[2] or not k[3] or k[2] == k[3]:
                continue
            self.xg_rows[k].append((known, seen, *values, raw[4], raw[5]))
        self.cached_xg_fit = lru_cache(maxsize=16)(self._fit_xg)

        self.cached_fit = lru_cache(maxsize=32)(self._fit)
        self.competitions = set(history.rows.yarisma.unique())

    def _fit(self, league, cutoff):
        dates = self.history.rows.tarih
        start = max(date(2020, 1, 1), cutoff - timedelta(days=365)).isoformat()
        past = self.history.rows.loc[
            dates.ge(start) & dates.lt(cutoff.isoformat()) & self.history.rows.yarisma.eq(league)
        ].sort_values(["tarih", "h", "a"], kind="stable")
        past = past.loc[past.hg.le(50) & past.ag.le(50)]
        if len(past) < 80:
            return None
        from pandas import to_datetime

        ages = (to_datetime(cutoff) - to_datetime(past.tarih)).dt.days
        dc = TimeDecayedDixonColes(xi=0.0, max_goals=32).fit(past.h, past.a, past.hg, past.ag, ages)
        form = TimeDecayedDixonColes(xi=math.log(2) / 90, max_goals=32).fit(
            past.h, past.a, past.hg, past.ag, ages)
        scores = defaultdict(float)
        for _, day in past.groupby("tarih", sort=False):
            changes = defaultdict(float)
            # The within-day order is not known. Update Elo once at the day boundary.
            for row in day.itertuples():
                expected = _elo(scores[row.h] - scores[row.a] + 60)
                actual = 1 if row.hg > row.ag else .5 if row.hg == row.ag else 0
                change = 24 * (actual - expected)
                changes[row.h] += change
                changes[row.a] -= change
            for team, change in changes.items():
                scores[team] += change
        draws = (int(past.hg.eq(past.ag).sum()) + 8 * .26) / (len(past) + 8)
        return past, dc, form, dict(scores), draws

    def _fit_xg(self, league, cutoff, decision):
        old = self.cached_fit(league, cutoff)
        if not old or not self.xg_rows:
            return None
        past = old[0]
        selected = []
        for row in past.itertuples():
            candidates = [q for q in self.xg_rows.get((league, row.tarih, row.h, row.a), ())
                          if q[0] <= q[1] <= decision]
            # Disagreeing providers/versions are not reconciled without a policy.
            if len({q[2:4] for q in candidates}) != 1:
                continue
            q = min(candidates)
            selected.append((row.tarih, row.h, row.a, row.hg, row.ag, q[2], q[3],
                             q[0].isoformat(), q[1].isoformat(), q[4], q[5]))
        if len(selected) < 80:
            return None
        days, h, a, hg, ag, hxg, axg, *_ = zip(*selected)
        ages = [(cutoff - date.fromisoformat(day)).days for day in days]
        control = TimeDecayedDixonColes(xi=0.0, max_goals=32).fit(h, a, hg, ag, ages)
        xg = TimeDecayedDixonColes(xi=0.0, max_goals=32).fit(h, a, hg, ag, ages, hxg, axg, xg_weight=.5)
        form = TimeDecayedDixonColes(xi=math.log(2)/90, max_goals=32).fit(
            h, a, hg, ag, ages, hxg, axg, xg_weight=.5)
        return selected, Counter(h), Counter(a), control, xg, form

    def predict(self, home, away, *, decision, kickoff, bulletin_league=None, neutral=False):
        decision, kickoff = aware_timestamp(decision), aware_timestamp(kickoff)
        if not decision or not kickoff or decision >= kickoff or type(neutral) is not bool:
            return None
        if not isinstance(bulletin_league, str):
            return None
        if bulletin_league in VERIFIED_LEAGUES:
            league, aliases = VERIFIED_LEAGUES[bulletin_league]
        else:
            league, aliases = bulletin_league, {}
        if league not in self.competitions or not isinstance(home, str) or not isinstance(away, str):
            return None
        h, a = team_key(aliases.get(home, home)), team_key(aliases.get(away, away))
        if not h or not a or h == a:
            return None
        cutoff = decision.astimezone(ISTANBUL).date()
        bundle = self.cached_fit(league, cutoff)
        if bundle is None:
            return None
        past, dc, form, scores, draws = bundle
        hh, aa = past.loc[past.h.eq(h)], past.loc[past.a.eq(a)]
        if min(len(hh), len(aa)) < 5 or h not in scores or a not in scores:
            return None
        elo_home = _elo(scores[h] - scores[a] + (0 if neutral else 60))
        elo = [(1-draws)*elo_home, draws, (1-draws)*(1-elo_home)]
        distributions = {}
        models = [("dixon_coles", dc), ("form", form)]
        xg_meta = None
        xg = self.cached_xg_fit(league, cutoff, decision) if self.xg_rows else None
        if xg and min(xg[1][h], xg[2][a]) >= 5:
            models.extend(zip(("dc_xg_control", "xg", "form_with_xg"), xg[3:]))
            xg_meta = {"league_games": len(xg[0]), "home_games": xg[1][h], "away_games": xg[2][a],
                       "training_sha256": fingerprint(xg[0])}
        for name, model in models:
            lh, la = model.expected_goals(h, a, neutral=neutral)
            # The legacy engine clips invalid factors. Don't pass a clipped research
            # distribution off as a valid fitted Dixon-Coles prediction.
            rho = model.rho
            if min(1-lh*la*rho, 1+lh*rho, 1+la*rho, 1-rho) > 1e-6:
                distributions[name] = _outcomes(model.score_matrix(h, a, neutral=neutral))
        stages = {"elo": elo, **{name: z["1x2"] for name, z in distributions.items()}}
        if not neutral:
            home_mean, away_mean = float(past.hg.mean()), float(past.ag.mean())
            if min(home_mean, away_mean) > 0:
                def shrink(goals, prior):
                    return (float(goals.sum()) + 8 * prior) / (len(goals) + 8)
                raw = (shrink(hh.hg, home_mean) * shrink(aa.hg, home_mean) / home_mean,
                       shrink(aa.ag, away_mean) * shrink(hh.ag, away_mean) / away_mean)
                mu = [min(5.0, max(.15, v)) for v in raw]
                stages["archive_poisson"] = [float(skellam.sf(0, *mu)), float(skellam.pmf(0, *mu)),
                                              float(skellam.cdf(-1, *mu))]
        return {"stages": stages, "markets": distributions, "train_before": cutoff.isoformat(),
                "training_sha256": fingerprint(past[["tarih", "h", "a", "hg", "ag"]].values.tolist()),
                "competition": league, "xg_training": xg_meta, "league_games": len(past), "home_games": len(hh), "away_games": len(aa)}


def _vector(p, n):
    if not isinstance(p, (tuple, list)) or len(p) != n:
        return None
    if not all(type(x) in (int, float) and math.isfinite(x) and 0 < x < 1 for x in p):
        return None
    total = math.fsum(p)
    return [v / total for v in p] if abs(total - 1) <= .001 else None


def _metrics(rows, stage):
    n = len(rows)
    if not n:
        return {"brier": None, "log_loss": None, "calibration": []}
    brier, log, top = [], [], []
    for p, y in rows:
        v = p[stage]
        brier.append(sum((x - (i == y)) ** 2 for i, x in enumerate(v)))
        log.append(-math.log(v[y]))
        i = max(range(len(v)), key=v.__getitem__)
        top.append((v[i], i == y))
    bins = []
    for lo, hi in zip((0., .2, .4, .6, .8), (.2, .4, .6, .8, 1.)):
        sample = [(x, hit) for x, hit in top if lo <= x < hi]
        m = len(sample)
        bins.append({"lo": lo, "hi": hi, "n": m,
                     "mean_probability": math.fsum(x for x, _ in sample) / m if m else None,
                     "actual_rate": sum(hit for _, hit in sample) / m if m else None})
    return {"brier": math.fsum(brier) / n, "log_loss": math.fsum(log) / n, "calibration": bins}


def paired_report(rows):
    """Score already validated held-out observations; compare each pair on its intersection.

    A row carries {fixture_id, window, market, outcome (class index), p (stage vectors)}.
    The caller verifies immutable forecast and verified regulation outcome upstream.
    """
    groups, rejected = defaultdict(dict), Counter()
    for row in rows:
        if not isinstance(row, dict):
            rejected["invalid"] += 1
            continue
        market, window, key, y = (row.get(k) for k in ("market", "window", "fixture_id", "outcome"))
        n = ARITIES.get(market) if isinstance(market, str) else None
        if not n or not isinstance(window, str) or not window or not isinstance(key, str) or not key or type(y) is not int or not 0 <= y < n or not isinstance(row.get("p"), dict):
            rejected["invalid"] += 1
            continue
        p = {k: _vector(row["p"].get(k), n) for k in (*STAGES, "current_model", "sharp_market")}
        bucket = groups[(market, window)]
        if key in bucket and bucket[key] != (p, y):
            bucket[key] = None
        else:
            bucket[key] = p, y
    out = {}
    for (market, window), g in groups.items():
        valid = [v for v in g.values() if v is not None]
        pairs = {}
        for left, right in PAIRS:
            same = [(p, y) for p, y in valid if p[left] and p[right]]
            a, b = _metrics(same, left), _metrics(same, right)
            pairs[f"{left}->{right}"] = {"n": len(same), "baseline": a, "candidate": b,
                "candidate_minus_baseline": {m: b[m]-a[m] if same else None for m in ("brier", "log_loss")}}
        out.setdefault(window, {})[market] = {
            "eligible": len(valid), "conflicting": len(g)-len(valid),
            "missing": {k: sum(p[k] is None for p, _ in valid)
                        for k in (*STAGES, "current_model", "sharp_market")},
            "pairs": pairs,
        }
    return {"groups": out, "rejected": dict(rejected), "promotion_allowed": False}




def archive_walk_forward(history, *, competition, start, end):
    """Date-blocked score-only holdout; never substitutes for archived pregame receipts.

    Range is inclusive. Holdout rows come from a named competition rather than
    a fuzzy match. Late imports cannot be audited with a date-only archive, so
    this is retrospective and purposely excludes market, xG and player stages.
    """
    try:
        first, last = date.fromisoformat(start), date.fromisoformat(end)
    except (TypeError, ValueError) as exc:
        raise ValueError("start/end require ISO dates") from exc
    engine = ArchiveAblation(history)
    if (competition not in engine.competitions or first > last or first < date(2020, 1, 1)):
        raise ValueError("Choose one exact archive competition and a valid 2020+ date range")
    past = history.rows
    targets = past.loc[past.yarisma.eq(competition) & past.tarih.ge(first.isoformat()) &
                       past.tarih.le(last.isoformat()) & past.hg.le(50) & past.ag.le(50)]
    observations = []
    for match in targets.sort_values(["tarih", "h", "a"], kind="stable").itertuples():
        dt = datetime.combine(date.fromisoformat(match.tarih), datetime.min.time(), tzinfo=ISTANBUL)
        # A synthetic ordering boundary, not evidence of a real kickoff timestamp.
        predicted = engine.predict(match.ev, match.dep, decision=dt, kickoff=dt + timedelta(hours=1),
                                   bulletin_league=competition)
        p = predicted["stages"] if predicted else {}
        for market, goal_stages in (("1x2", p), *[
            (key, {name: markets[key] for name, markets in predicted["markets"].items()} if predicted else {})
            for key in ("ft_ou_2_5", "ft_btts")
        ]):
            if market == "1x2":
                outcome = 0 if match.hg > match.ag else 1 if match.hg == match.ag else 2
            elif market == "ft_ou_2_5":
                outcome = int(match.hg + match.ag <= 2)
            else:
                outcome = int(not (match.hg and match.ag))
            observations.append({"fixture_id": fingerprint([competition, match.tarih, match.h, match.a]),
                                 "window": "archive_date_only", "market": market,
                                 "outcome": outcome, "p": goal_stages})
    return {**paired_report(observations), "competition": competition, "targets": len(targets),
            "interpretation": "retrospective_score_only_not_pregame_receipts"}
