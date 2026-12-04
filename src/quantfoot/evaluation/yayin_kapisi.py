"""Paired, frozen 21-family model release evaluation. Never activates an engine."""
from __future__ import annotations

from collections import defaultdict
import datetime as dt
import hashlib
import json
import math
import re

import numpy as np

from quantfoot.data.fixture_time import fixture_teams, result_matches_fixture
from quantfoot.evaluation.kabul_kapisi import brier_vec, logloss_vec
from quantfoot.evaluation.settlement import BetResult, accumulator_return, settle_result
from quantfoot.markets.families import bet_family
from quantfoot.markets.match_simulator import CANONICAL_21_FAMILIES

# Preregistered minimum panel; new probes must be documented before the next cohort.
PROBES = (
    "MS 1", "MS 0", "MS 2", "ÇŞ 1X", "2.5 Üst", "2-3 Gol", "6+ Gol", "KG Var",
    "İY 0", "İY 0.5 Üst", "2Y 0", "2Y 0.5 Üst", "İY KG Var", "2Y KG Var", "İki Yarıda KG Var",
    *(f"İY/MS {a}/{b}" for a in "102" for b in "102"),
    "Ev 1.5 Üst", "MS 1 & 1.5 Üst", "Hnd(+1) 1", "Fark Ev 1", "Ev En Az Bir Yarıyı Kazanır",
    "İY Skor 0-0", "Skor 1-1", "İlk Gol Yok", "Tek", "Korner 8.5 Üst", "Kart 3.5 Üst",
)
_HTFT = tuple(f"İY/MS {a}/{b}" for a in "102" for b in "102")
_MS = tuple(f"MS {x}" for x in "102")
MIN_FIXTURES = 300
MIN_WEEKS = 12
MIN_CLASS = 20
# Noninferiority margins set before any outcomes; candidate minus baseline.
MAX_LOGLOSS_LOSS = .005
MAX_BRIER_LOSS = .002
BOOTSTRAPS = 6000
MIN_RESOLVED_FRACTION = .90
MAX_CAPTURE_AGE = dt.timedelta(hours=3)
_DIGEST = re.compile(r"[a-f0-9]{64}")


def _stamp(raw):
    if not isinstance(raw, str):
        raise ValueError("UTC timestamp missing")
    value = dt.datetime.fromisoformat(raw.replace("Z", "+00:00"))
    if value.utcoffset() != dt.timedelta(0):
        raise ValueError("UTC timestamp required")
    return value


def _sha(raw):
    return isinstance(raw, str) and _DIGEST.fullmatch(raw) is not None


def digest(value) -> str:
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def _prob(value):
    return type(value) in (int, float) and math.isfinite(value) and 0 <= value <= 1


def _arm(raw):
    if not isinstance(raw, dict) or set(raw) != set(PROBES):
        raise ValueError("both arms must report exactly the fixed probe keys")
    if any(v is not None and not _prob(v) for v in raw.values()):
        raise ValueError("invalid probability")
    for group in (_MS, _HTFT):
        if all(raw[k] is not None for k in group) and not math.isclose(
            sum(raw[k] for k in group), 1, abs_tol=1e-6, rel_tol=0
        ):
            raise ValueError("exhaustive market probabilities must sum to one")
    for outcome in "102":
        terms = [raw[f"İY/MS {a}/{outcome}"] for a in "102"]
        market = raw[f"MS {outcome}"]
        if market is not None and None not in terms and abs(sum(terms) - market) > 1e-6:
            raise ValueError("HT/FT and FT marginals disagree")
    draw = [raw[f"İY/MS 0/{b}"] for b in "102"]
    if raw["İY 0"] is not None and None not in draw and abs(sum(draw) - raw["İY 0"]) > 1e-6:
        raise ValueError("HT/FT and HT draw marginal disagree")
    for subset, superset in (("İki Yarıda KG Var", "İY KG Var"), ("İki Yarıda KG Var", "2Y KG Var"),
                             ("İY Skor 0-0", "İY 0"), ("Skor 1-1", "MS 0")):
        if None not in (raw[subset], raw[superset]) and raw[subset] > raw[superset] + 1e-6:
            raise ValueError("subset probability exceeds parent")
    return raw


def _release_pair(frozen, expected):
    actual = (frozen["baseline_revision"], frozen["candidate_revision"])
    if actual != expected or actual[0] == actual[1] or not all(map(_sha, actual)):
        raise ValueError("frozen model fingerprints do not match the compared revisions")


def _read_frozen(frozen, revisions):
    if frozen.get("schema") != 1 or not isinstance(frozen.get("fixtures"), list):
        raise ValueError("invalid frozen schema")
    _release_pair(frozen, revisions)
    plan = _stamp(frozen["plan_utc"])
    if frozen["primary_probe"] not in PROBES:
        raise ValueError("primary probe must be fixed in the prospective plan")
    if not all(_stamp(frozen[k]) < plan for k in ("baseline_training_end_utc", "candidate_training_end_utc")):
        raise ValueError("training must end before the prospective period")
    sample = {}
    clocks = set()
    for row in frozen["fixtures"]:
        code = row["code"]
        if not isinstance(code, str) or re.fullmatch(r"[1-9][0-9]{0,19}", code) is None or code in sample:
            raise ValueError("missing, malformed or duplicate fixture code")
        kickoff, decision, capture = map(_stamp, (row["kickoff_iso"], row["decision_utc"], row["inputs_utc"]))
        teams = fixture_teams(row["home"], row["away"])
        if not teams or teams[0] == teams[1] or (kickoff, tuple(sorted(teams))) in clocks:
            raise ValueError("missing or duplicate fixture identity")
        clocks.add((kickoff, tuple(sorted(teams))))
        if not plan <= decision < kickoff or not dt.timedelta(0) <= decision - capture <= MAX_CAPTURE_AGE:
            raise ValueError("post-kickoff decision or stale/future input")
        if not isinstance(row["inputs"], dict) or not row["inputs"] or digest(row["inputs"]) != row["input_sha256"]:
            raise ValueError("shared input hash mismatch")
        for arm in ("baseline", "candidate"):
            if row[f"{arm}_input_sha256"] != row["input_sha256"]:
                raise ValueError("arms did not use the same input")
            _arm(row[arm])
        sample[code] = row, kickoff
    return sample


def _read_results(graded, frozen, sample):
    if graded.get("frozen_sha256") != digest(frozen) or not isinstance(graded.get("results"), list):
        raise ValueError("results not bound to the frozen forecasts")
    found = {}
    for row in graded["results"]:
        code = row["code"]
        if code not in sample or code in found:
            raise ValueError("duplicate or foreign result fixture")
        fixture, kickoff = sample[code]
        observed = _stamp(row["observed_utc"])
        earliest = kickoff + (dt.timedelta(minutes=90) if row.get("completed") is True else dt.timedelta(0))
        if (not earliest <= observed <= dt.datetime.now(dt.timezone.utc) or _stamp(row["kickoff_iso"]) != kickoff
                or not result_matches_fixture(fixture, row, require_evidence=True)):
            raise ValueError("result chronology or fixture mismatch")
        if row.get("source") not in {"nesine", "espn", "fotmob", "official_league"}:
            raise ValueError("result source missing or unrecognized")
        found[code] = row
    return found


def _ece(p, y):
    n = len(y)
    bins = np.minimum(np.asarray(p * 10, int), 9)
    return float(sum(np.count_nonzero(mask) * abs(p[mask].mean() - y[mask].mean()) / n
                     for i in range(10) if (mask := bins == i).any()))


def _evaluate(rows, total, *, bootstraps=BOOTSTRAPS):
    """Each fixture gets one vote. Resample chronological blocks, not odds rows."""
    if not rows:
        return {"state": "insufficient", "planned": total, "paired": 0}
    pb, pc, y = (np.asarray([r[i] for r in rows]) for i in (2, 3, 4))
    losses = np.array([logloss_vec(pb, y), logloss_vec(pc, y), brier_vec(pb, y), brier_vec(pc, y)]).T
    by_fixture = defaultdict(list)
    for r, loss in zip(rows, losses, strict=True):
        by_fixture[(r[0], r[1])].append(loss)
    by_week = defaultdict(list)
    for (_, week), vals in by_fixture.items():
        by_week[week].append(np.mean(vals, axis=0))
    average = np.mean([item for values in by_week.values() for item in values], axis=0)
    n = len(by_fixture)
    positives = len({r[0] for r in rows if r[4] == 1})
    negatives = len({r[0] for r in rows if r[4] == 0})
    info = {"planned": total, "paired": n, "weeks": len(by_week), "positive": positives, "negative": negatives,
            "baseline_ece": _ece(pb, y), "candidate_ece": _ece(pc, y),
            "logloss": {"baseline": float(average[0]), "candidate": float(average[1])},
            "brier": {"baseline": float(average[2]), "candidate": float(average[3])}}
    if (n < MIN_FIXTURES or len(by_week) < MIN_WEEKS or min(positives, negatives) < MIN_CLASS
            or n < MIN_RESOLVED_FRACTION * total):
        return {**info, "state": "insufficient"}
    sums, sizes = [], []
    for week in sorted(by_week):
        vals = np.asarray(by_week[week])
        sums.append((vals[:, 1] - vals[:, 0], vals[:, 3] - vals[:, 2]))
        sizes.append(len(vals))
    weekly = np.asarray([[diff.sum() for diff in pair] for pair in sums])
    sizes = np.asarray(sizes)
    rng = np.random.default_rng(17)
    boots = np.empty((bootstraps, 2))
    width = len(sizes)
    batch = max(1, 200_000 // width)
    for start in range(0, bootstraps, batch):
        ix = rng.integers(0, width, (min(bootstraps - start, batch), width))
        boots[start:start + len(ix)] = weekly[ix].sum(axis=1) / sizes[ix].sum(axis=1)[:, None]
    # Fixed primary for superiority. All safety tests use multiplicity-adjusted upper bounds.
    safety_q = 1 - .05 / (2 * (len(PROBES) + len(CANONICAL_21_FAMILIES)))
    for i, metric in enumerate(("logloss", "brier")):
        lo, hi, safe = np.quantile(boots[:, i], [.025, .975, safety_q])
        info[metric].update(delta=float(average[2 * i + 1] - average[2 * i]),
                            ci95=[float(lo), float(hi)], safety_upper=float(safe))
    info["state"] = ("noninferior" if info["logloss"]["safety_upper"] <= MAX_LOGLOSS_LOSS
                     and info["brier"]["safety_upper"] <= MAX_BRIER_LOSS else "not_cleared")
    return info


def _coupon_summary(coupons, sample, results):
    """Unit-stake shadow ROI, separate from calibration and actual receipts."""
    if not isinstance(coupons, list):
        raise ValueError("invalid coupon list")
    arms = {side: {"tickets": 0, "completed": 0, "all_won": 0, "gross": 0.}
            for side in ("baseline", "candidate")}
    slots = set()
    for row in coupons:
        slot, decision = row["slot"], _stamp(row["decision_utc"])
        if not isinstance(slot, str) or not slot or slot in slots:
            raise ValueError("missing or duplicate coupon decision slot")
        slots.add(slot)
        for arm, info in arms.items():
            legs = row[arm]
            if not isinstance(legs, list):
                raise ValueError("coupon arm must be a list (empty means pass)")
            if not legs:
                continue
            info["tickets"] += 1
            seen = set()
            grades = []
            for leg in legs:
                code, selection, odds = leg["code"], leg["selection"], leg["odds"]
                captured = _stamp(leg["quote_utc"])
                if (code not in sample or code in seen or selection not in PROBES
                        or leg.get("source") != "nesine" or leg.get("status") != "open"
                        or not isinstance(leg.get("quote_id"), str) or not leg["quote_id"].strip()
                        or type(odds) not in (int, float) or not math.isfinite(odds) or odds < 1.20
                        or not dt.timedelta(0) <= decision - captured <= dt.timedelta(minutes=15)
                        or not _stamp(sample[code][0]["decision_utc"]) <= decision < sample[code][1]):
                    raise ValueError("invalid, stale or unidentified coupon price / fixture")
                seen.add(code)
                result = results.get(code)
                grade = (settle_result(selection, result) if result and result.get("status") in
                         {"FT", "MS", "AET", "PEN"} else None)
                grades.append((grade, odds))
            # Do not cherry-pick pending tickets or treat an open leg as a loss.
            if any(grade is None for grade, _ in grades):
                continue
            gross = accumulator_return(grades, len(legs))
            if gross is None or not math.isfinite(gross):
                raise ValueError("invalid coupon return")
            info["completed"] += 1
            info["all_won"] += int(all(grade is BetResult.WIN for grade, _ in grades))
            info["gross"] += gross
    for info in arms.values():
        n = info.pop("gross")
        complete = info["completed"]
        info["all_won_rate"] = info["all_won"] / complete if complete else None
        info["roi"] = (n - complete) / complete if complete and complete == info["tickets"] else None
        info["passes"] = len(slots) - info["tickets"]
    return {"basis": "paper_only_pre_match_nesine_quotes_not_actual_bets", "decision_slots": len(slots), **arms}



def evaluate(frozen, graded, *, revisions: tuple[str, str]) -> dict:
    sample = _read_frozen(frozen, revisions)
    results = _read_results(graded, frozen, sample)
    by_probe = defaultdict(list)
    by_family = defaultdict(list)
    missing = defaultdict(int)
    for code, (row, kickoff) in sorted(sample.items()):
        result = results.get(code)
        iso = kickoff.isocalendar()
        for probe in PROBES:
            pb, pc = row["baseline"][probe], row["candidate"][probe]
            if pb is None or pc is None:
                missing[probe] += 1
                continue
            if result is None or result.get("status") not in {"FT", "MS", "AET", "PEN"}:
                continue
            try:
                grade = settle_result(probe, result)
            except (KeyError, ValueError, TypeError):
                continue
            if grade is not BetResult.WIN and grade is not BetResult.LOSS:
                continue  # no assumption about refunds or missing statistics
            paired = (code, (iso.year, iso.week), pb, pc, int(grade is BetResult.WIN))
            by_probe[probe].append(paired)
            by_family[bet_family(probe)].append(paired)
    total = len(sample)
    probes = {key: {**_evaluate(by_probe[key], total), "missing_forecasts": missing[key]} for key in PROBES}
    family = {}
    for key in CANONICAL_21_FAMILIES:
        members = [x for x in PROBES if bet_family(x) == key]
        stats = _evaluate(by_family[key], total)
        stats["unapproved_probes"] = [x for x in members if probes[x]["state"] != "noninferior"
                                      or probes[x]["missing_forecasts"]]
        if stats["unapproved_probes"] and stats["state"] == "noninferior":
            stats["state"] = "probe_not_cleared"
        family[key] = stats
    primary = probes[frozen["primary_probe"]]
    superior = primary["state"] == "noninferior" and primary["logloss"]["ci95"][1] < 0
    safe = all(v["state"] == "noninferior" and not v["unapproved_probes"] for v in family.values())
    return {"eligible": bool(superior and safe), "primary_superior": bool(superior), "planned_fixtures": total,
            "primary_probe": frozen["primary_probe"], "families": family, "probes": probes,
            "frozen_sha256": digest(frozen), "coupons": _coupon_summary(frozen.get("coupons", []), sample, results)}
