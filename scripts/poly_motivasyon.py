"""Polymarket uzun vade piyasalarından (şampiyonluk, ilk 4, küme düşme, tur atlama) takım motivasyon skoru.

    python scripts/poly_motivasyon.py            # 6 saatten tazeyse atlar
    python scripts/poly_motivasyon.py --zorla

Çıktı: ``data/poly_radar/motivasyon.json`` (takım -> skor 0–1, en belirsiz hedef ve olasılığı). Skor araştırma ve
rapor girdisidir; olasılığa ya da tercihe karışmaz. Kadın futbolu sözleşmeleri alınmaz.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.markets.motivasyon import fetch_uzun_vade, motivasyon_skorlari  # noqa: E402

OUT = ROOT / "data" / "poly_radar" / "motivasyon.json"
TAZE_SAAT = 6.0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--zorla", action="store_true")
    args = ap.parse_args(argv)
    simdi = dt.datetime.now(dt.timezone.utc)
    if OUT.exists() and not args.zorla:
        try:
            eski = dt.datetime.fromisoformat(json.loads(OUT.read_text(encoding="utf-8"))["kontrol_utc"])
            if simdi - eski < dt.timedelta(hours=TAZE_SAAT):
                print(f"Motivasyon taze ({eski.isoformat()}); atlandı.")
                return 0
        except (KeyError, ValueError, OSError):
            pass
    sozlesmeler, log = fetch_uzun_vade(simdi=simdi)
    if not sozlesmeler:
        print(f"Uzun vade sözleşmesi bulunamadı ({log}); dosya değişmedi.")
        return 0
    skorlar = motivasyon_skorlari(sozlesmeler)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"kontrol_utc": simdi.isoformat(timespec="seconds"), "kaynak": "Polymarket Gamma /events",
                               "yontem": "skor = max hedef 4·p·(1−p); p = evet fiyatı", "tarama": log,
                               "sozlesme": len(sozlesmeler),
                               "takimlar": dict(sorted(skorlar.items(), key=lambda kv: -kv[1]["skor"]))},
                              ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Motivasyon: {len(sozlesmeler)} sözleşme, {len(skorlar)} takım -> {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
