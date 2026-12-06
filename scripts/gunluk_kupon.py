#!/usr/bin/env python3
"""Tek uçtan uca günlük kupon komutu: ortak hattı çalıştırır, kural ihlalinde SERT ÇIKIŞ.

    QUANTFOOT_AI=geminitahmin python scripts/gunluk_kupon.py --tarih 2026-11-29
    python scripts/gunluk_kupon.py --ai antigravitytahmin --tarih 2026-11-29 --kuru
    python scripts/gunluk_kupon.py --dogrula-klasor tahminler/geminitahmin/2026-11-29

``scripts/gunluk_tahmin.py`` adımlarını (bülten → tahmin → derin → not → kupon → denetim → dogrula)
çalıştırır; sonunda ``ai_cikti_dogrula`` kilidini tekrar koşar. İhlalde çıkış **1** (kupon önerilmez).
Kurala uyan kupon yoksa (dürüst ret) çıkış **0**'dır — bu bir ihlal değildir. Klasör/dosya yoksa **2**.

Ayrıntı: KUPON_REHBERI.md. Bağlayıcı kurallar: KURALLAR.md.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

import ai_cikti_dogrula as DOGRULA  # noqa: E402
import gunluk_tahmin as G  # noqa: E402
from quantfoot.paths import VALID_AIS, QuantfootAIError, ai_name  # noqa: E402

EXIT_OK = 0
EXIT_VIOLATION = 1
EXIT_MISSING = 2


def hard_validate(day: Path) -> tuple[int, dict]:
    """Kupon kural kilidi. İhlal → 1, eksik klasör/dosya → 2, temiz veya dürüst boş kupon → 0."""
    if not day.is_dir():
        return EXIT_MISSING, {"klasor": str(day), "ok": False, "eksik": True, "hatalar": [f"Klasör yok: {day}"],
                              "kuponlar": []}
    rep = DOGRULA.validate_dir(day)
    if rep.get("eksik"):
        return EXIT_MISSING, rep
    if not rep.get("ok"):
        return EXIT_VIOLATION, rep
    return EXIT_OK, rep


def _print_report(rep: dict) -> None:
    print(DOGRULA.to_markdown(rep), end="")
    if not rep.get("ok"):
        print("KURAL İHLALİ — kupon önerilmez / oynanmaz.", file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("--tarih", help="YYYY-AA-GG (verilmezse bugünün bahis günü)")
    ap.add_argument("--ai", choices=sorted(VALID_AIS))
    ap.add_argument("--hedef", type=float, nargs="*", help="Özel banko hedef toplam oranları (varsayılan ortak 12 kupon paketi)")
    ap.add_argument("--yalniz", nargs="*", choices=G.STEPS)
    ap.add_argument("--atla", nargs="*", choices=G.STEPS, default=[])
    ap.add_argument("--derin-veri", action="store_true")
    ap.add_argument("--kuru", action="store_true", help="Komutları yazdır, çalıştırma")
    ap.add_argument("--dogrula-klasor", help="Yalnız kural kilidini bu gün klasöründe çalıştır (ağ yok)")
    args = ap.parse_args(argv)

    if args.dogrula_klasor:
        code, rep = hard_validate(Path(args.dogrula_klasor))
        _print_report(rep)
        return code

    if args.ai:
        os.environ["QUANTFOOT_AI"] = args.ai
    try:
        ai = ai_name()
    except QuantfootAIError as e:
        print(e, file=sys.stderr)
        return EXIT_MISSING

    passthrough: list[str] = []
    if args.tarih:
        passthrough += ["--tarih", args.tarih]
    passthrough += ["--ai", ai]
    if args.hedef is not None:
        passthrough += ["--hedef", *[f"{t:g}" for t in args.hedef]]
    if args.yalniz:
        passthrough += ["--yalniz", *args.yalniz]
    if args.atla:
        passthrough += ["--atla", *args.atla]
    if args.derin_veri:
        passthrough.append("--derin-veri")
    if args.kuru:
        passthrough.append("--kuru")

    print(f"Günlük kupon — {ai}" + (f" — {args.tarih}" if args.tarih else "") + ": gunluk_tahmin + sert kilit")
    rc = G.main(passthrough)
    if args.kuru:
        return rc
    if rc == EXIT_MISSING:
        return rc
    if rc not in (EXIT_OK,):
        # denetim 3, dogrula 1 veya beklenmeyen adım hatası → ihlali 1'e indirgeme (adım zaten yazdı)
        day = ROOT / "tahminler" / ai / (args.tarih or "")
        if args.tarih and day.is_dir():
            code, rep = hard_validate(day)
            _print_report(rep)
            return EXIT_VIOLATION if code != EXIT_MISSING else code
        print("KURAL İHLALİ — kupon önerilmez / oynanmaz.", file=sys.stderr)
        return EXIT_VIOLATION

    # hat 0 dönse bile kilidi tekrar çalıştır (atlanmış dogrula / elle bozulmuş csv)
    tarih = args.tarih
    if not tarih:
        from quantfoot.data.nesine import betting_day
        tarih = betting_day()
    code, rep = hard_validate(ROOT / "tahminler" / ai / tarih)
    _print_report(rep)
    return code


if __name__ == "__main__":
    sys.exit(main())
