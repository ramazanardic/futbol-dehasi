"""First-observation, per-AI score archive; no changes to the serving model."""

from __future__ import annotations

from collections import defaultdict
import datetime as dt
from functools import lru_cache
from pathlib import Path

import numpy as np

from quantfoot.data.fixture_time import fixture_teams, result_matches_fixture
from quantfoot.data.match_results import FINISHED, confirmed_result_scores
from quantfoot.evaluation import joint_score_experiment as js, yuksek_oran_backtest as bt
from quantfoot.evaluation.clv_ledger import (
    MAX_NESINE_AGE, MAX_REF_AGE, UTC, _fingerprint, _model_revision, _serial_ledger, _utc, load_ledger, save_ledger,
)
from quantfoot.markets import yuksek_oran_modeli as ym
from quantfoot.markets.league_halves import league_first_half_share

FILE = "skor_golge.jsonl"
TSI = dt.timezone(dt.timedelta(hours=3))
MODELS = ("mevcut_ortak", "ortak_durum")


@lru_cache(maxsize=1)
def _inverter():
    return ym.MarketInverter()


def _serving_probs(joint):
    j = np.asarray(joint, float)
    if j.ndim != 4 or len(set(j.shape)) != 1 or j.shape[0] < 2 or not np.isfinite(j).all() or (j < 0).any() or j.sum() <= 0:
        raise ValueError("Invalid serving score grid")
    j = j / j.sum()
    h1, a1, h2, a2 = np.indices(j.shape)
    h, a = h1 + h2, a1 + a2
    n = 2 * len(j) - 1
    ft = np.bincount((h * n + a).ravel(), weights=j.ravel(), minlength=n * n).reshape(1, n, n)
    ht_result = np.where(h1 > a1, 0, np.where(h1 == a1, 1, 2))
    ft_result = np.where(h > a, 0, np.where(h == a, 1, 2))
    htft = np.bincount((ht_result * 3 + ft_result).ravel(), weights=j.ravel(), minlength=9)
    second_kg = (h2 > 0) & (a2 > 0)
    return js.aligned_classes({"ft_grid": ft, "ht_grid": j.sum(axis=(2, 3))[None, ...],
                               "htft": htft[None, :], "kg2": np.array([j[second_kg].sum()]),
                               "both_kg": np.array([j[second_kg & (h1 > 0) & (a1 > 0)].sum()]),
                               "six": np.array([j[h + a >= 6].sum()])})


def _selection_probs(pred):
    return {key: v[0].tolist() for key, v in pred.items()}


def _quotes(match):
    try:
        x12 = np.asarray(match["ref_1x2"], float)
        line, totals = match["ref_ou"]
        totals = np.asarray(totals, float)
        if float(line) != 2.5 or x12.shape != (3,) or totals.shape != (2,):
            return None
        all_prices = np.r_[x12, totals]
        if not np.isfinite(all_prices).all() or (all_prices <= 1).any():
            return None
        return x12, totals
    except (KeyError, TypeError, ValueError):
        return None


@_serial_ledger
def freeze_batch(ledger_path: Path, matches, priced, *, now: dt.datetime | None = None) -> int:
    """Capture both model versions together on the first eligible pre-kickoff observation."""
    now = _utc(now if now is not None else dt.datetime.now(UTC))
    if now is None:
        return 0
    records = load_ledger(ledger_path)
    params = ym.load_params()
    try:
        if dt.date.fromisoformat(params.get("olusturma", "")) >= now.astimezone(TSI).date():
            return 0  # no guessing about an intraday build's precedence
        gsm = params["durum_carpani"]
        mh, ma = (np.asarray(gsm[key], float)[None, :] for key in ("ev", "dep"))
        if mh.shape != (1, 3) or ma.shape != (1, 3) or not np.isfinite([mh, ma]).all() or min(mh.min(), ma.min()) <= 0:
            return 0
    except (ValueError, KeyError, TypeError):
        return 0
    revision, calibration = _model_revision(), _fingerprint(params)
    added = 0
    for m in matches:
        code = m.get("code")
        ko, price, captured = (_utc(m.get(k)) for k in ("kickoff_iso", "ref_fetched_utc", "nesine_captured_utc"))
        if not (m.get("status") == "fiyatlandı" and code in priced and m.get("reference") and m.get("home")
                and m.get("away") and ko and price and captured and price <= now < ko and captured <= now
                and now - price <= MAX_REF_AGE and now - captured <= MAX_NESINE_AGE
                and m.get("derivatives_priced") is not False):
            continue
        members = m.get("reference_members", [{"source": m["reference"], "at": price.isoformat()}])
        inputs = [members] + [m[market] for market in ("ref_1x2_members", "ref_ou_members") if market in m]
        if any(not isinstance(group, list) or not group for group in inputs):
            continue
        if any(not isinstance(member, dict) or not member.get("source") or (at := _utc(member.get("at"))) is None
               or not dt.timedelta(0) <= now - at <= MAX_REF_AGE for group in inputs for member in group):
            continue
        key = f"{code}|{ko.isoformat()}|{m['home']}|{m['away']}"
        if key in records:
            continue
        quotes = _quotes(m)
        if quotes is None:
            continue
        x12, totals = quotes
        p = ym.devig(x12[None, :])[0]
        po = ym.devig(totals[None, :])[0, 0]
        lh, la = _inverter().invert([p[0]], [p[2]], [po])
        share = league_first_half_share(m.get("league")) or ym.DEFAULT_FIRST_HALF_SHARE
        try:
            live = _serving_probs(priced[code]["joint"])
        except (ValueError, KeyError, TypeError):
            continue
        joint = js.aligned_classes(js.joint_score(lh, la, share, share, mh, ma))
        row = {"id": key, "schema": 1, "code": code, "home": m["home"], "away": m["away"],
               "kickoff_utc": ko.isoformat(), "decision_utc": now.isoformat(),
               "reference": m["reference"], "reference_members": members, "reference_captured_utc": price.isoformat(),
               "ref_1x2_members": m.get("ref_1x2_members"), "ref_ou_members": m.get("ref_ou_members"),
               "nesine_captured_at": captured.isoformat(), "model_revision": revision,
               "calibration_sha256": calibration,
               "inputs": {"ref_1x2": x12.tolist(), "ref_ou25": totals.tolist(), "share": share,
                          "second_half_state_h": mh[0].tolist(), "second_half_state_a": ma[0].tolist()},
               "forecasts": dict(zip(MODELS, map(_selection_probs, (live, joint)), strict=True))}
        if _frozen_fixture(row) is None:
            continue  # do not persist evidence that cannot later enter the scorecard
        row["sha256"] = _fingerprint(row)
        records[key] = row
        added += 1
    if added:
        save_ledger(ledger_path, records)
    return added


def _valid_scores(result):
    if not isinstance(result, dict) or not isinstance(result.get("status"), str) or result["status"] not in FINISHED:
        return None
    return confirmed_result_scores(result)


_KEYS = ("ms_result", "ht", "ft", "htft", "kg2", "both_kg", "six")
_VECTOR_SIZES = {"ms_result": 3, "ht": len(ym.HT_SCORES) + 1,
                 "ft": len(ym.FT_SCORES) + 1, "htft": 9}
_TOL = 1e-7


def _distribution_ok(raw):
    if not isinstance(raw, dict) or set(raw) != set(_KEYS):
        return False
    vectors = {}
    for key, value in raw.items():
        if key in _VECTOR_SIZES:
            if not isinstance(value, list) or len(value) != _VECTOR_SIZES[key]:
                return False
            if any(type(x) not in (int, float) or not 0 <= x <= 1 for x in value):
                return False
            values = np.asarray(value, dtype=float)
            if abs(values.sum() - 1) > _TOL:
                return False
            vectors[key] = values
        elif type(value) not in (int, float) or not 0 <= value <= 1:
            return False

    htft = vectors["htft"].reshape(3, 3)
    if not np.allclose(htft.sum(axis=0), vectors["ms_result"], rtol=0, atol=_TOL):
        return False
    for name, scores, marginals in (("ht", ym.HT_SCORES, htft.sum(axis=1)),
                                    ("ft", ym.FT_SCORES, htft.sum(axis=0))):
        outcome = [0 if h > a else 1 if h == a else 2 for h, a in scores]
        v = vectors[name]
        shelf = np.bincount(outcome, weights=v[:-1], minlength=3)
        if np.any(marginals + _TOL < shelf) or np.any(marginals - _TOL > shelf + v[-1]):
            return False

    ht, ft = vectors["ht"], vectors["ft"]
    first_btts_upper = sum(p for p, (h, a) in zip(ht[:-1], ym.HT_SCORES) if h > 0 and a > 0) + ht[-1]
    six_lower = sum(p for p, (h, a) in zip(ft[:-1], ym.FT_SCORES) if h + a >= 6)
    return (raw["both_kg"] <= min(raw["kg2"], first_btts_upper) + _TOL
            and six_lower - _TOL <= raw["six"] <= six_lower + ft[-1] + _TOL)


def _frozen_fixture(rec):
    if type(rec.get("schema")) is not int or rec["schema"] != 1:
        return None
    ko, decision = (_utc(rec.get(key)) for key in ("kickoff_utc", "decision_utc"))
    if not (ko and decision and decision < ko):
        return None
    code, teams = rec.get("code"), fixture_teams(rec.get("home"), rec.get("away"))
    if type(code) is not int or code <= 0 or teams is None or teams[0] == teams[1]:
        return None

    def fresh(value, age):
        at = _utc(value)
        return at is not None and dt.timedelta(0) <= decision - at <= age

    if not (isinstance(rec.get("reference"), str) and rec["reference"].strip()
            and fresh(rec.get("reference_captured_utc"), MAX_REF_AGE)
            and fresh(rec.get("nesine_captured_at"), MAX_NESINE_AGE)):
        return None
    for key in ("reference_members", "ref_1x2_members", "ref_ou_members"):
        group = rec.get(key)
        if group is None and key != "reference_members":
            continue  # older schema-1 rows used a common reference for both markets
        if not isinstance(group, list) or not group or any(
            not isinstance(member, dict) or not isinstance(member.get("source"), str)
            or not member["source"].strip() or not fresh(member.get("at"), MAX_REF_AGE) for member in group
        ):
            return None
    inputs = rec.get("inputs")
    if not isinstance(inputs, dict) or _quotes({"ref_1x2": inputs.get("ref_1x2"),
                                                "ref_ou": (2.5, inputs.get("ref_ou25"))}) is None:
        return None
    forecasts = rec.get("forecasts")
    if not isinstance(forecasts, dict) or set(forecasts) != set(MODELS):
        return None
    if not all(_distribution_ok(forecasts[name]) for name in MODELS):
        return None
    return (code, ko, teams), decision


def scorecard(paths, results):
    """Pair on explicit HT and regulation FT; absent/void/conflicting inputs stay ungraded."""
    y = {key: [] for key in _KEYS}
    paired = {name: {key: [] for key in y} for name in MODELS}
    invalid, pending = 0, 0
    weeks, market_odds = [], []
    fixtures = defaultdict(list)
    for path in paths:
        for saved in load_ledger(path).values():
            if not isinstance(saved, dict):
                invalid += 1
                continue
            rec = dict(saved)
            digest = rec.pop("sha256", None)
            binding = _frozen_fixture(rec) if _fingerprint(rec) == digest else None
            if binding is None:
                invalid += 1
                continue
            fixture, decision = binding
            fixtures[fixture].append((decision, digest, rec))

    eligible_results = defaultdict(list)
    for (code, ko, _teams), observations in fixtures.items():
        earliest = min(observation[0] for observation in observations)
        first = [record for record in observations if record[0] == earliest]
        if len({observation[1] for observation in first}) != 1:
            invalid += len(first)
            continue
        rec = first[0][2]
        result_key = (ko.astimezone(TSI).date().isoformat(), code)
        official = results.get(result_key)
        scores = _valid_scores(official)
        if scores is None or not result_matches_fixture(rec, official, require_evidence=True):
            pending += 1
            continue
        eligible_results[result_key].append((rec, scores))

    for result_key in sorted(eligible_results):
        candidates = eligible_results[result_key]
        if len(candidates) != 1:  # one provider result cannot certify two distinct forecasts
            pending += len(candidates)
            continue
        rec, (ht, ft) = candidates[0]
        iso = dt.date.fromisoformat(result_key[0]).isocalendar()
        weeks.append(f"{iso.year}-W{iso.week:02d}")
        market_odds.append(rec["inputs"]["ref_1x2"])

        def result_code(score):
            return "1" if score[0] > score[1] else ("0" if score[0] == score[1] else "2")

        y["ht"].append(ym.HT_SCORES.index(ht) if ht in ym.HT_SCORES else len(ym.HT_SCORES))
        y["ft"].append(ym.FT_SCORES.index(ft) if ft in ym.FT_SCORES else len(ym.FT_SCORES))
        y["htft"].append(ym.HTFT_LABELS.index(f"{result_code(ht)}/{result_code(ft)}"))
        y["ms_result"].append(y["htft"][-1] % 3)
        kg2 = all(f > h for h, f in zip(ht, ft, strict=True))
        y["kg2"].append(int(kg2))
        y["both_kg"].append(int(all(ht) and kg2))
        y["six"].append(int(sum(ft) >= 6))
        for name, data in paired.items():
            for key in data:
                data[key].append(rec["forecasts"][name][key])
    report = {"n_paired": len(y["ft"]), "n_by_market": {key: len(values) for key, values in y.items()},
              "n_pending_or_ungradable": pending, "n_invalid": invalid, "models": {}}
    if not y["ft"]:
        return report
    for name, data in paired.items():
        report["models"][name] = metrics = {}
        for key, forecasts in data.items():
            p, truth = np.array(forecasts), np.array(y[key])
            stats = bt.multi_metrics(p, truth) if p.ndim == 2 else bt.binary_metrics(p, truth)
            if key in ("ht", "ft"):
                stats.update(top1=js.exact_top_k(p, truth, 1), top3=js.exact_top_k(p, truth, 3))
            if key == "ms_result":
                stats["top1"] = float((p.argmax(axis=1) == truth).mean())
            metrics[key] = stats
    # Same fixtures and timestamped 1X2 anchors, not a later/closing market.
    result_y = np.asarray(y["ms_result"])
    market = ym.devig(np.asarray(market_odds, dtype=float))
    report["baseline_market_1x2"] = {
        **bt.multi_metrics(market, result_y), "top1": float((market.argmax(axis=1) == result_y).mean()),
    }
    report["paired_loss_deltas"] = {
        "challenger_minus_incumbent": {
            key: js.week_block_delta(
                bt.per_row_ll(np.asarray(paired["ortak_durum"][key]), np.asarray(truth))
                - bt.per_row_ll(np.asarray(paired["mevcut_ortak"][key]), np.asarray(truth)), weeks,
            ) for key, truth in y.items()
        },
        "models_minus_market_1x2": {
            name: js.week_block_delta(bt.per_row_ll(np.asarray(data["ms_result"]), result_y)
                                      - bt.per_row_ll(market, result_y), weeks)
            for name, data in paired.items()
        },
    }
    return report
