"""Uygulamanın kendiliğinden yaptığı işler: veri güncelleme (yalnız git fetch/merge), maç analizlerini önceden
hazırlama, Windows ile başlama ve GitHub otomasyon durumu.

Hiçbiri depoya yazmaz, push etmez, sır kullanmaz (haber okuyan yapay zekâ ayrı: ``yapay_zeka.py``). Zaman ve git dışarıdan verilebilir (testler sahteler).
"""

from __future__ import annotations

import ctypes
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
from pathlib import Path
from typing import Any, Callable

from quantfoot.data import uzak_veri
from quantfoot.uygulama import yollar

_GIZLI = 0x08000000 if sys.platform == "win32" else 0  # CREATE_NO_WINDOW: pythonw altında konsol açılmasın

VARSAYILAN_AYAR = {"guncelleme_dk": 15, "oto_arastirma": True, "yapay_zeka": True, "en_az_oran": 1.2}
NESINE_ORANLARI = "reports/ileri_kayit/son_oranlar.json"  # saatlik işin yazdığı güncel Nesine oranları (24 saat)
ORAN_TABANLARI = (1.0, 1.1, 1.2, 1.3, 1.4, 1.5)  # öne çıkarılan sonuç için en düşük oran (yalnız ekran süzgeci)
ARALIKLAR = (5, 10, 15, 30, 60)
PENCERE_SA = 24           # önceden hazırlanan maçlar: önümüzdeki 24 saatte başlayanlar
YAKIN_SA = 6              # bu kadar kalan maç önce hazırlanır ve fiyat/ilk 11 değiştikçe yenilenir
UZAK_YENILEME_SA = 6      # daha uzaktaki maç yalnız bu kadar eskiyince yenilenir (maç başı ~10 sn işlemci)
HAZIR_EN_ESKI_SA = 3      # hazır analiz bundan eskiyse (araştırma bayatlar) yeniden yapılır
ILK11_DK = 80             # başlamaya bu kadar kala ilk 11 yoksa ESPN'e yeniden bakılır
ILK11_YOKLAMA_DK = 15     # ... en fazla bu sıklıkla
BOSTA_SN = 300            # yeni sürüm için uygulama, bilgisayar bu kadar süre kullanılmayınca yeniden açılır
UYANMA_ESIGI_SN = 120     # 30 sn'lik bekleme bundan uzun sürdüyse bilgisayar uykudan uyanmıştır


def ayar(ad: str) -> Any:
    return yollar.ayarlar().get(ad, VARSAYILAN_AYAR.get(ad))


# ------------------------------------------------------------------------------------------------ git (salt okuma)
class Git:
    """``git fetch`` + yalnız ileri sarma; aynı anda tek git işlemi. Yerel değişiklik ya da gönderilmemiş commit varsa
    dala dokunmaz, yalnız güncel fiyat ve kadro dosyalarını ayrı klasöre okur (``uzak_veri``)."""

    def __init__(self, kok: Path) -> None:
        self.kok = Path(kok)
        self.kilit = threading.Lock()

    def _git(self, *args: str, timeout: int = 30) -> subprocess.CompletedProcess:
        return subprocess.run(["git", *args], cwd=self.kok, capture_output=True, text=True, timeout=timeout,
                              creationflags=_GIZLI, encoding="utf-8", errors="replace")

    def guncelle(self) -> dict[str, Any]:
        """Sonuç ``durum``: guncel | yerel | cevrimdisi | hata | mesgul; ``yeni`` True ise yeni commit geldi."""
        if not self.kilit.acquire(blocking=False):
            return {"durum": "mesgul", "yeni": False, "mesaj": "Başka bir güncelleme sürüyor."}
        try:
            durum = self._git("status", "--porcelain", "--untracked-files=no")
            if durum.returncode != 0:
                return {"durum": "hata", "yeni": False, "mesaj": f"git durumu okunamadı: {durum.stderr.strip()[:200]}"}
            if durum.stdout.strip():
                dosyalar = [s[3:] for s in durum.stdout.splitlines()[:5]]
                return self._ayri_oku("yerel", "Depoda kaydedilmemiş yerel değişiklik var; dal ilerletilmedi. "
                                               f"Değişen dosyalar: {', '.join(dosyalar)}")
            once = self._git("rev-parse", "HEAD").stdout.strip()
            f = self._git("fetch", "-q", "origin", timeout=90)
            if f.returncode != 0:
                return {"durum": "cevrimdisi", "yeni": False,
                        "mesaj": f"GitHub'a ulaşılamadı: {(f.stderr or f.stdout).strip()[:200]}"}
            hedef = self._git("rev-parse", "@{u}")
            if hedef.returncode != 0:
                return {"durum": "hata", "yeni": False, "mesaj": f"Uzak dal bulunamadı: {hedef.stderr.strip()[:200]}"}
            hedef_sha = hedef.stdout.strip()
            if hedef_sha == once:
                self._ayri_sil()
                return {"durum": "guncel", "yeni": False, "mesaj": "Veri zaten güncel."}
            if self._git("merge-base", "--is-ancestor", "HEAD", "@{u}").returncode == 1:
                n = self._git("rev-list", "--count", "@{u}..HEAD").stdout.strip() or "?"
                return self._ayri_oku("ayrisma", f"Bu klasörde GitHub'a gönderilmemiş {n} commit var; dal ilerletilmedi. "
                                                 "Commit gönderilince her şey yeniden güncellenir.", fetch=False)
            m = self._git("merge", "--ff-only", "-q", "@{u}", timeout=180)
            if m.returncode != 0:
                return {"durum": "hata", "yeni": False,
                        "mesaj": f"Veri çekilemedi: {(m.stderr or m.stdout).strip()[:300]}"}
            self._ayri_sil()
            return {"durum": "guncel", "yeni": True, "once": once, "sonra": hedef_sha, "mesaj": "Güncel veri çekildi."}
        except (OSError, subprocess.TimeoutExpired) as exc:
            return {"durum": "cevrimdisi", "yeni": False, "mesaj": f"git çalıştırılamadı: {exc}"}
        finally:
            self.kilit.release()

    def _ayri_oku(self, durum: str, mesaj: str, *, fetch: bool = True) -> dict[str, Any]:
        """Dal ilerletilemiyor: fiyat ve bu ayın kadro dosyası uzaktan ayrı klasöre okunur."""
        klasor = yollar.uzak_veri_klasoru()
        fiyat = klasor / uzak_veri.FIYAT
        once = fiyat.read_bytes() if fiyat.is_file() else None
        ay = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m")
        try:
            yazilan = uzak_veri.al(self.kok, klasor, (uzak_veri.FIYAT, NESINE_ORANLARI,
                                                         f"data/ileri_kayit/{ay}/kadro.jsonl"), fetch=fetch)
        except OSError as exc:
            return {"durum": durum, "yeni": False, "fiyat_ayri": False, "mesaj": f"{mesaj} Güncel fiyat da okunamadı: {exc}"}
        if uzak_veri.FIYAT not in yazilan:
            return {"durum": durum, "yeni": False, "fiyat_ayri": False, "mesaj": f"{mesaj} Güncel fiyat okunamadı."}
        return {"durum": durum, "yeni": fiyat.read_bytes() != once, "fiyat_ayri": True,
                "mesaj": f"{mesaj} Güncel fiyatlar yine de ayrıca okundu."}

    @staticmethod
    def _ayri_sil() -> None:
        shutil.rmtree(yollar.uzak_veri_klasoru(), ignore_errors=True)

    def bas(self) -> str | None:
        """Yerel HEAD."""
        try:
            r = self._git("rev-parse", "HEAD")
        except (OSError, subprocess.TimeoutExpired):
            return None
        return r.stdout.strip() or None if r.returncode == 0 else None

    def kod_degisti(self, once: str) -> bool:
        """``once`` commit'inden bu yana uygulama kodu değişti mi (yalnız veri commit'leri sayılmaz)."""
        try:
            r = self._git("diff", "--name-only", once, "HEAD", "--", "src", "scripts")
        except (OSError, subprocess.TimeoutExpired):
            return False
        return r.returncode == 0 and bool(r.stdout.strip())

    def son_veri_utc(self) -> str | None:
        """Yerel son commit zamanı (çevrimdışıyken "son veri" olarak gösterilir)."""
        try:
            r = self._git("log", "-1", "--format=%cI")
        except (OSError, subprocess.TimeoutExpired):
            return None
        return r.stdout.strip() or None if r.returncode == 0 else None

    def depo_adi(self) -> str | None:
        """origin adresinden ``sahip/depo`` (GitHub otomasyon durumu için)."""
        try:
            r = self._git("remote", "get-url", "origin")
        except (OSError, subprocess.TimeoutExpired):
            return None
        m = re.search(r"github\.com[:/]([^/\s]+)/([^/\s]+?)(?:\.git)?$", r.stdout.strip())
        return f"{m.group(1)}/{m.group(2)}" if m else None


def kontrol_zamani(son_kontrol: float | None, son_tik: float, simdi: float, aralik_sn: float) -> str | None:
    """Periyodik denetim kararı (saniye cinsinden duvar saati). Dönüş: "acilis" | "uyanis" | "periyodik" | None."""
    if son_kontrol is None:
        return "acilis"
    if simdi - son_tik > UYANMA_ESIGI_SN:
        return "uyanis"
    if simdi - son_kontrol >= aralik_sn:
        return "periyodik"
    return None


# ------------------------------------------------------------------------------------------------ ilk 11
_KADRO_ONBELLEK: dict[str, tuple[tuple[int, int], list[dict]]] = {}
_KADRO_KILIT = threading.Lock()


def bosta_sn() -> float:
    """Klavye ve fareye en son dokunulmasından bu yana geçen süre; okunamazsa 0 (kullanılıyor say)."""
    if sys.platform != "win32":
        return 0.0

    class SonGiris(ctypes.Structure):
        _fields_ = [("cbSize", ctypes.c_uint), ("dwTime", ctypes.c_uint)]

    g = SonGiris(cbSize=ctypes.sizeof(SonGiris))
    if not ctypes.windll.user32.GetLastInputInfo(ctypes.byref(g)):
        return 0.0
    return ((ctypes.windll.kernel32.GetTickCount() - g.dwTime) & 0xFFFFFFFF) / 1000


def kod_calisir() -> bool:
    """İnen kod ayrı bir süreçte yüklenebiliyor mu: bozuk sürüm için açık uygulama kapatılmaz."""
    kok = yollar.depo_koku()
    try:
        r = subprocess.run([sys.executable, "-c", "import quantfoot.uygulama.pencere, quantfoot.uygulama.kopru, webview"],
                           cwd=kok, env={**os.environ, "PYTHONPATH": str(kok / "src")}, capture_output=True,
                           stdin=subprocess.DEVNULL, timeout=120, creationflags=_GIZLI)
    except (OSError, subprocess.TimeoutExpired):
        return False
    return r.returncode == 0


def _kadro_kayitlari(ay: str) -> list[dict]:
    path = yollar.veri_dosyasi(f"data/ileri_kayit/{ay}/kadro.jsonl",
                               yollar.depo_koku() / "data" / "ileri_kayit" / ay / "kadro.jsonl")
    try:
        st = path.stat()
    except OSError:
        return []
    imza = (st.st_size, int(st.st_mtime))
    with _KADRO_KILIT:
        hit = _KADRO_ONBELLEK.get(ay)
        if hit and hit[0] == imza:
            return hit[1]
        out = []
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if isinstance(r, dict) and r.get("home") and r.get("away") and r.get("kickoff_utc"):
                out.append({"home": r["home"], "away": r["away"], "kickoff_utc": r["kickoff_utc"]})
        _KADRO_ONBELLEK[ay] = (imza, out)
        return out


def ilk11_var(ev: str, dep: str, baslama_utc: str) -> bool:
    """ilk11-guncelle otomasyonu bu maçın açıklanan ilk 11'ini depoya yazdı mı (data/ileri_kayit/*/kadro.jsonl)."""
    from quantfoot.uygulama import motor

    gm = motor._gm()
    try:
        ay = gm._utc(baslama_utc).strftime("%Y-%m")
    except (TypeError, ValueError):
        return False
    hedef = {"home": ev, "away": dep, "kickoff_utc": baslama_utc}
    for r in _kadro_kayitlari(ay):
        try:
            if gm.same_match(hedef, r):
                return True
        except (KeyError, TypeError, ValueError):
            continue
    return False


# ------------------------------------------------------------------------------------------------ hazır analizler
def surum(satir: dict[str, Any], ilk11: bool) -> str:
    """Hazır analizin veri sürümü: maçın fiyattan gelen olasılıkları + ilk 11 durumu. Fiyat değişince eskir."""
    parca = [satir.get(k) for k in ("anahtar", "baslama_utc", "ms", "ust25", "kg", "kaynak", "gol_fiyati")]
    return hashlib.sha1(json.dumps([parca, bool(ilk11)], default=str).encode("utf-8")).hexdigest()[:16]


def _dosya(anahtar: str) -> Path:
    return yollar.alt_klasor("hazir") / f"{hashlib.sha1(anahtar.encode('utf-8')).hexdigest()[:16]}.json"


def hazir_oku(anahtar: str) -> dict[str, Any] | None:
    k = yollar.json_oku(_dosya(anahtar), None)
    return k if isinstance(k, dict) and k.get("anahtar") == anahtar and isinstance(k.get("sonuc"), dict) else None


def hazir_yaz(satir: dict[str, Any], sonuc: dict[str, Any], now: dt.datetime, ilk11_kadro: bool) -> dict[str, Any]:
    from quantfoot.data.oto_arastirma import ILK11_KESIN

    # Yalnız ESPN'in açıkladığı kadro kesindir; haberdeki "muhtemel 11" ESPN'e yeniden bakılmasını durdurmaz.
    arastirma_ilk11 = any(b.get("anahtar") == "muhtemel_11" and str(b.get("metin") or "").startswith(ILK11_KESIN)
                          for b in (sonuc.get("arastirma") or {}).get("basliklar") or [])
    kayit = {"anahtar": satir["anahtar"], "surum": surum(satir, ilk11_kadro),
             "ilk11": bool(ilk11_kadro or arastirma_ilk11), "hazirlanma_utc": now.isoformat(timespec="seconds"),
             "sonuc": sonuc}
    yollar.json_yaz(_dosya(satir["anahtar"]), kayit)
    return kayit


def hazir_gecerli(kayit: dict[str, Any] | None, satir: dict[str, Any], now: dt.datetime, ilk11_kadro: bool) -> bool:
    if not kayit or kayit.get("surum") != surum(satir, ilk11_kadro):
        return False
    try:
        yas = (now - dt.datetime.fromisoformat(kayit["hazirlanma_utc"])).total_seconds()
        kalan = (dt.datetime.fromisoformat(str(satir["baslama_utc"]).replace("Z", "+00:00")) - now).total_seconds()
    except (KeyError, TypeError, ValueError):
        return False
    if yas < 0 or yas > HAZIR_EN_ESKI_SA * 3600:
        return False
    if 0 < kalan <= ILK11_DK * 60 and not kayit.get("ilk11") and yas >= ILK11_YOKLAMA_DK * 60:
        return False  # ilk 11 açıklanmış olabilir: ESPN'e yeniden bakılsın
    return True


def uzak(satir: dict[str, Any], now: dt.datetime) -> bool:
    ko = dt.datetime.fromisoformat(str(satir["baslama_utc"]).replace("Z", "+00:00"))
    return ko > now + dt.timedelta(hours=YAKIN_SA)


def uzak_yeterli(kayit: dict[str, Any] | None, satir: dict[str, Any], now: dt.datetime) -> bool:
    """Maça çok varken hazır analiz fiyat değişse de arka planda yenilenmez; açılırsa zaten yeniden hesaplanır."""
    if not kayit or not uzak(satir, now):
        return False
    try:
        yas = now - dt.datetime.fromisoformat(kayit["hazirlanma_utc"])
    except (KeyError, TypeError, ValueError):
        return False
    return dt.timedelta(0) <= yas <= dt.timedelta(hours=UZAK_YENILEME_SA)


BUYUK_LIGLER = {"E0", "SP1", "D1", "I1", "F1", "T1", "P1", "N1", "E1", "B1"}


def oncelik_sirasi(satirlar: list[dict[str, Any]], now: dt.datetime,
                   markada_var: Callable[[str], bool] = lambda _ad: False) -> list[dict[str, Any]]:
    """Önümüzdeki ``PENCERE_SA`` saatte başlayan maçlar: önce yakın olan, sonra büyük lig / marka kitinde logosu olan, keskin gol fiyatı
    olan ve fiyatı taze olan, sonra başlama saati. Kadın maçı (ya da doğrulanamayan) hiçbir zaman girmez."""
    from quantfoot.uygulama import motor

    adaylar = []
    for s in satirlar:
        try:
            ko = dt.datetime.fromisoformat(str(s["baslama_utc"]).replace("Z", "+00:00"))
        except (KeyError, TypeError, ValueError):
            continue
        if not (now < ko <= now + dt.timedelta(hours=PENCERE_SA)):
            continue
        if motor.kapsam_nedeni(s.get("ev"), s.get("dep"), s.get("lig")):
            continue
        onemli = s.get("lig_kodu") in BUYUK_LIGLER or markada_var(s.get("ev")) or markada_var(s.get("dep"))
        puan = 2 * bool(onemli) + bool(s.get("gol_fiyati")) + (not s.get("eski_fiyat"))
        adaylar.append((uzak(s, now), -puan, ko, s))
    adaylar.sort(key=lambda x: x[:3])
    return [s for *_, s in adaylar]


def dusuk_oncelik() -> None:
    """Çağıran iş parçacığını Windows'ta en düşük önceliğe alır (önceden hazırlama CPU'yu boğmasın)."""
    if sys.platform != "win32":
        return
    try:
        import ctypes

        k32 = ctypes.windll.kernel32
        k32.SetThreadPriority(k32.GetCurrentThread(), -2)  # THREAD_PRIORITY_LOWEST
    except (AttributeError, OSError):
        pass


# ------------------------------------------------------------------------------------------------ Windows ile başla
KISAYOL_ADI = "Futbol Dehası.lnk"


def baslangic_klasoru() -> Path:
    ozel = os.environ.get("FUTBOL_DEHASI_BASLANGIC")
    if ozel:
        return Path(ozel)
    appdata = os.environ.get("APPDATA") or str(Path.home() / "AppData" / "Roaming")
    return Path(appdata) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Startup"


def baslangicta_acik() -> bool:
    return (baslangic_klasoru() / KISAYOL_ADI).is_file()


def _kisayol_olustur(lnk: Path) -> None:
    exe = Path(sys.executable)
    pythonw = exe.with_name("pythonw.exe")
    hedef = pythonw if pythonw.is_file() else exe
    kok = yollar.depo_koku()
    env = {**os.environ, "FD_LNK": str(lnk), "FD_HEDEF": str(hedef),
           "FD_ARG": f'"{kok / "scripts" / "uygulama_baslat.pyw"}"', "FD_KOK": str(kok), "FD_SIMGE": f"{yollar.SIMGE},0"}
    betik = ("$k=(New-Object -ComObject WScript.Shell).CreateShortcut($env:FD_LNK);$k.TargetPath=$env:FD_HEDEF;"
             "$k.Arguments=$env:FD_ARG;$k.WorkingDirectory=$env:FD_KOK;$k.IconLocation=$env:FD_SIMGE;"
             "$k.Description='Futbol Dehasi';$k.Save()")
    r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", betik], env=env,
                       capture_output=True, text=True, timeout=30, creationflags=_GIZLI)
    if r.returncode != 0 or not lnk.is_file():
        raise OSError(f"Başlangıç kısayolu oluşturulamadı: {(r.stderr or r.stdout).strip()[:200]}")


def baslangic_ayarla(acik: bool, olustur: Callable[[Path], None] | None = None) -> bool:
    lnk = baslangic_klasoru() / KISAYOL_ADI
    if acik:
        lnk.parent.mkdir(parents=True, exist_ok=True)
        (olustur or _kisayol_olustur)(lnk)
    else:
        lnk.unlink(missing_ok=True)
    return lnk.is_file()


# ------------------------------------------------------------------------------------------------ GitHub otomasyonu
IZLENEN_ISLER = ("oran-tazele", "ilk11-guncelle", "ileri-kayit", "global-odds", "arsiv-guncelle")


def otomasyon_ozeti(runs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """GitHub Actions çalışmalarından her izlenen işin en son çalışması."""
    son: dict[str, dict[str, Any]] = {}
    for r in runs:
        ad = r.get("name")
        if ad in IZLENEN_ISLER and ad not in son:
            son[ad] = {"ad": ad, "durum": r.get("status"), "sonuc": r.get("conclusion"),
                       "zaman_utc": r.get("updated_at") or r.get("created_at")}
    return [son[a] for a in IZLENEN_ISLER if a in son]


def github_calismalari(depo: str, timeout: float = 6) -> list[dict[str, Any]]:
    """Herkese açık GitHub API'sinden son çalışmalar (kimliksiz, salt okuma). Ağ yoksa boş liste."""
    import requests

    try:
        r = requests.get(f"https://api.github.com/repos/{depo}/actions/runs", params={"per_page": 40},
                         headers={"Accept": "application/vnd.github+json", "User-Agent": "FutbolDehasi-Masaustu"},
                         timeout=timeout)
    except requests.RequestException:
        return []
    if r.status_code != 200:
        return []
    try:
        return list(r.json().get("workflow_runs") or [])
    except ValueError:
        return []
