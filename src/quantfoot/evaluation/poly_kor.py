"""Prospective Polymarket comparison only; production selection never reads this ledger."""
from collections import defaultdict
import datetime as dt
import math

from quantfoot.data.fixture_identity import fixture_key
from quantfoot.data.fixture_scope import excluded
from quantfoot.data.fixture_time import fixture_time
from quantfoot.data.sharp_sources import checked_reference
from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.markets.akilli_para import capraz_sapma, likidite_agirligi, momentum
from quantfoot.markets.nesine_deger import devig_power, source_rank
from quantfoot.markets.selection_policy import valid_market_odds
from quantfoot.models.kapanis_motoru import predict_from_odds

OUTCOMES = ("MS 1", "MS X", "MS 2")
SIDES = ("HOME", "DRAW", "AWAY")
POLY_WEIGHT = .2
# Deney kolu (poly-price-flow-v2): Polymarket ağırlığı likidite ağırlığıyla ölçeklenir (akilli_para.likidite_agirligi).
# Likidite ağırlığı 0,5 olan piyasada sabit kolla aynıdır (0,2); en derin piyasada en çok 0,4, sığ piyasada 0.
POLY_WEIGHT_MAX = 2 * POLY_WEIGHT
MAX_AGE = dt.timedelta(minutes=45)
MIN_LEAD = dt.timedelta(minutes=30)


def _slot(row):
    ko, key = fixture_time(row.get("kickoff_utc")), fixture_key(row)
    return (ko, key) if ko and key and not excluded(row) else None


def _n(value, lo, hi=math.inf):
    return type(value) in (float, int) and math.isfinite(value) and lo <= value <= hi


def _depth(book):
    return isinstance(book, dict) and all(_n(book.get(k), 100) for k in ("bid_usd", "ask_usd"))


def _totals(row):
    ou = row.get("ou")
    return ou[1] if isinstance(ou, (list, tuple)) and len(ou) == 2 and ou[0] == 2.5 and valid_market_odds(ou[1], 2) else None


def _mix(a, b, w=POLY_WEIGHT):
    return [(1-w)*x + w*y for x, y in zip(a, b, strict=True)]


def _flow(price, meta):
    signals = []
    for side in SIDES:
        trade = (meta.get("side_whales") or {}).get(side) or {}
        steam = (meta.get("steam") or {}).get(side) or {}
        net, change = trade.get("net_buy_usd"), steam.get("delta_1h")
        if (not steam.get("stale_history") and _n(trade.get("count"), 1)
                and _n(net, -1e9, 1e9) and abs(net) >= 2500
                and _n(change, -1, 1) and abs(change) >= .025 and net*change > 0):
            signals.append(.08 if net > 0 else -.08)
        else:
            signals.append(0.)
    if not any(signals) or len(set(signals)) == 1:
        return None
    adjusted = [p*math.exp(d) for p, d in zip(price, signals)]
    return [p/sum(adjusted) for p in adjusted]


def freeze(predictions, baseline_refs, poly_refs, now):
    games, boards, polys = defaultdict(list), defaultdict(list), defaultdict(list)
    for row in ik.prematch(predictions).values():
        if (key := _slot(row)) and key[0]-now >= MIN_LEAD:
            games[key].append(row)
    for rows, group, is_poly in ((baseline_refs, boards, False), (poly_refs, polys, True)):
        for row in rows:
            if (key := _slot(row)) not in games:
                continue
            seen = fixture_time(row.get("fetched_utc"))
            if seen is None or not dt.timedelta(0) <= now-seen <= MAX_AGE:
                continue
            if not valid_market_odds(row.get("x12"), 3) and not (is_poly and _totals(row)):
                continue
            source = str(row.get("source") or "").casefold()
            if is_poly:
                if source != "polymarket (borsa)" or (row.get("polymarket_meta") or {}).get("is_live"):
                    continue
            elif ("polymarket" in source or "football-data" in source
                  or not any(k in source for k in ("pinnacle", "smarkets", "matchbook", "betfair"))):
                continue
            checked = checked_reference(row, now, max_age_hours=.75)
            if checked is not None:
                group[key].append((seen, checked))
    out = []
    for key, matches in sorted(games.items()):
        if len(matches) != 1 or len(polys[key]) != 1 or not boards[key]:
            continue
        pm_time, pm = polys[key][0]
        meta = pm.get("polymarket_meta") or {}
        depths = meta.get("side_depth") or {}
        if not _n(meta.get("liquidity_usd"), 1500):
            continue
        candidates = [pair for pair in boards[key] if abs(pair[0]-pm_time) <= dt.timedelta(minutes=30)]
        if not candidates:
            continue
        ranked = sorted(candidates, key=lambda x: (source_rank(x[1].get("source")), -x[0].timestamp()))
        base_time, ref = ranked[0]
        if any(ts == base_time and source_rank(r.get("source")) == source_rank(ref.get("source"))
               and (r["x12"], r.get("ou")) != (ref["x12"], ref.get("ou")) for ts,r in ranked[1:]):
            continue
        a = predict_from_odds(ref["x12"], _totals(ref))
        arms, signal = {}, None
        if (valid_market_odds(pm.get("x12"), 3) and _n(pm.get("x12_spread"), 0, .035)
                and all(_depth(depths.get(side)) for side in SIDES)):
            b = predict_from_odds(pm["x12"])
            pa, pb = ([a[o] for o in OUTCOMES], [b[o] for o in OUTCOMES])
            blended = _mix(pa, pb)
            arms["1X2"] = {"base": pa, "price": blended}
            depth = sum(float((depths.get(side) or {}).get(k) or 0) for side in SIDES for k in ("bid_usd", "ask_usd"))
            weight = likidite_agirligi(pm.get("x12_spread"), depth, meta.get("volume_usd"))
            if weight > 0:
                arms["1X2"]["liquidity"] = _mix(pa, pb, POLY_WEIGHT_MAX * weight)
                arms["1X2"]["liquidity_weight"] = round(POLY_WEIGHT_MAX * weight, 4)
            # Çapraz sapma (Polymarket - keskin, puan) ve 24/6/1 saat momentumu: ölçüm için kayda yazılır.
            signal = {"likidite_agirligi": weight, "sapma": capraz_sapma(pb, pa, None, spread=pm.get("x12_spread")),
                      "momentum": {side: momentum((meta.get("steam") or {}).get(side)) for side in SIDES}}
            if (flow := _flow(blended, meta)) is not None:
                arms["1X2"]["flow"] = flow
        if (_totals(ref) and (poly_totals := _totals(pm)) and _n(pm.get("ou_spread"), 0, .035)
                and _depth(meta.get("ou25_depth"))):
            g = a["2.5 Üst"]
            h = devig_power(poly_totals)[0]
            arms["2.5"] = {"base": [g,1-g], "price": _mix([g,1-g], [h,1-h])}
        if not arms:
            continue
        out.append({"id": matches[0]["id"], "kickoff_utc": ik.iso(key[0]), "kayit_utc": ik.iso(now),
                    "base_observed_utc": ik.iso(base_time), "poly_observed_utc": ik.iso(pm_time),
                    "base_source": ref["source"], "poly_url": meta.get("url"),
                    "poly_spread": pm.get("x12_spread"), "poly_ou_spread": pm.get("ou_spread"), "poly_liquidity_usd": meta["liquidity_usd"],
                    "version": "poly-price-flow-v2", "markets": arms,
                    **({"akilli_para": signal} if signal else {})})
    return out


def summary(rows, predictions, results):
    """Compare price arms on one sample, all three flow arms on the same smaller sample."""
    scores = {m: {a: ik.Score() for a in arms} for m,arms in (
        ("1X2", ("base", "price")), ("MS X", ("base", "price")),
        ("1X2 + akış", ("base", "price", "flow")), ("MS X + akış", ("base", "price", "flow")),
        ("1X2 + likidite", ("base", "price", "liquidity")),
        ("2.5", ("base", "price")),
    )}
    fixtures = ik.prematch(predictions)
    for mid, r in ik.verified_results(results, fixtures).items():
        row = rows.get(mid)
        if row is None or mid not in fixtures:
            continue
        ko = fixture_time(row.get("kickoff_utc"))
        stamp = fixture_time(row.get("kayit_utc"))
        base, poly = (fixture_time(row.get(k)) for k in ("base_observed_utc","poly_observed_utc"))
        if (not all((ko,stamp,base,poly)) or ko != fixture_time(fixtures[mid]["kickoff_utc"])
                or ko-stamp < MIN_LEAD or any(not dt.timedelta(0) <= stamp-v <= MAX_AGE for v in (base,poly))
                or ik.result_known_at(r,kickoff=ko) is None):
            continue
        market = row.get("markets") or {}
        for label, family, idx, binary in (
            ("1X2", "1X2", ik._index(OUTCOMES,r["ft"],None), False),
            ("MS X", "1X2", int(r["ft"][0] != r["ft"][1]), True),
            ("1X2 + akış", "1X2", ik._index(OUTCOMES,r["ft"],None), False),
            ("MS X + akış", "1X2", int(r["ft"][0] != r["ft"][1]), True),
            ("1X2 + likidite", "1X2", ik._index(OUTCOMES,r["ft"],None), False),
            ("2.5", "2.5", int(sum(r["ft"]) <= 2), False),
        ):
            arms = market.get(family) or {}
            expected = (("base","price","flow") if label.endswith("akış")
                        else ("base","price","liquidity") if label.endswith("likidite") else ("base","price"))
            size = 3 if family=="1X2" else 2
            if idx is None or not all(isinstance(arms.get(a),list) and len(arms[a])==size
                                     and all(_n(p,0,1) for p in arms[a])
                                     and abs(sum(arms[a])-1)<.002 for a in expected):
                continue
            for arm in expected:
                vec = arms[arm]
                scores[label][arm].add([vec[1], 1-vec[1]] if binary else vec, idx)
    return {m: {a:s.row() for a,s in group.items()} for m,group in scores.items()}
