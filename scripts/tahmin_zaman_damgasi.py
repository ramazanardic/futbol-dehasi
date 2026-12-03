"""Prepare or check on-demand prediction receipts. No network I/O."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation.forecast_evidence import latest_match_forecasts  # noqa: E402
from quantfoot.evaluation.timestamp_receipt import build_manifest, receipt_coverage  # noqa: E402
from quantfoot.paths import ai_area, ai_name  # noqa: E402


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["hazirla", "dogrula"])
    p.add_argument("--tarih", required=True, type=dt.date.fromisoformat)
    p.add_argument("--manifest", required=True, type=Path)
    p.add_argument("--makbuz", type=Path)
    p.add_argument("--guvenilen-ca", type=Path)
    a = p.parse_args(argv)
    day = a.tarih.isoformat()
    ai = ai_name()
    rows = latest_match_forecasts(ai_area(ROOT) / day)
    if not rows:
        print("Kayıtlı maç önü tahmini yok.")
        return 2
    try:
        if a.mode == "hazirla":
            manifest = build_manifest(rows, ai=ai, day=day)
            with a.manifest.open("xb") as f:
                f.write(manifest)
            print(json.dumps({"attempted": len(rows), "sha256": hashlib.sha256(manifest).hexdigest()}))
            return 0
        if a.makbuz is None or a.guvenilen_ca is None:
            p.error("dogrula için --makbuz ve --guvenilen-ca gerekli")
        with a.manifest.open("rb") as f:
            manifest = f.read(2 * 1024 * 1024 + 1)
        report = receipt_coverage(manifest, a.makbuz, a.guvenilen_ca, rows, ai=ai, day=day)
        print(json.dumps(report, ensure_ascii=False))
        return 0 if report["receipt_valid"] else 2
    except (OSError, ValueError) as exc:
        print(f"Zaman damgası dosyası işlenemedi: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
