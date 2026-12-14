"""Read-only 11footy VDF 1 coverage audit; no prediction or raw data export."""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import re
import unicodedata
from collections import defaultdict
from decimal import Decimal, InvalidOperation
import json
import sqlite3
from pathlib import Path

REQUIRED = {
    "matches": {"match_id", "competition_code", "status", "local_date",
                "home_team_id", "away_team_id", "home_goals_half_time", "away_goals_half_time"},
    "shots": {"match_id", "team_id", "xg", "layer"},
    "match_team_sheets": {"match_id", "team_id", "starters_count"},
    "match_team_statistics": {"match_id", "team_id", "shots"},
    "format_version": {"version", "dataset", "built_at", "licence"},
}


def audit(path: Path, approved_codes: set[str]) -> dict:
    """Only audit explicitly verified men's competition codes, never infer gender."""
    if not approved_codes or any(not code.strip() for code in approved_codes):
        raise ValueError("Provide independently verified men's competition codes")
    with sqlite3.connect(path.resolve(strict=True).as_uri() + "?mode=ro", uri=True) as db:
        db.execute("PRAGMA query_only = ON")
        for table, required in REQUIRED.items():
            columns = {row[1] for row in db.execute(f"PRAGMA table_info({table})")}
            if required - columns:
                raise ValueError(f"{table}: missing columns {sorted(required - columns)}")
        metadata = db.execute("SELECT version, dataset, built_at, licence FROM format_version").fetchall()
        if len(metadata) != 1 or metadata[0][:2] != ("VDF 1", "11footy"):
            raise ValueError("Unrecognized dataset format")
        codes = sorted(approved_codes)
        placeholders = ",".join("?" for _ in codes)
        query = f"""
        WITH scoped AS (
          SELECT * FROM matches
          WHERE competition_code IN ({placeholders}) AND status = 'played'
        ), shot_teams AS (
          SELECT s.match_id, s.team_id,
                 COUNT(*) AS n,
                 SUM(CASE WHEN typeof(s.xg) IN ('real', 'integer')
                     AND s.xg BETWEEN 0 AND 1 THEN 1 ELSE 0 END) AS valid
          FROM shots s JOIN scoped m ON m.match_id = s.match_id
          WHERE s.team_id IN (m.home_team_id, m.away_team_id)
          GROUP BY s.match_id, s.team_id
        )
        SELECT m.competition_code, COUNT(*), MIN(m.local_date), MAX(m.local_date),
          SUM(CASE WHEN m.home_goals_half_time IS NOT NULL
                    AND m.away_goals_half_time IS NOT NULL THEN 1 ELSE 0 END),
          SUM(CASE WHEN EXISTS (
                SELECT 1 FROM shot_teams s WHERE s.match_id=m.match_id
                AND s.team_id=m.home_team_id AND s.n=s.valid)
               AND EXISTS (
                SELECT 1 FROM shot_teams s WHERE s.match_id=m.match_id
                AND s.team_id=m.away_team_id AND s.n=s.valid)
              THEN 1 ELSE 0 END),
          SUM(CASE WHEN EXISTS (
                SELECT 1 FROM match_team_sheets t WHERE t.match_id=m.match_id
                AND t.team_id=m.home_team_id AND t.starters_count=11)
               AND EXISTS (
                SELECT 1 FROM match_team_sheets t WHERE t.match_id=m.match_id
                AND t.team_id=m.away_team_id AND t.starters_count=11)
              THEN 1 ELSE 0 END),
          SUM(CASE WHEN EXISTS (
                SELECT 1 FROM match_team_statistics t WHERE t.match_id=m.match_id
                AND t.team_id=m.home_team_id AND t.shots>=0)
               AND EXISTS (
                SELECT 1 FROM match_team_statistics t WHERE t.match_id=m.match_id
                AND t.team_id=m.away_team_id AND t.shots>=0)
              THEN 1 ELSE 0 END)
        FROM scoped m GROUP BY m.competition_code ORDER BY m.competition_code
        """
        fields = ("competition_code", "played_matches", "first_date", "last_date",
                  "both_half_time_scores_present", "both_teams_observed_shots_valid_xg",
                  "both_teams_reported_11_starters", "both_teams_reported_shots")
        rows = [dict(zip(fields, row, strict=True)) for row in db.execute(query, codes)]
    return {
        "source": "11footy",
        "built_at": metadata[0][2],
        "licence_as_reported": metadata[0][3],
        "scope": codes,
        "competitions": rows,
        "codes_without_played_matches": sorted(approved_codes - {r["competition_code"] for r in rows}),
        "limitations": [
            "Coverage of observed records, not evidence of complete event capture.",
            "Shot layers are not summed; duplicate events and accuracy remain unvalidated.",
            "Reported starters are historical, not pre-match predicted lineups.",
            "No point-in-time guarantees; do not use these records as pre-match features.",
            "No production ingestion; non-commercial research only subject to source terms.",
        ],
    }



# Explicit men's top-flight competition keys from data/arsiv/yarismalar.csv.
ARCHIVE_LEAGUES = {
    "PL": ("E0", {"england/1-premierleague", "england/1-premierleague-full", "england/eng.1", "espn/eng.1", "fd/E0"}),
    "LL": ("SP1", {"espana/1-liga", "espana/1-liga-full", "espana/es.1", "espn/esp.1", "fd/SP1"}),
    "SA": ("I1", {"italy/1-seriea", "italy/1-seriea-full", "espn/ita.1", "fd/I1"}),
    "BL": ("D1", {"deutschland/1-bundesliga", "deutschland/1-bundesliga-full", "deutschland/de.1",
                   "deutschland/openliga/de.1", "espn/ger.1", "fd/D1", "openligadb/bl1"}),
    "L1": ("F1", {"europe/france/fr1", "europe/france/fr1-full", "espn/fra.1", "fd/F1"}),
}


def _name(value: str) -> str:
    # Conservative normalization: retain words and accents; no inferred aliases.
    return " ".join(unicodedata.normalize("NFC", value or "").casefold().split())


def _candidate_name(value: str) -> str:
    # Diagnostic only: never merge records using this lossy key.
    text = unicodedata.normalize("NFKD", _name(value))
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    words = re.findall(r"[^\W_]+", text)
    return "".join(word for word in words if word not in {"fc", "cf", "afc", "ac", "sc", "club"})


def _nearby_dates(value: str) -> list[str]:
    try:
        day = dt.date.fromisoformat(value)
    except (TypeError, ValueError):
        return []
    return [(day + dt.timedelta(days=offset)).isoformat() for offset in (-1, 0, 1)]


def _score(home, away):
    try:
        h, a = Decimal(str(home)), Decimal(str(away))
        if all(v.is_finite() and v >= 0 and v == v.to_integral_value() for v in (h, a)):
            return int(h), int(a)
    except InvalidOperation:
        pass
    return None


def archive_overlap(path: Path, code: str, archive_root: Path) -> dict:
    """Conservative fixture comparison; unmatched is NOT a new match."""
    division, leagues = ARCHIVE_LEAGUES[code]
    index = defaultdict(set)
    candidate_index = defaultdict(set)
    for filename, compressed, league_col, allowed, cols in (
        ("matches.csv", False, "Division", {division},
         ("MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "HTHome", "HTAway")),
        ("arsiv/maclar.csv.gz", True, "yarisma", leagues,
         ("tarih", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep")),
    ):
        opener = gzip.open if compressed else open
        with opener(archive_root / filename, "rt", encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                if row[league_col] not in allowed or (compressed and row["durum"] != "FT"):
                    continue
                date, home, away, hg, ag, hh, ha = (row[c] for c in cols)
                ft = _score(hg, ag)
                if ft is not None and date and _name(home) and _name(away):
                    key = (date, _name(home), _name(away))
                    index[key].add((ft, _score(hh, ha)))
                    candidate_index[(date, _candidate_name(home), _candidate_name(away), ft)].add(key)
    counts = dict.fromkeys(("source_played", "source_invalid", "unmatched_strict_key",
                            "conflicting_full_time", "matching_full_time",
                            "matching_full_time_missing_archive_half_time",
                            "conflicting_half_time", "regular_score_from_final",
                            "unmatched_unique_normalized_candidate",
                            "unmatched_ambiguous_normalized_candidates",
                            "unmatched_no_normalized_candidate"), 0)
    with sqlite3.connect(path.resolve(strict=True).as_uri() + "?mode=ro", uri=True) as db:
        db.execute("PRAGMA query_only = ON")
        rows = db.execute("""
            SELECT m.local_date, h.name, a.name, m.home_goals_regular_time,
                   m.away_goals_regular_time, m.home_goals_half_time, m.away_goals_half_time,
                   m.home_goals, m.away_goals, m.extra_time_played,
                   m.shootout_home_goals, m.shootout_away_goals
            FROM matches m LEFT JOIN teams h ON h.team_id=m.home_team_id
            LEFT JOIN teams a ON a.team_id=m.away_team_id
            WHERE m.competition_code=? AND m.status='played'
        """, (code,))
        for date, home, away, hg, ag, hh, ha, final_h, final_a, extra, pen_h, pen_a in rows:
            counts["source_played"] += 1
            ft, ht = _score(hg, ag), _score(hh, ha)
            # VDF 1 stores regular_time only when extra time was played.
            # These five domestic league scopes have no extra-time fixtures.
            # Never substitute a final score if extra time or shootout is indicated.
            if hg is None and ag is None and extra in (None, 0) and pen_h is None and pen_a is None:
                ft = _score(final_h, final_a)
                if ft is not None:
                    counts["regular_score_from_final"] += 1
            if not date or not _name(home) or not _name(away) or ft is None:
                counts["source_invalid"] += 1
                continue
            records = index.get((date, _name(home), _name(away)))
            if not records:
                counts["unmatched_strict_key"] += 1
                candidates = set()
                if _candidate_name(home) and _candidate_name(away):
                    for near in _nearby_dates(date):
                        candidates.update(candidate_index.get(
                            (near, _candidate_name(home), _candidate_name(away), ft), ()))
                if len(candidates) == 1:
                    counts["unmatched_unique_normalized_candidate"] += 1
                elif candidates:
                    counts["unmatched_ambiguous_normalized_candidates"] += 1
                else:
                    counts["unmatched_no_normalized_candidate"] += 1
            elif {r[0] for r in records} != {ft}:
                counts["conflicting_full_time"] += 1
            else:
                counts["matching_full_time"] += 1
                known_ht = {r[1] for r in records if r[1] is not None}
                if ht is not None and not known_ht:
                    counts["matching_full_time_missing_archive_half_time"] += 1
                elif ht is not None and known_ht != {ht}:
                    counts["conflicting_half_time"] += 1
    return {"competition_code": code, **counts,
            "limitations": ["Exact date and conservative team-name normalization only.",
                            "Unmatched records require manual alias/date review; not new matches.",
                            "Normalized same-score candidates within one day are diagnostics only.",
                            "No archive write or claim of independent accuracy."]}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("--verified-men-code", action="append", required=True,
                        help="Competition code independently verified as men's football; repeat as needed")
    parser.add_argument("--archive-root", type=Path, help="Optional read-only comparison with existing data directory")
    args = parser.parse_args()
    result = audit(args.database, set(args.verified_men_code))
    if args.archive_root is not None:
        result["archive_overlap"] = [archive_overlap(args.database, code, args.archive_root)
                                     for code in sorted(set(args.verified_men_code))]
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
