"""Transfermarkt league injury/suspension pages through Firecrawl -> data/sakatlar/<code>.json.

Transfermarkt answers direct requests (Python, curl, GitHub runners) with an AWS WAF challenge, so the pages are fetched
through the Firecrawl API (key: FIRECRAWL_API_KEY, a GitHub secret) and parsed with the existing parsers in
``quantfoot.data.absences``. Runs in .github/workflows/sakatlar.yml; the daily research reads the files through
``free_absences.tm_cache_records``.

    python scripts/sakat_cek.py                 # leagues with a sharp-priced match in the next 40 h
    python scripts/sakat_cek.py --lig TR1 FR2   # given league codes only

Credits: one league = two pages (injuries + suspensions). Only leagues whose clubs play in the next 40 h according to
data/global_odds/latest/references.json are fetched; a core league never fetched yet is fetched once to learn its clubs.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import sys
import time

import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.absences import TM_BASE_URL, _name_sim, parse_tm_injuries_html, parse_tm_suspensions_html  # noqa: E402

OUT = ROOT / "data" / "sakatlar"
REFS = ROOT / "data" / "global_odds" / "latest" / "references.json"
API = "https://api.firecrawl.dev/v2/scrape"
# Leagues where sharp references (and so coupon legs) usually come from.
CORE = ("TR1", "GB1", "GB2", "GB3", "L1", "L2", "ES1", "ES2", "IT1", "IT2", "FR1", "FR2", "NL1", "NL2", "PO1", "BE1",
        "SC1", "A1", "C1", "DK1", "GR1", "PL1", "SE1", "NO1", "RU1", "BRA1", "MLS1", "AR1N", "TR2", "JAP1")
HORIZON_H = 40.0
MIN_SIM = 0.72


def scrape(url: str, key: str, timeout: int = 90, retries: int = 8, sleep=time.sleep) -> tuple[str, float]:
    """rawHtml of ``url`` and the credits it cost. Raises on a failed scrape.

    The free Firecrawl plan allows only a few requests a minute: a 429 waits (Retry-After, else 15 s) and retries."""
    for attempt in range(retries + 1):
        r = requests.post(API, timeout=timeout, headers={"Authorization": f"Bearer {key}"},
                          json={"url": url, "formats": ["rawHtml"], "proxy": "auto", "maxAge": 6 * 3600 * 1000})
        if r.status_code != 429 or attempt == retries:
            break
        try:
            wait = float(r.headers.get("Retry-After") or 15)
        except ValueError:
            wait = 15.0
        sleep(min(max(wait, 1.0), 60.0))
    r.raise_for_status()
    body = r.json()
    if not body.get("success"):
        raise RuntimeError(f"firecrawl: {body.get('error') or body}")
    data = body.get("data") or {}
    meta = data.get("metadata") or {}
    if meta.get("statusCode") not in (None, 200):
        raise RuntimeError(f"transfermarkt status {meta.get('statusCode')}")
    return data.get("rawHtml") or "", float(meta.get("creditsUsed") or 0)


def fetch_league(code: str, key: str) -> dict:
    """Same shape as ``absences.fetch_tm_league`` plus ``fetched_utc`` / ``credits``."""
    out = {"code": code, "ok": False, "clubs": {}, "injuries": {}, "suspensions": {}, "credits": 0.0}
    html, cr = scrape(f"{TM_BASE_URL}/x/verletztespieler/wettbewerb/{code}", key)
    out["credits"] += cr
    clubs, inj = parse_tm_injuries_html(html, code)
    out["clubs"].update(clubs)
    out["injuries"].update(inj)
    html, cr = scrape(f"{TM_BASE_URL}/x/sperrenausfaelle/wettbewerb/{code}", key)
    out["credits"] += cr
    clubs2, sus = parse_tm_suspensions_html(html, code)
    for cid, c in clubs2.items():
        out["clubs"].setdefault(cid, c)
    out["suspensions"].update(sus)
    # The injury page carries the full standings table, so an empty club list means the page did not parse.
    out["ok"] = bool(out["clubs"])
    out["fetched_utc"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    return out


def upcoming_teams(refs_path: Path = REFS, now: dt.datetime | None = None, horizon_h: float = HORIZON_H) -> set[str]:
    now = now or dt.datetime.now(dt.timezone.utc)
    try:
        refs = json.loads(refs_path.read_text(encoding="utf-8")).get("references") or []
    except (OSError, ValueError):
        return set()
    teams = set()
    for r in refs:
        try:
            ko = dt.datetime.fromisoformat(str(r.get("kickoff_utc")).replace("Z", "+00:00"))
        except ValueError:
            continue
        if ko.tzinfo is None:
            ko = ko.replace(tzinfo=dt.timezone.utc)
        if 0 <= (ko - now).total_seconds() / 3600 <= horizon_h:
            teams.update(t for t in (r.get("home"), r.get("away")) if t)
    return teams


def pick_leagues(teams: set[str], out_dir: Path = OUT, core: tuple[str, ...] = CORE) -> list[str]:
    """Core leagues with a club playing soon (by the clubs stored last time) plus core leagues never fetched."""
    picked = []
    for code in core:
        f = out_dir / f"{code}.json"
        if not f.exists():
            picked.append(code)
            continue
        try:
            clubs = json.loads(f.read_text(encoding="utf-8")).get("clubs") or {}
        except ValueError:
            picked.append(code)
            continue
        names = [c.get("name") or "" for c in clubs.values()]
        if any(_name_sim(t, n) >= MIN_SIM for t in teams for n in names):
            picked.append(code)
    return picked


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lig", nargs="*", help="TM league codes (default: picked from upcoming sharp-priced matches)")
    a = ap.parse_args()
    key = os.environ.get("FIRECRAWL_API_KEY", "").strip()
    if not key:
        print("FIRECRAWL_API_KEY yok", file=sys.stderr)
        return 2
    OUT.mkdir(parents=True, exist_ok=True)
    codes = a.lig or pick_leagues(upcoming_teams())
    print(f"ligler ({len(codes)}): {' '.join(codes)}")
    total, failed = 0.0, []
    for code in codes:
        try:
            d = fetch_league(code, key)
        except Exception as exc:  # noqa: BLE001 - one league failing must not stop the rest
            failed.append(code)
            print(f"{code}: HATA {type(exc).__name__}: {exc}")
            continue
        total += d["credits"]
        n_inj = sum(len(v) for v in d["injuries"].values())
        n_sus = sum(len(v) for v in d["suspensions"].values())
        print(f"{code}: kulüp {len(d['clubs'])}, sakat {n_inj}, cezalı {n_sus}, kredi {d['credits']:g}")
        if d["ok"]:  # never replace a good file with an unparsed page
            (OUT / f"{code}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        else:
            failed.append(code)
    print(f"toplam kredi {total:g}; başarısız: {' '.join(failed) or '-'}")
    return 1 if codes and len(failed) == len(codes) else 0


if __name__ == "__main__":
    raise SystemExit(main())
