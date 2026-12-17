"""Match research from ESPN's free keyless site API: form, rest, head-to-head, table, line-ups, absences.

Used next to the global price, never instead of it: the sharp price already contains public team news,
so the research is (1) context for the report and (2) a staleness guard — when a regular starter (above
all the goalkeeper or the top scorer) is missing from an announced line-up that was published after our
global price was fetched, the price may not include that news yet and the match is kept out of coupons.
"""

from __future__ import annotations

from quantfoot.data.arsiv import espn_head_referee
from quantfoot.data.fixture_scope import excluded
import datetime as dt
from functools import lru_cache, wraps
import re

import requests

BASE = "https://site.api.espn.com/apis/site/v2/sports/soccer"
UA = {"User-Agent": "Mozilla/5.0 (QuantFoot research)"}
REGULAR_MIN_STARTS = 4  # started >= 4 of the last 5 league games -> regular starter


class _GeciciHata(Exception):
    """A provider call failed (network, non-200, bad JSON); carries the value to return without caching it."""

    def __init__(self, yedek):
        super().__init__("geçici kaynak hatası")
        self.yedek = yedek


def _basari_onbellegi(maxsize: int):
    """lru_cache that keeps only answers the provider actually gave.

    A plain lru_cache also kept the empty result of a failed request, so one timeout hid a match's line-ups or a
    team's injuries until the process restarted. The wrapped function raises ``_GeciciHata(yedek)`` on a failed
    call; the caller gets ``yedek`` and the next call asks the provider again.
    """
    def deco(fn):
        cached = lru_cache(maxsize=maxsize)(fn)

        @wraps(fn)
        def wrapper(*args):
            try:
                return cached(*args)
            except _GeciciHata as e:
                return e.yedek
        wrapper.cache_clear = cached.cache_clear
        wrapper.cache_info = cached.cache_info
        return wrapper
    return deco


def _get(url: str, **params) -> dict | None:
    try:
        r = requests.get(url, params=params or None, headers=UA, timeout=15)
        return r.json() if r.status_code == 200 else None
    except (requests.RequestException, ValueError):
        return None


def espn_events(date_str: str) -> list[dict]:
    """All soccer events ESPN lists for a YYYYMMDD date: id, league slug, home, away, kickoff (UTC)."""
    js = _get(f"{BASE}/all/scoreboard", dates=date_str) or {}
    out = []
    for e in js.get("events", []):
        comp = (e.get("competitions") or [{}])[0]
        teams = {c.get("homeAway"): c.get("team", {}).get("displayName") for c in comp.get("competitors", [])}
        try:
            ko = dt.datetime.fromisoformat(e["date"].replace("Z", "+00:00"))
        except (KeyError, ValueError):
            continue
        if excluded(e) or excluded(e.get("season") or {}) or excluded(teams):
            continue
        if teams.get("home") and teams.get("away"):
            out.append({"id": e["id"], "home": teams["home"], "away": teams["away"], "kickoff": ko,
                        "uid": e.get("uid", "")})
    return out


@_basari_onbellegi(maxsize=4096)
def _summary(event_id: str) -> dict | None:
    js = _get(f"{BASE}/all/summary", event=event_id)  # "all" resolves any competition
    if js is None:
        raise _GeciciHata(None)
    return js


def _starters(summary: dict, team_id: str) -> list[dict]:
    for r in summary.get("rosters") or []:
        if str(r.get("team", {}).get("id")) == str(team_id):
            players = []
            for player in r.get("roster") or []:
                if player.get("starter") is not True:
                    continue
                athlete = player.get("athlete") or {}
                pid = athlete.get("id")
                if pid is None or not str(pid).strip():
                    return []
                players.append({"id": str(pid).strip(), "name": athlete.get("displayName"),
                                "pos": (player.get("position") or {}).get("abbreviation", "")})
            # Do not infer absences from a partial/duplicated provider response.
            return players if len(players) == len({p["id"] for p in players}) == 11 else []
    return []


def _squad(summary: dict, team_id: str) -> dict[str, dict]:
    """Matchday squad (starters + bench) of one team with per-match player stats: id -> record."""
    for r in summary.get("rosters") or []:
        if str(r.get("team", {}).get("id")) == str(team_id):
            out = {}
            for p in r.get("roster", []):
                if not p.get("athlete"):
                    continue
                st = {x.get("name"): x.get("value") for x in p.get("stats") or []}
                out[str(p["athlete"]["id"])] = {
                    "name": p["athlete"].get("displayName"),
                    "starter": bool(p.get("starter")),
                    "pos": (p.get("position") or {}).get("abbreviation", ""),
                    "goals": int(st.get("totalGoals") or 0),
                    "assists": int(st.get("goalAssists") or 0),
                    "shots": int(st.get("totalShots") or 0),
                    "sot": int(st.get("shotsOnTarget") or 0),
                    "saves": int(st.get("saves") or 0),
                    "conceded": int(st.get("goalsConceded") or 0),
                    "yellow": int(st.get("yellowCards") or 0),
                    "red": int(st.get("redCards") or 0),
                }
            return out
    return {}


def _pos_group(pos: str) -> str:
    """Map ESPN position abbreviation (G, GK, D, CB, LB, RB, M, CM, DM, AM, F, ST, LW, RW...) to G/D/M/F."""
    p = (pos or "").strip().upper()
    if not p:
        return "U"
    if p.startswith("G"):
        return "G"
    if p.startswith(("D", "CB", "LB", "RB", "WB", "SW", "FB")) and not p.startswith("DM"):
        return "D"
    if p.startswith(("M", "CM", "DM", "AM", "LM", "RM")):
        return "M"
    if p.startswith(("F", "ST", "CF", "LW", "RW", "SS", "W", "A")):
        return "F"
    return "U"


def summarize_recent_player_form(squads: list[dict[str, dict]]) -> dict:
    """Aggregate per-player goals, assists, shots, and GK saves across the last N matchday squads."""
    if not squads:
        return {"matches": 0, "hot_players": [], "recent_gk": None, "by_line": {}}
    agg: dict[str, dict] = {}
    for sq in squads:
        for pid, p in sq.items():
            rec = agg.setdefault(
                pid,
                {
                    "id": pid,
                    "name": p.get("name"),
                    "pos": p.get("pos", ""),
                    "line": _pos_group(p.get("pos", "")),
                    "starts": 0,
                    "apps": 0,
                    "goals": 0,
                    "assists": 0,
                    "shots": 0,
                    "sot": 0,
                    "saves": 0,
                    "conceded": 0,
                    "yellow": 0,
                    "red": 0,
                },
            )
            rec["apps"] += 1
            rec["starts"] += int(bool(p.get("starter")))
            rec["goals"] += int(p.get("goals") or 0)
            rec["assists"] += int(p.get("assists") or 0)
            rec["shots"] += int(p.get("shots") or 0)
            rec["sot"] += int(p.get("sot") or 0)
            rec["saves"] += int(p.get("saves") or 0)
            rec["conceded"] += int(p.get("conceded") or 0)
            rec["yellow"] += int(p.get("yellow") or 0)
            rec["red"] += int(p.get("red") or 0)

    players = list(agg.values())
    hot = sorted(
        (p for p in players if p["goals"] > 0 or p["assists"] > 0 or p["sot"] >= 3),
        key=lambda p: (-(p["goals"] * 3 + p["assists"] * 2 + p["sot"] * 0.4), -p["starts"]),
    )[:5]

    gks = sorted((p for p in players if p["line"] == "G" and p["starts"] > 0), key=lambda p: -p["starts"])
    recent_gk = None
    if gks:
        g = gks[0]
        faced = g["saves"] + g["conceded"]
        recent_gk = {
            "name": g["name"],
            "starts": g["starts"],
            "saves": g["saves"],
            "conceded": g["conceded"],
            "save_pct": round(g["saves"] / faced, 3) if faced else None,
            "conceded_per_game": round(g["conceded"] / g["starts"], 2) if g["starts"] else None,
        }

    by_line: dict[str, dict] = {}
    for ln in ("G", "D", "M", "F"):
        lp = [p for p in players if p["line"] == ln]
        by_line[ln] = {
            "players": len(lp),
            "goals": sum(p["goals"] for p in lp),
            "assists": sum(p["assists"] for p in lp),
            "shots": sum(p["shots"] for p in lp),
            "sot": sum(p["sot"] for p in lp),
            "cards": sum(p["yellow"] + 2 * p["red"] for p in lp),
        }

    return {"matches": len(squads), "hot_players": hot, "recent_gk": recent_gk, "by_line": by_line}


def likely_absentees(squads: list[dict[str, dict]]) -> list[dict]:
    """Infer injured / suspended players before the line-up is out, from the last matchday squads
    (oldest first): a player who started >= 3 of them but is not even on the bench in the latest one,
    or who was sent off in the latest one."""
    if len(squads) < 3:
        return []
    latest, previous = squads[-1], squads[-2]
    starts: dict[str, int] = {}
    info: dict[str, dict] = {}
    for sq in squads:
        for pid, p in sq.items():
            info[pid] = p
            starts[pid] = starts.get(pid, 0) + int(p["starter"])
    out = []
    for pid, n in starts.items():
        p = info[pid]
        if n >= 3 and pid not in latest:
            gone = 2 if pid not in previous else 1
            out.append({"name": p["name"], "pos": p["pos"], "reason": f"son {gone} maçta kadroda yok (muhtemel sakat/cezalı)",
                        "starts": n})
        elif pid in latest and latest[pid]["red"]:
            out.append({"name": p["name"], "pos": p["pos"], "reason": "son maçta kırmızı kart (cezalı olabilir)", "starts": n})
    single = [x for x in out if x["reason"].startswith("son 1 maçta")]
    if len(single) >= 4:  # several regulars out at once in one game = rotation (cup / fixture congestion), not injuries
        for x in single:
            x["reason"] = "son maçta kadroda yok (rotasyon olabilir)"
    return sorted(out, key=lambda x: -x["starts"])


def _player_stats(athlete: dict) -> dict:
    out = {}
    for cat in (athlete.get("statistics") or {}).get("splits", {}).get("categories", []):
        for st in cat.get("stats", []):
            out[st["name"]] = st.get("value") or 0.0
    return out


@_basari_onbellegi(maxsize=1024)
def team_profile(slug: str, team_id: str) -> dict | None:
    """Season player data for one team: top scorers, assisters, goalkeepers, cards, and line-by-line (G/D/M/F) units."""
    js = _get(f"{BASE}/{slug}/teams/{team_id}/roster")
    if js is None:
        raise _GeciciHata(None)
    if not js.get("athletes"):
        return None
    players = []
    for a in js["athletes"]:
        st = _player_stats(a)
        pos = (a.get("position") or {}).get("abbreviation", "")
        players.append({
            "name": a.get("displayName"),
            "pos": pos,
            "line": _pos_group(pos),
            "apps": int(st.get("appearances", 0)),
            "goals": int(st.get("totalGoals", 0)),
            "assists": int(st.get("goalAssists", 0)),
            "shots": int(st.get("totalShots", 0)),
            "sot": int(st.get("shotsOnTarget", 0)),
            "yellow": int(st.get("yellowCards", 0)),
            "red": int(st.get("redCards", 0)),
            "saves": int(st.get("saves", 0)),
            "conceded": int(st.get("goalsConceded", 0)),
        })
    scorers = sorted((p for p in players if p["goals"] > 0), key=lambda p: (-p["goals"], -p["assists"]))[:3]
    assisters = sorted((p for p in players if p["assists"] > 0), key=lambda p: (-p["assists"], -p["goals"]))[:3]
    keepers = sorted((p for p in players if p["line"] == "G" and p["apps"] > 0), key=lambda p: -p["apps"])
    gk = None
    backup_gk = None
    if keepers:
        k = keepers[0]
        faced = k["saves"] + k["conceded"]
        gk = {
            "name": k["name"],
            "apps": k["apps"],
            "saves": k["saves"],
            "conceded": k["conceded"],
            "save_pct": round(k["saves"] / faced, 3) if faced else None,
            "conceded_per_game": round(k["conceded"] / k["apps"], 2) if k["apps"] else None,
        }
        if len(keepers) >= 2:
            k2 = keepers[1]
            faced2 = k2["saves"] + k2["conceded"]
            backup_gk = {
                "name": k2["name"],
                "apps": k2["apps"],
                "save_pct": round(k2["saves"] / faced2, 3) if faced2 else None,
                "conceded_per_game": round(k2["conceded"] / k2["apps"], 2) if k2["apps"] else None,
            }
    cards = sorted((p for p in players if p["yellow"] >= 4 or p["red"] > 0), key=lambda p: (-p["red"], -p["yellow"]))[:4]

    by_position: dict[str, dict] = {}
    for ln in ("G", "D", "M", "F"):
        lp = [p for p in players if p["line"] == ln and p["apps"] > 0]
        top_ln = sorted(
            lp,
            key=lambda p: (-(p["goals"] * 3 + p["assists"] * 2 + p["apps"] * 0.25), -p["apps"]),
        )[:4]
        by_position[ln] = {
            "active_count": len(lp),
            "goals": sum(p["goals"] for p in lp),
            "assists": sum(p["assists"] for p in lp),
            "shots": sum(p["shots"] for p in lp),
            "sot": sum(p["sot"] for p in lp),
            "yellow": sum(p["yellow"] for p in lp),
            "red": sum(p["red"] for p in lp),
            "top_players": [
                {
                    "name": p["name"],
                    "pos": p["pos"],
                    "apps": p["apps"],
                    "goals": p["goals"],
                    "assists": p["assists"],
                    "shots": p["shots"],
                }
                for p in top_ln
            ],
        }

    return {
        "top_scorers": scorers,
        "top_assists": assisters,
        "goalkeeper": gk,
        "backup_goalkeeper": backup_gk,
        "cards": cards,
        "by_position": by_position,
    }


_NEWS_RE = re.compile(r"injur|ruled out|out for|sidelined|suspen|\bban\b|banned|doubt|fitness|hamstring|knee|ankle|"
                      r"groin|calf|thigh|surgery|absence|absent|miss(?:es|ing)? (?:the|next|out)|red card|sent off", re.I)


@_basari_onbellegi(maxsize=1024)
def team_news(slug: str, team_id: str) -> list[str]:
    """Latest ESPN team headlines that mention injuries, suspensions or absences."""
    js = _get(f"{BASE}/{slug}/news", team=team_id, limit=15)
    if js is None:
        raise _GeciciHata([])
    out = []
    for a in js.get("articles", []):
        text = f"{a.get('headline', '')} {a.get('description', '')}"
        if _NEWS_RE.search(text):
            out.append(a.get("headline") or text[:120])
    return out[:4]


CORE = "https://sports.core.api.espn.com/v2/sports/soccer/leagues"
TEAM_STATS = {  # ESPN name -> (Turkish label, per game?)
    "possessionPct": ("Topla oynama", False), "totalShots": ("Şut", True), "shotsOnTarget": ("İsabetli şut", True),
    "avgExpectedGoals": ("xG (beklenen gol)", False), "avgExpectedGoalsConceded": ("xGA (beklenen yenen gol)", False),
    "avgGoals": ("Gol", False), "avgGoalsConceded": ("Yenen gol", False), "bigChanceCreated": ("Net pozisyon", True),
    "wonCorners": ("Korner", True), "cleanSheet": ("Gol yemeden biten maç", False), "shotsFaced": ("Rakip şutu", True),
    "yellowCards": ("Sarı kart", True), "redCards": ("Kırmızı kart", False), "foulsCommitted": ("Faul", True),
    "passPct": ("Pas isabeti", False), "tacklePct": ("Top kapma başarısı", False), "homeGoals": ("İç sahada gol", False),
    "awayGoals": ("Deplasmanda gol", False),
}


@_basari_onbellegi(maxsize=1024)
def team_stats(slug: str, year: int, team_id: str) -> dict[str, str]:
    """Season team statistics (possession, shots, xG/xGA, big chances, corners, clean sheets, cards...)."""
    js = _get(f"{CORE}/{slug}/seasons/{year}/types/1/teams/{team_id}/statistics")
    if js is None:
        raise _GeciciHata({})
    stats: dict[str, float] = {}
    for cat in ((js or {}).get("splits") or {}).get("categories", []):
        for st in cat.get("stats", []):
            stats[st["name"]] = st.get("value")
    games = stats.get("appearances") or 0
    out = {}
    for key, (label, per_game) in TEAM_STATS.items():
        v = stats.get(key)
        if v is None:
            continue
        if per_game and games:
            out[label] = f"{v / games:.1f} / maç"
        elif key.endswith("Pct"):  # ESPN mixes 0-1 fractions and 0-100 percentages
            out[label] = f"%{v * 100:.0f}" if v <= 1 else f"%{v:.1f}"
        else:
            out[label] = f"{v:.2f}" if isinstance(v, float) and not float(v).is_integer() else f"{int(v)}"
    return out


def _aware_datetime(raw: object) -> dt.datetime | None:
    if not isinstance(raw, str):
        return None
    try:
        value = dt.datetime.fromisoformat(raw.replace("Z", "+00:00"))
        return value if value.utcoffset() is not None else None
    except ValueError:
        return None


_HISTORY_FINAL_NAMES = (
    "STATUS_FULL_TIME", "STATUS_FINAL", "STATUS_FINAL_AET", "STATUS_FINAL_PEN",
    "STATUS_FULL_TIME_ET", "STATUS_FULL_TIME_PEN",
)


def _eligible_history(games: list, event_id: str, kickoff: dt.datetime | None) -> list[dict]:
    """Only earlier results with completion evidence can shape target-match research."""
    if kickoff is None:
        return []
    eligible = []
    for game in games:
        if not isinstance(game, dict) or str(game.get("id")) == str(event_id):
            continue
        at = _aware_datetime(game.get("gameDate"))
        if at is None or at >= kickoff:
            continue
        status = game.get("status")
        if isinstance(status, dict):
            state = status.get("type") if isinstance(status.get("type"), dict) else status
            if state.get("completed") is False or state.get("state") in ("pre", "in"):
                continue
            status_name = state.get("name")
            if status_name and status_name not in _HISTORY_FINAL_NAMES:
                continue
            explicit_final = state.get("completed") is True or status_name in _HISTORY_FINAL_NAMES
        else:
            if status and status not in _HISTORY_FINAL_NAMES:
                continue
            explicit_final = bool(status)
        # ESPN's lastFiveGames compact format omits status but does supply a completed score and result.
        score = game.get("score")
        if explicit_final or (game.get("gameResult") in ("W", "D", "L", "T")
                              and isinstance(score, str) and re.fullmatch(r"\s*[0-9]+\s*[-–:]\s*[0-9]+\s*", score)):
            eligible.append(game)
    return eligible


def _regulation_history(game: dict) -> bool:
    """Filter score-form history independently of rest and squad history."""
    from quantfoot.data.arsiv import espn_score_status

    status = game.get("status")
    if isinstance(status, dict):
        state = status.get("type") if isinstance(status.get("type"), dict) else status
        phases = [state.get(key) for key in ("name", "abbreviation") if state.get(key)]
    else:
        phases = [status] if status else []
    if any(espn_score_status(value) != "FT" for value in phases):
        return False
    score = game.get("score")
    parsed = re.fullmatch(r"\s*([0-9]+)\s*[-–:]\s*([0-9]+)\s*", score) if isinstance(score, str) else None
    outcome = game.get("gameResult")
    if not parsed or outcome not in ("W", "D", "L", "T"):
        return False
    # Compact ESPN scores omit phase. Contradictory draw/result labels can indicate a shootout.
    return (int(parsed[1]) == int(parsed[2])) == (outcome in ("D", "T"))


def research(event_id: str, *, summary: dict | None = None) -> dict | None:
    """Research record; optionally reuse the exact already-observed ESPN summary."""
    s = summary if summary is not None else _summary(event_id)
    if not s:
        return None
    header = (s.get("header") or {}).get("competitions", [{}])[0]
    kickoff = _aware_datetime(header.get("date"))
    teams = {c.get("homeAway"): c.get("team", {}) for c in header.get("competitors", [])}
    if excluded(s.get("header") or {}) or any(excluded(team or {}) for team in teams.values()):
        return None
    out: dict = {"espn_event": event_id, "league_slug": ((s.get("header") or {}).get("league") or {}).get("slug"), "teams": {}}

    table = {}
    groups = (s.get("standings") or {}).get("groups") or []
    for g in groups:
        entries = (g.get("standings") or {}).get("entries") or []
        for e in entries:
            st = {x["name"]: x.get("value") for x in e.get("stats", []) if "name" in x}
            table[str(e.get("id"))] = {"rank": st.get("rank"), "points": st.get("points"), "played": st.get("gamesPlayed"),
                                       "wins": st.get("wins"), "draws": st.get("ties"), "losses": st.get("losses"),
                                       "goal_diff": st.get("pointDifferential"), "size": len(entries)}

    leaders = {}
    for block in s.get("leaders") or []:
        tid = str(block.get("team", {}).get("id"))
        for cat in block.get("leaders", []):
            if cat.get("name") == "goalsLeaders" and cat.get("leaders"):
                a = cat["leaders"][0].get("athlete", {})
                if a.get("id") is None or not str(a["id"]).strip():
                    continue
                leaders[tid] = {"id": str(a["id"]).strip(), "name": a.get("displayName"), "value": cat["leaders"][0].get("displayValue")}

    for block in s.get("lastFiveGames") or []:
        tid = str(block.get("team", {}).get("id"))
        side = next((k for k, t in teams.items() if str(t.get("id")) == tid), None)
        if side is None:
            continue
        games = _eligible_history(block.get("events") or [], event_id, kickoff)
        regulation_games = [g for g in games if _regulation_history(g)]
        rec = {"name": block["team"].get("displayName"), "form": "".join(g["gameResult"] for g in regulation_games),
               "last5": [f"{g.get('gameResult')} {g.get('score')} {g.get('atVs')} {(g.get('opponent') or {}).get('displayName')}"
                         for g in regulation_games],
               "table": table.get(tid), "top_scorer": leaders.get(tid)}
        if games and kickoff is not None:
            last = max(_aware_datetime(g["gameDate"]) for g in games)
            rec["rest_days"] = round((kickoff - last).total_seconds() / 86400, 1)
            latest = max(games, key=lambda g: _aware_datetime(g["gameDate"]))
            # sabah kadro riski: son maç Avrupa/kupa ise rotasyon (kadro_kontrol.sabah_kadro_riski); yoksa None
            rec["last_competition"] = latest.get("leagueName") or latest.get("leagueAbbreviation") or None
        # regular starters from the previous five games (same team id)
        counts: dict[str, dict] = {}
        squads = []
        valid_historical_xis = 0
        for g in sorted(games, key=lambda x: _aware_datetime(x["gameDate"])):  # oldest first
            gs = _summary(str(g.get("id"))) if g.get("id") else None
            past_xi = _starters(gs, tid) if gs else []
            valid_historical_xis += bool(past_xi)
            for p in past_xi:
                c = counts.setdefault(p["id"], {**p, "starts": 0})
                c["starts"] += 1
            if past_xi:
                sq = _squad(gs, tid)
                if sq:
                    squads.append(sq)
        rec["likely_absent"] = likely_absentees(squads)
        rec["recent_player_form"] = summarize_recent_player_form(squads)
        rec["regulars"] = [c for c in counts.values() if c["starts"] >= REGULAR_MIN_STARTS]
        today = _starters(s, tid)
        rec["lineup_announced"] = bool(today)
        rec["lineup_evidence"] = {
            "source": "espn",
            "event_id": str(event_id),
            "current_xi_complete": bool(today),
            "eligible_history_matches": len(games),
            "valid_historical_xis": valid_historical_xis,
            "regular_min_starts": REGULAR_MIN_STARTS,
        }
        if rec["lineup_announced"]:
            ids = {p["id"] for p in today}
            rec["missing_regulars"] = [c for c in rec["regulars"] if c["id"] not in ids]
            ts = rec["top_scorer"]
            rec["top_scorer_missing"] = bool(ts and ts["id"] not in ids)
            rec["goalkeeper_changed"] = any(_pos_group(c["pos"]) == "G" for c in rec["missing_regulars"])
        season = {}
        for bt in (s.get("boxscore") or {}).get("teams", []):
            if str((bt.get("team") or {}).get("id")) == tid:
                season = {x["name"]: x.get("displayValue") for x in bt.get("statistics", [])}
        played = (rec.get("table") or {}).get("played")
        rec["season"] = {"goals_for": season.get("totalGoals"), "goals_against": season.get("goalsConceded"),
                         "goal_diff": season.get("goalDifference"), "played": played}
        if out["league_slug"]:
            rec["profile"] = team_profile(out["league_slug"], tid)
            rec["news_flags"] = team_news(out["league_slug"], tid)
            year = ((s.get("header") or {}).get("season") or {}).get("year")
            if year:
                rec["team_stats"] = team_stats(out["league_slug"], int(year), tid)
        out["teams"][side] = rec

    game_info = s.get("gameInfo") or {}
    venue = game_info.get("venue") or {}
    if venue.get("fullName"):
        out["venue_name"] = venue["fullName"]
    venue_city = (venue.get("address") or {}).get("city")
    if venue_city:
        out["venue_city"] = venue_city
    if ref := espn_head_referee(game_info.get("officials")):
        out["referee"] = ref

    series = (s.get("seasonseries") or [{}])[0] if s.get("seasonseries") else {}
    out["h2h"] = series.get("summary")
    out["news"] = [a.get("headline") for a in (s.get("news") or {}).get("articles", [])[:3]]
    return out


def motivation(rec: dict, league_slug: str | None) -> str | None:
    """Table-pressure label for domestic leagues (ESPN slugs like 'bra.1'); None for cups and league phases."""
    t = rec.get("table") or {}
    rank, size = t.get("rank"), t.get("size")
    if not rank or not size or size < 8 or not re.fullmatch(r"[a-z]{3}\.\d", league_slug or ""):
        return None
    band = max(2, round(size * 0.2))  # top / bottom fifth of the table
    # "orta sıralar" = tablo konumu, ölü maç değil. assess_motivation_risk bunu dead rubber saymamalı
    # (29 Kas denetimi: "orta sıra" token'ı "orta sıralar"ı yakalıyordu).
    zone = "zirve yarışı" if rank <= band else "küme hattı" if rank > size - band else "orta sıralar"
    return f"{int(rank)}./{size} ({zone}, {int(t.get('points') or 0)} puan)"


def staleness_flags(res: dict, price_time: dt.datetime | None) -> list[str]:
    """Reasons the global price may predate important team news (empty list = no concern)."""
    flags = []
    for side, rec in (res.get("teams") or {}).items():
        if not rec.get("lineup_announced"):
            continue
        who = "Ev" if side == "home" else "Dep"
        if rec.get("goalkeeper_changed"):
            flags.append(f"{who}: düzenli kaleci ilk 11'de yok")
        if rec.get("top_scorer_missing"):
            flags.append(f"{who}: gol kralı ({rec['top_scorer']['name']}) ilk 11'de yok")
        if len(rec.get("missing_regulars") or []) >= 3:
            flags.append(f"{who}: {len(rec['missing_regulars'])} düzenli oyuncu ilk 11'de yok")
    if flags and price_time is not None and dt.datetime.now(dt.timezone.utc) - price_time > dt.timedelta(minutes=75):
        flags.append("global fiyat ilk 11 açıklanmadan önce çekilmiş olabilir")
    return flags


# ---- Premier League availability (official Fantasy Premier League feed: free, keyless) ----------------
FPL_URL = "https://fantasy.premierleague.com/api/bootstrap-static/"
_FPL_STATUS = {"i": "sakat", "s": "cezalı", "d": "şüpheli", "u": "kadro dışı", "n": "oynayamaz"}


@_basari_onbellegi(maxsize=1)
def fpl_availability() -> dict[str, list[dict]]:
    """Team name -> unavailable/doubtful players, with a 'key' flag for regular starters (FPL starts share)."""
    js = _get(FPL_URL)
    if js is None:
        raise _GeciciHata({})
    if not js:
        return {}
    teams = {t["id"]: t["name"] for t in js.get("teams", [])}
    max_starts: dict[int, int] = {}
    for e in js.get("elements", []):
        max_starts[e["team"]] = max(max_starts.get(e["team"], 0), int(e.get("starts") or 0))
    out: dict[str, list[dict]] = {}
    for e in js.get("elements", []):
        if e.get("status") not in ("i", "s", "d", "n"):
            continue
        top = max_starts.get(e["team"]) or 1
        out.setdefault(teams[e["team"]], []).append({
            "name": e.get("web_name"), "status": _FPL_STATUS.get(e["status"], e["status"]),
            "chance": e.get("chance_of_playing_next_round"), "news": e.get("news"),
            "goals": e.get("goals_scored"), "key": int(e.get("starts") or 0) >= 0.6 * top})
    return out


def enrich_with_soccerdata(
    res: dict,
    *,
    league: str | None = None,
    season: str | int | None = None,
    sources: tuple[str, ...] = ("clubelo", "understat", "espn"),
    client=None,
) -> dict:
    """Attach optional ``probberechts/soccerdata`` context (ClubElo, Understat xG, ESPN) to a research dict."""
    from quantfoot.data.soccerdata_bridge import SoccerDataClient

    teams = res.get("teams") or {}
    home = (teams.get("home") or {}).get("name")
    away = (teams.get("away") or {}).get("name")
    league_ref = league or res.get("league_slug")
    if not home or not away or not league_ref:
        return res

    sd_client = client if client is not None else SoccerDataClient()
    ctx = sd_client.enrich_match(home, away, league_ref, season=season, sources=sources)
    enriched = dict(res)
    enriched["soccerdata"] = ctx.to_dict()
    return enriched
