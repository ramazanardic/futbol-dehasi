"""Reconcile MLS archive dates with a local Football-Data USA.csv snapshot.

Report-only by default. An explicit output writes a separate copy, never the input.
Dates and times stay in the source's existing time convention, not stadium-local time.
"""
from __future__ import annotations

import argparse
from collections import defaultdict, deque
import csv
import datetime as dt
from decimal import Decimal, InvalidOperation
import hashlib
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FORM = ("Form3Home", "Form5Home", "Form3Away", "Form5Away")


def _fixture(home, away, h, a, time, *, allow_missing_time=False):
    if not (home.strip() and away.strip() and home.strip() != away.strip()):
        raise ValueError("missing team or self match")
    goals = tuple(Decimal(g) for g in (h, a))
    if not all(g.is_finite() and g >= 0 and g == g.to_integral_value() for g in goals):
        raise ValueError("invalid regulation score")
    if allow_missing_time and not time.strip():
        return home.strip(), away.strip(), *map(int, goals), None
    parsed = dt.time.fromisoformat(time.strip())
    if parsed.tzinfo is not None or parsed.second or parsed.microsecond:
        raise ValueError("expected a source minute without timezone conversion")
    return home.strip(), away.strip(), *map(int, goals), parsed


def plan_repairs(rows, upstream):
    """Return field edits only if the complete touched MLS portfolio reconciles one-to-one."""
    sources, source_by_result = defaultdict(set), defaultdict(set)
    for row in upstream:
        if row.get("Country") != "USA" or row.get("League") != "MLS":
            continue
        try:
            day = dt.datetime.strptime(row["Date"], "%d/%m/%Y").date()
            fixture = _fixture(row["Home"], row["Away"], row["HG"], row["AG"], row["Time"])
        except (AttributeError, KeyError, ValueError, TypeError, InvalidOperation):
            continue
        sources[day.year, fixture].add(day)
        source_by_result[day.year, fixture[:-1]].add((day, fixture[-1]))

    matched, reverse, conflicts = {}, defaultdict(list), set()
    for index, row in enumerate(rows):
        if row.get("Division") != "USA":
            continue
        try:
            original = dt.date.fromisoformat(row["MatchDate"])
            identity = _fixture(row["HomeTeam"], row["AwayTeam"], row["FTHome"], row["FTAway"],
                                row["MatchTime"], allow_missing_time=True)
        except (AttributeError, KeyError, ValueError, TypeError, InvalidOperation):
            conflicts.add(index)
            continue
        allowed = {original}
        if original.day <= 12:
            allowed.add(dt.date(original.year, original.day, original.month))
        if identity[-1] is None:
            source_candidates = {(d, t) for d, t in source_by_result.get((original.year, identity[:-1]), set())
                                 if d in allowed}
            if len(source_candidates) != 1:
                conflicts.add(index)
                continue
            day, clock = next(iter(source_candidates))
            identity = (*identity[:-1], clock)
        else:
            candidates = allowed & sources.get((original.year, identity), set())
            if len(candidates) != 1:
                conflicts.add(index)
                continue
            day = next(iter(candidates))
        matched[index] = (day, identity)
        reverse[day, identity].append(index)

    for indexes in reverse.values():
        if len(indexes) > 1:
            conflicts.update(indexes)
    # A club cannot play two matches at one kickoff. Such a conflict would make
    # rolling inputs depend on tie ordering, which is a form of leakage.
    simultaneous = defaultdict(list)
    for i, (day, (home, away, _, _, clock)) in matched.items():
        for team in (home, away):
            simultaneous[day, clock, team].append(i)
    for indexes in simultaneous.values():
        if len(indexes) > 1:
            conflicts.update(indexes)

    if conflicts:
        return {}, {}, sorted(conflicts)

    def equivalent(value, n):
        try:
            return Decimal(str(value)) == n
        except InvalidOperation:
            return False

    edits, changed_dates = {}, {}
    history = defaultdict(lambda: deque(maxlen=5))
    for index, (day, (home, away, h, a, clock)) in sorted(matched.items(), key=lambda item: (item[1][0], item[1][1][-1])):
        row = rows[index]
        update = {}
        if day.isoformat() != row["MatchDate"]:
            update["MatchDate"] = day.isoformat()
            changed_dates[index] = day
        if not row["MatchTime"].strip():
            update["MatchTime"] = clock.isoformat()
        for col, value in zip(FORM, (sum(list(history[home])[-3:]), sum(history[home]),
                                      sum(list(history[away])[-3:]), sum(history[away]))):
            if col in row and not equivalent(row[col], value):
                update[col] = f"{value}.0"
        if update:
            edits[index] = update
        history[home].append(3 if h > a else 1 if h == a else 0)
        history[away].append(3 if a > h else 1 if a == h else 0)
    return edits, changed_dates, []


def migrate(archive: Path, source: Path, *, output: Path | None = None, audit: Path | None = None):
    if output and output.resolve() in {archive.resolve(), source.resolve()}:
        raise ValueError("write to a separate copy; inputs are never overwritten")
    if audit and audit.resolve() in {archive.resolve(), source.resolve(), output.resolve() if output else None}:
        raise ValueError("audit needs its own path")
    raw = archive.read_bytes().splitlines(keepends=True)
    header = next(csv.reader([raw[0].decode("utf-8-sig")]))
    records, physical = [], []
    for i, line in enumerate(raw[1:], 1):
        if line.startswith(b"USA,"):
            values = next(csv.reader([line.decode("utf-8")]))
            if len(values) != len(header):
                raise ValueError(f"archive row {i+1} cannot be read safely")
            records.append(dict(zip(header, values)))
            physical.append(i)
    source_bytes = source.read_bytes()
    rows = csv.DictReader(io.StringIO(source_bytes.decode("utf-8-sig"), newline=""))
    edits, dates, unresolved = plan_repairs(records, rows)
    by_year = defaultdict(int)
    evidence = []
    for index, current in sorted(dates.items()):
        old = records[index]
        by_year[current.year] += 1
        evidence.append([physical[index] + 1, old["MatchDate"], current.isoformat(), edits[index].get("MatchTime", old["MatchTime"]), old["HomeTeam"],
                         old["AwayTeam"], old["FTHome"], old["FTAway"]])
    summary = {"source_sha256": hashlib.sha256(source_bytes).hexdigest(), "mls_rows": len(records),
               "dates_corrected": len(dates), "corrections_by_year": dict(by_year), "rows_with_form_changes": sum(
                   any(k in FORM for k in v) for v in edits.values()), "total_rows_changed": len(edits), "missing_times_recovered": sum("MatchTime" in e for e in edits.values()),
               "unreconciled_physical_lines": [physical[i] + 1 for i in unresolved]}
    if unresolved:
        return summary
    if audit:
        with audit.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["physical_line", "previous_date", "source_date", "source_time",
                        "home", "away", "regulation_home", "regulation_away"])
            w.writerows(evidence)
    if output:
        for index, values in edits.items():
            line = physical[index]
            eol = "\r\n" if raw[line].endswith(b"\r\n") else "\n" if raw[line].endswith(b"\n") else ""
            line_out = io.StringIO()
            patched = {**records[index], **values}
            csv.writer(line_out, lineterminator=eol or "\n").writerow([patched[k] for k in header])
            rendered = line_out.getvalue()
            raw[line] = (rendered if eol else rendered.removesuffix("\n")).encode("utf-8")
        with output.open("wb") as f:
            f.writelines(raw)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--archive", type=Path, default=ROOT / "data/matches.csv")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--audit", type=Path)
    args = parser.parse_args()
    summary = migrate(args.archive, args.source, output=args.output, audit=args.audit)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 2 if summary["unreconciled_physical_lines"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
