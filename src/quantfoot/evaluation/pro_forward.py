"""Freeze native Pro market probabilities using only earlier league results."""
import csv
import datetime as dt
import math
from collections import defaultdict
from collections.abc import Mapping
from numbers import Real

from quantfoot.data.fixture_identity import fixture_similarity
from quantfoot.data.open_matchday import OpenMatchdayFixture, forecast_from_league_data
from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.models.xg_dixon_coles import MatchObservation


def history(path, before):
    matches = []
    with path.open(encoding="utf-8-sig", errors="replace", newline="") as file:
        for row in csv.DictReader(file):
            try:
                day = dt.datetime.strptime(row["Date"], "%d/%m/%Y").date()
                if day >= before:
                    continue
                matches.append(MatchObservation(row["HomeTeam"], row["AwayTeam"], int(row["FTHG"]),
                                                int(row["FTAG"]), day, float(row["HxG"]) if row.get("HxG") else None,
                                                float(row["AxG"]) if row.get("AxG") else None))
            except (KeyError, ValueError, TypeError):
                continue
    return matches


def team_name(name, teams):
    ranked = sorted(((fixture_similarity(name, t), t) for t in teams), reverse=True)
    if ranked and ranked[0][0] >= .80 and (len(ranked) == 1 or ranked[0][0] > ranked[1][0]):
        return ranked[0][1]
    return None


def goal_probabilities(forecast):
    """Read only probabilities already emitted from the native score grid."""
    fields = {f"{line} Üst": ("over_under", line, "over") for line in ("1.5", "2.5", "3.5", "4.5")}
    fields.update({"KG Var": ("btts", "yes"), "Ev 1.5 Üst": ("team_totals", "home", "1.5", "over"),
                   "Dep 1.5 Üst": ("team_totals", "away", "1.5", "over")})
    out = {}
    for label, path in fields.items():
        value = forecast
        for key in path:
            value = value.get(key) if isinstance(value, Mapping) else None
        if isinstance(value, Real) and not isinstance(value, bool) and math.isfinite(value) and 0 <= value <= 1:
            out[label] = round(float(value), 6)
    return out


def record(ledger, root, now, clock, version):
    existing = {r["id"] for r in ledger.read("pro")}
    by_league = defaultdict(list)
    for row in ik.prematch(ledger.read_canonical("tahminler")[0]).values():
        if row["id"] not in existing and ik.utc(row["kickoff_utc"]) > now and row.get("lig"):
            by_league[row["lig"]].append(row)
    total = 0
    for league, rows in by_league.items():
        day = now.date()
        start = day.year if day.month >= 7 else day.year - 1
        season = f"{start % 100:02}{(start + 1) % 100:02}"
        path = root / f"season_{season}" / f"{league}.csv"
        if not league.isalnum() or not path.is_file():
            continue
        matches = history(path, day)
        if len(matches) < 10:
            continue
        teams = {team for m in matches for team in (m.home, m.away)}
        fixtures = []
        for row in rows:
            home, away = (team_name(row[k], teams) for k in ("home", "away"))
            if home and away and home != away:
                ko = ik.utc(row["kickoff_utc"])
                fixtures.append(OpenMatchdayFixture(None, ko.date().isoformat(), ko.strftime("%H:%M"),
                                                     home, away, row["kickoff_utc"], row["id"]))
        for offset in range(0, len(fixtures), 40):
            batch = fixtures[offset:offset + 40]
            output = forecast_from_league_data(league, league, season, matches, {}, {}, batch, limit=len(batch),
                                               use_kapanis=False, auto_calibrate=False, market_weight=0.0)
            stamp = clock()
            saved = []
            for f in output["fixtures"]:
                if stamp >= ik.utc(f["kickoff_utc"]):
                    continue
                forecast = f["forecast"]
                probs = forecast["1x2"]
                row = {"id": f["id"], "kickoff_utc": f["kickoff_utc"], "kayit_utc": ik.iso(stamp),
                       "lig": league, "surum": version, "son_egitim_tarihi": output["latest_result_date"],
                       "pro": dict(zip(("MS 1", "MS X", "MS 2"), (probs[k] for k in ("home", "draw", "away"))))}
                if goals := goal_probabilities(forecast):
                    row["pro_gol"] = goals
                saved.append(row)
            total += ledger.append("pro", saved)
    return total
