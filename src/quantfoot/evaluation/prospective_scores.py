"""First-observation, per-AI score archive; no changes to the serving model."""

from __future__ import annotations

import datetime as dt
from functools import lru_cache
from pathlib import Path

import numpy as np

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
        row["sha256"] = _fingerprint(row)
        records[key] = row
        added += 1
    if added:
        save_ledger(ledger_path, records)
    return added


def _valid_scores(result):
    if not result or result.get("completed") is not True:
        return None
    ht, ft = result.get("ht"), result.get("ft90")
    if not isinstance(ht, (tuple, list)) or not isinstance(ft, (tuple, list)) or len(ht) != 2 or len(ft) != 2:
        return None
    if not all(type(n) is int and n >= 0 for n in (*ht, *ft)) or any(h > f for h, f in zip(ht, ft)):
        return None
    return tuple(ht), tuple(ft)


def scorecard(paths, results):
    """Paired comparison on validated final scores only; absent/void/partial stay ungraded."""
    y = {key: [] for key in ("ms_result", "ht", "ft", "htft", "kg2", "both_kg", "six")}
    paired = {name: {key: [] for key in y} for name in MODELS}
    seen = set()
    invalid, pending = 0, 0
    for path in paths:
        for saved in load_ledger(path).values():
            rec = dict(saved)
            digest = rec.pop("sha256", None)
            ko, decision = _utc(rec.get("kickoff_utc")), _utc(rec.get("decision_utc"))
            if rec.get("schema") != 1 or _fingerprint(rec) != digest or not (ko and decision and decision < ko):
                invalid += 1
                continue
            result_key = (ko.astimezone(TSI).date().isoformat(), rec["code"])
            if result_key in seen:
                continue
            seen.add(result_key)
            result = _valid_scores(results.get(result_key))
            if result is None:
                pending += 1
                continue
            ht, ft = result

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
    report = {"n_paired": len(y["ft"]), "n_pending_or_ungradable": pending, "n_invalid": invalid, "models": {}}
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
    return report
