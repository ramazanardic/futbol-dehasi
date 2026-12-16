"""ESPN herkese açık lig scoreboard'undan (``/soccer/<slug>/scoreboard?dates=YYYYMMDD``) biten maçları indirir.

``/soccer/all`` taraması (scripts/arsiv_espn_tara.py) bazı ligleri eksik getiriyor (ör. por.1 2026/27: 27 maç); lig
bazlı uç tam liste verir. Günde lig başına 1 istek, nazik hız (~3 istek/sn). Yalnız sonuç satırı saklanır; ESPN bu
uçta İY skoru vermez, bu yüzden iy_* BOŞ kalır (uydurulmaz). Son toplama denemesi ayrıca
``<lig>.collection-audit.json`` dosyasında gün gün raporlanır; arşiv birleştiricisi bu dosyayı okumaz.

    python scripts/espn_lig_tara.py --lig por.1 rus.1 --bas 2026-07-01 --bit 2026-11-28 --cikti /workspace/arsiv_ham/espn_lig
"""

from __future__ import annotations

import argparse
import datetime as dt
import gzip
import json
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from quantfoot.data.arsiv import espn_completed_phase  # noqa: E402
from quantfoot.data.fixture_time import fixture_time  # noqa: E402

URL = "https://site.api.espn.com/apis/site/v2/sports/soccer/{slug}/scoreboard"
UA = {"User-Agent": "QuantFoot/3.0 (kisisel futbol arastirmasi; dusuk hizli okuma)"}


def compact(payload: dict, slug: str) -> list[dict]:
    out = []
    for event in payload["events"]:
        try:
            comp, = event["competitions"]
            phase = espn_completed_phase(comp["status"]["type"])
            kickoff = fixture_time(event["date"])
            raw_id = event.get("id")
            if phase is None or kickoff is None or not isinstance(raw_id, (str, int)) or not str(raw_id).isdigit():
                continue
            home, = [c for c in comp["competitors"] if c.get("homeAway") == "home"]
            away, = [c for c in comp["competitors"] if c.get("homeAway") == "away"]
            h, a = (c["team"]["displayName"].strip() for c in (home, away))
            scores = [str(c.get("score")) for c in (home, away)]
            if not h or not a or h == a or not all(v.isascii() and v.isdigit() for v in scores):
                continue
            hg, ag = map(int, scores)
            out.append({"d": kickoff.date().isoformat(), "t": kickoff.strftime("%H:%M"), "l": slug, "h": h,
                        "a": a, "hg": hg, "ag": ag, "st": phase, "id": str(raw_id)})
        except (KeyError, ValueError, TypeError, AttributeError):
            continue
    return out


def fetch(slug: str, day: dt.date, s: requests.Session, *, audit: dict | None = None) -> list[dict] | None:
    def record(status, http_status=None, raw_events=None, accepted=None):
        if audit is not None:
            audit.update(status=status, http_status=http_status, raw_events=raw_events,
                         accepted_results=accepted, attempts=t + 1)

    for t in range(3):
        try:
            r = s.get(URL.format(slug=slug), params={"dates": day.strftime("%Y%m%d"), "limit": 200}, timeout=30)
            if r.status_code == 200:
                try:
                    payload = r.json()
                except ValueError:
                    record("invalid_json", 200)
                    time.sleep(2 * (t + 1))
                    continue
                if isinstance(payload, dict) and isinstance(payload.get("events"), list):
                    rows = compact(payload, slug)
                    count = len(payload["events"])
                    status = "results" if rows else "no_accepted_results" if count else "source_empty"
                    record(status, 200, count, len(rows))
                    return rows
                record("invalid_schema", 200)
                return None
            record("http_error", r.status_code)
            if r.status_code in (400, 404):
                return None
        except requests.RequestException:
            record("request_error")
        time.sleep(2 * (t + 1))
    return None


def run(slugs: list[str], start: dt.date, end: dt.date, out: Path, gap: float = 0.3) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    s = requests.Session()
    s.headers.update(UA)
    res = {}
    for slug in slugs:
        rows, conflict, fail = {}, set(), 0
        daily = []
        day = start
        while day <= end:
            evidence = {}
            got = fetch(slug, day, s, audit=evidence)
            daily.append({"date": day.isoformat(), "observed_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
                          **evidence})
            if got is None:
                fail += 1
            for r in got or []:
                key = r["id"]
                if key in rows and rows[key] != r:
                    conflict.add(key)
                rows.setdefault(key, r)
            day += dt.timedelta(days=1)
            time.sleep(gap)
        written = not fail and not conflict
        if written:
            path = out / f"{slug}.jsonl.gz"
            temp = path.with_suffix(".gz.tmp")
            with gzip.open(temp, "wt", encoding="utf-8") as g:
                for r in sorted(rows.values(), key=lambda x: (x["d"], x["t"], x["id"])):
                    g.write(json.dumps(r, ensure_ascii=False) + "\n")
            temp.replace(path)
        res[slug] = {"mac": len(rows), "basarisiz_gun": fail, "kimlik_celiskisi": len(conflict), "yazildi": written}
        audit_path = out / f"{slug}.collection-audit.json"
        audit_temp = audit_path.with_suffix(".json.tmp")
        audit_temp.write_text(json.dumps({"league": slug, "summary": res[slug], "days": daily},
                                         ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        audit_temp.replace(audit_path)
        print(slug, res[slug], flush=True)
    return res


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--lig", nargs="+", required=True)
    ap.add_argument("--bas", type=dt.date.fromisoformat, required=True)
    ap.add_argument("--bit", type=dt.date.fromisoformat, default=dt.date.today())
    ap.add_argument("--cikti", type=Path, default=Path("/workspace/arsiv_ham/espn_lig"))
    a = ap.parse_args()
    if a.bas > a.bit:
        ap.error("--bas, --bit tarihinden sonra olamaz")
    if not all(r["yazildi"] for r in run(a.lig, a.bas, a.bit, a.cikti).values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
