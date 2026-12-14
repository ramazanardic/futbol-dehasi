"""Read-only 11footy VDF 1 coverage audit; no prediction or raw data export."""
from __future__ import annotations

import argparse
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


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("--verified-men-code", action="append", required=True,
                        help="Competition code independently verified as men's football; repeat as needed")
    args = parser.parse_args()
    print(json.dumps(audit(args.database, set(args.verified_men_code)), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
