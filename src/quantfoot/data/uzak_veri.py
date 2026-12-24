"""Uzak daldaki veri dosyalarını çalışma ağacına ve dallara dokunmadan okur.

Bilgisayardaki depoda gönderilmemiş commit ya da kaydedilmemiş değişiklik varken ``git merge --ff-only`` hiç
ilerleyemez ve uygulama eski fiyatta kalır. Kullanıcının commit'ini birleştirmek ya da geri almak yerine yalnız fiyat ve
kadro dosyalarının uzaktaki son hâli ayrı bir klasöre yazılır; okuyanlar o kopyayı kullanır.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path
from typing import Iterable

FIYAT = "data/global_odds/latest/references.json"
_GIZLI = 0x08000000 if sys.platform == "win32" else 0  # CREATE_NO_WINDOW


def _git(kok: Path, *args: str, timeout: int) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=kok, capture_output=True, timeout=timeout, creationflags=_GIZLI)


def al(kok: Path, hedef: Path, dosyalar: Iterable[str] = (FIYAT,), *, fetch: bool = True, dal: str = "@{u}") -> list[str]:
    """``dal``daki dosyaları ``hedef/<yol>`` altına yazar; yazılanların yolunu döner. Ağ ya da git hatası ``OSError``."""
    try:
        if fetch and _git(kok, "fetch", "-q", "origin", timeout=90).returncode != 0:
            raise OSError("GitHub'a ulaşılamadı")
        yazilan = []
        for yol in dosyalar:
            r = _git(kok, "show", f"{dal}:{yol}", timeout=60)
            if r.returncode != 0:  # bu ayın dosyası henüz yok olabilir
                continue
            p = hedef / yol
            p.parent.mkdir(parents=True, exist_ok=True)
            if not (p.is_file() and p.read_bytes() == r.stdout):
                tmp = p.with_name(f"{p.name}.{os.getpid()}.yaziliyor")
                tmp.write_bytes(r.stdout)
                os.replace(tmp, p)
            yazilan.append(yol)
        return yazilan
    except subprocess.TimeoutExpired as exc:
        raise OSError(f"git zaman aşımı: {exc}") from exc
