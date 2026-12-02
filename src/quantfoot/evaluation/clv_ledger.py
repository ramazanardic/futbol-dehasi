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

from quantfoot.evaluation.auto_learn import market_family
from quantfoot.evaluation.clv_tracker import (
    clv_significance,
    compute_clv,
    corp_reliability_decomposition,
)
from quantfoot.evaluation.settlement import settle_selection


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
    return _fingerprint(fields)


def _verified(row: Mapping[str, Any]) -> bool:
    return row.get("evidence_v") == 1 and row.get("forecast_sha256") == _evidence_hash(row)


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
    return bool(isinstance(source, str) and source and p is not None and 0 < p < 1 and quote_at is not None
                and quote_at <= snapshot_at < kickoff and snapshot_at - quote_at <= MAX_REF_AGE)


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
    payload = json.loads(ng_path.read_text(encoding="utf-8")) if ng_path.exists() else {}
    now = _utc(now if now is not None else dt.datetime.now(UTC))
    snapshot_at = _utc(payload.get("generated_at"))
    added = 0
    if not (now and snapshot_at and snapshot_at <= now and now - snapshot_at <= MAX_NESINE_AGE):
        return {"ledger_path": str(lpath), "added": 0, "total_entries": len(records)}
    ng_idx = _index_ng_selections(payload)
    revision = _model_revision()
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
                info = ng_idx.get((code, cname), {})
                kickoff, captured, market_key, match = (info.get(k) for k in ("kickoff", "nesine_at", "market_key", "match"))
                if not (kickoff and captured and market_key and match and row.get("mac") == match
                        and captured <= snapshot_at <= now < kickoff and now - captured <= MAX_NESINE_AGE
                        and info.get("odds") == odds):
                    continue
                key = "v1|" + _entry_key(date_str, code, cname, fname)
                if key in records:
                    continue
                valid_ref = _reference_quote(info, snapshot_at, kickoff)
                p_open = info["fair_prob"] if valid_ref else None
                rec = {
                    "id": key, "evidence_v": 1, "quote_provenance_v": 2, "date": date_str, "code": code, "match": match,
                    "source_file": fname, "selection": cname, "family": market_family(cname),
                    "market_key": market_key, "odds_taken": odds, "p_model": p_model,
                    "p_open_sharp": p_open, "ev_open": round(p_open * odds - 1, 5) if p_open is not None else None,
                    "direct": valid_ref, "ref_source": info["ref_source"] if valid_ref else None,
                    "opening_quote_at": info["quote_at"].isoformat() if valid_ref else None,
                    "recorded_at": now.isoformat(), "snapshot_at": snapshot_at.isoformat(),
                    "nesine_captured_at": captured.isoformat(), "kickoff_utc": kickoff.isoformat(),
                    "model_revision": revision,
                    "inputs_sha256": _fingerprint({"row": row, "snapshot": payload["generated_at"], "quote": {
                        k: (v.isoformat() if isinstance(v, dt.datetime) else v) for k, v in info.items()
                    }}),
                    "p_close_sharp": None, "clv": None, "steam_delta_p": None, "won": None, "flat_pnl": None,
                }
                rec["forecast_sha256"] = _evidence_hash(rec)
                records[key] = rec
                added += 1
    if added:
        save_ledger(lpath, records)
    return {"ledger_path": str(lpath), "added": added, "total_entries": len(records)}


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
            previous = _utc(rec.get("closing_quote_at") or rec.get("recorded_at"))
            if not (kickoff and previous and info.get("kickoff") == kickoff and info.get("match") == rec["match"]
                    and info.get("market_key") == rec["market_key"] and info.get("ref_source") == rec["ref_source"]
                    and _reference_quote(info, snapshot_at, kickoff) and quote_at > previous
                    and kickoff - CLOSING_WINDOW <= quote_at):
                continue
            p_close = info["fair_prob"]
            rec.update(p_close_sharp=p_close,
                       clv=round(compute_clv(rec["odds_taken"], closing_fair_prob=p_close), 5),
                       steam_delta_p=round(p_close - rec["p_open_sharp"], 5),
                       closing_quote_at=quote_at.isoformat(), closed_at=now.isoformat())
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
    settled = 0

    for rec in records.values():
        if date_filter and rec.get("date") != date_filter:
            continue
        if not _verified(rec) or rec.get("won") is not None:
            continue
        res = results_by_code.get(int(rec["code"]))
        if not res or res.get("completed") is not True:
            continue
        ht, ft = res.get("ht"), res.get("ft90")
        if (not isinstance(ht, (tuple, list)) or not isinstance(ft, (tuple, list))
                or len(ht) != 2 or len(ft) != 2 or not all(type(g) is int and g >= 0 for g in (*ht, *ft))
                or any(h > f for h, f in zip(ht, ft))):
            continue
        try:
            won = settle_selection(str(rec["selection"]), tuple(ht), tuple(ft))
        except (ValueError, KeyError, IndexError):
            won = None
        if won is None:
            continue
        odds = float(rec["odds_taken"])
        rec["won"] = bool(won)
        rec["flat_pnl"] = round((odds - 1.0) if won else -1.0, 4)
        settled += 1

    save_ledger(ledger_path, records)
    return {"settled": settled, "total_entries": len(records)}


def summarize_clv_ledger(ledger_path: Path) -> dict[str, Any]:
    """Compute CLV significance, CORP reliability, steam-direction split, and family metrics."""
    all_records = list(load_ledger(ledger_path).values())
    verified = [r for r in all_records if _verified(r)]
    # Keep both source files in the audit ledger but count the first decision
    # per fixture and selection only once in metrics, regardless of outcome.
    unique = {}
    for r in sorted(verified, key=lambda r: (r["recorded_at"], r["id"])):
        key = (r["code"], r["kickoff_utc"], r["market_key"], r["selection"])
        unique.setdefault(key, r)
    records = list(unique.values())
    closing = [r for r in records if r.get("clv") is not None and r.get("quote_provenance_v") == 2]
    clv_rep = clv_significance(
        [float(r["clv"]) for r in closing],
        groups=[(r["code"], r["kickoff_utc"]) for r in closing],
    )

    settled = [r for r in records if r.get("won") is not None]
    if settled:
        y_true = np.array([1.0 if r["won"] else 0.0 for r in settled], dtype=float)
        y_prob = np.array([float(r["p_model"]) for r in settled], dtype=float)
        corp = corp_reliability_decomposition(y_true, y_prob).__dict__
        flat_roi = round(float(np.mean([float(r["flat_pnl"]) for r in settled])), 5)
        hit_rate = round(float(np.mean(y_true)), 5)
    else:
        corp = None
        flat_roi = None
        hit_rate = None

    by_steam: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_family: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in records:
        by_family[str(r.get("family") or "Diğer")].append(r)
        dp = r.get("steam_delta_p") if r.get("quote_provenance_v") == 2 else None
        if dp is not None:
            if float(dp) >= 0.02:
                by_steam["steam_aligned (>=+2pp)"].append(r)
            elif float(dp) <= -0.02:
                by_steam["steam_against (<=-2pp)"].append(r)
            else:
                by_steam["steam_neutral (-2pp..+2pp)"].append(r)

    def _bucket_stats(items: list[dict[str, Any]]) -> dict[str, Any]:
        c_vals = [float(x["clv"]) for x in items if x.get("clv") is not None and x.get("quote_provenance_v") == 2]
        s_items = [x for x in items if x.get("won") is not None]
        return {
            "n": len(items),
            "n_clv": len(c_vals),
            "mean_clv": round(float(np.mean(c_vals)), 5) if c_vals else None,
            "n_settled": len(s_items),
            "hit_rate": round(float(np.mean([1.0 if x["won"] else 0.0 for x in s_items])), 5) if s_items else None,
            "flat_roi": round(float(np.mean([float(x["flat_pnl"]) for x in s_items])), 5) if s_items else None,
        }

    return {
        "total_entries": len(all_records),
        "n_verified": len(verified),
        "n_unverified": len(all_records) - len(verified),
        "n_duplicate_verified": len(verified) - len(records),
        "n_with_closing_clv": len(closing),
        "n_legacy_clv_excluded": sum(r.get("clv") is not None and r.get("quote_provenance_v") != 2 for r in records),
        "n_settled": len(settled),
        "hit_rate": hit_rate,
        "flat_roi": flat_roi,
        "clv_report": clv_rep.__dict__,
        "corp_calibration": corp,
        "by_steam_direction": {k: _bucket_stats(v) for k, v in sorted(by_steam.items())},
        "by_family": {k: _bucket_stats(v) for k, v in sorted(by_family.items())},
    }
