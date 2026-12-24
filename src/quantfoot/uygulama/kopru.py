"""pywebview ``js_api`` köprüsü: ön yüz ``window.pywebview.api.<yöntem>()`` ile bu sınıfı doğrudan çağırır.

Ağ portu açılmaz. Uzun işler (maç analizi, liste yenileme) ayrı iş parçacığında çalışır; ilerleme
``window.evaluate_js`` ile ön yüze itilir, ön yüz ayrıca ``is_durumu`` ile sorabilir.

Pencere açılınca iki arka plan iş parçacığı başlar (``_otomatik_baslat``): zamanlayıcı (açılışta, aralıkla ve
uykudan uyanınca ``git fetch`` + ileri sarma, yeni commit gelirse listeleri yeniden hesaplar) ve düşük öncelikli
hazırlayıcı (önümüzdeki saatlerin maç analizlerini önceden yapıp ``hazir/`` önbelleğine yazar; geçmişe yazmaz).
"""

from __future__ import annotations

import datetime as dt
import json
import threading
import time
import uuid
from typing import Any, Callable

from quantfoot.uygulama import karne as karne_verisi
from quantfoot.uygulama import motor, otomatik, yapay_zeka, yollar
from quantfoot.uygulama.logolar import Logolar

LISTE_TAZE_SN = 15 * 60
HAZIRLIK_BEKLEME_SN = 2.0   # iki önceden hazırlama arasında: CPU'yu boğmasın
ACILIS_BEKLEME_SN = 20      # önceden hazırlama açılıştan bu kadar sonra başlar


class Api:
    def __init__(self, *, simdi: Callable[[], dt.datetime] | None = None, ag: bool = True) -> None:
        self._pencere = None
        self._simdi = simdi or (lambda: dt.datetime.now(dt.timezone.utc))
        self._ag = ag
        self._isler: dict[str, dict[str, Any]] = {}
        self._is_kilidi = threading.Lock()
        self._motor_kilidi = threading.RLock()  # gunun_maclari modül önbellekleri iş parçacığı güvenli değil
        self._liste_yenilenen: set[str] = set()
        self._karne_hesaplaniyor = False
        self._takimlar: list[dict[str, str]] | None = None
        self._logolar: Logolar | None = None
        self._git: otomatik.Git | None = None
        self._dur = threading.Event()
        self._hazirla_uyandir = threading.Event()
        self._kullanici_isi = 0  # çalışan kullanıcı analizi sayısı; varken hazırlayıcı bekler
        self._kod_sha: str | None = None  # çalışan kodun commit'i
        self._kod_bekliyor = False  # yeni kod indi, uygulama hâlâ eskisiyle çalışıyor
        self._yeniden_ac = False  # pencere kapanınca pencere.main uygulamayı yeniden başlatır
        self._durum: dict[str, Any] = {"durum": "bekliyor", "kontrol_utc": None, "veri_utc": None, "mesaj": "",
                                       "calisiyor": False, "hazirlanan": None, "logo": None}
        self._otomasyon: tuple[float, list] | None = None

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

    def _git_al(self) -> otomatik.Git:
        if self._git is None:
            self._git = otomatik.Git(yollar.depo_koku())
        return self._git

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
                "en_az_oran": float(otomatik.ayar("en_az_oran")),
                "marka_klasoru": ayar.get("marka_klasoru"),
                "marka_var": (yollar.Path(ayar.get("marka_klasoru") or "") / "logolar").is_dir(),
                "karne": motor.karne_notlari().get("_ozet"), "emin": motor.emin_dilimleri(),
                "durum": self.otomatik_durum()}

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
        try:
            return self._liste_hesapla(gun)
        except Exception as exc:  # noqa: BLE001 - ön yüz anlaşılır mesaj ve "Yeniden dene" gösterir
            return {"gun": gun, "maclar": [], "hata": yollar.anlasilir_hata(exc, "Liste hazırlanamadı")}

    def _taze_liste(self, gun: str) -> dict[str, Any] | None:
        """Başka iş parçacığının son 60 sn'de aynı veriyle hesapladığı liste."""
        hazir = yollar.json_oku(self._liste_yolu(gun), None)
        if isinstance(hazir, dict) and hazir.get("referans_imzasi") == motor.referans_imzasi():
            try:
                yas = (self._simdi() - dt.datetime.fromisoformat(hazir["hazirlanma_utc"])).total_seconds()
                if 0 <= yas <= 60:
                    return {**hazir, "yenileniyor": False}
            except (KeyError, TypeError, ValueError):
                pass
        return None

    def _liste_hesapla(self, gun: str) -> dict[str, Any]:
        # Motor meşgulse kilidi beklerken dosyaya bakılır: başka iş bu günü bitirdiyse ekran hemen açılır.
        while not self._motor_kilidi.acquire(timeout=0.25):
            if (hazir := self._taze_liste(gun)) is not None:
                return hazir
        try:
            if (hazir := self._taze_liste(gun)) is not None:
                return hazir
            veri = motor.gun_listesi(dt.date.fromisoformat(gun), self._simdi(), espn=self._ag)
        finally:
            self._motor_kilidi.release()
        try:
            yollar.json_yaz(self._liste_yolu(gun), veri)
        except OSError as exc:  # önbelleğe yazılamasa da liste gösterilir
            yollar.gunluge_yaz("Liste önbelleğe yazılamadı", exc)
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
                self._it("liste_hata", {"gun": gun, "hata": yollar.anlasilir_hata(exc, "Liste yenilenemedi")})
            finally:
                with self._is_kilidi:
                    self._liste_yenilenen.discard(gun)

        threading.Thread(target=is_, daemon=True, name=f"liste-{gun}").start()

    # ------------------------------------------------------------------------------------------ işler
    def _is_baslat(self, tur: str, baslik: str, fn: Callable[[Callable[[str, str], None]], dict],
                   sonra: Callable[[dict], None] | None = None) -> str:
        kimlik = uuid.uuid4().hex[:10]
        kayit = {"kimlik": kimlik, "tur": tur, "baslik": baslik, "durum": "calisiyor", "adimlar": [],
                 "sonuc": None, "hata": None, "kapsam_disi": False, "basladi": time.time()}
        with self._is_kilidi:
            self._isler[kimlik] = kayit
            self._kullanici_isi += 1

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
                sonuc.setdefault("kimlik", motor.analiz_kimligi(sonuc))
                self._gecmise_yaz(sonuc)
                if sonra:
                    sonra(sonuc)
                kayit.update(durum="tamam", sonuc=sonuc)
            except motor.KapsamDisi as exc:
                kayit.update(durum="reddedildi", hata=str(exc), kapsam_disi=True)
            except LookupError as exc:
                kayit.update(durum="hata", hata=yollar.anlasilir_hata(exc, "Analiz tamamlanamadı"))
            except Exception as exc:  # noqa: BLE001 - hata ön yüzde açıkça gösterilir
                kayit.update(durum="hata", hata=yollar.anlasilir_hata(exc, "Analiz tamamlanamadı"))
            finally:
                with self._is_kilidi:
                    self._kullanici_isi -= 1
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
        """Listeden seçilen keskin fiyatlı maç (Kapanış + Yarı Motoru). Önceden hazırlandıysa anında döner."""
        hazir = self._hazir_sonuc(gun, anahtar)
        if hazir is not None:
            return self._hazir_is(anahtar, hazir)
        hazirdan = {"evet": False}

        def fn(ilerleme):
            h = self._hazir_sonuc(gun, anahtar)  # hazırlayıcı bu maçı kullanıcı beklerken bitirdiyse
            if h is not None:
                hazirdan["evet"] = True
                return h
            return motor.fiyatli_analiz(dt.date.fromisoformat(gun), anahtar, self._simdi(), ilerleme=ilerleme,
                                        ag=self._ag)

        def sonra(sonuc):
            if not hazirdan["evet"]:
                self._hazira_kaydet(gun, anahtar, sonuc)

        return self._is_baslat("liste", anahtar, fn, sonra)

    def _hazir_is(self, anahtar: str, sonuc: dict[str, Any]) -> str:
        """Hazır analiz için bitmiş bir iş kaydı; kullanıcı açtığı için geçmişe yazılır."""
        kimlik = uuid.uuid4().hex[:10]
        sonuc.setdefault("kimlik", motor.analiz_kimligi(sonuc))
        self._gecmise_yaz(sonuc)
        with self._is_kilidi:
            self._isler[kimlik] = {"kimlik": kimlik, "tur": "liste", "baslik": anahtar, "durum": "tamam",
                                   "adimlar": [], "sonuc": sonuc, "hata": None, "kapsam_disi": False,
                                   "basladi": time.time(), "hazirdi": True}
        return kimlik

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

    # ------------------------------------------------------------------------------------------ karne
    def karne(self, gun: str | None = None) -> dict[str, Any]:
        """Bir günün karnesi (varsayılan dün). Defter yeni büyüdüyse son tablo hemen döner, yenisi arka planda
        hesaplanıp ``karne`` olayıyla haber verilir."""
        try:
            veri, guncel = karne_verisi.hazir_tablo()
            if veri is None:
                veri, guncel = karne_verisi.tablo(), True
            if not guncel:
                self._karneyi_yenile()
            k = karne_verisi.gun_karnesi(veri, gun, self._simdi())
        except Exception as exc:  # noqa: BLE001 - ön yüz anlaşılır mesaj ve "Yeniden dene" gösterir
            return {"hata": yollar.anlasilir_hata(exc, "Karne hazırlanamadı")}
        # ESPN takım kimliği olmayan sonuçlarda (LiveScore, bekleyen maç) o günün listesindeki logo adresi
        logolar = {}
        for m in (yollar.json_oku(self._liste_yolu(k["gun"]), None) or {}).get("maclar") or []:
            logolar.update({m.get("ev"): m.get("logo_ev"), m.get("dep"): m.get("logo_dep")})
        for m in (*k["maclar"], *k["yanilan"]):
            m["logo_ev"] = m["logo_ev"] or logolar.get(m["ev"])
            m["logo_dep"] = m["logo_dep"] or logolar.get(m["dep"])
        return {**k, "yenileniyor": not guncel}

    def _karneyi_yenile(self) -> None:
        with self._is_kilidi:
            if self._karne_hesaplaniyor:
                return
            self._karne_hesaplaniyor = True

        def is_() -> None:
            try:
                karne_verisi.tablo()
            except Exception as exc:  # noqa: BLE001 - eski tablo ekranda kalır
                yollar.gunluge_yaz("Karne yenilenemedi", exc)
                return
            finally:
                with self._is_kilidi:
                    self._karne_hesaplaniyor = False
            self._it("karne", {})

        threading.Thread(target=is_, daemon=True, name="karne").start()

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
        """Elle güncelleme: ``git fetch`` + ileri sarma; yerel değişiklik varsa çekmez ve söyler."""
        r = self._guncelleme_turu("elle", hesapla=False)
        return {"tamam": r["durum"] == "guncel" or bool(r.get("fiyat_ayri")), "degisti": bool(r.get("yeni")), "mesaj": r["mesaj"],
                "fiyat_dosyasi_utc": motor.referanslar().get("generated_utc"), "durum": self.otomatik_durum()}

    def otomatik_durum(self) -> dict[str, Any]:
        bugun, yarin = self._gunler()
        return {**self._durum, "bugun": bugun, "yarin": yarin, "oto_arastirma": bool(otomatik.ayar("oto_arastirma")),
                "guncelleme_dk": int(otomatik.ayar("guncelleme_dk"))}

    def _guncelleme_turu(self, neden: str, *, hesapla: bool = True) -> dict[str, Any]:
        self._durum["calisiyor"] = True
        self._it("durum", self.otomatik_durum())
        git = self._git_al()
        r = git.guncelle()
        self._durum["calisiyor"] = False
        if r["durum"] == "mesgul":
            return r
        self._durum.update(durum=r["durum"], mesaj=r["mesaj"], neden=neden, veri_utc=git.son_veri_utc(),
                           fiyat_ayri=bool(r.get("fiyat_ayri")), fiyat_utc=motor.referanslar().get("generated_utc"))
        if r["durum"] == "guncel" or r.get("fiyat_ayri"):
            self._durum["kontrol_utc"] = self._simdi().isoformat(timespec="seconds")
            self._kod_bekliyor = self._kod_sha is not None and git.kod_degisti(self._kod_sha)
            if self._kod_bekliyor:
                self._durum["mesaj"] += " Yeni sürüm indi; bilgisayar boşta kalınca uygulama kendini yeniden açacak."
        if r.get("yeni"):
            if self._acilma_vakti(neden) and self._yeniden_acil():  # listeyi yeni kod hesaplar
                return r
            self._yeni_veri(hesapla=hesapla)
        self._it("durum", self.otomatik_durum())
        self._hazirla_uyandir.set()
        return r

    def _acilma_vakti(self, neden: str | None) -> bool:
        """Yeni kod bekliyorsa: açılışta hemen, sonrasında yalnız bilgisayar boştayken; analiz sürerken hiçbir zaman."""
        return (self._kod_bekliyor and self._kullanici_isi == 0
                and (neden == "acilis" or otomatik.bosta_sn() >= otomatik.BOSTA_SN))

    def _yeniden_acil(self) -> bool:
        if not otomatik.kod_calisir():
            self._kod_sha, self._kod_bekliyor = self._git_al().bas(), False  # sonraki kod değişikliğinde yeniden denenir
            self._durum["mesaj"] = "Yeni sürüm indi ama açılamıyor; uygulama eski sürümle çalışmayı sürdürüyor."
            self._it("durum", self.otomatik_durum())
            return False
        if self._kullanici_isi:  # denetim sürerken analiz başladı
            return False
        self._yeniden_ac = True
        self._pencere.destroy()
        return True

    def _gunler(self) -> list[str]:
        bugun = motor.tsi_gunu(self._simdi())
        return [bugun.isoformat(), (bugun + dt.timedelta(days=1)).isoformat()]

    def _yeni_veri(self, *, hesapla: bool = True) -> None:
        """Yeni commit geldi: bugün/yarın yeniden hesaplanıp ön yüze itilir (o sırada eski liste ekranda kalır).
        Elle güncellemede (``hesapla=False``) önbellek silinir, ön yüz listeyi kendisi yeniden ister."""
        self._takimlar = None
        self._karneyi_yenile()
        if not hesapla:
            for p in yollar.alt_klasor("liste").glob("*.json"):
                p.unlink(missing_ok=True)
            return
        for gun in self._gunler():
            try:
                with self._motor_kilidi:  # eski dosya "taze" sayılmasın: doğrudan yeniden hesapla
                    veri = motor.gun_listesi(dt.date.fromisoformat(gun), self._simdi(), espn=self._ag)
                yollar.json_yaz(self._liste_yolu(gun), veri)
                self._it("liste", {**veri, "yenileniyor": False})
            except Exception as exc:  # noqa: BLE001
                self._it("liste_hata", {"gun": gun, "hata": yollar.anlasilir_hata(exc, "Liste yenilenemedi")})

    def _liste_satirlari(self, gun: str) -> list[dict[str, Any]]:
        veri = yollar.json_oku(self._liste_yolu(gun), None)
        if not isinstance(veri, dict):
            veri = self._liste_hesapla(gun)
        return list(veri.get("maclar") or [])

    # ------------------------------------------------------------------------------------------ otomatik işler
    def _otomatik_baslat(self) -> None:
        threading.Thread(target=self._zamanlayici, daemon=True, name="zamanlayici").start()
        threading.Thread(target=self._hazirlayici, daemon=True, name="hazirlayici").start()

    def _durdur(self) -> None:
        self._dur.set()
        self._hazirla_uyandir.set()

    def _zamanlayici(self) -> None:
        son_kontrol: float | None = None
        son_tik = time.time()
        self._kod_sha = self._git_al().bas()
        while not self._dur.is_set():
            simdi = time.time()
            neden = otomatik.kontrol_zamani(son_kontrol, son_tik, simdi, 60 * int(otomatik.ayar("guncelleme_dk")))
            if neden:
                try:
                    self._guncelleme_turu(neden)
                    if self._yeniden_ac:
                        break
                    if neden == "acilis":
                        self._logolari_hazirla()
                except Exception as exc:  # noqa: BLE001 - güncelleme düşerse uygulama yerel veriyle sürer
                    yollar.gunluge_yaz("Otomatik güncelleme", exc)
                son_kontrol = time.time()
            elif self._acilma_vakti(None) and self._yeniden_acil():
                break
            son_tik = time.time()
            if self._dur.wait(30):
                break

    def _logolari_hazirla(self) -> dict[str, Any] | None:
        if not self._ag:
            return None
        ciftler = []
        for gun in self._gunler():
            for s in self._liste_satirlari(gun):
                ciftler += [(s.get("ev"), s.get("logo_ev")), (s.get("dep"), s.get("logo_dep"))]
        olcum = self._logo_deposu().onceden_indir(ciftler, es=6)
        self._durum["logo"] = olcum
        print(f"logolar: {olcum}", flush=True)
        return olcum

    def _hazirlayici(self) -> None:
        otomatik.dusuk_oncelik()
        if self._dur.wait(ACILIS_BEKLEME_SN):  # açılış ekranı ve ilk liste önce gelsin
            return
        while not self._dur.is_set():
            self._hazirla_uyandir.wait(60)
            self._hazirla_uyandir.clear()
            if self._dur.is_set():
                break
            try:
                self._hazirlik_turu()
            except Exception as exc:  # noqa: BLE001 - hazırlık düşerse kullanıcı analizleri etkilenmez
                yollar.gunluge_yaz("Önceden hazırlama", exc)

    def _kullaniciyi_bekle(self) -> None:
        while self._kullanici_isi > 0 and not self._dur.is_set():
            time.sleep(0.3)

    def _hazirlik_plani(self) -> list[dict[str, Any]]:
        """Önceden hazırlanacak (ya da yenilenecek) maçlar, öncelik sırasıyla."""
        now = self._simdi()
        satirlar = [s for gun in self._gunler() for s in self._liste_satirlari(gun)]
        sira = otomatik.oncelik_sirasi(satirlar, now, self._logo_deposu().markada_var)
        return [s for s in sira if not self._satir_hazir(s, now)
                and not otomatik.uzak_yeterli(otomatik.hazir_oku(s["anahtar"]), s, now)]

    def _hazirlik_turu(self, bekleme: float = HAZIRLIK_BEKLEME_SN) -> int:
        if not otomatik.ayar("oto_arastirma"):
            return 0
        t0 = time.perf_counter()
        yapilan = 0
        plan = self._hazirlik_plani()
        haber = self._haberleri_baslat(plan)
        for s in plan:
            if self._dur.is_set() or not otomatik.ayar("oto_arastirma"):
                break
            haber[s["anahtar"]].wait()
            self._kullaniciyi_bekle()
            if self._hazirla(s):
                yapilan += 1
            if self._dur.wait(bekleme):
                break
        if yapilan:
            print(f"hazırlık: {yapilan} maç, {time.perf_counter() - t0:.0f} sn", flush=True)
        return yapilan

    def _hazirla(self, s: dict[str, Any]) -> bool:
        if motor.kapsam_nedeni(s.get("ev"), s.get("dep"), s.get("lig")):
            return False  # kadın maçı otomatik araştırmaya girmez (liste zaten süzülü; ikinci denetim)
        self._durum["hazirlanan"] = f"{s.get('ev')} – {s.get('dep')}"
        self._it("durum", self.otomatik_durum())
        try:
            with self._motor_kilidi:
                now = self._simdi()
                if self._satir_hazir(s, now):  # kullanıcı bu arada açtıysa
                    return False
                ilk11 = otomatik.ilk11_var(s["ev"], s["dep"], s["baslama_utc"])
                sonuc = motor.fiyatli_analiz(dt.date.fromisoformat(s["gun"]), s["anahtar"], now, ag=self._ag)
            sonuc["kimlik"] = motor.analiz_kimligi(sonuc)
            otomatik.hazir_yaz(s, sonuc, now, ilk11)
            self._it("hazir", {"gun": s["gun"], "anahtar": s["anahtar"]})
            return True
        except (motor.KapsamDisi, LookupError):
            return False
        finally:
            self._durum["hazirlanan"] = None
            self._it("durum", self.otomatik_durum())

    def _haberleri_baslat(self, plan: list[dict[str, Any]]) -> dict[str, threading.Event]:
        """Plandaki bütün maçların haberleri arka planda, aynı anda birkaçı okunur; maç hazırlanmadan kendi haberi beklenir."""
        bitti = {s["anahtar"]: threading.Event() for s in plan}
        sira, kilit = iter(plan), threading.Lock()

        def calis() -> None:
            while True:
                with kilit:
                    s = next(sira, None)
                if s is None:
                    return
                try:
                    if not self._dur.is_set() and otomatik.ayar("oto_arastirma"):
                        self._yapay_zeka(s)
                finally:
                    bitti[s["anahtar"]].set()

        for _ in range(min(yapay_zeka.ES_ZAMANLI, len(plan))):
            threading.Thread(target=calis, daemon=True, name="haber").start()
        return bitti

    def _yapay_zeka(self, s: dict[str, Any]) -> None:
        """Haberleri modele okutur; motor kilidi dışında çalışır, düşerse maç yine hazırlanır."""
        if not self._ag or not otomatik.ayar("yapay_zeka"):
            return
        try:
            yapay_zeka.arastir(s, self._simdi())
        except Exception as exc:  # noqa: BLE001 - ağ, kota ya da bozuk yanıt
            yollar.gunluge_yaz("Yapay zekâ araştırması", exc)

    def _satir_hazir(self, s: dict[str, Any], now: dt.datetime) -> bool:
        kayit = otomatik.hazir_oku(s["anahtar"])
        if kayit is None:
            return False
        return otomatik.hazir_gecerli(kayit, s, now, otomatik.ilk11_var(s["ev"], s["dep"], s["baslama_utc"]))

    def _satir_bul(self, gun: str, anahtar: str) -> dict[str, Any] | None:
        veri = yollar.json_oku(self._liste_yolu(gun), None)
        if not isinstance(veri, dict):
            return None
        return next((s for s in veri.get("maclar") or [] if s.get("anahtar") == anahtar), None)

    def _hazir_sonuc(self, gun: str, anahtar: str) -> dict[str, Any] | None:
        s = self._satir_bul(gun, anahtar)
        if s is None or motor.kapsam_nedeni(s.get("ev"), s.get("dep"), s.get("lig")):
            return None
        if not self._satir_hazir(s, self._simdi()):
            return None
        kayit = otomatik.hazir_oku(anahtar)
        return dict(kayit["sonuc"]) if kayit else None

    def _hazira_kaydet(self, gun: str, anahtar: str, sonuc: dict[str, Any]) -> None:
        s = self._satir_bul(gun, anahtar)
        if s is not None:
            otomatik.hazir_yaz(s, sonuc, self._simdi(), otomatik.ilk11_var(s["ev"], s["dep"], s["baslama_utc"]))

    def hazir_anahtarlar(self, gun: str) -> list[str]:
        """Analizi önceden hazırlanmış (tıklanınca anında açılacak) maçlar."""
        now = self._simdi()
        return [s["anahtar"] for s in (yollar.json_oku(self._liste_yolu(gun), None) or {}).get("maclar") or []
                if self._satir_hazir(s, now)]

    # ------------------------------------------------------------------------------------------ ayarlar
    def ayarlar_al(self) -> dict[str, Any]:
        a = yollar.ayarlar()
        return {"guncelleme_dk": int(otomatik.ayar("guncelleme_dk")), "aralik_secenekleri": list(otomatik.ARALIKLAR),
                "oto_arastirma": bool(otomatik.ayar("oto_arastirma")), "windows_baslat": otomatik.baslangicta_acik(),
                "en_az_oran": float(otomatik.ayar("en_az_oran")), "oran_secenekleri": list(otomatik.ORAN_TABANLARI),
                "yapay_zeka": bool(otomatik.ayar("yapay_zeka")), "yapay_zeka_anahtar": bool(yapay_zeka.anahtar()),
                "marka_klasoru": a.get("marka_klasoru"),
                "marka_var": (yollar.Path(a.get("marka_klasoru") or "") / "logolar").is_dir(),
                "durum_klasoru": str(yollar.durum_klasoru())}

    def ayar_degistir(self, ad: str, deger: Any) -> dict[str, Any]:
        try:
            if ad == "guncelleme_dk":
                if int(deger) not in otomatik.ARALIKLAR:
                    raise ValueError(f"aralık {otomatik.ARALIKLAR} içinden olmalı")
                yollar.ayar_kaydet(guncelleme_dk=int(deger))
            elif ad == "oto_arastirma":
                yollar.ayar_kaydet(oto_arastirma=bool(deger))
                if deger:
                    self._hazirla_uyandir.set()
            elif ad == "en_az_oran":
                if float(deger) not in otomatik.ORAN_TABANLARI:
                    raise ValueError(f"oran {otomatik.ORAN_TABANLARI} içinden olmalı")
                yollar.ayar_kaydet(en_az_oran=float(deger))
            elif ad == "yapay_zeka":
                yollar.ayar_kaydet(yapay_zeka=bool(deger))
            elif ad == "windows_baslat":
                otomatik.baslangic_ayarla(bool(deger))
            elif ad == "marka_klasoru":
                self.marka_klasoru_ayarla(str(deger))
            else:
                raise ValueError(f"bilinmeyen ayar: {ad}")
        except (OSError, ValueError, TypeError) as exc:
            return {"tamam": False, "mesaj": str(exc), **self.ayarlar_al()}
        return {"tamam": True, "mesaj": "", **self.ayarlar_al()}

    def klasor_sec(self) -> str | None:
        if self._pencere is None:
            return None
        import webview

        secim = self._pencere.create_file_dialog(webview.FileDialog.FOLDER)
        return str(secim[0]) if secim else None

    def otomasyon_durumu(self) -> list[dict[str, Any]]:
        """GitHub Actions işlerinin son çalışması (herkese açık API, salt okuma, 5 dk önbellek). Ağ yoksa boş."""
        if not self._ag:
            return []
        if self._otomasyon and time.time() - self._otomasyon[0] < 300:
            return self._otomasyon[1]
        depo = self._git_al().depo_adi()
        ozet = otomatik.otomasyon_ozeti(otomatik.github_calismalari(depo)) if depo else []
        if ozet:
            self._otomasyon = (time.time(), ozet)
        return ozet
