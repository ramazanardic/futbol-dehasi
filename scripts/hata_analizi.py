#!/usr/bin/env python3
"""Tutmayan seçimlerin hata analizi -> reports/ileri_kayit/HATALAR.md (+ hata_analizi.json).

    python scripts/hata_analizi.py                 # defterin tamamı
    python scripts/hata_analizi.py --min-n 50      # kalıp eşiği

``ileri-kayit`` iş akışı her çalışmada (saatte bir) sonuçlar eklendikten sonra çalıştırır; yalnız defteri okur, ağa
çıkmaz. Kalıp bulunsa da kural değiştirmez, öneri yazar. Hesap: ``src/quantfoot/evaluation/hata_analizi.py``.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation import hata_analizi as HA  # noqa: E402
from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--defter", default=str(ROOT / "data" / "ileri_kayit"))
    ap.add_argument("--cikti", default=str(ROOT / "reports" / "ileri_kayit" / "HATALAR.md"))
    ap.add_argument("--json", default=str(ROOT / "reports" / "ileri_kayit" / "hata_analizi.json"))
    ap.add_argument("--min-n", type=int, default=HA.MIN_N)
    args = ap.parse_args(argv)
    a = HA.yaz(IK.Ledger(args.defter), args.cikti, args.json, args.min_n)
    t = a["toplam"]
    print(f"{args.cikti}: {t['sonuclanan']} sonuçlanan seçim, {a['kayip_sayisi']} kayıp, "
          f"{sum(1 for k in a['kaliplar'] if k['durum'] == 'kalip')} kalıp")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
