"""Uygulamanın yerel klasörleri ve küçük JSON ayar dosyası.

Uygulama durumu (geçmiş analizler, liste önbelleği, logo önbelleği, pencere konumu) depo dışında,
``%LOCALAPPDATA%\\FutbolDehasi`` altında durur: depo herkese açık, kulüp logoları ve kişisel geçmiş git'e girmez.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from quantfoot.paths import REPO_ROOT

UYGULAMA_ADI = "Futbol Dehası"
APP_ID = "FutbolDehasi.Masaustu"
ARAYUZ = Path(__file__).resolve().parent / "arayuz"
SIMGE = Path(__file__).resolve().parent / "simge.ico"
MARKA_VARSAYILAN = Path.home() / "Desktop" / "Profesyonel Futbol Videoları" / "marka-kiti"


def durum_klasoru() -> Path:
    """Uygulama verisinin kök klasörü; ``FUTBOL_DEHASI_VERI`` ile değiştirilebilir (testler geçici klasör verir)."""
    base = os.environ.get("FUTBOL_DEHASI_VERI")
    if base:
        root = Path(base)
    else:
        root = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local") / "FutbolDehasi"
    root.mkdir(parents=True, exist_ok=True)
    return root


def alt_klasor(*parts: str) -> Path:
    path = durum_klasoru().joinpath(*parts)
    path.mkdir(parents=True, exist_ok=True)
    return path


def json_oku(path: Path, varsayilan: Any) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return varsayilan


def json_yaz(path: Path, veri: Any) -> None:
    """Önce geçici dosyaya yazıp değiştirir: yarım kalan yazım eski dosyayı bozmaz."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".yaziliyor")
    tmp.write_text(json.dumps(veri, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    os.replace(tmp, path)


def ayarlar() -> dict[str, Any]:
    veri = json_oku(durum_klasoru() / "ayarlar.json", {})
    return {"marka_klasoru": str(MARKA_VARSAYILAN), **(veri if isinstance(veri, dict) else {})}


def ayar_kaydet(**degisen: Any) -> dict[str, Any]:
    veri = {**ayarlar(), **degisen}
    json_yaz(durum_klasoru() / "ayarlar.json", veri)
    return veri


def depo_koku() -> Path:
    return REPO_ROOT
