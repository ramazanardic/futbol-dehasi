"""Ortak araştırma alanının uydurma kalkanı (docs/ORTAK_ARASTIRMA.md).

    python scripts/ortak_arastirma_dogrula.py --tarih 2026-12-05 [--ai claudetahmin] [--cevrimdisi]

Şema, tarih, erişim zamanı ve URL biçimi denetlenir. Çevrimiçi modda her ``kaynak_url`` indirilir (zaman aşımı, alan adı
başına kibar bekleme, ``data/cache/ortak_arastirma`` önbelleği) ve ``alinti`` sayfa metninde aranır:
``dogrulandi`` / ``alinti_bulunamadi`` (uydurma şüphesi, birleştirmeye alınmaz) / ``erisilemedi`` (düşük ağırlık).
Rapor: ``arastirma/ortak/<gün>/dogrulama.md`` + ``.json``. Şema hatası ya da alıntı bulunamadıysa çıkış 1.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data import ortak_arastirma as ORT  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tarih", required=True)
    ap.add_argument("--ai", help="yalnız bu yapay zekânın dosyalarını yeniden denetle")
    ap.add_argument("--cevrimdisi", action="store_true", help="sayfa indirme; yalnız şema/tarih/URL denetimi")
    ap.add_argument("--kok", help="varsayılan: arastirma/ortak")
    a = ap.parse_args(argv)
    rep = ORT.run_verification(a.tarih, Path(a.kok) if a.kok else None, ai=a.ai, online=not a.cevrimdisi)
    print(json.dumps(rep["ozet"], ensure_ascii=False))
    print("->", ORT.verification_path(a.tarih, Path(a.kok) if a.kok else None))
    o = rep["ozet"]
    return 1 if (o["sema_hatali_dosya"] or o.get("alinti_bulunamadi")) else 0


if __name__ == "__main__":
    sys.exit(main())
