"""Ücretsiz ve izinli kaynaklardan sakat/cezalı ve kadro bilgisi.

Eski Transfermarkt kaydıyla AYNI kayıt şeklini (``gk1_out``, ``top_scorer_out``, ``def_core_out``,
``att_core_out``, ``critical_absences``, ``injuries``) üretir; web araştırması ve günün maçları bu şekli okur.
Kaynaklar:

* **FPL resmî oyun API'si** (fantasy.premierleague.com/api/bootstrap-static/): yalnız Premier League; oyuncu durumu
  (sakat/şüpheli/cezalı, oynama şansı) ve sezon dakikası. Anahtarsız, ücretsiz, robots kısıtı yok.
* **API-Football** ``/injuries?date=``: günde 1 istek tüm ligleri döndürür (ücretsiz planda yalnız büyük 12 lig, bugün ±1).
  Oyuncu adı + neden verir, mevki/dakika vermez -> önem ``UNKNOWN`` (yalnız sayım). Kota: api_budget (günde ≤ 60).
* **ESPN maç özeti kadroları**: ilk 11 + mevki. Düzenli oyuncular (son maçlarda ilk 11 payı >= %60) ilk 11'de yoksa
  ``gk1_out`` / ``def_core_out`` / ``att_core_out``. ESPN'in kapsadığı liglerle sınırlıdır.

Varsayılan AÇIK (``settings.FREE_ABSENCES_ENABLED``; kapatmak: ``QF_FREE_ABSENCES=0``). 18–28 Kas ölçümü
olasılığa katınca kazanç göstermedi; bu yüzden P değişmez, sonuç veto/uyarı notu ve banko kalkanıdır
(``kadro_kontrol.kadro_karar``, ``tm_absences``). pytest altında .env anahtarı ve canlı kota kullanılmaz.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

import requests

from quantfoot.data.oddsmath import _norm_team, _team_sim
from quantfoot.paths import REPO_ROOT

CACHE = REPO_ROOT / "data" / "cache" / "free_absences"
UA = {"User-Agent": "QuantFoot/3.0 (kisisel futbol arastirmasi; dusuk hizli okuma)"}
FPL_BOOTSTRAP = "https://fantasy.premierleague.com/api/bootstrap-static/"
ESPN_SUMMARY = "https://site.api.espn.com/apis/site/v2/sports/soccer/all/summary"
ESPN_SCOREBOARD = "https://site.api.espn.com/apis/site/v2/sports/soccer/all/scoreboard"
AF_INJURIES = "https://v3.football.api-sports.io/injuries"
AF_LINEUPS = "https://v3.football.api-sports.io/fixtures/lineups"
AF_FIXTURES = "https://v3.football.api-sports.io/fixtures"
LINEUP_HORIZON_H = 8
MAX_LINEUP_FETCH = 20
REGULAR_SHARE = 0.60
MIN_PREV_MATCHES = 3
MIN_TEAM_SIM = 0.80


def enabled() -> bool:
    from quantfoot import settings

    env = os.environ.get("QF_FREE_ABSENCES")
    return env == "1" if env is not None else bool(getattr(settings, "FREE_ABSENCES_ENABLED", False))


def _in_pytest() -> bool:
    return bool(os.environ.get("PYTEST_CURRENT_TEST"))


def _live_key(key: str | None) -> str:
    """Return the API key to use for a live request.

    Tests must pass ``key=`` explicitly. The repo ``.env`` is never read under pytest,
    so today's quota cannot be burned by the test suite.
    """
    if key is not None:
        return key.strip()
    if _in_pytest():
        return ""
    key = os.environ.get("API_FOOTBALL_KEY", "").strip()
    if key:
        return key
    envf = REPO_ROOT / ".env"
    if envf.exists():
        for line in envf.read_text(encoding="utf-8").splitlines():
            if line.startswith("API_FOOTBALL_KEY="):
                return line.split("=", 1)[1].strip().strip("\"'")
    return ""


def _budget_or_none(budget):
    if budget is not None:
        return budget
    if _in_pytest():
        return None
    from quantfoot.data.api_budget import default_budget
    return default_budget()


def _empty_rec(name: str, source: str) -> dict[str, Any]:
    return {"name": name, "source": source, "injuries": [], "suspensions": [], "critical_absences": [],
            "gk1_out": False, "top_scorer_out": False, "def_core_out": 0, "att_core_out": 0, "mid_core_out": 0}


# ---------------------------------------------------------------- FPL (Premier League)
def fpl_club_records(bootstrap: dict) -> dict[str, dict[str, Any]]:
    """FPL bootstrap -> {takım adı: kayıt}. ``out`` = oynama şansı 0 (sakat/cezalı/yok), ``doubt`` = %25–75."""
    teams = {t["id"]: t for t in bootstrap.get("teams", [])}
    by_team: dict[int, list[dict]] = defaultdict(list)
    for p in bootstrap.get("elements", []):
        if p.get("status") != "u":  # kulüpten ayrılanlar (u) sayılmaz
            by_team[p["team"]].append(p)
    out: dict[str, dict[str, Any]] = {}
    for tid, players in by_team.items():
        games = max((p.get("minutes", 0) for p in players), default=0) / 90.0
        rec = _empty_rec(teams[tid]["name"], "fpl")
        rec["short_name"] = teams[tid].get("short_name")
        gk1 = max((p for p in players if p["element_type"] == 1), key=lambda p: p.get("minutes", 0), default=None)
        scorers = sorted((p for p in players if p.get("goals_scored", 0) >= 3), key=lambda p: -p["goals_scored"])[:2]
        top_ids = {p["id"] for p in scorers}
        for p in players:
            if p.get("status") == "a":
                continue
            chance = p.get("chance_of_playing_next_round")
            chance = 0 if chance is None and p.get("status") in ("i", "s", "n") else chance
            if chance is None or chance >= 100:
                continue
            share = min(1.0, p.get("minutes", 0) / (games * 90.0)) if games else 0.0
            tags = []
            if gk1 is not None and p["id"] == gk1["id"]:
                tags.append("GK1")
            if p["id"] in top_ids:
                tags.append(f"TOP_SCORER({p['goals_scored']}G)")
            if share >= 0.5:
                tags.append("CORE")
            elif share >= 0.2:
                tags.append("ROT")
            row = {"name": p.get("web_name"), "reason": (p.get("news") or "")[:80], "chance": chance,
                   "importance": "+".join(tags) or "BENCH", "min_pct": round(100 * share), "goals": p.get("goals_scored", 0),
                   "state": "out" if chance == 0 else "doubt"}
            (rec["suspensions"] if p.get("status") == "s" else rec["injuries"]).append(row)
            if row["state"] != "out":
                continue
            if tags:
                rec["critical_absences"].append(row)
            if "GK1" in tags:
                rec["gk1_out"] = True
            if any(t.startswith("TOP_SCORER") for t in tags):
                rec["top_scorer_out"] = True
            if "CORE" in tags:
                key = {2: "def_core_out", 3: "mid_core_out", 4: "att_core_out"}.get(p["element_type"])
                if key:
                    rec[key] += 1
        out[teams[tid]["name"]] = rec
    return out


# ---------------------------------------------------------------- API-Football injuries
def af_injury_records(payload: dict) -> dict[str, dict[str, Any]]:
    """``/injuries?date=`` yanıtı -> {takım adı: kayıt}. Mevki/dakika olmadığından önem UNKNOWN; yalnız sayım ve ad."""
    out: dict[str, dict[str, Any]] = {}
    for r in payload.get("response") or []:
        name = r["team"]["name"]
        rec = out.setdefault(name, _empty_rec(name, "api-football"))
        state = "doubt" if r["player"].get("type") == "Questionable" else "out"
        row = {"name": r["player"].get("name"), "reason": r["player"].get("reason"), "importance": "UNKNOWN", "state": state,
               "fixture": (r.get("fixture") or {}).get("id"), "team_id": r["team"].get("id")}
        rec["injuries"].append(row)
    return out


def fetch_af_injuries(day: str, budget=None, key: str | None = None,
                     cache_dir=None) -> dict[str, dict[str, Any]]:
    """Günün sakat listesi: günde 1 istek, kalıcı önbellek, ``api_budget`` kotası. Anahtar yoksa / kota doluysa {}."""
    cache_dir = Path(cache_dir) if cache_dir is not None else CACHE
    f = cache_dir / f"af_injuries_{day}.json"
    if f.exists():
        try:
            return af_injury_records(json.loads(f.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            pass
    key = _live_key(key)
    budget = _budget_or_none(budget)
    if not key or budget is None or not budget.spend(1, f"injuries?date={day}"):
        return {}
    r = requests.get(AF_INJURIES, params={"date": day}, headers={"x-apisports-key": key}, timeout=40)
    if r.status_code == 429:
        return {}
    r.raise_for_status()
    j = r.json()
    if not isinstance(j, dict) or j.get("errors"):
        return {}
    from quantfoot.paths import atomic_write_json
    atomic_write_json(f, j)
    return af_injury_records(j)


def af_lineup_records(payload: dict, injuries_by_team: dict[str, dict] | None = None) -> dict[str, dict[str, Any]]:
    """Parse officially published starters; this feed does not rank absent players."""
    out: dict[str, dict[str, Any]] = {}
    rows = payload.get("response") if isinstance(payload, dict) else payload
    if not isinstance(rows, list) or (isinstance(payload, dict) and payload.get("errors")):
        return out
    for team_row in rows:
        if not isinstance(team_row, dict) or not isinstance(team_row.get("team"), dict):
            continue
        team = team_row["team"].get("name")
        if not isinstance(team, str) or not team.strip():
            continue
        rec = _empty_rec(team, "api-football-kadro")
        slots = team_row.get("startXI")
        names = []
        for slot in slots if isinstance(slots, list) else []:
            player = (slot.get("player") or slot) if isinstance(slot, dict) else None
            name = player.get("name") if isinstance(player, dict) else None
            if isinstance(name, str) and name.strip():
                names.append(name.strip())
        rec["lineup_confirmed"] = (isinstance(slots, list) and len(slots) == len(names) == 11
                                   and len({name.casefold() for name in names}) == 11)
        rec["start_xi"] = names
        out[team] = rec
    return out


def fetch_af_lineups(fixture_id: int, budget=None, key: str | None = None, cache_dir=None,
                    injuries_by_team: dict | None = None) -> dict[str, dict[str, Any]]:
    """Bir maçın ilk 11'i: 1 istek, önbellek, kota. Anahtar/kota yoksa {}."""
    cache_dir = Path(cache_dir) if cache_dir is not None else CACHE
    f = cache_dir / f"af_lineups_{int(fixture_id)}.json"
    def complete(records):
        return len(records) == 2 and all(row["lineup_confirmed"] for row in records.values())

    if f.exists():
        try:
            records = af_lineup_records(json.loads(f.read_text(encoding="utf-8")), injuries_by_team)
        except (OSError, ValueError):
            records = {}
        if complete(records):
            return records
    key = _live_key(key)
    budget = _budget_or_none(budget)
    if not key or budget is None or not budget.spend(1, f"lineups?fixture={fixture_id}"):
        return {}
    r = requests.get(AF_LINEUPS, params={"fixture": int(fixture_id)}, headers={"x-apisports-key": key}, timeout=40)
    if r.status_code == 429:
        return {}
    r.raise_for_status()
    raw = r.json()
    if isinstance(raw, dict) and raw.get("errors"):
        return {}
    records = af_lineup_records(raw, injuries_by_team)
    if complete(records):
        from quantfoot.paths import atomic_write_json
        atomic_write_json(f, raw)
    return records


def fetch_af_fixtures(day: str, budget=None, key: str | None = None, cache_dir=None) -> list[dict]:
    """Günün fikstür kimlikleri (1 istek, önbellek). Testte / anahtarsız / kota doluysa []."""
    cache_dir = Path(cache_dir) if cache_dir is not None else CACHE
    f = cache_dir / f"af_fixtures_{day}.json"
    if f.exists():
        try:
            loaded = json.loads(f.read_text(encoding="utf-8"))
            if isinstance(loaded, list):
                return loaded
        except (OSError, ValueError):
            pass
    key = _live_key(key)
    budget = _budget_or_none(budget)
    if not key or budget is None or not budget.spend(1, f"fixtures?date={day}"):
        return []
    r = requests.get(AF_FIXTURES, params={"date": day}, headers={"x-apisports-key": key}, timeout=40)
    if r.status_code == 429:
        return []
    r.raise_for_status()
    j = r.json()
    if isinstance(j, dict) and j.get("errors"):
        return []
    rows = [{"id": x["fixture"]["id"], "home": x["teams"]["home"]["name"], "away": x["teams"]["away"]["name"],
             "kickoff": x["fixture"].get("date"),
             # iki ayaklı kupa bağlamı (quantfoot.data.iki_ayak): takım/lig kimliği ve tur adı
             "home_id": x["teams"]["home"].get("id"), "away_id": x["teams"]["away"].get("id"),
             "league_id": (x.get("league") or {}).get("id"), "league": (x.get("league") or {}).get("name"),
             "season": (x.get("league") or {}).get("season"), "round": (x.get("league") or {}).get("round")}
            for x in (j.get("response") or []) if (x.get("fixture") or {}).get("id")]
    from quantfoot.paths import atomic_write_json
    atomic_write_json(f, rows)
    return rows


def _hours_to_kickoff(m: dict, now=None) -> float | None:
    raw = m.get("kickoff_iso") or m.get("kickoff") or ""
    if not raw:
        return None
    try:
        ko = dt.datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
    except ValueError:
        return None
    if ko.tzinfo is None:
        ko = ko.replace(tzinfo=dt.timezone(dt.timedelta(hours=3)))
    now = now or dt.datetime.now(ko.tzinfo)
    if now.tzinfo is None:
        now = now.replace(tzinfo=ko.tzinfo)
    return (ko - now).total_seconds() / 3600.0


def fetch_candidate_lineups(candidates: list[dict], af: dict | None = None, *, budget=None, key: str | None = None,
                            cache_dir=None, now=None, horizon_h: float = LINEUP_HORIZON_H,
                            max_fetch: int = MAX_LINEUP_FETCH, fixtures: list[dict] | None = None
                            ) -> dict:
    """Fetch starters only after matching an independent provider fixture's clock and ordered teams."""
    from quantfoot.data.fixture_time import fixture_time, recorded_kickoff

    af = af or {}
    out: dict = {}
    pending: list[tuple[float, dict, int]] = []
    eligible = []
    for m in candidates:
        kickoff = recorded_kickoff(m)
        hours = _hours_to_kickoff(m, now)
        if kickoff is not None and hours is not None and 0 < hours <= horizon_h:
            eligible.append((hours, m, kickoff))
    if fixtures is None:
        budget = _budget_or_none(budget)
        fixtures = []
        for day in sorted({k.date().isoformat() for _, _, k in eligible}):
            try:
                fixtures.extend(fetch_af_fixtures(day, budget=budget, key=key, cache_dir=cache_dir))
            except (requests.RequestException, ValueError):
                continue
    index: dict[tuple, set[int]] = {}
    for f in fixtures:
        try:
            fid = int(f["id"])
            ko = fixture_time(f.get("kickoff"))
            home, away = (_norm_team(f.get(side) or "") for side in ("home", "away"))
        except (AttributeError, KeyError, TypeError, ValueError):
            continue
        if fid > 0 and ko is not None and home and away and home != away:
            index.setdefault((ko, home, away), set()).add(fid)
    for hours, m, kickoff in eligible:
        names = tuple(_norm_team(m.get(side) or "") for side in ("home", "away"))
        hits = index.get((kickoff, *names), set())
        # Injury fixture IDs and uncoupled caller IDs cannot establish fixture identity.
        if len(hits) == 1:
            pending.append((hours, m, next(iter(hits))))
    def _priority(item: tuple[float, dict, int]) -> tuple[int, float, float]:
        hours, m, _fid = item
        tier = m.get("price_tier") or ""
        tier_rank = 0 if tier == "keskin" else (1 if (tier == "global_buro" or m.get("status") == "fiyatlandı") else 2)
        best_p = max((float(s.get("fair_prob") or 0.0) for s in (m.get("selections") or []) if isinstance(s, dict)), default=0.0)
        return (tier_rank, -best_p, hours)

    pending.sort(key=_priority)
    fetched = 0
    for _hours, m, fid in pending:
        if fetched >= max_fetch:
            break
        recs = fetch_af_lineups(fid, budget=budget, key=key, cache_dir=cache_dir, injuries_by_team=af)
        if not recs:
            if budget is not None and budget.remaining() <= 0:
                break
            continue
        pair: dict = {}
        for side in ("home", "away"):
            k = _match_key(m.get(side) or "", recs)
            if k:
                pair[side] = recs[k]
        if pair:
            out[m.get("code")] = pair
        fetched += 1
    return out


def _pos_group(pos: str | None) -> str:
    p = (pos or "").strip().upper()
    if p in ("G", "GK") or p.startswith("GOAL"):
        return "GK"
    if p in ("F", "LF", "RF", "CF", "CF-L", "CF-R", "RCF", "LCF", "ST", "SS") or p.startswith(("CF", "LW", "RW")):
        return "ATT"
    if p in ("CD", "CD-L", "CD-R", "LB", "RB", "SW", "LWB", "RWB"):
        return "DEF"
    return "MID"


def parse_roster_summary(summary: dict) -> dict[str, dict]:
    """ESPN summary (ya da önbellekteki ``{'rosters': ...}``) -> {'home'|'away': {team, players:[{id,name,starter,pos}]}}."""
    if "rosters" in summary and isinstance(summary["rosters"], dict):
        return summary["rosters"]
    out = {}
    for x in summary.get("rosters") or []:
        out[x["homeAway"]] = {"team": x["team"]["displayName"], "formation": x.get("formation"),
                              "players": [{"id": p["athlete"]["id"], "name": p["athlete"]["displayName"],
                                           "starter": p.get("starter") is True,
                                           "pos": (p.get("position") or {}).get("abbreviation")}
                                          for p in x.get("roster") or []]}
    return out


def _confirmed_starters(players: list[dict]) -> set[str]:
    starters = [str(p.get("id") or "").strip() for p in players
                if isinstance(p, dict) and p.get("starter") is True]
    return set(starters) if len(starters) == len(set(starters)) == 11 and all(starters) else set()


def regulars(prev_rosters: list[dict]) -> dict[str, dict]:
    """Takımın önceki maç kadrolarından düzenli ilk 11 oyuncuları: {id: {name, pos, share}} (pay >= REGULAR_SHARE)."""
    prev_rosters = [r for r in prev_rosters if _confirmed_starters(r.get("players") or [])]
    if len(prev_rosters) < MIN_PREV_MATCHES:
        return {}
    starts: dict[str, int] = defaultdict(int)
    info: dict[str, dict] = {}
    for r in prev_rosters:
        starters = _confirmed_starters(r["players"])
        for p in r["players"]:
            if not isinstance(p, dict) or p.get("starter") is not True:
                continue
            pid = str(p.get("id") or "").strip()
            if pid in starters:
                info[pid] = p
                starts[pid] += 1
    n = len(prev_rosters)
    return {i: {"name": info[i]["name"], "pos": info[i].get("pos"), "share": c / n} for i, c in starts.items() if c / n >= REGULAR_SHARE}


def lineup_record(name: str, xi: list[dict], reg: dict[str, dict]) -> dict[str, Any]:
    """İlk 11 (açıklanmış kadro) ile düzenli oyuncular karşılaştırılır: eksik düzenliler -> kalkan bayrakları."""
    rec = _empty_rec(name, "espn-kadro")
    on = _confirmed_starters(xi)
    rec["lineup_confirmed"] = bool(on)
    if not on:
        return rec
    for pid, r in reg.items():
        if str(pid).strip() in on:
            continue
        g = _pos_group(r.get("pos"))
        row = {"name": r["name"], "importance": ("GK1" if g == "GK" else "CORE"), "reason": "ilk 11'de yok (düzenli oyuncu)",
               "min_pct": round(100 * r["share"]), "state": "out", "pos": g}
        rec["injuries"].append(row)
        rec["critical_absences"].append(row)
        if g == "GK":
            rec["gk1_out"] = True
        elif g == "DEF":
            rec["def_core_out"] += 1
        elif g == "ATT":
            rec["att_core_out"] += 1
        else:
            rec["mid_core_out"] += 1
    return rec


def _match_key(name: str, names: dict[str, Any]) -> str | None:
    if name in names:
        return name
    k = _norm_team(name)
    best, sc = None, 0.0
    for n in names:
        s = 1.0 if _norm_team(n) == k else _team_sim(name, n)
        if s > sc:
            best, sc = n, s
    return best if sc >= MIN_TEAM_SIM else None


def merge_records(*sources: dict[str, dict]) -> dict[str, Any] | None:
    """Aynı takımın kayıtlarını birleştirir (bayraklar OR, sayaçlar max, listeler birleşir)."""
    recs = [s for s in sources if s]
    if not recs:
        return None
    out = _empty_rec(recs[0]["name"], "+".join(sorted({r["source"] for r in recs})))
    seen = set()
    confirmed_lists: dict[frozenset[str], list[str]] = {}
    conflict = any(r.get("lineup_conflict") for r in recs)
    for r in recs:
        names = r.get("start_xi")
        if r.get("lineup_confirmed") and isinstance(names, list) and len(names) == 11:
            key = frozenset(n.strip().casefold() for n in names if isinstance(n, str) and n.strip())
            if len(key) == 11:
                confirmed_lists[key] = names
        out["gk1_out"] |= bool(r.get("gk1_out"))
        out["top_scorer_out"] |= bool(r.get("top_scorer_out"))
        for k in ("def_core_out", "att_core_out", "mid_core_out"):
            out[k] = max(out[k], int(r.get(k) or 0))
        for k in ("injuries", "suspensions", "critical_absences"):
            for x in r.get(k) or []:
                if (k, x.get("name")) not in seen:
                    seen.add((k, x.get("name")))
                    out[k].append(x)
        out["lineup_confirmed"] = out.get("lineup_confirmed", False) or bool(r.get("lineup_confirmed"))
    if conflict or len(confirmed_lists) > 1:
        out["lineup_conflict"] = True
    elif confirmed_lists:
        out["start_xi"] = next(iter(confirmed_lists.values()))
    return out


def fpl_fixture(fixture: dict) -> bool:
    labels = [str(fixture.get(key) or "").strip().casefold() for key in ("nesine_lig", "league", "lig")]
    label = next((item for item in labels if item), "")
    return label in {"e0", "eng.1", "i̇ngiltere premier lig", "ingiltere premier lig", "english premier league"}


def match_af_fixture(match: dict, provider_fixtures: list[dict]) -> dict | None:
    from quantfoot.data.fixture_time import fixture_time, recorded_kickoff

    kickoff = recorded_kickoff(match)
    ordered = tuple(_norm_team(str(match.get(s) or "")) for s in ("home", "away"))
    if kickoff is None or not all(ordered) or ordered[0] == ordered[1]:
        return None
    candidates = [
        f for f in provider_fixtures
        if f.get("id") and fixture_time(f.get("kickoff")) == kickoff
        and tuple(_norm_team(str(f.get(s) or "")) for s in ("home", "away")) == ordered
    ]
    fingerprints = {
        tuple(str(f.get(k) or "") for k in ("id", "home_id", "away_id", "league_id")) for f in candidates
    }
    return candidates[0] if len(fingerprints) == 1 else None


def fixture_injuries(af: dict, provider: dict | None, side: str) -> dict | None:
    if not provider or not (team := provider.get(side + "_id")) or not (fid := provider.get("id")):
        return None
    rows = [
        row for rec in af.values() for row in rec.get("injuries") or []
        if str(row.get("fixture")) == str(fid) and str(row.get("team_id")) == str(team)
    ]
    if not rows:
        return None
    result = _empty_rec(provider[side], "api-football")
    result["injuries"] = rows
    return result


def fetch_free_absences(matches: list[dict], *, fpl: dict | None = None, af: dict | None = None,
                        lineups: dict[Any, dict] | None = None,
                        af_fixtures: list[dict] | None = None) -> dict[Any, dict[str, Any]]:
    """``fetch_matchday_absences`` ile aynı çıktı: {kod: {'home': kayıt|None, 'away': kayıt|None, 'alerts': []}}.

    ``fpl`` / ``af`` / ``lineups`` verilmezse ağdan okunmaz (saf birleştirme; ağ katmanı çağıranın işi). ``lineups``:
    {kod: {'home': kayıt, 'away': kayıt}} (``lineup_record`` çıktısı)."""
    fpl, af, lineups = fpl or {}, af or {}, lineups or {}
    out: dict[Any, dict[str, Any]] = {}
    for i, m in enumerate(matches):
        key = m.get("code", i)
        pair: dict[str, Any] = {"home": None, "away": None, "alerts": []}
        provider = match_af_fixture(m, af_fixtures or []) if af else None
        for side, label in (("home", "Ev"), ("away", "Dep")):
            team = m.get(side) or ""
            parts = []
            if fpl and fpl_fixture(m) and (k := _match_key(team, fpl)):
                parts.append(fpl[k])
            if injuries := fixture_injuries(af, provider, side):
                parts.append(injuries)
            if lineups.get(key, {}).get(side):
                parts.append(lineups[key][side])
            rec = merge_records(*parts)
            pair[side] = rec
            if rec:
                if rec["gk1_out"]:
                    pair["alerts"].append(f"{label}: 1. kaleci eksik")
                if rec["top_scorer_out"]:
                    pair["alerts"].append(f"{label}: golcü eksik")
                if rec["def_core_out"] >= 2:
                    pair["alerts"].append(f"{label}: {rec['def_core_out']} kilit savunma eksiği")
                if rec["att_core_out"] >= 2 and not rec["top_scorer_out"]:
                    pair["alerts"].append(f"{label}: {rec['att_core_out']} kilit hücum eksiği")
        if pair["home"] or pair["away"]:
            out[key] = pair
    return out


def fetch_fpl(timeout: int = 30) -> dict[str, dict[str, Any]]:
    """Canlı FPL bootstrap (saatlik önbellek) -> kulüp kayıtları."""
    f = CACHE / "fpl_bootstrap.json"
    if not (f.exists() and (dt.datetime.now(dt.timezone.utc).timestamp() - f.stat().st_mtime) < 3600):
        r = requests.get(FPL_BOOTSTRAP, headers=UA, timeout=timeout)
        r.raise_for_status()
        from quantfoot.paths import atomic_write_text
        atomic_write_text(f, r.text)
    return fpl_club_records(json.loads(f.read_text(encoding="utf-8")))


def slug_team(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", _norm_team(name))
