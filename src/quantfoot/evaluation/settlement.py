"""Result fetching and bet settlement shared by the daily pipeline and the bet ledger.

Settlement reuses the exact selection parser used for pricing (`goal_markets.goal_event_mask`,
and for corners/cards `corners_cards` event masks) on a one-state distribution, so a market
can never be priced one way and settled another.
Bets settle on the 90-minute score: ESPN period line scores give HT = 1st period and
90' = 1st + 2nd period, so extra time and penalties are excluded.
Corner and card markets are settled only when a source actually reports the counts
(ESPN boxscore or local football-data.co.uk season CSVs). Missing
stats stay unknown (None); they are never assumed to be zero.
"""

from __future__ import annotations

import csv
import datetime as dt
from enum import Enum
import logging
import math
import re
from pathlib import Path

import numpy as np
import requests

from quantfoot.data.ad_anahtari import sikisik_anahtar
from quantfoot.data.arsiv import espn_completed_phase, espn_score_status
from quantfoot.data.disabled_sources import is_fotmob
from quantfoot.data.espn_goal_timeline import check_half_score
from quantfoot.data.fixture_time import LONDON, fixture_time, football_data_kickoff, recorded_kickoff, result_matches_fixture
from quantfoot.markets.corners_cards import CardDistribution, CornerDistribution
from quantfoot.markets.goal_markets import goal_probability

log = logging.getLogger(__name__)

ESPN_SUMMARY = "https://site.api.espn.com/apis/site/v2/sports/soccer/{slug}/summary"
ROOT = Path(__file__).resolve().parents[3]
FD_SEASON = ROOT / "data" / "global_odds" / "latest" / "season_2627"
ESPN_TEAM_COUNTS = {"totalShots": "shots", "shotsOnTarget": "shots_on_target",
                    "totalPasses": "total_passes", "accuratePasses": "accurate_passes"}
_ESPN_STAT = {"wonCorners": "corners", "yellowCards": "yellows", "redCards": "reds", **ESPN_TEAM_COUNTS}
_IY_CORNER = re.compile(r"^İY Korner (\d+\.5) (Üst|Alt)$")
_RED_ONLY = re.compile(r"(?:(Ev|Dep) )?Kırmızı Kart (Var|Yok)")
_STAT_KEYS = ("corners", "corners_ht", "yellows", "reds")
_LINE = r"([+-]?\d{1,2}(?:[.,]\d{1,2})?)"
_AH = re.compile(rf"(?:(?:AH|Asya Handikabı)\s+)?(Ev|Dep)\s+{_LINE}", re.IGNORECASE)
_DNB = re.compile(r"(?:DNB|Beraberlikte İade)\s+(Ev|Dep|1|2)", re.IGNORECASE)
_ASIAN_TOTAL = re.compile(rf"(?:(Asya)\s+)?{_LINE}\s+(Üst|Alt)", re.IGNORECASE)
_UNSETTLED = {"ABD", "CANC", "PST", "SUSP", "AWD", "WO", "VOID", "İPT", "TATİL", "LIVE", "KSL.",
              "STATUS_IN_PROGRESS", "STATUS_SCHEDULED", "STATUS_POSTPONED", "STATUS_CANCELED",
              "STATUS_ABANDONED", "STATUS_SUSPENDED", "STATUS_FORFEIT", "STATUS_AWARDED",
              "STATUS_WALKOVER", "STATUS_CANCELLED", "ABANDONED", "POSTPONED", "CANCELED",
              "CANCELLED", "SUSPENDED", "FORFEIT", "FORFEITED", "AWARDED", "WALKOVER"}


def _unwrap(name: str) -> tuple[str, bool]:
    if name.startswith("DEĞİL(") and name.endswith(")"):
        return name[len("DEĞİL("):-1], True
    return name, False


def _pair(value) -> tuple[int, int] | None:
    if not isinstance(value, (list, tuple, np.ndarray)) or (isinstance(value, np.ndarray) and value.ndim != 1) or len(value) != 2:
        return None
    counts = []
    for item in value:
        if isinstance(item, str) and re.fullmatch(r"[0-9]+", item.strip()):
            try:
                item = int(item)
            except ValueError:
                return None
        if isinstance(item, (bool, np.bool_)) or not isinstance(item, (int, np.integer)) or item < 0:
            return None
        counts.append(int(item))
    return counts[0], counts[1]


def stats_from(res: dict | None, **override) -> dict:
    """Collect corner/card counts from a result dict and/or explicit kwargs (None means missing)."""
    res = res or {}
    out = {}
    for key in _STAT_KEYS:
        raw = override[key] if key in override and override[key] is not None else res.get(key)
        out[key] = _pair(raw)
    return out


class BetResult(str, Enum):
    """Economic result for one unit of stake, separate from binary prediction accuracy."""

    WIN = "win"
    HALF_WIN = "half_win"
    PUSH = "push"
    HALF_LOSS = "half_loss"
    LOSS = "loss"

    @property
    def binary(self) -> bool | None:
        return True if self is BetResult.WIN else False if self is BetResult.LOSS else None

    def gross_return(self, odds: float | None) -> float | None:
        if self is BetResult.PUSH:
            return 1.0
        if self is BetResult.LOSS:
            return 0.0
        if self is BetResult.HALF_LOSS:
            return 0.5
        price = decimal_odds(odds)
        if price is None:
            return None
        return price if self is BetResult.WIN else (price + 1.0) / 2.0

    def net_return(self, odds: float | None) -> float | None:
        gross = self.gross_return(odds)
        return gross - 1.0 if gross is not None else None


def decimal_odds(value) -> float | None:
    if isinstance(value, (bool, np.bool_)):
        return None
    try:
        odds = float(str(value).replace(",", "."))
    except (TypeError, ValueError):
        return None
    return odds if math.isfinite(odds) and odds > 1.0 else None


def _quarter(line: str) -> int | None:
    q = float(line.replace(",", ".")) * 4
    return int(q) if q.is_integer() else None


def _stake_market(name: str) -> tuple[str, int, int] | None:
    """Return (type, selection-side sign, signed line in quarters); do not round invalid lines."""
    name = " ".join(name.split())
    if m := _DNB.fullmatch(name):
        return "handicap", 1 if m[1].lower() in {"ev", "1"} else -1, 0
    if (m := _AH.fullmatch(name)) and (q := _quarter(m[2])) is not None:
        return "handicap", 1 if m[1].lower() == "ev" else -1, q
    if (m := _ASIAN_TOTAL.fullmatch(name)) and (q := _quarter(m[2])) is not None and q >= 0:
        if m[1] or q % 4 != 2:  # 2.5 and other ordinary half-goal lines keep the binary path
            return "total", 1 if m[3].lower() == "üst" else -1, q
    return None


def stake_sensitive_market(name: str) -> bool:
    """Whether this label belongs to explicit Asian/DNB accounting rather than plain hit-rate scoring."""
    return _stake_market(name) is not None


def settle_bet(name: str, ht, ft90, *, stats: dict | None = None) -> BetResult | None:
    """Grade an unambiguous 90-minute selection including quarter-lines and stake refunds."""
    core = " ".join((name or "").split())
    ft, half = _pair(ft90), _pair(ht)
    if ft is None or (ht is not None and half is None) or (half and any(h > f for h, f in zip(half, ft))):
        return None
    parsed = _stake_market(core)
    if parsed:
        kind, sign, q = parsed
        # For AH the line is relative to the SELECTED team (not always the home team).
        margin = (sign * (ft[0] - ft[1]) * 4 + q if kind == "handicap"
                  else sign * (sum(ft) * 4 - q))
        def sign(value: int) -> int:
            return (value > 0) - (value < 0)

        grade = sign(margin - 1) + sign(margin + 1) if q % 2 else 2 * sign(margin)
        return {2: BetResult.WIN, 1: BetResult.HALF_WIN, 0: BetResult.PUSH,
                -1: BetResult.HALF_LOSS, -2: BetResult.LOSS}[grade]
    win = settle_selection(core, half, ft, stats=stats)
    return BetResult.WIN if win is True else BetResult.LOSS if win is False else None


def settle_result(name: str, result: dict | None) -> BetResult | None:
    """Use only an explicitly completed, non-conflicting result with an actual 90-minute score."""
    if (not result or result.get("completed") is not True or result.get("result_conflict")
            or is_fotmob(result.get("result_source")) or is_fotmob(result.get("source"))):
        return None
    if str(result.get("status") or "").upper() in _UNSETTLED:
        return None
    stats = None if is_fotmob(result.get("stats_source")) else result
    return settle_bet(name, result.get("ht"), result.get("ft90"), stats=stats)


def accumulator_return(legs: list[tuple[BetResult | None, float | None]], expected: int,
                       *, quoted_total: float | None = None) -> float | None:
    """Gross per unit for a standard accumulator, not a system ticket or confirmed cash payout."""
    if any(result is BetResult.LOSS for result, _ in legs):
        return 0.0
    if not legs or len(legs) != expected or any(result is None for result, _ in legs):
        return None
    if all(result is BetResult.WIN for result, _ in legs) and (quoted := decimal_odds(quoted_total)) is not None:
        return quoted
    factors = [result.gross_return(odds) for result, odds in legs]
    return math.prod(factors) if all(f is not None for f in factors) else None


def money_amount(value) -> float | None:
    """Non-negative, finite amount from a receipt field; blank is not zero."""
    if isinstance(value, (bool, np.bool_)):
        return None
    try:
        amount = float(str(value).replace(",", "."))
    except (ValueError, TypeError):
        return None
    return amount if math.isfinite(amount) and amount >= 0 else None


def receipt_status(value: str | None) -> str | None:
    key = (value or "").strip().casefold().replace("i̇", "i").replace("ı", "i")
    for status, choices in {
        "win": {"kazandi", "tuttu"}, "loss": {"kaybetti", "yatti"},
        "refund": {"iade", "iptal", "void"}, "open": {"bekliyor", "açik", "open", "pending"},
        "partial": {"yarim kazanç", "yarim kayip", "kismi iade", "kismi sonuç", "partial"},
    }.items():
        if key in choices:
            return status
    return None


def recorded_coupon_payout(rows: list[dict]) -> tuple[str, float, float] | None:
    """Amounts supported by a consistent receipt, not by multiplying the original odds."""
    states = {receipt_status(r.get("coupon_screen")) for r in rows if (r.get("coupon_screen") or "").strip()}
    def values(key):
        return {money_amount(value) for r in rows if (value := r.get(key)) is not None and str(value).strip()}

    stakes = values("stake_tl")
    payments = values("payout_tl")
    if len(states) != 1 or len(stakes) != 1 or len(payments) > 1 or None in stakes or None in payments:
        return None
    state, stake = next(iter(states)), next(iter(stakes))
    pay = next(iter(payments), None)
    if stake <= 0:
        return None
    if state == "loss" and pay in (None, 0.0):
        return state, stake, 0.0
    if pay is None:
        return None
    if ((state in {"win", "partial"} and pay > 0)
            or (state == "refund" and math.isclose(pay, stake, rel_tol=0.0, abs_tol=.01))):
        return state, stake, pay
    return None


def is_known_selection(name: str) -> bool:
    """True if the name is a goal, corner, or card market this module can settle (when stats exist)."""
    core, _ = _unwrap(name or "")
    if not core:
        return False
    if _stake_market(name or ""):
        return True
    if _IY_CORNER.fullmatch(core) or core.startswith("İlk Korner"):
        return True
    try:
        CornerDistribution(np.ones((2, 2)) / 4).event_mask(core)
        return True
    except KeyError:
        pass
    try:
        CardDistribution(np.ones((2, 2, 2, 2)) / 16).event_mask(core)
        return True
    except KeyError:
        pass
    try:
        return settle_selection(core, (0, 0), (0, 0)) is not None
    except (ValueError, KeyError, IndexError):
        return False


def _settle_corner(name: str, corners: tuple[int, int] | None, corners_ht: tuple[int, int] | None) -> bool | None:
    iy = _IY_CORNER.fullmatch(name)
    if iy:
        if corners_ht is None:
            return None
        total = corners_ht[0] + corners_ht[1]
        line, side = float(iy.group(1)), iy.group(2)
        return total > line if side == "Üst" else total < line
    if name == "İlk Korner Yok":
        if corners is None:
            return None
        return corners[0] + corners[1] == 0
    if name.startswith("İlk Korner"):
        return None  # first-corner side cannot be read from totals
    if corners is None:
        return None
    h, a = corners
    pmf = np.zeros((h + 1, a + 1))
    pmf[h, a] = 1.0
    try:
        return bool(CornerDistribution(pmf).event_mask(name)[h, a])
    except KeyError:
        return None


def _settle_card(name: str, yellows: tuple[int, int] | None, reds: tuple[int, int] | None) -> bool | None:
    if (red_market := _RED_ONLY.fullmatch(name)) is not None:
        if reds is None:
            return None
        side, direction = red_market.groups()
        count = reds[0] if side == "Ev" else reds[1] if side == "Dep" else sum(reds)
        return (count > 0) == (direction == "Var")
    if yellows is None or reds is None:
        return None
    yh, ya = yellows
    rh, ra = reds
    pmf = np.zeros((yh + 1, ya + 1, rh + 1, ra + 1))
    pmf[yh, ya, rh, ra] = 1.0
    try:
        return bool(CardDistribution(pmf).event_mask(name)[yh, ya, rh, ra])
    except KeyError:
        return None


def needs_halftime_score(name: str) -> bool:
    """Identify canonical markets whose outcome cannot be determined from FT alone."""
    normalized = name.upper().replace("İ", "I").replace("̇", "")
    return bool(re.search(r"\b(?:IY|1Y|2Y|HT|HTFT)\b|YARI|KGKG|EN ÇOK GOL", normalized))


def settle_selection(
    name: str,
    ht: tuple[int, int] | None,
    ft90: tuple[int, int],
    corners=None,
    corners_ht=None,
    yellows=None,
    reds=None,
    stats: dict | None = None,
) -> bool | None:
    """Grade a verified regulation result. Missing HT is not a 0–0 half."""
    core, neg = _unwrap(name)
    if any(_stake_market(part) for part in re.split(r"\s*&\s*|\s+ve\s+", core)):
        return None  # caller needs the typed financial outcome, not a boolean substitute
    if core == "KGKG":
        core = "İki Yarıda KG Var"
    ft, half = _pair(ft90), _pair(ht)
    if ft is None or (ht is not None and half is None):
        return None
    if half is not None and any(i > f for i, f in zip(half, ft)):
        raise ValueError(f"İY skoru maç sonu skorunu aşamaz: İY {ht}, MS {ft90}")
    status = str((stats or {}).get("status") or "").strip().upper()
    if (stats or {}).get("result_conflict") or status in _UNSETTLED:
        return None
    if ((status in ("UZT", "AP", "AFTER PENALTIES", "AFTER PENALTY SHOOTOUT") or espn_score_status(status) in ("AET", "PEN"))
            and (stats or {}).get("stats_regulation") is not True):
        stats = {**stats, "corners": None, "yellows": None, "reds": None}
        corners = yellows = reds = None
    st = stats_from(stats, corners=corners, corners_ht=corners_ht, yellows=yellows, reds=reds)
    if (st["corners"] is not None and st["corners_ht"] is not None
            and any(h > f for h, f in zip(st["corners_ht"], st["corners"], strict=True))):
        # The published total and split cannot describe the same fixture. Do not guess which is wrong.
        st["corners"] = st["corners_ht"] = None
    if core in ("İlk Gol Ev", "İlk Gol Dep", "İlk Gol Yok"):
        if core == "İlk Gol Yok":
            won = sum(ft) == 0
        elif sum(ft) == 0:
            won = False
        elif (ft[0] > 0) != (ft[1] > 0):
            won = core.endswith("Ev" if ft[0] > 0 else "Dep")
        elif half and (half[0] > 0) != (half[1] > 0):
            won = core.endswith("Ev" if half[0] > 0 else "Dep")
        else:
            return None
        return (not won) if neg else won
    if "Korner" in core or "Kart" in core:
        won = _settle_corner(core, st["corners"], st["corners_ht"])
        if won is None:
            won = _settle_card(core, st["yellows"], st["reds"])
        return (not won if neg else won) if won is not None else None
    if half is None and needs_halftime_score(core):
        return None
    # FT-only markets depend on team totals, not the partition between halves.
    # Use a singleton score event represented as the FT score when HT is absent.
    h1, a1 = half if half is not None else (0, 0)
    h2, a2 = ft[0] - h1, ft[1] - a1
    g = max(h1, a1, h2, a2) + 1
    if g > 30:  # refuse impossible/garbled score scales before allocating a 4D grid
        return None
    joint = np.zeros((g, g, g, g))
    joint[h1, a1, h2, a2] = 1.0
    try:
        won = goal_probability(core, joint) > 0.5
        return (not won) if neg else won
    except KeyError:
        return None


def parse_espn_boxscore(payload: dict) -> dict:
    """Extract paired team totals from an ESPN summary payload."""
    teams = ((payload or {}).get("boxscore") or {}).get("teams") or []
    sides: dict[str, dict[str, set[int]]] = {"home": {}, "away": {}}
    if not isinstance(teams, list):
        return {}
    for team in teams:
        if not isinstance(team, dict) or team.get("homeAway") not in ("home", "away"):
            continue
        vals = sides[team["homeAway"]]
        statistics = team.get("statistics")
        if not isinstance(statistics, list):
            continue
        for stat in statistics:
            if not isinstance(stat, dict) or not isinstance(stat.get("name"), str):
                continue
            key = _ESPN_STAT.get(stat["name"])
            if not key:
                continue
            raw = stat.get("displayValue")
            if raw is None:
                raw = stat.get("value")
            if (count := _espn_count(raw)) is not None:
                vals.setdefault(key, set()).add(count)
    out: dict = {}
    for key in _ESPN_STAT.values():
        home, away = (sides[side].get(key, set()) for side in ("home", "away"))
        if len(home) == len(away) == 1:
            out[key] = [next(iter(home)), next(iter(away))]
    if out:
        out["stats_source"] = "espn"
    return out


def merge_stats(target: dict, source: dict | None) -> dict:
    """Copy missing corner/card counts onto ``target`` without touching scores."""
    if not source or any(is_fotmob(source.get(k)) for k in ("stats_source", "result_source", "source")):
        return target
    for key in _STAT_KEYS:
        pair = _pair(source.get(key))
        if _pair(target.get(key)) is None and pair is not None:
            target[key] = list(pair)
    if target.get("stats_source") is None and source.get("stats_source"):
        target["stats_source"] = source["stats_source"]
    return target


def _espn_count(value) -> int | None:
    # ESPN's numeric value can be an integral float. Never round, default, or accept booleans.
    if type(value) is float and math.isfinite(value) and value.is_integer():
        value = int(value)
    pair = _pair((value, 0))
    return pair[0] if pair else None


def _espn_regulation_periods(side: dict, phase: str) -> tuple[int | None, int | None]:
    rows = side.get("linescores")
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        return None, None
    if any("period" in row for row in rows):
        lookup: dict[int, dict] = {}
        for row in rows:
            period = _espn_count(row.get("period"))
            if not period or period in lookup:
                return None, None
            lookup[period] = row
        rows = [lookup.get(1, {}), lookup.get(2, {})]
    elif phase == "FT" and len(rows) > 2:
        return None, None  # an unlabelled third period contradicts ordinary regulation FT

    def read(row: dict) -> int | None:
        raw = [row[key] for key in ("displayValue", "value") if row.get(key) is not None]
        scores = [_espn_count(value) for value in raw]
        return scores[0] if scores and scores[0] is not None and len(set(scores)) == 1 else None

    return (read(rows[0]) if rows else None, read(rows[1]) if len(rows) > 1 else None)


def parse_espn_score_evidence(data: dict, event_id: str | None = None) -> dict:
    """Read ESPN regulation evidence, separating HT uncertainty from FT uncertainty."""
    rec: dict = {"completed": False, "status": None}
    header = data.get("header") if isinstance(data, dict) else None
    if not isinstance(header, dict):
        return rec
    competitions = header.get("competitions")
    if not isinstance(competitions, list) or len(competitions) != 1 or not isinstance(competitions[0], dict):
        return rec
    comp = competitions[0]
    ids = {str(obj["id"]) for obj in (header, comp) if obj.get("id") is not None}
    if event_id is not None and ids - {str(event_id)}:
        return rec
    if len(ids) == 1 and (observed_id := next(iter(ids))).isdigit():
        rec["espn_event_id"] = observed_id
    status = comp.get("status")
    st = status.get("type") if isinstance(status, dict) else None
    if not isinstance(st, dict):
        return rec
    phase = espn_completed_phase(st)
    rec["status"] = phase or st.get("name") or st.get("detail")
    if phase is None or comp.get("wasSuspended") is True:
        return rec
    competitors = comp.get("competitors")
    if not isinstance(competitors, list) or len(competitors) != 2:
        return rec
    sides = {side.get("homeAway"): side for side in competitors if isinstance(side, dict)}
    if set(sides) != {"home", "away"}:
        return rec
    h, a = sides["home"], sides["away"]
    if (kickoff := fixture_time(comp.get("date") or header.get("date"))) is not None:
        rec["kickoff_iso"] = kickoff.isoformat()
    for side, record in (("home", h), ("away", a)):
        team = record.get("team")
        if not isinstance(team, dict):
            continue
        names = list(dict.fromkeys(team[k].strip() for k in ("displayName", "name", "shortDisplayName")
                                   if isinstance(team.get(k), str) and team[k].strip()))
        if names:
            rec[side], rec[side + "_aliases"] = names[0], names[1:]
    h1, h2 = _espn_regulation_periods(h, phase)
    a1, a2 = _espn_regulation_periods(a, phase)
    half = _pair((h1, a1))
    by_period = (h1 + h2, a1 + a2) if None not in (h1, h2, a1, a2) else None
    totals = _pair((_espn_count(h.get("score")), _espn_count(a.get("score")))) if phase == "FT" else None
    if by_period is not None and totals is not None and by_period != totals:
        rec["result_conflict"] = True
        return rec
    ft = by_period or totals
    if ft is None:
        return rec
    if half is not None and any(x > y for x, y in zip(half, ft)):
        rec["result_conflict"] = True
        return rec
    evidence = check_half_score(data, comp, sides, half, ft)
    if evidence == "ft_conflict":
        rec["result_conflict"] = True
        return rec
    if evidence in {"ht_conflict", "unverified_zero"}:
        half = None
    rec.update(completed=True, ht=list(half) if half is not None else None, ft90=list(ft), ht_evidence=evidence)
    if phase == "FT":
        rec.update(parse_espn_boxscore(data))
        from quantfoot.data.espn_prior_features import read_completed_features

        if features := read_completed_features(data, competitors, rec.get("shots")):
            rec["prior_performance"] = features
    return rec


def fetch_espn_result(event_id: str, slug: str | None = None, timeout: float = 15.0) -> dict:
    """Fetch explicit regulation score evidence, and FT-only boxscore counts."""
    rec: dict = {"completed": False, "status": None}
    if not str(event_id).isdigit():
        rec["status"] = "ESPN dışı maç (manuel sonuç gerekli)"
        return rec
    for s in dict.fromkeys(x for x in (slug, "all") if x):
        try:
            r = requests.get(ESPN_SUMMARY.format(slug=s), params={"event": event_id}, timeout=timeout)
            if r.status_code != 200:
                continue
            result = parse_espn_score_evidence(r.json(), event_id)
            if result.get("prior_performance"):
                result["prior_performance_seen_utc"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
                result["prior_performance_event_id"] = str(event_id)
            if (result.get("completed") or result.get("result_conflict")
                    or result.get("status") not in (None, "FT", "AET", "PEN")):
                return result  # never override a known non-final or contradictory status
            if result.get("status") is not None:
                rec = result  # keep terminal phase if neither endpoint supplies usable scores
        except (requests.RequestException, ValueError, TypeError, AttributeError, KeyError, IndexError) as exc:
            if rec["status"] is None or str(rec["status"]).startswith("hata:"):
                rec["status"] = f"hata: {exc}"
    return rec


def _norm_team(name: str) -> str:
    # Aksanlı/aksansız yazım aynı anahtarı vermeli ("Beşiktaş" == "Besiktas"); eski hâli ş/ç/ı'yı siliyordu.
    return sikisik_anahtar(name)


def _fd_date(value: str) -> dt.date | None:
    text = (value or "").strip()
    for fmt in ("%d/%m/%Y", "%d/%m/%y"):
        try:
            return dt.datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    return None


def football_data_stats(
    home: str,
    away: str,
    day: dt.date | str,
    *,
    data_dir: Path | None = None,
) -> dict | None:
    """Look up HC/AC/HY/AY/HR/AR in local football-data season CSVs. None if not uniquely matched."""
    if isinstance(day, str):
        day = dt.date.fromisoformat(day)
    folder = data_dir or FD_SEASON
    if not folder.exists():
        return None
    h_key, a_key = _norm_team(home), _norm_team(away)
    if not h_key or not a_key:
        return None
    hits: list[dict] = []
    for path in sorted(folder.glob("*.csv")):
        try:
            with path.open(encoding="utf-8-sig", newline="") as fh:
                for row in csv.DictReader(fh):
                    if _fd_date(row.get("Date") or "") != day:
                        continue
                    if _norm_team(row.get("HomeTeam") or row.get("Home") or "") != h_key:
                        continue
                    if _norm_team(row.get("AwayTeam") or row.get("Away") or "") != a_key:
                        continue
                    hits.append(row)
        except OSError:
            continue
    if len(hits) != 1:
        return None
    row = hits[0]
    out = {}
    for key, codes in {"corners": ("HC", "AC"), "yellows": ("HY", "AY"), "reds": ("HR", "AR")}.items():
        if (counts := _pair([row.get(k) for k in codes])) is not None:
            out[key] = list(counts)
    if out:
        ft = _pair([row.get("FTHG"), row.get("FTAG")])
        ht = _pair([row.get("HTHG"), row.get("HTAG")])
        kickoff = football_data_kickoff(row.get("Date") or "", row.get("Time") or "")
        return {**out, "stats_source": "football-data", "status": "FT", "completed": ft is not None,
                "ft90": ft, "ht": ht, "home": home, "away": away, "fixture_dates": [day.isoformat()],
                **({"kickoff_utc": kickoff.isoformat()} if kickoff else {})}
    return None


def enrich_results_stats(
    results: dict,
    matches: list[dict],
    *,
    fetch_espn=fetch_espn_result,
    fd_lookup=football_data_stats,
) -> int:
    """Fill missing corner/card stats on already-scored results. Returns how many records gained stats.

    ``matches`` items: ``{code, home, away, date, espn_id?}``. Scores are not overwritten.
    Fetchers are injectable so tests never hit the network.
    """
    filled = 0
    by_code = {str(item["code"]): item for item in matches if item.get("code") is not None}
    stats_fields = ("corners", "yellows", "reds")

    def compatible(info, rec, source):
        if not isinstance(source, dict) or source.get("completed") is not True or source.get("result_conflict"):
            return False
        if not result_matches_fixture({**info, "tarih": info.get("date")}, source, require_evidence=True):
            return False
        phase = espn_score_status(source.get("status"))
        status = rec.get("status")
        prior_phase = "FT" if status in (None, "MS") else espn_score_status(status)
        # Only 90-minute boxscores are supported here.
        if phase != "FT" or prior_phase != "FT":
            return False
        ht, extra_ht = _pair(rec.get("ht")), _pair(source.get("ht"))
        ft = _pair(rec.get("ft90"))
        return bool(ft is not None and ft == _pair(source.get("ft90")) and (ht is None or extra_ht in (None, ht)))

    for code, rec in list(results.items()):
        if not rec.get("completed") or rec.get("result_conflict"):
            continue
        before = tuple(_pair(rec.get(k)) for k in stats_fields)
        if all(pair is not None for pair in before):
            continue
        info = by_code.get(str(code), {})
        if info.get("espn_id") and fetch_espn is not None:
            try:
                source = fetch_espn(str(info["espn_id"]))
                if compatible(info, rec, source):
                    merge_stats(rec, source)
            except (OSError, ValueError, TypeError, RuntimeError, requests.RequestException) as exc:
                log.warning("%s korner/kart istatistiği ESPN'den alınamadı: %s", code, exc)
        if any(_pair(rec.get(k)) is None for k in stats_fields) and all(info.get(k) for k in ("home", "away", "date")):
            try:
                kickoff = recorded_kickoff(info)
                lookup_day = kickoff.astimezone(LONDON).date().isoformat() if kickoff else info["date"]
                source = fd_lookup(info["home"], info["away"], lookup_day)
                if compatible(info, rec, source):
                    merge_stats(rec, source)
            except (OSError, ValueError, TypeError, RuntimeError) as exc:
                log.warning("%s korner/kart istatistiği football-data'dan alınamadı: %s", code, exc)
        filled += tuple(_pair(rec.get(k)) for k in stats_fields) != before
    return filled
