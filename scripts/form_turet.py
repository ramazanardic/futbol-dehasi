"""Build a new 120-day team-form draft without overwriting the published archive.

    python scripts/form_turet.py --tarih 2026-11-28 --cikti /tmp/form-taslak.csv
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data import recent_form as rf
from quantfoot.data import web_research as wr


def build_draft(asof: str, out: Path, *, http=None) -> dict:
    if dt.date.fromisoformat(asof).isoformat() != asof:
        raise ValueError("Tarih YYYY-MM-DD olmalıdır")
    if out.resolve() == rf.FORM_CSV.resolve():
        raise ValueError("Yayımlanmış arşiv yerinde değiştirilmez; ayrı taslak yolu verin")
    if out.exists():
        raise FileExistsError(out)
    client = http if http is not None else wr.Http()
    pool, coverage = wr.refresh_pool(asof, client)
    rows = rf.summary_rows(pool, asof)
    if not rows:
        raise ValueError("Doğrulanabilir form satırı yok; dosya yazılmadı")
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    # Exclusive mode also protects a draft created between the check and the write.
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("x", newline="", encoding="utf-8") as file:
        file.write(buffer.getvalue())
    return {"as_of": asof, "matches": len(pool), "teams": len(rows), "coverage": coverage,
            "failed_requests": sum(entry.get("ok") is False for entry in client.log),
            "status": "draft_only", "path": str(out)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tarih", required=True, help="Maç günü (bu günden önceki 120 gün)")
    ap.add_argument("--cikti", required=True, type=Path, help="Yeni ve ayrı taslak CSV")
    a = ap.parse_args()
    try:
        print(json.dumps(build_draft(a.tarih, a.cikti), ensure_ascii=False))
    except (OSError, ValueError) as err:
        ap.error(str(err))


if __name__ == "__main__":
    main()
