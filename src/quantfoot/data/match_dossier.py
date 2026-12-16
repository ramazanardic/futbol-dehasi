"""Tam maç dosyası (dossier): bir maçın oran dışındaki bütün bilgisini güvenilir kaynaklardan toplar.

Kaynaklar (hepsi önbellekli, biri çökerse diğerleri devam eder):

* **API-Football** (lisanslı anahtar, ücretsiz plan 100 istek/gün): günün fikstürü (hakem, stat, şehir),
  sakat/cezalı listesi, tahmin uç noktası (son 5 maç, karşılaşma geçmişi, karşılaştırma), oranlar
  (Pinnacle + 9 büro → keskin–yumuşak farkı ve oran hareketi), açıklanınca ilk 11'ler.
  **Dinlenme günü ve fikstür yoğunluğu** tarih bazlı fikstürlerden hesaplanır: bu uç nokta *bütün*
  turnuvaları (kupa, Avrupa) kapsadığı için eski deneydeki "kupa maçları eksik" sorununu giderir.
  Geçmiş günler kalıcı önbelleğe alınır; günlük kota koruması vardır.
* **Open-Meteo** (anahtarsız, açık lisans): stat şehrinin koordinatı (geocoding) ve başlama saatindeki
  yağış / rüzgâr / kar.
* **football-data.co.uk** (anahtarsız CSV): İngiltere/İskoçya liglerinde hakem kart / faul eğilimi.

Bu modül olasılık DEĞİŞTİRMEZ. Çıktı, analistin ve kupon denetçisinin okuyacağı yapılandırılmış bir
kayıttır + risk bayrakları. Olasılığa etki eden her özellik önce ileri-yürüyen testten geçmelidir
(bkz. docs/research/gap_analysis_2026_11_21.md).
"""

from __future__ import annotations

from quantfoot.data.fixture_scope import excluded
import csv
import datetime as dt
import difflib
import hashlib
import io
import json
import math
import os
from pathlib import Path
import re
import threading
import time
import unicodedata
from typing import Any, Callable

import requests

from quantfoot.data.api_budget import ApiBudget, cap
from quantfoot.data.weather import evaluate_hourly_weather
from quantfoot.evaluation.forecast_timing import aware_timestamp
from quantfoot.markets.selection_policy import valid_market_odds
from quantfoot.paths import REPO_ROOT, atomic_write_json
from quantfoot.data.disabled_sources import is_fotmob

AF_BASE = "https://v3.football.api-sports.io"
GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
FD_SEASON_URL = "https://www.football-data.co.uk/mmz4281/{season}/{div}.csv"
SHARP_BOOKS = ("Pinnacle", "Betfair")
DEFAULT_CACHE = Path(os.environ.get("QUANTFOOT_DOSSIER_CACHE", REPO_ROOT / "data" / "cache" / "dossier"))
UTC = dt.timezone.utc

# API-Football lig kimliği → football-data bölümü (hakem sütunu olan ligler)
FD_REFEREE_DIVS = {39: "E0", 40: "E1", 41: "E2", 42: "E3", 179: "SC0"}


class QuotaExceeded(RuntimeError):
    pass


_SHORT_EXPANSIONS = {
    "az": "az alkmaar",
    "alkmaar": "az alkmaar",
    "psv": "psv eindhoven",
    "nec": "nec nijmegen",
    "avs": "avs futebol",
}
_GENERIC_CLUB_TOKENS = frozenset({
    "united", "city", "town", "rovers", "wanderers", "county", "athletic",
    "atletico", "sporting", "real", "inter", "racing", "nacional",
    "independiente", "union", "olympique", "borussia", "eintracht",
    "dynamo", "dinamo", "lokomotiv", "spartak", "rapid",
})


def _norm(name: str) -> str:
    s = unicodedata.normalize("NFKD", str(name or "").replace("ı", "i")).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b([sfa])\s*\.\s*([kcf])\s*\.", r"\1\2", s)
    s = re.sub(r"\((?:w|k)\)|\b(?:women'?s?|woman|ladies|frauen|damen|vrouwen|kadinlar?)\b", " women ", s)
    s = re.sub(r"\bu[\s-]*(\d{2})\b", r"u\1", s)
    s = re.sub(r"\b(?:jong|primavera|reserves?)\b|\s+(?:ii|b)\s*$", " reserve ", s)
    s = re.sub(r"\b(fc|cf|sc|ac|afc|sk|fk|cd|ud|sv|bk|if|sad|eh|club|de|calcio)\b", " ", s)
    tokens = [_ALIASES.get(t, t) for t in re.sub(r"[^a-z0-9]+", " ", s).split()]
    # Squad tags go last, once: "Jong PSV Eindhoven" and "PSV Eindhoven II" are the same name.
    tags = list(dict.fromkeys(t for t in tokens if t in ("reserve", "women", "youth") or re.fullmatch(r"u\d{2}", t)))
    base = " ".join(t for t in tokens if t not in tags)
    base = _SHORT_EXPANSIONS.get(base, base)
    return " ".join([base, *tags]).strip()


_ALIASES = {"man": "manchester", "utd": "united", "wolves": "wolverhampton", "spurs": "tottenham",
            "psg": "paris saint germain", "gs": "galatasaray", "fb": "fenerbahce", "bjk": "besiktas"}
_SQUAD = re.compile(r"\b(?:u\d{2}|women|reserve|youth|sub ?\d+)\b")


def team_match_score(query: str, candidate: str) -> float:
    """Use whole tokens and reject explicit youth/reserve/women or rival identity differences."""
    return name_similarity(query, candidate)


def name_similarity(a: str, b: str) -> float:
    from quantfoot.data.protected_team_names import protected_team_score

    protected = protected_team_score(a, b)
    if protected is not None:
        return protected
    na, nb = _norm(a), _norm(b)
    if not na or not nb or set(_SQUAD.findall(na)) != set(_SQUAD.findall(nb)):
        return 0.0
    ta, tb = set(na.split()), set(nb.split())
    if "madrid" in ta & tb and (("real" in ta and "atletico" in tb) or ("atletico" in ta and "real" in tb)):
        return 0.0
    if "manchester" in ta & tb and (("city" in ta and "united" in tb) or ("united" in ta and "city" in tb)):
        return 0.0
    if "eindhoven" in ta & tb and (("psv" in ta) != ("psv" in tb)):
        return 0.0
    if na == nb:
        return 1.0
    if min(len(na), len(nb)) < 4:
        return 0.0
    if ta < tb or tb < ta:
        smaller = ta if len(ta) < len(tb) else tb
        if not (smaller - _GENERIC_CLUB_TOKENS):
            return 0.0
        return .88  # a whole-token short name is evidence, not an exact identity
    full_ratio = difflib.SequenceMatcher(None, na, nb).ratio()
    common_gen = (ta & tb) & _GENERIC_CLUB_TOKENS
    if common_gen and (ta - common_gen) and (tb - common_gen):
        da = " ".join(t for t in na.split() if t not in common_gen)
        db = " ".join(t for t in nb.split() if t not in common_gen)
        return min(full_ratio, difflib.SequenceMatcher(None, da, db).ratio())
    return full_ratio


def select_named_fixture(matches: list[dict], home: str, away: str, min_score: float = .72,
                         *, kickoff=None) -> dict | None:
    """Pick a unique ordered home/away match; require provider time when a kickoff is supplied."""
    expected = aware_timestamp(kickoff)
    if kickoff is not None and expected is None:
        return None
    best_by_id = {}
    claimed = {}
    conflicts = set()
    for m in matches:
        if not isinstance(m, dict) or not m.get("id") or excluded(m):
            continue
        when = aware_timestamp(m.get("utc") or m.get("kickoff"))
        gap = abs((when - expected).total_seconds()) if expected and when else None
        if expected and (gap is None or gap > 45 * 60):
            continue
        ident = str(m["id"])
        if m.get("home") and m.get("away"):
            previous = claimed.setdefault(ident, (m["home"], m["away"], when))
            if when != previous[2] or min(team_match_score(previous[0], m["home"]),
                                          team_match_score(previous[1], m["away"])) < .82:
                conflicts.add(ident)
        score = min(team_match_score(home, m.get("home")), team_match_score(away, m.get("away")))
        if score < min_score:
            continue
        rank = (score, -(gap or 0))
        if ident in best_by_id and best_by_id[ident][2] != when:
            conflicts.add(ident)
        if ident not in best_by_id or rank > best_by_id[ident][0]:
            best_by_id[ident] = (rank, m, when)
    ranked = sorted((val for k, val in best_by_id.items() if k not in conflicts), key=lambda v: v[0], reverse=True)
    if not ranked:
        return None
    best, rec, _ = ranked[0]
    if len(ranked) > 1:
        runner = ranked[1][0]
        if best[0] - runner[0] < .04 and (expected is None or best[1] - runner[1] < 15 * 60):
            return None
    return rec


class CachedHttp:
    """Dosya önbellekli JSON/CSV GET. ``fetch`` testlerde değiştirilebilir."""

    def __init__(self, cache_dir: Path = DEFAULT_CACHE,
                 fetch: Callable[[str, dict, dict], tuple[int, Any]] | None = None) -> None:
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self._local = threading.local()
        self._fetch = fetch or self._requests_fetch
        self.errors: list[str] = []

    def _session(self) -> requests.Session:
        sess = getattr(self._local, "session", None)
        if sess is None:
            sess = requests.Session()
            self._local.session = sess
        return sess

    def _requests_fetch(self, url: str, params: dict, headers: dict) -> tuple[int, Any]:
        r = self._session().get(url, params=params, headers=headers, timeout=15)
        ctype = r.headers.get("content-type", "")
        return r.status_code, (r.json() if "json" in ctype else r.text)

    def _path(self, url: str, params: dict) -> Path:
        key = hashlib.sha1((url + json.dumps(params, sort_keys=True)).encode()).hexdigest()[:20]
        return self.cache_dir / f"{key}.json"

    def get(self, url: str, params: dict | None = None, headers: dict | None = None,
            ttl_s: float | None = 3600, before_fetch: Callable[[], None] | None = None) -> Any:
        if is_fotmob(url):
            return None
        params = params or {}
        p = self._path(url, params)
        if p.exists():
            try:
                rec = json.loads(p.read_text(encoding="utf-8"))
                if ttl_s is None or time.time() - rec["t"] < ttl_s:
                    return rec["body"]
            except (OSError, ValueError, KeyError, TypeError):
                pass
        if before_fetch:
            before_fetch()
        try:
            status, body = self._fetch(url, params, headers or {})
        except (requests.RequestException, ValueError) as exc:
            self.errors.append(f"{url}: {exc.__class__.__name__}")
            return None
        if status != 200:
            self.errors.append(f"{url}: HTTP {status}")
            return None
        if not (isinstance(body, dict) and body.get("errors")):  # plan/kota hataları önbelleğe alınmaz
            try:
                atomic_write_json(p, {"t": time.time(), "url": url, "params": params, "body": body})
            except OSError:
                pass
        return body

    def peek(self, url: str, params: dict | None = None, *, before: dt.datetime | None = None) -> Any:
        """Yalnız önbellekten oku, istenirse kayıt zamanını katı biçimde doğrula."""
        if is_fotmob(url):
            return None
        try:
            rec = json.loads(self._path(url, params or {}).read_text(encoding="utf-8"))
            if before is not None:
                ts = rec["t"]
                if type(ts) not in (int, float) or not math.isfinite(ts) or not 0 < ts < before.timestamp():
                    return None
            return rec["body"]
        except (OSError, ValueError, KeyError, TypeError):
            return None


class ApiFootball:
    """API-Football v3: önbellek ve ortak, kilitli günlük kota."""

    def __init__(self, http: CachedHttp, key: str | None = None, daily_limit: int | None = None,
                 *, budget: ApiBudget | None = None) -> None:
        self.http = http
        self.key = key if key is not None else os.environ.get("API_FOOTBALL_KEY", "")
        limit = cap() if daily_limit is None else min(cap(), daily_limit)
        self.budget = budget if budget is not None else ApiBudget(limit=limit)
        self.free_window_days = int(os.environ.get("API_FOOTBALL_DATE_WINDOW", "1"))

    def _spend(self, endpoint: str) -> None:
        if not self.budget.spend(1, f"dossier {endpoint}"):
            raise QuotaExceeded(f"API-Football ortak kota ({self.budget.limit}) dolu veya okunamıyor")

    def used_today(self) -> int | None:
        return self.budget.used()

    def cached(self, endpoint: str, params: dict, *, before: dt.datetime) -> list:
        body = self.http.peek(f"{AF_BASE}/{endpoint}", params, before=before)
        return (body.get("response") or []) if isinstance(body, dict) and not body.get("errors") else []

    def get(self, endpoint: str, params: dict, ttl_s: float | None) -> list:
        if not self.key:
            raise QuotaExceeded("API_FOOTBALL_KEY yok")
        body = self.http.get(f"{AF_BASE}/{endpoint}", params, {"x-apisports-key": self.key}, ttl_s, lambda: self._spend(endpoint))
        if not isinstance(body, dict):
            return []
        if body.get("errors"):
            self.http.errors.append(f"API-Football {endpoint}: {body['errors']}")
            return []
        return body.get("response") or []

    def fixtures_on(self, day: dt.date, today: dt.date | None = None, *, cache_only: bool = False) -> list:
        """Tarih bazlı fikstür. Ücretsiz plan yalnız dün/bugün/yarın'ı verir: o pencerenin dışındaki günler
        yalnız önbellekten okunur (her gün çalıştırıldıkça geçmiş birikir), istek harcanmaz."""
        today = today or dt.datetime.now(UTC).date()
        if cache_only or abs((day - today).days) > self.free_window_days:
            body = self.http.peek(f"{AF_BASE}/fixtures", {"date": day.isoformat()})
            return (body or {}).get("response") or [] if isinstance(body, dict) else []
        ttl = None if day < today - dt.timedelta(days=1) else (1800 if day <= today else 6 * 3600)
        return self.get("fixtures", {"date": day.isoformat()}, ttl)


# ---------------------------------------------------------------- saf hesaplar (test edilebilir)

def find_fixture(fixtures: list, home: str, away: str, min_sim: float = 0.72, *, kickoff=None) -> dict | None:
    rows = []
    for f in fixtures:
        try:
            if excluded(f) or any(excluded(f["teams"][k]) for k in ("home", "away")):
                continue
            when = aware_timestamp(f["fixture"]["date"])
            if when is not None:
                rows.append({"id": f["fixture"]["id"], "utc": when,
                             "home": f["teams"]["home"]["name"], "away": f["teams"]["away"]["name"], "source": f})
        except (KeyError, TypeError):
            continue
    hit = select_named_fixture(rows, home, away, min_sim, kickoff=kickoff)
    return hit["source"] if hit else None


def team_schedule(fixtures_by_day: dict[dt.date, list], team_id: int) -> list[tuple[dt.datetime, str, int]]:
    """Takımın bütün turnuvalardaki maçları: (başlama UTC, turnuva, fixture id), sıralı."""
    out = {}
    for fixtures in fixtures_by_day.values():
        for f in fixtures:
            if team_id in (f["teams"]["home"]["id"], f["teams"]["away"]["id"]):
                ko = dt.datetime.fromisoformat(f["fixture"]["date"].replace("Z", "+00:00")).astimezone(UTC)
                out[f["fixture"]["id"]] = (ko, f["league"]["name"], f["fixture"]["id"])
    return sorted(out.values())


def rest_and_congestion(schedule: list[tuple[dt.datetime, str, int]], kickoff: dt.datetime,
                        fixture_id: int | None = None, window_days: int = 14) -> dict[str, Any]:
    """Dinlenme günü (son maçtan), son ``window_days`` gündeki maç sayısı ve sonraki maça kalan gün."""
    schedule = sorted(schedule)
    prev = [s for s in schedule if s[0] < kickoff - dt.timedelta(hours=3) and s[2] != fixture_id]
    nxt = [s for s in schedule if s[0] > kickoff + dt.timedelta(hours=3) and s[2] != fixture_id]
    rec: dict[str, Any] = {
        "rest_days": round((kickoff - prev[-1][0]).total_seconds() / 86400, 1) if prev else None,
        "last_competition": prev[-1][1] if prev else None,
        "matches_last_window": sum(1 for s in prev if s[0] >= kickoff - dt.timedelta(days=window_days)),
        "window_days": window_days,
        "days_to_next": round((nxt[0][0] - kickoff).total_seconds() / 86400, 1) if nxt else None,
        "next_competition": nxt[0][1] if nxt else None,
    }
    return rec


def _devig(odds: list[float]) -> list[float] | None:
    if not valid_market_odds(odds):
        return None
    inv = [1.0 / o for o in odds]
    s = sum(inv)
    return [x / s for x in inv]


def summarize_odds(response: list) -> dict[str, Any]:
    """API-Football /odds → 1X2 ve 2.5 Alt/Üst: keskin (Pinnacle/Betfair) marjsız olasılık, en iyi yumuşak oran,
    yumuşak büroların keskine göre EV'si, büro marjları."""
    if not response:
        return {}
    books = response[0].get("bookmakers") or []
    rows: dict[str, dict[str, list[float]]] = {}
    for b in books:
        for bet in b.get("bets") or []:
            vals = {}
            for v in bet.get("values") or []:
                try:
                    price = float(v["odd"])
                except (ValueError, TypeError, KeyError, OverflowError):
                    continue
                if math.isfinite(price) and price > 1:
                    vals[str(v.get("value"))] = price
            if bet.get("name") == "Match Winner" and {"Home", "Draw", "Away"} <= vals.keys():
                rows.setdefault("1X2", {})[b["name"]] = [vals["Home"], vals["Draw"], vals["Away"]]
            if bet.get("name") == "Goals Over/Under" and {"Over 2.5", "Under 2.5"} <= vals.keys():
                rows.setdefault("2.5", {})[b["name"]] = [vals["Over 2.5"], vals["Under 2.5"]]
    out: dict[str, Any] = {"update": response[0].get("update"), "books": len(books)}
    labels = {"1X2": ("1", "X", "2"), "2.5": ("Üst", "Alt")}
    for mkt, by_book in rows.items():
        sharp_name, fair = next(((book, probs) for book in SHARP_BOOKS
                                 if book in by_book and (probs := _devig(by_book[book])) is not None),
                                (None, None))
        soft = {k: v for k, v in by_book.items() if k not in SHARP_BOOKS}
        best = [max((v[i] for v in soft.values()), default=None) for i in range(len(labels[mkt]))]
        margins = {k: round(sum(1 / o for o in v) - 1, 4) for k, v in by_book.items()}
        m: dict[str, Any] = {"sharp_book": sharp_name, "margins": margins, "best_soft": best}
        if fair:
            m["fair"] = [round(p, 4) for p in fair]
            m["best_soft_ev"] = [round(p * o - 1, 4) if o else None for p, o in zip(fair, best)]
        out[mkt] = m
    return out


def odds_movement(snapshots: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Kaydedilmiş keskin 1X2 anlık görüntülerinden açılış→son hareket (olasılık puanı)."""
    quotes: dict[dt.datetime, dict[str, set[tuple[float, ...]]]] = {}
    for snap in snapshots:
        if not isinstance(snap, dict) or (when := aware_timestamp(snap.get("update"))) is None:
            continue
        market = snap.get("1X2") or {}
        if not isinstance(market, dict):
            continue
        book, fair = market.get("sharp_book"), market.get("fair")
        if (book not in SHARP_BOOKS or not isinstance(fair, (list, tuple)) or len(fair) != 3
                or not all(type(p) in (int, float) and math.isfinite(p) and 0 < p < 1 for p in fair)
                or abs(sum(fair) - 1.0) > .001):
            continue
        quotes.setdefault(when, {}).setdefault(book, set()).add(tuple(fair))
    if not quotes:
        return None
    series = quotes[max(quotes)]
    if len(series) != 1:
        return None
    book, latest = next(iter(series.items()))
    if len(latest) != 1:
        return None
    comparable = [(when, next(iter(by_book[book]))) for when, by_book in sorted(quotes.items())
                  if book in by_book and len(by_book[book]) == 1]
    if len(comparable) < 2:
        return None
    (first_at, a), (last_at, b) = comparable[0], comparable[-1]
    delta = [round(y - x, 4) for x, y in zip(a, b)]
    big = max(range(3), key=lambda i: abs(delta[i]))
    flag = None
    if abs(delta[big]) >= 0.03:
        flag = f"Keskin oran hareketi: {'1X2'[big]} {delta[big]:+.1%} (bilgili para / kadro haberi olabilir)"
    return {"from": first_at.isoformat(), "to": last_at.isoformat(), "sharp_book": book, "delta_fair": delta, "flag": flag}


def summarize_injuries(response: list, home_id: int, away_id: int) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {"home": [], "away": []}
    for r in response:
        side = "home" if r["team"]["id"] == home_id else "away" if r["team"]["id"] == away_id else None
        if side:
            out[side].append({"player": r["player"]["name"], "type": r["player"].get("type"),
                              "reason": r["player"].get("reason")})
    return out


def summarize_prediction(response: list) -> dict[str, Any]:
    if not response:
        return {}
    p = response[0]
    teams = p.get("teams") or {}

    def side(s: str) -> dict[str, Any]:
        t = teams.get(s) or {}
        l5 = t.get("last_5") or {}
        lg = t.get("league") or {}
        return {"last5_form": l5.get("form"), "last5_att": l5.get("att"), "last5_def": l5.get("def"),
                "last5_goals_for": ((l5.get("goals") or {}).get("for") or {}).get("average"),
                "last5_goals_against": ((l5.get("goals") or {}).get("against") or {}).get("average"),
                "league_form": lg.get("form")}

    h2h = []
    for f in (p.get("h2h") or [])[-6:]:
        h2h.append(f"{f['fixture']['date'][:10]} {f['teams']['home']['name']} {f['goals']['home']}-"
                   f"{f['goals']['away']} {f['teams']['away']['name']}")
    return {"home": side("home"), "away": side("away"), "comparison": p.get("comparison"),
            "api_advice": (p.get("predictions") or {}).get("advice"), "h2h": h2h}


def _record_day(raw: object) -> dt.date | None:
    if not isinstance(raw, str):
        return None
    for fmt in (None, "%d/%m/%Y", "%d/%m/%y"):
        try:
            return dt.date.fromisoformat(raw) if fmt is None else dt.datetime.strptime(raw, fmt).date()
        except ValueError:
            continue
    return None


def local_xg_form(rows: list[dict], team: str, before_day: dt.date) -> dict[str, Any] | None:
    eligible = []
    for row in rows:
        day = _record_day(row.get("date"))
        if day is None or day >= before_day or team_match_score(team, row.get("team") or "") < .9:
            continue
        try:
            xg, goals = float(row["xg"]), float(row["goals"])
        except (KeyError, ValueError, TypeError):
            continue
        if all(math.isfinite(x) and x >= 0 for x in (xg, goals)):
            eligible.append((day, row.get("fixture_id") or "", xg, goals))
    recent = []
    seen = set()
    for day, fid, xg, goals in sorted(eligible, key=lambda r: r[0], reverse=True):
        if fid and fid in seen:
            continue
        seen.add(fid)
        recent.append((xg, goals))
        if len(recent) == 6:
            break
    n = len(recent)
    if n:
        return {"n": n, "xg": round(sum(r[0] for r in recent) / n, 2),
                "goals": round(sum(r[1] for r in recent) / n, 2)}
    return None


def referee_profile(rows: list[dict[str, str]], referee: str, *, before_day: dt.date | None = None) -> dict[str, Any] | None:
    """football-data sezon CSV satırlarından hakemin maç başı kart/faul ortalaması vs lig ortalaması."""
    if before_day is not None:
        rows = [r for r in rows if (day := _record_day(r.get("Date"))) is not None and day < before_day]

    def stats(rs: list[dict[str, str]]) -> dict[str, float] | None:
        vals = []
        for r in rs:
            try:
                values = [float(r[k]) for k in ("HY", "AY", "HR", "AR", "HF", "AF", "FTHG", "FTAG")]
                if all(math.isfinite(v) and v >= 0 for v in values):
                    vals.append(tuple(values[i] + values[i + 1] for i in range(0, 8, 2)))
            except (KeyError, TypeError, ValueError):
                continue
        if not vals:
            return None
        n = len(vals)
        return {"n": n, "yellow": sum(v[0] for v in vals) / n, "red": sum(v[1] for v in vals) / n,
                "fouls": sum(v[2] for v in vals) / n, "goals": sum(v[3] for v in vals) / n}

    def name_tokens(value: str) -> tuple[str, ...]:
        value = unicodedata.normalize("NFKD", str(value or "").casefold())
        return tuple(re.findall(r"[a-z]+", value.encode("ascii", "ignore").decode()))

    target = name_tokens(referee)
    if len(target) < 2:
        return None
    candidates = [(name_tokens(r.get("Referee", "")), r) for r in rows]
    short = (target[0][0], *target[1:])
    group = [(name, r) for name, r in candidates
             if len(name) >= 2 and (name[0][0], *name[1:]) == short]
    full_names = {name for name, _ in group if len(name[0]) > 1}
    if target == short and len(full_names) > 1:
        return None
    if target == short or full_names <= {target}:
        mine = [r for _, r in group]
    else:
        # Do not attach ambiguous initials or another person's full name.
        mine = [r for name, r in group if name == target]
    s, lg = stats(mine), stats(rows)
    if not s or not lg:
        return None
    flag = None
    if s["n"] >= 5 and s["yellow"] >= lg["yellow"] * 1.2:
        flag = f"Kartçı hakem: maç başı {s['yellow']:.1f} sarı (lig {lg['yellow']:.1f})"
    elif s["n"] >= 5 and s["yellow"] <= lg["yellow"] * 0.8:
        flag = f"Az kart gösteren hakem: {s['yellow']:.1f} sarı (lig {lg['yellow']:.1f})"
    return {"referee": referee, "matches": s["n"], "yellow": round(s["yellow"], 2), "red": round(s["red"], 3),
            "fouls": round(s["fouls"], 1), "goals": round(s["goals"], 2), "league_yellow": round(lg["yellow"], 2),
            "league_goals": round(lg["goals"], 2), "flag": flag}


def schedule_flags(side_label: str, rc: dict[str, Any]) -> list[str]:
    flags = []
    if rc.get("rest_days") is not None and rc["rest_days"] < 3.5:
        flags.append(f"{side_label}: yalnız {rc['rest_days']:.1f} gün dinlenme ({rc.get('last_competition')})")
    if rc.get("matches_last_window", 0) >= 4:
        flags.append(f"{side_label}: son {rc['window_days']} günde {rc['matches_last_window']} maç (yoğun fikstür)")
    if rc.get("days_to_next") is not None and rc["days_to_next"] < 3.5:
        flags.append(f"{side_label}: {rc['days_to_next']:.1f} gün sonra {rc.get('next_competition')} maçı (rotasyon riski)")
    return flags


def espn_context(day: dt.date, home: str, away: str, *, kickoff=None) -> dict[str, Any] | None:
    """ESPN yedeği: lig dinlenme günü, puan durumu, form. Ağ hatasında None."""
    try:
        from quantfoot.data import match_research as mr
        events = mr.espn_events(day.strftime("%Y%m%d"))
        best = select_named_fixture(events, home, away, kickoff=kickoff)
        if not best:
            return None
        rec = mr.research(best["id"])
    except Exception:  # noqa: BLE001 — yedek kaynak; dosyanın geri kalanını düşürmemeli
        return None
    if not rec:
        return None
    teams = rec.get("teams") or {}
    out: dict[str, Any] = {"event": best["id"]}
    for side in ("home", "away"):
        t = teams.get(side) or {}
        out[side] = {"rest_days": t.get("rest_days"), "form": t.get("form"), "table": t.get("table"),
                     "absent": [a.get("name") for a in (t.get("likely_absent") or []) if isinstance(a, dict)][:6]}
    return out


def table_flags(d: dict[str, Any], espn: dict[str, Any]) -> list[str]:
    """Motivasyon: küme düşme hattı / zirve yarışı / ortada kalmış takım (yalnız bilgi bayrağı)."""
    flags = []
    for side in ("home", "away"):
        tb = ((espn.get(side) or {}).get("table")) or {}
        rank, size, played = tb.get("rank"), tb.get("size"), tb.get("played")
        if not rank or not size:
            continue
        rank, size = int(rank), int(size)
        if rank > size - 3:
            flags.append(f"{d[side]}: {rank}./{size} — küme hattında (yüksek motivasyon)")
        elif rank <= 2:
            flags.append(f"{d[side]}: {rank}./{size} — zirve yarışında")
        elif played and size and int(played) >= 2 * (size - 1) - 3 and 6 < rank < size - 5:
            flags.append(f"{d[side]}: sezon sonu, ortada ({rank}./{size}) — motivasyon düşük olabilir")
    return flags


def season_code(day: dt.date) -> str:
    y = day.year if day.month >= 7 else day.year - 1
    return f"{y % 100:02d}{(y + 1) % 100:02d}"


# ---------------------------------------------------------------- toplayıcı

def build_dossier(day: dt.date, home: str, away: str, *, http: CachedHttp | None = None,
                  api: ApiFootball | None = None, history_days: int = 14, future_days: int = 4,
                  fetch_history: bool = True, today: dt.date | None = None, use_fotmob: bool | None = None,
                  use_understat: bool = True, xg_csv: Path | None = None,
                  now: dt.datetime | None = None) -> dict[str, Any]:
    if excluded({"home": home, "away": away}):
        raise ValueError("Karşılaşma araştırma kapsamı dışında.")
    if now is None:
        now = dt.datetime.now(UTC)
    elif now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("Dossier clock requires an explicit timezone")
    else:
        now = now.astimezone(UTC)
    http = http or CachedHttp()
    api = api or ApiFootball(http)
    today = today or now.date()
    dossier: dict[str, Any] = {"date": day.isoformat(), "query": f"{home} - {away}", "flags": [], "sources": {}}

    def note(src: str, ok: bool, msg: str = "") -> None:
        dossier["sources"][src] = "tamam" if ok else f"yok ({msg})" if msg else "yok"

    try:
        fixtures = api.fixtures_on(day, today, cache_only=day < today)
    except QuotaExceeded as exc:
        note("API-Football fikstür", False, str(exc))
        dossier["errors"] = http.errors
        return dossier
    fx = find_fixture(fixtures, home, away)
    if not fx:
        note("API-Football fikstür", False, "maç bulunamadı")
        dossier["errors"] = http.errors
        return dossier
    note("API-Football fikstür", True)
    fid = fx["fixture"]["id"]
    hid, aid = fx["teams"]["home"]["id"], fx["teams"]["away"]["id"]
    kickoff = dt.datetime.fromisoformat(fx["fixture"]["date"].replace("Z", "+00:00")).astimezone(UTC)
    status = fx["fixture"]["status"]["short"]
    historical = now >= kickoff or status in {"1H", "HT", "2H", "ET", "BT", "P", "LIVE", "SUSP",
                                               "INT", "FT", "AET", "PEN"}
    cutoff = min(now, kickoff)
    before_day = min(day, cutoff.date())
    venue = fx["fixture"].get("venue") or {}
    dossier["analysis_mode"] = "historical" if historical else "prematch"
    dossier.update({
        "fixture_id": fid, "league": fx["league"]["name"], "country": fx["league"].get("country"),
        "league_id": fx["league"]["id"], "round": fx["league"].get("round"),
        "home": fx["teams"]["home"]["name"], "away": fx["teams"]["away"]["name"],
        "kickoff_utc": kickoff.isoformat(), "referee": fx["fixture"].get("referee"),
        "venue": venue.get("name"), "city": venue.get("city"), "status": status,
    })

    # Dinlenme / yoğunluk: bütün turnuvalar, tarih bazlı fikstürler
    by_day: dict[dt.date, list] = {day: fixtures}
    missing = 0
    future_offsets = [] if historical else list(range(1, future_days + 1))
    for off in list(range(-history_days, 0)) + future_offsets:
        d = day + dt.timedelta(days=off)
        try:
            if fetch_history:
                by_day[d] = api.fixtures_on(d, today, cache_only=historical)
        except QuotaExceeded:
            missing += 1
    sched_ok = missing == 0 and fetch_history
    def in_schedule(f: dict) -> bool:
        record = f.get("fixture") or {}
        ko = aware_timestamp(record.get("date"))
        st = (record.get("status") or {}).get("short")
        if ko is None:
            return False
        if ko < cutoff:
            return st in {"FT", "AET", "PEN"} and (not historical or ko.date() < before_day)
        return not historical and ko >= kickoff and st in {"NS", "TBD"}

    observed = {d: [f for f in fs if in_schedule(f)] for d, fs in by_day.items()}
    for side, tid in (("home", hid), ("away", aid)):
        rc = rest_and_congestion(team_schedule(observed, tid), kickoff, fid, window_days=history_days)
        dossier[f"{side}_schedule"] = rc
        dossier["flags"] += schedule_flags(dossier[side], rc)
    if not historical and any(dossier[f"{s}_schedule"].get("rest_days") is None for s in ("home", "away")):
        espn = espn_context(day, dossier["home"], dossier["away"], kickoff=kickoff)
        if espn:
            dossier["espn"] = espn
            for s in ("home", "away"):
                t = espn.get(s) or {}
                if dossier[f"{s}_schedule"].get("rest_days") is None and t.get("rest_days") is not None:
                    dossier[f"{s}_schedule"]["rest_days"] = t["rest_days"]
                    dossier[f"{s}_schedule"]["last_competition"] = "ESPN (lig)"
                    dossier["flags"] += schedule_flags(dossier[s], {"rest_days": t["rest_days"], "last_competition": "ESPN"})
            dossier["flags"] += table_flags(dossier, espn)
        note("ESPN (puan durumu, dinlenme)", bool(espn))
        sched_ok = sched_ok and all(dossier[f"{s}_schedule"].get("rest_days") is not None for s in ("home", "away"))
    sched_ok = sched_ok and all(dossier[f"{s}_schedule"].get("rest_days") is not None for s in ("home", "away"))
    note("Dinlenme / fikstür yoğunluğu", sched_ok, f"{missing} gün eksik" if missing else ("" if fetch_history else "kapalı"))

    def source(endpoint: str, ttl: float) -> list:
        if historical:
            return api.cached(endpoint, {"fixture": fid}, before=cutoff)
        return api.get(endpoint, {"fixture": fid}, ttl)

    def odds_source() -> dict:
        response = source("odds", 1800)
        if historical:
            response = [r for r in response if isinstance(r, dict) and
                        (updated := aware_timestamp(r.get("update"))) is not None and updated < cutoff]
        return summarize_odds(response)

    for name, fn in (("Sakat / cezalı", lambda: summarize_injuries(source("injuries", 6 * 3600), hid, aid)),
                     ("Form / karşılaşma geçmişi", lambda: summarize_prediction(source("predictions", 12 * 3600))),
                     ("Oranlar", odds_source)):
        try:
            val = fn()
        except QuotaExceeded as exc:
            note(name, False, str(exc))
            continue
        key = {"Sakat / cezalı": "injuries", "Form / karşılaşma geçmişi": "form", "Oranlar": "odds"}[name]
        available = any(val.values()) if key == "injuries" else bool(val)
        if available:
            dossier[key] = val
        note(name, available, "maç öncesi kayıt yok" if historical else "")
    inj = dossier.get("injuries") or {}
    for side in ("home", "away"):
        out = [i for i in inj.get(side, []) if i.get("type") == "Missing Fixture"]
        if len(out) >= 3:
            dossier["flags"].append(f"{dossier[side]}: {len(out)} oyuncu kesin yok")

    # Oran hareketi (anlık görüntü defteri)
    odds = dossier.get("odds")
    if odds and not historical:
        snap_file = http.cache_dir / f"odds_snapshots_{fid}.jsonl"
        lines = []
        for raw in (snap_file.read_text(encoding="utf-8").splitlines() if snap_file.exists() else []):
            try:  # yarım yazılmış son satır dosyayı okunmaz yapmasın
                json.loads(raw)
            except ValueError:
                continue
            lines.append(raw)
        if not lines or json.loads(lines[-1]).get("update") != odds.get("update"):
            with snap_file.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps({"update": odds.get("update"), "1X2": odds.get("1X2")}) + "\n")
            lines.append(json.dumps({"update": odds.get("update"), "1X2": odds.get("1X2")}))
        mv = odds_movement([json.loads(x) for x in lines])
        if mv:
            dossier["odds_movement"] = mv
            if mv["flag"]:
                dossier["flags"].append(mv["flag"])

    # İlk 11 (genelde maçtan ~60 dk önce)
    if historical or dt.timedelta(0) < kickoff - now <= dt.timedelta(minutes=75):
        try:
            lu = source("fixtures/lineups", 900)
            if lu:
                dossier["lineups"] = [{"team": t["team"]["name"], "formation": t.get("formation"),
                                       "start_xi": [p["player"]["name"] for p in t.get("startXI") or []]} for t in lu]
            note("İlk 11", bool(lu), "maç öncesi kayıt yok" if historical else "")
        except QuotaExceeded as exc:
            note("İlk 11", False, str(exc))
    else:
        note("İlk 11", False, "henüz açıklanmadı (maçtan ~1 saat önce)")

    if historical:
        for name in ("ESPN (puan durumu, dinlenme)", "Hava (Open-Meteo)"):
            note(name, False, "geçmiş maç için zaman damgalı maç önü veri yok")

    # Hava
    if venue.get("city") and not historical:
        geo = http.get(GEOCODE_URL, {"name": venue["city"].split(",")[0], "count": 1}, ttl_s=None)
        res = (geo or {}).get("results") if isinstance(geo, dict) else None
        if res:
            lat, lon = res[0]["latitude"], res[0]["longitude"]
            d = kickoff.strftime("%Y-%m-%d")
            fc = http.get(FORECAST_URL, {"latitude": lat, "longitude": lon,
                                         "hourly": "temperature_2m,precipitation,snowfall,wind_speed_10m",
                                         "start_date": d, "end_date": d, "timezone": "UTC"}, ttl_s=3 * 3600)
            w = evaluate_hourly_weather(fc, kickoff) if isinstance(fc, dict) else None
            if w:
                dossier["weather"] = w
                if w.get("flag"):
                    dossier["flags"].append(w["flag"])
        note("Hava (Open-Meteo)", "weather" in dossier)

    # Hakem eğilimi (hakem sütunlu ligler)
    div = FD_REFEREE_DIVS.get(dossier["league_id"])
    if div and dossier.get("referee"):
        text = http.get(FD_SEASON_URL.format(season=season_code(day), div=div), ttl_s=24 * 3600)
        if isinstance(text, str) and "Referee" in text[:500]:
            rows = list(csv.DictReader(io.StringIO(text.lstrip("\ufeff"))))
            prof = referee_profile(rows, dossier["referee"], before_day=before_day)
            if prof:
                dossier["referee_profile"] = prof
                if prof.get("flag"):
                    dossier["flags"].append(prof["flag"])
        note("Hakem eğilimi (football-data)", "referee_profile" in dossier)
    # Gerçek xG formu: Understat (büyük 5 + RFPL) ve yerel API-Football xG birikimi
    if use_understat:
        from quantfoot.data import understat
        teams, msg = understat.league_teams(http, dossier["league_id"], int(season_code(day)[:2]) + 2000)
        if teams:
            dossier["understat"] = {s: understat.team_xg_form(teams, dossier[s], before_day=before_day) for s in ("home", "away")}
            for s in ("home", "away"):
                f = dossier["understat"].get(s) or {}
                if f.get("flag"):
                    dossier["flags"].append(f"{dossier[s]}: {f['flag']} (Understat xG)")
        if dossier["league_id"] in understat.LEAGUES:
            valid_form = any((dossier.get("understat") or {}).values())
            note("Understat xG", valid_form, msg if not teams else "uygun tarihli takım formu yok")
    xg_csv = xg_csv or (REPO_ROOT / "data" / "xg" / "api_football_xg.csv")
    if xg_csv.exists():
        with xg_csv.open(encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        for s in ("home", "away"):
            form = local_xg_form(rows, dossier[s], before_day)
            if form:
                dossier.setdefault("xg_local", {})[s] = form

    dossier["api_football_used_today"] = api.used_today()
    dossier["errors"] = http.errors
    return dossier


def _i(x: Any) -> str:
    try:
        return str(int(float(x)))
    except (TypeError, ValueError):
        return "?"


def render_markdown(d: dict[str, Any]) -> str:
    if "fixture_id" not in d:
        return f"# {d['query']} ({d['date']})\n\nMaç bulunamadı ya da kaynak yok: {d.get('sources')}\n"
    tsi = dt.timezone(dt.timedelta(hours=3))
    ko = dt.datetime.fromisoformat(d["kickoff_utc"]).astimezone(tsi)
    L = [f"# {d['home']} - {d['away']}", "",
         f"{d['league']} ({d.get('country')}) · {d.get('round') or ''} · {ko:%d.%m.%Y %H:%M} TSİ · "
         f"{d.get('venue') or '?'}, {d.get('city') or '?'} · Hakem: {d.get('referee') or 'açıklanmadı'}", ""]
    if d.get("analysis_mode") == "historical":
        L += ["> Geriye dönük dosya: maç öncesinde yayımlanmış bir tahmin değildir. "
              "Fikstür bilgisi sonradan güncellenmiş olabilir; maç önü kaydı olmayan dinamik kaynaklar gösterilmez.", ""]
    L += ["## Risk bayrakları", ""] + ([f"- {f}" for f in d["flags"]] or ["- (yok)"]) + [""]
    L += ["## Dinlenme ve fikstür", "", "| | Dinlenme (gün) | Son maç | Son 14 günde maç | Sonraki maça (gün) |",
          "|---|---|---|---|---|"]
    for s in ("home", "away"):
        rc = d.get(f"{s}_schedule") or {}
        L.append(f"| {d[s]} | {rc.get('rest_days', '-')} | {rc.get('last_competition') or '-'} | "
                 f"{rc.get('matches_last_window', '-')} | {rc.get('days_to_next', '-')} ({rc.get('next_competition') or '-'}) |")
    espn = d.get("espn") or {}
    if espn:
        L += ["", "## Puan durumu ve form (ESPN)", ""]
        for s in ("home", "away"):
            t = espn.get(s) or {}
            tb = t.get("table") or {}
            L.append(f"- **{d[s]}**: {_i(tb.get('rank'))}./{_i(tb.get('size'))} sıra, {_i(tb.get('points'))} puan, "
                     f"averaj {_i(tb.get('goal_diff'))}; son form {t.get('form') or '-'}"
                     + (f"; olası eksik (son 5 maçın ilk 11'inden): {', '.join(t['absent'])}" if t.get("absent") else ""))
    inj = d.get("injuries") or {}
    L += ["", "## Eksikler (API-Football)", ""]
    for s in ("home", "away"):
        items = inj.get(s) or []
        txt = "; ".join(f"{i['player']} ({i.get('reason') or i.get('type')}{', şüpheli' if i.get('type') == 'Questionable' else ''})"
                        for i in items) or "bildirilen yok"
        L.append(f"- **{d[s]}**: {txt}")
    form = d.get("form") or {}
    if form:
        L += ["", "## Form ve karşılaşma geçmişi", "", "| | Son 5 form | Son 5 atak | Son 5 savunma | Attığı / yediği (ort.) | Lig formu |",
              "|---|---|---|---|---|---|"]
        for s in ("home", "away"):
            f = form.get(s) or {}
            L.append(f"| {d[s]} | {f.get('last5_form')} | {f.get('last5_att')} | {f.get('last5_def')} | "
                     f"{f.get('last5_goals_for')} / {f.get('last5_goals_against')} | {(f.get('league_form') or '-')[-8:]} |")
        if form.get("h2h"):
            L += ["", "Son karşılaşmalar: " + " · ".join(form["h2h"])]
    odds = d.get("odds") or {}
    if odds.get("1X2"):
        m = odds["1X2"]
        L += ["", "## Piyasa (API-Football oranları)", ""]
        if m.get("fair"):
            L.append(f"- Keskin ({m['sharp_book']}) marjsız 1X2: " + " / ".join(f"{p:.1%}" for p in m["fair"]))
            L.append("- En iyi yumuşak oran ve keskine göre EV: " + " / ".join(
                f"{o} ({e:+.1%})" for o, e in zip(m["best_soft"], m["best_soft_ev"]) if o is not None and e is not None))
        if odds.get("2.5", {}).get("fair"):
            L.append("- 2,5 Üst/Alt keskin: " + " / ".join(f"{p:.1%}" for p in odds["2.5"]["fair"]))
        mv = d.get("odds_movement")
        if mv:
            L.append(f"- Hareket ({mv['from']} → {mv['to']}): " + " / ".join(f"{x:+.1%}" for x in mv["delta_fair"]))
    if d.get("weather"):
        w = d["weather"]
        L += ["", f"## Hava: {w.get('temp_c')}°C, yağış {w.get('rain_mm')} mm/s, rüzgâr {w.get('wind_kmh')} km/s"]
    if d.get("referee_profile"):
        r = d["referee_profile"]
        L += ["", f"## Hakem: {r['referee']} — bu sezon {r['matches']} maç, maç başı {r['yellow']} sarı (lig {r['league_yellow']}), "
                  f"{r['fouls']} faul, {r['goals']} gol (lig {r['league_goals']})"]
    for key, title in (("understat", "Understat"), ("xg_local", "API-Football birikimi")):
        x = d.get(key) or {}
        if any(x.values()):
            L += ["", f"## Gerçek xG formu ({title}, son maçlar ortalaması)"]
            for s in ("home", "away"):
                f = x.get(s) or {}
                if f:
                    L.append(f"- {d[s]}: {f.get('n')} maç, xG {f.get('xg')}" + (f", xGA {f['xga']}" if "xga" in f else "")
                             + f", gol {f.get('goals')}")
    if d.get("lineups"):
        L += ["", "## İlk 11"] + [f"- {t['team']} ({t['formation']}): {', '.join(t['start_xi'])}" for t in d["lineups"]]
    L += ["", "## Kaynak durumu", ""] + [f"- {k}: {v}" for k, v in d["sources"].items()]
    quota = d.get("api_football_used_today")
    L += ["", f"API-Football bugün kullanılan ortak istek: {quota if quota is not None else 'bilinmiyor'}"]
    return "\n".join(L) + "\n"
