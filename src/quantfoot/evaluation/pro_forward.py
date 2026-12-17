"""Freeze native Pro market probabilities using only earlier league results."""
import csv
import datetime as dt
import math
import re
import unicodedata
from collections import Counter, defaultdict
from collections.abc import Mapping
from numbers import Real

from quantfoot.data.fixture_identity import fixture_similarity
from quantfoot.data.fixture_time import fixture_time
from quantfoot.data.open_matchday import OpenMatchdayFixture, forecast_from_league_data
from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.models.xg_dixon_coles import MatchObservation


def _expected_goals(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) and number >= 0 else None


def history(path, before):
    """One previous score per exact date and ordered team pair in this league CSV."""
    by_match = defaultdict(set)
    with path.open(encoding="utf-8-sig", errors="replace", newline="") as file:
        for row in csv.DictReader(file):
            try:
                day = dt.datetime.strptime(row["Date"], "%d/%m/%Y").date()
                home, away = row["HomeTeam"].strip(), row["AwayTeam"].strip()
                hg, ag = int(row["FTHG"]), int(row["FTAG"])
                if day >= before or not home or not away or home == away or min(hg, ag) < 0:
                    continue
            except (AttributeError, KeyError, ValueError, TypeError):
                continue
            by_match[day, home, away].add((hg, ag, _expected_goals(row.get("HxG")), _expected_goals(row.get("AxG"))))

    matches = []
    for (day, home, away), rows in by_match.items():
        scores = {(hg, ag) for hg, ag, _, _ in rows}
        if len(scores) != 1:
            continue
        (hg, ag), = scores
        pairs = {(hx, ax) for _, _, hx, ax in rows if hx is not None and ax is not None}
        hx, ax = None, None
        if len(pairs) == 1:
            (x, y), = pairs
            if all((h is None or h == x) and (a is None or a == y) for _, _, h, a in rows):
                hx, ax = x, y  # never assemble a pair from separate partial rows
        matches.append(MatchObservation(home, away, hg, ag, day, hx, ax))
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
                    or not (dt.timedelta(0) <= observed - quote_time and ik.sharp_age_ok(observed - quote_time))):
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


def nonleague_competition(label):
    """An archive of league games is not proof of a cup or playoff competition."""
    label = str(label or "").casefold().replace("ı", "i")
    label = unicodedata.normalize("NFKD", label).encode("ascii", "ignore").decode()
    return bool(re.search(
        r"\b(?:kupa\w*|cup|play[- ]?offs?|po|dus\w*|yuk\w*|finaller|friendly|hazirlik)\b", label
    ))


def record(ledger, root, now, clock, version, *, diagnostics=None, research=None, xg_jobs=None):
    from quantfoot.evaluation.performans_paneli import PAIR_MIN_LEAD_MINUTES

    existing = {r["id"] for r in ledger.read("pro")}
    counts = diagnostics if diagnostics is not None else {}
    counts.update(dict.fromkeys((
        "gelecek_tekil", "onceden_kayitli", "lig_kodu_yok", "lig_arsivi_yok",
        "lig_gecmisi_yetersiz", "takim_eslesmedi", "motor_tahmin_uretmedi",
        "baslamadan_yetismedi", "yeni_tahmin", "ince_takim_gecmisi", "eszamanli_kapanis",
    ), 0))
    current_research = research
    research = research or {}
    by_league = defaultdict(list)
    for row in ik.prematch(ledger.read_canonical("tahminler")[0]).values():
        if ik.utc(row["kickoff_utc"]) <= now:
            continue
        counts["gelecek_tekil"] += 1
        league = row.get("pro_lig", row.get("lig"))
        evidence = {code for code, _ in research.get(row["id"], ())}
        if len(evidence) > 1:
            league = None
        elif evidence and None not in evidence:
            (verified,) = evidence
            league = verified if league in (None, verified) else None
        if row["id"] in existing:
            counts["onceden_kayitli"] += 1
        elif (not isinstance(league, str) or not league.isalnum()
              or ("pro_lig" not in row and nonleague_competition(row.get("lig_adi")))):
            counts["lig_kodu_yok"] += 1
        else:
            by_league[league].append(row)
    if not by_league:
        return 0
    active_ids = {row["id"] for rows in by_league.values() for row in rows}
    current_quotes = defaultdict(list)
    for mid in active_ids:
        current_quotes[mid].extend(quote for _, quote in research.get(mid, ()))
    run_start = ik.utc(ik.iso(now))
    if current_research is None:
        for row in ledger.read_canonical("fiyatlar")[0]:
            stamped = fixture_time(row.get("kayit_utc"))
            if row.get("id") in active_ids and stamped is not None and stamped >= run_start:
                current_quotes[row["id"]].append(row)
    for league, rows in by_league.items():
        day = now.date()
        start = day.year if day.month >= 7 else day.year - 1
        season = f"{start % 100:02}{(start + 1) % 100:02}"
        path = root / f"season_{season}" / f"{league}.csv"
        if not path.is_file():
            counts["lig_arsivi_yok"] += len(rows)
            continue
        matches = history(path, day)
        if len(matches) < 10:
            counts["lig_gecmisi_yetersiz"] += len(rows)
            continue
        team_games = Counter(team for m in matches for team in (m.home, m.away))
        fixtures = []
        thin_team = set()
        for row in rows:
            home, away = (team_name(row[k], team_games) for k in ("home", "away"))
            if home and away and home != away:
                if min(team_games[home], team_games[away]) < 2:
                    thin_team.add(row["id"])
                ko = ik.utc(row["kickoff_utc"])
                fixtures.append(OpenMatchdayFixture(None, ko.date().isoformat(), ko.strftime("%H:%M"),
                                                     home, away, row["kickoff_utc"], row["id"]))
            else:
                counts["takim_eslesmedi"] += 1
        for offset in range(0, len(fixtures), 40):
            batch = fixtures[offset:offset + 40]
            output = forecast_from_league_data(league, league, season, matches, {}, {}, batch, limit=len(batch),
                                               use_kapanis=False, auto_calibrate=False, market_weight=0.0)
            emitted = {f["id"] for f in output["fixtures"]}
            counts["motor_tahmin_uretmedi"] += sum(f.match_id not in emitted for f in batch)
            stamp = clock()
            saved = []
            for f in output["fixtures"]:
                observed = clock() if current_quotes.get(f["id"]) else stamp
                if observed >= ik.utc(f["kickoff_utc"]):
                    counts["baslamadan_yetismedi"] += 1
                    continue
                closing = _closing_snapshot(current_quotes.get(f["id"], []), f["kickoff_utc"], observed)
                completed = clock() if closing else observed
                if completed >= ik.utc(f["kickoff_utc"]):
                    counts["baslamadan_yetismedi"] += 1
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
            counts["yeni_tahmin"] += ledger.append("pro", saved)
            if xg_jobs is not None and saved:
                xg_jobs.append((league, season, matches, batch, {row["id"]: row for row in saved}))
            counts["ince_takim_gecmisi"] += sum(row["id"] in thin_team for row in saved)
            counts["eszamanli_kapanis"] += sum("kap_eszamanli" in row for row in saved)
    return counts["yeni_tahmin"]
