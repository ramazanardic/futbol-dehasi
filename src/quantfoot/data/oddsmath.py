"""Live OddsMath sharp bookmaker odds, verified O/U totals, and opening-to-live steam feed.

OddsMath exposes clean JSON endpoints reachable directly from Turkey (no proxy, no key) carrying
live and opening prices from sharp brokers/exchanges (BetInAsia/Pinnacle, Matchbook, Betfair,
Smarkets, Marathonbet, etc.).

Verified ``cat_id`` schema (probed directly against live events):
- ``cat_id=0``: 1X2 (``schema == ["1", "X", "2"]``) — includes both ``first`` (open) and ``live``
  prices so opening-to-live sharp probability steam (``steam_1x2``) can be measured directly.
- ``cat_id=6``: Over/Under 2.5 (``schema == ["O", "U"]``, ``subcategory["Total"] == "2.5"``)
- ``cat_id=7``: Over/Under 1.5 (``schema == ["O", "U"]``, ``subcategory["Total"] == "1.5"``)
- ``cat_id=8``: Over/Under 3.5 (``schema == ["O", "U"]``, ``subcategory["Total"] == "3.5"``)

Note: ``cat_id=4`` is Draw No Bet (``Handicap: 0``), NOT BTTS. Every parser in this module
validates ``schema`` and ``subcategory`` explicitly so market misidentification is impossible.
"""

from __future__ import annotations

from quantfoot.data.fixture_scope import is_women_match
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import difflib
import logging
import re
from typing import Any, Iterable

import requests
from requests.adapters import HTTPAdapter
from quantfoot.data.ad_anahtari import ascii_katla

log = logging.getLogger(__name__)

ODDSMATH_BASE_URL = "https://www.oddsmath.com/api/v1"
ODDSMATH_HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
TSI_TZ = dt.timezone(dt.timedelta(hours=3))
# OddsMath ``events-by-day.json`` returns kick-off times in UTC whatever the ``timezone`` query says (checked 21 Nov
# 2026: Trabzonspor–Eyüpspor 19:00 TSİ came back as "16:00:00"; the feed's own "odds-time" stamp is UTC too).
# Reading them as TSİ put every OddsMath kick-off 3 h early and only the old 3 h matcher tolerance hid it.
ODDSMATH_FEED_TZ = dt.timezone.utc
# Kick-off tolerance when matching a fixture to an OddsMath event (tight: same fixture, small schedule drift only).
ODDSMATH_MATCH_MAX_HOURS = 1.5


def _pooled_session(pool_size: int = 20) -> requests.Session:
    sess = requests.Session()
    sess.headers.update(ODDSMATH_HEADERS)
    adapter = HTTPAdapter(pool_connections=pool_size, pool_maxsize=pool_size)
    sess.mount("https://", adapter)
    sess.mount("http://", adapter)
    return sess


#: Common club abbreviations / rebrands between Turkish Nesine bulletins and global feeds.
TEAM_ALIASES: dict[str, str] = {
    "r wien reserve": "rapid wien reserve",
    "rapid reserve": "rapid wien reserve",
    "tns": "the new saints",
    "ura": "uganda revenue authority",
    "agmk": "olmaliq",
    "fk agmk": "olmaliq",
    "admira wacker": "trenkwalder admira",
    "cd esc belen": "escorpiones",
    "esc belen": "escorpiones",
    "qpr": "queens park rangers",
    "psg": "paris saint germain",
    "pao": "panathinaikos",
    "inter": "internazionale",
    "inter milan": "internazionale",
    "b leverkusen": "bayer leverkusen",
    "bayer 04 leverkusen": "bayer leverkusen",
    "leverkusen": "bayer leverkusen",
    "m gladbach": "borussia monchengladbach",
    "monchengladbach": "borussia monchengladbach",
    "e frankfurt": "eintracht frankfurt",
    "ein frankfurt": "eintracht frankfurt",
    "nottingham f": "nottingham forest",
    "nottm forest": "nottingham forest",
    "nott m forest": "nottingham forest",
    "brighton hove albion": "brighton",
    "vallecano": "rayo vallecano",
    "basaksehir": "istanbul basaksehir",
    "nec": "nijmegen",
    "f sittard": "fortuna sittard",
    "for sittard": "fortuna sittard",
    "s rotterdam": "sparta rotterdam",
    "l varsova": "legia warszawa",
    "legia varsova": "legia warszawa",
    "mtk budapeste": "mtk budapest",
    "lask linz": "lask",
    "slaven": "slaven belupo",
    "ouchy": "lausanne ouchy",
    "st truidense": "sint truidense",
    "st etienne": "saint etienne",
    "zurih": "zurich",
    "cska sofya": "cska sofia",
    "sofya": "sofia",
    "katar": "qatar",
    "n e revolution": "new england revolution",
    "columbus cr": "columbus crew",
    "columbus": "columbus crew",
    "d toluca": "toluca",
    "dover athletic": "dover",
    "nyiregyhaza spartacus": "nyiregyhaza",
    "beerschot wilrijk": "beerschot",
    "hercules alicante": "hercules",
    "atletico bucaramanga": "bucaramanga",
    "everton dv": "everton vina del mar",
    "mamel sundow": "mamelodi sundowns",
    "polokwane city": "polokwane",
    "gold arrow": "golden arrows",
    "wakra": "wakrah",
}

#: Turkish -> English national team names (applied to the stem before women/uXX/reserve tags).
_TR_COUNTRIES: dict[str, str] = {
    "almanya": "germany",
    "arjantin": "argentina",
    "arnavutluk": "albania",
    "avustralya": "australia",
    "avusturya": "austria",
    "azerbaycan": "azerbaijan",
    "belcika": "belgium",
    "bosna hersek": "bosnia herzegovina",
    "brezilya": "brazil",
    "bulgaristan": "bulgaria",
    "cekya": "czechia",
    "cezayir": "algeria",
    "danimarka": "denmark",
    "ermenistan": "armenia",
    "estonya": "estonia",
    "fas": "morocco",
    "finlandiya": "finland",
    "fransa": "france",
    "galler": "wales",
    "guney afrika": "south africa",
    "guney kore": "south korea",
    "gurcistan": "georgia",
    "hirvatistan": "croatia",
    "hollanda": "netherlands",
    "ingiltere": "england",
    "irlanda": "ireland",
    "republic of ireland": "ireland",
    "iskocya": "scotland",
    "ispanya": "spain",
    "isvec": "sweden",
    "isvicre": "switzerland",
    "italya": "italy",
    "izlanda": "iceland",
    "japonya": "japan",
    "kanada": "canada",
    "karadag": "montenegro",
    "katar": "qatar",
    "kazakistan": "kazakhstan",
    "kibris": "cyprus",
    "kolombiya": "colombia",
    "kuzey irlanda": "northern ireland",
    "kuzey makedonya": "north macedonia",
    "letonya": "latvia",
    "litvanya": "lithuania",
    "macaristan": "hungary",
    "meksika": "mexico",
    "misir": "egypt",
    "nijerya": "nigeria",
    "norvec": "norway",
    "ozbekistan": "uzbekistan",
    "polonya": "poland",
    "portekiz": "portugal",
    "romanya": "romania",
    "rusya": "russia",
    "sili": "chile",
    "sirbistan": "serbia",
    "slovakya": "slovakia",
    "slovenya": "slovenia",
    "suudi arabistan": "saudi arabia",
    "tunus": "tunisia",
    "turkiye": "turkey",
    "ukrayna": "ukraine",
    "yeni zelanda": "new zealand",
    "yunanistan": "greece",
}

ODDSMATH_CAT_1X2 = 0
ODDSMATH_CAT_OU_25 = 6
ODDSMATH_CAT_OU_15 = 7
ODDSMATH_CAT_OU_35 = 8

VERIFIED_OU_CATS: tuple[tuple[str, int], ...] = (
    ("2.5", ODDSMATH_CAT_OU_25),
    ("1.5", ODDSMATH_CAT_OU_15),
    ("3.5", ODDSMATH_CAT_OU_35),
)

#: Sharpest-first bookmaker priority used when selecting the reference price per market.
BOOK_PRIORITY: tuple[tuple[str, int], ...] = (
    ("BetInAsia", 0),
    ("Pinnacle", 0),
    ("Matchbook", 1),
    ("Betfair", 1),
    ("Smarkets", 1),
    ("Marathonbet", 2),
    ("1XBET", 3),
    ("Unibet", 3),
    ("Bet365", 4),
    ("WilliamHill", 4),
    ("Bwin", 5),
)

_DOTTED_CLUB_RE = re.compile(
    r"\b(?:f\.c|a\.c|s\.c|c\.f|s\.d|u\.d|c\.d|s\.s\.c|s\.s\.d|a\.s\.d|r\.c\.d|u\.s|a\.s|v\.f\.l|v\.f\.b)\.?(?=\s|$)"
)
_STOP_RE = re.compile(
    r"\b(fc|cf|sc|ac|sk|fk|nk|cd|ca|club|de|da|the|utd|united|sv|vfb|vfl|tsg|rc|ud|ad|sd|sp|bk|"
    r"if|ik|afc|ssc|ssd|asd|rcd|as|us|ss|uc|cs|cr|al|el|gnk|hnk|pfc|cska|bsc|tsv|sg|fsv|spvgg|rv|vv|vvv|"
    r"rkc|nac|az|pec|ado|nec|kvc|kv|ksc|rsc|krc|ogc|osc|aj|sm|ea|stade|olympique|"
    r"gks|kfco|mfk|usl|cfr|jk|ff|lr|calcio|dep|deport|sport|team|"
    r"sporting|deportivo)\b"
)
_LEADING_ONE_CLUB_RE = re.compile(r"^1\s+(?=(?:fc|fsv|sc|sv)\b)")
_TRAILING_YEAR_RE = re.compile(r"\s+(?:19\d{2}|04|05|61|93)$")
_MULTI_CLUB_CITIES = frozenset({
    "madrid", "milan", "london", "manchester", "bristol", "sheffield", "belgrade", "istanbul",
    "glasgow", "dundee", "seville", "sevilla", "valencia", "barcelona", "eindhoven", "rotterdam",
    "hamburg", "berlin", "munich", "vienna", "prague", "sofia", "athens", "lisbon", "bucharest",
    "turin", "genoa", "rome", "verona", "buenos", "aires", "angeles", "york", "frankfurt",
    "liverpool", "birmingham", "nottingham", "united", "city", "athletic", "sporting", "real", "inter",
})


def _book_rank(name: str) -> tuple[int, str]:
    low = str(name).lower()
    for pat, rank in BOOK_PRIORITY:
        if pat.lower() in low:
            return rank, pat
    return 9, str(name)


_RESERVE_END = re.compile(r"\s+(?:b|ii|reserves?|\(amt\.?\))\s*$", re.IGNORECASE)
_SQUAD_TOKEN = re.compile(r"\b(?:women|reserve|u\d{2})\b")


def _norm_team(name: str) -> str:
    s = ascii_katla(name)
    s = _RESERVE_END.sub(" reserve", s)
    s = re.sub(r"\((?:k|kol|w)\)|\b(?:women'?s?|ladies|frauen|damen|vrouwen|kadinlar)\b", " women ", s)
    s = re.sub(r"\bu[\s-]*(\d{2})\b", r"u\1", s)
    s = _DOTTED_CLUB_RE.sub(lambda m: m.group(0).replace(".", ""), s)
    s = re.sub(r"[^a-z0-9]+", " ", s)
    raw_clean = " ".join(s.split())
    raw_clean = _LEADING_ONE_CLUB_RE.sub("", raw_clean).strip()
    if raw_clean in TEAM_ALIASES:
        raw_clean = TEAM_ALIASES[raw_clean]
    # Translate Turkish national-team country names while preserving squad tags (women / uXX / reserve).
    tags = _SQUAD_TOKEN.findall(raw_clean)
    stem = " ".join(_SQUAD_TOKEN.sub(" ", raw_clean).split())
    if stem in _TR_COUNTRIES:
        raw_clean = " ".join([_TR_COUNTRIES[stem], *tags])
    s = _STOP_RE.sub(" ", raw_clean)
    cleaned = " ".join(s.split())
    if cleaned in TEAM_ALIASES:
        cleaned = TEAM_ALIASES[cleaned]
    # Strip trailing founding years/numbers (e.g. Como 1907, Ingolstadt 04, Istra 1961) when a distinctive club name remains.
    stripped = _TRAILING_YEAR_RE.sub("", cleaned).strip()
    if stripped and stripped != cleaned and len(stripped) >= 4 and stripped not in _MULTI_CLUB_CITIES:
        cleaned = stripped
    return TEAM_ALIASES.get(cleaned, cleaned)


def is_initial_abbreviation(na: str, nb: str) -> bool:
    """True when two normalized names have identical token count (>=2) and differ only by 1-letter initial abbreviations
    alongside at least one shared distinctive non-multi-club word (e.g. 's trnava' <-> 'spartak trnava')."""
    ta, tb = na.split(), nb.split()
    if len(ta) < 2 or len(ta) != len(tb):
        return False
    shared_core = False
    has_abbrev = False
    for wa, wb in zip(ta, tb):
        if wa == wb:
            if len(wa) >= 5 and wa not in _MULTI_CLUB_CITIES:
                shared_core = True
        elif (len(wa) == 1 and len(wb) >= 3 and wb[0] == wa) or (len(wb) == 1 and len(wa) >= 3 and wa[0] == wb):
            has_abbrev = True
        else:
            return False
    return shared_core and has_abbrev


def _team_sim(a: str, b: str) -> float:
    na, nb = _norm_team(a), _norm_team(b)
    if not na or not nb:
        return 0.0
    if set(_SQUAD_TOKEN.findall(na)) != set(_SQUAD_TOKEN.findall(nb)):
        return 0.0
    ra, rb = set(re.findall(r"[a-z0-9]+", str(a).lower())), set(re.findall(r"[a-z0-9]+", str(b).lower()))
    ta, tb = set(na.split()), set(nb.split())
    if "madrid" in ta & tb and (("real" in ta and "atletico" in tb) or ("atletico" in ta and "real" in tb)):
        return 0.0
    if "eindhoven" in ta & tb and (("psv" in ta) != ("psv" in tb)):
        return 0.0
    if "manchester" in ra & rb and (("city" in ra) != ("city" in rb)):
        return 0.0
    if "bristol" in ra & rb and (("city" in ra and "rovers" in rb) or ("rovers" in ra and "city" in rb)):
        return 0.0
    if "sheffield" in ra & rb and (bool(ra & {"wednesday", "weds", "wed"}) != bool(rb & {"wednesday", "weds", "wed"})):
        return 0.0
    if "dundee" in ra & rb and ((bool(ra & {"united", "utd"})) != (bool(rb & {"united", "utd"}))):
        return 0.0
    if na == nb:
        return 1.0
    if is_initial_abbreviation(na, nb):
        return 0.86
    ratio = difflib.SequenceMatcher(None, na, nb).ratio()
    jacc = len(ta & tb) / max(1, len(ta | tb))
    pref = 0.85 if (len(na) >= 5 and len(nb) >= 5 and na[:5] == nb[:5]) else 0.0
    sub = 0.82 if (min(len(na), len(nb)) >= 4 and (na in nb or nb in na)) else 0.0
    return min(max(ratio, jacc, pref, sub), _distinct_token_cap(na.split(), nb.split()))


# Denetim Y23: yalnız ortak bir genel ön ek paylaşan adlar (Real Madrid / Real Sociedad, Atletico Mineiro /
# Atletico Madrid, West Brom / West Ham) eski ön ek kuralıyla 0,85 alıyordu.
_GENERIC_PREFIXES = frozenset({
    "real", "atletico", "universidad", "dinamo", "dynamo", "west", "east", "new", "inter", "racing", "sporting",
    "deportivo", "independiente", "estudiantes", "gimnasia", "union", "olimpia", "ahli", "hapoel", "maccabi",
})


def _initials_of(short: list[str], other: list[str]) -> bool:
    """Tek ve kısa (en çok 3 harf) sözcük, ötekinin baş harfleriyle başlıyorsa kısaltmadır."""
    if len(short) != 1 or len(short[0]) > 3 or not other:
        return False
    tok, initials = short[0], "".join(t[0] for t in other)
    return tok == initials or (len(tok) <= 2 and tok[0] == initials[0])


def _distinct_token_cap(ta: list[str], tb: list[str]) -> float:
    """Ortak sözcükleri yalnız genel ön ekler olan ve geri kalanı tamamen ayrışan iki ad farklı kulüptür: 0,40.

    Kısaltma (Din. / Dinamo, MG / Mineiro) ve yakın yazım (Munich / Munchen) ayrışma sayılmaz. Şehir adı çevirileri
    (Praha / Prague) genel ön ek paylaşmadıkça bu kurala girmez; onları eşleştirmede saat ve rakip ayırır.
    """
    shared = set(ta) & set(tb)
    if not shared or not shared <= _GENERIC_PREFIXES:
        return 1.0
    la = [t for t in ta if t not in shared]
    lb = [t for t in tb if t not in shared]
    if not la or not lb:
        return 1.0
    if any(u.startswith(t) or t.startswith(u) for t in la for u in lb):
        return 1.0
    if _initials_of(la, lb) or _initials_of(lb, la):  # MG / Mineiro, CP / Clube Portugal
        return 1.0
    if difflib.SequenceMatcher(None, " ".join(la), " ".join(lb)).ratio() >= 0.6:
        return 1.0
    return 0.40


def unique_team_match(name: str, candidates: Iterable[str], min_sim: float, margin: float = 0.10) -> str | None:
    """Adı tek başına eşle: önce normalize tam eşleşme, yoksa en benzer aday (Y23).

    En iyi adaydan ``margin`` kadar yakın ve ``min_sim`` üstünde başka bir kulüp varsa eşleşme belirsizdir ve
    None döner (Guangzhou / Guangzhou City ile Guangzhou R&F gibi). Yanlış takımın verisi, verisizlikten kötüdür.
    """
    names = list(dict.fromkeys(str(c) for c in candidates))
    key = _norm_team(name)
    exact = [c for c in names if _norm_team(c) == key]
    if exact:
        return exact[0]
    best_by_key: dict[str, tuple[float, str]] = {}
    for c in names:
        k = _norm_team(c)
        sc = _team_sim(name, c)
        if k not in best_by_key or sc > best_by_key[k][0]:
            best_by_key[k] = (sc, c)
    ranked = sorted(best_by_key.values(), reverse=True)
    if not ranked or ranked[0][0] < min_sim:
        return None
    if len(ranked) > 1 and ranked[1][0] >= max(min_sim, ranked[0][0] - margin):
        return None
    return ranked[0][1]


def is_youth_or_reserve_match(league: str, home: str, away: str) -> bool:
    """Return True for explicit U17–U23 youth competitions/teams so youth never cross-matches senior sides."""
    txt = f"{league} {home} {away}".lower()
    return bool(
        re.search(r"\bu[\s-]*(?:1[7-9]|2[0-3])\b|\bgen[çc]ler\b|\bbeloften\b|\byouth\b|\bprimavera\b", txt)
        or any(_RESERVE_END.search(str(team)) or re.search(r"\b(?:jong|castilla)\b", str(team), re.I)
               for team in (home, away))
    )


# ---- Pure JSON parsers (100% testable offline) -----------------------------------------------


def parse_oddsmath_day_payload(payload: dict[str, Any], *, feed_tz: dt.tzinfo = ODDSMATH_FEED_TZ) -> list[dict[str, Any]]:
    """Parse ``events-by-day.json`` response into UTC-stamped event dictionaries (feed times are UTC)."""
    out: list[dict[str, Any]] = []
    for _lg_id, lg_data in (payload.get("data") or {}).items():
        if not isinstance(lg_data, dict):
            continue
        lg_name = str(lg_data.get("name", ""))
        for ev_id, ev in (lg_data.get("events") or {}).items():
            if not isinstance(ev, dict):
                continue
            if is_women_match(lg_name, ev.get("hometeam_name"), ev.get("awayteam_name")):
                continue
            t_str = str(ev.get("time", "")).strip()
            try:
                ko_local = dt.datetime.strptime(t_str, "%Y-%m-%d %H:%M:%S").replace(tzinfo=feed_tz)
            except ValueError:
                continue
            out.append(
                {
                    "id": str(ev_id),
                    "league": lg_name,
                    "home": str(ev.get("hometeam_name", "")),
                    "away": str(ev.get("awayteam_name", "")),
                    "kickoff": ko_local.astimezone(dt.timezone.utc),
                    "live": bool(ev.get("live")),
                }
            )
    return out


def _opening_ok(vals: list[float]) -> bool:
    """Y9: açılış bülteni de canlı bülten gibi toplam denetiminden geçmeli; yoksa sahte oran kayması çıkar."""
    from quantfoot.markets.devig import book_problem

    return book_problem(vals, n_outcomes=3) is None


def parse_oddsmath_1x2_payload(payload: dict[str, Any], *, max_vig: float = 0.16) -> dict[str, Any]:
    """Parse OddsMath ``cat_id=0`` (1X2) payload with strict schema validation and steam computation."""
    res: dict[str, Any] = {
        "1x2": None,
        "book_1x2": None,
        "book_rank": 9,
        "vig_1x2": None,
        "books_count": 0,
        "steam_1x2": None,
        "consensus_gap": None,
    }
    if payload.get("schema") != ["1", "X", "2"]:
        return res
    data = payload.get("data") or {}
    if not isinstance(data, dict):
        return res

    cands: list[tuple[int, float, str, str, list[float], list[float] | None]] = []
    for bname, node in data.items():
        if not isinstance(node, dict):
            continue
        live = node.get("live") or {}
        try:
            vals = [float(live.get("1")), float(live.get("X")), float(live.get("2"))]
        except (TypeError, ValueError):
            continue
        if min(vals) <= 1.01:
            continue
        vig = sum(1.0 / v for v in vals) - 1.0
        if not (0.0 <= vig <= max_vig):
            continue
        rk, label = _book_rank(bname)
        first = node.get("first")
        fvals = None
        if isinstance(first, dict):
            try:
                fv = [float(first.get("1")), float(first.get("X")), float(first.get("2"))]
                if min(fv) > 1.01 and _opening_ok(fv):
                    fvals = fv
            except (TypeError, ValueError):
                pass
        if fvals is None and isinstance(node.get("history"), list):
            # OddsMath history is ordered newest-first; earliest valid entry is the opening quote
            for entry in reversed(node["history"]):
                if not isinstance(entry, dict):
                    continue
                try:
                    fv = [float(entry.get("1")), float(entry.get("X")), float(entry.get("2"))]
                    if min(fv) > 1.01 and _opening_ok(fv):
                        fvals = fv
                        break
                except (TypeError, ValueError):
                    continue
        cands.append((rk, vig, label, str(bname), vals, fvals))

    res["books_count"] = len(cands)
    if not cands:
        return res

    cands.sort(key=lambda x: (x[0], x[1]))
    rk, vig, _label, bname, vals, fvals = cands[0]
    res["1x2"] = vals
    res["book_1x2"] = bname
    res["book_rank"] = rk
    res["vig_1x2"] = round(vig, 4)
    if len(cands) >= 2:
        from quantfoot.markets.devig import devig

        p_best = devig(vals, method="power").probabilities
        all_probs = [devig(c[4], method="power").probabilities for c in cands]
        med = []
        for i in range(3):
            col = sorted(p[i] for p in all_probs)
            mid = len(col) // 2
            med.append(col[mid] if len(col) % 2 else 0.5 * (col[mid - 1] + col[mid]))
        res["consensus_gap"] = round(max(abs(float(p_best[i]) - float(med[i])) for i in range(3)), 4)
    if fvals:
        from quantfoot.markets.devig import devig

        p0 = devig(fvals, method="power").probabilities
        p1 = devig(vals, method="power").probabilities
        res["steam_1x2"] = [round(float(p1[i] - p0[i]), 4) for i in range(3)]
    return res


def parse_oddsmath_ou_payload(
    payload: dict[str, Any],
    expected_total: str,
    *,
    max_vig: float = 0.14,
) -> dict[str, Any] | None:
    """Parse OddsMath O/U payload while strictly enforcing ``schema == ['O', 'U']`` and exact total line."""
    if payload.get("schema") != ["O", "U"]:
        return None
    subcat_total = str((payload.get("subcategory") or {}).get("Total", ""))
    if subcat_total != str(expected_total):
        return None
    data = payload.get("data") or {}
    if not isinstance(data, dict):
        return None

    cands: list[tuple[int, float, str, list[float]]] = []
    for bname, node in data.items():
        if not isinstance(node, dict):
            continue
        live = node.get("live") or {}
        try:
            vals = [float(live.get("O")), float(live.get("U"))]
        except (TypeError, ValueError):
            continue
        if min(vals) <= 1.01:
            continue
        vig = sum(1.0 / v for v in vals) - 1.0
        if not (0.0 <= vig <= max_vig):
            continue
        rk, _ = _book_rank(bname)
        cands.append((rk, vig, str(bname), vals))

    if not cands:
        return None
    cands.sort(key=lambda x: (x[0], x[1]))
    rk, vig, bname, vals = cands[0]
    return {"book": bname, "book_rank": rk, "odds": vals, "vig": round(vig, 4)}


# ---- Live HTTP fetchers ----------------------------------------------------------------------


def fetch_oddsmath_day(day_str: str, *, timeout: int = 20) -> list[dict[str, Any]]:
    """Fetch all scheduled/live football events of the UTC day ``YYYY-MM-DD`` from OddsMath (the feed ignores the
    timezone parameter; a TSİ day spans the previous UTC day's last 3 hours too)."""
    url = (
        f"{ODDSMATH_BASE_URL}/events-by-day.json"
        f"?language=en&country_code=TR&day={day_str}&timezone=Europe/Istanbul"
    )
    try:
        r = requests.get(url, headers=ODDSMATH_HEADERS, timeout=timeout)
        if r.status_code != 200:
            log.warning("OddsMath %s günü alınamadı: HTTP %s", day_str, r.status_code)
            return []
        return parse_oddsmath_day_payload(r.json())
    except (requests.RequestException, ValueError) as exc:
        log.warning("OddsMath %s günü alınamadı: %s", day_str, exc)
        return []


def fetch_oddsmath_event_odds(
    event_id: str,
    *,
    include_ou: bool = True,
    timeout: int = 12,
    session: requests.Session | None = None,
) -> dict[str, Any]:
    """Fetch verified 1X2 (+ opening-to-live steam) and O/U 1.5 / 2.5 / 3.5 odds for one OddsMath event."""
    out: dict[str, Any] = {
        "event_id": str(event_id),
        "1x2": None,
        "ou": {},
        "book_1x2": None,
        "book_rank": 9,
        "vig_1x2": None,
        "books_count": 0,
        "steam_1x2": None,
        # Pazar adı -> neden alınamadı; boş sözlük her istenen pazarın sorunsuz geldiğini söyler.
        "kaynak_durumu": {},
    }
    getter = session.get if session is not None else requests.get
    req_kw = {"timeout": timeout} if session is not None else {"headers": ODDSMATH_HEADERS, "timeout": timeout}

    url_1x2 = (
        f"{ODDSMATH_BASE_URL}/live-odds.json"
        f"?event_id={event_id}&cat_id={ODDSMATH_CAT_1X2}&include_exchanges=1&language=en&country_code=TR"
    )
    try:
        r = getter(url_1x2, **req_kw)
        if r.status_code == 200:
            parsed = parse_oddsmath_1x2_payload(r.json())
            out.update(parsed)
        else:
            out["kaynak_durumu"]["1x2"] = f"HTTP {r.status_code}"
    except (requests.RequestException, ValueError) as exc:
        out["kaynak_durumu"]["1x2"] = f"hata: {type(exc).__name__}"

    if include_ou:
        for line_str, cat_id in VERIFIED_OU_CATS:
            url_ou = (
                f"{ODDSMATH_BASE_URL}/live-odds.json"
                f"?event_id={event_id}&cat_id={cat_id}&include_exchanges=1&language=en&country_code=TR"
            )
            try:
                r = getter(url_ou, **req_kw)
                if r.status_code != 200:
                    out["kaynak_durumu"][f"ou{line_str}"] = f"HTTP {r.status_code}"
                    continue
                ou_parsed = parse_oddsmath_ou_payload(r.json(), expected_total=line_str)
                if ou_parsed is not None:
                    out["ou"][line_str] = ou_parsed
            except (requests.RequestException, ValueError) as exc:
                out["kaynak_durumu"][f"ou{line_str}"] = f"hata: {type(exc).__name__}"
                continue

    if out["kaynak_durumu"]:
        log.warning("OddsMath maç %s: alınamayan pazarlar %s", event_id, out["kaynak_durumu"])
    return out


# ---- Matching & nesine_global reference bridge -----------------------------------------------


def match_event_to_oddsmath(
    home: str,
    away: str,
    kickoff_utc: dt.datetime,
    candidates: Iterable[dict[str, Any]],
    *,
    league: str = "",
    max_hours: float = ODDSMATH_MATCH_MAX_HOURS,
    threshold: float = 0.62,
) -> tuple[dict[str, Any] | None, float]:
    """Match a fixture to its OddsMath event while strictly separating women/men and youth/senior teams."""
    ko = kickoff_utc.astimezone(dt.timezone.utc) if kickoff_utc.tzinfo else kickoff_utc.replace(tzinfo=dt.timezone.utc)
    w_flag = is_women_match(league, home, away)
    y_flag = is_youth_or_reserve_match(league, home, away)
    best, best_sc = None, 0.0
    for c in candidates:
        c_ko = c.get("kickoff")
        if not isinstance(c_ko, dt.datetime):
            continue
        dt_sec = abs((c_ko - ko).total_seconds())
        if dt_sec > max_hours * 3600:
            continue
        if is_women_match(c.get("league", ""), c.get("home", ""), c.get("away", "")) != w_flag:
            continue
        if is_youth_or_reserve_match(c.get("league", ""), c.get("home", ""), c.get("away", "")) != y_flag:
            continue
        sh = _team_sim(home, c.get("home", ""))
        sa = _team_sim(away, c.get("away", ""))
        sc = (sh + sa) / 2.0
        if min(sh, sa) < 0.42:
            # Same-kickoff exact-anchor fallback: one team matches nearly verbatim while the opponent
            # uses a sponsor/local/rebranded name (downstream _consistent still checks 1X2 odds alignment).
            if dt_sec <= 900 and max(sh, sa) >= 0.90 and min(sh, sa) >= 0.15:
                sc = max(sc, threshold)
            else:
                continue
        if sc > best_sc:
            best_sc, best = sc, c
    return (best, best_sc) if best_sc >= threshold else (None, best_sc)


def _source_label(book_name: str | None, book_rank: int) -> str:
    if book_rank == 0:
        return "OddsMath (BetInAsia/Pinnacle)"
    if book_rank == 1:
        return "OddsMath (Borsa)"
    return f"OddsMath ({book_name or 'diğer'})"


def oddsmath_to_reference(
    event: dict[str, Any],
    odds: dict[str, Any],
    *,
    fetched_utc: str | None = None,
) -> dict[str, Any] | None:
    """Convert an OddsMath event + live odds dict into a ``nesine_global.py``-compatible reference."""
    if not odds.get("1x2"):
        return None
    ts = fetched_utc or dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    ou_map = odds.get("ou") or {}

    primary_ou = None
    for line_str in ("2.5", "1.5", "3.5"):
        if line_str in ou_map:
            primary_ou = [float(line_str), list(ou_map[line_str]["odds"])]
            break

    # Populate direct devigged O/U markets in exact nesine_global.direct_probabilities format
    direct_markets: dict[str, dict[str, float]] = {}
    if ou_map:
        from quantfoot.markets.devig import devig
    for line_str, node in ou_map.items():
        p_ou = devig(node["odds"], method="power").probabilities
        direct_markets[f"Over/under {line_str}"] = {
            f"OVER|Over {line_str} goals": round(float(p_ou[0]), 5),
            f"UNDER|Under {line_str} goals": round(float(p_ou[1]), 5),
        }

    return {
        "source": _source_label(odds.get("book_1x2"), int(odds.get("book_rank", 9))),
        "league": event.get("league", ""),
        "home": event.get("home", ""),
        "away": event.get("away", ""),
        "kickoff": event["kickoff"],
        "kickoff_utc": event["kickoff"].isoformat(),
        "x12": list(odds["1x2"]),
        "ou": primary_ou,
        "markets": direct_markets,
        "book_1x2": odds.get("book_1x2"),
        "vig_1x2": odds.get("vig_1x2"),
        "books_count": odds.get("books_count", 0),
        "steam_1x2": odds.get("steam_1x2"),
        "consensus_gap": odds.get("consensus_gap"),
        "fetched_utc": ts,
    }


def fetch_oddsmath_references(
    events: Iterable[Any],
    dates: Iterable[str],
    *,
    include_ou: bool = True,
    max_workers: int = 16,
    league_lookup: dict[Any, str] | None = None,
) -> list[dict[str, Any]]:
    """Fetch live OddsMath sharp references matching a list of Nesine/fixture events."""
    pool: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for d in dates:
        for ev in fetch_oddsmath_day(d):
            if ev["id"] not in seen_ids:
                seen_ids.add(ev["id"])
                pool.append(ev)
    if not pool:
        return []

    matched_events: dict[str, dict[str, Any]] = {}
    for e in events:
        if isinstance(e, dict):
            home, away = e.get("home", ""), e.get("away", "")
            ko = e.get("kickoff")
            if isinstance(ko, str):
                ko = dt.datetime.fromisoformat(ko)
            lg = e.get("league", "")
        else:
            home, away, ko = e.home, e.away, e.kickoff
            lg = (league_lookup or {}).get(getattr(e, "league_code", None), "")
        if not isinstance(ko, dt.datetime):
            continue
        hit, _ = match_event_to_oddsmath(home, away, ko, pool, league=lg)
        if hit is not None:
            matched_events[hit["id"]] = hit

    if not matched_events:
        return []

    fetched_ts = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    odds_by_id: dict[str, dict[str, Any]] = {}
    sess = _pooled_session(pool_size=max(max_workers + 4, 20))
    try:
        with ThreadPoolExecutor(max_workers=max_workers) as ex:
            futs = {
                ex.submit(fetch_oddsmath_event_odds, eid, include_ou=include_ou, session=sess): eid
                for eid in matched_events
            }
            for fut, eid in futs.items():
                odds_by_id[eid] = fut.result()
    finally:
        sess.close()

    refs: list[dict[str, Any]] = []
    for eid, ev in matched_events.items():
        ref = oddsmath_to_reference(ev, odds_by_id[eid], fetched_utc=fetched_ts)
        if ref is not None:
            refs.append(ref)
    return refs
