"""Adapter for `oladeeayo/open-matchday` (100+ leagues daily CSVs: results, fixtures, odds, shots, corners, cards).

Pure-Python stdlib implementation (no numpy/pandas/requests required).
Provides:
1. SSRF-safe GitHub raw/API fetcher strictly allowlisted to `oladeeayo/open-matchday`.
2. Parsers for `results_<season>.csv`, `fixtures_<season>.csv`, `odds_fixtures_<season>.csv`,
   and `odds_1x2_<season>.csv` (including opening-to-current sharp steam drift).
3. Calibrated shot-volume proxy xG estimation (from shots & shots on target) so
   `HybridXGDixonColes`, `BivariatePoissonModel`, and `PiRatingsModel` train directly on
   real multi-league matchdays.
4. Shrinkage-regularized Corner & Card Poisson market estimators.
5. End-to-end league training + upcoming fixture forecasting and chronological walk-forward backtest.
"""

from __future__ import annotations

from quantfoot.data.fixture_scope import excluded, is_women_match
import csv
from dataclasses import dataclass, field
import datetime as dt
from datetime import datetime, timezone
import io
import json
import math
import re
from statistics import median
from typing import Any, Collection, Sequence
import urllib.error
from urllib.parse import urlparse
import urllib.request

from quantfoot.config import DEFAULT_CONFIG
from quantfoot.data.sezon import season_code, season_start_from_code
from quantfoot.data.elo_context import (
    fetch_clubelo_ratings,
    resolve_clubelo_rating,
)
from quantfoot.models.market_ratings import (
    MarketRatingsModel,
    attach_market_rates,
    implied_rates_from_odds,
    market_coverage,
)
from quantfoot.evaluation.walk_forward import learn_league_calibration, walk_forward_benchmark
from quantfoot.models.bivariate_poisson import BivariatePoissonModel
from quantfoot.models.dynamic_gas_poisson import DynamicGASPoissonModel
from quantfoot.models.pi_ratings import PiRatingsModel
from quantfoot.models.probability_fusion import devig_power
from quantfoot.models.xg_dixon_coles import HybridXGDixonColes, MatchObservation
from quantfoot.predictor import MatchForecastInput, predict_match

OPEN_MATCHDAY_REPO = "oladeeayo/open-matchday"
FIRST_ENGINE_NAME = "İlk motor (5 model)"
OPEN_MATCHDAY_BRANCH = "master"
OPEN_MATCHDAY_RAW_BASE = f"https://raw.githubusercontent.com/{OPEN_MATCHDAY_REPO}/{OPEN_MATCHDAY_BRANCH}"
OPEN_MATCHDAY_SUMMARY_URL = f"{OPEN_MATCHDAY_RAW_BASE}/build_summary.json"
MAX_RESPONSE_BYTES = 8 * 1024 * 1024  # 8 MB cap per CSV/JSON payload

_LEAGUE_CODE_RE = re.compile(r"^[A-Za-z0-9_-]{3,64}$")
_SEASON_RE = re.compile(r"^\d{4}$")

POPULAR_LEAGUES: dict[str, str] = {
    "TUR_1_super-lig": "Türkiye Süper Lig",
    "TUR_2_1-lig": "Türkiye 1. Lig",
    "ENG_1_premier-league": "Premier League",
    "ENG_2_championship": "Championship",
    "ESP_1_la-liga": "La Liga",
    "ITA_1_serie-a": "Serie A",
    "GER_1_bundesliga": "Bundesliga",
    "FRA_1_ligue-1": "Ligue 1",
    "NED_1_eredivisie": "Eredivisie",
    "POR_1_primeira-liga": "Primeira Liga",
    "BEL_1_pro-league": "Belçika Pro League",
    "SCO_1_premiership": "İskoçya Premiership",
    "BRA_1_serie-a": "Brezilya Serie A",
    "UEFA_1_champions-league": "UEFA Şampiyonlar Ligi",
    "UEFA_1_europa-league": "UEFA Avrupa Ligi",
    "UEFA_1_conference-league": "UEFA Konferans Ligi",
}


@dataclass(frozen=True)
class OpenMatchdayFixture:
    gw: int | None
    date: str
    time: str
    home: str
    away: str
    kickoff_utc: str | None = None
    match_id: str | None = None
    n_books: int | None = None
    sharp_1x2_odds: tuple[float, float, float] | None = None
    btts_yes_odds: float | None = None
    over25_odds: float | None = None


@dataclass(frozen=True)
class TeamMatchdayProfile:
    team: str
    matches: int
    home_matches: int
    away_matches: int
    goals_for_pg: float
    goals_against_pg: float
    proxy_xg_for_pg: float | None
    proxy_xg_against_pg: float | None
    shots_for_pg: float | None
    sot_for_pg: float | None
    corners_for_pg: float | None
    corners_against_pg: float | None
    yellow_cards_pg: float | None
    red_cards_pg: float | None
    over25_rate: float
    btts_rate: float
    recent_form: str
    xg_by_source: dict[str, dict[str, int | float]] = field(default_factory=dict)
    corners_matches: int = 0
    cards_matches: int = 0
    total_cards_pg: float | None = None


def validate_league_code(league_code: str) -> str:
    code = str(league_code or "").strip()
    if not _LEAGUE_CODE_RE.match(code) or ".." in code:
        raise ValueError(f"Invalid open-matchday league code: {league_code!r}")
    return code


def validate_season(season: str) -> str:
    s = str(season or "").strip()
    if not _SEASON_RE.match(s):
        raise ValueError(f"Invalid open-matchday season code: {season!r}")
    return s


def _validate_open_matchday_url(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme != "https":
        raise ValueError(f"Refusing non-HTTPS URL: {url}")
    if parsed.username or parsed.password:
        raise ValueError("Refusing URL with embedded credentials")
    if parsed.hostname != "raw.githubusercontent.com":
        raise ValueError(f"Disallowed host for open-matchday: {parsed.hostname}")
    expected_prefix = f"/{OPEN_MATCHDAY_REPO}/{OPEN_MATCHDAY_BRANCH}/"
    if not parsed.path.startswith(expected_prefix) or ".." in parsed.path:
        raise ValueError(f"Disallowed repository path: {parsed.path}")
    return url


def _fetch_text(url: str, timeout: float = 15.0) -> str:
    safe_url = _validate_open_matchday_url(url)
    req = urllib.request.Request(
        safe_url,
        headers={
            "User-Agent": "QuantFoot-Pro/2.0 (open-matchday adapter)",
            "Accept": "text/csv,application/json,text/plain,*/*",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = resp.read(MAX_RESPONSE_BYTES + 1)
    if len(data) > MAX_RESPONSE_BYTES:
        raise ValueError(f"Response exceeded {MAX_RESPONSE_BYTES} byte safety cap")
    return data.decode("utf-8", errors="replace")


def _opt_int(raw: Any) -> int | None:
    s = str(raw if raw is not None else "").strip()
    if not s:
        return None
    try:
        return int(float(s))
    except ValueError:
        return None


def _opt_float(raw: Any) -> float | None:
    s = str(raw if raw is not None else "").strip()
    if not s:
        return None
    try:
        val = float(s)
        return val if math.isfinite(val) else None
    except ValueError:
        return None


def estimate_shot_proxy_xg(shots: int | None, shots_on_target: int | None) -> float | None:
    """Estimate expected goals from shot volume + shots on target (empirical European calibration).

    Empirical benchmark across Top-10 leagues:
      ~0.285 xG per shot on target + ~0.042 xG per off-target/blocked shot.
    Returns None when shot stats are unavailable (DATA_DICTIONARY: empty means unavailable, never 0).
    """
    if shots is None and shots_on_target is None:
        return None
    if shots_on_target is not None and shots is not None:
        sot = max(0, shots_on_target)
        off_target = max(0, shots - sot)
        xg = 0.285 * sot + 0.042 * off_target
    elif shots_on_target is not None:
        xg = 0.34 * max(0, shots_on_target)
    else:
        xg = 0.115 * max(0, shots or 0)
    return round(max(0.08, min(5.50, xg)), 4)


def _poisson_tail_over(lam: float, line: float) -> float:
    """Compute P(X > line) for X ~ Poisson(lam)."""
    lam = max(0.01, float(lam))
    k_max = int(math.floor(line))
    cdf = 0.0
    term = math.exp(-lam)
    for k in range(k_max + 1):
        if k > 0:
            term *= lam / k
        cdf += term
    return max(0.0, min(1.0, 1.0 - cdf))


def parse_results_csv(
    csv_text: str,
    *,
    league_code: str = "",
) -> tuple[list[MatchObservation], dict[str, TeamMatchdayProfile], dict[str, float]]:
    """Parse `results_<season>.csv` into MatchObservations, per-team profiles, and league averages."""
    from quantfoot.data.xg_arsiv import sourced_xg_lookup

    reader = list(csv.DictReader(io.StringIO(csv_text.lstrip("\ufeff"))))
    reader = [row for row in reader if not excluded(row)]
    # Ölçülmüş xG varsa kaynağıyla kullan; yoksa şut tahminini ayrı işaretle.
    real_xg = sourced_xg_lookup(league_code, reader) if league_code else {}
    observations: list[MatchObservation] = []

    team_acc: dict[str, dict[str, Any]] = {}

    def _slot(name: str) -> dict[str, Any]:
        if name not in team_acc:
            team_acc[name] = {
                "matches": 0,
                "home_matches": 0,
                "away_matches": 0,
                "gf": 0,
                "ga": 0,
                "xg_by_source": {},
                "shots_f": [],
                "sot_f": [],
                "corners_f": [],
                "corners_a": [],
                "yellow": [],
                "red": [],
                "total_cards": [],
                "over25": 0,
                "btts": 0,
                "results": [],  # (date, 'W'|'D'|'L')
            }
        return team_acc[name]

    all_corners: list[float] = []
    all_cards: list[float] = []
    all_goals: list[float] = []

    for row in reader:
        date_str = str(row.get("date") or "").strip()
        home = str(row.get("home") or "").strip()
        away = str(row.get("away") or "").strip()
        ft_h = _opt_int(row.get("ft_home"))
        ft_a = _opt_int(row.get("ft_away"))
        if not date_str or not home or not away or ft_h is None or ft_a is None:
            continue

        h_shots = _opt_int(row.get("home_shots"))
        a_shots = _opt_int(row.get("away_shots"))
        h_sot = _opt_int(row.get("home_target"))
        a_sot = _opt_int(row.get("away_target"))
        h_xg = estimate_shot_proxy_xg(h_shots, h_sot)
        a_xg = estimate_shot_proxy_xg(a_shots, a_sot)
        xg_source = "shot_proxy" if h_xg is not None or a_xg is not None else None
        measured = real_xg.get((date_str[:10], home, away))
        if measured is not None:
            h_xg, a_xg, xg_source = measured

        try:
            match_date = dt.date.fromisoformat(date_str)
        except ValueError:
            continue

        observations.append(
            MatchObservation(
                home=home,
                away=away,
                home_goals=float(ft_h),
                away_goals=float(ft_a),
                date=match_date,
                home_xg=h_xg,
                away_xg=a_xg,
                xg_source=xg_source,
            )
        )

        all_goals.append(float(ft_h + ft_a))
        h_cor = _opt_int(row.get("home_corners"))
        a_cor = _opt_int(row.get("away_corners"))
        h_yel = _opt_int(row.get("home_yellow"))
        a_yel = _opt_int(row.get("away_yellow"))
        h_red = _opt_int(row.get("home_red"))
        a_red = _opt_int(row.get("away_red"))

        if h_cor is not None and a_cor is not None:
            all_corners.append(float(h_cor + a_cor))
        h_cards = h_yel + h_red if h_yel is not None and h_red is not None else None
        a_cards = a_yel + a_red if a_yel is not None and a_red is not None else None
        if h_cards is not None and a_cards is not None:
            all_cards.append(float(h_cards + a_cards))

        hs = _slot(home)
        as_ = _slot(away)
        hs["matches"] += 1
        hs["home_matches"] += 1
        hs["gf"] += ft_h
        hs["ga"] += ft_a
        as_["matches"] += 1
        as_["away_matches"] += 1
        as_["gf"] += ft_a
        as_["ga"] += ft_h

        over25 = 1 if (ft_h + ft_a) >= 3 else 0
        btts = 1 if (ft_h > 0 and ft_a > 0) else 0
        hs["over25"] += over25
        as_["over25"] += over25
        hs["btts"] += btts
        as_["btts"] += btts

        if ft_h > ft_a:
            hs["results"].append((date_str, "W"))
            as_["results"].append((date_str, "L"))
        elif ft_h < ft_a:
            hs["results"].append((date_str, "L"))
            as_["results"].append((date_str, "W"))
        else:
            hs["results"].append((date_str, "D"))
            as_["results"].append((date_str, "D"))

        if xg_source is not None and h_xg is not None and a_xg is not None:
            hs["xg_by_source"].setdefault(xg_source, []).append((h_xg, a_xg, ft_h))
            as_["xg_by_source"].setdefault(xg_source, []).append((a_xg, h_xg, ft_a))
        if h_shots is not None:
            hs["shots_f"].append(float(h_shots))
        if a_shots is not None:
            as_["shots_f"].append(float(a_shots))
        if h_sot is not None:
            hs["sot_f"].append(float(h_sot))
        if a_sot is not None:
            as_["sot_f"].append(float(a_sot))
        if h_cor is not None and a_cor is not None:
            hs["corners_f"].append(float(h_cor))
            hs["corners_a"].append(float(a_cor))
            as_["corners_f"].append(float(a_cor))
            as_["corners_a"].append(float(h_cor))
        if h_yel is not None:
            hs["yellow"].append(float(h_yel))
        if a_yel is not None:
            as_["yellow"].append(float(a_yel))
        if h_red is not None:
            hs["red"].append(float(h_red))
        if a_red is not None:
            as_["red"].append(float(a_red))
        if h_cards is not None:
            hs["total_cards"].append(float(h_cards))
        if a_cards is not None:
            as_["total_cards"].append(float(a_cards))

    observations.sort(key=lambda m: (m.date, m.home, m.away))

    def _avg(vals: list[float]) -> float | None:
        return round(sum(vals) / len(vals), 3) if vals else None

    profiles: dict[str, TeamMatchdayProfile] = {}
    for team, d in team_acc.items():
        n = max(1, d["matches"])
        sorted_res = sorted(d["results"], key=lambda x: x[0])
        form = "".join(r for _, r in sorted_res[-5:])
        xg_by_source = {
            source: {
                "matches": len(sample),
                "xg_for_pg": round(sum(x for x, _, _ in sample) / len(sample), 3),
                "xg_against_pg": round(sum(y for _, y, _ in sample) / len(sample), 3),
                "goals_for_pg": round(sum(g for _, _, g in sample) / len(sample), 3),
                "finishing_delta": round(sum(g - x for x, _, g in sample) / len(sample), 2),
            }
            for source, sample in sorted(d["xg_by_source"].items())
        }
        proxy = xg_by_source.get("shot_proxy", {})
        profiles[team] = TeamMatchdayProfile(
            team=team,
            matches=d["matches"],
            home_matches=d["home_matches"],
            away_matches=d["away_matches"],
            goals_for_pg=round(d["gf"] / n, 3),
            goals_against_pg=round(d["ga"] / n, 3),
            proxy_xg_for_pg=proxy.get("xg_for_pg"),
            proxy_xg_against_pg=proxy.get("xg_against_pg"),
            xg_by_source=xg_by_source,
            corners_matches=len(d["corners_f"]),
            cards_matches=len(d["total_cards"]),
            total_cards_pg=_avg(d["total_cards"]),
            shots_for_pg=_avg(d["shots_f"]),
            sot_for_pg=_avg(d["sot_f"]),
            corners_for_pg=_avg(d["corners_f"]),
            corners_against_pg=_avg(d["corners_a"]),
            yellow_cards_pg=_avg(d["yellow"]),
            red_cards_pg=_avg(d["red"]),
            over25_rate=round(d["over25"] / n, 3),
            btts_rate=round(d["btts"] / n, 3),
            recent_form=form,
        )

    league_avgs = {
        "goals_per_match": round(sum(all_goals) / len(all_goals), 3) if all_goals else 2.65,
        "corners_per_match": round(sum(all_corners) / len(all_corners), 3) if all_corners else 9.6,
        "cards_per_match": round(sum(all_cards) / len(all_cards), 3) if all_cards else 4.2,
    }
    return observations, profiles, league_avgs


# fixtures_*.csv `time` is a fixed UTC+1 clock all year (no summer time), not UTC. Checked 17 Dec 2026 against the
# repo's own odds_fixtures kickoff_utc: Premier League, La Liga and Süper Lig all 1.0 h ahead; August Premier League
# 15:00 BST (14:00 UTC) rows read 15:00. Reading it as UTC put every kickoff one hour late.
FIXTURE_CLOCK_OFFSET = dt.timedelta(hours=1)


def fixture_kickoff_utc(date_str: str, time_str: str) -> str | None:
    """`fixtures_*.csv` date + time (fixed UTC+1) as an ISO UTC string; None when the time is blank or malformed."""
    if not re.match(r"^\d{2}:\d{2}$", time_str or ""):
        return None
    try:
        local = dt.datetime.fromisoformat(f"{date_str}T{time_str}")
    except ValueError:
        return None
    return (local - FIXTURE_CLOCK_OFFSET).strftime("%Y-%m-%dT%H:%M:00Z")


def parse_fixtures_csv(csv_text: str) -> list[OpenMatchdayFixture]:
    """Parse `fixtures_<season>.csv`."""
    reader = csv.DictReader(io.StringIO(csv_text.lstrip("\ufeff")))
    out: list[OpenMatchdayFixture] = []
    for row in reader:
        date_str = str(row.get("date") or "").strip()
        home = str(row.get("home") or "").strip()
        away = str(row.get("away") or "").strip()
        if not date_str or not home or not away or excluded(row):
            continue
        time_str = str(row.get("time") or "").strip()
        kickoff_utc = fixture_kickoff_utc(date_str, time_str)
        out.append(
            OpenMatchdayFixture(
                gw=_opt_int(row.get("gw")),
                date=date_str,
                time=time_str,
                home=home,
                away=away,
                kickoff_utc=kickoff_utc,
            )
        )
    out.sort(key=lambda f: (f.date, f.time, f.home))
    return out


def parse_odds_fixtures_csv(csv_text: str) -> dict[tuple[str, str, str], dict[str, Any]]:
    """Parse `odds_fixtures_<season>.csv` keyed by (date, home, away)."""
    reader = csv.DictReader(io.StringIO(csv_text.lstrip("\ufeff")))
    out: dict[tuple[str, str, str], dict[str, Any]] = {}
    for row in reader:
        date_str = str(row.get("date") or "").strip()
        home = str(row.get("home") or "").strip()
        away = str(row.get("away") or "").strip()
        if not date_str or not home or not away or excluded(row):
            continue
        ho = _opt_float(row.get("home_odds"))
        do = _opt_float(row.get("draw_odds"))
        ao = _opt_float(row.get("away_odds"))
        triple = (ho, do, ao) if (ho and do and ao and ho > 1.01 and do > 1.01 and ao > 1.01) else None
        out[(date_str, home, away)] = {
            "match_id": str(row.get("match_id") or "").strip() or None,
            "kickoff_utc": str(row.get("kickoff_utc") or "").strip() or None,
            "n_books": _opt_int(row.get("n_books")),
            "sharp_1x2_odds": triple,
            "btts_yes_odds": _opt_float(row.get("btts_yes")),
            "over25_odds": _opt_float(row.get("over25")),
        }
    return out


def _ou25_pair(over25_odds: float | None) -> tuple[float, float] | None:
    """Yalnız Üst oranından marjsız (Üst, Alt) çifti; Kapanış köprüsüyle aynı dönüşüm (1/oran, 0,03-0,97).

    ``kapanis_site.over25_probability`` ile aynı kural, ama numpy'siz (köprünün diğer komutları yalnız standart
    kütüphaneyle de çalışır)."""
    if over25_odds is None or not math.isfinite(float(over25_odds)) or float(over25_odds) <= 1.0:
        return None
    p = min(0.97, max(0.03, 1.0 / float(over25_odds)))
    return (1.0 / p, 1.0 / (1.0 - p))


def parse_odds_1x2_steam_csv(csv_text: str) -> dict[str, list[float]]:
    """Compute opening-to-current devigged 1X2 probability drift (steam) per `match_id`."""
    reader = csv.DictReader(io.StringIO(csv_text.lstrip("\ufeff")))
    grouped: dict[str, list[tuple[list[float], list[float]]]] = {}
    for row in reader:
        mid = str(row.get("match_id") or "").strip()
        if not mid:
            continue
        h = _opt_float(row.get("home"))
        d = _opt_float(row.get("draw"))
        a = _opt_float(row.get("away"))
        ho = _opt_float(row.get("home_open"))
        do = _opt_float(row.get("draw_open"))
        ao = _opt_float(row.get("away_open"))
        if not all(v is not None and v > 1.01 for v in (h, d, a, ho, do, ao)):
            continue
        try:
            cur_p = devig_power((h, d, a))
            opn_p = devig_power((ho, do, ao))
        except ValueError:
            continue
        grouped.setdefault(mid, []).append((opn_p, cur_p))

    steam: dict[str, list[float]] = {}
    for mid, pairs in grouped.items():
        deltas = [
            round(median(cur[i] - opn[i] for opn, cur in pairs), 4)
            for i in range(3)
        ]
        steam[mid] = deltas
    return steam


def _team_stats(profile: TeamMatchdayProfile | None) -> dict[str, Any] | None:
    if profile is None:
        return None
    return {
        "matches": profile.matches,
        "gf_pg": profile.goals_for_pg,
        "ga_pg": profile.goals_against_pg,
        "proxy_xg_pg": profile.proxy_xg_for_pg,
        "finishing_delta": profile.xg_by_source.get("shot_proxy", {}).get("finishing_delta"),
        "xg_by_source": profile.xg_by_source,
        "shots_pg": profile.shots_for_pg,
        "corners_pg": profile.corners_for_pg,
        "corners_matches": profile.corners_matches,
        "cards_pg": profile.yellow_cards_pg,
        "total_cards_pg": profile.total_cards_pg,
        "cards_matches": profile.cards_matches,
        "over25_rate": profile.over25_rate,
        "btts_rate": profile.btts_rate,
    }


def estimate_corners_and_cards(
    home_profile: TeamMatchdayProfile | None,
    away_profile: TeamMatchdayProfile | None,
    league_avgs: dict[str, float],
) -> dict[str, Any]:
    """Shrinkage-regularized Poisson expectations for match corners and cards."""
    lg_cor_side = league_avgs.get("corners_per_match", 9.6) / 2.0
    lg_card_side = league_avgs.get("cards_per_match", 4.2) / 2.0
    prior_n = 5.0

    def _shrink(val: float | None, n: int, prior: float) -> float:
        if val is None or n <= 0:
            return prior
        return (val * n + prior * prior_n) / (n + prior_n)

    hn = home_profile.corners_matches if home_profile else 0
    an = away_profile.corners_matches if away_profile else 0

    h_cor_f = _shrink(home_profile.corners_for_pg if home_profile else None, hn, lg_cor_side)
    h_cor_a = _shrink(home_profile.corners_against_pg if home_profile else None, hn, lg_cor_side)
    a_cor_f = _shrink(away_profile.corners_for_pg if away_profile else None, an, lg_cor_side)
    a_cor_a = _shrink(away_profile.corners_against_pg if away_profile else None, an, lg_cor_side)

    # Home corner advantage (~+7%) + opponent conceded rate
    exp_cor_h = max(1.5, min(11.0, 0.5 * (h_cor_f + a_cor_a) * 1.07))
    exp_cor_a = max(1.2, min(10.0, 0.5 * (a_cor_f + h_cor_a) * 0.93))
    exp_cor_tot = exp_cor_h + exp_cor_a

    h_cards = _shrink(home_profile.total_cards_pg if home_profile else None,
                      home_profile.cards_matches if home_profile else 0, lg_card_side * 0.95)
    a_cards = _shrink(away_profile.total_cards_pg if away_profile else None,
                      away_profile.cards_matches if away_profile else 0, lg_card_side * 1.05)
    exp_card_h = max(0.5, min(5.5, h_cards))
    exp_card_a = max(0.5, min(5.5, a_cards))
    exp_card_tot = exp_card_h + exp_card_a

    return {
        "expected_corners": {
            "home": round(exp_cor_h, 2),
            "away": round(exp_cor_a, 2),
            "total": round(exp_cor_tot, 2),
            "over_8_5": round(_poisson_tail_over(exp_cor_tot, 8.5), 4),
            "over_9_5": round(_poisson_tail_over(exp_cor_tot, 9.5), 4),
            "over_10_5": round(_poisson_tail_over(exp_cor_tot, 10.5), 4),
        },
        "expected_cards": {
            "home": round(exp_card_h, 2),
            "away": round(exp_card_a, 2),
            "total": round(exp_card_tot, 2),
            "over_3_5": round(_poisson_tail_over(exp_card_tot, 3.5), 4),
            "over_4_5": round(_poisson_tail_over(exp_card_tot, 4.5), 4),
        },
    }


def fetch_open_matchday_catalog(timeout: float = 15.0) -> dict[str, Any]:
    """Fetch `build_summary.json` (current season + all 100+ available competitions)."""
    raw = _fetch_text(OPEN_MATCHDAY_SUMMARY_URL, timeout=timeout)
    data = json.loads(raw)
    season = validate_season(str(data.get("season") or season_code()))
    leagues = []
    for item in data.get("leagues") or []:
        folder = str(item.get("folder") or "")
        code = folder.split("/")[-1] if "/" in folder else folder
        if excluded(item) or excluded({"league_code": code}) or not _LEAGUE_CODE_RE.match(code):
            continue
        leagues.append(
            {
                "code": code,
                "name": POPULAR_LEAGUES.get(code, str(item.get("league") or code)),
                "results": int(item.get("results") or 0),
                "fixtures": int(item.get("fixtures") or 0),
                "latest": str(item.get("latest") or ""),
            }
        )
    return {
        "season": season,
        "generated_utc": data.get("generated_utc"),
        "league_count": len(leagues),
        "leagues": leagues,
    }


def attach_played_match_prices(
    observations: Sequence[MatchObservation],
    odds_map: dict[tuple[str, str, str], dict[str, Any]],
    league_goals_per_match: float | None,
) -> list[MatchObservation]:
    """Attach market-implied goal rates to played matches whose consensus 1X2 price is known.

    The consensus file carries no Over/Under pair, so the league's goals per match fixes the total and only
    the supremacy is read from the price. Played matches without a price are returned unchanged.
    """
    rates = []
    for m in observations:
        od = odds_map.get((m.date.isoformat(), m.home, m.away)) or {}
        triple = od.get("sharp_1x2_odds")
        rates.append(implied_rates_from_odds(triple, None, total_goals=league_goals_per_match) if triple else None)
    return attach_market_rates(observations, rates)


def fetch_league_bundle(
    league_code: str,
    *,
    season: str | None = None,
    timeout: float = 15.0,
) -> dict[str, Any]:
    """Fetch played results, upcoming fixtures, consensus odds, and steam for a competition."""
    code = validate_league_code(league_code)
    if excluded({"league_code": code}):
        raise ValueError("Lig kapsam dışında.")
    if season is None:
        try:
            catalog = fetch_open_matchday_catalog(timeout=timeout)
            sezon = catalog["season"]
        except (urllib.error.URLError, TimeoutError, OSError, ValueError, KeyError):
            sezon = season_code()
    else:
        sezon = validate_season(season)

    league_base = f"{OPEN_MATCHDAY_RAW_BASE}/data/{code}"
    results_csv = _fetch_text(f"{league_base}/results_{sezon}.csv", timeout=timeout)
    observations, profiles, league_avgs = parse_results_csv(results_csv, league_code=code)

    # Terfi eden takımlar (O4): en üst ligde geçen sezon oynamamış takımlar terfi öncülünü alır.
    promoted: set[str] = set()
    if is_top_tier(code):
        prev_season = season_code(season_start_from_code(sezon) - dt.timedelta(days=1))
        try:
            prev_csv = _fetch_text(f"{league_base}/results_{prev_season}.csv", timeout=timeout)
            prev_obs, _, _ = parse_results_csv(prev_csv, league_code=code)
            promoted = promoted_teams(observations, prev_obs)
        except (urllib.error.URLError, TimeoutError, OSError, ValueError, csv.Error):
            promoted = set()

    fixtures: list[OpenMatchdayFixture] = []
    try:
        fixtures_csv = _fetch_text(f"{league_base}/fixtures_{sezon}.csv", timeout=timeout)
        fixtures = parse_fixtures_csv(fixtures_csv)
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, csv.Error):
        fixtures = []

    odds_map: dict[tuple[str, str, str], dict[str, Any]] = {}
    try:
        odds_csv = _fetch_text(f"{league_base}/odds_fixtures_{sezon}.csv", timeout=timeout)
        odds_map = parse_odds_fixtures_csv(odds_csv)
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, csv.Error):
        odds_map = {}

    observations = attach_played_match_prices(observations, odds_map, league_avgs.get("goals_per_match"))

    steam_map: dict[str, list[float]] = {}
    try:
        odds_1x2_csv = _fetch_text(f"{league_base}/odds_1x2_{sezon}.csv", timeout=timeout)
        steam_map = parse_odds_1x2_steam_csv(odds_1x2_csv)
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, csv.Error):
        steam_map = {}

    enriched_fixtures: list[OpenMatchdayFixture] = []
    for fx in fixtures:
        od = odds_map.get((fx.date, fx.home, fx.away))
        if od:
            enriched_fixtures.append(
                OpenMatchdayFixture(
                    gw=fx.gw,
                    date=fx.date,
                    time=fx.time,
                    home=fx.home,
                    away=fx.away,
                    kickoff_utc=od["kickoff_utc"] or fx.kickoff_utc,
                    match_id=od["match_id"],
                    n_books=od["n_books"],
                    sharp_1x2_odds=od["sharp_1x2_odds"],
                    btts_yes_odds=od["btts_yes_odds"],
                    over25_odds=od["over25_odds"],
                )
            )
        else:
            enriched_fixtures.append(fx)

    return {
        "league_code": code,
        "league_name": POPULAR_LEAGUES.get(code, code),
        "season": sezon,
        "observations": observations,
        "profiles": profiles,
        "league_avgs": league_avgs,
        "fixtures": enriched_fixtures,
        "steam_map": steam_map,
        "promoted_teams": sorted(promoted),
    }


def is_top_tier(league_code: str) -> bool:
    """Lig kodu ``ÜLKE_1_ad`` biçimindeyse en üst lig: oradaki yeni takım yalnız alttan çıkmış olabilir."""
    parts = str(league_code or "").split("_")
    return len(parts) >= 3 and parts[1] == "1"


def promoted_teams(current: Sequence[MatchObservation], previous: Sequence[MatchObservation]) -> set[str]:
    """Bu sezon oynayıp geçen sezon aynı ligde hiç oynamamış takımlar (denetim O4).

    Yalnız en üst ligde terfi demektir; alt liglerde yeni takım küme düşen de olabileceği için çağıran
    ``is_top_tier`` ile sınırlar. Geçen sezon verisi yoksa ya da çok azsa boş döner (yanlış işaretlemesin).
    """
    prev = {t for m in previous for t in (m.home, m.away)}
    if len(prev) < 8:
        return set()
    return {t for m in current for t in (m.home, m.away)} - prev


def forecast_from_league_data(
    league_code: str,
    league_name: str,
    season: str,
    observations: Sequence[MatchObservation],
    profiles: dict[str, TeamMatchdayProfile],
    league_avgs: dict[str, float],
    fixtures: Sequence[OpenMatchdayFixture],
    steam_map: dict[str, list[float]] | None = None,
    *,
    limit: int = 12,
    market_weight: float = DEFAULT_CONFIG.fusion.market_weight,
    auto_calibrate: bool = True,
    clubelo_ratings: dict[str, float] | None = None,
    use_kapanis: bool = True,
    promoted: Collection[str] = (),
) -> dict[str, Any]:
    """Pure offline-testable trainer + forecaster for an open-matchday league bundle.

    A fixture with both a 1X2 and an over 2.5 price is priced by the Kapanış Motoru (``forecast.engine``);
    the fitted models (first engine) still run for every fixture and price the ones without those prices.
    """
    if excluded({"league": league_name, "league_code": league_code}):
        raise ValueError("Lig kapsam dışında.")
    fixtures = [fx for fx in fixtures if not is_women_match("", fx.home, fx.away)]
    observations = [m for m in observations if not is_women_match("", m.home, m.away)]
    if len(observations) < 10:
        raise ValueError(f"Need at least 10 played matches to train league models (got {len(observations)})")

    latest_date = max(m.date for m in observations)
    promoted_set = set(promoted)
    has_proxy_xg = any(m.home_xg is not None and m.away_xg is not None for m in observations)
    dc = HybridXGDixonColes(
        xg_weight=0.50 if has_proxy_xg else 0.0,
        xi=0.0020,
    ).fit(observations, as_of=latest_date)

    bp = BivariatePoissonModel(
        xg_weight=0.45 if has_proxy_xg else 0.0,
        time_decay_xi=0.0020,
    ).fit(observations, as_of=latest_date, iterations=30)

    gas = DynamicGASPoissonModel(
        xg_weight=0.50 if has_proxy_xg else 0.0,
    ).fit(observations, as_of=latest_date)

    pi = PiRatingsModel().fit(observations, as_of=latest_date)
    mr = (MarketRatingsModel().fit(observations, as_of=latest_date)
          if market_coverage(observations) >= DEFAULT_CONFIG.market_ratings.min_coverage else None)

    calibration = (
        learn_league_calibration(observations, min_train=28, refit_every=15)
        if auto_calibrate
        else {
            "weights": {"dixon_coles": 0.35, "bivariate_poisson": 0.25, "gas_poisson": 0.25, "pi_ratings": 0.15},
            "temperature": 1.0,
            "oos_evaluated": 0,
            "oos_rps_default": None,
            "oos_rps_calibrated": None,
            "model_oos_rps": {},
            "source": "disabled",
        }
    )

    is_uefa = str(league_code or "").upper().startswith("UEFA_")
    elo_weight_val = 0.25 if is_uefa else 0.12
    elo_map = clubelo_ratings or {}

    # Prioritize upcoming fixtures with consensus odds first, then earliest kickoff dates
    max_n = max(1, min(40, int(limit)))
    upcoming = sorted(
        fixtures,
        key=lambda f: (0 if f.sharp_1x2_odds else 1, f.date, f.time, f.home),
    )[:max_n]

    # Build per-team historical match dates for real rest-days & 14-day schedule congestion
    team_dates: dict[str, list[dt.date]] = {}
    for obs_m in observations:
        team_dates.setdefault(obs_m.home, []).append(obs_m.date)
        team_dates.setdefault(obs_m.away, []).append(obs_m.date)
    for d_list in team_dates.values():
        d_list.sort()

    def _schedule_context(team: str, fx_date_str: str) -> tuple[float | None, int]:
        try:
            fx_d = dt.date.fromisoformat(str(fx_date_str)[:10])
        except ValueError:
            return None, 0
        prior = [d for d in team_dates.get(team, ()) if d < fx_d]
        if not prior:
            return None, 0
        rest = max(1.0, min(14.0, float((fx_d - prior[-1]).days)))
        recent_14d = sum(1 for d in prior if (fx_d - d).days <= 14)
        return rest, recent_14d

    def _fixture_day(value: str) -> dt.date | None:
        try:
            return dt.date.fromisoformat(str(value)[:10])
        except ValueError:
            return None

    steam_lookup = steam_map or {}
    out_fixtures: list[dict[str, Any]] = []
    elo_matched = 0
    kapanis_count = 0

    for idx, fx in enumerate(upcoming, start=1):
        hp = profiles.get(fx.home)
        ap = profiles.get(fx.away)
        h_elo = resolve_clubelo_rating(fx.home, elo_map) if elo_map else None
        a_elo = resolve_clubelo_rating(fx.away, elo_map) if elo_map else None
        if h_elo is not None and a_elo is not None:
            elo_matched += 1

        h_rest, h_14d = _schedule_context(fx.home, fx.date)
        a_rest, a_14d = _schedule_context(fx.away, fx.date)

        inp = MatchForecastInput(
            home=fx.home,
            away=fx.away,
            league=league_name,
            home_elo=h_elo,
            away_elo=a_elo,
            elo_weight=elo_weight_val if (h_elo is not None and a_elo is not None) else 0.0,
            sharp_1x2_odds=fx.sharp_1x2_odds,
            # O/U fiyatı tek başına da gol yoğunluğunu çeker (1X2 fiyatı olmayan maçta da).
            sharp_ou25_odds=_ou25_pair(fx.over25_odds),
            market_weight=market_weight if (fx.sharp_1x2_odds or fx.over25_odds) else 0.0,
            home_rest_days=h_rest,
            away_rest_days=a_rest,
            home_european_midweek=bool(h_rest is not None and h_rest <= 3.5 and h_14d >= 3),
            away_european_midweek=bool(a_rest is not None and a_rest <= 3.5 and a_14d >= 3),
            temperature=float(calibration["temperature"]),
            match_date=_fixture_day(fx.date),
            home_promoted=fx.home in promoted_set,
            away_promoted=fx.away in promoted_set,
        )
        pred = predict_match(
            inp,
            dc_model=dc,
            bp_model=bp,
            gas_model=gas,
            pi_model=pi,
            mr_model=mr,
            model_weights=calibration["weights"],
        )
        cc = estimate_corners_and_cards(hp, ap, league_avgs)
        steam = steam_lookup.get(fx.match_id or "", [])
        # 1X2 ve 2.5 Üst fiyatı olan maçta olasılıklar Kapanış Motoru'ndan; fiyatsız maç ilk motorda kalır.
        kap = None
        if use_kapanis and fx.sharp_1x2_odds and fx.over25_odds:
            # numpy is imported here, not at module level, so the bridge's other commands keep working
            # where only the standard library is installed.
            from quantfoot.models.kapanis_site import kapanis_site_forecast

            # Lig kodu Yarı Motoru'nun lig İY payını seçer (bilinmeyen lig genel payı alır).
            kap = kapanis_site_forecast(fx.sharp_1x2_odds, fx.over25_odds, division=league_code)
        if kap is not None:
            kapanis_count += 1
            mk = kap["markets"]
            shown = {
                "engine": kap["engine"],
                "lambda_home": kap["final_xg"]["home"],
                "lambda_away": kap["final_xg"]["away"],
                "1x2": kap["1x2"],
                "market_1x2": kap["1x2"],
                "first_engine_1x2": pred["calibrated_1x2"],
                "xpts": mk["xpts"],
                "market_edge_1x2": None,
                "over_under": mk["over_under"],
                "team_totals": mk["team_totals"],
                "btts": mk["btts"],
                "asian_handicap_home": mk["asian_handicap_home"],
                "top_scores": mk["top_scores"][:5],
                "matrix_5x5": mk["matrix_5x5"],
                "first_half": mk["first_half"],
                "ht_ft": mk["ht_ft"],
            }
        else:
            shown = {
                "engine": FIRST_ENGINE_NAME,
                "lambda_home": pred["final_xg"]["home"],
                "lambda_away": pred["final_xg"]["away"],
                "1x2": pred["calibrated_1x2"],
                "market_1x2": pred["market_1x2"],
                "xpts": pred["xpts"],
                "market_edge_1x2": pred["market_edge_1x2"],
                "over_under": pred["markets"]["over_under"],
                "team_totals": pred["markets"]["team_totals"],
                "btts": pred["markets"]["btts"],
                "asian_handicap_home": pred["markets"]["asian_handicap_home"],
                "top_scores": pred["markets"]["top_scores"][:5],
                "matrix_5x5": pred["markets"]["matrix_5x5"],
                "first_half": pred["markets"].get("first_half"),
                "ht_ft": pred["markets"].get("ht_ft"),
            }

        out_fixtures.append(
            {
                "id": fx.match_id or f"{league_code}-{fx.date}-{idx}",
                "gw": fx.gw,
                "date": fx.date,
                "time": fx.time,
                "kickoff_utc": fx.kickoff_utc,
                "league": league_name,
                "league_code": league_code,
                "home_team": fx.home,
                "away_team": fx.away,
                "home_elo": round(h_elo, 1) if h_elo is not None else None,
                "away_elo": round(a_elo, 1) if a_elo is not None else None,
                "schedule_context": {
                    "home_rest_days": h_rest,
                    "away_rest_days": a_rest,
                    "home_matches_14d": h_14d,
                    "away_matches_14d": a_14d,
                },
                "n_books": fx.n_books,
                "sharp_1x2_odds": list(fx.sharp_1x2_odds) if fx.sharp_1x2_odds else None,
                "over25_odds": fx.over25_odds,
                "btts_yes_odds": fx.btts_yes_odds,
                "steam_1x2": steam,
                "home_form": hp.recent_form if hp else "",
                "away_form": ap.recent_form if ap else "",
                "home_stats": _team_stats(hp),
                "away_stats": _team_stats(ap),
                "forecast": {
                    **shown,
                    "engine_sources": {
                        "1x2": shown["engine"],
                        # İlk Motor maçlarında da İY/MS Yarı Motoru'ndan (İlk Motor'un skor tablosuyla).
                        "ht_ft": "Yarı Motoru" if shown.get("ht_ft") else FIRST_ENGINE_NAME,
                        "model_components": FIRST_ENGINE_NAME,
                        "uncertainty": FIRST_ENGINE_NAME,
                    },
                    "fundamental_1x2": pred["fundamental_1x2"],
                    "model_components": pred["model_components"],
                    "ensemble_weights_used": pred["ensemble_weights_used"],
                    "ensemble_agreement": pred["ensemble_agreement"],
                    "temperature": pred["temperature"],
                    "lineup_adjustment": pred["lineup_adjustment"],
                    "uncertainty": pred["uncertainty"],
                    "corners_cards": cc,
                    "sources": pred["sources"],
                },
            }
        )

    return {
        "source": f"open-matchday ({OPEN_MATCHDAY_REPO}) + Kapanış Motoru / QuantFoot Pro 5-Model",
        "league_code": league_code,
        "league_name": league_name,
        "season": season,
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "trained_matches": len(observations),
        "latest_result_date": latest_date.isoformat(),
        "proxy_xg_enabled": has_proxy_xg,
        "fitted_rho": round(dc.rho, 4),
        "fitted_home_advantage": round(dc.home_adv, 4),
        "calibration": calibration,
        "club_elo_matched": elo_matched,
        "league_averages": league_avgs,
        "count": len(out_fixtures),
        "kapanis_count": kapanis_count,
        "promoted_teams": sorted(promoted_set),
        "fixtures": out_fixtures,
    }


def forecast_open_matchday_league(
    league_code: str,
    *,
    limit: int = 12,
    market_weight: float = DEFAULT_CONFIG.fusion.market_weight,
    season: str | None = None,
    timeout: float = 15.0,
    auto_calibrate: bool = True,
    use_clubelo: bool = True,
) -> dict[str, Any]:
    """Fetch live `open-matchday` CSVs + ClubElo, fit 4 models + OOS calibration, and forecast."""
    bundle = fetch_league_bundle(league_code, season=season, timeout=timeout)
    elo_map = fetch_clubelo_ratings(timeout=min(6.0, timeout)) if use_clubelo else {}
    return forecast_from_league_data(
        bundle["league_code"],
        bundle["league_name"],
        bundle["season"],
        bundle["observations"],
        bundle["profiles"],
        bundle["league_avgs"],
        bundle["fixtures"],
        bundle["steam_map"],
        limit=limit,
        market_weight=market_weight,
        auto_calibrate=auto_calibrate,
        clubelo_ratings=elo_map,
        promoted=bundle.get("promoted_teams", ()),
    )


def backtest_open_matchday_league(
    league_code: str,
    *,
    min_train_matches: int = 45,
    refit_every: int = 10,
    season: str | None = None,
    timeout: float = 15.0,
) -> dict[str, Any]:
    """Run strictly chronological walk-forward benchmark on real `open-matchday` league results."""
    bundle = fetch_league_bundle(league_code, season=season, timeout=timeout)
    obs = bundle["observations"]
    if len(obs) < 32:
        raise ValueError(
            f"League {bundle['league_code']} has {len(obs)} played matches, need at least 32 for OOS backtest"
        )
    effective_min_train = min(min_train_matches, max(20, len(obs) // 2))
    report = walk_forward_benchmark(
        obs,
        min_train=effective_min_train,
        refit_every=refit_every,
    )
    return {
        "source": f"open-matchday ({OPEN_MATCHDAY_REPO})",
        "league_code": bundle["league_code"],
        "league_name": bundle["league_name"],
        "season": bundle["season"],
        "total_results": len(obs),
        "min_train_matches": effective_min_train,
        "benchmark": report,
    }
