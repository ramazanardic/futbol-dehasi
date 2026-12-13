"""ESPN günlük maç listesi ve kayıtlı maçla eşleştirme (ileri kayıt sonuçları ve ilk 11 güncellemesi için)."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
import datetime as dt
from typing import Any

from quantfoot.data.fixture_scope import excluded
from quantfoot.data.fixture_time import fixture_time, recorded_kickoff

ESPN_SCOREBOARD = "https://site.api.espn.com/apis/site/v2/sports/soccer/all/scoreboard"
ESPN_UA = {"User-Agent": "QuantFoot/3.0 (kisisel futbol arastirmasi; dusuk hizli okuma)"}
KICKOFF_TOLERANCE = dt.timedelta(minutes=20)
MIN_NAME_SCORE = 0.80
AMBIGUITY_MARGIN = 0.02


def parse_day_events(payload: Mapping[str, Any]) -> list[dict[str, Any]]:
    """ESPN ``all/scoreboard`` yanıtı -> bitmiş görünen maçlar (kimlik, ad alternatifleri, başlama saati)."""
    from quantfoot.data.arsiv import espn_completed_phase

    out: list[dict[str, Any]] = []
    for e in payload.get("events") or []:
        try:
            if excluded(e) or excluded(e.get("season") or {}):
                continue
            comp = (e.get("competitions") or [{}])[0]
            if espn_completed_phase((comp.get("status") or {}).get("type") or {}) is None:
                continue
            sides = {c.get("homeAway"): c for c in comp.get("competitors") or []}
            if any(excluded(sides[s]["team"]) for s in ("home", "away")):
                continue
            names = {}
            for side in ("home", "away"):
                team = sides[side]["team"]
                names[side] = [n for n in dict.fromkeys(
                    team.get(k) for k in ("displayName", "shortDisplayName", "name")) if isinstance(n, str) and n]
            if not names["home"] or not names["away"] or not str(e.get("id", "")).isdigit():
                continue
            out.append({"id": str(e["id"]), "kickoff": e.get("date"),
                        "home_names": names["home"], "away_names": names["away"]})
        except (KeyError, TypeError, AttributeError, IndexError):
            continue
    return out


def espn_day_events(day: str) -> list[dict[str, Any]] | None:
    """Bir günün ESPN scoreboard'u (tek istek). Hata durumunda None."""
    import requests

    try:
        r = requests.get(ESPN_SCOREBOARD, params={"dates": day.replace("-", ""), "limit": 1000},
                         headers=ESPN_UA, timeout=30)
        if r.status_code != 200:
            return None
        return parse_day_events(r.json())
    except (requests.RequestException, ValueError):
        return None


def match_event(fixture: Mapping[str, Any], events: Sequence[Mapping[str, Any]]) -> Mapping[str, Any] | None:
    """Ev/deplasman adları ve başlama saati tutan tek ESPN maçını seç; belirsizse hiçbirini seçme."""
    from quantfoot.data.fixture_identity import fixture_similarity as name_similarity

    ko = recorded_kickoff(fixture)
    home, away = fixture.get("home"), fixture.get("away")
    if ko is None or not isinstance(home, str) or not isinstance(away, str):
        return None
    scored = []
    for ev in events:
        ev_ko = fixture_time(ev.get("kickoff"))
        if ev_ko is None or abs(ev_ko - ko) > KICKOFF_TOLERANCE:
            continue
        sh = max((name_similarity(home, n) for n in ev["home_names"]), default=0.0)
        sa = max((name_similarity(away, n) for n in ev["away_names"]), default=0.0)
        if min(sh, sa) >= MIN_NAME_SCORE:
            scored.append((min(sh, sa), ev))
    if not scored:
        return None
    scored.sort(key=lambda t: -t[0])
    if len(scored) > 1 and scored[1][0] >= scored[0][0] - AMBIGUITY_MARGIN:
        return None
    return scored[0][1]
