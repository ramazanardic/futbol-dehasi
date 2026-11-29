"""Eşleşmeyen takım adları için hafif karantina kuyruğu.

Üretim tahminini değiştirmez; yalnız kaydeder. Aynı (kaynak, anahtar) çifti
dosyada varsa yeniden yazılmaz.
"""

from __future__ import annotations

import json
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_PATH = ROOT / "data" / "quarantine" / "takim_eslesme.jsonl"


def anahtar(name: str) -> str:
    """Karşılaştırma anahtarı: ASCII, küçük harf, noktalama yok."""
    raw = unicodedata.normalize("NFKD", str(name or ""))
    ascii_ = raw.encode("ascii", "ignore").decode("ascii")
    cleaned = "".join(ch if ch.isalnum() else " " for ch in ascii_.lower())
    return " ".join(cleaned.split())


def kaydet(
    kaynak: str,
    ham_ad: str,
    *,
    baglam: dict | None = None,
    path: Path | None = None,
) -> bool:
    """Yeni bir eşleşmeme yaz. Zaten varsa False döner, dosyayı şişirmez."""
    path = Path(path or DEFAULT_PATH)
    key = anahtar(ham_ad)
    if not key:
        return False
    existing = { (r.get("kaynak"), r.get("anahtar")) for r in oku(path) }
    if (kaynak, key) in existing:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    rec = {
        "ts_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "kaynak": kaynak,
        "ham_ad": ham_ad,
        "anahtar": key,
        "baglam": baglam or {},
    }
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return True


def oku(path: Path | None = None) -> list[dict]:
    path = Path(path or DEFAULT_PATH)
    if not path.is_file():
        return []
    out: list[dict] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        out.append(json.loads(line))
    return out
