"""Bookmaker-agnostic Live Matchday & Team Rating Fetcher (ESPN + ClubElo).

Pure Python stdlib (``urllib.request`` + ``json``) with strict host allowlisting
to prevent SSRF. Fetches real daily football fixtures across top global leagues
from ESPN's public scoreboard API, estimates baseline expected goals from team
season records + home advantage (or market odds when ESPN provides them), and
runs the QuantFoot Pro multi-model ensemble for every match.
"""

from __future__ import annotations

import datetime as dt
import json
import math
import re
from typing import Any
import urllib.error
from urllib.parse import urlparse
import urllib.request

from quantfoot.config import DEFAULT_CONFIG
from quantfoot.data.elo_context import (
    fetch_clubelo_ratings as _fetch_clubelo_cached,
    load_local_absences,
    resolve_clubelo_rating,
)
from quantfoot.predictor import MatchForecastInput, predict_match

ALLOWED_HOSTS = frozenset({"site.api.espn.com"})
USER_AGENT = "QuantFoot-Pro/2.0 (+https://github.com/futbol-dehasi)"

DEFAULT_LEAGUES: tuple[tuple[str, str], ...] = (
    ("eng.1", "Premier League"),
    ("esp.1", "La Liga"),
    ("ita.1", "Serie A"),
    ("ger.1", "Bundesliga"),
    ("fra.1", "Ligue 1"),
    ("tur.1", "Süper Lig"),
    ("uefa.champions", "UEFA Champions League"),
    ("uefa.europa", "UEFA Europa League"),
    ("ned.1", "Eredivisie"),
    ("por.1", "Primeira Liga"),
    ("eng.2", "Championship"),
)

_RECORD_RE = re.compile(r"^\s*(\d+)\s*-\s*(\d+)\s*-\s*(\d+)\s*$")


def _safe_fetch_text(url: str, *, timeout: float = 4.5) -> str | None:
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
        raise ValueError(f"Blocked non-allowlisted URL host: {parsed.hostname}")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json,text/plain,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if resp.status != 200:
                return None
            return resp.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, TimeoutError, OSError):
        return None


def _parse_record_strength(record_text: str | None) -> tuple[float, int]:
    """Parse ESPN ``W-D-L`` record into points-per-game and matches played."""
    if not record_text:
        return 1.35, 0
    m = _RECORD_RE.match(str(record_text))
    if not m:
        return 1.35, 0
    w, d, l = int(m.group(1)), int(m.group(2)), int(m.group(3))
    played = w + d + l
    if played <= 0:
        return 1.35, 0
    ppg = (3.0 * w + 1.0 * d) / played
    # Empirical Bayes shrinkage toward league average 1.35 PPG
    shrunk = (played * ppg + 6.0 * 1.35) / (played + 6.0)
    return shrunk, played


def _parse_form_boost(form_str: str | None) -> float:
    """Recent 5-match form string (e.g. 'WWDLW') -> mild xG multiplier adjustment."""
    if not form_str:
        return 0.0
    chars = [c for c in str(form_str).upper() if c in {"W", "D", "L"}][-5:]
    if not chars:
        return 0.0
    pts = sum(3.0 if c == "W" else (1.0 if c == "D" else 0.0) for c in chars)
    ppg = pts / len(chars)
    # Bounded in [-0.14, +0.14] xG shift
    return max(-0.14, min(0.14, (ppg - 1.35) * 0.09))


def _american_to_decimal(val: Any) -> float | None:
    if val is None or isinstance(val, bool):
        return None
    try:
        s = str(val).strip().upper()
        if s == "EVEN":
            return 2.0
        n = float(s)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(n) or n == 0:
        return None
    if n >= 100:
        return round(1.0 + n / 100.0, 4)
    if n <= -100:
        return round(1.0 + 100.0 / abs(n), 4)
    if 1.01 < n < 100:
        return round(n, 4)
    return None


def _extract_espn_odds(comp: dict[str, Any]) -> tuple[float, float, float] | None:
    for item in comp.get("odds") or []:
        if not isinstance(item, dict):
            continue
        ml = item.get("moneyline") or {}
        h = _american_to_decimal((ml.get("home") or {}).get("close", {}).get("odds") or (item.get("homeTeamOdds") or {}).get("moneyLine"))
        d = _american_to_decimal((ml.get("draw") or {}).get("close", {}).get("odds") or (item.get("drawOdds") or {}).get("moneyLine"))
        a = _american_to_decimal((ml.get("away") or {}).get("close", {}).get("odds") or (item.get("awayTeamOdds") or {}).get("moneyLine"))
        if h and d and a and min(h, d, a) > 1.02:
            return (h, d, a)
    return None


def estimate_match_xg_from_espn(
    home_rec: str | None,
    away_rec: str | None,
    home_form: str | None = None,
    away_form: str | None = None,
) -> tuple[float, float]:
    """Derive calibrated baseline expected goals from team season PPG + recent form."""
    h_ppg, _ = _parse_record_strength(home_rec)
    a_ppg, _ = _parse_record_strength(away_rec)
    diff = h_ppg - a_ppg
    h_xg = 1.44 + 0.42 * diff + _parse_form_boost(home_form)
    a_xg = 1.14 - 0.36 * diff + _parse_form_boost(away_form)
    return round(max(0.45, min(3.20, h_xg)), 2), round(max(0.40, min(2.90, a_xg)), 2)


def parse_espn_league_events(
    payload: dict[str, Any],
    league_slug: str,
    league_name: str,
    *,
    clubelo_ratings: dict[str, float] | None = None,
    use_local_absences: bool = True,
) -> list[dict[str, Any]]:
    """Parse an ESPN soccer scoreboard payload into normalized fixture records + Pro forecasts."""
    fixtures: list[dict[str, Any]] = []
    elo_map = clubelo_ratings or {}
    is_uefa = str(league_slug or "").startswith("uefa.")
    for ev in payload.get("events") or []:
        if not isinstance(ev, dict):
            continue
        comps = ev.get("competitions") or []
        if not comps:
            continue
        comp = comps[0]
        competitors = comp.get("competitors") or []
        home = next((c for c in competitors if c.get("homeAway") == "home"), None)
        away = next((c for c in competitors if c.get("homeAway") == "away"), None)
        if not home or not away:
            continue

        h_team = (home.get("team") or {}).get("displayName") or (home.get("team") or {}).get("name") or "Ev Sahibi"
        a_team = (away.get("team") or {}).get("displayName") or (away.get("team") or {}).get("name") or "Deplasman"
        h_rec = next((r.get("summary") for r in (home.get("records") or []) if r.get("name") in {"overall", "All Splits"}), None)
        a_rec = next((r.get("summary") for r in (away.get("records") or []) if r.get("name") in {"overall", "All Splits"}), None)
        if not h_rec and home.get("records"):
            h_rec = home["records"][0].get("summary")
        if not a_rec and away.get("records"):
            a_rec = away["records"][0].get("summary")
        h_form = home.get("form")
        a_form = away.get("form")

        status_type = ((comp.get("status") or {}).get("type") or {})
        state = str(status_type.get("state") or "unknown").lower()
        status_label = str(status_type.get("shortDetail") or status_type.get("description") or "")
        h_score = home.get("score")
        a_score = away.get("score")
        sharp_1x2 = _extract_espn_odds(comp)
        h_xg, a_xg = estimate_match_xg_from_espn(h_rec, a_rec, h_form, a_form)

        h_elo = resolve_clubelo_rating(h_team, elo_map) if elo_map else None
        a_elo = resolve_clubelo_rating(a_team, elo_map) if elo_map else None
        h_abs = load_local_absences(h_team, league_id=league_slug) if use_local_absences else ()
        a_abs = load_local_absences(a_team, league_id=league_slug) if use_local_absences else ()

        forecast = predict_match(
            MatchForecastInput(
                home=h_team,
                away=a_team,
                league=league_name,
                home_xg=h_xg,
                away_xg=a_xg,
                home_elo=h_elo,
                away_elo=a_elo,
                elo_weight=(0.25 if is_uefa else 0.15) if (h_elo is not None and a_elo is not None) else 0.0,
                sharp_1x2_odds=sharp_1x2,
                market_weight=DEFAULT_CONFIG.fusion.market_weight if sharp_1x2 else 0.0,
                home_absences=h_abs,
                away_absences=a_abs,
            )
        )

        fixtures.append({
            "id": str(ev.get("id") or f"{league_slug}-{h_team}-{a_team}"),
            "league_slug": league_slug,
            "league": league_name,
            "kickoff_utc": str(ev.get("date") or ""),
            "state": state,
            "status_detail": status_label,
            "home_team": h_team,
            "away_team": a_team,
            "home_elo": round(h_elo, 1) if h_elo is not None else None,
            "away_elo": round(a_elo, 1) if a_elo is not None else None,
            "home_absences_count": len(h_abs),
            "away_absences_count": len(a_abs),
            "home_record": h_rec or "",
            "away_record": a_rec or "",
            "home_form": h_form or "",
            "away_form": a_form or "",
            "score": f"{h_score}-{a_score}" if state in {"in", "post"} and h_score is not None and a_score is not None else None,
            "estimated_xg": {"home": h_xg, "away": a_xg},
            "sharp_1x2_odds": list(sharp_1x2) if sharp_1x2 else None,
            "forecast": {
                "lambda_home": forecast["final_xg"]["home"],
                "lambda_away": forecast["final_xg"]["away"],
                "1x2": forecast["calibrated_1x2"],
                "fundamental_1x2": forecast["fundamental_1x2"],
                "market_1x2": forecast["market_1x2"],
                "temperature": forecast["temperature"],
                "model_components": forecast["model_components"],
                "ensemble_weights_used": forecast["ensemble_weights_used"],
                "ensemble_agreement": forecast["ensemble_agreement"],
                "market_edge_1x2": forecast["market_edge_1x2"],
                "lineup_adjustment": forecast["lineup_adjustment"],
                "over_under": forecast["markets"]["over_under"],
                "ht_ft": forecast["markets"].get("ht_ft"),
                "btts": forecast["markets"]["btts"],
                "asian_handicap_home": forecast["markets"]["asian_handicap_home"],
                "top_scores": forecast["markets"]["top_scores"][:5],
                "matrix_5x5": forecast["markets"]["matrix_5x5"],
                "uncertainty": forecast["uncertainty"],
                "xpts": forecast["markets"]["xpts"],
            },
        })
    return fixtures


def fetch_live_fixtures(
    *,
    date_iso: str | None = None,
    leagues: tuple[tuple[str, str], ...] = DEFAULT_LEAGUES,
    timeout: float = 4.0,
) -> dict[str, Any]:
    """Fetch real matches for ``date_iso`` (YYYY-MM-DD, default today UTC) from ESPN."""
    if date_iso:
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", date_iso):
            raise ValueError(f"Invalid date_iso format (expected YYYY-MM-DD): {date_iso!r}")
        parsed_day = dt.date.fromisoformat(date_iso)
        espn_date = parsed_day.strftime("%Y%m%d")
        iso_out = parsed_day.isoformat()
    else:
        today = dt.datetime.now(dt.timezone.utc).date()
        espn_date = today.strftime("%Y%m%d")
        iso_out = today.isoformat()

    elo_map = _fetch_clubelo_cached(as_of_date=iso_out, timeout=min(4.0, timeout))
    all_fixtures: list[dict[str, Any]] = []
    leagues_checked = 0
    leagues_ok = 0
    for slug, name in leagues:
        leagues_checked += 1
        url = f"https://site.api.espn.com/apis/site/v2/sports/soccer/{slug}/scoreboard?dates={espn_date}"
        raw = _safe_fetch_text(url, timeout=timeout)
        if not raw:
            continue
        try:
            payload = json.loads(raw)
        except ValueError:
            continue
        leagues_ok += 1
        all_fixtures.extend(
            parse_espn_league_events(payload, slug, name, clubelo_ratings=elo_map)
        )

    all_fixtures.sort(key=lambda f: (f["state"] != "pre", f["kickoff_utc"], f["league"], f["home_team"]))
    return {
        "date": iso_out,
        "source": "ESPN Public Scoreboard + ClubElo + Sakatlık + QuantFoot Pro",
        "leagues_checked": leagues_checked,
        "leagues_ok": leagues_ok,
        "count": len(all_fixtures),
        "fixtures": all_fixtures,
    }
