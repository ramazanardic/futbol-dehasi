"""Offline replay or explicit local capture of Nesine lag evidence; no network or alerts."""

from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import json
import math
from pathlib import Path
import re
from typing import Iterable

MIN_MOVE = .03
MAX_QUOTE_AGE = timedelta(minutes=10)
MAX_BASELINE_GAP = timedelta(minutes=30)
MIN_RECHECK = timedelta(minutes=1)
MAX_RECHECK = timedelta(minutes=10)
# Opaque exchange-group and timestamp-free archive labels do not identify a moving book.
SHARP = frozenset((
    "Smarkets (borsa)", "Matchbook (borsa)",
    "Pinnacle (TheOddsAPI)", "Smarkets (TheOddsAPI)", "Matchbook (TheOddsAPI)", "Betfair (TheOddsAPI)",
    "Pinnacle (API-Football)", "Pinnacle (OddsPapi)", "Pinnacle (OddsPapi/Singbet)",
))


@dataclass(frozen=True)
class Quote:
    seen: datetime
    at: datetime
    source: str
    odds: float
    p: float


def _time(value):
    if not isinstance(value, str):
        return None
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt.astimezone(timezone.utc) if dt.tzinfo is not None else None


def _finite(value) -> bool:
    try:
        return type(value) in (int, float) and math.isfinite(value)
    except OverflowError:
        return False


def _quotes(snapshots):
    grouped = defaultdict(dict)
    for snap in snapshots:
        if not isinstance(snap, dict):
            continue
        seen, matches = _time(snap.get("ts")), snap.get("m")
        if seen is None or not isinstance(matches, dict):
            continue
        for code, rec in matches.items():
            if not isinstance(code, str) or not code.isdecimal() or not isinstance(rec, dict):
                continue
            kickoff, selections = _time(rec.get("kickoff_iso")), rec.get("s")
            if kickoff is None or seen >= kickoff or not isinstance(selections, dict):
                continue
            for key, raw in selections.items():
                if not isinstance(key, str) or not re.fullmatch(r"\d+\|[^|]+\|0", key):
                    continue
                if not isinstance(raw, list) or len(raw) != 4:
                    continue
                odds, p, source, raw_at = raw
                at = _time(raw_at)
                if (not _finite(odds) or odds <= 1 or not _finite(p) or not 0 < p < 1
                        or not isinstance(source, str) or source not in SHARP
                        or at is None or not timedelta(0) <= seen - at <= MAX_QUOTE_AGE):
                    continue
                slots = grouped[(code, kickoff, key)]
                quote = Quote(seen, at, source, odds, p)
                # At the same observation time conflicting copies are neither ordered nor trusted.
                if seen not in slots:
                    slots[seen] = quote
                elif slots[seen] != quote:
                    slots[seen] = None
    return grouped


def measure(snapshots: Iterable[dict]) -> dict:
    """Report time-bounded signal persistence on identical codes, kickoffs and selection keys."""
    events = []
    streams = _quotes(snapshots)
    comparable_pairs = 0
    for (code, kickoff, key), slots in sorted(streams.items()):
        prev = baseline = signal = event = None
        for seen, quote in sorted(slots.items()):
            if quote is None:
                prev = baseline = signal = event = None
                continue
            if prev is not None and (quote.source != prev.source or quote.at < prev.at
                                     or (quote.at == prev.at and quote.p != prev.p)):
                baseline = signal = event = None
                prev = quote
                continue
            if prev is not None and seen - prev.seen <= MAX_BASELINE_GAP and prev.seen < quote.at:
                comparable_pairs += 1
            if event is not None:
                elapsed = seen - signal.seen
                same_gap = (quote.odds == signal.odds and quote.p - baseline.p >= MIN_MOVE - 1e-10
                            and quote.odds * quote.p > 1)
                # An unchanged cached sharp tick cannot positively confirm persistence.
                # A newly observed different Nesine price can disconfirm without a new sharp tick.
                independent = quote.at > signal.seen or quote.odds != signal.odds
                if event["status"] == "unobserved" and independent and MIN_RECHECK <= elapsed <= MAX_RECHECK:
                    event.update(status="persistent" if same_gap else "not_persistent",
                                 check_at=seen.isoformat(), check_sharp_at=quote.at.isoformat(),
                                 check_odds=quote.odds, check_p=quote.p,
                                 wait_seconds=int(elapsed.total_seconds()))
                if same_gap:
                    prev = quote
                    continue  # one signal per uninterrupted episode
                signal = baseline = event = None
            if (prev is not None and seen - prev.seen <= MAX_BASELINE_GAP and prev.seen < quote.at
                    and quote.odds == prev.odds and quote.p - prev.p >= MIN_MOVE - 1e-10
                    and quote.odds * quote.p > 1):
                baseline, signal = prev, quote
                event = {"code": code, "kickoff": kickoff.isoformat(), "selection_key": key,
                         "source": quote.source, "baseline_at": prev.seen.isoformat(), "baseline_p": prev.p,
                         "seen_at": seen.isoformat(), "sharp_at": quote.at.isoformat(),
                         "p": quote.p, "odds": quote.odds, "implied_edge": round(quote.odds * quote.p - 1, 6),
                         "status": "unobserved", "check_at": None, "check_sharp_at": None, "check_odds": None,
                         "check_p": None, "wait_seconds": None}
                events.append(event)
            prev = quote
    events.sort(key=lambda event: (event["seen_at"], event["code"], event["selection_key"]))
    return {"mode": "shadow_replay", "selection_streams": len(streams),
            "selection_observations": sum(q is not None for slots in streams.values() for q in slots.values()),
            "comparable_pairs": comparable_pairs, "events": events,
            "summary": {"signals": len(events), **{status: sum(e["status"] == status for e in events)
                         for status in ("persistent", "not_persistent", "unobserved")}}}


def _unique_object(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def _capture(source: Path, destination: Path) -> dict:
    """Save only eligible observations from one supplied snapshot; never refresh its clocks."""
    snap = json.loads(source.read_text(encoding="utf-8"), object_pairs_hook=_unique_object)
    output = {"ts": snap.get("ts"), "m": {}} if isinstance(snap, dict) else {"m": {}}
    if isinstance(snap, dict) and snap.get("nesine_clock") == "bulletin_receipt":
        output["nesine_clock"] = "bulletin_receipt"
    when = _time(output.get("ts"))
    count = 0
    for (code, _kickoff, key), slots in _quotes([snap]).items():
        if slots.get(when) is None:
            continue
        original = snap["m"][code]
        match = output["m"].setdefault(code, {"kickoff_iso": original["kickoff_iso"], "s": {}})
        match["s"][key] = original["s"][key]
        count += 1
    if not count:
        raise ValueError("no eligible pre-kickoff observations")
    payload = json.dumps(output, ensure_ascii=True, allow_nan=False) + "\n"
    # Each invocation writes a new one-snapshot packet. Never append to arbitrary history files.
    with destination.open("x", encoding="utf-8") as file:
        file.write(payload)
    return {"mode": "offline_capture", "observations": count, "snapshot_at": output["ts"]}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("history", type=Path, nargs="*", help="Existing JSONL snapshot files for read-only replay")
    parser.add_argument("--capture-from", type=Path, help="One authorized local JSON snapshot")
    parser.add_argument("--capture-to", type=Path, help="New local JSONL packet; never overwritten")
    parser.add_argument("--require-bulletin-clock", action="store_true",
                        help="Replay only snapshots marked with the Nesine bulletin receipt clock")
    args = parser.parse_args(argv)
    if args.capture_from is not None or args.capture_to is not None:
        if args.history or args.require_bulletin_clock or args.capture_from is None or args.capture_to is None:
            parser.error("capture requires both --capture-from and --capture-to, without replay files")
        try:
            report = _capture(args.capture_from, args.capture_to)
        except (OSError, ValueError) as error:
            parser.error(str(error))
        print(json.dumps(report, ensure_ascii=True, allow_nan=False))
        return 0
    if not args.history:
        parser.error("supply at least one replay file, or use explicit capture options")
    malformed = unverified_clock = 0

    def snapshots():
        nonlocal malformed, unverified_clock
        for path in args.history:
            with path.open(encoding="utf-8") as file:
                for line in file:
                    if not line.strip():
                        continue
                    try:
                        snap = json.loads(line, object_pairs_hook=_unique_object)
                    except ValueError:
                        malformed += 1
                        continue
                    if args.require_bulletin_clock and (
                            not isinstance(snap, dict) or snap.get("nesine_clock") != "bulletin_receipt"):
                        unverified_clock += 1
                        continue
                    yield snap

    try:
        report = measure(snapshots())
    except OSError as error:
        parser.error(str(error))
    report["malformed_lines"] = malformed
    report["unverified_clock_rows"] = unverified_clock
    print(json.dumps(report, ensure_ascii=True, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
