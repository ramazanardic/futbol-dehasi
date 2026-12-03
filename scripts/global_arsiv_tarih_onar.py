"""Verify and repair legacy date/month inversions in Football-Data league archives.

Read an explicit directory of provider snapshots named COUNTRY.csv. Never edit the
input file. Each division is reconciled independently; unexpected conflicts stop
its entire repair without losing verified repairs in other divisions.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import InvalidOperation
import hashlib
import io
import json
import sys
from pathlib import Path

from mls_arsiv_tarih_onar import FORM, ROOT, _fixture, plan_repairs

sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.archive_team_aliases import TEAM_ALIASES, archive_team_identity

# Division -> provider file, Country header, exact competition labels
LEAGUES = {
    "ARG": ("ARG", "Argentina", {"Liga Profesional", "Copa De La Liga Profesional"}),
    "AUT": ("AUT", "Austria", {"Bundesliga"}),
    "BRA": ("BRA", "Brazil", {"Serie A"}),
    "CHN": ("CHN", "China", {"Super League"}),
    "DEN": ("DNK", "Denmark", {"Superliga"}),
    "FIN": ("FIN", "Finland", {"Veikkausliiga"}),
    "IRL": ("IRL", "Ireland", {"Premier Division"}),
    "JAP": ("JPN", "Japan", {"J1 League"}),
    "MEX": ("MEX", "Mexico", {"Liga MX"}),
    "NOR": ("NOR", "Norway", {"Eliteserien"}),
    "POL": ("POL", "Poland", {"Ekstraklasa"}),
    "ROM": ("ROU", "Romania", {"Superliga"}),
    "RUS": ("RUS", "Russia", {"Premier League"}),
    "SUI": ("SWZ", "Switzerland", {"Super League"}),
    "SWE": ("SWE", "Sweden", {"Allsvenskan"}),
}

# SFL's 2021 Super League retention play-off. Football-Data assigns these
# exact fixtures to Challenge League; no regular second-tier fixture is allowed.
SWISS_PLAYOFF = {("27/05/2021", "Thun", "Sion", "1", "4", "19:30"),
                 ("30/05/2021", "Sion", "Thun", "2", "3", "15:00")}


@dataclass
class DivisionPlan:
    edits: dict = field(default_factory=dict)
    dates: dict = field(default_factory=dict)
    unresolved: list = field(default_factory=list)
    outside_coverage: list = field(default_factory=list)
    no_score: list = field(default_factory=list)
    quarantine: dict = field(default_factory=dict)


def plan_division(division: str, records, provider) -> DivisionPlan:
    """Use the same bijective fixture check and causal form replay as the MLS repair."""
    _, country, competitions = LEAGUES[division]
    aliases = TEAM_ALIASES.get(division, {})
    def team(name):
        return archive_team_identity(division, name)

    observed = []
    for item in provider:
        if (item.get("Country") or "").strip() != country:
            continue
        comp = (item.get("League") or "").strip()
        identity = tuple((item.get(k) or "").strip() for k in ("Date", "Home", "Away", "HG", "AG", "Time"))
        swiss_ok = division == "SUI" and comp == "Challenge League" and identity in SWISS_PLAYOFF
        if comp not in competitions and not swiss_ok:
            continue
        try:
            day = datetime.strptime(item["Date"].strip(), "%d/%m/%Y").date()
        except (ValueError, TypeError, AttributeError, KeyError):
            continue
        if item.get("HG") not in ("", None) and item.get("AG") not in ("", None):
            observed.append((day, {**item, "Country": "USA", "League": "MLS",
                                   "Date": item["Date"].strip(), "Home": team(item.get("Home")),
                                   "Away": team(item.get("Away"))}))
    coverage = max((d for d, _ in observed), default=None)
    plan = DivisionPlan()
    normalized, indices = [], []
    for i, row in enumerate(records):
        if row.get("Division") != division:
            continue
        if row.get("FTHome") in ("", None) and row.get("FTAway") in ("", None):
            plan.no_score.append(i)
            continue
        if coverage and (row.get("Source") or "").strip().casefold() == "espn":
            try:
                kickoff_day = date.fromisoformat(row["MatchDate"])
            except (ValueError, TypeError, KeyError):
                kickoff_day = None
            if kickoff_day and kickoff_day > coverage:
                plan.outside_coverage.append(i)
                continue
        normalized.append({**row, "Division": "USA", "HomeTeam": team(row.get("HomeTeam")),
                           "AwayTeam": team(row.get("AwayTeam"))})
        indices.append(i)
    # Quarantine only a proven legacy/current spelling pair that resolves to
    # the same unique provider fixture. Other duplicates still fail closed.
    duplicates = {}
    if aliases:
        dates_by_fixture = defaultdict(set)
        for day, item in observed:
            try:
                f = _fixture(item["Home"], item["Away"], item["HG"], item["AG"], item["Time"])
            except (ValueError, TypeError, KeyError, AttributeError, InvalidOperation):
                continue
            dates_by_fixture[f].add(day)
        archive_by_fixture = defaultdict(list)
        for local, row in enumerate(normalized):
            try:
                original = date.fromisoformat(row["MatchDate"])
                f = _fixture(row["HomeTeam"], row["AwayTeam"], row["FTHome"], row["FTAway"], row["MatchTime"])
            except (ValueError, TypeError, KeyError, AttributeError, InvalidOperation):
                continue
            allowed = {original}
            if original.day <= 12:
                allowed.add(date(original.year, original.day, original.month))
            hits = dates_by_fixture[f] & allowed
            if len(hits) == 1:
                archive_by_fixture[next(iter(hits)), f].append(local)
        for pair in archive_by_fixture.values():
            if len(pair) != 2:
                continue
            legacy = [i for i in pair if any(records[indices[i]][k] in aliases for k in ("HomeTeam", "AwayTeam"))]
            if len(legacy) == 1:
                keep = legacy[0]
                remove = next(i for i in pair if i != keep)
                duplicates[remove] = keep
    if duplicates:
        quarantine = {indices[remove]: indices[keep] for remove, keep in duplicates.items()}
        indices = [i for j, i in enumerate(indices) if j not in duplicates]
        normalized = [r for j, r in enumerate(normalized) if j not in duplicates]
    else:
        quarantine = {}
    edits, dates, conflicts = plan_repairs(normalized, (item for _, item in observed))
    plan.quarantine = {} if conflicts else quarantine
    plan.edits = {indices[i]: patch for i, patch in edits.items()}
    plan.dates = {indices[i]: d for i, d in dates.items()}
    plan.unresolved = [indices[i] for i in conflicts]
    return plan


def repair(archive: Path, providers: Path, *, output=None, audit=None, quarantine_audit=None):
    srcs = {division: providers / f"{spec[0]}.csv" for division, spec in LEAGUES.items()}
    inputs = {archive.resolve(), *(f.resolve() for f in srcs.values())}
    outputs = [p.resolve() for p in (output, audit, quarantine_audit) if p is not None]
    if inputs.intersection(outputs) or len(set(outputs)) != len(outputs):
        raise ValueError("outputs must be different paths from the inputs and each other")

    raw = archive.read_bytes().splitlines(keepends=True)
    header = next(csv.reader([raw[0].decode("utf-8-sig")]))
    rows = {d: [] for d in LEAGUES}
    physical = {d: [] for d in LEAGUES}
    for i, line in enumerate(raw[1:], 1):
        if b"," not in line:
            continue
        d = line.split(b",", 1)[0].decode("ascii", errors="replace")
        if d not in rows:
            continue
        values = next(csv.reader([line.decode("utf-8")], strict=True))
        if len(values) != len(header):
            raise ValueError(f"inconsistent CSV column count at physical line {i+1}")
        rows[d].append(dict(zip(header, values)))
        physical[d].append(i)

    per_division, evidence, quarantined = {}, [], []
    for d, records in rows.items():
        try:
            data = srcs[d].read_bytes()
        except FileNotFoundError:
            per_division[d] = {"status": "missing_source", "archive_rows": len(records)}
            continue
        observed = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
        plan = plan_division(d, records, observed)
        per_division[d] = {
            "source": f"https://www.football-data.co.uk/new/{srcs[d].name}",
            "source_sha256": hashlib.sha256(data).hexdigest(),
            "archive_rows": len(records),
            "status": "requires_review" if plan.unresolved else "verified",
            "dates_corrected": len(plan.dates),
            "corrections_by_year": dict(sorted(Counter(x.year for x in plan.dates.values()).items())),
            "rows_with_form_changes": sum(any(k in FORM for k in v) for v in plan.edits.values()),
            "missing_times_recovered": sum("MatchTime" in v for v in plan.edits.values()),
            "rows_changed": len(plan.edits),
            "duplicate_rows_quarantined": len(plan.quarantine),
            "unreconciled_physical_lines": [physical[d][i]+1 for i in plan.unresolved],
            "outside_coverage_espn_rows_left_intact": len(plan.outside_coverage),
            "no_result_rows_left_intact": len(plan.no_score),
        }
        for duplicate, retained in sorted(plan.quarantine.items()):
            li, keep = physical[d][duplicate], physical[d][retained]
            quarantined.append([d, li+1, keep+1, hashlib.sha256(raw[li]).hexdigest(), raw[li].decode("utf-8")])
            if output:
                raw[li] = b"\r\n" if raw[li].endswith(b"\r\n") else b"\n"
        for i, fields in sorted(plan.edits.items()):
            line = physical[d][i]
            before = records[i]
            if i in plan.dates or "MatchTime" in fields:
                evidence.append([line+1,d,before["MatchDate"],fields.get("MatchDate",before["MatchDate"]),
                                 before["MatchTime"],fields.get("MatchTime",before["MatchTime"]),
                                 before["HomeTeam"],before["AwayTeam"],before["FTHome"],before["FTAway"]])
            if output:
                newline = "\r\n" if raw[line].endswith(b"\r\n") else "\n" if raw[line].endswith(b"\n") else ""
                s = io.StringIO()
                adjusted = {**before, **fields}
                csv.writer(s, lineterminator=newline or "\n").writerow([adjusted[k] for k in header])
                raw[line] = (s.getvalue() if newline else s.getvalue().removesuffix("\n")).encode("utf-8")

    if audit:
        with audit.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["physical_line","division","previous_date","source_date","previous_time","source_time",
                             "home","away","regulation_home","regulation_away"])
            writer.writerows(sorted(evidence))
    if quarantined and output and not quarantine_audit:
        raise ValueError("duplicate quarantine requires a separate evidence file")
    if quarantine_audit:
        with quarantine_audit.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["division", "quarantined_physical_line", "retained_physical_line", "raw_sha256", "raw_csv_line"])
            writer.writerows(quarantined)
    if output:
        with output.open("wb") as f:
            f.writelines(raw)
    return per_division


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--providers", type=Path, required=True)
    p.add_argument("--archive", type=Path, default=ROOT / "data/matches.csv")
    p.add_argument("--output", type=Path)
    p.add_argument("--audit", type=Path)
    p.add_argument("--quarantine-audit", type=Path)
    a = p.parse_args()
    report = repair(a.archive, a.providers, output=a.output, audit=a.audit, quarantine_audit=a.quarantine_audit)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 2 if any(item["status"] != "verified" for item in report.values()) else 0


if __name__ == "__main__":
    raise SystemExit(main())
