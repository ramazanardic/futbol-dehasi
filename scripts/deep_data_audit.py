"""Read-only 11footy VDF 1 coverage audit; no prediction or raw data export."""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import math
import re
import unicodedata
import zipfile
from zoneinfo import ZoneInfo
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



def recent_coverage(path: Path, approved_codes: set[str], since: str = "2020-01-01") -> dict:
    """Calendar-year observed coverage; no assertion that the fixture universe is complete."""
    if dt.date.fromisoformat(since).isoformat() != since or not approved_codes:
        raise ValueError("Valid ISO date and verified men's codes required")
    codes = sorted(approved_codes)
    with sqlite3.connect(path.resolve(strict=True).as_uri() + "?mode=ro", uri=True) as db:
        db.execute("PRAGMA query_only = ON")
        columns = {name: {r[1] for r in db.execute(f"PRAGMA table_info({name})")}
                   for name in ("match_team_statistics", "match_players", "match_team_sheets",
                                "player_match_statistics", "match_events", "shots", "matches")}
        fields = {}
        unavailable = []
        def both(label, table, needed, predicate):
            if {"match_id", "team_id", *needed} <= columns[table]:
                fields[label] = " AND ".join(
                    f"EXISTS (SELECT 1 FROM {table} t WHERE t.match_id=m.match_id "
                    f"AND t.team_id=m.{side}_team_id AND ({predicate}))"
                    for side in ("home", "away"))
            else:
                unavailable.append(label)

        fields["half_scores_present"] = "m.home_goals_half_time IS NOT NULL AND m.away_goals_half_time IS NOT NULL"
        for field in ("shots", "shots_on_target", "corners", "fouls", "offsides", "yellow_cards", "red_cards"):
            # Report rows only for corners/fouls, because feed stubs can be zero.
            predicate = f"typeof(t.{field})='integer' AND t.{field}>=0"
            needed = {field}
            if field in {"corners", "fouls"}:
                predicate += " AND t.layer='report'"
                needed.add("layer")
            both("both_teams_observed_" + field, "match_team_statistics", needed, predicate)
        for field in ("passes", "accurate_passes", "crosses", "long_balls", "tackles", "interceptions", "clearances", "saves"):
            both("both_teams_observed_" + field, "match_team_statistics", {field},
                 f"typeof(t.{field})='integer' AND t.{field}>=0")
        both("both_teams_possession_present", "match_team_statistics", {"possession_percent"},
             "typeof(t.possession_percent) IN ('integer','real') AND t.possession_percent BETWEEN 0 AND 100")
        both("both_teams_formation_present", "match_team_sheets", {"formation"},
             "length(trim(t.formation))>0")
        both("both_teams_any_player_statistics", "player_match_statistics", {"player_id"}, "t.player_id IS NOT NULL")
        both("both_teams_observed_shot_xg", "shots", {"xg"}, "typeof(t.xg) IN ('integer','real') AND t.xg BETWEEN 0 AND 1")
        if {"match_id", "team_id", "player_id", "started", "minutes_played"} <= columns["match_players"]:
            fields["both_teams_11_starters_with_minutes"] = " AND ".join(
                f"(SELECT COUNT(DISTINCT p.player_id) FROM match_players p WHERE p.match_id=m.match_id "
                f"AND p.team_id=m.{side}_team_id AND p.started=1 AND p.minutes_played>=0)=11 "
                f"AND (SELECT COUNT(DISTINCT p.player_id) FROM match_players p WHERE p.match_id=m.match_id "
                f"AND p.team_id=m.{side}_team_id AND p.started=1)=11"
                for side in ("home", "away"))
            for field in ("assists", "shots", "shots_on_target", "key_passes", "fouls_committed", "yellow_cards"):
                label = "all_22_starters_observed_" + field
                if {"match_id", "team_id", "player_id", field} <= columns["player_match_statistics"]:
                    fields[label] = fields["both_teams_11_starters_with_minutes"] + " AND NOT EXISTS (" + (
                        "SELECT 1 FROM match_players p WHERE p.match_id=m.match_id AND p.started=1 "
                        "AND p.team_id IN (m.home_team_id,m.away_team_id) AND NOT EXISTS ("
                        "SELECT 1 FROM player_match_statistics t WHERE t.match_id=p.match_id "
                        "AND t.team_id=p.team_id AND t.player_id=p.player_id "
                        f"AND typeof(t.{field})='integer' AND t.{field}>=0))")
                else:
                    unavailable.append(label)
        else:
            unavailable.extend(["both_teams_11_starters_with_minutes", "all_22_starters_statistics"])
        if {"match_id", "event_id"} <= columns["match_events"]:
            fields["any_event_record"] = "EXISTS (SELECT 1 FROM match_events t WHERE t.match_id=m.match_id)"
        else:
            unavailable.append("any_event_record")
        projections = ", ".join(f"SUM(CASE WHEN {expr} THEN 1 ELSE 0 END)" for expr in fields.values())
        placeholders = ",".join("?" for _ in codes)
        query = f"""SELECT m.competition_code, substr(m.local_date,1,4), COUNT(*), {projections}
                    FROM matches m WHERE m.status='played' AND m.local_date>=?
                    AND m.competition_code IN ({placeholders})
                    GROUP BY m.competition_code, substr(m.local_date,1,4)
                    ORDER BY m.competition_code, substr(m.local_date,1,4)"""
        rows = []
        for row in db.execute(query, [since, *codes]):
            n = row[2]
            rows.append({"competition_code": row[0], "year": row[1], "observed_played": n,
                         "observed": dict(zip(fields, row[3:], strict=True)),
                         "not_observed": {key: n - val for key, val in zip(fields, row[3:], strict=True)}})
    return {"since": since, "calendar_years": rows, "schema_unavailable": unavailable,
            "not_measured": ["external_fixture_universe", "injury_history", "odds_history",
                             "xGOT", "point_in_time_lineups", "event_completeness"],
            "limitations": ["Denominator is source-observed played matches, not official fixtures.",
                            "Presence does not prove accuracy or complete events.",
                            "Player coverage measures starters; substitutes not counted.",
                            "Some shot xG present does not establish complete shot capture.",
                            "Corners and fouls count report rows only to avoid zero feed stubs.",
                            "Non-commercial research; no production ingestion."]}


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


def _valid_half(ht, ft):
    return ht is not None and all(h <= f for h, f in zip(ht, ft, strict=True))



def _reference_index(path: Path):
    """Fjelstul (Wikipedia-derived): men's PL, season + ordered teams only."""
    index = defaultdict(list)
    with path.open("rt", encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["division"] != "Premier League" or row["tier"] != "1":
                continue
            score = _score(row["home_team_score"], row["away_team_score"])
            if score is not None:
                key = (row["season"], _name(row["home_team_name"]), _name(row["away_team_name"]))
                index[key].append(score)
    return index


def _reference_verdict(reference, date, home, away, ft, archive_scores):
    """Do not use result itself for identity matching or resolve ambiguous fixtures."""
    try:
        day = dt.date.fromisoformat(date)
    except (ValueError, TypeError):
        return "unavailable"
    season = str(day.year - (day.month < 7))
    candidates = reference.get((season, _name(home), _name(away)), ())
    if len(candidates) != 1:
        return "ambiguous" if candidates else "unavailable"
    score = candidates[0]
    if score == ft:
        return "supports_11footy"
    if score in archive_scores:
        return "supports_archive_alternative"
    return "supports_neither"



WYSCOUT_SCOPE = {
    "PL": ("England", "Europe/London"), "LL": ("Spain", "Europe/Madrid"),
    "SA": ("Italy", "Europe/Rome"), "BL": ("Germany", "Europe/Berlin"),
    "L1": ("France", "Europe/Paris"),
}


def _wyscout_index(directory: Path, code: str):
    """2017/18 men's top-flight sample; use identities, not scores, for matching."""
    country, timezone = WYSCOUT_SCOPE[code]
    teams = {t["wyId"]: t for t in json.loads((directory / "teams.json").read_text(encoding="utf-8"))
             if t["type"] == "club"}
    index = defaultdict(dict)
    with zipfile.ZipFile(directory / "matches.zip") as archive:
        members = [p for p in archive.namelist()
                   if Path(p).name.casefold() == f"matches_{country}.json".casefold()]
        if len(members) != 1:
            raise ValueError(f"Missing or ambiguous Wyscout file for {country}")
        rows = json.loads(archive.read(members[0]))
    for row in rows:
        if row["status"] != "Played" or row["duration"] != "Regular":
            continue
        sides = {t["side"]: t for t in row["teamsData"].values()}
        if set(sides) != {"home", "away"}:
            continue
        h, a = sides["home"], sides["away"]
        ft, ht = _score(h.get("score"), a.get("score")), _score(h.get("scoreHT"), a.get("scoreHT"))
        if ft is None:
            continue
        if not _valid_half(ht, ft):
            ht = None
        date = dt.datetime.fromisoformat(row["dateutc"]).replace(tzinfo=dt.timezone.utc)
        date = date.astimezone(ZoneInfo(timezone)).date().isoformat()
        names = [{_name(teams[t["teamId"]][field]) for field in ("name", "officialName")}
                 for t in (h, a)]
        for home in names[0] - {""}:
            for away in names[1] - {""}:
                index[(date, home, away)][row["wyId"]] = (ft, ht)
    return index


def _wyscout_candidate_index(index):
    """Lossy name normalization is diagnostic only; preserve every fixture ID."""
    candidates = defaultdict(dict)
    for (date, home, away), records in index.items():
        h, a = _candidate_name(home), _candidate_name(away)
        if h and a:
            candidates[(date, h, a)].update(records)
    return candidates


def _wyscout_candidate_verdict(index, key, ft, ht):
    date, home, away = key
    candidates = index.get((date, _candidate_name(home), _candidate_name(away)), {})
    if len(candidates) != 1:
        return "ambiguous" if candidates else "unavailable"
    ref_ft, ref_ht = next(iter(candidates.values()))
    if ref_ft != ft:
        return "full_time_disagrees"
    if ht is None or ref_ht is None:
        return "half_time_unavailable"
    return "both_scores_agree" if ref_ht == ht else "half_time_disagrees"


def _wyscout_verdict(index, key, ft, ht):
    candidates = index.get(key, {})
    if len(candidates) != 1:
        return "ambiguous" if candidates else "unavailable"
    ref_ft, ref_ht = next(iter(candidates.values()))
    if ref_ft != ft:
        return "full_time_disagrees"
    if ht is None or ref_ht is None:
        return "half_time_unavailable"
    return "both_scores_agree" if ref_ht == ht else "half_time_disagrees"



FOOTBALL_CHARTS_CODES = {
    "PL": ("premier", "England"), "LL": ("spain1", "Spain"),
    "SA": ("italy1", "Italy"), "BL": ("germany1", "Germany"),
    "L1": ("france1", "France"),
}


def _football_charts_index(path: Path, code: str):
    """CC BY 4.0 snapshot; explicitly scope men's first divisions before score parsing."""
    league, country = FOOTBALL_CHARTS_CODES[code]
    timezone = ZoneInfo(WYSCOUT_SCOPE[code][1])
    index = defaultdict(dict)
    with path.open("rt", encoding="utf-8-sig", newline="") as stream:
        for row_id, row in enumerate(csv.DictReader(stream)):
            if row["league"] != league or row["country"] != country:
                continue
            if row["season"] not in {"2023-2024", "2024-2025", "2025-2026"}:
                continue
            try:
                instant = dt.datetime.fromisoformat(row["kickoff_utc"].replace("Z", "+00:00"))
                if instant.tzinfo is None:
                    continue
                date = instant.astimezone(timezone).date().isoformat()
            except (ValueError, AttributeError):
                continue
            ft = _score(row["home_goals"], row["away_goals"])
            parts = row["ft_result"].split(":")
            if ft is None or len(parts) != 2 or _score(*parts) != ft:
                continue
            parts = row["ht_result"].split(":")
            ht = _score(*parts) if len(parts) == 2 else None
            if not _valid_half(ht, ft):
                ht = None
            home, away = _name(row["home_team"]), _name(row["away_team"])
            if home and away and home != away:
                index[(date, home, away)][row_id] = (ft, ht)
    if not index:
        raise ValueError(f"No scoped Football Charts reference for {code}")
    return index



def _half_events(ft, ht):
    h2, a2 = ft[0] - ht[0], ft[1] - ht[1]
    h1, a1 = ht
    return (int(h1 + a1 >= 1), int(h1 + a1 >= 2),
            int(h2 + a2 >= 1), int(h2 + a2 >= 2),
            int(h1 > 0 and a1 > 0), int(h2 > 0 and a2 > 0),
            int(h1 > 0 and a1 > 0 and h2 > 0 and a2 > 0))


SHADOW_MARKETS = ("first_half_over_0_5", "first_half_over_1_5",
                  "second_half_over_0_5", "second_half_over_1_5",
                  "first_half_btts", "second_half_btts", "both_halves_btts")


def _shadow_measure(baseline, additions, first_test=2020):
    """League-frequency pilot only: both arms train strictly before each test season.

    Test labels are existing consistent archive labels, not the added labels.
    No market odds, match-specific forecasts or production parameters.
    """
    by_season = {}
    for season in sorted({s for s, _ in baseline if s >= first_test}):
        train = [y for s, y in baseline if s < season]
        extra = [y for s, y in additions if s < season]
        test = [y for s, y in baseline if s == season]
        if len(train) < 100 or len(test) < 30:
            continue
        losses = {}
        for label, data in (("baseline", train), ("augmented", train + extra)):
            metrics = {}
            for i, name in enumerate(SHADOW_MARKETS):
                p = (sum(y[i] for y in data) + 0.5) / (len(data) + 1)
                ll = -sum(y[i] * math.log(p) + (1 - y[i]) * math.log1p(-p) for y in test) / len(test)
                brier = sum((p - y[i]) ** 2 for y in test) / len(test)
                metrics[name] = {"log_loss": ll, "brier": brier}
            losses[label] = metrics
        by_season[str(season)] = {"train_baseline": len(train), "train_added": len(extra),
                                  "test": len(test), **losses}
    n = sum(row["test"] for row in by_season.values())
    overall = {}
    if n:
        for name in SHADOW_MARKETS:
            overall[name] = {
                metric: sum(row["test"] * (row["augmented"][name][metric] -
                                          row["baseline"][name][metric])
                            for row in by_season.values()) / n
                for metric in ("log_loss", "brier")
            }
    return {"test_matches": n, "candidate_labels": len(additions),
            "seasons": by_season, "augmented_minus_baseline": overall,
            "limitations": ["Frequency-only pilot; not a Yari Motoru backtest.",
                            "Retrospective snapshot; historical availability unknown.",
                            "No production writes, no betting returns."]}



def _motor_candidates(primary: Path, division: str, candidates, source_key_counts):
    """Conservative exclusion: even unrelated same-score fixtures nearby veto addition."""
    primary_scores, primary_names = set(), set()
    with primary.open("rt", encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["Division"] != division:
                continue
            date = row["MatchDate"]
            ft = _score(row["FTHome"], row["FTAway"])
            if ft is not None:
                primary_scores.add((date, ft))
            primary_names.add((date, _candidate_name(row["HomeTeam"]), _candidate_name(row["AwayTeam"])))
    names = defaultdict(set)
    for key, ft, ht in candidates:
        date, home, away = key
        names[(date, _candidate_name(home), _candidate_name(away))].add(key)
    accepted = []
    rejected = dict.fromkeys(("source_identity_not_unique", "candidate_identity_collision",
                              "possible_primary_duplicate"), 0)
    for key, ft, ht in candidates:
        date, home, away = key
        nearby = _nearby_dates(date)
        h, a = _candidate_name(home), _candidate_name(away)
        if source_key_counts[key] != 1 or not nearby or not h or not a:
            rejected["source_identity_not_unique"] += 1
            continue
        possible = set().union(*(names.get((d, h, a), set()) for d in nearby))
        if possible != {key}:
            rejected["candidate_identity_collision"] += 1
            continue
        if any((d, ft) in primary_scores or (d, h, a) in primary_names for d in nearby):
            rejected["possible_primary_duplicate"] += 1
            continue
        accepted.append((key, ft, ht))
    return accepted, rejected



def _primary_candidate_review(primary: Path, division: str, candidates):
    """Diagnose the duplicate veto, without promoting fuzzy identities."""
    from quantfoot.data.arsiv import team_key

    identities = defaultdict(list)
    scores = defaultdict(list)
    with primary.open("rt", encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["Division"] != division:
                continue
            date = row["MatchDate"]
            ft = _score(row["FTHome"], row["FTAway"])
            ht = _score(row["HTHome"], row["HTAway"])
            key = (date, team_key(row["HomeTeam"]), team_key(row["AwayTeam"]))
            identities[key].append((ft, ht))
            if ft is not None:
                scores[(date, ft)].append(ht)
    counts = dict.fromkeys(("same_identity_both_scores_agree", "same_identity_missing_half",
                            "same_identity_half_disagrees", "same_identity_full_disagrees",
                            "ambiguous_identity", "score_only_candidate", "no_candidate"), 0)
    for key, ft, ht in candidates:
        date, home, away = key
        h, a = team_key(home), team_key(away)
        matches = [v for d in _nearby_dates(date) for v in identities.get((d, h, a), ())]
        if not h or not a or len(matches) > 1:
            counts["ambiguous_identity"] += 1
        elif matches:
            old_ft, old_ht = matches[0]
            if old_ft != ft:
                counts["same_identity_full_disagrees"] += 1
            elif old_ht is None:
                counts["same_identity_missing_half"] += 1
            elif old_ht == ht:
                counts["same_identity_both_scores_agree"] += 1
            else:
                counts["same_identity_half_disagrees"] += 1
        elif any(scores.get((d, ft)) for d in _nearby_dates(date)):
            counts["score_only_candidate"] += 1
        else:
            counts["no_candidate"] += 1
    return counts


def _motor_measure(primary: Path, division: str, candidates, source_key_counts):
    """Research-only actual Yari Motoru fit, restricted to one league per runner."""
    import numpy as np
    import pandas as pd
    import yari_motoru_backtest as bt

    extras, rejected = _motor_candidates(primary, division, candidates, source_key_counts)
    result = {"input_candidates": len(candidates), "eligible_additions": len(extras),
              "rejected": rejected, "primary_candidate_review": _primary_candidate_review(primary, division, candidates),
              "test_matches": 0, "seasons": {}, "augmented_minus_baseline": {},
              "limitations": ["Same-league refit of actual engine, not global live parameters.",
                              "Shared original odds; no added match odds or changed test labels.",
                              "Retrospective source availability unknown; non-commercial research only.",
                              "Conservative duplicate veto can exclude legitimate fixtures. No ROI."]}
    df = bt.load(primary)
    df = df[df.Division == division].copy()
    df = df[(df[["FTHome", "FTAway", "HTHome", "HTAway"]] >= 0).all(axis=1)]
    df["_fixture"] = list(zip(df.MatchDate.dt.strftime("%Y-%m-%d"),
                             df.HomeTeam.map(_name), df.AwayTeam.map(_name)))
    df = df[~df["_fixture"].duplicated(keep=False)].drop(columns="_fixture")
    if df.empty or not (df.PSHome.notna() & df.PSOver25.notna()).any():
        return result
    priced, grids = bt.priced_grids(df)
    additions = pd.DataFrame([
        {"Division": division, "MatchDate": pd.Timestamp(key[0]), "HomeTeam": key[1],
         "AwayTeam": key[2], "FTHome": ft[0], "FTAway": ft[1], "HTHome": ht[0], "HTAway": ht[1],
         "season": int(key[0][:4]) - (int(key[0][5:7]) < 7)}
        for key, ft, ht in extras
    ])
    expanded = pd.concat([df, additions], ignore_index=True) if extras else df
    h, a = bt._H1, bt._A1
    h2, a2 = bt._H2, bt._A2
    masks = [(h + a >= 1), (h + a >= 2), (h2 + a2 >= 1), (h2 + a2 >= 2),
             (h > 0) & (a > 0), (h2 > 0) & (a2 > 0),
             (bt._FH + bt._FA >= 5), (bt._FH + bt._FA >= 7)]
    names = ("first_half_over_0_5", "first_half_over_1_5", "second_half_over_0_5",
             "second_half_over_1_5", "first_half_btts", "second_half_btts", "4.5_ust", "6.5_ust")
    events = np.concatenate([bt.EVENTS, np.stack(masks) & bt.ym._VALID])
    slices = {**bt.SLICES, **{name: len(bt.EVENTS) + i for i, name in enumerate(names)}}
    for season in sorted(int(s) for s in priced.season.unique() if s >= 2020):
        mask = (priced.season == season).to_numpy()
        test = priced[mask]
        base_n = int((df.season < season).sum())
        added_n = int((expanded.season < season).sum()) - base_n
        if base_n < 100 or len(test) < 30:
            continue
        y = bt.outcomes(test)
        observed = [_half_events((fh, fa), (hh, ha)) for fh, fa, hh, ha in
                    zip(test.FTHome, test.FTAway, test.HTHome, test.HTAway)]
        y.update({name: np.asarray(observed)[:, i] for i, name in enumerate(names[:6])})
        y["4.5_ust"] = (test.FTHome + test.FTAway >= 5).to_numpy(int)
        y["6.5_ust"] = (test.FTHome + test.FTAway >= 7).to_numpy(int)
        arms = {}
        for label, train in (("baseline", df), ("augmented", expanded)):
            prm = bt.fit_upto(train, priced, grids, season)
            grid = bt.ym.apply_score_factors(grids[mask], prm.score_factors)
            cell = np.einsum("ehaxy,haxy->eha", events, prm.table(division))
            probs = np.einsum("nha,eha->ne", grid, cell)
            if not np.isfinite(probs).all():
                raise ValueError("Nonfinite motor probabilities")
            metrics = {}
            for name, sl in slices.items():
                p = np.clip(probs[:, sl], 0, 1)
                target = y[name]
                if p.ndim == 2:
                    p = p / p.sum(axis=1, keepdims=True)
                    error = ((p - np.eye(p.shape[1])[target]) ** 2).sum(axis=1)
                else:
                    error = (p - target) ** 2
                metrics[name] = {"log_loss": float(bt.losses(p, target).mean()),
                                 "brier": float(error.mean())}
            arms[label] = metrics
        result["seasons"][str(season)] = {"train_baseline": base_n, "train_added": added_n,
                                         "test": len(test), **arms}
    n = sum(row["test"] for row in result["seasons"].values())
    result["test_matches"] = n
    if n:
        result["augmented_minus_baseline"] = {
            name: {metric: sum(row["test"] * (row["augmented"][name][metric] -
                         row["baseline"][name][metric]) for row in result["seasons"].values()) / n
                   for metric in ("log_loss", "brier")} for name in slices
        }
    return result



def _quarantine_review(provenance, extended_provenance, origin, source_scores, reference):
    """Simulate excluding a suspect cohort; never write or choose replacement scores."""
    counts = dict.fromkeys(("cohort_fixtures", "cohort_distinct_score_records",
                            "source_unavailable_or_ambiguous", "cohort_matches_source",
                            "cohort_conflicts_with_source", "conflict_supported_by_reference",
                            "other_exact_record_matches_source", "other_exact_record_conflicts",
                            "no_other_exact_record"), 0)
    for key, origins in extended_provenance.items():
        if origin not in origins:
            continue
        suspect = origins[origin]
        counts["cohort_fixtures"] += 1
        counts["cohort_distinct_score_records"] += len(suspect)
        remaining = set(provenance[key].get("matches.csv", ()))
        for other, records in origins.items():
            if other != origin:
                remaining.update(records)
        observed = source_scores.get(key, [])
        if len(observed) != 1:
            counts["source_unavailable_or_ambiguous"] += 1
            continue
        ft = observed[0]
        if {r[0] for r in suspect} == {ft}:
            counts["cohort_matches_source"] += 1
            continue
        counts["cohort_conflicts_with_source"] += 1
        if reference is not None and _reference_verdict(reference, *key, ft, {r[0] for r in suspect}) == "supports_11footy":
            counts["conflict_supported_by_reference"] += 1
        if not remaining:
            counts["no_other_exact_record"] += 1
        elif {r[0] for r in remaining} == {ft}:
            counts["other_exact_record_matches_source"] += 1
        else:
            counts["other_exact_record_conflicts"] += 1
    return counts


def archive_overlap(path: Path, code: str, archive_root: Path, reference_csv: Path | None = None,
                    wyscout_dir: Path | None = None, charts_csv: Path | None = None,
                    motor_shadow: bool = False) -> dict:
    """Conservative fixture comparison; unmatched is NOT a new match."""
    division, leagues = ARCHIVE_LEAGUES[code]
    if reference_csv is not None and code != "PL":
        raise ValueError("Fjelstul reference is only supported for PL")
    reference = _reference_index(reference_csv) if reference_csv is not None else None
    reference_counts = dict.fromkeys(("supports_11footy", "supports_archive_alternative",
                                      "supports_neither", "ambiguous", "unavailable"), 0)
    wyscout = _wyscout_index(wyscout_dir, code) if wyscout_dir is not None else None
    verdict_names = ("ambiguous", "unavailable", "full_time_disagrees", "half_time_unavailable",
                     "both_scores_agree", "half_time_disagrees")
    charts = _football_charts_index(charts_csv, code) if charts_csv is not None else None
    charts_counts = dict.fromkeys(verdict_names, 0)
    charts_missing_half_counts = dict.fromkeys(verdict_names, 0)
    wyscout_counts = dict.fromkeys(verdict_names, 0)
    wyscout_missing_half_counts = dict.fromkeys(verdict_names, 0)
    wyscout_candidates = _wyscout_candidate_index(wyscout) if wyscout is not None else None
    wyscout_candidate_counts = dict.fromkeys(verdict_names, 0)
    wyscout_candidate_missing_half_counts = dict.fromkeys(verdict_names, 0)
    missing_half_by_season = defaultdict(int)
    shadow_baseline = []
    shadow_additions = []
    shadow_seen = set()
    motor_candidates = []
    source_key_counts = defaultdict(int)
    source_scores = defaultdict(list)
    index = defaultdict(set)
    candidate_index = defaultdict(set)
    provenance = defaultdict(lambda: defaultdict(set))
    extended_provenance = defaultdict(lambda: defaultdict(set))
    full_conflicts_by_origin = defaultdict(int)
    half_conflicts_by_origin = defaultdict(int)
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
                    half = _score(hh, ha)
                    record = (ft, half)
                    index[key].add(record)
                    provenance[key][filename].add(record)
                    if compressed:
                        origin = (row.get("kaynak", "") or "unknown", row[league_col], row.get("sezon", "") or "unknown")
                        extended_provenance[key][origin].add(record)
                    candidate_index[(date, _candidate_name(home), _candidate_name(away), ft)].add(key)
    counts = dict.fromkeys(("source_played", "source_invalid", "unmatched_strict_key",
                            "conflicting_full_time", "matching_full_time",
                            "matching_full_time_missing_archive_half_time",
                            "conflicting_half_time", "regular_score_from_final",
                            "unmatched_unique_normalized_candidate",
                            "unmatched_ambiguous_normalized_candidates",
                            "unmatched_no_normalized_candidate"), 0)
    counts.update(dict.fromkeys((
        "source_half_missing", "source_half_exceeds_final",
        "conflicting_full_time_archive_internal",
        "conflicting_full_time_source_disagrees",
        "conflicting_full_time_matches_csv_disagrees",
        "conflicting_full_time_extended_archive_disagrees",
        "matching_full_time_missing_valid_archive_half_time",
        "matching_full_time_invalid_archive_half_time",
        "missing_valid_half_matches_both_archive_files",
        "missing_valid_half_matches_main_only",
        "missing_valid_half_matches_extended_only",
    ), 0))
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
            key = (date, _name(home), _name(away))
            source_key_counts[key] += 1
            source_scores[key].append(ft)
            if ht is None:
                counts["source_half_missing"] += 1
            elif not _valid_half(ht, ft):
                counts["source_half_exceeds_final"] += 1
            if wyscout is not None:
                verdict = _wyscout_verdict(wyscout, key, ft, ht)
                wyscout_counts[verdict] += 1
                candidate_verdict = None
                if verdict == "unavailable" and date >= "2017-07-01" and date < "2018-07-01":
                    candidate_verdict = _wyscout_candidate_verdict(wyscout_candidates, key, ft, ht)
                    wyscout_candidate_counts[candidate_verdict] += 1
            if charts is not None:
                charts_verdict = _wyscout_verdict(charts, key, ft, ht)
                charts_counts[charts_verdict] += 1
            records = index.get(key)
            # Keep the pilot on strict unique identities and agreeing full-time scores.
            # Baseline labels use archive values; add only externally corroborated missing halves.
            if records and {r[0] for r in records} == {ft} and key not in shadow_seen:
                shadow_seen.add(key)
                try:
                    day = dt.date.fromisoformat(date)
                    pilot_season = day.year - (day.month < 7)
                except (TypeError, ValueError):
                    pilot_season = None
                halves = {r[1] for r in records if r[1] is not None}
                if pilot_season is not None:
                    if len(halves) == 1 and _valid_half(next(iter(halves)), ft):
                        shadow_baseline.append((pilot_season, _half_events(ft, next(iter(halves)))))
                    elif not halves and _valid_half(ht, ft):
                        corroborated = ((wyscout is not None and _wyscout_verdict(wyscout, key, ft, ht) == "both_scores_agree")
                                        or (charts is not None and charts_verdict == "both_scores_agree"))
                        if corroborated:
                            shadow_additions.append((pilot_season, _half_events(ft, ht)))
                            motor_candidates.append((key, ft, ht))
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
                archive_scores = {r[0] for r in records}
                for origin, entries in extended_provenance[key].items():
                    if any(r[0] != ft for r in entries):
                        full_conflicts_by_origin[origin] += 1
                if reference is not None:
                    verdict = _reference_verdict(reference, date, home, away, ft, archive_scores)
                    reference_counts[verdict] += 1
                if len(archive_scores) > 1:
                    counts["conflicting_full_time_archive_internal"] += 1
                if ft not in archive_scores:
                    counts["conflicting_full_time_source_disagrees"] += 1
                for filename, label in (
                    ("matches.csv", "matches_csv"), ("arsiv/maclar.csv.gz", "extended_archive")
                ):
                    file_records = provenance[key].get(filename, set())
                    if any(r[0] != ft for r in file_records):
                        counts[f"conflicting_full_time_{label}_disagrees"] += 1
            else:
                counts["matching_full_time"] += 1
                known_ht = {r[1] for r in records if r[1] is not None}
                valid_ht = {half for half in known_ht if _valid_half(half, ft)}
                if known_ht - valid_ht:
                    counts["matching_full_time_invalid_archive_half_time"] += 1
                if _valid_half(ht, ft) and not valid_ht:
                    counts["matching_full_time_missing_valid_archive_half_time"] += 1
                    try:
                        day = dt.date.fromisoformat(date)
                        season = str(day.year - (day.month < 7))
                    except (TypeError, ValueError):
                        season = "unknown"
                    missing_half_by_season[season] += 1
                    if charts is not None:
                        charts_missing_half_counts[charts_verdict] += 1
                    if wyscout is not None:
                        wyscout_missing_half_counts[verdict] += 1
                        if candidate_verdict is not None:
                            wyscout_candidate_missing_half_counts[candidate_verdict] += 1
                    files = provenance[key]
                    if len(files) == 2:
                        counts["missing_valid_half_matches_both_archive_files"] += 1
                    elif "matches.csv" in files:
                        counts["missing_valid_half_matches_main_only"] += 1
                    else:
                        counts["missing_valid_half_matches_extended_only"] += 1
                if ht is not None and not known_ht:
                    counts["matching_full_time_missing_archive_half_time"] += 1
                elif ht is not None and known_ht != {ht}:
                    counts["conflicting_half_time"] += 1
                    for origin, entries in extended_provenance[key].items():
                        if any(r[1] is not None and r[1] != ht for r in entries):
                            half_conflicts_by_origin[origin] += 1
    return {"competition_code": code, **counts,
            "missing_valid_archive_half_by_season": dict(sorted(missing_half_by_season.items())),
            **({"espn_2013_14_quarantine_simulation": _quarantine_review(
                provenance, extended_provenance, ("espn", "espn/eng.1", "2013/14"),
                source_scores, reference)} if code == "PL" else {}),
            "extended_full_conflicts_by_origin": [dict(source=k[0], competition=k[1], season=k[2], matches=n)
                                                   for k, n in sorted(full_conflicts_by_origin.items())],
            "extended_half_conflicts_by_origin": [dict(source=k[0], competition=k[1], season=k[2], matches=n)
                                                   for k, n in sorted(half_conflicts_by_origin.items())],
            "half_frequency_shadow": _shadow_measure(shadow_baseline, shadow_additions),
            **({"yari_motoru_research_shadow": _motor_measure(archive_root / "matches.csv", division,
                                                            motor_candidates, source_key_counts)} if motor_shadow else {}),
            **({"football_charts_2023_26_review": charts_counts,
                "football_charts_missing_half_review": charts_missing_half_counts} if charts is not None else {}),
            **({"fjelstul_conflict_review": reference_counts} if reference is not None else {}),
            **({"wyscout_2017_18_review": wyscout_counts,
                "wyscout_missing_archive_half_review": wyscout_missing_half_counts,
                "wyscout_unmatched_2017_18_name_candidates": wyscout_candidate_counts,
                "wyscout_missing_half_name_candidates": wyscout_candidate_missing_half_counts} if wyscout is not None else {}),
            "limitations": ["Exact date and conservative team-name normalization only.",
                            "Unmatched records require manual alias/date review; not new matches.",
                            "Normalized same-score candidates within one day are diagnostics only.",
                            "Archive-file agreement does not establish independent provenance.",
                            "Wyscout normalized-name candidates are not confirmed identities.",
                            "Valid half-time scores must not exceed the regulation score.",
                            "No archive write or claim of independent accuracy."]}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("--verified-men-code", action="append", required=True,
                        help="Competition code independently verified as men's football; repeat as needed")
    parser.add_argument("--archive-root", type=Path, help="Optional read-only comparison with existing data directory")
    parser.add_argument("--reference-csv", type=Path, help="Optional Fjelstul PL final-score research reference")
    parser.add_argument("--wyscout-dir", type=Path, help="Optional pinned Wyscout 2017/18 match reference")
    parser.add_argument("--charts-csv", type=Path, help="Optional CC BY Football Charts results snapshot")
    parser.add_argument("--recent-only", action="store_true", help="Run only 2020+ coverage, not historical comparisons")
    parser.add_argument("--motor-shadow", action="store_true", help="Run actual same-league motor research refit")
    args = parser.parse_args()
    if args.motor_shadow and args.archive_root is None:
        parser.error("--motor-shadow requires --archive-root")
    if args.charts_csv is not None and args.archive_root is None:
        parser.error("--charts-csv requires --archive-root")
    if args.wyscout_dir is not None and args.archive_root is None:
        parser.error("--wyscout-dir requires --archive-root")
    if args.reference_csv is not None and (args.archive_root is None or set(args.verified_men_code) != {"PL"}):
        parser.error("--reference-csv requires --archive-root and PL only")
    if args.recent_only:
        if args.archive_root is not None:
            parser.error("--recent-only is incompatible with --archive-root")
        print(json.dumps(recent_coverage(args.database, set(args.verified_men_code)), ensure_ascii=False, indent=2))
        return
    result = audit(args.database, set(args.verified_men_code))
    result["coverage_since_2020"] = recent_coverage(args.database, set(args.verified_men_code))
    if args.archive_root is not None:
        result["archive_overlap"] = [archive_overlap(args.database, code, args.archive_root, args.reference_csv, args.wyscout_dir, args.charts_csv, args.motor_shadow)
                                     for code in sorted(set(args.verified_men_code))]
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
