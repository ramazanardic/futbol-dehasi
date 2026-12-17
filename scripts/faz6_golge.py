#!/usr/bin/env python3
"""Faz 6 fiyatsız maç motoru (DC + LightGBM stacking) için canlı gölge kaydı.

Adımlar (``--adim``):
  hazirla  model paketini üretir (günde bir; ~10-20 dk): data/matches.csv + en yeni sezon dosyaları
  kaydet   pro kaydı olan, başlamamış maçlar için DC ve DC+GBM olasılıklarını faz6_golge.jsonl'ye ekler (saniyeler)
  ozet     reports/ileri_kayit/FAZ6_GOLGE.md: ortak maçlarda DC, DC+GBM, İlk Motor (pro) ve Kapanış kıyası

Deney motorudur; seçim ya da onay üretmez, üretime kendiliğinden alınmaz (AGENTS.md).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
import time
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.fixture_scope import kadin_disi  # noqa: E402

from quantfoot.evaluation import faz6_golge as F  # noqa: E402
from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402

PAKET = ROOT / ".cache" / "faz6" / "paket.pkl"


def _surum() -> str | None:
    try:
        return subprocess.run(["git", "rev-parse", "--short=10", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                              check=True).stdout.strip() or None
    except (OSError, subprocess.CalledProcessError):
        return None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--adim", nargs="+", choices=("hazirla", "kaydet", "ozet"), default=["kaydet", "ozet"])
    ap.add_argument("--paket", type=Path, default=PAKET)
    ap.add_argument("--kok", type=Path, default=ROOT / "data" / "ileri_kayit")
    ap.add_argument("--rapor", type=Path, default=ROOT / "reports" / "ileri_kayit")
    ap.add_argument("--meta-bas", default="2024-07-01", help="stacking meta modelinin walk-forward başlangıcı")
    ap.add_argument("--isci", type=int, default=3)
    ap.add_argument("--simdi", help="ISO saat (test için)")
    args = ap.parse_args(argv)
    now = IK.utc(args.simdi) if args.simdi else dt.datetime.now(dt.timezone.utc)
    ledger = IK.Ledger(args.kok)
    run: dict = {"kayit_utc": IK.iso(now)}
    if "hazirla" in args.adim:
        t0 = time.time()
        maclar = F.guncel_maclar(kadin_disi(pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False)),
                                 ROOT / "data" / "global_odds" / "latest")
        paket = F.hazirla(maclar, meta_bas=args.meta_bas, isci=args.isci)
        F.paket_yaz(paket, args.paket)
        run["hazirla"] = {**paket["olcum"], "egitim_siniri": paket["egitim_siniri"],
                          "sure_sn": round(time.time() - t0), "boyut_mb": round(args.paket.stat().st_size / 2**20, 1)}
    if "kaydet" in args.adim:
        if not args.paket.is_file():
            run["kaydet"] = "paket yok (önce --adim hazirla)"
        else:
            paket = F.paket_oku(args.paket)
            tani: dict[str, int] = {}
            F.record(ledger, paket, now, (lambda: now) if args.simdi else (lambda: dt.datetime.now(dt.timezone.utc)),
                     _surum(), diagnostics=tani)
            run["kaydet"] = {"egitim_siniri": paket["egitim_siniri"], **tani}
    if "ozet" in args.adim:
        args.rapor.mkdir(parents=True, exist_ok=True)
        (args.rapor / "FAZ6_GOLGE.md").write_text(F.report(ledger), encoding="utf-8")
        run["ozet"] = str((args.rapor / "FAZ6_GOLGE.md").relative_to(ROOT)) if args.rapor.is_relative_to(ROOT) else "yazıldı"
    print(json.dumps(run, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
