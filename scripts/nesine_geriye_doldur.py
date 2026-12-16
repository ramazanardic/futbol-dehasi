#!/usr/bin/env python3
"""Geriye dönük Nesine oranı: kayıt başlamadan önceki günler için açık bir arşivden MS ve 2,5 oranı.

    python scripts/nesine_geriye_doldur.py --kaynak-depo /yol/iddaa-scanner --baslangic 2026-12-04 --bitis 2026-12-10

Nesine oran kaydı (``data/ileri_kayit/<ay>/nesine.jsonl``) 11 Aralık 2026'da başladı. Önceki günlerin Nesine oranı
Nesine'de ve iddaa.com'da geriye dönük gösterilmiyor. Tek bulunan kaynak, iddaa'nın resmî bülten servisini
(``sportsbookv2.iddaa.com``) günde 1-3 kez okuyup ``data.json`` olarak commit eden açık GitHub deposu
``alibingul-dev/iddaa-scanner``. Bu betik o deponun git geçmişindeki her ``data.json`` sürümünü okur.

Hangi oran Nesine'ninki: servis her seçenek için iki oran verir, ``odd`` (iddaa.com'un kendi, biraz yüksek) ve
``wodd``. 11 Aralık'ta aynı maçlarda ``wodd`` bizim Nesine kaydımızla birebir aynı çıktı (13 maçtan 10'u aynı, 3'ü
iki kayıt arasında oran değişmiş). Bu yüzden ``x12`` ve ``ou25`` ``wodd``'dan yazılır.

Biçim ``nesine.jsonl``'a yakındır: ``id, nesine_kod, home, away, kickoff_utc, kayit_utc, dk_once, x12, ou25, mbs,
eslesme, kaynak, son``. ``x12`` = [MS 1, MS X, MS 2], ``ou25`` = [2,5 Üst, 2,5 Alt] (yoksa null). Her anlık görüntü
bir satırdır; ``son: true`` o maçın başlamadan önce görülen son oranıdır (kapanış değil: anlık görüntü günde 1-3 kez).
Maç ``data/global_odds/latest/references.json`` geçmişindeki bir maçla eşleşirse ileri kayıttaki ``id`` biçimi
kullanılır (``eslesme: global_odds``), yoksa Nesine adlarından üretilir (``eslesme: yok``).

İY ve İY/MS bu arşivde yok. Uydurma oran yazılmaz: arşivde olmayan maç dosyada da yoktur.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from quantfoot.data.fixture_scope import excluded

TSI = dt.timezone(dt.timedelta(hours=3))
KAYNAK = "iddaa-scanner/wodd"   # alibingul-dev/iddaa-scanner data.json geçmişi, iddaa sportsbookv2 wodd
REF_PATH = "data/global_odds/latest/references.json"
MAX_GAP_H = 3.0          # _pair_bulten ile aynı: başlama saati farkı
MIN_NAME_SCORE = 0.80    # nesine_deger.MIN_NAME_SCORE


def utc(s: str) -> dt.datetime:
    t = dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def window(start: str, end: str) -> tuple[dt.datetime, dt.datetime]:
    """TSİ gün aralığı (iki uç dahil) -> [UTC başlangıç, UTC bitiş)."""
    a = dt.datetime.fromisoformat(start).replace(tzinfo=TSI)
    b = dt.datetime.fromisoformat(end).replace(tzinfo=TSI) + dt.timedelta(days=1)
    return a.astimezone(dt.timezone.utc), b.astimezone(dt.timezone.utc)


def _odds(market: Any, n: int) -> list[float] | None:
    if not isinstance(market, dict):
        return None
    w = market.get("w")
    if not isinstance(w, list) or len(w) != n:
        return None
    try:
        vals = [round(float(x), 2) for x in w]
    except (TypeError, ValueError):
        return None
    return vals if all(x > 1.0 for x in vals) else None


def _slug(name: str) -> str:
    import gunun_maclari as G

    return G._slug(name)


def _similarity(a: str, b: str) -> float:
    from quantfoot.data.match_dossier import name_similarity

    return name_similarity(a, b)


def pair_ref(home: str, away: str, kickoff: dt.datetime, refs: list[dict]) -> dict | None:
    best, score = None, 0.0
    for r in refs:
        if excluded(r):
            continue
        if abs((utc(r["kickoff_utc"]) - kickoff).total_seconds()) > MAX_GAP_H * 3600:
            continue
        s = min(_similarity(home, str(r["home"])), _similarity(away, str(r["away"])))
        if s > score:
            best, score = r, s
    return best if best is not None and score >= MIN_NAME_SCORE else None


def match_id(home: str, away: str, kickoff: dt.datetime) -> str:
    return f"{kickoff:%Y%m%d%H%M}-{_slug(home)}-{_slug(away)}"


def build_rows(snapshots: Iterable[dict], refs: list[dict], start: dt.datetime, end: dt.datetime) -> list[dict]:
    """Anlık görüntülerden (``data.json`` içerikleri) başlama saati [start, end) içindeki maçların satırları."""
    rows: list[dict] = []
    pairs: dict[int, dict | None] = {}
    for snap in sorted(snapshots, key=lambda s: utc(s["updated"])):
        t = utc(snap["updated"])
        for ev in snap.get("events") or []:
            if not isinstance(ev, dict) or excluded(ev):
                continue
            try:
                ko = utc(ev["kickoff"])
                kod = int(ev["id"])
            except (KeyError, TypeError, ValueError):
                continue
            if not (start <= ko < end) or t >= ko:
                continue
            x12 = _odds(ev.get("ms"), 3)
            if x12 is None:
                continue
            ou = _odds(ev.get("ou25"), 2)          # servis sırası [Alt, Üst]
            home, away = str(ev.get("home") or ""), str(ev.get("away") or "")
            if kod not in pairs:
                pairs[kod] = pair_ref(home, away, ko, refs)
            ref = pairs[kod]
            if ref is not None:
                mid = match_id(str(ref["home"]), str(ref["away"]), utc(ref["kickoff_utc"]))
            else:
                mid = match_id(home, away, ko)
            rows.append({
                "id": mid, "nesine_kod": kod, "home": home, "away": away,
                "kickoff_utc": ko.isoformat(), "kayit_utc": t.isoformat(timespec="seconds"),
                "dk_once": int((ko - t).total_seconds() // 60),
                "x12": x12, "ou25": [ou[1], ou[0]] if ou else None, "mbs": ev.get("mbc"),
                "eslesme": "global_odds" if ref is not None else "yok", "kaynak": KAYNAK, "son": False,
            })
    last: dict[int, dict] = {}
    for r in rows:
        last[r["nesine_kod"]] = r
    for r in last.values():
        r["son"] = True
    rows.sort(key=lambda r: (r["kickoff_utc"], r["nesine_kod"], r["kayit_utc"]))
    return rows


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True).stdout


def git_versions(repo: Path, path: str, since: dt.datetime, until: dt.datetime) -> list[dict]:
    out = []
    for line in _git(repo, "log", "--format=%H %cI", "HEAD", "--", path).splitlines():
        sha, ts = line.split()
        if not (since <= utc(ts) < until):
            continue
        try:
            out.append(json.loads(_git(repo, "show", f"{sha}:{path}")))
        except (subprocess.CalledProcessError, json.JSONDecodeError):
            continue
    return out


def load_refs(repo: Path, since: dt.datetime, until: dt.datetime) -> list[dict]:
    seen: dict[tuple, dict] = {}
    for d in git_versions(repo, REF_PATH, since, until):
        for r in d.get("references") or []:
            try:
                key = (utc(r["kickoff_utc"]), str(r["home"]), str(r["away"]))
            except (KeyError, TypeError, ValueError):
                continue
            seen[key] = r
    return list(seen.values())


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--kaynak-depo", type=Path, required=True, help="alibingul-dev/iddaa-scanner klonu (geçmişiyle)")
    ap.add_argument("--baslangic", default="2026-12-04", help="TSİ gün, dahil")
    ap.add_argument("--bitis", default="2026-12-10", help="TSİ gün, dahil")
    ap.add_argument("--cikti", type=Path, default=None)
    args = ap.parse_args(argv)

    start, end = window(args.baslangic, args.bitis)
    snaps = git_versions(args.kaynak_depo, "data.json", start - dt.timedelta(days=3), end)
    refs = load_refs(ROOT, start - dt.timedelta(days=3), end + dt.timedelta(hours=12))
    rows = build_rows(snaps, refs, start, end)
    out = args.cikti or ROOT / "data" / "ileri_kayit" / f"{start.astimezone(TSI):%Y-%m}" / "nesine_geriye.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n")
    maclar = {r["nesine_kod"] for r in rows}
    eslesen = {r["nesine_kod"] for r in rows if r["eslesme"] == "global_odds"}
    print(f"{len(snaps)} anlık görüntü, {len(refs)} referans maç; {len(maclar)} maç, {len(rows)} satır, "
          f"{len(eslesen)} maç global_odds ile eşleşti -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
