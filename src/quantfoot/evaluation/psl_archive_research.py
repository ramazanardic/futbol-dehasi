"""Audit one PSL season snapshot offline. This module is not an engine input."""
import argparse
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

SEASON_START = dt.date(2026, 8, 1)
SEASON_END = dt.date(2027, 6, 1)
OFFICIAL_RESULTS = "https://psl.co.za/matchcentre?type=results"


def git_blob_hash(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data, usedforsecurity=False).hexdigest()


def _utc(value):
    try:
        stamp = dt.datetime.fromisoformat(value)
        if stamp.utcoffset() is not None:
            return stamp.astimezone(dt.timezone.utc)
    except (TypeError, ValueError, OverflowError):
        pass
    raise ValueError("invalid_observation_time")


def _identity(date, home, away):
    day = dt.date.fromisoformat(date)
    if day.isoformat() != date:
        raise ValueError("invalid_match_date")
    names = tuple(" ".join(t.casefold().removesuffix(" fc").split()) for t in (home.strip(), away.strip()))
    if not all(names) or names[0] == names[1]:
        raise ValueError("invalid_team_identity")
    return day, *names


def _archive_scores(blob, published):
    scores = {}
    with gzip.GzipFile(fileobj=io.BytesIO(blob), mode="rb") as zipped:
        for row in csv.DictReader(io.TextIOWrapper(zipped, encoding="utf-8-sig", newline="")):
            if row["yarisma"] != "espn/rsa.1" or row["durum"] != "FT":
                continue
            day = dt.date.fromisoformat(row["tarih"])
            if not SEASON_START <= day < SEASON_END:
                continue
            key = _identity(row["tarih"], row["ev"], row["dep"])
            score = (int(row["hg"]), int(row["ag"]))
            if min(score) < 0 or day >= published.date():
                raise ValueError("invalid_archived_result")
            if key in scores and scores[key] != score:
                raise ValueError("archive_score_conflict")
            scores[key] = score
    return scores


def audit(report, archive_blob, cutoff_utc):
    """Return check counts, not predictions or a new production score archive."""
    if (report.get("schema") != 1 or report.get("purpose") != "research_only_not_an_engine_input"
            or report.get("competition") != "Betway Premiership" or report.get("season") != "2026/27"
            or report.get("official_results") != OFFICIAL_RESULTS):
        raise ValueError("unexpected_research_scope")
    cutoff = _utc(cutoff_utc)
    published = _utc(report.get("frozen_archive_published_utc"))
    observed = _utc(report.get("observed_utc"))
    if published >= cutoff:
        raise ValueError("archive_not_yet_published")
    if observed <= published:
        raise ValueError("invalid_observation_time")
    if git_blob_hash(archive_blob) != report.get("frozen_archive_blob"):
        raise ValueError("archive_blob_mismatch")
    scores = _archive_scores(archive_blob, published)

    ids, additions = set(), set()
    for row in report["missing"]:
        event = row.get("event_id")
        link = urlsplit(row.get("source", ""))
        if (not isinstance(event, str) or not re.fullmatch(r"[0-9]+", event)
                or link.scheme != "https" or link.netloc not in {"psl.co.za", "www.psl.co.za"}
                or not re.fullmatch(rf"/matchcentre/detail/{event}(?:-[a-z0-9-]+)?", link.path)):
            raise ValueError("official_event_mismatch")
        if event in ids:
            raise ValueError("duplicate_official_event")
        ids.add(event)
        key = _identity(row["date"], row["home"], row["away"])
        score = row.get("ft")
        if (row.get("status") != "FT" or not isinstance(score, list) or len(score) != 2
                or any(type(n) is not int or n < 0 for n in score)
                or not SEASON_START <= key[0] < min(SEASON_END, observed.date())):
            raise ValueError("invalid_official_result")
        if key in additions:
            raise ValueError("duplicate_official_fixture")
        if key in scores:
            raise ValueError("not_missing_in_archive" if scores[key] == tuple(score) else "official_score_conflict")
        additions.add(key)

    actual = {"existing_matching": len(scores), "missing_in_frozen_archive": len(additions),
              "official_unique": len(scores) + len(additions), "score_conflicts": 0}
    if report.get("counts") != actual:
        raise ValueError("research_counts_mismatch")
    accepted = len(additions) if observed < cutoff else 0
    return {**actual, "eligible_scores": len(scores) + accepted, "eligible_new": accepted,
            "withheld_after_cutoff": len(additions) - accepted}


def _index_days(days, *, needs_id):
    scores, by_event, bad, invalid = {}, {}, set(), Counter()
    for day, rows in days.items():
        for row in rows if rows is not None else ():
            try:
                key = _identity(row["date"], row["home"], row["away"])
                score = tuple(row["ft"])
                event = row.get("event_id")
                if (key[0].isoformat() != day or not SEASON_START <= key[0] < SEASON_END or row.get("status") != "FT"
                        or len(score) != 2 or any(type(v) is not int or v < 0 for v in score)
                        or (needs_id and (not isinstance(event, str) or not re.fullmatch(r"[0-9]+", event)))):
                    raise ValueError
            except (KeyError, TypeError, ValueError, AttributeError):
                invalid[day] += 1
                continue
            if key in scores and scores[key] != score:
                bad.add(key)
            scores.setdefault(key, score)
            if event:
                other = by_event.setdefault(event, key)
                if other != key:
                    bad.update((other, key))
    return scores, bad, invalid


def compare_days(psl, espn):
    """Compare only explicitly supplied PSL days; None means unavailable, [] means no results."""
    p, p_bad, p_invalid = _index_days(psl, needs_id=False)
    e, e_bad, e_invalid = _index_days(espn, needs_id=True)
    labels = ("agree", "psl_only", "espn_only", "score_conflict", "source_conflict", "invalid_rows", "unavailable_days")
    totals = dict.fromkeys(labels, 0)
    by_day = {}
    for day in sorted(psl.keys() | espn.keys()):
        unknown = [source for source, ds in (("psl", psl), ("espn", espn)) if ds.get(day) is None]
        count = dict.fromkeys(labels, 0)
        count["invalid_rows"] = p_invalid[day] + e_invalid[day]
        diffs = []
        if unknown:
            count["unavailable_days"] = 1
        else:
            parsed_day = dt.date.fromisoformat(day)
            for key in sorted(k for k in p.keys() | e.keys() if k[0] == parsed_day):
                pl, el = p.get(key), e.get(key)
                reason = ("source_conflict" if key in p_bad | e_bad else
                          "espn_only" if pl is None else "psl_only" if el is None else
                          "agree" if pl == el else "score_conflict")
                count[reason] += 1
                if reason != "agree":
                    diffs.append({"home_key": key[1], "away_key": key[2], "reason": reason,
                                  "psl_ft": pl if key not in p_bad else None, "espn_ft": el if key not in e_bad else None})
        by_day[day] = {"counts": count, "differences": diffs, "unavailable_sources": unknown}
        for name, value in count.items():
            totals[name] += value
    return {"counts": totals, "days": by_day}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--as-of", required=True, help="Time with UTC offset")
    args = parser.parse_args()
    try:
        report = json.loads(args.report.read_text(encoding="utf-8"))
        result = audit(report, args.archive.read_bytes(), args.as_of)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        parser.exit(2, f"Audit rejected: {exc}\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
