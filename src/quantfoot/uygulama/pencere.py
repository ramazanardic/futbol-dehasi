"""Masaüstü penceresi: tek örnek, kendi görev çubuğu kimliği ve simgesi, konumu hatırlanan pywebview penceresi.

Ön yüz yerel dosyadan (``file://``) yüklenir, Python işlevleri ``js_api`` ile doğrudan çağrılır: HTTP sunucusu ve
ağ portu yoktur. Pencere kapanınca süreç biter (simge durumuna küçülüp arka planda kalmaz).
"""

from __future__ import annotations

import ctypes
import sys
import threading
from pathlib import Path

from quantfoot.uygulama import yollar

_MUTEX = "Local\\FutbolDehasi.Masaustu.TekOrnek"
ERROR_ALREADY_EXISTS = 183
_tutamak = None  # süreç boyunca açık kalan mutex


def _windows() -> bool:
    return sys.platform == "win32"


def zaten_acik() -> bool:
    """İkinci kopya açılıyorsa True; ilk kopyanın penceresi öne getirilir."""
    global _tutamak
    if not _windows():
        return False
    k32 = ctypes.windll.kernel32
    _tutamak = k32.CreateMutexW(None, False, _MUTEX)
    if k32.GetLastError() != ERROR_ALREADY_EXISTS:
        return False
    u32 = ctypes.windll.user32
    hwnd = u32.FindWindowW(None, yollar.UYGULAMA_ADI)
    if hwnd:
        u32.ShowWindow(hwnd, 9)  # SW_RESTORE
        u32.SetForegroundWindow(hwnd)
    return True


def gorev_cubugu_kimligi() -> None:
    """Görev çubuğunda pythonw değil "Futbol Dehası" ve kendi simgesi görünsün."""
    if _windows():
        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(yollar.APP_ID)
        except (AttributeError, OSError):
            pass


def _gunluk() -> None:
    """pythonw altında stdout/stderr yoktur; hatalar uygulama klasöründeki gunluk.txt'ye yazılır."""
    if sys.stdout is None or sys.stderr is None:
        f = open(yollar.durum_klasoru() / "gunluk.txt", "a", encoding="utf-8", buffering=1)  # noqa: SIM115
        sys.stdout = sys.stdout or f
        sys.stderr = sys.stderr or f


def pencere_durumu() -> dict:
    d = yollar.json_oku(yollar.durum_klasoru() / "pencere.json", {})
    if not isinstance(d, dict):
        d = {}
    w, h = int(d.get("width") or 1480), int(d.get("height") or 920)
    x, y = d.get("x"), d.get("y")
    ekran_disi = not isinstance(x, int) or not isinstance(y, int) or not (-200 < x < 6000 and -50 < y < 4000)
    return {"width": max(1200, w), "height": max(760, h), "x": None if ekran_disi else x,
            "y": None if ekran_disi else y, "maximized": bool(d.get("maximized"))}


def _durum_kaydet(win, buyuk: dict) -> None:
    try:
        veri = {"maximized": buyuk.get("on", False)}
        if not veri["maximized"]:
            veri.update(width=int(win.width), height=int(win.height), x=int(win.x), y=int(win.y))
        else:
            eski = pencere_durumu()
            veri.update(width=eski["width"], height=eski["height"], x=eski["x"], y=eski["y"])
        yollar.json_yaz(yollar.durum_klasoru() / "pencere.json", veri)
    except Exception:  # noqa: BLE001 - konum kaydedilemezse bir sonraki açılış varsayılan boyutta olur
        pass


def main() -> int:
    if zaten_acik():
        return 0
    _gunluk()
    gorev_cubugu_kimligi()
    import webview

    from quantfoot.uygulama.kopru import Api

    api = Api()
    durum = pencere_durumu()
    index = (yollar.ARAYUZ / "index.html").resolve()
    win = webview.create_window(
        yollar.UYGULAMA_ADI, url=index.as_uri(), js_api=api, width=durum["width"], height=durum["height"],
        x=durum["x"], y=durum["y"], min_size=(1200, 760), background_color="#FFFFFF", text_select=True,
        maximized=durum["maximized"],
    )
    api._baglan(win)
    buyuk = {"on": durum["maximized"]}
    win.events.maximized += lambda *_: buyuk.update(on=True)
    win.events.restored += lambda *_: buyuk.update(on=False)
    win.events.closing += lambda *_: _durum_kaydet(win, buyuk)
    win.events.closing += lambda *_: api._durdur()
    basladi = threading.Event()

    def otomatik(*_) -> None:  # ön yüz yüklenince bir kez: açılış güncellemesi, logolar, önceden hazırlama
        if not basladi.is_set():
            basladi.set()
            api._otomatik_baslat()

    win.events.loaded += otomatik

    def isit() -> None:  # bugünün ve yarının listesi önbelleğe; ilk ekran açılınca beklemesin
        for gun_ofs in (0, 1):
            try:
                gun = api.baslangic()["bugun" if gun_ofs == 0 else "yarin"]
                api.gunun_listesi(gun)
            except Exception:  # noqa: BLE001
                pass

    threading.Thread(target=isit, daemon=True, name="isitma").start()
    simge = yollar.SIMGE if Path(yollar.SIMGE).is_file() else None
    webview.start(gui="edgechromium" if _windows() else None, icon=str(simge) if simge else None,
                  private_mode=True, storage_path=str(yollar.alt_klasor("webview")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
