"""Understat gerçek xG — sayfadaki gömülü ``JSON.parse('...')`` bloklarını çözer (resmî API yok).

21 Kasım 2026 durumu: understat.com bu bilgisayardan "We will come back soon" bakım sayfası döndürüyor;
ayrıştırıcı hazır, site dönünce kendiliğinden çalışır. Bot koruması aşılmaz; düz GET + önbellek.
Ligler: EPL, La_liga, Bundesliga, Serie_A, Ligue_1, RFPL.
"""

from __future__ import annotations

import codecs
import datetime as dt
import json
import math
import re
from typing import Any

from quantfoot.data.match_dossier import CachedHttp, team_match_score

BASE = "https://understat.com"
UA = {"User-Agent": "QuantFoot/3.0 (kisisel futbol arastirmasi)"}
LEAGUES = {39: "EPL", 140: "La_liga", 78: "Bundesliga", 135: "Serie_A", 61: "Ligue_1", 235: "RFPL"}
_BLOB = re.compile(r"var\s+(\w+)\s*=\s*JSON\.parse\('((?:[^'\\]|\\.)*)'\)")


def extract_json_blobs(html: str) -> dict[str, Any]:
    """``var teamsData = JSON.parse('\\x7B...')`` → {"teamsData": {...}}."""
    out: dict[str, Any] = {}
    for name, raw in _BLOB.findall(html or ""):
        try:
            text = codecs.decode(raw.encode("ascii", "backslashreplace"), "unicode_escape")
            out[name] = json.loads(text)
        except (ValueError, UnicodeDecodeError):
            continue
    return out


def team_xg_form(teams_data: dict, team: str, last_n: int = 6, *,
                 before_day: dt.date | None = None) -> dict[str, Any] | None:
    """Son geçerli maçlar; saat dilimi güvenilir değilse kesim gününün tamamını dışla."""
    if last_n <= 0 or not isinstance(teams_data, dict):
        return None
    ranked = sorted(
        ((team_match_score(team, t.get("title", "")), t) for t in teams_data.values() if isinstance(t, dict)),
        key=lambda item: item[0], reverse=True,
    )
    if not ranked or ranked[0][0] < .72 or (len(ranked) > 1 and ranked[0][0] == ranked[1][0]):
        return None
    best = ranked[0][1]
    valid = []
    for h in best.get("history") or []:
        try:
            stamp = h.get("date") or h.get("datetime")
            day = None
            if stamp:
                timestamp = dt.datetime.fromisoformat(stamp)
                day = timestamp.date()
                if timestamp.tzinfo is not None:
                    # Uncertain provider day boundary: both interpretations must be earlier.
                    day = max(day, timestamp.astimezone(dt.timezone.utc).date())
            if before_day is not None and (day is None or day >= before_day):
                continue
            vals = tuple(float(h[k]) for k in ("xG", "xGA", "scored", "missed"))
        except (AttributeError, KeyError, TypeError, ValueError, OverflowError):
            continue
        if all(math.isfinite(v) and v >= 0 for v in vals):
            valid.append((day, vals))
    if before_day is not None:
        valid.sort(key=lambda entry: entry[0])
    recent = valid[-last_n:]
    if not recent:
        return None
    xg, xga, goals, conc = zip(*(vals for _, vals in recent))
    n = len(recent)
    return {"team": best.get("title"), "n": n, "xg": round(sum(xg) / n, 2), "xga": round(sum(xga) / n, 2),
            "goals": round(sum(goals) / n, 2), "conceded": round(sum(conc) / n, 2),
            "flag": ("şansın üstünde gol atıyor (gerileme beklenir)" if sum(goals) - sum(xg) > 0.5 * n else
                     "şansın altında gol atıyor (yükseliş beklenir)" if sum(xg) - sum(goals) > 0.5 * n else None)}


def league_teams(http: CachedHttp, league_id: int, season_start_year: int) -> tuple[dict | None, str]:
    code = LEAGUES.get(league_id)
    if not code:
        return None, "lig Understat'ta yok"
    html = http.get(f"{BASE}/league/{code}/{season_start_year}", None, UA, ttl_s=12 * 3600)
    if not isinstance(html, str):
        return None, "erişilemedi"
    blobs = extract_json_blobs(html)
    if "teamsData" not in blobs:
        return None, "sayfada veri yok (bakım sayfası olabilir)"
    return blobs["teamsData"], "tamam"
