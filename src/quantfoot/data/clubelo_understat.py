"""Günlük ücretsiz ClubElo CSV ve Understat 5 büyük lig xG/xGA akışı."""

from __future__ import annotations

import csv
import datetime as dt
import io
import math
from typing import Any, Mapping

import requests

from quantfoot.data.elo_context import _canonical_club_key
from quantfoot.data.fixture_scope import excluded
from quantfoot.data.understat import extract_json_blobs

CLUBELO_API = "http://api.clubelo.com/{date}"
UNDERSTAT_LEAGUE_URL = "https://understat.com/league/{league}/{season}"
UNDERSTAT_LEAGUES = ("EPL", "La_liga", "Bundesliga", "Serie_A", "Ligue_1")
HTTP_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) QuantFoot/0.2",
    "Accept": "text/html,application/json,text/csv,*/*",
}


def parse_clubelo_csv(csv_text: str) -> dict[str, float]:
    """ClubElo CSV çıktısını normalleştirilmiş {kulüp: elo} sözlüğüne çevirir."""
    out: dict[str, float] = {}
    reader = csv.DictReader(io.StringIO(csv_text.strip()))
    for row in reader:
        club = (row.get("Club") or "").strip()
        elo_raw = (row.get("Elo") or "").strip()
        if not club or not elo_raw or excluded({"home": club}):
            continue
        try:
            elo = round(float(elo_raw), 1)
        except ValueError:
            continue
        key = _canonical_club_key(club)
        if key and math.isfinite(elo):
            out[key] = elo
    return out


def fetch_clubelo_ratings(
    date: str | None = None,
    timeout: float = 20.0,
    session: requests.Session | None = None,
) -> dict[str, float]:
    """Belirtilen tarih (varsayılan bugün UTC) için api.clubelo.com Elo puanlarını çeker."""
    day = date or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    sess = session or requests.Session()
    resp = sess.get(CLUBELO_API.format(date=day), headers=HTTP_HEADERS, timeout=timeout)
    resp.raise_for_status()
    return parse_clubelo_csv(resp.text)


def merge_clubelo_fallback(
    existing_payload: Mapping[str, Any],
    fresh_ratings: Mapping[str, float],
    as_of_date: str,
) -> dict[str, Any]:
    """Yerel 3.100+ kulüplük havuzu silmeden ClubElo güncel puanlarıyla birleştirir."""
    merged = dict(existing_payload.get("ratings") or {})
    updated = 0
    for club, elo in fresh_ratings.items():
        if excluded({"home": club}):
            continue
        try:
            value = round(float(elo), 1)
        except (TypeError, ValueError, OverflowError):
            continue
        if (key := _canonical_club_key(club)) and math.isfinite(value):
            merged[key] = value
            updated += 1
    sorted_ratings = dict(sorted(merged.items(), key=lambda kv: -float(kv[1])))
    result = dict(existing_payload)
    result["source"] = (
        "QuantFoot Local Cross-League Elo + Daily api.clubelo.com Sync"
    )
    result["through_date"] = as_of_date
    result["clubelo_synced_clubs"] = updated
    result["clubs"] = len(sorted_ratings)
    result["ratings"] = sorted_ratings
    return result


def parse_understat_teams_html(html: str, league: str) -> list[dict[str, Any]]:
    """Understat lig sayfasındaki ``teamsData = JSON.parse('...')`` bloğunu ayrıştırır."""
    raw = extract_json_blobs(html).get("teamsData")
    if not isinstance(raw, dict):
        return []
    rows: list[dict[str, Any]] = []
    for team_obj in raw.values():
        title = str(team_obj.get("title") or "").strip()
        history = team_obj.get("history") or []
        if not title or not history or excluded({"league": league, "home": title}):
            continue
        matches = len(history)
        goals = sum(int(h.get("scored") or 0) for h in history)
        conceded = sum(int(h.get("missed") or 0) for h in history)
        xg = sum(float(h.get("xG") or 0.0) for h in history)
        xga = sum(float(h.get("xGA") or 0.0) for h in history)
        pts = sum(int(h.get("pts") or 0) for h in history)
        xpts = sum(float(h.get("xpts") or 0.0) for h in history)
        pts_diff = pts - xpts
        xg_diff = (goals - xg) - (conceded - xga)
        if pts_diff >= 4.0 and xg_diff >= 3.0:
            signal = "ASIRI_SANSLI"
        elif pts_diff <= -4.0 and xg_diff <= -3.0:
            signal = "ASIRI_SANSSIZ"
        else:
            signal = "DENGELI"
        rows.append(
            {
                "league": league,
                "team": title,
                "team_key": _canonical_club_key(title),
                "matches": matches,
                "goals": goals,
                "conceded": conceded,
                "xg": round(xg, 2),
                "xga": round(xga, 2),
                "xg_per_match": round(xg / matches, 2),
                "xga_per_match": round(xga / matches, 2),
                "pts": pts,
                "xpts": round(xpts, 2),
                "pts_minus_xpts": round(pts_diff, 2),
                "g_minus_xg": round(goals - xg, 2),
                "ga_minus_xga": round(conceded - xga, 2),
                "regresyon_sinyali": signal,
            }
        )
    rows.sort(key=lambda r: -abs(float(r["pts_minus_xpts"])))
    return rows


def current_european_season(now: dt.datetime | None = None) -> str:
    """Avrupa sezon başlangıç yılını döndürür (Ağustos-Mayıs -> başlangıç yılı)."""
    t = now or dt.datetime.now(dt.timezone.utc)
    return str(t.year if t.month >= 8 else t.year - 1)


def fetch_understat_top5(
    season: str | None = None,
    leagues: tuple[str, ...] = UNDERSTAT_LEAGUES,
    timeout: float = 20.0,
    session: requests.Session | None = None,
) -> dict[str, Any]:
    """5 büyük lig için Understat takım xG/xGA ve regresyon tablosunu çeker."""
    szn = season or current_european_season()
    sess = session or requests.Session()
    all_rows: list[dict[str, Any]] = []
    errors: dict[str, str] = {}
    for lg in leagues:
        try:
            resp = sess.get(
                UNDERSTAT_LEAGUE_URL.format(league=lg, season=szn),
                headers=HTTP_HEADERS,
                timeout=timeout,
            )
            resp.raise_for_status()
            all_rows.extend(parse_understat_teams_html(resp.text, league=lg))
        except Exception as exc:
            errors[lg] = str(exc)
    return {
        "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "season": szn,
        "teams_count": len(all_rows),
        "errors": errors,
        "teams": all_rows,
    }
