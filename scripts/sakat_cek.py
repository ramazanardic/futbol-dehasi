"""Transfermarkt league injury/suspension pages through Firecrawl -> data/sakatlar/<code>.json.

Transfermarkt answers direct requests (Python, curl, GitHub runners) with an AWS WAF challenge, so the pages are fetched
through the Firecrawl API (key: FIRECRAWL_API_KEY, a GitHub secret) and parsed with the existing parsers in
``quantfoot.data.absences``. Called by scripts/gunun_maclari.py when the daily research runs, and by
.github/workflows/sakatlar.yml on a manual run (its schedule is off since 11 Dec); the daily research reads the files through
``free_absences.tm_cache_records``.

    python scripts/sakat_cek.py                 # leagues with a sharp-priced match in the next 40 h
    python scripts/sakat_cek.py --lig TR1 FR2   # given league codes only

Credits: one league = two pages (injuries + suspensions). Only leagues whose clubs play in the next 40 h according to
data/global_odds/latest/references.json are fetched; a core league never fetched yet is fetched once to learn its clubs.

Player importance: for clubs that play in the next 40 h and have someone out, the season squad page (minutes, goals,
assists) is fetched into data/sakatlar/kadro/<club_id>.json, at most once a week per club and at most ``--kadro-limit``
clubs per run (one credit each). ``free_absences.tm_cache_records`` uses it to mark GK1 / top scorer / core players.

Without API credits (402) the run only warns and exits 0. The same pages can be fetched elsewhere (e.g. by an AI
assistant's own scraping tool during the daily research, see AGENTS.md and scripts/gunun_maclari.py) and imported with
the same parsers:

    python scripts/sakat_cek.py --plan                  # page URLs due now and the file name to save each under
    python scripts/sakat_cek.py --html-dir DIR [--lig ...]   # parse DIR/<name>.html|.json -> data/sakatlar/
A saved page is either raw HTML or a Firecrawl result JSON with a ``rawHtml`` field.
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

from quantfoot.data.absences import (  # noqa: E402
    TM_BASE_URL, _name_sim, parse_tm_injuries_html, parse_tm_squad_stats_html, parse_tm_suspensions_html)

OUT = ROOT / "data" / "sakatlar"
REFS = ROOT / "data" / "global_odds" / "latest" / "references.json"
API = "https://api.firecrawl.dev/v2/scrape"
# Leagues where sharp references (and so coupon legs) usually come from.
CORE = ("TR1", "GB1", "GB2", "GB3", "L1", "L2", "ES1", "ES2", "IT1", "IT2", "FR1", "FR2", "NL1", "NL2", "PO1", "BE1",
        "SC1", "A1", "C1", "DK1", "GR1", "PL1", "SE1", "NO1", "RU1", "BRA1", "MLS1", "AR1N", "TR2", "JAP1")
HORIZON_H = 40.0
MIN_SIM = 0.72
SQUAD_DIR = OUT / "kadro"
SQUAD_MAX_AGE_D = 7.0
SQUAD_LIMIT = 25
# The job runs after every global-odds refresh as well as on its own cron (GitHub starts that cron 9-15 h late), so a
# league fetched in the last REFETCH_H hours is skipped: Transfermarkt changes slowly and each league costs 2 credits.
REFETCH_H = 8.0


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


def league_urls(code: str) -> tuple[str, str]:
    return (f"{TM_BASE_URL}/x/verletztespieler/wettbewerb/{code}", f"{TM_BASE_URL}/x/sperrenausfaelle/wettbewerb/{code}")


def squad_url(club_id: str) -> str:
    return f"{TM_BASE_URL}/x/leistungsdaten/verein/{club_id}/plus/1"


def page_name(url: str) -> str:
    """File stem a saved page is looked up under: <code>_sakat, <code>_ceza or kadro_<club_id>."""
    parts = url.rstrip("/").split("/")
    if "verletztespieler" in parts:
        return f"{parts[-1]}_sakat"
    if "sperrenausfaelle" in parts:
        return f"{parts[-1]}_ceza"
    if "leistungsdaten" in parts:
        return f"kadro_{parts[parts.index('verein') + 1]}"
    raise ValueError(f"unknown Transfermarkt page: {url}")


def saved_page_getter(html_dir: Path):
    """``get(url) -> (html, 0.0)`` reading pages saved under ``page_name(url)``; FileNotFoundError if missing."""
    def get(url: str) -> tuple[str, float]:
        stem = page_name(url)
        for ext in (".html", ".json"):
            f = html_dir / f"{stem}{ext}"
            if f.exists():
                text = f.read_text(encoding="utf-8")
                if ext == ".json":
                    payload = json.loads(text)
                    text = payload.get("rawHtml") or (payload.get("data") or {}).get("rawHtml") or ""
                return text, 0.0
        raise FileNotFoundError(f"{stem}.html/.json not in {html_dir}")
    return get


def _has_page(html_dir: Path, url: str) -> bool:
    return any((html_dir / f"{page_name(url)}{ext}").exists() for ext in (".html", ".json"))


def fetch_league(code: str, key: str | None = None, get=None) -> dict:
    """Same shape as ``absences.fetch_tm_league`` plus ``fetched_utc`` / ``credits``."""
    get = get or (lambda url: scrape(url, key))
    inj_url, sus_url = league_urls(code)
    out = {"code": code, "ok": False, "clubs": {}, "injuries": {}, "suspensions": {}, "credits": 0.0}
    html, cr = get(inj_url)
    out["credits"] += cr
    clubs, inj = parse_tm_injuries_html(html, code)
    out["clubs"].update(clubs)
    out["injuries"].update(inj)
    html, cr = get(sus_url)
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


def pick_leagues(teams: set[str], out_dir: Path = OUT, core: tuple[str, ...] = CORE, now: dt.datetime | None = None,
                 fresh_h: float = REFETCH_H) -> list[str]:
    """Core leagues with a club playing soon (by the clubs stored last time) plus core leagues never fetched.

    A league whose good file is younger than ``fresh_h`` hours is skipped."""
    now = now or dt.datetime.now(dt.timezone.utc)
    picked = []
    for code in core:
        f = out_dir / f"{code}.json"
        if not f.exists():
            picked.append(code)
            continue
        try:
            payload = json.loads(f.read_text(encoding="utf-8"))
            clubs = payload.get("clubs") or {}
        except ValueError:
            picked.append(code)
            continue
        try:
            fetched = dt.datetime.fromisoformat(str(payload.get("fetched_utc")))
            age_h = (now - fetched).total_seconds() / 3600 if fetched.utcoffset() is not None else None
        except ValueError:
            age_h = None
        if payload.get("ok") and age_h is not None and 0 <= age_h < fresh_h:
            continue
        names = [c.get("name") or "" for c in clubs.values()]
        if any(_name_sim(t, n) >= MIN_SIM for t in teams for n in names):
            picked.append(code)
    return picked


def _age_days(path: Path, now: dt.datetime) -> float | None:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
        fetched = dt.datetime.fromisoformat(payload["fetched_utc"])
        if not payload.get("ok") or str(payload.get("club_id")) != path.stem or fetched.utcoffset() is None:
            return None
        return (now - fetched).total_seconds() / 86400
    except (OSError, ValueError, KeyError, TypeError, OverflowError):
        return None


def squad_targets(teams: set[str], out_dir: Path = OUT, squad_dir: Path | None = None, now: dt.datetime | None = None,
                  max_age_d: float = SQUAD_MAX_AGE_D) -> list[str]:
    """Club ids playing soon with at least one absence and no squad file fresher than ``max_age_d``; most absences first."""
    now = now or dt.datetime.now(dt.timezone.utc)
    squad_dir = squad_dir or out_dir / "kadro"
    found: dict[str, int] = {}
    for f in sorted(out_dir.glob("*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
            fetched = dt.datetime.fromisoformat(d["fetched_utc"])
            if (not d.get("ok") or fetched.utcoffset() is None
                    or not dt.timedelta() <= now - fetched <= dt.timedelta(hours=36)):
                continue
        except (OSError, ValueError, KeyError, TypeError, OverflowError):
            continue
        for cid, club in (d.get("clubs") or {}).items():
            n_out = len((d.get("injuries") or {}).get(cid) or []) + len((d.get("suspensions") or {}).get(cid) or [])
            if not n_out or not any(_name_sim(t, club.get("name") or "") >= MIN_SIM for t in teams):
                continue
            age = _age_days(squad_dir / f"{cid}.json", now)
            if age is None or not 0 <= age <= max_age_d:
                found[cid] = max(found.get(cid, 0), n_out)
    return sorted(found, key=lambda c: (-found[c], c))


def fetch_squad(club_id: str, key: str | None = None, get=None) -> dict:
    get = get or (lambda url: scrape(url, key))
    html, cr = get(squad_url(club_id))
    d = parse_tm_squad_stats_html(html, club_id)
    d["credits"] = cr
    d["fetched_utc"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    return d


def _out_of_credits(what: str) -> int:
    """No Firecrawl credits (402) is not a code failure: the daily research fetches the same pages with the session's
    own tools (AGENTS.md, scripts/gunun_maclari.py --plan / --html-dir). Warn and exit 0 so the job is not red; leagues
    fetched before the 402 are still written and committed."""
    print(f"::warning title=sakatlar::Firecrawl kredisi bitti (402); {what} yenilenemedi. Günlük araştırma "
          "sayfaları kendi araçlarıyla çeker (AGENTS.md).")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lig", nargs="*", help="TM league codes (default: picked from upcoming sharp-priced matches)")
    ap.add_argument("--kadro-limit", type=int, default=SQUAD_LIMIT,
                    help=f"most club squad pages per run, one credit each (default {SQUAD_LIMIT}; 0 = none)")
    ap.add_argument("--plan", action="store_true",
                    help="print the pages due now (URL and file name) without fetching anything")
    ap.add_argument("--html-dir", type=Path,
                    help="parse pages saved in this directory instead of calling the Firecrawl API")
    a = ap.parse_args()
    teams = upcoming_teams()
    codes = a.lig or pick_leagues(teams)
    if a.plan:
        squads = squad_targets(teams)[:max(0, a.kadro_limit)]
        for code in codes:
            for url in league_urls(code):
                print(f"{page_name(url)}\t{url}")
        for cid in squads:
            print(f"{page_name(squad_url(cid))}\t{squad_url(cid)}")
        print(f"# {len(codes)} lig, {len(squads)} kadro sayfası (kadro listesi taze lig dosyalarından; "
              "lig dosyaları içe aktarıldıktan sonra --plan tekrar çalıştırılmalı)", file=sys.stderr)
        return 0
    get = None
    key = ""
    if a.html_dir:
        get = saved_page_getter(a.html_dir)
    else:
        key = os.environ.get("FIRECRAWL_API_KEY", "").strip()
        if not key:
            print("FIRECRAWL_API_KEY yok", file=sys.stderr)
            return 2
    OUT.mkdir(parents=True, exist_ok=True)
    if a.html_dir and not a.lig:  # import only what was saved
        codes = [c for c in codes if all(_has_page(a.html_dir, u) for u in league_urls(c))]
    print(f"ligler ({len(codes)}): {' '.join(codes)}")
    total, failed = 0.0, []
    for code in codes:
        try:
            d = fetch_league(code, key, get)
        except requests.HTTPError as exc:
            if exc.response is not None and exc.response.status_code == 402:
                return _out_of_credits(f"{code} ve kalan ligler")
            failed.append(code)
            print(f"{code}: HATA {type(exc).__name__}: {exc}")
            continue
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
    squads = squad_targets(teams)[:max(0, a.kadro_limit)]
    if a.html_dir:
        squads = [c for c in squads if _has_page(a.html_dir, squad_url(c))]
    if squads:
        SQUAD_DIR.mkdir(parents=True, exist_ok=True)
    n_ok = 0
    for cid in squads:
        try:
            d = fetch_squad(cid, key, get)
        except requests.HTTPError as exc:
            if exc.response is not None and exc.response.status_code == 402:
                return _out_of_credits(f"kadro {cid} ve kalan kadrolar")
            print(f"kadro {cid}: HATA {exc}")
            continue
        except Exception as exc:  # noqa: BLE001
            print(f"kadro {cid}: HATA {type(exc).__name__}: {exc}")
            continue
        total += d["credits"]
        if d.get("ok") and d.get("players"):
            n_ok += 1
            (SQUAD_DIR / f"{cid}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"kadro sayfası {n_ok}/{len(squads)}")
    print(f"toplam kredi {total:g}; başarısız: {' '.join(failed) or '-'}")
    return 1 if failed or n_ok < len(squads) else 0


if __name__ == "__main__":
    raise SystemExit(main())
