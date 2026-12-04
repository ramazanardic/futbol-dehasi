"""Maç günü izleyicisi: 15 dakikada bir çalıştırılmak için tek komut.

    python scripts/izle.py            # kupon kontrolü + ilk 11 yeniden fiyatlama + oran fırsatları

1. ``kupon_kontrol.py kontrol``: yürürlükteki kuponların bacaklarını canlı oran ve açıklanan kadroyla denetler.
2. ``kupon_kontrol.py ilk11 --bildir``: ilk 11 açıklanınca bacakları taze keskin fiyatla yeniden hesaplar; aynı kaynakta ham piyasa olasılığı
   5+ puan düşen bacak için uyarı gönderir (kupon değiştirilmez).
3. ``oran_firsat.py``: Nesine'nin keskin adil fiyatın üstünde verdiği seçimler (``NTFY_TOPIC`` varsa bildirim).

Uyarılar Telegram (``notify_telegram``), ``NTFY_TOPIC`` (ntfy uygulaması) ve Windows açılır penceresiyle gider.
Bir adımın hatası diğerlerini durdurmaz. Windows Görev Zamanlayıcı ile 15 dakikada bir çalıştırma: docs/nesine.md.
"""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def steps(py: str = sys.executable, ntfy: bool | None = None) -> list[list[str]]:
    ntfy = bool(os.environ.get("NTFY_TOPIC", "").strip()) if ntfy is None else ntfy
    s = ROOT / "scripts"
    return [[py, str(s / "kupon_kontrol.py"), "kontrol"],
            [py, str(s / "kupon_kontrol.py"), "ilk11", "--bildir"],
            [py, str(s / "oran_firsat.py"), *(["--ntfy"] if ntfy else [])]]


def main() -> int:
    failed = 0
    for cmd in steps():
        r = subprocess.run(cmd, cwd=ROOT)
        if r.returncode:
            failed += 1
            print(f"⚠ {Path(cmd[1]).name} {' '.join(cmd[2:])}: çıkış {r.returncode}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
