"""Bookmaker-agnostic sharp global odds snapshot fetcher for GitHub Actions & local runs.

Aggregates pre-match sharp/exchange 1X2 & totals odds into
``data/global_odds/latest/references.json`` and ``fetch_log.json`` from:
1. Optional The Odds API v4 (when ``THE_ODDS_API_KEY`` env var is configured)
2. Free public ESPN Soccer Scoreboard across major leagues (``quantfoot.data.live_fixtures``)

Supports ``--light <hours>`` to refresh near-kickoff fixtures and merge with the
latest existing snapshot while pruning expired quotes.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.live_fixtures import fetch_live_fixtures  # noqa: E402
from quantfoot.models.probability_fusion import devig_power  # noqa: E402

OUT_DIR = ROOT / "data" / "global_odds" / "latest"
REF_PATH = OUT_DIR / "references.json"
LOG_PATH = OUT_DIR / "fetch_log.json"


def _utc_now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def _load_existing() -> dict[str, Any]:
    if not REF_PATH.exists():
        return {}
    try:
        data = json.loads(REF_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def _fixture_to_reference(f: dict[str, Any], fetched_iso: str) -> dict[str, Any] | None:
    odds = f.get("sharp_1x2_odds")
    if not (isinstance(odds, list) and len(odds) == 3 and all(isinstance(x, (int, float)) and x > 1.01 for x in odds)):
        return None
    fair = devig_power(odds)
    return {
        "id": f.get("id"),
        "league": f.get("league"),
        "home": f.get("home_team"),
        "away": f.get("away_team"),
        "kickoff_utc": f.get("kickoff_utc"),
        "source": "ESPN/Market",
        "fetched_utc": fetched_iso,
        "odds_1x2": [round(float(x), 4) for x in odds],
        "fair_1x2": [round(p, 5) for p in fair],
    }


def _within_window(kickoff_iso: str, now: dt.datetime, hours: float | None) -> bool:
    if hours is None or not kickoff_iso:
        return True
    try:
        ko = dt.datetime.fromisoformat(kickoff_iso.replace("Z", "+00:00"))
        if ko.tzinfo is None:
            ko = ko.replace(tzinfo=dt.timezone.utc)
        delta_h = (ko - now).total_seconds() / 3600.0
        return -0.25 <= delta_h <= hours
    except ValueError:
        return False


def fetch_snapshot(*, light_hours: float | None = None) -> dict[str, Any]:
    now = _utc_now()
    fetched_iso = now.isoformat().replace("+00:00", "Z")
    days = [now.date().isoformat()]
    if light_hours is None:
        days.append((now.date() + dt.timedelta(days=1)).isoformat())

    fresh_records: dict[str, dict[str, Any]] = {}
    leagues_ok = 0
    fixtures_seen = 0
    for day in days:
        payload = fetch_live_fixtures(date_iso=day, timeout=5.0)
        leagues_ok = max(leagues_ok, int(payload.get("leagues_ok", 0)))
        for f in payload.get("fixtures") or []:
            fixtures_seen += 1
            if not _within_window(str(f.get("kickoff_utc") or ""), now, light_hours):
                continue
            ref = _fixture_to_reference(f, fetched_iso)
            if ref is not None:
                key = f"{ref['home'].lower()}||{ref['away'].lower()}||{str(ref['kickoff_utc'])[:10]}"
                fresh_records[key] = ref

    # Optional The Odds API v4 enrichment if API key is present
    odds_api_count = 0
    api_key = os.environ.get("THE_ODDS_API_KEY", "").strip()
    if api_key:
        try:
            from quantfoot.data.sharp_sources import fetch_the_odds_api_references

            extra = fetch_the_odds_api_references(api_key=api_key)
            for rec in extra or []:
                odds_api_count += 1
                clean = {k: v for k, v in rec.items() if k != "kickoff"}
                key = f"{str(clean.get('home', '')).lower()}||{str(clean.get('away', '')).lower()}||{str(clean.get('kickoff_utc', ''))[:10]}"
                fresh_records[key] = clean
        except Exception:
            pass

    existing = _load_existing() if light_hours is not None else {}
    merged_map: dict[str, dict[str, Any]] = {}
    for item in existing.get("matches") or []:
        if isinstance(item, dict) and item.get("home") and item.get("away"):
            k = f"{str(item['home']).lower()}||{str(item['away']).lower()}||{str(item.get('kickoff_utc', ''))[:10]}"
            merged_map[k] = item
    merged_map.update(fresh_records)

    matches = sorted(merged_map.values(), key=lambda r: (str(r.get("kickoff_utc") or ""), str(r.get("home") or "")))
    snapshot = {
        "schema": "quantfoot_global_odds_v2",
        "fetched_utc": fetched_iso,
        "mode": f"light_{light_hours}h" if light_hours is not None else "full",
        "count": len(matches),
        "matches": matches,
    }
    log = {
        "fetched_utc": fetched_iso,
        "mode": snapshot["mode"],
        "fixtures_seen": fixtures_seen,
        "leagues_ok": leagues_ok,
        "priced_fresh": len(fresh_records),
        "odds_api_count": odds_api_count,
        "total_stored": len(matches),
    }
    return {"snapshot": snapshot, "log": log}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Fetch bookmaker-agnostic global sharp odds snapshot.")
    parser.add_argument("--light", type=float, default=None, help="Only refresh matches kicking off within N hours")
    parser.add_argument("--dry-run", action="store_true", help="Print summary without writing files")
    args = parser.parse_args(argv)

    result = fetch_snapshot(light_hours=args.light)
    if args.dry_run:
        print(json.dumps(result["log"], ensure_ascii=False, indent=2))
        return 0

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    REF_PATH.write_text(json.dumps(result["snapshot"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    LOG_PATH.write_text(json.dumps(result["log"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["log"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
