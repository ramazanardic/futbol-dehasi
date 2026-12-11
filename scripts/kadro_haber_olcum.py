"""Kadro haberleri piyasa fiyatına ne kadar ve ne zaman yansıyor? Git geçmişinden ölçüm.

``data/sakatlar`` (Transfermarkt sakat/cezalı) ve ``data/global_odds/latest/references.json`` (keskin fiyat)
git'e zaman damgalı işlendiği için geçmiş commit'ler ücretsiz bir "haber + fiyat" kaydıdır. Her yeni eksik
(ya da dönen) oyuncu için takımın bir sonraki maçı bulunur ve şu fiyatlar karşılaştırılır:

- **önce:** haber görülmeden önceki son fiyat,
- **sonra:** haber görüldükten sonraki ilk fiyat (bizim girebileceğimiz en erken an),
- **kapanış:** başlama saatinden önceki son fiyat.

Beklenen kayma ``kadro_haber.adjust`` ile önceki fiyattan hesaplanır. Sonuçlar ``reports/research/kadro_haber.json``.

    python scripts/kadro_haber_olcum.py
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import datetime as dt
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.markets import kadro_haber as kh  # noqa: E402

REFS = "data/global_odds/latest/references.json"
OUT = ROOT / "reports" / "research" / "kadro_haber.json"
SELS = ("1", "X", "2", "U2.5", "A2.5")


def git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True).stdout


def commits(path: str, ref: str) -> list[str]:
    out = git("log", "--format=%H", "--reverse", ref, "--", path).decode().split()
    return out


def sakatlar_snapshots(ref: str) -> list[dict[str, dict]]:
    """Her commit için {lig: (lig verisi, {kulüp: kadro})}."""
    snaps = []
    for sha in commits("data/sakatlar", ref):
        raw = git("archive", sha, "data/sakatlar")
        leagues, squads = {}, {}
        with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
            for m in tar.getmembers():
                if not m.isfile() or not m.name.endswith(".json"):
                    continue
                try:
                    data = json.loads(tar.extractfile(m).read())
                except (ValueError, AttributeError):
                    continue
                parts = m.name.split("/")
                if len(parts) == 4 and parts[2] == "kadro":
                    squads[parts[3][:-5]] = data
                elif len(parts) == 3:
                    leagues[parts[2][:-5]] = data
        snaps.append({"sha": sha, "leagues": leagues, "squads": squads})
    return snaps


def price_series(ref: str) -> dict[tuple, list[tuple[dt.datetime, dict, dict]]]:
    series: dict[tuple, dict[str, tuple]] = defaultdict(dict)
    for sha in commits(REFS, ref):
        try:
            data = json.loads(git("show", f"{sha}:{REFS}"))
        except (subprocess.CalledProcessError, ValueError):
            continue
        snap_t = kh.parse_utc(data.get("generated_utc"))
        for r in data.get("references") or []:
            t = kh.parse_utc(r.get("fetched_utc")) or snap_t
            probs = kh.price_probs(r)
            if t is None or probs is None:
                continue
            series[kh.match_key(r)][t.isoformat()] = (t, probs, r)
    return {k: sorted(v.values(), key=lambda x: x[0]) for k, v in series.items()}


def at_or_before(rows, t):
    prev = [r for r in rows if r[0] <= t]
    return prev[-1] if prev else None


def first_after(rows, t):
    nxt = [r for r in rows if r[0] > t]
    return nxt[0] if nxt else None


def b365(ref: dict, sel: str) -> float | None:
    books = ref.get("books_x12") or {}
    odds = books.get("B365")
    idx = {"1": 0, "X": 1, "2": 2}.get(sel)
    if not odds or idx is None or len(odds) != 3:
        return None
    return float(odds[idx])


def boot(values: np.ndarray, rng, n: int = 2000) -> list[float]:
    if len(values) < 3:
        return [float("nan"), float("nan")]
    means = [values[rng.integers(0, len(values), len(values))].mean() for _ in range(n)]
    return [round(float(np.percentile(means, 2.5)), 4), round(float(np.percentile(means, 97.5)), 4)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default="origin/main")
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()

    effects = kh.load_effects()
    snaps = sakatlar_snapshots(args.ref)
    series = price_series(args.ref)
    refs_all = [rows[-1][2] for rows in series.values()]

    # Haberler: her lig için ardışık farklı görüntüler.
    events = []
    hist: dict[str, list[dict]] = defaultdict(list)
    for snap in snaps:
        for code, league in snap["leagues"].items():
            h = hist[code]
            if not league.get("ok") or (h and h[-1].get("fetched_utc") == league.get("fetched_utc")):
                continue
            h.append(league)
            if len(h) < 3:
                continue
            t = kh.parse_utc(league.get("fetched_utc"))
            rivals = [c.get("name") for c in (league.get("clubs") or {}).values() if c.get("name")]
            for e in kh.news_confirmed(h[-3], h[-2], h[-1], snap["squads"]):
                events.append({**e, "tm": code, "at": t, "rivals": rivals})

    # Takım + görülme anı başına grupla, sonraki maça bağla.
    grouped: dict[tuple, list[dict]] = defaultdict(list)
    for e in events:
        grouped[(e["tm"], e["club_id"], e["at"])].append(e)
    rows, unmatched, no_price = [], 0, 0
    for (tm, _cid, t), evs in grouped.items():
        found = kh.find_match(evs[0]["club"], refs_all, set(), t, rivals=evs[0]["rivals"])
        if not found:
            unmatched += 1
            continue
        ref, side = found
        s = series.get(kh.match_key(ref), [])
        ko = kh.parse_utc(ref.get("kickoff_utc"))
        before, after = at_or_before(s, t), first_after(s, t)
        close = at_or_before(s, ko - dt.timedelta(minutes=1)) if ko else None
        if not before or not after or not close or close[0] < after[0]:
            no_price += 1
            continue
        res = kh.adjust(before[1], kh.team_news_missing(evs) if side == "home" else dict.fromkeys(kh.GROUPS, 0.0),
                        kh.team_news_missing(evs) if side == "away" else dict.fromkeys(kh.GROUPS, 0.0), effects)
        best: dict[str, dict] = {}
        for sel in SELS:
            if sel not in before[1] or sel not in close[1]:
                continue
            exp = res["shift"][sel]
            kind = "ou" if sel.endswith("2.5") else "1x2"
            if exp * 100 < kh.MIN_EXPECTED_SHIFT_PP or exp <= best.get(kind, {}).get("expected", 0.0):
                continue
            row = {"tm": tm, "club": evs[0]["club"], "side": side, "sel": sel, "kind": kind, "at": t.isoformat(),
                   "match": f"{ref.get('home')} - {ref.get('away')}", "kickoff": ref.get("kickoff_utc"),
                   "hours_to_ko": round((ko - t).total_seconds() / 3600, 1), "expected": exp,
                   "move_before_after": after[1][sel] - before[1][sel],
                   "move_after_close": close[1][sel] - after[1][sel],
                   "move_before_close": close[1][sel] - before[1][sel],
                   "price_before_age_h": round((t - before[0]).total_seconds() / 3600, 1),
                   "players": [f"{e.get('name')}|{e.get('pos')}|{e.get('importance')}|{e.get('change')}" for e in evs]}
            odds = b365(after[2], sel)
            if odds:
                row["clv_b365_after"] = odds * close[1][sel] - 1.0
            best[kind] = row
        rows.extend(best.values())

    # Taban çizgisi: tüm maçlarda ilk görüntüdeki B365 fiyatının kapanışa göre CLV'si.
    base = defaultdict(list)
    for s in series.values():
        if len(s) < 2:
            continue
        ko = kh.parse_utc(s[-1][2].get("kickoff_utc"))
        close = at_or_before(s, ko - dt.timedelta(minutes=1)) if ko else None
        if not close or close[0] <= s[0][0]:
            continue
        for sel in ("1", "X", "2"):
            odds = b365(s[0][2], sel)
            if odds:
                base[sel].append(odds * close[1][sel] - 1.0)

    rng = np.random.default_rng(7)
    summary: dict = {"news_events": len(events), "team_news_groups": len(grouped), "unmatched_groups": unmatched,
                     "no_price_groups": no_price, "rows": len(rows),
                     "sakatlar_snapshots": len(snaps), "price_matches": len(series)}
    if rows:
        exp = np.array([r["expected"] for r in rows])
        for k in ("move_before_after", "move_after_close", "move_before_close"):
            v = np.array([r[k] for r in rows])
            summary[k] = {"mean_pp": round(float(v.mean() * 100), 3), "ci95_pp": [round(x * 100, 3) for x in boot(v, rng)]}
        summary["expected_mean_pp"] = round(float(exp.mean() * 100), 3)
        summary["share_priced_before_close"] = round(float(np.array([r["move_before_close"] for r in rows]).sum()
                                                           / exp.sum()), 3)
        clv = np.array([r["clv_b365_after"] for r in rows if "clv_b365_after" in r])
        summary["clv_b365_after"] = {"n": int(len(clv)), "mean": round(float(clv.mean()), 4) if len(clv) else None,
                                     "ci95": boot(clv, rng)}
    summary["baseline_clv_b365_first_snapshot"] = {
        sel: {"n": len(v), "mean": round(float(np.mean(v)), 4)} for sel, v in base.items() if v}
    args.out.write_text(json.dumps({"summary": summary, "rows": rows}, ensure_ascii=False, indent=1, default=str),
                        encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
