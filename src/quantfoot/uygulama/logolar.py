"""Takım ve lig logoları: marka kiti klasörü → yerel önbellek → ESPN (ilk görüldüğünde indirilir) → yer tutucu.

Kulüp logoları telif ve marka içerir; depo herkese açık olduğu için hiçbiri git'e girmez. Önbellek
``%LOCALAPPDATA%\\FutbolDehasi\\logolar`` altındadır, marka kiti logoları kendi klasöründen okunur.
"""

from __future__ import annotations

import base64
import re
import threading
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote, urlsplit

from quantfoot.uygulama import yollar

IZINLI_ALAN = "a.espncdn.com"
EN_BUYUK_BAYT = 1_000_000
_TR = str.maketrans("çğıöşüâîûÇĞİÖŞÜ", "cgiosuaiucgiosu")
_GENEL = {"fc", "cf", "sc", "ac", "afc", "fk", "sk", "club", "de", "the", "cd", "ud", "sv", "as", "us", "ss", "jk"}


def slug(ad: str) -> str:
    text = unicodedata.normalize("NFKD", str(ad or "").translate(_TR)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _kelime(ad: str) -> str:
    return "-".join(w for w in slug(ad).split("-") if w and w not in _GENEL)


class Logolar:
    def __init__(self, marka_klasoru: str | Path | None = None, onbellek: Path | None = None,
                 indirici=None) -> None:
        self.marka = Path(marka_klasoru) if marka_klasoru else yollar.MARKA_VARSAYILAN
        self.onbellek = onbellek or yollar.alt_klasor("logolar")
        self.indirici = indirici or _indir
        self._kilit = threading.Lock()  # yalnız dosya başına kilit sözlüğünü korur; indirmeler paralel
        self._dosya_kilitleri: dict[Path, threading.Lock] = {}
        self._marka_takim = self._dizin(self.marka / "logolar" / "takim")
        self._marka_lig = self._dizin(self.marka / "logolar" / "lig")
        self.kaynak: dict[str, str] = {}  # takım -> "marka" | "onbellek" | "espn" | "yok" (kapsam ölçümü için)

    @staticmethod
    def _dizin(klasor: Path) -> dict[str, Path]:
        if not klasor.is_dir():
            return {}
        out = {}
        for p in sorted(klasor.glob("*.png")):
            out.setdefault(p.stem, p)
            out.setdefault(_kelime(p.stem), p)
        return out

    def _marka_bul(self, ad: str, dizin: dict[str, Path]) -> Path | None:
        for key in (slug(ad), _kelime(ad)):
            if key and key in dizin:
                return dizin[key]
        return None

    def markada_var(self, ad: str) -> bool:
        return bool(ad) and self._marka_bul(ad, self._marka_takim) is not None

    def _veri(self, path: Path) -> str:
        return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")

    def takim(self, ad: str, url: str | None = None) -> str | None:
        return self._bul(ad, url, self._marka_takim, "takim")

    def lig(self, ad: str, url: str | None = None) -> str | None:
        return self._bul(ad, url, self._marka_lig, "lig")

    def _bul(self, ad: str, url: str | None, dizin: dict[str, Path], tur: str) -> str | None:
        if not ad:
            return None
        hit = dizin.get(url) if url else None  # marka kiti anahtarı ("tur.1") doğrudan verilebilir
        hit = hit or self._marka_bul(ad, dizin)
        if hit:
            self.kaynak[ad] = "marka"
            return self._veri(hit)
        klasor = self.onbellek / tur
        klasor.mkdir(parents=True, exist_ok=True)
        path = klasor / f"{slug(ad) or 'adsiz'}.png"
        if path.is_file() and path.stat().st_size > 0:
            self.kaynak[ad] = "onbellek"
            return self._veri(path)
        if url and _izinli(url):
            with self._kilit:
                dosya_kilidi = self._dosya_kilitleri.setdefault(path, threading.Lock())
            with dosya_kilidi:  # aynı logo iki kez indirilmez, farklı logolar aynı anda inebilir
                if not path.is_file():
                    data = self.indirici(url)
                    if data:
                        tmp = path.with_suffix(".part")
                        tmp.write_bytes(data)
                        tmp.replace(path)
            if path.is_file():
                self.kaynak[ad] = "espn"
                return self._veri(path)
        self.kaynak[ad] = "yok"
        return None

    def onceden_indir(self, ciftler: list[tuple[str, str | None]], es: int = 6) -> dict[str, float | int]:
        """Listede görünecek takım logolarını arka planda, ``es`` eşzamanlı indirir (marka kitinde ya da önbellekte
        olanlar atlanır). Ölçüm için indirilen sayı ve süre döner."""
        bekleyen: dict[str, str] = {}
        for ad, url in ciftler:
            if not ad or not url or not _izinli(url) or ad in bekleyen or self.markada_var(ad):
                continue
            path = self.onbellek / "takim" / f"{slug(ad) or 'adsiz'}.png"
            if not (path.is_file() and path.stat().st_size > 0):
                bekleyen[ad] = url
        t0 = time.perf_counter()
        if bekleyen:
            with ThreadPoolExecutor(max_workers=max(1, es), thread_name_prefix="logo") as havuz:
                list(havuz.map(lambda kv: self.takim(*kv), bekleyen.items()))
        indirilen = sum(1 for ad in bekleyen if self.kaynak.get(ad) == "espn")
        return {"aday": len(bekleyen), "indirilen": indirilen, "sn": round(time.perf_counter() - t0, 2)}


def _izinli(url: str) -> bool:
    parts = urlsplit(url)
    return parts.scheme == "https" and parts.hostname == IZINLI_ALAN and parts.path.endswith(".png")


def _kucuk(url: str) -> str:
    """ESPN'in kendi yeniden boyutlandırıcısıyla 160 px PNG (500 px yerine ~10 kat küçük)."""
    path = urlsplit(url).path
    return f"https://{IZINLI_ALAN}/combiner/i?img={quote(path)}&w=160&h=160"


def _indir(url: str) -> bytes | None:
    import requests

    for hedef in (_kucuk(url), url):
        try:
            r = requests.get(hedef, timeout=8, headers={"User-Agent": "FutbolDehasi-Masaustu/1.0"})
        except requests.RequestException:
            continue
        if r.status_code == 200 and r.content[:8] == b"\x89PNG\r\n\x1a\n" and len(r.content) <= EN_BUYUK_BAYT:
            return r.content
    return None
