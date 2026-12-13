"""Secondary FT evidence for fixtures absent from the ESPN scoreboard."""
from collections import defaultdict
import datetime as dt

from quantfoot.data.fixture_identity import fixture_key
from quantfoot.data.fixture_scope import excluded

TSI = dt.timezone(dt.timedelta(hours=3))


def fetch_day(day):
    import requests
    url = f"https://prod-public-api.livescore.com/v1/api/app/date/soccer/{day:%Y%m%d}/3?MD=1"
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        return r.json()
    except (requests.RequestException, ValueError):
        return None


def index_day(payload, day):
    matches = defaultdict(list)
    stages = payload.get("Stages") if isinstance(payload, dict) else None
    if not isinstance(stages, list):
        return {}
    for stage in stages:
        if not isinstance(stage, dict) or not isinstance(stage.get("Events"), list):
            continue
        if excluded({"league": stage.get("Snm")}) or "baller league" in str(stage.get("Snm")).lower():
            continue
        for event in stage.get("Events") or []:
            try:
                if event["Eps"] != "FT" or not str(event["Eid"]).isdigit():
                    continue
                stamp = dt.datetime.strptime(str(event["Esd"]), "%Y%m%d%H%M%S").replace(tzinfo=TSI)
                teams = {"home": event["T1"][0]["Nm"], "away": event["T2"][0]["Nm"]}
                if stamp.date() != day or excluded(teams) or excluded(event) or any(excluded(event[k][0]) for k in ("T1", "T2")):
                    continue
                key = fixture_key(teams)
                if not key or any(not str(event[k]).isdigit() for k in ("Tr1", "Tr2", "Trh1", "Trh2")):
                    continue
                ft = [int(event["Tr1"]), int(event["Tr2"])]
                ht = [int(event["Trh1"]), int(event["Trh2"])]
                if any(h > f or f > 30 or str(event.get(f"Tr{i}OR", f)) != str(f)
                       for i, (h, f) in enumerate(zip(ht, ft), 1)):
                    continue
                matches[stamp, key].append({"ft": ft, "ht": ht, "durum": "FT", "kaynak": "LiveScore",
                                           "livescore_event": str(event["Eid"]), "kaynak_takimlar": teams})
            except (KeyError, TypeError, ValueError, IndexError):
                continue
    return {key: vals[0] for key, vals in matches.items() if len(vals) == 1}
