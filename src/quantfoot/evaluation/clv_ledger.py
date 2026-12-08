"""Automated per-AI Nesine opening-vs-closing CLV ledger (Roadmap P0-1 & Gap Analysis §8 #3).

Strictly adheres to AGENTS.md / GEMINI.md isolation rules:
  * Reads and writes ONLY inside the active AI's own folder (`tahminler/<QUANTFOOT_AI>/`).
  * Never opens, lists, or touches any other AI's prediction folder.

Tracks every recommended pick (`mac_tahminleri.csv` & `kuponlar.csv`) with:
  - Taken soft odds (Nesine) and opening sharp fair probability (`p_open_sharp`)
  - Pre-kickoff sharp closing fair probability (`p_close_sharp`) updated via `update_closing_lines`
  - Exact Closing Line Value (`clv = odds_taken * p_close_sharp - 1.0`)
  - Opening-to-closing sharp steam (`steam_delta_p = p_close_sharp - p_open_sharp`)
  - Official settlement outcome (`won`) and 1u flat return
  - Statistical summary combining `clv_significance`, exact bin-free `corp_reliability_decomposition`,
    and `steam_aligned` vs `steam_against` splits.
"""

from __future__ import annotations

from collections import defaultdict
import csv
import datetime as dt
import json
import hashlib
from functools import wraps
import os
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Mapping

import numpy as np
from filelock import FileLock

from quantfoot.data.match_results import FINISHED
from quantfoot.evaluation.auto_learn import market_family
from quantfoot.evaluation.clv_tracker import (
    clv_significance,
    compute_clv,
    corp_reliability_decomposition,
)
from quantfoot.data.fixture_time import result_matches_fixture
from quantfoot.evaluation.coupon_history import coupon_is_published
from quantfoot.evaluation.settlement import BetResult, _pair, settle_result, stake_sensitive_market
from quantfoot.settings import SHARP_SOURCE_PREFIXES


def _canonical_name(name: str | None) -> str:
    from quantfoot.markets.market_diagnosis import canonical_name
    return canonical_name(name)

UTC = dt.timezone.utc
CLOSING_WINDOW = dt.timedelta(minutes=30)
MAX_NESINE_AGE = dt.timedelta(minutes=15)
MAX_REF_AGE = dt.timedelta(hours=4)
_EVIDENCE_FIELDS = (
    "id", "kickoff_utc", "recorded_at", "snapshot_at", "nesine_captured_at",
    "market_key", "match", "p_model", "odds_taken", "p_open_sharp", "ref_source",
    "opening_quote_at", "model_revision", "inputs_sha256",
)


def _utc(value: Any) -> dt.datetime | None:
    try:
        stamp = value if isinstance(value, dt.datetime) else dt.datetime.fromisoformat(str(value))
        return stamp.astimezone(UTC) if stamp.utcoffset() is not None else None
    except (ValueError, TypeError, OverflowError):
        return None


def _fingerprint(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def _evidence_hash(row: Mapping[str, Any]) -> str:
    fields = {k: row.get(k) for k in _EVIDENCE_FIELDS}
    if "quote_provenance_v" in row:
        fields["quote_provenance_v"] = row["quote_provenance_v"]
    if row.get("coupon_file"):
        fields.update({k: row.get(k) for k in ("coupon_file", "decision_utc", "source_file", "code", "selection")})
    return _fingerprint(fields)


def _verified(row: Mapping[str, Any]) -> bool:
    return (row.get("evidence_v") == 1 and row.get("forecast_sha256") == _evidence_hash(row)
            and (row.get("source_file") != "kuponlar.csv" or bool(row.get("coupon_file"))))


def _model_revision() -> str | None:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=Path(__file__).resolve().parents[3],
            stderr=subprocess.DEVNULL, text=True, timeout=2,
        ).strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def _serial_ledger(fn):
    @wraps(fn)
    def wrapper(ledger_path, *args, **kwargs):
        ledger_path = Path(ledger_path)
        ledger_path.parent.mkdir(parents=True, exist_ok=True)
        with FileLock(str(ledger_path) + ".lock", timeout=10):
            return fn(ledger_path, *args, **kwargs)
    return wrapper


def _flt(val: Any) -> float | None:
    if val is None or val == "":
        return None
    try:
        v = float(str(val).replace(",", "."))
        return v if np.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def _entry_key(date_str: str, code: int, sel_name: str, source_file: str) -> str:
    return f"{date_str}|{code}|{sel_name}|{source_file}"


def load_ledger(ledger_path: Path) -> dict[str, dict[str, Any]]:
    records: dict[str, dict[str, Any]] = {}
    if not ledger_path.exists():
        return records
    for line in ledger_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(rec, dict):
            continue
        key = rec.get("id")
        if key:
            records[str(key)] = rec
    return records


def save_ledger(ledger_path: Path, records: Mapping[str, Mapping[str, Any]]) -> None:
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps(records[k], ensure_ascii=False) for k in sorted(records.keys())]
    # Replace atomically; readers see either the previous or the complete new ledger.
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=ledger_path.parent, delete=False, mode="w", encoding="utf-8") as fh:
            temp = Path(fh.name)
            fh.write("\n".join(lines) + ("\n" if lines else ""))
        os.replace(temp, ledger_path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def direct_quote_identity(match: Mapping[str, Any], selection: Mapping[str, Any]) -> tuple[str | None, dt.datetime | None]:
    """Resolve the source and effective stamp of a direct price, never a consensus."""
    source = selection.get("clv_ref_source")
    if selection.get("direct") is not True or not isinstance(source, str) or not source:
        return None, None
    if any(k in selection for k in ("reference_members", "ref_fetched_utc")) or "reference_members" in match:
        members = selection.get("reference_members")
        quote_at = _utc(selection.get("ref_fetched_utc"))
        if (isinstance(members, list) and len(members) == 1 and isinstance(members[0], Mapping)
                and members[0].get("source") == source and quote_at and _utc(members[0].get("at")) == quote_at):
            return source, quote_at
        return None, None
    # Older single-source data can only be reused when the known mixed-book
    # parser was not involved and no composite evidence was advertised.
    if source == match.get("reference") and "theoddsapi" not in source.lower() and " + " not in source:
        return source, _utc(match.get("ref_fetched_utc"))
    return None, None


def _index_ng_selections(payload: Mapping[str, Any]) -> dict[tuple[int, str], dict[str, Any]]:
    out: dict[tuple[int, str], dict[str, Any]] = {}
    ambiguous: set[tuple[int, str]] = set()
    for m in payload.get("matches") or []:
        try:
            code = int(m["code"])
        except (KeyError, TypeError, ValueError):
            continue
        match = f"{m['home']} - {m['away']}" if m.get("home") and m.get("away") else ""
        for sel in m.get("selections") or []:
            cname = _canonical_name(sel.get("name"))
            if not cname:
                continue
            key = (code, cname)
            if key in out:
                ambiguous.add(key)
                continue
            source, quote_at = direct_quote_identity(m, sel)
            out[key] = {
                "fair_prob": _flt(sel.get("fair_prob")),
                "odds": _flt(sel.get("odds")),
                "market_key": sel.get("key"),
                "ref_source": source,
                "quote_at": quote_at,
                "nesine_at": _utc(m.get("nesine_captured_utc")),
                "kickoff": _utc(m.get("kickoff_iso")),
                "match": match,
            }
    return {k: v for k, v in out.items() if k not in ambiguous}


def _reference_quote(info: Mapping[str, Any], snapshot_at: dt.datetime, kickoff: dt.datetime) -> bool:
    p, quote_at, source = (info.get(k) for k in ("fair_prob", "quote_at", "ref_source"))
    return bool(isinstance(source, str) and source.startswith(SHARP_SOURCE_PREFIXES) and p is not None and 0 < p < 1 and quote_at is not None
                and quote_at <= snapshot_at < kickoff and snapshot_at - quote_at <= MAX_REF_AGE)


def _coupon_evidence(day_dir: Path, row: Mapping[str, Any], code: int, cname: str,
                     odds: float, p_model: float, now: dt.datetime, cache: dict) -> dict:
    stem = row.get("kupon")
    if not isinstance(stem, str) or not stem.startswith("kupon_") or Path(stem).name != stem:
        return {}
    path = day_dir / f"{stem}.json"
    if stem not in cache:
        try:
            data = json.loads(path.read_text(encoding="utf-8")) if path.resolve().parent == day_dir else {}
        except (OSError, ValueError):
            data = {}
        cache[stem] = data if isinstance(data, dict) else {}
    data = cache[stem]
    if not coupon_is_published(path, data):
        return {}
    kickoff, observed, decision = (_utc(row.get(k)) for k in ("kickoff_iso", "odds_observed_at", "decision_utc"))
    if not (kickoff and observed and decision and _utc(data.get("decision_utc")) == decision
            and observed <= decision <= now < kickoff and decision - observed <= MAX_NESINE_AGE
            and row.get("odds_source") == "nesine_bulletin"):
        return {}
    try:
        number = int(row.get("kupon_no") or 0)
        if number < 1:
            return {}
        legs = data["coupons"][number - 1]["legs"]
        matches = [s for s in legs if str(s.get("code")) == str(code) and _canonical_name(s.get("name")) == cname]
        if len(matches) != 1:
            return {}
        leg = matches[0]
    except (KeyError, TypeError, IndexError, ValueError, AttributeError):
        return {}
    gp = _flt(leg.get("p"))
    if not (gp is not None and _flt(f"{gp:.4f}") == p_model and leg.get("match") == row.get("mac")
            and isinstance(leg.get("key"), str) and leg["key"]
            and _flt(leg.get("odds")) == odds and all(leg.get(k) == row.get(k)
                for k in ("kickoff_iso", "odds_observed_at", "odds_source"))):
        return {}
    reference = leg.get("opening_reference")
    reference = reference if isinstance(reference, dict) else {}
    return {"kickoff": kickoff, "nesine_at": observed, "market_key": leg["key"], "match": leg["match"],
            "fair_prob": _flt(reference.get("fair_prob")), "ref_source": reference.get("source"),
            "quote_at": _utc(reference.get("at")), "decision": decision, "coupon_file": path.name}


def record_daily_picks(ai_dir: Path, date_str: str, *, ledger_path: Path | None = None,
                       now: dt.datetime | None = None) -> dict[str, Any]:
    """Freeze first observed decision for each fixture, market and output before kickoff."""
    if dt.date.fromisoformat(date_str).isoformat() != date_str:
        raise ValueError("date_str must be YYYY-MM-DD")
    ai_root = Path(ai_dir).resolve()
    return _record_picks(ledger_path or (ai_root / "clv_defteri.jsonl"), ai_root / date_str, date_str, now)


@_serial_ledger
def _record_picks(lpath: Path, day_dir: Path, date_str: str, now: dt.datetime | None) -> dict[str, Any]:
    records = load_ledger(lpath)
    ng_path = day_dir / "nesine_global.json"
    try:
        raw = json.loads(ng_path.read_text(encoding="utf-8"))
        payload = raw if isinstance(raw, Mapping) else {}
    except (OSError, ValueError):
        payload = {}
    now = _utc(now if now is not None else dt.datetime.now(UTC))
    snapshot_at = _utc(payload.get("generated_at"))
    added = 0
    if now is None:
        return {"ledger_path": str(lpath), "added": 0, "total_entries": len(records)}
    ng_idx = (_index_ng_selections(payload)
              if snapshot_at and snapshot_at <= now and now - snapshot_at <= MAX_NESINE_AGE else {})
    revision = _model_revision()
    coupon_cache: dict = {}
    for fname in ("mac_tahminleri.csv", "kuponlar.csv"):
        csv_path = day_dir / fname
        if not csv_path.exists():
            continue
        with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                code_s = str(row.get("nesine_kodu") or row.get("code") or "").strip()
                if not code_s.isdigit():
                    continue
                code = int(code_s)
                cname = _canonical_name(row.get("secim_adi") or row.get("secim") or row.get("selection"))
                odds = _flt(row.get("nesine_oran") or row.get("odds"))
                p_model = _flt(row.get("olasilik") or row.get("p"))
                if not cname or odds is None or odds <= 1 or p_model is None or not 0 < p_model < 1:
                    continue
                is_coupon = fname == "kuponlar.csv"
                if is_coupon:
                    info = _coupon_evidence(day_dir, row, code, cname, odds, p_model, now, coupon_cache)
                    if not info:
                        continue
                    evidence_at = info["decision"]
                else:
                    info = ng_idx.get((code, cname), {})
                    evidence_at = snapshot_at
                kickoff, captured, market_key, match = (info.get(k) for k in ("kickoff", "nesine_at", "market_key", "match"))
                if not (kickoff and captured and market_key and match and row.get("mac") == match
                        and (is_coupon or (captured <= evidence_at <= now < kickoff and now - captured <= MAX_NESINE_AGE
                                           and info.get("odds") == odds))):
                    continue
                key = ("v2|" if is_coupon else "v1|") + _entry_key(date_str, code, cname, fname)
                if key in records:
                    continue
                valid_ref = _reference_quote(info, evidence_at, kickoff)
                p_open = info["fair_prob"] if valid_ref else None
                rec = {
                    "id": key, "evidence_v": 1, "quote_provenance_v": 2, "date": date_str, "code": code, "match": match,
                    "source_file": fname, "selection": cname, "family": market_family(cname),
                    "market_key": market_key, "odds_taken": odds, "p_model": p_model,
                    "p_open_sharp": p_open, "ev_open": round(p_open * odds - 1, 5) if p_open is not None else None,
                    "direct": valid_ref, "ref_source": info["ref_source"] if valid_ref else None,
                    "opening_quote_at": info["quote_at"].isoformat() if valid_ref else None,
                    "recorded_at": now.isoformat(), "snapshot_at": evidence_at.isoformat(),
                    "nesine_captured_at": captured.isoformat(), "kickoff_utc": kickoff.isoformat(),
                    "model_revision": revision,
                    "inputs_sha256": _fingerprint({"row": row, "snapshot": evidence_at.isoformat(), "quote": {
                        k: (v.isoformat() if isinstance(v, dt.datetime) else v) for k, v in info.items()
                    }}),
                    "p_close_sharp": None, "clv": None, "steam_delta_p": None, "won": None, "flat_pnl": None,
                }
                if is_coupon:
                    rec.update(coupon_file=info["coupon_file"], decision_utc=evidence_at.isoformat())
                rec["forecast_sha256"] = _evidence_hash(rec)
                records[key] = rec
                added += 1
    if added:
        save_ledger(lpath, records)
    return {"ledger_path": str(lpath), "added": added, "total_entries": len(records)}


def _closing_hash(row: Mapping[str, Any]) -> str:
    return _fingerprint({k: row.get(k) for k in ("forecast_sha256", "closing_quote_at", "closing_snapshot_at",
                                                 "p_close_sharp", "clv", "steam_delta_p")})


def _closing_verified(row: Mapping[str, Any]) -> bool:
    if row.get("quote_provenance_v") != 2 or row.get("closing_sha256") != _closing_hash(row):
        return False
    close, snapshot, kickoff, decision = (_utc(row.get(k)) for k in
        ("closing_quote_at", "closing_snapshot_at", "kickoff_utc",
         "decision_utc" if row.get("coupon_file") else "recorded_at"))
    p, odds, opening = (_flt(row.get(k)) for k in ("p_close_sharp", "odds_taken", "p_open_sharp"))
    return bool(close and snapshot and kickoff and decision and decision < close <= snapshot < kickoff
                and kickoff - CLOSING_WINDOW <= close and p is not None and 0 < p < 1
                and odds is not None and odds > 1 and opening is not None and 0 < opening < 1
                and _flt(row.get("clv")) == round(compute_clv(odds, closing_fair_prob=p), 5)
                and _flt(row.get("steam_delta_p")) == round(p - opening, 5))


def verified_coupon_closings(ledger_path: Path, *, now: dt.datetime,
                             date: str | None = None) -> list[dict[str, Any]]:
    """Return only completed-time, evidence-backed coupon CLV observations, one per fixture/market."""
    now = _utc(now)
    if now is None:
        return []
    unique = {}
    records = sorted(load_ledger(ledger_path).values(),
                     key=lambda r: str(r.get("decision_utc") or ""))
    for r in records:
        if (r.get("source_file") != "kuponlar.csv" or not r.get("coupon_file")
                or (date is not None and r.get("date") != date)
                or not _verified(r) or not _closing_verified(r)):
            continue
        kickoff = _utc(r["kickoff_utc"])
        decision = _utc(r.get("decision_utc"))
        received = _utc(r.get("nesine_captured_at"))
        opening = _utc(r.get("opening_quote_at"))
        source = r.get("ref_source")
        if not (received and decision and kickoff <= now and received <= decision
                and decision - received <= MAX_NESINE_AGE
                and opening and opening <= decision and decision - opening <= MAX_REF_AGE
                and isinstance(source, str) and source.startswith(SHARP_SOURCE_PREFIXES)):
            continue
        identity = (r.get("code"), kickoff, r.get("match"), r.get("market_key"), r.get("selection"))
        unique.setdefault(identity, r)
    return list(unique.values())


@_serial_ledger
def update_closing_lines(
    ledger_path: Path, closing_ng_payload: Mapping[str, Any], *, date_filter: str | None = None,
    now: dt.datetime | None = None,
) -> dict[str, Any]:
    """Use the latest observed direct quote in the last 30 minutes; never a live/post-match quote."""
    records = load_ledger(ledger_path)
    close_idx = _index_ng_selections(closing_ng_payload)
    snapshot_at = _utc(closing_ng_payload.get("generated_at"))
    now = _utc(now if now is not None else dt.datetime.now(UTC))
    updated = 0
    if snapshot_at is not None and now is not None and snapshot_at <= now:
        for rec in records.values():
            if (not _verified(rec) or rec.get("quote_provenance_v") != 2 or rec.get("p_open_sharp") is None
                    or (date_filter and rec.get("date") != date_filter)):
                continue
            info = close_idx.get((int(rec["code"]), str(rec["selection"])), {})
            kickoff = _utc(rec.get("kickoff_utc"))
            quote_at = info.get("quote_at")
            previous = _utc(rec["closing_quote_at"] if _closing_verified(rec)
                            else rec.get("decision_utc") or rec.get("recorded_at"))
            if not (kickoff and previous and info.get("kickoff") == kickoff and info.get("match") == rec["match"]
                    and info.get("market_key") == rec["market_key"] and info.get("ref_source") == rec["ref_source"]
                    and _reference_quote(info, snapshot_at, kickoff) and quote_at > previous
                    and kickoff - CLOSING_WINDOW <= quote_at):
                continue
            p_close = info["fair_prob"]
            rec.update(p_close_sharp=p_close,
                       clv=round(compute_clv(rec["odds_taken"], closing_fair_prob=p_close), 5),
                       steam_delta_p=round(p_close - rec["p_open_sharp"], 5),
                       closing_quote_at=quote_at.isoformat(), closing_snapshot_at=snapshot_at.isoformat(),
                       closed_at=now.isoformat())
            rec["closing_sha256"] = _closing_hash(rec)
            updated += 1
    if updated:
        save_ledger(ledger_path, records)
    return {"updated_closing": updated, "total_entries": len(records)}


@_serial_ledger
def settle_ledger(
    ledger_path: Path,
    results_by_code: Mapping[int, Mapping[str, Any]],
    *,
    date_filter: str | None = None,
) -> dict[str, Any]:
    """Settle completed picks in the CLV ledger using official HT/FT90 results."""
    records = load_ledger(ledger_path)
    settled = invalidated = 0

    for rec in records.values():
        if date_filter and rec.get("date") != date_filter:
            continue
        name = str(rec.get("selection") or "")
        special = stake_sensitive_market(name)
        if not _verified(rec):
            continue
        res = results_by_code.get(int(rec["code"]))
        if (not res or not result_matches_fixture(rec, res, require_evidence=True)
                or (res.get("status") is not None and res.get("status") not in FINISHED)):
            continue
        # Nesine's result parser preserves 90-minute-only data without changing
        # "completed" for its older consumers that require a halftime score.
        if (res.get("regulation_verified") is True and res.get("ht") is None
                and res.get("status") in FINISHED and not res.get("result_conflict")):
            res = {**res, "completed": True}
        try:
            outcome = settle_result(name, res)
        except (ValueError, KeyError, IndexError):
            outcome = None
        ft, ht = _pair(res.get("ft90")), _pair(res.get("ht"))
        if (res.get("completed") is not True or res.get("result_conflict") or ft is None
                or (res.get("ht") is not None and (ht is None or any(a > b for a, b in zip(ht, ft, strict=True))))):
            continue
        evidence = {"ft90": list(ft), "ht": list(ht) if ht is not None else None}
        pnl = outcome.net_return(rec.get("odds_taken")) if outcome is not None else None
        prior = rec.get("settlement")
        old_score = rec.get("result_score")
        graded_before = prior is not None or type(rec.get("won")) is bool
        if pnl is None:
            # Only a contradictory *verified* new score invalidates an old grade.
            # A missing half on a repeat of the same final is not evidence that the old half was wrong.
            prior_verified = old_score if isinstance(old_score, dict) else {}
            prior_ft, prior_ht = _pair(prior_verified.get("ft90")), _pair(prior_verified.get("ht"))
            changed = (prior_ft is not None and prior_ft != ft) or (
                prior_ht is not None and ht is not None and prior_ht != ht)
            if graded_before and changed:
                rec.setdefault("settlement_revisions", []).append({
                    "settlement": prior, "won": rec.get("won"), "flat_pnl": rec.get("flat_pnl"), "result_score": old_score,
                })
                rec.update(settlement=None, won=None, flat_pnl=None, result_score=evidence,
                           settlement_pending="verified_score_revision")
                invalidated += 1
            continue
        if prior == outcome.value and old_score == evidence:
            continue
        if graded_before and (prior != outcome.value or old_score not in (None, evidence)):
            rec.setdefault("settlement_revisions", []).append({
                "settlement": prior, "won": rec.get("won"), "flat_pnl": rec.get("flat_pnl"), "result_score": old_score,
            })
        rec.pop("settlement_pending", None)
        rec["settlement"] = outcome.value
        rec["result_score"] = evidence
        rec["won"] = None if special else outcome.binary
        rec["flat_pnl"] = round(pnl, 4)
        settled += 1

    if settled or invalidated:
        save_ledger(ledger_path, records)
    return {"settled": settled, "invalidated": invalidated, "total_entries": len(records)}


def summarize_clv_ledger(ledger_path: Path) -> dict[str, Any]:
    """Compute CLV significance, CORP reliability, steam-direction split, and family metrics."""
    all_records = list(load_ledger(ledger_path).values())
    verified = [r for r in all_records if _verified(r)]
    # Keep both source files in the audit ledger but count the first decision
    # per fixture and selection only once in metrics, regardless of outcome.
    unique = {}
    for r in sorted(verified, key=lambda r: (r.get("decision_utc") or r["recorded_at"], r["id"])):
        key = (r["code"], r["kickoff_utc"], r["market_key"], r["selection"])
        unique.setdefault(key, r)
    records = list(unique.values())
    closing = [r for r in records if _closing_verified(r)]
    clv_rep = clv_significance(
        [float(r["clv"]) for r in closing],
        groups=[(r["code"], r["kickoff_utc"]) for r in closing],
    )

    states = {state.value for state in BetResult}

    def economic(row):
        annotated = row.get("settlement") in states
        legacy_binary = type(row.get("won")) is bool and not stake_sensitive_market(str(row.get("selection") or ""))
        pnl = row.get("flat_pnl")
        return (annotated or legacy_binary) and type(pnl) in (int, float) and np.isfinite(pnl)

    def binary(row):
        return type(row.get("won")) is bool and not stake_sensitive_market(str(row.get("selection") or ""))

    settled = [r for r in records if economic(r)]
    binary_settled = [r for r in settled if binary(r)]
    flat_roi = round(float(np.mean([r["flat_pnl"] for r in settled])), 5) if settled else None
    if binary_settled:
        y_true = np.array([float(r["won"]) for r in binary_settled])
        y_prob = np.array([float(r["p_model"]) for r in binary_settled])
        corp = corp_reliability_decomposition(y_true, y_prob).__dict__
        hit_rate = round(float(np.mean(y_true)), 5)
    else:
        corp = hit_rate = None

    by_steam: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_family: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in records:
        by_family[str(r.get("family") or "Diğer")].append(r)
        dp = r.get("steam_delta_p") if _closing_verified(r) else None
        if dp is not None:
            if float(dp) >= 0.02:
                by_steam["steam_aligned (>=+2pp)"].append(r)
            elif float(dp) <= -0.02:
                by_steam["steam_against (<=-2pp)"].append(r)
            else:
                by_steam["steam_neutral (-2pp..+2pp)"].append(r)

    def _bucket_stats(items: list[dict[str, Any]]) -> dict[str, Any]:
        c_vals = [float(x["clv"]) for x in items if _closing_verified(x)]
        s_items = [x for x in items if economic(x)]
        b_items = [x for x in s_items if binary(x)]
        return {
            "n": len(items),
            "n_clv": len(c_vals),
            "mean_clv": round(float(np.mean(c_vals)), 5) if c_vals else None,
            "n_settled": len(s_items),
            "n_binary_settled": len(b_items),
            "hit_rate": round(float(np.mean([x["won"] for x in b_items])), 5) if b_items else None,
            "flat_roi": round(float(np.mean([float(x["flat_pnl"]) for x in s_items])), 5) if s_items else None,
        }

    return {
        "total_entries": len(all_records),
        "n_verified": len(verified),
        "n_unverified": len(all_records) - len(verified),
        "n_duplicate_verified": len(verified) - len(records),
        "n_with_closing_clv": len(closing),
        "n_legacy_clv_excluded": sum(r.get("clv") is not None and not _closing_verified(r) for r in records),
        "n_settled": len(settled),
        "n_binary_settled": len(binary_settled),
        "hit_rate": hit_rate,
        "flat_roi": flat_roi,
        "clv_report": clv_rep.__dict__,
        "corp_calibration": corp,
        "by_steam_direction": {k: _bucket_stats(v) for k, v in sorted(by_steam.items())},
        "by_family": {k: _bucket_stats(v) for k, v in sorted(by_family.items())},
    }
