"""Shared-fixture forward comparison and first-to-last observed Nesine movements."""
import math
from heapq import heappop, heappush

from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.models.consensus_engine import WalkForwardLogPool

KEYS = ("MS 1", "MS X", "MS 2")


def comparison(joined, pro):
    """Learn the Pro/closing mix by log loss, updating only after a result was recorded."""
    events = []
    for j in joined:
        t = j.tahmin
        p = pro.get(t["id"])
        if not p or ik.utc(p["kickoff_utc"]) != ik.utc(t["kickoff_utc"]):
            continue
        a = ik._vector(p.get("pro") or {}, KEYS)
        b = ik._vector(t.get("kapanis") or {}, KEYS)
        k = ik._index(KEYS, j.ft, j.ht)
        try:
            decision = max(ik.utc(t["kayit_utc"]), ik.utc(p["kayit_utc"]))
            kickoff = ik.utc(t["kickoff_utc"])
            known = ik.result_known_at(j.sonuc, kickoff=kickoff)
        except (KeyError, ValueError, TypeError):
            continue
        if a and b and k is not None and known is not None and decision < kickoff:
            events.append((decision, t["id"], known, a, b, k))
    scores = {key: ik.Score() for key in ("Pro", "Kapanış", "Öğrenen karışım", "Log-Pool karışım")}
    wf_lp = WalkForwardLogPool(min_samples=20, kappa=150.0, max_pro_weight=0.35)
    pending = []
    delta = 0.0
    for decision, mid, known, a, b, k in sorted(events):
        while pending and pending[0][0] < decision:
            _, _, d_val, previous_closing, previous_pro, previous_outcome = heappop(pending)
            delta += d_val
            wf_lp.update(previous_closing, previous_pro, previous_outcome)
        weight = 1 / (1 + math.exp(max(-40, min(40, delta))))
        mix = [weight*x + (1-weight)*y for x, y in zip(a, b)]
        lp_mix = list(wf_lp.predict(b, a))
        for score, vector in zip(scores.values(), (a, b, mix, lp_mix)):
            score.add(vector, k)
        heappush(pending, (known, mid, math.log(max(b[k], ik.EPS) / max(a[k], ik.EPS)), b, a, k))
    return {key: value.row() for key, value in scores.items()}


def movements(rows, forecasts):
    from quantfoot.data.fixture_time import fixture_time
    from quantfoot.evaluation.ileri_piyasa import MARKETS, _STATUS_LABELS

    family = {label: market for market, keys in MARKETS.items() for label in keys}
    observations = {}
    for row in rows:
        t = forecasts.get(row.get("id"))
        if not t:
            continue
        ko = fixture_time(t.get("kickoff_utc"))
        recorded = fixture_time(row.get("kayit_utc"))
        seen = fixture_time(row.get("bulten_gozlem_utc", row.get("kayit_utc")))
        if ko is None or recorded is None or seen is None or not seen <= recorded < ko:
            continue
        if fixture_time(row.get("kickoff_utc")) != ko or (
            "bulten_kickoff_utc" in row and fixture_time(row["bulten_kickoff_utc"]) != ko
        ):
            continue
        statuses = row.get("pazar_durum") or {}
        for market, odds in (row.get("oranlar") or {}).items():
            label = family.get(market)
            status_key = _STATUS_LABELS.get(label, label)
            if isinstance(statuses, dict) and status_key in statuses and statuses[status_key] != "açık":
                continue
            if type(odds) not in (int, float) or not math.isfinite(odds) or odds <= 1:
                continue
            observations.setdefault((t["id"], market), {}).setdefault(seen, set()).add(odds)
    changes = []
    for (mid, market), points in observations.items():
        start, end = min(points), max(points)
        if start == end or len(points[start]) != 1 or len(points[end]) != 1:
            continue
        first, last = next(iter(points[start])), next(iter(points[end]))
        if first == last:
            continue
        t = forecasts[mid]
        changes.append({"mac": f"{t.get('home', mid)} – {t.get('away', '')}", "pazar": market,
                        "ilk": first, "son": last, "ilk_utc": ik.iso(start), "son_utc": ik.iso(end),
                        "gun": ik.utc(t["kickoff_utc"]).astimezone(ik.TSI).date().isoformat(),
                        "yuzde": round(100 * (last / first - 1), 2)})
    return sorted(changes, key=lambda x: (-abs(x["yuzde"]), x["mac"], x["pazar"]))
