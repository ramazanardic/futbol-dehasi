"""pywebview ``js_api`` köprüsü: ön yüz ``window.pywebview.api.<yöntem>()`` ile bu sınıfı doğrudan çağırır.

Ağ portu açılmaz. Uzun işler (maç analizi, liste yenileme) ayrı iş parçacığında çalışır; ilerleme
``window.evaluate_js`` ile ön yüze itilir, ön yüz ayrıca ``is_durumu`` ile sorabilir.
"""

from __future__ import annotations

import datetime as dt
import json
import subprocess
import sys
import threading
import time
import traceback
import uuid
from typing import Any, Callable

from quantfoot.uygulama import motor, yollar
from quantfoot.uygulama.logolar import Logolar

LISTE_TAZE_SN = 15 * 60
_GIZLI = 0x08000000 if sys.platform == "win32" else 0  # CREATE_NO_WINDOW: pythonw altında konsol açılmasın


class Api:
    def __init__(self, *, simdi: Callable[[], dt.datetime] | None = None, ag: bool = True) -> None:
        self._pencere = None
        self._simdi = simdi or (lambda: dt.datetime.now(dt.timezone.utc))
        self._ag = ag
        self._isler: dict[str, dict[str, Any]] = {}
        self._is_kilidi = threading.Lock()
        self._motor_kilidi = threading.RLock()  # gunun_maclari modül önbellekleri iş parçacığı güvenli değil
        self._liste_yenilenen: set[str] = set()
        self._takimlar: list[dict[str, str]] | None = None
        self._logolar: Logolar | None = None

    # ------------------------------------------------------------------------------------------ altyapı
    def _baglan(self, pencere) -> None:  # pywebview "_" ile başlamayan her özniteliği JS'e açar
        self._pencere = pencere

    def _it(self, olay: str, veri: Any) -> None:
        if self._pencere is None:
            return
        try:
            self._pencere.evaluate_js(f"window.uyg && window.uyg.olay({json.dumps(olay)}, "
                                      f"{json.dumps(veri, ensure_ascii=False, default=str)})")
        except Exception:  # noqa: BLE001 - pencere kapanırken itme başarısız olabilir
            pass

    def _logo_deposu(self) -> Logolar:
        if self._logolar is None:
            self._logolar = Logolar(yollar.ayarlar().get("marka_klasoru"))
        return self._logolar

    # ------------------------------------------------------------------------------------------ açılış
    def baslangic(self) -> dict[str, Any]:
        now = self._simdi()
        bugun = motor.tsi_gunu(now)
        ayar = yollar.ayarlar()
        meta = motor.referanslar().get("generated_utc")
        return {"bugun": bugun.isoformat(), "yarin": (bugun + dt.timedelta(days=1)).isoformat(),
                "simdi_utc": now.isoformat(timespec="seconds"), "fiyat_dosyasi_utc": meta,
                "marka_klasoru": ayar.get("marka_klasoru"),
                "marka_var": (yollar.Path(ayar.get("marka_klasoru") or "") / "logolar").is_dir(),
                "karne": motor.karne_notlari().get("_ozet")}

    # ------------------------------------------------------------------------------------------ günün listesi
    def _liste_yolu(self, gun: str):
        return yollar.alt_klasor("liste") / f"{gun}.json"

    def gunun_listesi(self, gun: str, zorla: bool = False) -> dict[str, Any]:
        """Önbellekteki liste hemen döner (ilk ekran hızlı); eskiyse arka planda yenilenir ve ``liste`` olayı itilir."""
        dosya = self._liste_yolu(gun)
        eski = yollar.json_oku(dosya, None)
        taze = False
        if isinstance(eski, dict) and eski.get("referans_imzasi") == motor.referans_imzasi():
            try:
                yas = (self._simdi() - dt.datetime.fromisoformat(eski["hazirlanma_utc"])).total_seconds()
                taze = 0 <= yas <= LISTE_TAZE_SN
            except (KeyError, TypeError, ValueError):
                taze = False
        if isinstance(eski, dict) and not zorla:
            if not taze:
                self._liste_arka_planda(gun)
            return {**eski, "yenileniyor": not taze}
        return self._liste_hesapla(gun)

    def _liste_hesapla(self, gun: str) -> dict[str, Any]:
        with self._motor_kilidi:
            hazir = yollar.json_oku(self._liste_yolu(gun), None)  # başka iş parçacığı az önce hesapladıysa
            if isinstance(hazir, dict) and hazir.get("referans_imzasi") == motor.referans_imzasi():
                try:
                    yas = (self._simdi() - dt.datetime.fromisoformat(hazir["hazirlanma_utc"])).total_seconds()
                    if 0 <= yas <= 60:
                        return {**hazir, "yenileniyor": False}
                except (KeyError, TypeError, ValueError):
                    pass
            veri = motor.gun_listesi(dt.date.fromisoformat(gun), self._simdi(), espn=self._ag)
        yollar.json_yaz(self._liste_yolu(gun), veri)
        return {**veri, "yenileniyor": False}

    def _liste_arka_planda(self, gun: str) -> None:
        with self._is_kilidi:
            if gun in self._liste_yenilenen:
                return
            self._liste_yenilenen.add(gun)

        def is_() -> None:
            try:
                self._it("liste", self._liste_hesapla(gun))
            except Exception as exc:  # noqa: BLE001
                self._it("liste_hata", {"gun": gun, "hata": f"{type(exc).__name__}: {exc}"})
            finally:
                with self._is_kilidi:
                    self._liste_yenilenen.discard(gun)

        threading.Thread(target=is_, daemon=True, name=f"liste-{gun}").start()

    # ------------------------------------------------------------------------------------------ işler
    def _is_baslat(self, tur: str, baslik: str, fn: Callable[[Callable[[str, str], None]], dict]) -> str:
        kimlik = uuid.uuid4().hex[:10]
        kayit = {"kimlik": kimlik, "tur": tur, "baslik": baslik, "durum": "calisiyor", "adimlar": [],
                 "sonuc": None, "hata": None, "kapsam_disi": False, "basladi": time.time()}
        with self._is_kilidi:
            self._isler[kimlik] = kayit

        def ilerleme(ad: str, durum: str) -> None:
            with self._is_kilidi:
                adimlar = kayit["adimlar"]
                hit = next((a for a in adimlar if a["ad"] == ad), None)
                if hit is None:
                    adimlar.append({"ad": ad, "baslik": motor.ADIM_ADLARI.get(ad, ad), "durum": durum})
                else:
                    hit["durum"] = durum
            self._it("ilerleme", {"kimlik": kimlik, "adimlar": kayit["adimlar"]})

        def calis() -> None:
            try:
                with self._motor_kilidi:
                    sonuc = fn(ilerleme)
                sonuc["kimlik"] = motor.analiz_kimligi(sonuc)
                self._gecmise_yaz(sonuc)
                kayit.update(durum="tamam", sonuc=sonuc)
            except motor.KapsamDisi as exc:
                kayit.update(durum="reddedildi", hata=str(exc), kapsam_disi=True)
            except LookupError as exc:
                kayit.update(durum="hata", hata=str(exc))
            except Exception as exc:  # noqa: BLE001 - hata ön yüzde açıkça gösterilir
                traceback.print_exc()
                kayit.update(durum="hata", hata=f"{type(exc).__name__}: {str(exc)[:300]}")
            self._it("is_bitti", self.is_durumu(kimlik))

        threading.Thread(target=calis, daemon=True, name=f"is-{kimlik}").start()
        return kimlik

    def is_durumu(self, kimlik: str) -> dict[str, Any] | None:
        with self._is_kilidi:
            kayit = self._isler.get(kimlik)
            if kayit is None:
                return None
            return {k: v for k, v in kayit.items()}

    def mac_analizi(self, gun: str, anahtar: str) -> str:
        """Listeden seçilen keskin fiyatlı maç (Kapanış + Yarı Motoru)."""
        return self._is_baslat("liste", anahtar, lambda ilerleme: motor.fiyatli_analiz(
            dt.date.fromisoformat(gun), anahtar, self._simdi(), ilerleme=ilerleme, ag=self._ag))

    def elle_analiz(self, ev: str, dep: str) -> str:
        """Kullanıcının yazdığı iki takım; kapsam denetimi motor içinde, iş başlamadan da yapılır."""
        return self._is_baslat("elle", f"{ev} - {dep}", lambda ilerleme: motor.elle_analiz(
            ev, dep, self._simdi(), ilerleme=ilerleme, ag=self._ag))

    def kapsam_denetle(self, ev: str, dep: str) -> dict[str, Any]:
        neden = motor.kapsam_nedeni(ev, dep) or motor.kapsam_nedeni(motor.takma_ad_coz(ev), motor.takma_ad_coz(dep))
        return {"uygun": neden is None, "neden": neden}

    # ------------------------------------------------------------------------------------------ geçmiş
    def _gecmis_klasoru(self):
        return yollar.alt_klasor("analizler")

    def _gecmise_yaz(self, sonuc: dict[str, Any]) -> None:
        yollar.json_yaz(self._gecmis_klasoru() / f"{sonuc['kimlik']}.json", sonuc)

    def gecmis(self) -> list[dict[str, Any]]:
        out = []
        for p in self._gecmis_klasoru().glob("*.json"):
            s = yollar.json_oku(p, None)
            if not isinstance(s, dict) or "mac" not in s:
                continue
            m = s["mac"]
            out.append({"kimlik": s.get("kimlik") or p.stem, "ev": m.get("ev"), "dep": m.get("dep"),
                        "lig": m.get("lig"), "gun": m.get("gun"), "saat": m.get("saat"), "motor": s.get("motor"),
                        "ana": s.get("ana"), "olusturma_utc": s.get("olusturma_utc"),
                        "logo_ev": m.get("logo_ev"), "logo_dep": m.get("logo_dep")})
        out.sort(key=lambda r: str(r.get("olusturma_utc") or ""), reverse=True)
        return out

    def gecmis_ac(self, kimlik: str) -> dict[str, Any] | None:
        if not kimlik.isalnum():
            return None
        return yollar.json_oku(self._gecmis_klasoru() / f"{kimlik}.json", None)

    def gecmis_sil(self, kimlik: str) -> bool:
        if not kimlik.isalnum():
            return False
        p = self._gecmis_klasoru() / f"{kimlik}.json"
        if p.is_file():
            p.unlink()
            return True
        return False

    # ------------------------------------------------------------------------------------------ takım arama
    def _takim_dizini(self) -> list[dict[str, str]]:
        if self._takimlar is not None:
            return self._takimlar
        now = self._simdi()
        gorulen: dict[str, dict[str, str]] = {}
        for ref in motor.referanslar().get("references") or []:
            if motor.excluded(ref):
                continue
            for side in ("home", "away"):
                ad = str(ref.get(side) or "").strip()
                if ad and not motor.excluded({"home": ad}):
                    gorulen.setdefault(motor._sade(ad), {"ad": ad, "not": "fiyat listesinde"})
        try:
            with self._motor_kilidi:
                gruplar = motor._arsiv_gruplari(motor.tsi_gunu(now), now)
            for g in gruplar.values():
                for ad in set(g.HomeTeam) | set(g.AwayTeam):
                    gorulen.setdefault(motor._sade(ad), {"ad": str(ad), "not": "arşivde"})
        except Exception:  # noqa: BLE001 - arşiv okunamazsa yalnız fiyat listesi önerilir
            pass
        self._takimlar = [{"anahtar": k, **v} for k, v in gorulen.items() if k]
        return self._takimlar

    def takim_ara(self, sorgu: str, en_fazla: int = 8) -> list[dict[str, str]]:
        q = motor._sade(sorgu)
        if len(q) < 2:
            return []
        hedef = motor._sade(motor.takma_ad_coz(sorgu))
        puanli = []
        for t in self._takim_dizini():
            k = t["anahtar"]
            words = k.split()
            if k == hedef:
                p = 0
            elif k.startswith(q) or k.startswith(hedef):
                p = 1
            elif any(w.startswith(q) for w in words):
                p = 2
            elif q in k:
                p = 3
            else:
                continue
            puanli.append((p, t["not"] != "fiyat listesinde", len(k), t["ad"], t))
        puanli.sort(key=lambda x: x[:4])
        return [{"ad": t["ad"], "not": t["not"]} for *_, t in puanli[:en_fazla]]

    # ------------------------------------------------------------------------------------------ logolar
    def logo(self, ad: str, url: str | None = None) -> str | None:
        return self._logo_deposu().takim(ad, url if self._ag else None)

    def lig_logo(self, ad: str, url: str | None = None) -> str | None:
        return self._logo_deposu().lig(ad, url if self._ag else None)

    def marka_klasoru_ayarla(self, yol: str) -> dict[str, Any]:
        ayar = yollar.ayar_kaydet(marka_klasoru=str(yol))
        self._logolar = None
        return {"marka_klasoru": ayar["marka_klasoru"],
                "marka_var": (yollar.Path(yol) / "logolar").is_dir()}

    # ------------------------------------------------------------------------------------------ veri güncelleme
    def yenile(self) -> dict[str, Any]:
        """GitHub'daki güncel veriyi ``git pull --ff-only`` ile çeker; yerel değişiklik varsa çekmez ve söyler."""
        root = yollar.depo_koku()

        def git(*args: str, timeout: int = 30) -> subprocess.CompletedProcess:
            return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, timeout=timeout,
                                  creationflags=_GIZLI, encoding="utf-8", errors="replace")

        try:
            durum = git("status", "--porcelain", "--untracked-files=no")
            if durum.returncode != 0:
                return {"tamam": False, "mesaj": f"git durumu okunamadı: {durum.stderr.strip()[:200]}"}
            if durum.stdout.strip():
                dosyalar = [s[3:] for s in durum.stdout.splitlines()[:5]]
                return {"tamam": False, "mesaj": "Depoda kaydedilmemiş yerel değişiklik var; veri çekilmedi. "
                                                 f"Değişen dosyalar: {', '.join(dosyalar)}"}
            onceki = motor.referans_imzasi()
            r = git("pull", "--ff-only", "-q", timeout=180)
        except (OSError, subprocess.TimeoutExpired) as exc:
            return {"tamam": False, "mesaj": f"git çalıştırılamadı: {exc}"}
        if r.returncode != 0:
            return {"tamam": False, "mesaj": f"Veri çekilemedi: {(r.stderr or r.stdout).strip()[:300]}"}
        degisti = motor.referans_imzasi() != onceki
        if degisti:
            for p in yollar.alt_klasor("liste").glob("*.json"):
                p.unlink(missing_ok=True)
        self._takimlar = None
        return {"tamam": True, "degisti": degisti,
                "mesaj": "Güncel veri çekildi." if degisti else "Veri zaten güncel.",
                "fiyat_dosyasi_utc": motor.referanslar().get("generated_utc")}
