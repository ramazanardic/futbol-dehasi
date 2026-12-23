"""Secondary FT evidence for fixtures absent from the ESPN scoreboard."""
from collections import defaultdict
import datetime as dt

from quantfoot.data.fixture_identity import fixture_key, fixture_similarity, same_fixture_names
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
    seen_ids = defaultdict(int)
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
                if event["Eps"] not in ("FT", "AP", "AET") or not str(event["Eid"]).isdigit():
                    continue
                seen_ids[str(event["Eid"])] += 1
                stamp = dt.datetime.strptime(str(event["Esd"]), "%Y%m%d%H%M%S").replace(tzinfo=TSI)
                teams = {"home": event["T1"][0]["Nm"], "away": event["T2"][0]["Nm"]}
                if stamp.date() != day or excluded(teams) or excluded(event) or any(excluded(event[k][0]) for k in ("T1", "T2")):
                    continue
                key = fixture_key(teams)
                if not key or any(not str(event[k]).isdigit() for k in ("Tr1", "Tr2")):
                    continue
                ft = [int(event["Tr1"]), int(event["Tr2"])]
                half = [event.get(k) for k in ("Trh1", "Trh2")]
                if any(v not in (None, "") and not str(v).isdigit() for v in half):
                    continue
                ht = list(map(int, half)) if all(str(v).isdigit() for v in half) else None
                status = event["Eps"]
                if status == "FT":
                    if any(str(event.get(f"Tr{i}OR", g)) != str(g) for i, g in enumerate(ft, 1)):
                        continue
                else:
                    # Require explicit regulation and reconcile it to the final total.
                    orig = [event[f"Tr{i}OR"] for i in (1, 2)]
                    extra = [event.get(f"Tr{i}ET", "0" if status == "AP" else None) for i in (1, 2)]
                    if not all(str(g).isdigit() for g in orig + extra):
                        continue
                    regulation = list(map(int, orig))
                    if any(a + int(b) != c for a, b, c in zip(regulation, extra, ft)):
                        continue
                    if status == "AP":
                        pens = [event[f"Trp{i}"] for i in (1, 2)]
                        if ft[0] != ft[1] or not all(str(g).isdigit() for g in pens) or int(pens[0]) == int(pens[1]):
                            continue
                    ft = regulation
                if max(ft) > 30 or (ht is not None and any(h > f for h, f in zip(ht, ft))):
                    continue
                matches[stamp, key].append({"ft": ft, "ht": ht, "durum": "PEN" if status == "AP" else status, "kaynak": "LiveScore",
                                           "livescore_event": str(event["Eid"]), "kaynak_takimlar": teams,
                                           "kaynak_lig": stage.get("Snm"), "kaynak_ulke": stage.get("Cnm"),
                                           "kaynak_lig_id": stage.get("Sid")})
            except (KeyError, TypeError, ValueError, IndexError):
                continue
    return {key: vals[0] for key, vals in matches.items() if len(vals) == 1 and seen_ids[vals[0]["livescore_event"]] == 1}


def match_by_name(fixture, kickoff, index):
    """Elle onaylı ad çifti yoksa: aynı dakikada başlayan, adı tutan TEK LiveScore maçı. Belirsizse None."""
    home, away = str(fixture["home"]), str(fixture["away"])
    scored = []
    for (stamp, _), proof in index.items():
        teams = proof["kaynak_takimlar"]
        if stamp == kickoff and same_fixture_names(home, away, teams["home"], teams["away"]):
            scored.append((fixture_similarity(home, teams["home"]) + fixture_similarity(away, teams["away"]), proof))
    scored.sort(key=lambda item: -item[0])
    if not scored or (len(scored) > 1 and scored[1][0] >= scored[0][0] - 0.1):
        return None
    return {**scored[0][1], "eslesme": "ad_benzerligi"}


def secondary_targets(predictions):
    """Require one canonical fixture per slot, including already settled predictions."""
    from quantfoot.data.livescore_pairs import PAIRS
    from quantfoot.evaluation.ileri_kayit import prematch, utc

    owners = defaultdict(set)
    keys = {}
    for mid, row in prematch(predictions).items():
        pair = fixture_key(row)
        if not pair:
            continue
        ko = utc(row["kickoff_utc"])
        alias = PAIRS.get(pair, pair)
        for names in (pair, alias):
            for team in names:
                owners[ko, team].add(mid)
        keys[mid] = (ko, pair, alias)
    return {mid: (ko, alias) for mid, (ko, pair, alias) in keys.items()
            if all(len(owners[ko, team]) == 1 for team in pair + alias)}
