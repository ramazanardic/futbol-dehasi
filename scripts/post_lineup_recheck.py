"""Evidence and comparison for a post-lineup coupon recheck (no mutation of picks)."""

from __future__ import annotations

from datetime import timedelta
import json
import math

from quantfoot.evaluation.forecast_timing import aware_timestamp
from quantfoot.strategy.kupon_modu import is_known_sharp_ref

MAX_AGE = timedelta(minutes=10)


def confirmed_xi(summary, event_id, kickoff, starters):
    if not isinstance(summary, dict):
        return None
    header = summary.get("header") or {}
    comps = header.get("competitions") or []
    if str(header.get("id")) != event_id or len(comps) != 1:
        return None
    comp = comps[0]
    ts = aware_timestamp(comp.get("date"))
    if ts is None or abs(ts - kickoff) > timedelta(minutes=15):
        return None
    competitors = comp.get("competitors") or []
    sides = {t.get("homeAway"): (t.get("team") or {}).get("id") for t in competitors}
    if len(competitors) != 2 or set(sides) != {"home", "away"} or not all(sides.values()):
        return None
    if str(sides["home"]) == str(sides["away"]):
        return None
    x = []
    for side in ("home", "away"):
        entries = starters(summary, str(sides[side]))
        ids = {str(p["id"]) for p in entries if p.get("id") not in (None, "")}
        if len(entries) != 11 or len(ids) != 11:
            return None
        x.append(tuple(sorted(ids)))
    return tuple(x) if set(x[0]).isdisjoint(x[1]) else None


def first_seen(state, fixture, kickoff, xi, now):
    """Retain the first observation only for the exact same two starting elevens."""
    record = json.dumps([fixture["code"], fixture["home"], fixture["away"], kickoff.isoformat(),
                         fixture["research"]["espn_event"]], ensure_ascii=False, separators=(",", ":"))
    token = [list(ids) for ids in xi]
    old = state.get(record)
    previous = aware_timestamp(old.get("at")) if isinstance(old, dict) and old.get("xi") == token else None
    if previous is not None and previous <= now < kickoff:
        return previous
    state[record] = {"xi": token, "at": now.isoformat()}
    return now


def _number(v):
    try:
        result = float(v)
        return result if not isinstance(v, bool) and math.isfinite(result) else None
    except (TypeError, ValueError, OverflowError):
        return None


def compare_leg(leg, kickoff, lineup_seen, now, fresh):
    old = _number(leg.get("p_raw"))
    old = old if old is not None and 0 < old < 1 else None
    row = {"code": leg["code"], "match": leg["match"], "selection": leg.get("selection"),
           "key": leg.get("key"), "kickoff_iso": kickoff.isoformat(), "same_reference_source": False,
           "old_p": old, "new_p": None, "delta_pp": None, "odds": None,
           "lineup_seen": lineup_seen.isoformat(), "status": "fresh_price_unverified",
           "comparison_kind": "market_refresh", "player_impact_measured": False}
    if not lineup_seen <= now < kickoff:
        row["status"] = "outside_prematch"
        return row
    if old is None:
        row["status"] = "original_raw_probability_missing"
        return row
    if (not isinstance(fresh, dict) or fresh.get("code") != leg["code"]
            or not fresh.get("home") or not fresh.get("away")
            or f"{fresh['home']} - {fresh['away']}" != leg["match"]
            or aware_timestamp(fresh.get("kickoff_iso")) != kickoff or fresh.get("status") != "fiyatlandı"):
        return row
    captured = aware_timestamp(fresh.get("nesine_captured_utc"))
    if captured is None or captured < lineup_seen or not timedelta() <= now - captured <= MAX_AGE:
        return row
    key = leg.get("key")
    picks = [s for s in fresh.get("selections") or [] if isinstance(s, dict) and key and s.get("key") == key]
    if len(picks) != 1 or picks[0].get("direct") is not True:
        return row
    pick = picks[0]
    source, members = pick.get("clv_ref_source"), pick.get("reference_members")
    if not isinstance(source, str) or not is_known_sharp_ref(source) or not isinstance(members, list) or len(members) != 1:
        return row
    member = members[0]
    ref_at = aware_timestamp(member.get("at")) if isinstance(member, dict) else None
    if (ref_at is None or member.get("source") != source or ref_at < lineup_seen or ref_at > captured
            or not timedelta() <= now - ref_at <= MAX_AGE):
        return row
    p, odds = _number(pick.get("fair_prob")), _number(pick.get("odds"))
    if p is None or not 0 < p < 1 or odds is None or odds <= 1:
        return row
    opening = leg.get("opening_reference")
    comparable = False
    if isinstance(opening, dict):
        old_at = aware_timestamp(opening.get("at"))
        original_p = _number(opening.get("fair_prob"))
        comparable = (opening.get("source") == source and old_at is not None and old_at < lineup_seen
                      and original_p is not None and abs(old - original_p) <= 1e-6)
    return {**row, "status": "refreshed", "new_p": p, "delta_pp": round((p - old) * 100, 3),
            "same_reference_source": comparable,
            "odds": odds, "source": source, "price_at": ref_at.isoformat(), "nesine_at": captured.isoformat()}
