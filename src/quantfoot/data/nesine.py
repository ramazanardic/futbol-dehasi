"""Nesine pre-match bulletin: fetch, parse and translate markets into QuantFoot selection names.

The bulletin is Nesine's public JSON feed (the one its web site renders). Market type ids
(MTID) are mapped with Nesine's own market-definition table, extracted from the site's
`CCAll.min.js` (`nesine_markets.json`), so outcome labels are authoritative, not guessed.

Each translated selection is a `NesineSelection` whose `name` is a QuantFoot goal-market
name (see `markets.goal_markets`) or a timing name ("İlk Gol Ev"); `negate=True` means
the Nesine outcome is the complement of that event (e.g. "Ev İki Yarıda Gol: Atamaz").
"""

from __future__ import annotations

from dataclasses import dataclass, field
import datetime as dt
import json
import math
from pathlib import Path
import re

import time

import requests

BULLETIN_URL = "https://cdnbulten.nesine.com/api/bulten/getprebultenfull"
RESULTS_URL = "https://ls.nesine.com/api/v2/LiveScore/GetUnliveMatches"  # public feed of Nesine's live-score page
FINISHED = {"MS", "UZT", "PEN"}  # full time, after extra time, after penalties (Ksl. = abandoned: not settled)
MARKETS_FILE = Path(__file__).with_name("nesine_markets.json")
TSI = dt.timezone(dt.timedelta(hours=3))
BETTING_DAY_START = dt.time(7)


def betting_day(now: dt.datetime | None = None) -> str:
    """Return the Istanbul date at the start of the active 07:00–07:00 betting day."""
    now = now or dt.datetime.now(TSI)
    local = now.replace(tzinfo=TSI) if now.tzinfo is None else now.astimezone(TSI)
    return (local.date() - dt.timedelta(days=local.time() < BETTING_DAY_START)).isoformat()

_RES = {"1": "1", "X": "0", "2": "2"}


@dataclass(frozen=True)
class NesineSelection:
    market_id: int
    market_title: str
    label: str          # Nesine's own outcome label
    name: str           # QuantFoot selection name
    odds: float
    negate: bool = False
    mbs: int | None = None  # minimum number of events Nesine requires in a coupon


@dataclass
class NesineEvent:
    code: int
    home: str
    away: str
    kickoff: dt.datetime
    league_code: int
    selections: list[NesineSelection] = field(default_factory=list)
    untranslated: list[str] = field(default_factory=list)

    def odds_of(self, name: str) -> float | None:
        for s in self.selections:
            if s.name == name and not s.negate:
                return s.odds
        return None


def load_market_definitions() -> dict[int, dict]:
    raw = json.loads(MARKETS_FILE.read_text(encoding="utf-8"))
    return {int(k): {"title": v["title"], "outcomes": {int(i): t for i, t in v["outcomes"].items()}} for k, v in raw.items()}


def fetch_bulletin(timeout: float = 60.0, attempts: int = 3, backoff_s: float = 5.0) -> dict:
    """The live Nesine bulletin; a transient connection error is retried (20 Nov: one dropped connection stopped a
    whole analysis run while the very next request succeeded)."""
    for i in range(attempts):
        try:
            resp = requests.get(BULLETIN_URL, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"},
                                timeout=timeout)
            resp.raise_for_status()
            return resp.json()
        except (requests.ConnectionError, requests.Timeout):
            if i == attempts - 1:
                raise
            time.sleep(backoff_s * (i + 1))
    raise RuntimeError("unreachable")


def _line(sov: float | None) -> str:
    return f"{float(sov):.1f}"


_SCORE_ON_RE = re.compile(r"^(\d+):(\d+)$")


def translate(
    mtid: int,
    outcome: int,
    sov: float | None,
    defs: dict[int, dict],
    outcome_name: str | None = None,
    market_name: str | None = None,
) -> tuple[str, bool] | None:
    """Return (QuantFoot selection name, negate) for a Nesine market outcome, or None if unsupported."""
    if mtid in (777, 779):
        if not outcome_name:
            return None
        m_sc = _SCORE_ON_RE.fullmatch(str(outcome_name).strip())
        if not m_sc:
            return None
        prefix = "Skor" if mtid == 777 else "İY Skor"
        return f"{prefix} {int(m_sc.group(1))}-{int(m_sc.group(2))}", False
    d = defs.get(mtid)
    if not d or outcome not in d["outcomes"]:
        return None
    label = d["outcomes"][outcome]
    title = d["title"]
    if re.search(r'\b(?:uzt|uzatma\w*)\b', title, re.I):
        return None
    # Variable goal line from SOV; only non-negative half-goal lines settle as plain Alt/Üst.
    try:
        L = _line(sov) if sov is not None and float(sov) >= 0 and abs(float(sov) % 1 - 0.5) < 1e-9 else None
    except (TypeError, ValueError):
        L = None
    au = "Alt" if "Alt" in label else ("Üst" if "Üst" in label else None)

    try:
        if mtid == 1:
            return f"MS {_RES[label]}", False
        if mtid == 3:
            return {"1-X": "ÇŞ 1X", "1-2": "ÇŞ 12", "X-2": "ÇŞ X2"}[label], False
        if mtid == 7:
            return f"İY {_RES[label]}", False
        if mtid == 9:
            return f"2Y {_RES[label]}", False
        if mtid == 5:
            a, b = label.split("/")
            return f"İY/MS {_RES[a.strip()]}/{_RES[b.strip()]}", False
        if mtid == 38:
            if label not in ("Var", "Yok"):
                return None
            return f"KG {label}", False
        if mtid == 452:
            if label not in ("Var", "Yok"):
                return None
            return f"İY KG {label}", False
        if mtid == 599:
            if label not in ("Var", "Yok"):
                return None
            return f"2Y KG {label}", False
        if mtid == 801:
            if label == "Evet/Evet":
                return "İki Yarıda KG Var", False
            a, b = label.split("/")
            yn = {"Evet": "Var", "Hayır": "Yok"}
            return f"İY KG {yn[a.strip()]} & 2Y KG {yn[b.strip()]}", False
        if mtid in (216, 217, 218, 219):  # total corners O/U (line from SOV)
            if L is None or au is None:
                return None
            return f"{'İY ' if mtid in (218, 219) else ''}Korner {L} {au}", False
        if mtid in (8, 62, 641):  # first-half double chance
            return {"1-X": "İY ÇŞ 1X", "1-2": "İY ÇŞ 12", "X-2": "İY ÇŞ X2"}[label], False
        if mtid in (455, 456, 644, 457, 458, 645):  # one team's first-half goals
            if L is None or au is None:
                return None
            return f"{'Ev' if mtid in (455, 456, 644) else 'Dep'} İY {L} {au}", False
        if mtid in (584, 585):
            if label not in ("Evet", "Hayır"):
                return None
            return f"{'Ev' if mtid == 584 else 'Dep'} En Az Bir Yarıyı Kazanır", label == "Hayır"
        if mtid == 592:
            if label not in ("Evet", "Hayır"):
                return None
            return "Dep Her İki Yarıyı Kazanır", label == "Hayır"
        if mtid in (586, 587):
            return f"{'Ev' if mtid == 586 else 'Dep'} En Çok Gol " + {"1.": "1Y", "2.": "2Y", "Eşit": "Eşit"}[label], False
        if mtid in (588, 594):  # winning margin: 'Ev. 3+', 'Dep. 1', '0'
            if label == "0":
                return "Fark 0", False
            side, n = label.split(". ")
            return f"Fark {'Ev' if side == 'Ev' else 'Dep'} {n}", False
        if mtid == 571:  # half-time / full-time correct score '1:0 / 2:1'
            if "+" in label:
                return None
            ht, ft = (x.strip().replace(":", "-") for x in label.split("/"))
            return f"İY Skor {ht} & Skor {ft}", False
        if mtid == 49:
            return label, False
        if mtid == 450:
            return f"İY {label}", False
        if mtid == 43:
            return label.replace(" Gol", "") + " Gol", False
        if mtid == 48:
            return {"1.Y": "En Çok Gol 1Y", "Eşit": "En Çok Gol Eşit", "2.Y": "En Çok Gol 2Y"}[label], False
        if mtid == 268 and sov is not None:
            return f"Hnd({int(round(float(sov))):+d}) {_RES[label]}", False
        if mtid == 291:
            return {"1": "İlk Gol Ev", "2": "İlk Gol Dep", "Olmaz": "İlk Gol Yok"}[label], False
        if mtid == 414:
            r, k = label.split(" & ")
            return f"MS {_RES[r.strip()]} & KG {k.strip()}", False
        if mtid == 416:
            r, k = label.split(" & ")
            return f"İY {_RES[r.strip()]} & İY KG {k.strip()}", False
        if mtid == 446:
            a, k = label.split("&")
            return f"2.5 {a.strip()} & KG {k.strip()}", False
        if mtid in (272, 342, 343, 459):
            line = {342: "1.5", 343: "2.5"}.get(mtid, L)
            if line is None:
                return None
            r, side = label.split(" & ")
            prefix = "İY " if mtid == 459 else "MS "
            half = "İY " if mtid == 459 else ""
            return f"{prefix}{_RES[r.strip()]} & {half}{line} {side.strip()}", False
        if mtid in (295, 296):
            if label not in ("Atar", "Atamaz"):
                return None
            team = "Ev" if mtid == 295 else "Dep"
            return f"{team} İki Yarıda Gol", label == "Atamaz"
        if mtid == 591:
            if label not in ("Evet", "Hayır"):
                return None
            return "Ev Her İki Yarıyı Kazanır", label == "Hayır"
    except (KeyError, ValueError, TypeError, IndexError):
        return None
    if mtid in (528, 529):
        side = "Alt" if mtid == 528 else "Üst"
        if market_name:
            # Live wire puts the line in MN, commonly leaving SOV=0: that is not a 0-goal line.
            caption = re.fullmatch(r"(?:Her )?İki Yarı ?da(?: da)? (\d+[.,]5) (Alt|Üst)", str(market_name).strip())
            if not caption or caption[2] != side:
                return None
            explicit = caption[1].replace(",", ".")
            if (L is not None and L != explicit) or (sov is not None and L is None and float(sov) != 0.0):
                return None
            L = explicit
        if L is None or label not in ("Evet", "Hayır"):
            return None
        return f"İY {L} {side} & 2Y {L} {side}", label == "Hayır"
    # Alt/Üst families: decide the scope from the market title.
    if au and "Alt/Üst" in title and " ve " not in title and "&" not in label:
        # Fixed-line markets carry the line in the title/label ("2,5 Gol Alt/Üst"); only
        # variable-line markets ("{{handicap}} Gol Alt/Üst") take it from SOV.
        line = L if "{{handicap}}" in title else label.split()[0].replace(",", ".")
        try:
            value = float(line)
        except (TypeError, ValueError):
            return None
        if value < 0 or abs(value % 1 - 0.5) > 1e-9:
            return None  # only half-goal lines settle as plain Alt/Üst
        line = f"{value:.1f}"
        if "Korner" in title or "Kart" in title:
            return None
        periods = {
            digit or ("1" if word.casefold() == "ilk" else "2")
            for digit, word in re.findall(r'\b([12])\s*\.\s*y(?:arı)?\b|\b(ilk|ikinci)\s+yarı\b',
                                          title.replace("İ", "i"), re.I)
        }
        if len(periods) > 1:
            return None
        scope = "İY " if periods == {"1"} else "2Y " if periods == {"2"} else ""
        team = "Ev " if title.startswith("Ev Sahibi") else ("Dep " if title.startswith("Deplasman") else "")
        if team and scope:
            return None  # team-half totals are not in the goal parser
        return f"{team}{scope}{line} {au}", False
    return None


def _decimal_odds(value: object) -> float | None:
    """Return an available finite decimal price without inventing a missing quote."""
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        return None
    try:
        odds = float(value)
    except (ValueError, OverflowError):
        return None
    return odds if math.isfinite(odds) and odds > 1.0 else None


def _market_open(row: object) -> bool:
    """Only an explicit provider open status is affirmative evidence."""
    return isinstance(row, dict) and type(row.get("MS")) is int and row["MS"] == 1


def parse_bulletin(payload: dict, defs: dict[int, dict] | None = None) -> list[NesineEvent]:
    """Football events (TYPE 1) with translated selections."""
    defs = defs or load_market_definitions()
    events = []
    for e in payload["sg"]["EA"]:
        if e.get("TYPE") != 1:
            continue
        ko = dt.datetime.fromtimestamp(e["ESD"] / 1000, tz=TSI)
        ev = NesineEvent(code=int(e["C"]), home=e.get("HN", ""), away=e.get("AN", ""), kickoff=ko, league_code=int(e.get("LC", 0)))
        for m in e.get("MA", []):
            if not _market_open(m):
                # MS = market status: 0 = closed / suspended on Nesine (not offered on the site) although the feed still
                # carries its last odds (20 Nov: Sumgayit - Sabah 2,5 Alt/Üst had MS 0 and still entered a coupon)
                continue
            mtid = int(m["MTID"])
            for oc in m.get("OCA", []):
                odds = _decimal_odds(oc.get("O")) if isinstance(oc, dict) else None
                if odds is None:
                    continue
                on_label = oc.get("ON")
                tr = translate(mtid, int(oc["N"]), m.get("SOV"), defs, outcome_name=on_label, market_name=m.get("MN"))
                title = defs.get(mtid, {}).get("title") or {777: "Maç Skoru", 779: "1. Yarı Skoru"}.get(mtid, str(mtid))
                if mtid in (528, 529) and isinstance(m.get("MN"), str) and m["MN"].strip():
                    title = m["MN"].strip()
                label = defs.get(mtid, {}).get("outcomes", {}).get(int(oc["N"])) or str(on_label or oc["N"])
                if tr is None:
                    ev.untranslated.append(f"{title}: {label}")
                    continue
                ev.selections.append(NesineSelection(mtid, title, label, tr[0], odds, tr[1], m.get("MBS")))
        events.append(ev)
    return events


def league_names(payload: dict) -> dict[int, str]:
    """Nesine league code -> name, when the bulletin carries a league list."""
    out = {}
    for lg in payload["sg"].get("LA", []) or []:
        code = lg.get("LID") or lg.get("LC") or lg.get("ID")
        name = lg.get("LN") or lg.get("N") or lg.get("NAME")
        if code is not None and name:
            out[int(code)] = str(name)
    return out


def market_overrounds(payload: dict, codes: set[int] | None = None, defs: dict[int, dict] | None = None) -> dict[str, dict]:
    """Average bookmaker margin (sum of 1/odds − 1) per market title, over complete outcome sets.

    `codes` restricts to the given event codes (e.g. today's matches).
    """
    defs = defs or load_market_definitions()
    acc: dict[str, list[float]] = {}
    for e in payload["sg"]["EA"]:
        if e.get("TYPE") != 1 or (codes is not None and int(e["C"]) not in codes):
            continue
        for m in e.get("MA", []):
            if not _market_open(m):
                continue
            d = defs.get(int(m["MTID"]))
            if not d or len(d["outcomes"]) < 2:
                continue
            prices: dict[int, float] = {}
            for oc in m.get("OCA", []):
                odds = _decimal_odds(oc.get("O")) if isinstance(oc, dict) else None
                if odds is None:
                    break
                try:
                    outcome = int(oc["N"])
                except (KeyError, ValueError, TypeError, OverflowError):
                    break
                if outcome in prices or outcome not in d["outcomes"]:
                    break
                prices[outcome] = odds
            else:
                if prices.keys() == d["outcomes"].keys():
                    margin = sum(1.0 / odds for odds in prices.values()) - 1.0
                    acc.setdefault(d["title"].replace("{{handicap}}", "X"), []).append(margin)
    return {k: {"n": len(v), "margin": sum(v) / len(v)} for k, v in acc.items()}


def _score_integer(value: object) -> int | None:
    """Accept explicit nonnegative integers, not nulls, booleans or rounded values."""
    if type(value) is int:
        return value if value >= 0 else None
    if isinstance(value, str) and re.fullmatch(r"[0-9]+", value.strip()):
        try:
            return int(value)
        except ValueError:
            pass
    return None


def finished_score_pairs(match: dict) -> tuple[tuple[int, int] | None, tuple[int, int] | None]:
    """Return independent explicit HT and regulation scores from a finished fixture."""
    status, scores = match.get("ST"), match.get("ES")
    if not isinstance(status, str) or status not in FINISHED or not isinstance(scores, (list, tuple)):
        return None, None
    sc: dict[int, tuple[int, int] | None] = {}
    for e in scores:
        if not isinstance(e, dict) or (kind := _score_integer(e.get("T"))) not in (1, 2, 3):
            continue
        home, away = _score_integer(e.get("H")), _score_integer(e.get("A"))
        pair = (home, away) if home is not None and away is not None else None
        # Reject disagreement, including a malformed duplicate of an otherwise valid score.
        sc[kind] = None if kind in sc and sc[kind] != pair else pair
    if status == "MS" and sc.get(3) is not None and sc.get(1) is not None and sc[1] != sc[3]:
        return sc.get(2), None
    return sc.get(2), sc.get(3, sc.get(1) if status == "MS" else None)


def confirmed_result_scores(result: dict | None) -> tuple[tuple[int, int], tuple[int, int]] | None:
    """Validate a canonical Nesine result before using it in any metric."""
    if not isinstance(result, dict) or result.get("completed") is not True or result.get("result_conflict"):
        return None
    status = result.get("status")
    if status is not None and (not isinstance(status, str) or status not in FINISHED):
        return None
    ht, ft = result.get("ht"), result.get("ft90")
    if (not all(isinstance(x, (list, tuple)) and len(x) == 2 for x in (ht, ft))
            or not all(type(g) is int and g >= 0 for g in (*ht, *ft))
            or any(h > f for h, f in zip(ht, ft))):
        return None
    return tuple(ht), tuple(ft)


def _merge_score_result(previous: dict | None, incoming: dict) -> dict:
    """Keep genuine conflicts unresolved, independent of fetch order or repetitions."""
    if previous is None:
        return incoming
    prior = confirmed_result_scores(previous)
    current = confirmed_result_scores(incoming)
    def regulation(record, scores):
        value = record.get("ft90")
        if scores is not None:
            return scores[1]
        if (record.get("regulation_verified") is True and isinstance(value, (list, tuple))
                and len(value) == 2 and all(type(goal) is int and goal >= 0 for goal in value)):
            return tuple(value)
        return None

    prior_ft, current_ft = regulation(previous, prior), regulation(incoming, current)
    from quantfoot.data.fixture_time import fixture_result_names, recorded_kickoff
    old_ko, new_ko = recorded_kickoff(previous), recorded_kickoff(incoming)
    names = {side: [fixture_result_names(r, side) for r in (previous, incoming)] for side in ("home", "away")}
    wrong_teams = any(a and b and {x.casefold() for x in a}.isdisjoint(x.casefold() for x in b) for a, b in names.values())
    wrong_fixture = wrong_teams or (old_ko and new_ko and old_ko != new_ko)
    if (wrong_fixture or previous.get("result_conflict") or incoming.get("result_conflict")
            or (prior_ft is not None and current_ft is not None and prior_ft != current_ft)
            or (prior and current and prior != current)):
        return {"completed": False, "status": "çelişkili", "result_conflict": True}
    if prior and current:
        # Identical regulation scores can coexist with different final-state labels.
        # The stricter state prevents whole-match stats leaking extra time into 90' grading.
        rank = {"MS": 0, "UZT": 1, "PEN": 2}
        best = max((previous, incoming), key=lambda r: rank.get(r.get("status"), -1))
        other = incoming if best is previous else previous
        merged = dict(best)
        for field in ("home", "away", "kickoff_iso"):
            if field not in merged and field in other:
                merged[field] = other[field]
        for side, (earlier, later) in names.items():
            alternates = [n for n in dict.fromkeys((*earlier, *later)) if n != merged.get(side)]
            if alternates:
                merged[f"{side}_aliases"] = alternates
        dates = sorted(set(previous.get("fixture_dates") or []) | set(incoming.get("fixture_dates") or []))
        if dates:
            merged["fixture_dates"] = dates
        return merged
    if prior or (prior_ft is not None and current_ft is None):
        return previous
    return incoming


def _result_fixture(row: dict) -> dict:
    from quantfoot.data.fixture_time import fixture_time

    evidence = {}
    for side, keys in (("home", ("HT", "HTTR", "HN")), ("away", ("AT", "ATTR", "AN"))):
        labels = list(dict.fromkeys(row[k].strip() for k in keys if isinstance(row.get(k), str) and row[k].strip()))
        if labels:
            evidence[side] = labels[0]
            if len(labels) > 1:
                evidence[f"{side}_aliases"] = labels[1:]
    clocks = [row[k] for k in ("matchDate", "MD") if row.get(k) not in (None, "")]
    times = {stamp for value in clocks if (stamp := fixture_time(value)) is not None}
    if (millis := _score_integer(row.get("ESD"))) is not None and millis > 10**11:
        try:
            times.add(dt.datetime.fromtimestamp(millis / 1000, tz=dt.timezone.utc))
        except (ValueError, OSError, OverflowError):
            pass
    if len(times) > 1 or (clocks and not times):
        return {**evidence, "result_conflict": True}
    if times:
        evidence["kickoff_iso"] = min(times).astimezone(TSI).isoformat()
    return evidence


def parse_results(payload: dict) -> dict[int, dict]:
    """Nesine event code -> {'completed', 'status', 'ht', 'ft90'} from the live-score feed.

    Score types: 2 = half time, 3 = 90 minutes (what Nesine settles on), 1 = final incl. extra time.
    Invalid or contradictory score records leave that match ungraded, without aborting the day.
    """
    out: dict[int, dict] = {}
    rows = payload.get("d")
    if not isinstance(rows, (list, tuple)):
        return out
    for m in rows:
        if not isinstance(m, dict) or (code := _score_integer(m.get("C"))) is None:
            continue
        status = m.get("ST")
        rec = {"completed": False, "status": status, **_result_fixture(m)}
        ht, ft90 = finished_score_pairs(m)
        if not rec.get("result_conflict") and ft90 is not None:
            half_absent = not any(isinstance(entry, dict) and _score_integer(entry.get("T")) == 2
                                  for entry in m.get("ES", ()))
            if ht is None and half_absent:
                # Preserve the 90-minute score for markets not needing halftime, without
                # changing the older full-score consumers' meaning of "completed".
                rec.update(regulation_verified=True, ht=None, ft90=list(ft90))
            elif ht is not None and all(h <= f for h, f in zip(ht, ft90)):
                rec.update(completed=True, ht=list(ht), ft90=list(ft90))
        out[code] = _merge_score_result(out.get(code), rec)
    return out


def fetch_results(dates: list[str], timeout: float = 30.0, *, strict: bool = False) -> dict[int, dict]:
    """Finished football matches of the given calendar dates (YYYY-MM-DD), keyed by Nesine event code."""
    out: dict[int, dict] = {}
    for d in dates:
        try:
            r = requests.get(RESULTS_URL, params={"sportType": 1, "date": d}, timeout=timeout,
                             headers={"User-Agent": "Mozilla/5.0"})
            r.raise_for_status()
            payload = r.json()
            if not isinstance(payload, dict) or not isinstance(payload.get("d"), list):
                raise ValueError("Beklenmeyen Nesine yanıtı")
            for code, result in parse_results(payload).items():
                out[code] = _merge_score_result(out.get(code), {**result, "fixture_dates": [d]})
        except (requests.RequestException, ValueError, TypeError) as exc:
            if strict:
                raise RuntimeError(f"{d} Nesine sonuçları alınamadı: {exc}") from exc
    return out
