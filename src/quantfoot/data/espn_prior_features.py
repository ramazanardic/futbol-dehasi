"""Verified regulation player facts and optional reconciled half shots from ESPN."""
from collections import Counter
from math import isfinite

_SIDES = ("home", "away")
# ESPN typed commentary event IDs. Own goals and shootouts are not shot attempts.
_SHOTS = {"70", "98", "99", "106", "117", "135", "136"}
_PLAYER = {"totalShots": ("shots", 60), "shotsOnTarget": ("shots_on_target", 60),
           "totalGoals": ("goals", 30), "goalAssists": ("assists", 30), "saves": ("saves", 60),
           "totalPasses": ("passes", 400), "accuratePasses": ("accurate_passes", 400),
           "yellowCards": ("yellows", 2), "redCards": ("reds", 1), "minutesPlayed": ("minutes", 130),
           "appearances": ("appearances", 1)}


def _dict(x):
    return x if isinstance(x, dict) else {}


def _rows(x):
    return x if isinstance(x, list) else ()


def _id(x):
    if type(x) is int and 0 < x < 10**20:
        return str(x)
    return x if type(x) is str and x.isascii() and x.isdecimal() and len(x) <= 20 and x.strip("0") else None


def _count(x, cap):
    if type(x) is str and x.isascii() and x.isdecimal() and len(x) <= 5:
        x = int(x)
    if type(x) in (int, float) and 0 <= x <= cap and isfinite(x) and int(x) == x:
        return int(x)
    return None


def _labels(t):
    return {t[k].strip().casefold() for k in ("displayName", "shortDisplayName", "name")
            if isinstance(t.get(k), str) and t[k].strip()}


def read_completed_features(payload, competitors, full_shots):
    """Call only after confirming a non-conflicting FT (not extra time or penalties)."""
    ids, labels = {}, {}
    for r in competitors:
        r = _dict(r)
        t = _dict(r.get("team"))
        key = _id(t.get("id"))
        side = r.get("homeAway")
        if side not in _SIDES or key is None or side in ids or key in ids.values():
            return {}
        ids[side], labels[side] = key, _labels(t)
    if set(ids) != set(_SIDES):
        return {}
    out = {}
    if isinstance(full_shots, (list, tuple)) and len(full_shots) == 2 and all(
            type(n) is int and 0 <= n <= 100 for n in full_shots) and sum(full_shots) > 0:
        seen = {}
        complete = True
        for z in _rows(payload.get("commentary")):
            p = _dict(_dict(z).get("play"))
            if _id(_dict(p.get("type")).get("id")) not in _SHOTS:
                continue
            period = _count(_dict(p.get("period")).get("number"), 10)
            if period not in (1, 2) or p.get("shootout") is True:
                if (period is None or period < 1 or period > 2) and p.get("shootout") is not True:
                    complete = False
                continue
            event = _id(p.get("id"))
            team = _dict(p.get("team"))
            source_id = _id(team.get("id"))
            names = _labels(team)
            candidates = [s for s in _SIDES if (source_id == ids[s] if source_id else names & labels[s])]
            if event is None or len(candidates) != 1:
                complete = False
                continue
            fact = (candidates[0], period)
            if seen.setdefault(event, fact) != fact:
                complete = False
        n = Counter(seen.values())
        if complete and all(n[s, 1] + n[s, 2] == f for s, f in zip(_SIDES, full_shots)):
            out["shots_by_half"] = {half: [n[s, i] for s in _SIDES]
                                    for i, half in ((1, "iy"), (2, "2y"))}
    people, conflicts = {}, set()
    for raw in _rows(payload.get("rosters")):
        block = _dict(raw)
        side = block.get("homeAway")
        if side not in _SIDES or _id(_dict(block.get("team")).get("id")) != ids[side]:
            continue
        for raw_player in _rows(block.get("roster")):
            player = _dict(raw_player)
            pid = _id(_dict(player.get("athlete")).get("id"))
            if pid is None:
                continue
            vals = {}
            for raw_stat in _rows(player.get("stats")):
                stat = _dict(raw_stat)
                fld = stat.get("name")
                if not isinstance(fld, str) or fld not in _PLAYER:
                    continue
                name, cap = _PLAYER[fld]
                vs = [_count(stat[key], cap) for key in ("value", "displayValue") if stat.get(key) is not None]
                if vs and None not in vs and len(set(vs)) == 1:
                    vals.setdefault(name, set()).add(vs[0])
            v = {k: next(iter(z)) for k, z in vals.items() if len(z) == 1}
            if v.pop("appearances", None) != 1 and player.get("starter") is not True:
                continue
            for part, total in (("shots_on_target", "shots"), ("accurate_passes", "passes")):
                if part in v and total in v and v[part] > v[total]:
                    v.pop(part)
            if not v:
                continue
            fact = {"id": pid, "team_id": ids[side], "side": side, "stats": v}
            if people.setdefault(pid, fact) != fact:
                conflicts.add(pid)
    if kept := [people[pid] for pid in sorted(people) if pid not in conflicts]:
        out["players"] = kept
    return out
