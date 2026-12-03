"""Club Elo anlığının varlığını ve tazeliğini izler (Faz 2).

api.clubelo.com sık sık 502 verir; global-odds iş akışı Elo adımını fiyat
commit'inden sonra ve continue-on-error ile çalıştırır. Bu betik o adımdan
sonra durumu `data/global_odds/latest/clubelo_status.json` dosyasına yazar
ve (isteğe bağlı) GitHub Actions uyarısı basar. Fiyat commit'ini bozmaz;
varsayılan çıkış kodu her zaman 0'dır.

    python scripts/clubelo_izle.py
    python scripts/clubelo_izle.py --annotate
    python scripts/clubelo_izle.py --fail-on-problem   # test / isteğe bağlı sıkı kapı
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RATINGS = ROOT / "data" / "global_odds" / "latest" / "clubelo.csv"
STATUS = ROOT / "data" / "global_odds" / "latest" / "clubelo_status.json"
# elo_gorus.fetch already falls back 0–2 days when the API answers 502
MAX_AGE_DAYS = 2


def _today() -> dt.date:
    return dt.datetime.now(dt.timezone.utc).date()


def _parse_day(value: str) -> dt.date | None:
    text = (value or "").strip()
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d-%m-%Y", "%d/%m/%Y"):
        try:
            return dt.datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    return None


def inspect(path: Path = RATINGS, today: dt.date | None = None) -> dict:
    """Return a JSON-serialisable status dict for a Club Elo CSV (or a missing file)."""
    today = today or _today()
    checked = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    base = {
        "ok": False,
        "status": "missing",
        "path": path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.as_posix(),
        "n_clubs": 0,
        "from": None,
        "to": None,
        "age_days": None,
        "reason": "clubelo.csv yok",
        "max_age_days": MAX_AGE_DAYS,
        "checked_utc": checked,
    }
    if not path.exists():
        return base
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        base["status"] = "invalid"
        base["reason"] = f"okunamadı: {exc}"
        return base
    if not text.strip() or not text.lstrip().startswith("Rank,Club"):
        base["status"] = "invalid"
        base["reason"] = "clubelo.csv geçersiz ( Rank,Club başlığı yok )"
        return base
    rows = list(csv.DictReader(io.StringIO(text)))
    n = sum(1 for r in rows if (r.get("Club") or "").strip() and (r.get("Elo") or "").strip())
    days = [_parse_day(r.get("To") or r.get("From") or "") for r in rows]
    days = [d for d in days if d is not None]
    latest = max(days) if days else None
    age = (today - latest).days if latest else None
    base.update({
        "n_clubs": n,
        "from": min(days).isoformat() if days else None,
        "to": latest.isoformat() if latest else None,
        "age_days": age,
    })
    if n == 0:
        base["status"] = "invalid"
        base["reason"] = "clubelo.csv boş veya Elo sütunu yok"
        return base
    if latest is None:
        base["status"] = "invalid"
        base["reason"] = f"{n} kulüp var ama From/To tarihi okunamadı"
        return base
    if age is not None and age > MAX_AGE_DAYS:
        base["status"] = "stale"
        base["reason"] = f"clubelo.csv {age} gün eski (eşik {MAX_AGE_DAYS} gün, son tarih {latest.isoformat()})"
        return base
    base["ok"] = True
    base["status"] = "ok"
    base["reason"] = f"{n} kulüp, tablo {latest.isoformat()} tarihine kadar taze"
    return base


def _core(status: dict) -> dict:
    return {k: v for k, v in status.items() if k != "checked_utc"}


def write_status(status: dict, path: Path = STATUS) -> bool:
    """Write status JSON. Returns True if the meaningful fields changed (so git should commit)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        try:
            prev = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            prev = None
        if isinstance(prev, dict) and _core(prev) == _core(status):
            return False
    path.write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return True


def annotate(status: dict) -> None:
    """Print a GitHub Actions warning/notice and append the job summary when running in CI."""
    msg = status.get("reason") or status.get("status") or "clubelo durumu bilinmiyor"
    kind = "notice" if status.get("ok") else "warning"
    print(f"::{kind} title=Club Elo::{msg}", flush=True)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if not summary:
        return
    line = f"- **Club Elo:** `{status.get('status')}` — {msg}\n"
    with open(summary, "a", encoding="utf-8") as fh:
        fh.write(line)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--csv", type=Path, default=RATINGS, help="Club Elo CSV yolu")
    ap.add_argument("--status", type=Path, default=STATUS, help="yazılacak durum JSON yolu")
    ap.add_argument("--annotate", action="store_true", help="GitHub Actions uyarısı / özet satırı")
    ap.add_argument("--fail-on-problem", action="store_true", help="eksik/eski/geçersizse çıkış 1")
    args = ap.parse_args(argv)
    status = inspect(args.csv)
    changed = write_status(status, args.status)
    print(json.dumps(status, ensure_ascii=False), flush=True)
    if not changed:
        print("clubelo status unchanged", flush=True)
    if args.annotate:
        annotate(status)
    if args.fail_on_problem and not status.get("ok"):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
