"""HK / IDN / KOR / TPE / J2 için yalnız son 2 sezonluk, tarihli kaynak taraması.

Modele (data/matches.csv) yazmaz. Daha eski sezonlar reddedilir.

Temiz bulunan kaynaklar (29 Kas 2026):
  * ESPN ``idn.1`` = Indonesian Super League (``ind.1`` Hindistan'dır, karıştırma).
    2025/26 takvimi tarihli skor verir. 2026/27 ESPN'de yok (29 Kas 2026 itibarıyla).

J2 / KOR / HK / TPE: temiz tarihli otomatik kaynak hâlâ yok (openfootball yalnız J1;
ESPN 220 listede jpn.2 / kor.1 / hkg.1 / tpe.1 yok; Wikipedia K-League matrisi tarihsiz).

    python scripts/arsiv_eksik_ligler.py --tarih 2026-11-29
    python scripts/arsiv_eksik_ligler.py --dry-run
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from quantfoot.data.son_2_sezon import son_2_sezon_baslangic, tarih_izinli  # noqa: E402

import espn_lig_tara as EL  # noqa: E402

TSI = dt.timezone(dt.timedelta(hours=3))
OUT = ROOT / "data" / "arsiv" / "eksik_ligler_son_2_sezon.csv.gz"

# slug, takvim_ligi, kisa ad
KAYNAKLAR = (
    ("idn.1", False, "IDN"),
)


def _calendar(slug: str, probe: dt.date, s) -> list[dt.date]:
    raw = None
    for t in range(3):
        try:
            r = s.get(EL.URL.format(slug=slug), params={"dates": probe.strftime("%Y%m%d"), "limit": 5}, timeout=30)
            if r.status_code == 200:
                raw = r.json()
                break
            if r.status_code in (400, 404):
                return []
        except Exception:
            pass
        time.sleep(2 * (t + 1))
    if not raw:
        return []
    cal = ((raw.get("leagues") or [{}])[0].get("calendar")) or []
    out = []
    for x in cal:
        try:
            out.append(dt.date.fromisoformat(str(x)[:10]))
        except ValueError:
            continue
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tarih", default=dt.datetime.now(TSI).date().isoformat(), help="Tavanın 'bugünü' (TSİ)")
    ap.add_argument("--cikti", type=Path, default=OUT)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--gap", type=float, default=0.3)
    args = ap.parse_args(argv)
    bugun = dt.date.fromisoformat(args.tarih)
    import requests
    s = requests.Session()
    s.headers.update(EL.UA)
    rows: list[dict] = []
    for slug, takvim, kisa in KAYNAKLAR:
        bas = son_2_sezon_baslangic(bugun, takvim_ligi=takvim)
        # sezonluk: iki sezonun orta tarihleri; takvim: 1 Mayıs her yıl
        if takvim:
            probes = [dt.date(y, 5, 1) for y in range(bas.year, bugun.year + 1)]
        else:
            probes = [dt.date(bas.year, 10, 15), dt.date(bas.year + 1, 10, 15)]
        days: set[dt.date] = set()
        for p in probes:
            if p > bugun:
                p = bugun
            for d in _calendar(slug, p, s):
                if tarih_izinli(d, bugun, takvim_ligi=takvim):
                    days.add(d)
            time.sleep(args.gap)
        print(f"{kisa} {slug}: {len(days)} takvim günü (başlangıç {bas.isoformat()})", flush=True)
        if args.dry_run:
            continue
        seen: set[str] = set()
        for day in sorted(days):
            got = EL.fetch(slug, day, s)
            for r in got or []:
                if not tarih_izinli(r.get("d"), bugun, takvim_ligi=takvim):
                    continue
                if r["id"] in seen:
                    continue
                seen.add(r["id"])
                d0 = __import__("datetime").date.fromisoformat(r["d"])
                sezon = (f"{d0.year}/{str(d0.year+1)[2:]}" if d0.month >= 7 else f"{d0.year-1}/{str(d0.year)[2:]}") if not takvim else str(d0.year)
                rows.append({
                    "tarih": r["d"], "sezon": sezon, "yarisma": kisa, "tur": "lig",
                    "ev": r["h"], "dep": r["a"], "hg": r["hg"], "ag": r["ag"],
                    "iy_ev": "", "iy_dep": "", "durum": r.get("st") or "FT",
                    "ham_skor": f"{r['hg']}-{r['ag']}", "kaynak": f"espn:{slug}",
                })
            time.sleep(args.gap)
        print(f"  {len(seen)} maç", flush=True)
    if args.dry_run:
        return 0
    args.cikti.parent.mkdir(parents=True, exist_ok=True)
    fields = ["tarih", "sezon", "yarisma", "tur", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep", "durum", "ham_skor", "kaynak"]
    with gzip.open(args.cikti, "wt", encoding="utf-8", newline="") as g:
        w = csv.DictWriter(g, fieldnames=fields)
        w.writeheader()
        for r in sorted(rows, key=lambda x: (x["tarih"], x["ev"], x["dep"])):
            w.writerow(r)
    print(f"yazıldı {args.cikti} ({len(rows)} maç)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
