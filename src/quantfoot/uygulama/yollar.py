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
    import threading
    import time

    path.parent.mkdir(parents=True, exist_ok=True)
    # İş parçacığı başına geçici ad: aynı dosyayı aynı anda yazan iki iş birbirinin geçici dosyasını ezmez.
    tmp = path.with_suffix(f"{path.suffix}.{os.getpid()}-{threading.get_ident()}.yaziliyor")
    tmp.write_text(json.dumps(veri, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    for deneme in range(6):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:  # Windows: hedef o an başka iş parçacığınca okunuyor/değiştiriliyor
            if deneme == 5:
                tmp.unlink(missing_ok=True)
                raise
            time.sleep(0.05 * (deneme + 1))


GUNLUK_EN_BUYUK = 1_000_000


def gunluge_yaz(baslik: str, exc: BaseException | None = None) -> None:
    """Uygulama içi hata ayrıntısı ``gunluk.txt``'ye; ekranda yalnız anlaşılır Türkçe mesaj gösterilir."""
    import datetime as dt
    import traceback

    try:
        path = durum_klasoru() / "gunluk.txt"
        if path.is_file() and path.stat().st_size > GUNLUK_EN_BUYUK:
            os.replace(path, path.with_suffix(".eski.txt"))
        ayrinti = "".join(traceback.format_exception(exc)) if exc is not None else ""
        with path.open("a", encoding="utf-8") as f:
            f.write(f"[{dt.datetime.now():%Y-%m-%d %H:%M:%S}] {baslik}\n{ayrinti}")
    except OSError:
        pass


def anlasilir_hata(exc: BaseException, ne: str) -> str:
    """Ham Python hatası yerine kullanıcıya gösterilecek Türkçe cümle; ayrıntı günlüğe yazılır."""
    gunluge_yaz(ne, exc)
    if isinstance(exc, LookupError) and str(exc) and not isinstance(exc, KeyError):
        return str(exc)  # motorun kendi Türkçe açıklaması ("Maç güncel fiyat listesinde yok ...")
    if isinstance(exc, (ConnectionError, TimeoutError)) or type(exc).__module__.startswith(("requests", "urllib3")):
        return f"{ne}: internete ulaşılamadı. Bağlantı gelince kendiliğinden yeniden denenir."
    if isinstance(exc, (OSError, ValueError)):
        return f"{ne}: veri dosyası okunamadı. Veri güncellenince düzelir; sürerse ayrıntı gunluk.txt'de."
    return f"{ne}: beklenmeyen bir sorun oluştu. Ayrıntı gunluk.txt dosyasına yazıldı."


def ayarlar() -> dict[str, Any]:
    veri = json_oku(durum_klasoru() / "ayarlar.json", {})
    return {"marka_klasoru": str(MARKA_VARSAYILAN), **(veri if isinstance(veri, dict) else {})}


def ayar_kaydet(**degisen: Any) -> dict[str, Any]:
    veri = {**ayarlar(), **degisen}
    json_yaz(durum_klasoru() / "ayarlar.json", veri)
    return veri


def uzak_veri_klasoru() -> Path:
    """Dal ilerletilemeyince uzaktan okunan veri dosyalarının klasörü (``data/uzak_veri.al``)."""
    return durum_klasoru() / "uzak_veri"


def veri_dosyasi(goreli: str, yerel: Path | None = None) -> Path:
    """Uzaktan okunmuş kopya varsa o, yoksa depodaki dosya. Kopya, dal yeniden ilerleyince silinir."""
    kopya = uzak_veri_klasoru() / goreli
    return kopya if kopya.is_file() else (yerel or REPO_ROOT / goreli)


def depo_koku() -> Path:
    return REPO_ROOT
