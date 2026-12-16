"""Freeze native Pro market probabilities using only earlier league results."""
import csv
import datetime as dt
import math
from collections import defaultdict
from collections.abc import Mapping
from numbers import Real

from quantfoot.data.fixture_identity import fixture_similarity
from quantfoot.data.fixture_time import fixture_time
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


def _closing_snapshot(rows, kickoff, observed):
    """Compute a research-only Closing forecast from this run's proven source quotes."""
    from quantfoot.models.kapanis_motoru import predict_from_odds

    stamped = []
    for row in rows:
        received = fixture_time(row.get("kayit_utc"))
        if received is None or received > observed or str(row.get("kaynak") or "").casefold() == "nesine":
            continue
        clean = dict(row)
        for key, time_key in (("x12", "fetched_utc"), ("ou25", "ou25_fetched_utc")):
            provider_ko = fixture_time(row.get(key + "_kickoff_utc"))
            quote_time = fixture_time(row.get(time_key))
            if (provider_ko != fixture_time(kickoff) or quote_time is None
                    or not dt.timedelta(0) <= observed - quote_time <= dt.timedelta(hours=ik.MAX_SHARP_AGE_H)):
                clean.pop(key, None)
        stamped.append(clean)
    if not stamped:
        return None
    mid = stamped[0]["id"]
    quote = ik.closing_prices(stamped, {mid: kickoff}).get(mid) or {}
    if not quote.get("x12"):
        return None
    ou = quote.get("ou25")
    market_prob = predict_from_odds(quote["x12"], ou)
    keys = ik.KAPANIS_KEYS if ou else ("MS 1", "MS X", "MS 2")
    return {"id": mid, "kickoff_utc": kickoff, "fetched_utc": quote["fetched_utc"],
            "x12_kickoff_utc": quote["x12_kickoff_utc"], "kaynak": quote.get("kaynak"),
            "ou25_fetched_utc": quote.get("ou25_fetched_utc"), "ou25_kickoff_utc": quote.get("ou25_kickoff_utc"),
            "ou25_source": quote.get("ou25_source"), "kapanis": ik.slim(market_prob, keys)}


def record(ledger, root, now, clock, version):
    from quantfoot.evaluation.performans_paneli import PAIR_MIN_LEAD_MINUTES

    existing = {r["id"] for r in ledger.read("pro")}
    by_league = defaultdict(list)
    for row in ik.prematch(ledger.read_canonical("tahminler")[0]).values():
        if row["id"] not in existing and ik.utc(row["kickoff_utc"]) > now and row.get("lig"):
            by_league[row["lig"]].append(row)
    if not by_league:
        return 0
    active_ids = {row["id"] for rows in by_league.values() for row in rows}
    current_quotes = defaultdict(list)
    run_start = ik.utc(ik.iso(now))
    for row in ledger.read_canonical("fiyatlar")[0]:
        stamped = fixture_time(row.get("kayit_utc"))
        if row.get("id") in active_ids and stamped is not None and stamped >= run_start:
            current_quotes[row["id"]].append(row)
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
                observed = clock() if current_quotes.get(f["id"]) else stamp
                if observed >= ik.utc(f["kickoff_utc"]):
                    continue
                closing = _closing_snapshot(current_quotes.get(f["id"], []), f["kickoff_utc"], observed)
                completed = clock() if closing else observed
                if completed >= ik.utc(f["kickoff_utc"]):
                    continue
                if closing and completed > ik.utc(f["kickoff_utc"]) - dt.timedelta(minutes=PAIR_MIN_LEAD_MINUTES):
                    closing = None
                forecast = f["forecast"]
                probs = forecast["1x2"]
                row = {"id": f["id"], "kickoff_utc": f["kickoff_utc"], "kayit_utc": ik.iso(completed),
                       "lig": league, "surum": version, "son_egitim_tarihi": output["latest_result_date"],
                       "pro": dict(zip(("MS 1", "MS X", "MS 2"), (probs[k] for k in ("home", "draw", "away"))))}
                if goals := goal_probabilities(forecast):
                    row["pro_gol"] = goals
                if closing:
                    row["kap_eszamanli"] = {**closing, "kayit_utc": row["kayit_utc"]}
                saved.append(row)
            total += ledger.append("pro", saved)
    return total
