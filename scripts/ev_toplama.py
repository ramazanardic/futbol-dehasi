#!/usr/bin/env python3
"""Bilgisayardaki ek veri toplama turu: Nesine sonuçları ve kapanış teyidi (``data/ev_toplama``).

``scripts/oran_kaydi.py --git-push`` bunu her turda ayrı süreç olarak çalıştırır ve yazılanları Nesine oran kaydıyla
birlikte GitHub'a gönderir; elle çalıştırmak gerekmez. Ayrıntı: ``quantfoot/data/ev_toplama.py``, docs/ORAN_KAYDI.md.

Kullanım::

    python scripts/ev_toplama.py            # bir tur (yazar, göndermez)
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data import ev_toplama as ET  # noqa: E402

TSI = ET.TSI


def yerel_oku(path: Path) -> dict:
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def yerel_yaz(path: Path, d: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(d, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    tmp.replace(path)


def son_tur_yaz(kok: Path, d: dict) -> None:
    """Son turun özeti GitHub'a gider: bilgisayardaki kayda bakmadan toplamanın çalıştığı görülür."""
    try:
        yerel_yaz(Path(kok) / "son_tur.json", d)
    except OSError:
        pass


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--kok", type=Path, default=ET.DEFAULT_KOK, help="yazılacak klasör (data/ev_toplama)")
    ap.add_argument("--nesine-kayit", type=Path, default=ROOT / "data" / "nesine_kayit")
    ap.add_argument("--yerel", type=Path, default=ROOT / "tahminler" / "ev_toplama" / "durum.json",
                    help="bilgisayarda kalan durum dosyası (git'e girmez)")
    args = ap.parse_args(argv)
    for akis in (sys.stdout, sys.stderr):  # Türkçe harf konsol kodlamasında yoksa çökme yerine "?" yaz
        if akis is not None and hasattr(akis, "reconfigure"):
            try:
                akis.reconfigure(errors="replace")
            except (OSError, ValueError):
                pass
    now = dt.datetime.now(dt.timezone.utc)
    yerel = yerel_oku(args.yerel)
    # Tur yarıda kesilirse (zaman aşımı) GitHub'da "basladi" olarak kalır.
    son_tur_yaz(args.kok, {"tur_utc": ET._iso(now), "durum": "basladi"})
    try:
        out = ET.tur(args.kok, args.nesine_kayit, yerel, now, bekle=time.sleep)
    except Exception as exc:  # noqa: BLE001 - çökme de GitHub'dan görülsün
        son_tur_yaz(args.kok, {"tur_utc": ET._iso(now), "cokme": f"{type(exc).__name__}: {exc}"[:300]})
        raise
    yerel_yaz(args.yerel, yerel)
    son_tur_yaz(args.kok, {"tur_utc": ET._iso(now), "durum": "bitti", **out, "dolduruldu": yerel.get("dolduruldu"),
                           "son_sonuc": yerel.get("son_sonuc")})
    msg = f"teyit {out['teyit']}, sonuç {out['sonuc']} satır ({out['sonuc_gun']} gün soruldu)"
    if out.get("hata"):
        msg += "; okunamayan: " + ", ".join(out["hata"])
    print(f"{now.astimezone(TSI):%H:%M} TSİ: ek veri: {msg}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
