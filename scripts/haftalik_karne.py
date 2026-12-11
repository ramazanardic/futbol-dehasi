#!/usr/bin/env python3
"""Haftalık karne: geçen haftanın (pazartesi–pazar, TSİ) ileri kayıt özeti -> reports/ileri_kayit/HAFTALIK.md.

    python scripts/haftalik_karne.py                         # geçen hafta, şimdiki saatle
    python scripts/haftalik_karne.py --simdi 2026-12-14T05:00Z   # o anda üretilecek dosya (deneme)

``haftalik-karne`` iş akışı her pazartesi 02:41 UTC'de (05:41 TSİ) çalıştırır; GitHub cron'u başlatmazsa
``scripts/cron_yedek.py`` (oran-tazele döngüsünden saatte bir) pazartesi 02:30 UTC'den sonra başlatır, yani dosya
en geç ~04:00 UTC'de (07:00 TSİ) güncel olur. Defteri yalnız okur; ağa çıkmaz. Hesap:
``src/quantfoot/evaluation/haftalik_karne.py``.
"""

from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation import haftalik_karne as HK  # noqa: E402
from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402

DEFAULT_ROOT = ROOT / "data" / "ileri_kayit"
DEFAULT_OUT = ROOT / "reports" / "ileri_kayit" / "HAFTALIK.md"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--defter", default=str(DEFAULT_ROOT), help="ileri kayıt klasörü")
    ap.add_argument("--cikti", default=str(DEFAULT_OUT), help="yazılacak Markdown")
    ap.add_argument("--kayit", help="sık Nesine kaydı klasörü (varsayılan defterin yanındaki nesine_kayit)")
    ap.add_argument("--simdi", help="şimdiki zaman yerine (ISO, UTC); deneme için")
    args = ap.parse_args(argv)
    now = IK.utc(args.simdi) if args.simdi else dt.datetime.now(dt.timezone.utc)
    start, end = HK.gecen_hafta(now)
    changed = HK.yaz(IK.Ledger(args.defter), args.cikti, now, args.kayit)
    print(f"{args.cikti}: {start:%Y-%m-%d} – {(end - dt.timedelta(days=1)):%Y-%m-%d} "
          f"({'yazıldı' if changed else 'değişiklik yok'})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
