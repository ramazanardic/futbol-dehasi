"""Shared-fixture forward comparison and first-to-last observed Nesine movements."""
import datetime as dt
import math
from heapq import heappop, heappush

from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.models.consensus_engine import WalkForwardLogPool

KEYS = ("MS 1", "MS X", "MS 2")


PAIR_MIN_LEAD_MINUTES = 60
PAIR_MAX_GAP_MINUTES = 5


def _pair_decision(a, b):
    from quantfoot.data.fixture_time import fixture_time

    ko = fixture_time(a.get("kickoff_utc"))
    first, other = fixture_time(a.get("kayit_utc")), fixture_time(b.get("kayit_utc"))
    if ko is None or first is None or other is None or ko != fixture_time(b.get("kickoff_utc")):
        return None
    decision = max(first, other)
    if not (abs(first - other) <= dt.timedelta(minutes=PAIR_MAX_GAP_MINUTES)
            and decision <= ko - dt.timedelta(minutes=PAIR_MIN_LEAD_MINUTES)):
        return None
    for row, recorded in ((a, first), (b, other)):
        for key in ("fetched_utc", "ou25_fetched_utc"):
            if row.get(key) is not None:
                observed = fixture_time(row[key])
                if observed is None or observed > recorded:
                    return None
    return decision


def _valid_vector(row, field):
    values = row.get(field) or {}
    if not isinstance(values, dict) or not all(
        type(values.get(key)) in (int, float) and math.isfinite(values[key]) and 0 <= values[key] <= 1
        for key in KEYS
    ):
        return None
    return ik._vector(values, KEYS)


def _closing_for_pair(first, pro):
    from quantfoot.data.fixture_time import fixture_time

    contemporaneous = pro.get("kap_eszamanli")
    if isinstance(contemporaneous, dict) and contemporaneous.get("id") == first.get("id"):
        try:
            same_record = (ik.utc(contemporaneous["kayit_utc"]) == ik.utc(pro["kayit_utc"])
                           and ik.utc(contemporaneous["kickoff_utc"]) == ik.utc(first["kickoff_utc"]))
        except (TypeError, ValueError, KeyError):
            same_record = False
        decision = _pair_decision(contemporaneous, pro) if same_record else None
        if decision is not None:
            provider = fixture_time(contemporaneous.get("x12_kickoff_utc"))
            if provider == fixture_time(first.get("kickoff_utc")):
                if (fixture_time(contemporaneous.get("ou25_kickoff_utc")) != provider
                        or not contemporaneous.get("ou25_fetched_utc")):
                    contemporaneous = {**contemporaneous, "kapanis": {
                        key: value for key, value in (contemporaneous.get("kapanis") or {}).items() if key in KEYS
                    }}
                return contemporaneous, decision, "eşzamanlı araştırma kaydı"
    return first, _pair_decision(first, pro), "ilk kapanış kaydı"


def pair_coverage(forecasts, pro):
    """Separate absent records, rejected timelines and eligible snapshot origins."""
    summary = {"Pro kaydı yok": 0, "eşit pencere dışında": 0,
               "ilk kapanış kaydı": 0, "eşzamanlı araştırma kaydı": 0}
    for mid, first in forecasts.items():
        peer = pro.get(mid)
        if not peer:
            summary["Pro kaydı yok"] += 1
            continue
        _, decision, source = _closing_for_pair(first, peer)
        summary[source if decision is not None else "eşit pencere dışında"] += 1
    return summary


def comparison(joined, pro):
    """Compare archived 1X2 forecasts under a shared decision window; train on available results."""
    events = []
    for j in joined:
        t = j.tahmin
        p = pro.get(t["id"])
        if not p:
            continue
        closing, decision, _ = _closing_for_pair(t, p)
        if decision is None:
            continue
        a = _valid_vector(p, "pro")
        b = _valid_vector(closing, "kapanis")
        k = ik._index(KEYS, j.ft, j.ht)
        known = ik.result_known_at(j.sonuc, kickoff=ik.utc(t["kickoff_utc"]))
        if a and b and k is not None and known is not None:
            events.append((decision, t["id"], known, a, b, k))
    scores = {key: ik.Score() for key in ("Pro", "Kapanış", "Öğrenen karışım", "Log-Pool karışım")}
    gaps, days = [], []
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
        gaps.append(math.log(max(b[k], ik.EPS)) - math.log(max(a[k], ik.EPS)))  # Pro − Kapanış log-loss
        days.append(decision.astimezone(ik.TSI).date().toordinal())
    out = {key: value.row() for key, value in scores.items()}
    out["Pro"]["kapanisa_gore"] = paired_gap(gaps, days)
    return out


MIN_CLAIM_N = 500  # bundan az eşli maçta "üstün" etiketi konmaz


def paired_gap(gaps, days) -> dict:
    """Eşli log-loss farkı (Pro − Kapanış; negatif = Pro iyi) ve gün kümeli bootstrap 95% aralığı."""
    n = len(gaps)
    if n < 2:
        return {"n": n}
    import numpy as np

    from quantfoot.evaluation.metrics import bootstrap_mean_ci

    lo, hi = bootstrap_mean_ci(np.asarray(gaps), groups=np.asarray(days))
    mean = sum(gaps) / n
    if n < MIN_CLAIM_N:
        verdict = f"örneklem küçük (en az {MIN_CLAIM_N} eşli maç gerekir): üstünlük iddiası yok"
    elif hi < 0:
        verdict = "Pro daha iyi (aralık sıfırın altında)"
    elif lo > 0:
        verdict = "Kapanış daha iyi (aralık sıfırın üstünde)"
    else:
        verdict = "fark belirsiz (aralık sıfırı içeriyor)"
    return {"n": n, "fark": mean, "alt": lo, "ust": hi, "karar": verdict}


def goal_comparison(joined, pro):
    """Grade regulation goal families on identical recorded match/market pairs, not prices."""
    scores = {key: {"Pro": ik.Score(), "Kapanış": ik.Score()} for key in ik.SHARED_GOAL_KEYS}
    for j in joined:
        t = j.tahmin
        p = pro.get(t["id"])
        if not p or not p.get("pro_gol"):
            continue
        closing, decision, _ = _closing_for_pair(t, p)
        if decision is None or ik.result_known_at(j.sonuc, kickoff=ik.utc(t["kickoff_utc"])) is None:
            continue
        pa, pb = p["pro_gol"], closing.get("kapanis") or {}
        if not isinstance(pa, dict) or not isinstance(pb, dict):
            continue
        for key, group in scores.items():
            a, b = pa.get(key), pb.get(key)
            if any(type(v) not in (int, float) or not math.isfinite(v) or not 0 <= v <= 1 for v in (a, b)):
                continue
            won = ik.outcome(key, j.ft, None)
            if won is None:
                continue
            index = 0 if won else 1
            group["Pro"].add([a, 1.0 - a], index)
            group["Kapanış"].add([b, 1.0 - b], index)
    return {market: {name: score.row() for name, score in group.items()} for market, group in scores.items()}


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


def recent_movements(changes, days=3, per_day=300):
    """Panel copy of ``movements``: the latest ``days`` kick-off days, ``per_day`` largest changes each.

    The full list grew by ~3,000 rows a day and the 3.6 MB panel.json was rewritten every hour; raw odds stay in
    ``nesine.jsonl``. Input order (largest change first) is kept.
    """
    keep = set(sorted({x["gun"] for x in changes})[-days:])
    seen = {}
    out = []
    for x in changes:
        if x["gun"] in keep and seen.get(x["gun"], 0) < per_day:
            seen[x["gun"]] = seen.get(x["gun"], 0) + 1
            out.append(x)
    return out
