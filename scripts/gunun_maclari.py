#!/usr/bin/env python3
"""Günün tüm maçları: motorların sayısal kısmı + yapay zekânın web araştırması, tek raporda.

    python scripts/gunun_maclari.py                   # bugün (TSİ): motorlar + araştırma şablonu
    python scripts/gunun_maclari.py --git-yok         # araştırma dolduktan sonra tekrar: rapor araştırmayla birleşir
    python scripts/gunun_maclari.py --tarih 2026-12-12 --bulten nesine.json

İş bölümü (AGENTS.md): sayısal kısmı bu script yapar; her maçın form, lig durumu, istatistik, sakat/cezalı, muhtemel
kadro, hakem, motivasyon gibi başlıklarını komutu çalıştıran yapay zekâ kendi web arama/okuma araçlarıyla araştırır ve
``tahminler/gunluk/<tarih>/arastirma.json`` dosyasını doldurur. Script ücretli servis ya da Firecrawl kullanmaz.

Adımlar sırayla çalışır; biri başarısız olursa diğerleri devam eder ve raporun başında "Eksik kalanlar" bölümü neyin
neden eksik kaldığını yazar. Rapor yine yazılır ama komut 1 koduyla çıkar (GitHub Actions'ta iş kırmızı görünür):

  1. guncelle       git pull (GitHub Actions'ın çektiği fiyat verisi); --oran-tazele ile yerelde hafif fiyat çekimi
  2. mac_listesi    data/global_odds/latest/references.json -> günün başlamamış maçları (kaynaklar birleştirilir)
  3. sakatlar       Premier Lig maçlarında FPL'nin sakat/cezalı listesi (ücretsiz, canlı); öbür ligler web araştırmasından
  4. kapanis        Kapanış Motoru: tam maç pazarları
  5. yari           Yarı Motoru: İY, 2Y, tüm İY/MS, yarı golleri, iki yarıda KG / 1.5 Üst, gol aralığı, skor
  6. deger          Nesine bülteni: keskin adil orana göre değerli seçimler ve maç başına tercih
     ilk_motor      açık Nesine maçlarının tümü için bağımsız arşiv tahmini ve aynı pazar kıyası
  7. oran_kaymasi   oran kayması sinyali (yalnız Bet365 fiyatı olan maçlar)
  8. korner_kart    piyasa bilgili korner/kart modeli (Model tahmini)
  9. arastirma      arastirma.json'daki web araştırmasını maçlara bağlar; boş başlıkları sayar
 10. eleme          fiyatı eski maçın tercihini ve araştırmanın ters düştüğü seçimleri çıkarır
 11. tam_dosya      --tam-dosya N ve API_FOOTBALL_KEY varsa ilk N maç için tam maç dosyası (scripts/tam_analiz.py)
 12. rapor          rapor.md + rapor.json; arastirma.json yoksa ya da yeni maç varsa şablonu yazar/tamamlar

Skor tahmini (5. adımda): Yarı Motoru'nun skor tablosundan (Kapanış Motoru tablosu + skor hücresi düzeltmesi) en olası
5 maç sonu, 3 ilk yarı ve 3 ikinci yarı skoru. 2.5 fiyatı olmayan maçta gol sayısı MS fiyatındaki beraberlik oranından
türetilir (kapanis_motoru.implied_over25); skorlar yazılır ama "düşük güven" diye işaretlenir.

Tercih eleme (araştırmadan sonra): fiyatı TAZE_FIYAT_SA'dan eski maçta tercih verilmez (değer listesine de girmez);
araştırma kaydının ``celisen_secimler`` alanında yazılı seçim ("hepsi" ise maçın tüm seçimleri) tercih ve değer
listesinden çıkarılır. Neden: 11 Aralık'ta sabahki eski fiyatla ve araştırmanın ters düştüğü bir seçim listede kaldı.

Fiyat tazeliği: fiyatlar GitHub Actions'ta oran-tazele işiyle (yarım saatte bir) yenilenir. Fiyatı TAZE_FIYAT_SA'dan eski
maçlar raporda işaretlenir; yenilemek için ``gh workflow run oran-tazele.yml`` çalıştırılıp birkaç dakika sonra komut
tekrarlanır.

Rapordaki hiçbir olasılık garanti değildir; bahis tavsiyesi değildir. Nesine kıyası yalnız gerçek bülten oranıyla yapılır.
"""

from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import math
import os
import re
import subprocess
import sys
import time
import traceback
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.fixture_scope import excluded
from quantfoot.data.fixture_identity import MAX_GAP_MINUTES, fixture_similarity, nesine_x12, same_fixture_names
from quantfoot.markets.selection_policy import MAX_SHARP_AGE_H

TSI = dt.timezone(dt.timedelta(hours=3))
REFS = ROOT / "data" / "global_odds" / "latest" / "references.json"
OUT_ROOT = ROOT / "tahminler" / "gunluk"
SAME_MATCH_SIM = 0.80
SAME_MATCH_GAP_H = MAX_GAP_MINUTES / 60
STALE_PRICE_H = 6.0  # fiyat dosyasının tamamı bundan eskiyse Actions bozuk olabilir
TAZE_FIYAT_SA = MAX_SHARP_AGE_H  # maçın fiyatı bundan eskiyse raporda "eski fiyat" uyarısı
SKOR_MS_N, SKOR_YARI_N = 5, 3
FD_CODE = re.compile(r"^(?:[A-Z]{1,3}\d{0,2}|[A-Z]{3})$")  # football-data lig kodu: E0, SP1, T1, ARG ...

KAPANIS_SHOW = ("MS 1", "MS X", "MS 2", "2.5 Üst", "2.5 Alt", "3.5 Üst", "KG Var", "KG Yok", "Ev 1.5 Üst",
                "Dep 1.5 Üst")
YARI_SHOW = ("İY 1", "İY X", "İY 2", "2Y 1", "2Y X", "2Y 2", "İY 0.5 Üst", "İY 1.5 Üst", "2Y 1.5 Üst",
             "İki Yarıda 1.5 Üst", "İY KG Var", "2Y KG Var", "İki Yarıda KG Var")
# Maç sonu gol pazarları Yarı Motoru'nun skor tablosundan (yarı pazarlarıyla aynı dağılım).
GOL_SHOW = ("1.5 Üst", "2.5 Üst", "3.5 Üst", "4.5 Üst", "5.5 Üst", "0-1 Gol", "2-3 Gol", "4-5 Gol", "6+ Gol")
KOMBINE_SHOW = ("ÇŞ 12 + 1.5 Üst", "ÇŞ 12 + 2.5 Üst", "ÇŞ 12 + KG Yok", "ÇŞ 1X + 1.5 Üst", "ÇŞ X2 + 1.5 Üst",
                "MS 1 + 1.5 Üst", "MS 2 + 1.5 Üst", "MS 1 + 2.5 Üst", "MS 2 + 2.5 Üst", "MS 1 + KG Var", "MS 2 + KG Var",
                "MS X + KG Var", "2.5 Üst + KG Var", "2.5 Alt + KG Yok", "3.5 Üst + KG Var")
KORNER_SHOW = ("Korner 8.5 Üst", "Korner 9.5 Üst", "Korner 10.5 Üst", "Kart 3.5 Üst", "Kart 4.5 Üst")
# Yapay zekânın her maç için web'de araştırdığı başlıklar (AGENTS.md). Sıra rapordaki sıradır.
ARASTIRMA_BASLIKLARI: dict[str, tuple[str, str]] = {
    "form": ("Güncel form", "son 5-6 maç (tüm turnuvalar): sonuç, skor, seri; attığı/yediği gol"),
    "ic_dis": ("İç saha / deplasman", "ev sahibinin bu sezon evinde, konuğun deplasmanda performansı"),
    "lig_durumu": ("Ligdeki durum", "sıra, puan, averaj, oynanan maç; hedef (şampiyonluk, Avrupa, küme hattı)"),
    "lig_istatistik": ("Lig istatistikleri", "maç başı atılan/yenen gol, 2.5 üst ve KG oranı, gol yemeden biten "
                       "maç, korner ve kart ortalaması"),
    "oyuncu_istatistik": ("Oyuncu istatistikleri", "gol/asist liderleri, kilit oyuncuların formu, kaleci"),
    "sakat_cezali": ("Sakat / cezalı", "sakat, cezalı, şüpheli ve dönen oyuncular; ilk 11 oyuncusu mu"),
    "muhtemel_11": ("Muhtemel kadrolar", "muhtemel ilk 11 ve diziliş, rotasyon ihtimali"),
    "aralarindaki": ("Aralarındaki maçlar", "son karşılaşmalar (tarih, skor), bu sezonki maç"),
    "gol_beklentisi": ("Gol beklentisi (xG)", "xG/xGA (son maçlar ya da sezon), şut ve pozisyon üretimi"),
    "hakem": ("Hakem", "maçın hakemi; maç başı kart ve penaltı ortalaması"),
    "motivasyon": ("Motivasyon", "maçın önemi: derbi, küme/şampiyonluk yarışı, kupa veya Avrupa önceliği"),
    "fikstur": ("Fikstür yoğunluğu", "son maçtan bu yana gün, araya giren maç, uzun yolculuk"),
    "teknik_direktor": ("Teknik direktör", "hoca değişikliği, taktik yaklaşım, basın toplantısı notları"),
    "hava_saha": ("Hava / saha", "hava durumu, zemin, seyirci yasağı gibi durumlar"),
    "haberler": ("Güncel haberler", "yerel haberler, kulüp/lig açıklamaları, transfer ve özel durumlar"),
    "takim_gucu": ("Takım gücü", "genel güç, sezon ve lig seviyesi; güncel formdan ayrı değerlendir"),
    "devre_performansi": ("İlk ve ikinci yarı performansı", "her devrede skor dağılımı, üretim ve yenen goller"),
    "taktik_eslesme": ("Oyun tarzı ve taktik eşleşme", "pres, geçiş, topa sahip olma ve duran toplar; kaynakla"),
    "korner_kart_faul": ("Korner, kart, faul", "takım ve lig ortalamaları, hakem etkisi; kart adedi/puan ayrımı"),
    "oran_hareketi": ("Oranlar ve değişimi", "açılış ve güncel bülteni aynı pazar/çizgide, kaynak ve saatle kıyasla"),
}
ARASTIRMA_PAZAR_AILELERI = (
    "Maç sonucu", "Çifte şans", "Beraberlikte iade", "Alt/Üst", "Toplam gol aralığı",
    "Tek/Çift", "Karşılıklı gol", "Avrupa handikabı", "Asya handikabı ve Asya Alt/Üst", "Doğru skor",
    "İlk yarı", "İkinci yarı", "İY/MS", "Takım golleri", "Gol zamanı", "Golcü", "Oyuncu özel",
    "Korner", "Kart", "Kombine",
)
BULUNAMADI = "bulunamadı"

NESINE_TO_MOTOR = {"MS 1": "MS 1", "MS X": "MS X", "MS 2": "MS 2", "2,5 Üst": "2.5 Üst", "2,5 Alt": "2.5 Alt"}


class Skip(Exception):
    """Adım bilerek atlandı (girdi yok, seçenek kapalı)."""


@dataclass
class Stage:
    name: str
    status: str  # tamam | atlandı | hata
    note: str = ""
    seconds: float = 0.0


@dataclass
class Match:
    home: str
    away: str
    kickoff_utc: str
    league: str | None
    source: str
    x12: list[float]
    ou25: list[float] | None
    books_x12: dict[str, list[float]] = field(default_factory=dict)
    fetched_utc: str | None = None
    sources: list[str] = field(default_factory=list)
    ou25_source: str | None = None
    kapanis: dict[str, float] = field(default_factory=dict)
    kapanis_yerel_pazarlar: list[str] = field(default_factory=list)
    yari: dict[str, float] = field(default_factory=dict)
    korner_kart: dict[str, float] = field(default_factory=dict)
    korner_kart_hakem: dict[str, Any] = field(default_factory=dict)
    pazar_kitabi: dict[str, Any] = field(default_factory=dict)
    oran_kaymasi: dict[str, Any] = field(default_factory=dict)
    eksikler: dict[str, Any] = field(default_factory=dict)
    nesine: dict[str, float] = field(default_factory=dict)
    nesine_yari: dict[str, float] = field(default_factory=dict)
    nesine_ek: dict[str, float] = field(default_factory=dict)
    model_adaylari: list[dict[str, Any]] = field(default_factory=list)
    tercih: dict[str, Any] = field(default_factory=dict)
    skorlar: dict[str, Any] = field(default_factory=dict)
    arastirma: dict[str, Any] = field(default_factory=dict)
    nesine_ad: list[str] = field(default_factory=list)  # bültendeki ev, dep adı (değer listesiyle eşleşme için)
    nesine_lig: str | None = None
    elenen: list[dict[str, str]] = field(default_factory=list)  # tercihten çıkarılan seçimler ve nedeni
    notlar: list[str] = field(default_factory=list)
    ou25_fetched_utc: str | None = None
    x12_quotes: list[dict[str, Any]] = field(default_factory=list)
    guven: dict[str, Any] = field(default_factory=dict)  # güven kademesi (değer onayı değildir)
    beraberlik: dict[str, Any] = field(default_factory=dict)  # beraberlik kademesi (sıralama etiketi)
    sezon_sonu: dict[str, Any] = field(default_factory=dict)  # ligin son üç haftası: tek gol pazarı kaydırması

    @property
    def ko(self) -> dt.datetime:
        return _utc(self.kickoff_utc)

    @property
    def title(self) -> str:
        return f"{self.ko.astimezone(TSI):%H:%M} {self.home} - {self.away}"

    def price_age_h(self, now: dt.datetime) -> float | None:
        """Keskin fiyatın yaşı (saat); zaman damgası yoksa None."""
        if not self.fetched_utc:
            return None
        try:
            return (now - _utc(self.fetched_utc)).total_seconds() / 3600
        except (TypeError, ValueError):
            return None

    def gol_yasi_h(self, now: dt.datetime) -> float | None:
        """2.5 Alt/Üst fiyatının yaşı (saat); fiyat ya da zaman damgası yoksa None."""
        return _age_h({"fetched_utc": self.ou25_fetched_utc}, now) if self.ou25 else None

    def gol_taze(self, now: dt.datetime) -> bool:
        """2.5 fiyatı seçimde kullanılabilecek kadar yeni mi (eskisi yalnız gösterilir)."""
        age = self.gol_yasi_h(now)
        return age is not None and 0 <= age <= TAZE_FIYAT_SA

    @property
    def key(self) -> str:
        """arastirma.json'daki kimlik: başlama saati (TSİ) ve iki takım."""
        return f"{self.ko.astimezone(TSI):%H%M}-{_slug(self.home)}-{_slug(self.away)}"


@dataclass
class Ctx:
    args: argparse.Namespace
    now: dt.datetime
    day: dt.date
    refs_meta: dict[str, Any] = field(default_factory=dict)
    matches: list[Match] = field(default_factory=list)
    skipped_started: int = 0
    value_rows: list[dict] = field(default_factory=list)
    extra: dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------------------------------- yardımcılar
def _utc(text: Any) -> dt.datetime:
    d = dt.datetime.fromisoformat(str(text).replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


def _valid(odds: Any, n: int) -> bool:
    try:
        return len(odds) == n and all(math.isfinite(float(o)) and float(o) > 1.0 for o in odds)
    except (TypeError, ValueError):
        return False


def _sharp_x12(ref: dict) -> bool:
    """Geçerli ve marjı makul (bozuk değil) keskin 1X2 fiyatı var mı (``nesine_deger.makul_marj``)."""
    from quantfoot.markets.nesine_deger import makul_marj

    return (not excluded(ref) and _trusted_source(ref.get("source"))
            and _valid(ref.get("x12"), 3) and makul_marj(ref["x12"]))


def _ou25(ref: dict) -> list[float] | None:
    from quantfoot.markets.nesine_deger import makul_marj

    ou = ref.get("ou")
    if isinstance(ou, list) and len(ou) == 2 and ou[0] == 2.5 and _valid(ou[1], 2) and makul_marj(ou[1]):
        return [float(x) for x in ou[1]]
    return None


def _rank(ref: dict) -> tuple:
    from quantfoot.markets.nesine_deger import source_rank

    return (source_rank(ref.get("source")), _ou25(ref) is None, -int(ref.get("n_books") or 0))


def _age_h(ref: dict, now: dt.datetime) -> float | None:
    try:
        return (now - _utc(ref.get("fetched_utc"))).total_seconds() / 3600
    except (TypeError, ValueError):
        return None


def goal_ref(group: list[dict], now: dt.datetime) -> dict:
    valid = [r for r in group if _ou25(r) and (age := _age_h(r, now)) is not None and 0 <= age <= TAZE_FIYAT_SA]
    return max(valid, key=lambda r: _utc(r["fetched_utc"]), default={})


def goal_ref_eski(group: list[dict], now: dt.datetime) -> dict:
    """Taze 2.5 fiyatı yoksa en yeni eski 2.5 fiyatı: yalnız gösterim için ("eski" işaretiyle), seçimde kullanılmaz."""
    valid = [r for r in group if _ou25(r) and (age := _age_h(r, now)) is not None and age >= 0]
    return max(valid, key=lambda r: _utc(r["fetched_utc"]), default={})


def head_of(group: list[dict], now: dt.datetime) -> dict:
    """Grubun kullanılacak fiyatı: taze (``TAZE_FIYAT_SA`` içinde) satırlar önce, sonra kaynak sırası (``_rank``),
    eşitlikte en yeni. Hiç taze satır yoksa en yeni satır. Önceden yalnız kaynak sırasına bakılıyordu: sabahki Pinnacle
    ya da cuma günkü football-data fiyatı, aynı maçın yarım saatlik borsa fiyatının önüne geçiyor, maç "eski fiyat"
    diye Pas'a düşüyor ya da motor eski fiyatla hesaplanıyordu."""
    def key(r: dict) -> tuple:
        age = _age_h(r, now)
        stale = age is None or age > TAZE_FIYAT_SA
        return (stale, *(_rank(r) if not stale else ()), age if age is not None else float("inf"))
    return min(group, key=key)


def _fd_league(value: Any) -> str | None:
    v = str(value or "")
    return v if FD_CODE.match(v) else None


_TR = str.maketrans("çğıöşüâîûÇĞİÖŞÜ", "cgiosuaiucgiosu")


def _slug(name: str) -> str:
    import unicodedata

    text = unicodedata.normalize("NFKD", name.translate(_TR)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _pct(p: float | None) -> str:
    return "-" if p is None else f"%{100 * p:.0f}"


def _run(cmd: list[str], timeout: int = 900) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=timeout)


def _load_script(name: str):
    spec = importlib.util.spec_from_file_location(f"_script_{name}", ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


def _need_matches(ctx: Ctx) -> None:
    if not ctx.matches:
        raise Skip("maç listesi boş")


# ---------------------------------------------------------------------------------------------------- adımlar
def st_guncelle(ctx: Ctx) -> str:
    notes = []
    if ctx.args.git_yok:
        notes.append("git pull atlandı (--git-yok)")
    else:
        r = _run(["git", "pull", "-q", "--ff-only"], timeout=180)
        if r.returncode == 0:
            notes.append("git pull tamam")
        else:
            neden = (r.stderr or r.stdout).strip()[:300]
            if Path(ctx.args.referans).resolve() != REFS.resolve():
                raise RuntimeError(f"git pull başarısız: {neden}")
            # Gönderilmemiş commit ya da yerel değişiklik varken ileri sarma olmaz: dala dokunmadan yalnız güncel
            # fiyat dosyası okunur (kod ve arşiv yereldeki hâliyle kalır).
            from quantfoot.data import uzak_veri

            hedef = OUT_ROOT.parent / "uzak_veri"
            try:
                yazilan = uzak_veri.al(ROOT, hedef)
            except OSError as exc:
                raise RuntimeError(f"git pull başarısız: {neden}; güncel fiyat da okunamadı: {exc}") from exc
            if not yazilan:
                raise RuntimeError(f"git pull başarısız: {neden}")
            ctx.args.referans = str(hedef / uzak_veri.FIYAT)
            notes.append(f"yerel dal ilerletilemedi ({neden.splitlines()[-1][:120]}); güncel fiyat dosyası ayrıca okundu")
    if ctx.args.oran_tazele:
        r = _run([sys.executable, "scripts/fetch_global_odds.py", "--light", str(ctx.args.oran_tazele)])
        if r.returncode != 0:
            raise RuntimeError("yerel fiyat çekimi başarısız (Türkiye'den kaynaklar kapalı olabilir; "
                               f"Actions verisi kullanılıyor): {(r.stderr or r.stdout).strip()[-300:]}")
        notes.append(f"yerel hafif fiyat çekimi tamam ({ctx.args.oran_tazele} sa)")
    return "; ".join(notes)


def same_match(a: dict, b: dict) -> bool:
    gap = abs(_utc(a["kickoff_utc"]) - _utc(b["kickoff_utc"]))
    if not gap and same_fixture_names(str(a["home"]), str(a["away"]), str(b["home"]), str(b["away"]),
                                      a.get("x12"), b.get("x12")):
        return True
    return gap <= dt.timedelta(minutes=MAX_GAP_MINUTES) and all(
        fixture_similarity(str(a[side]), str(b[side])) >= SAME_MATCH_SIM for side in ("home", "away")
    )


def group_references(refs: list[dict]) -> list[list[dict]]:
    """Aynı maçın farklı kaynaklardaki fiyatlarını bir araya toplar (ad benzerliği + başlama saati)."""
    groups: list[list[dict]] = []
    for ref in sorted((r for r in refs if not excluded(r)), key=_rank):
        for g in groups:
            if all(same_match(other, ref) for other in g):
                g.append(ref)
                break
        else:
            groups.append([ref])
    return groups


def st_mac_listesi(ctx: Ctx) -> str:
    from quantfoot.data.sharp_sources import checked_reference

    data = json.loads(Path(ctx.args.referans).read_text(encoding="utf-8"))
    ctx.refs_meta = {"generated_utc": data.get("generated_utc"), "full_utc": data.get("full_utc")}
    day_refs = []
    for raw in data.get("references") or []:
        ref = checked_reference(raw, ctx.now)
        if ref is None:
            continue
        try:
            ko = _utc(ref["kickoff_utc"])
        except (KeyError, ValueError, TypeError):
            continue
        if ko.astimezone(TSI).date() != ctx.day or not _sharp_x12(ref) or (_age_h(ref, ctx.now) or 0) < 0:
            continue
        if ko <= ctx.now:
            ctx.skipped_started += 1
            continue
        day_refs.append(ref)
    for g in group_references(day_refs):
        head = head_of(g, ctx.now)
        gref = goal_ref(g, ctx.now) or goal_ref_eski(g, ctx.now)
        ou = _ou25(gref)
        league = next((_fd_league(r.get("league")) for r in g if _fd_league(r.get("league"))), None)
        books = next((r.get("books_x12") for r in g if r.get("books_x12")), {}) or {}
        x12_quotes = [
            {"source": str(r.get("source") or ""), "x12": [float(x) for x in r["x12"]],
             "fetched_utc": r.get("fetched_utc"), "spread": r.get("x12_spread")}
            for r in g if _valid(r.get("x12"), 3)
        ]
        ctx.matches.append(Match(
            home=str(head["home"]), away=str(head["away"]), kickoff_utc=str(head["kickoff_utc"]), league=league,
            source=str(head.get("source") or "?"), x12=[float(x) for x in head["x12"]], ou25=ou, books_x12=books,
            fetched_utc=head.get("fetched_utc"), sources=sorted({str(r.get("source")) for r in g}),
            ou25_fetched_utc=gref.get("fetched_utc") if ou else None,
            ou25_source=str(gref.get("source") or "?") if ou else None,
            x12_quotes=x12_quotes))
    ctx.matches.sort(key=lambda m: (m.ko, m.home))
    if ctx.args.en_fazla:
        ctx.matches = ctx.matches[: ctx.args.en_fazla]
    age = ""
    if ctx.refs_meta.get("generated_utc"):
        hours = (ctx.now - _utc(ctx.refs_meta["generated_utc"])).total_seconds() / 3600
        age = f"; fiyat dosyası {hours:.1f} sa önce üretildi" + (" (ESKİ, Actions'ı kontrol et)"
                                                                  if hours > STALE_PRICE_H else "")
    if not ctx.matches:
        raise RuntimeError(f"{ctx.day} için başlamamış ve keskin fiyatı olan maç yok "
                           f"(başlamış {ctx.skipped_started}){age}")
    stale = stale_matches(ctx)
    old = f"; fiyatı {TAZE_FIYAT_SA:g} saatten eski {len(stale)} maç" if stale else ""
    return (f"{len(ctx.matches)} maç ({len(day_refs)} fiyat satırı birleştirildi), "
            f"başlamış {ctx.skipped_started}{age}{old}")


def stale_matches(ctx: Ctx) -> list[Match]:
    """Fiyatı TAZE_FIYAT_SA'dan eski (ya da zaman damgasız) maçlar."""
    out = []
    for m in ctx.matches:
        age = m.price_age_h(ctx.now)
        if age is None or not 0 <= age <= TAZE_FIYAT_SA:
            out.append(m)
    return out


def _absence_line(x: dict) -> str:
    imp = x.get("importance") or "UNKNOWN"
    tag = "" if imp == "UNKNOWN" else f" [{imp}]"
    why = f" ({x['reason']})" if x.get("reason") else ""
    return f"{x.get('name')}{tag}{why}"


def best_team(name: str, names: dict[str, Any], min_sim: float = SAME_MATCH_SIM) -> str | None:
    """En benzer kulüp adı. ``fixture_similarity`` kullanılır: sağlayıcı eşadlarını birleştirir;
    tek ortak genel kelimeyi ve kadın/altyapı/kıtasal adaş çarpışmalarını reddeder."""
    if name in names:
        return name
    best, score = None, 0.0
    for n in names:
        s = fixture_similarity(name, n)
        if s > score:
            best, score = n, s
    return best if score >= min_sim else None


def st_sakatlar(ctx: Ctx) -> str:
    """Premier Lig takımlarının sakat/cezalıları resmî FPL verisinden (ücretsiz, anahtarsız). Öbür liglerin
    sakat/cezalı bilgisi günlük web araştırmasından gelir (arastirma.json)."""
    _need_matches(ctx)
    from quantfoot.data import free_absences as fa

    try:
        fpl = fa.fetch_fpl()
    except Exception as exc:  # noqa: BLE001 - ağ yoksa rapor web araştırmasıyla devam eder
        return f"FPL okunamadı ({type(exc).__name__})"
    found = 0
    for m in ctx.matches:
        if not fpl:
            continue
        # FPL yalnızca İngiltere kulüplerini kapsar; lig kodu yoksa yanlış adaş sızıntısını önlemek için her iki
        # takımın da FPL kulübü olması gerekir (ör. Arjantin Arsenal de Sarandi İngiltere Arsenal'e bağlanmaz).
        if m.league and m.league not in ("E0", "E1", "E2", "E3"):
            continue
        keys = {side: best_team(team, fpl) for side, team in (("ev", m.home), ("dep", m.away))}
        if not m.league and not (keys["ev"] and keys["dep"]):
            continue
        for side, key in keys.items():
            if not key:
                continue
            rec = fa.merge_records(fpl[key]) or fpl[key]
            items = [{**x, "durum": "sakat"} for x in rec.get("injuries") or []]
            items += [{**x, "durum": "cezalı"} for x in rec.get("suspensions") or []]
            m.eksikler[side] = {"kaynak": "FPL", "liste": [f"{_absence_line(x)} – {x['durum']}" for x in items],
                                "kritik": bool(rec.get("gk1_out") or rec.get("top_scorer_out"))}
            ctx.extra.setdefault("fpl_raw", {}).setdefault(m.key, {})["home" if side == "ev" else "away"] = rec
            found += 1
    return f"FPL: {len(fpl)} kulüp, günün maçlarında {found} takım"


# 2.5 fiyatı olmayan maçta Kapanış/Yarı Motoru'nun gol pazarları yalnız MS fiyatından ve sabit bir gol ortalamasından
# türer; ölçümde bu maçlarda gol pazarları zayıf (SISTEM_HARITASI: 2.5 fiyatı yoksa Kapanış kullanılmaz). Bu yüzden
# o maçlarda yalnız fiyata doğrudan oturan sonuç pazarları tutulur; gol pazarı ne gösterilir ne seçilir.
_RESULT_PREFIXES = ("MS ", "İY ", "2Y ", "İY/MS ")
_GOAL_WORDS = ("Üst", "Alt", "KG", "Skor")


def _result_only(probs: dict[str, float], ou25: list[float] | None) -> dict[str, float]:
    if ou25:
        return probs
    return {k: v for k, v in probs.items()
            if k.startswith(_RESULT_PREFIXES) and not any(w in k for w in _GOAL_WORDS)}


def st_kapanis(ctx: Ctx) -> str:
    _need_matches(ctx)
    from quantfoot.models.kapanis_motoru import predict_from_odds

    n, no_ou = 0, 0
    for m in ctx.matches:
        try:
            m.kapanis = _result_only(predict_from_odds(m.x12, m.ou25), m.ou25)
            m.kapanis_yerel_pazarlar = sorted(m.kapanis)
            n += 1
            no_ou += m.ou25 is None
        except ValueError as exc:
            m.notlar.append(f"Kapanış Motoru: {exc}")
    return f"{n} maç (2.5 fiyatı olmayan {no_ou}: yalnız MS; gol pazarları gösterilmez)"


def _half_joint_to_h1_h2(j):
    """Yarı Motoru [fh, fa, h1, a1] tensörünü MarketBook/GoalGrid [h1, a1, h2, a2] eksenine çevirir."""
    import numpy as np

    fh, fa, h1, a1 = np.nonzero(j)
    valid = (fh >= h1) & (fa >= a1)
    fh, fa, h1, a1 = (x[valid] for x in (fh, fa, h1, a1))
    out = np.zeros_like(j)
    out[h1, a1, fh - h1, fa - a1] = j[fh, fa, h1, a1]
    return out


def priced_goal_extensions(x12, ou25, division, params, joint_fh, joint_ms=None):
    """Tek ortak dağılımdan (skor çarpanlı tablo × İY|MS) pazarlar:
    (maç sonu pazarları, yarı pazarları, İY|MS tensörü [h1, a1, h2, a2], pazar kitabı, maç sonu skor tablosu).

    Maç sonu tek ve kombine pazarlar (alt/üst, gol aralığı, MS/ÇŞ + alt/üst, + KG, alt/üst + KG, kesin skor) yarı
    pazarlarıyla aynı tablodan gelir; böylece birbiriyle çelişmez. pazar_karnesi bu tabloyu ölçer: skor çarpanları
    çarpansız Kapanış tablosuna göre MS skoru, 5.5 Üst, 6+ gol, MS + KG ve kombine pazarların çoğunda daha iyi;
    1X2, 2.5 Üst ve KG iki tabloda aynıdır (çarpanlardan sonra bu üçüne geri oturtulur).
    x12 / ou25 / params imza uyumu için kalır.

    ``joint_ms``: maç sonu pazarlarının ayrı skor çarpanlı ortak dağılımı (Yarı Motoru ``full_time`` tablosu).
    Verilirse maç sonu pazarları ve skor tablosu ondan, yarı pazarları ``joint_fh``'den gelir; arşivde maç sonu
    pazarları kendi çarpanıyla, yarılar kendi çarpanıyla en iyi sonucu veriyor.
    """
    from quantfoot.markets.market_book import build_market_book_from_joint, flatten_nesine_goals

    is_half = ("İY", "2Y", "İki Yarıda", "En Çok Gol")
    half_joint = _half_joint_to_h1_h2(joint_fh)
    book = build_market_book_from_joint(half_joint, division=division)
    flat = flatten_nesine_goals(book)
    half = {k: v for k, v in flat.items() if k.startswith(is_half)}
    full_flat = flat if joint_ms is None else flatten_nesine_goals(
        build_market_book_from_joint(_half_joint_to_h1_h2(joint_ms), division=division))
    full = {k: v for k, v in full_flat.items() if not k.startswith(is_half)}
    return full, half, half_joint, book, (joint_fh if joint_ms is None else joint_ms).sum(axis=(2, 3))


def st_yari(ctx: Ctx) -> str:
    _need_matches(ctx)
    from quantfoot.markets.market_book import summarize_market_book
    from quantfoot.models import yari_motoru as ym

    params = ym.load_params()
    joint_map = ctx.extra.setdefault("joint_by_key", {})
    n = low = 0
    for m in ctx.matches:
        try:
            grid = ym.score_grid(m.x12, m.ou25, params)
            grid_ms = ym.score_grid(m.x12, m.ou25, params, full_time=True)
            joint_fh = ym.joint(grid, params.table(m.league))
            half = ym.half_markets(joint_fh)
        except ValueError as exc:
            m.notlar.append(f"Yarı Motoru: {exc}")
            continue
        m.yari = _result_only(half, m.ou25)
        m.skorlar = score_predictions(grid_ms, half, has_goal_price=m.ou25 is not None)
        if m.ou25 is not None:
            extra_full, extra_half, j_h1, book, yari_grid = priced_goal_extensions(
                m.x12, m.ou25, m.league, params, joint_fh, joint_ms=ym.joint(grid_ms, params.table(m.league)),
            )
            joint_map[m.key] = j_h1
            for k, v in extra_half.items():
                m.yari.setdefault(k, v)
            # Kapanış'ın maç sonu pazarları da aynı tablodan: tek ve kombine pazarlar birbiriyle çelişmez.
            m.kapanis.update(extra_full)
            m.yari.update({k: extra_full[k] for k in GOL_SHOW if k in extra_full})
            m.skorlar = score_predictions(yari_grid, half, has_goal_price=True)
            m.pazar_kitabi = summarize_market_book(book)
        n += 1
        low += m.ou25 is None
    note = f"{n} maç; skor tahmini {n} maç"
    return note + (f" (2.5 fiyatı olmayan {low} maçta düşük güven)" if low else "")


SEZON_SONU_YOLU = ROOT / "data" / "calibration" / "sezon_sonu.json"
_SEZON_ONBELLEK: dict[str, Any] = {}


def sezon_sonu_kaydirmasi(league: str | None, gun: str, home: str, away: str) -> tuple[int, dict] | None:
    """Maç ligin son üç haftasındaysa (kalan maç, tek gol pazarı kaydırmaları), değilse None.

    Arşiv ve kaydırma dosyası bir kez okunur; dosya yoksa ya da lig bilinmiyorsa None (motor değişmez)."""
    import numpy as np
    import pandas as pd

    from quantfoot.features import sezon_sonu as ss

    if not league or not SEZON_SONU_YOLU.exists():
        return None
    if "arsiv" not in _SEZON_ONBELLEK:
        a = pd.read_csv(ROOT / "data" / "matches.csv", usecols=["Division", "MatchDate", "HomeTeam", "AwayTeam",
                                                                "FTHome"], low_memory=False)
        _SEZON_ONBELLEK["arsiv"] = a[a.FTHome.notna()]
        _SEZON_ONBELLEK["kaydirma"] = json.loads(SEZON_SONU_YOLU.read_text(encoding="utf-8"))["kaydirma"]
    from quantfoot.data.engine_archive import identify

    a = _SEZON_ONBELLEK["arsiv"]
    a = a[(a.Division.astype(str) == str(league)) & (a.MatchDate.astype(str) >= str(int(gun[:4]) - 1))]
    pool = set(a.HomeTeam.astype(str)) | set(a.AwayTeam.astype(str))
    h, d = identify(home, pool, str(league)), identify(away, pool, str(league))
    if not h or not d or h == d:  # arşivde eşlenemeyen takım: kalan maç bilinmez, motor değişmez
        return None
    kalan = ss.fikstur_kalan(a, str(league), gun, h, d)
    if not ss.sezon_sonu_mu(np.array([kalan]))[0]:
        return None
    return int(kalan), _SEZON_ONBELLEK["kaydirma"]


def st_sezon_sonu(ctx: Ctx) -> str:
    """Ligin son üç haftası: piyasa golü az fiyatlıyor (quantfoot.features.sezon_sonu). Bu maçlarda yalnız tek gol
    pazarları (KG Var/Yok, 1.5/2.5/3.5 Alt/Üst) arşivden öğrenilen miktarla kaydırılır; skor tablosu ve kombine
    pazarlar değişmez. Kaydırma dosyası yoksa adım atlanır: pazar karnesinde dört pazar da iyileşti ama toplam
    kazanç henüz anlamlı değil, bu yüzden dosya depoda yok (reports/research/sezon_sonu.md)."""
    _need_matches(ctx)
    from quantfoot.features import sezon_sonu as ss

    if not SEZON_SONU_YOLU.exists():
        raise Skip("data/calibration/sezon_sonu.json yok (scripts/pazar_karnesi.py --sezon-sonu-kaydet üretir)")
    n = 0
    for m in ctx.matches:
        if not (m.league and m.kapanis and any(k in m.kapanis for k in ss.PAZARLAR)):
            continue
        r = sezon_sonu_kaydirmasi(m.league, ctx.day.isoformat(), m.home, m.away)
        if r is None:
            continue
        kalan, kaydirma = r
        once = {k: m.kapanis[k] for k in ss.PAZARLAR if k in m.kapanis}
        m.kapanis = ss.kaydir_pazarlar(m.kapanis, kaydirma)
        if m.yari:
            m.yari = ss.kaydir_pazarlar(m.yari, kaydirma)
        m.sezon_sonu = {"kalan": kalan, "once": {k: round(v, 4) for k, v in once.items()},
                        "sonra": {k: round(m.kapanis[k], 4) for k in once}}
        n += 1
    return f"{n} maç ligin son üç haftasında (tek gol pazarları kaydırıldı)"


def top_scores(grid: Any, n: int) -> list[dict[str, Any]]:
    """Skor tablosunun (ev golü x dep golü) en olası n hücresi: [{"skor": "2-1", "olasilik": 0.09}, ...]."""
    import numpy as np

    g = np.asarray(grid, dtype=float)
    flat = np.argsort(-g.ravel(), kind="stable")[:n]
    return [{"skor": f"{h}-{a}", "olasilik": round(float(g[h, a]), 4)}
            for h, a in zip(*np.unravel_index(flat, g.shape))]


def top_half_scores(half: dict[str, float], name: str, n: int) -> list[dict[str, Any]]:
    """Yarı Motoru çıktısından ("İY Skor 1-0" ...) en olası n yarı skoru; "Diğer" sayılmaz."""
    prefix = f"{name} Skor "
    rows = sorted(((k[len(prefix):], v) for k, v in half.items()
                   if k.startswith(prefix) and not k.endswith("Diğer")), key=lambda kv: -kv[1])[:n]
    return [{"skor": s, "olasilik": round(float(p), 4)} for s, p in rows]


def score_predictions(grid: Any, half: dict[str, float], *, has_goal_price: bool) -> dict[str, Any]:
    """Raporun skor satırı: maç sonu (5), ilk yarı (3), ikinci yarı (3). 2.5 fiyatı yoksa gol sayısı motorun
    varsayılan ortalamasından gelir; o zaman ``dusuk_guven`` işaretlenir."""
    return {"ms": top_scores(grid, SKOR_MS_N), "iy": top_half_scores(half, "İY", SKOR_YARI_N),
            "2y": top_half_scores(half, "2Y", SKOR_YARI_N), "dusuk_guven": not has_goal_price}


def score_line(s: dict[str, Any]) -> str:
    def part(label: str, rows: list[dict]) -> str:
        return f"{label} " + ", ".join(f"{r['skor']} {_pct(r['olasilik'])}" for r in rows) if rows else ""

    text = " · ".join(p for p in (part("MS", s.get("ms") or []), part("İY", s.get("iy") or []),
                                  part("2Y", s.get("2y") or [])) if p)
    if s.get("dusuk_guven"):
        text += " (2.5 fiyatı yok: gol sayısı MS fiyatından türetildi, güven düşük)"
    return text


def st_deger(ctx: Ctx) -> str:
    from ileri_kayit import _pair_bulten
    from quantfoot.markets import nesine_deger as nd
    from quantfoot.models.kapanis_motoru import select_picks

    if ctx.args.bulten:
        payload = json.loads(Path(ctx.args.bulten).read_text(encoding="utf-8"))
        origin = f"kayıtlı bülten {ctx.args.bulten}"
    else:
        payload = nd.fetch_prebulten()  # RuntimeError: rapora "hata" olarak geçer
        origin = "Nesine canlı bülten"
    bulten = nd.parse_prebulten(payload)
    ctx.extra["bulten"] = bulten
    ctx.extra["ilk_bulten"] = nd.parse_prebulten(payload, include_closed=True)
    _need_matches(ctx)
    refs = [r for r in nd.load_references(ctx.args.referans)
            if _sharp_x12(r)]
    from quantfoot.evaluation.lig_karnesi import dislanan_ligler

    # Değer listesi yalnız taze keskin fiyatla: eski fiyat maça kadar kaçabilir (11 Ara: MS 1 1,95 -> 2,91).
    # Bülten ve fiyat dosyası birkaç günü kapsar; raporun listesi yalnız kendi gününün maçlarıdır (araştırma elemesi
    # ve miktar tavanı da yalnız bu güne uygulanır).
    tum_gunler = nd.value_bets(bulten, refs, now=ctx.now, dislanan=dislanan_ligler(), max_age_h=TAZE_FIYAT_SA)
    ctx.value_rows = [r for r in tum_gunler if _utc(r["kickoff_utc"]).astimezone(TSI).date() == ctx.day]
    baska_gun = len(tum_gunler) - len(ctx.value_rows)
    if ctx.value_rows:
        from quantfoot.markets import nesine_uyari as _nu

        fresh_refs = _nu.taze(refs, ctx.now, taze_dk=TAZE_FIYAT_SA * 60.0)
        ms_oran = {(b["home"], b["away"], b["kickoff_utc"]): nesine_x12(b) for b in bulten}
        for _vr in ctx.value_rows:
            _mac = {**_vr, "nesine_x12": ms_oran.get((_vr["home"], _vr["away"], _vr["kickoff_utc"]))}
            _fairs = _nu._all_fair(_mac, _vr["selection"], fresh_refs)
            _vr["kaynak_kalite"] = (
                _nu._kaynak_kalitesi(_vr["selection"], _fairs, ctx.now, TAZE_FIYAT_SA * 60.0)
                if _fairs else "dogrulanmis_kaynak_yok"
            )
    paired = yari_pick_count = model_cand_count = 0
    for m in ctx.matches:
        best = _pair_bulten({"home": m.home, "away": m.away, "kickoff_utc": m.kickoff_utc, "x12": m.x12}, bulten)
        if best is None:
            continue
        paired += 1
        m.nesine_ad = [str(best.get("home") or ""), str(best.get("away") or "")]
        m.nesine_lig = str(best.get("league") or "") or None
        m.nesine = {NESINE_TO_MOTOR[k]: v for k, v in (best.get("odds") or {}).items() if k in NESINE_TO_MOTOR}
        m.nesine_yari = {k: float(v) for k, v in (best.get("yari_odds") or {}).items()}
        m.nesine_ek = {k: float(v) for k, v in (best.get("ek_odds") or {}).items()}
        if m.pazar_kitabi and m.key in (ctx.extra.get("joint_by_key") or {}):
            from quantfoot.markets.market_book import build_market_book_from_joint, summarize_market_book

            nes_all = {**m.nesine, **m.nesine_yari, **m.nesine_ek}
            if nes_all:
                book = build_market_book_from_joint(ctx.extra["joint_by_key"][m.key], division=m.league)
                m.pazar_kitabi = summarize_market_book(book, nesine_odds=nes_all)
        # Eski 2.5 fiyatından gelen gol olasılıkları gösterilir ama seçime girmez.
        kap, yar = (p if m.gol_taze(ctx.now) else _result_only(p, None) for p in (m.kapanis, m.yari))
        if kap and m.nesine:
            picks = select_picks(kap, m.nesine)
            m.tercih = {"en_olasi": asdict(picks["en_olasi"]) if picks["en_olasi"] else None,
                        "degerli": [asdict(p) for p in picks["degerli"]]}
        if yar and m.nesine_yari:
            ypicks = select_picks(yar, m.nesine_yari)
            if ypicks["degerli"]:
                degerli = list(m.tercih.get("degerli") or []) + [asdict(p) for p in ypicks["degerli"]]
                degerli.sort(key=lambda r: -r["edge"])
                m.tercih.setdefault("en_olasi", None)
                m.tercih["degerli"] = degerli
                yari_pick_count += len(ypicks["degerli"])
            if not m.tercih.get("en_olasi") and ypicks["en_olasi"]:
                m.tercih.setdefault("degerli", [])
                m.tercih["en_olasi"] = asdict(ypicks["en_olasi"])
        if m.nesine_ek and (kap or yar):
            # Türetilmiş/kombine pazarlarda çoklu keskin büro doğrulaması olmadığından "Model tahmini" adayıdır.
            birlesik = {**yar, **kap}
            epicks = select_picks(birlesik, m.nesine_ek)
            if epicks["degerli"]:
                m.model_adaylari = [asdict(p) for p in epicks["degerli"][:4]]
                model_cand_count += len(m.model_adaylari)
    return (f"{origin}: {len(bulten)} maç, eşleşen {paired}, değerli {len(ctx.value_rows)}"
            + (f" (başka günlerde {baska_gun} daha, listeye alınmadı)" if baska_gun else "") + ", "
            f"yarı değer {yari_pick_count}, ek model adayı {model_cand_count}")


def st_ilk_motor(ctx: Ctx) -> str:
    """Her uygun Nesine maçını diğer motorların fiyatından bağımsız tara."""
    from ileri_kayit import _pair_bulten
    from quantfoot.data import rfef_fixture_evidence as rfef
    from quantfoot.data.engine_archive import compare, compare_halves, estimate_with_halves, history, resolve

    bulten = ctx.extra.get("ilk_bulten", ctx.extra.get("bulten")) or []
    fixtures = {}
    for b in bulten:
        if excluded(b) or b.get("code") is None or not any(b.get(k) for k in ("odds", "ek_odds", "yari_odds")):
            continue
        try:
            ko = _utc(b["kickoff_utc"])
        except (KeyError, ValueError, TypeError):
            continue
        if ko > ctx.now and ko.astimezone(TSI).date() == ctx.day:
            fixtures[str(b["code"])] = (ko, b)
    if not fixtures:
        raise Skip("uygun açık Nesine maçı yok")
    candidates = sorted(fixtures.values(), key=lambda item: (item[0], str(item[1]["code"])))
    if ctx.args.en_fazla:
        candidates = candidates[:ctx.args.en_fazla]
    linked = {}
    for m in ctx.matches:
        hit = _pair_bulten({"home": m.home, "away": m.away, "kickoff_utc": m.kickoff_utc, "x12": m.x12}, bulten)
        if hit:
            linked.setdefault(str(hit["code"]), []).append(m)
    groups = history(ROOT / "data", ctx.day, ctx.now)
    rfef_index = rfef.load(ROOT / "data", ctx.day, ctx.now)
    rows, skipped = [], []
    for ko, b in candidates:
        base = dict(kod=b["code"], baslama_tsi=f"{ko.astimezone(TSI):%H:%M}", home=b["home"],
                    away=b["away"], league=b.get("league"))
        pair, reason = resolve(b, groups, rfef_index=rfef_index)
        if not pair:
            skipped.append(dict(base, neden=reason))
            continue
        div, h, a = pair
        group = groups[div]
        probs, first_halves = estimate_with_halves(group, h, a, ctx.day, division=div)
        odds = {NESINE_TO_MOTOR.get(k, k): v for k, v in
                {**b.get("odds", {}), **b.get("ek_odds", {}), **b.get("yari_odds", {})}.items()}
        matches = linked.get(str(b["code"]), [])
        ref = matches[0] if len(matches) == 1 else None
        age = ref.price_age_h(ctx.now) if ref else None
        fresh = age is not None and age <= TAZE_FIYAT_SA and _utc(ref.fetched_utc) <= ctx.now
        closing = ref.kapanis if fresh else {}
        halves = ref.yari if fresh and ref.gol_taze(ctx.now) else {}
        latest = min(group.loc[(group.HomeTeam == team) | (group.AwayTeam == team), "MatchDate"].max().date()
                     for team in (h, a))
        old = (ctx.day - latest).days > 90
        rows.append(dict(base, arsiv=[div, h, a], son_veri=str(latest), eski_arsiv=old,
                         olasiliklar={k: float(v) for k, v in probs.items()},
                         ilk_yari_olasiliklar={k: round(v, 5) for k, v in first_halves.items() if k in odds},
                         nesine={k: v for k, v in odds.items() if k in probs or k in first_halves},
                         karsilastirma={} if old else compare(probs, closing, odds),
                         yari_karsilastirma={} if old else compare_halves(first_halves, halves, odds),
                         yari_ayri={k: round(v, 5) for k, v in halves.items() if k in odds},
                         veri_kaynagi={"motor": "İlk Motor", "girdi": "yerel_mac_arsivi", "lig_kodu": div,
                                       "son_veri": str(latest), "elo_kullanildi": True,
                                       "bagimsiz_oy_grubu": "istatistik"},
                         keskin_mac_anahtari=ref.key if ref else None,
                         eslesme="çoklu" if len(matches) > 1 else "güncel" if fresh else "fiyat yok/eski"))
    ctx.extra["ilk_motor_maclar"] = rows
    ctx.extra["ilk_motor_atlanan"] = skipped
    return f"{len(rows)}/{len(candidates)} Nesine maçı hesaplandı, {len(skipped)} eksik eşleşme"


def st_oran_kaymasi(ctx: Ctx) -> str:
    _need_matches(ctx)
    from quantfoot.markets import oran_kaymasi as ok

    targets = [m for m in ctx.matches if _valid((m.books_x12 or {}).get("B365"), 3)]
    if not targets:
        raise Skip("Bet365 fiyatı olan maç yok (model Bet365 ile keskin fiyat farkından öğrenir)")
    model = ok.load("MS")
    for m in targets:
        X = ok.live_features(m.x12, m.books_x12, None, None, ctx.now.month)
        m.oran_kaymasi = model.signals(X)[0]
    return f"{len(targets)} maç"


def st_korner_kart(ctx: Ctx) -> str:
    _need_matches(ctx)
    import pandas as pd

    from quantfoot.data.engine_archive import primary_division
    from quantfoot.data.fixture_scope import kadin_disi
    from quantfoot.data.oto_arastirma import div_country
    from quantfoot.markets import korner_kart_piyasa as kk
    from quantfoot.markets.market_book import build_market_book_from_joint, summarize_market_book
    from quantfoot.models.kapanis_motoru import select_picks

    df = kadin_disi(pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"]))
    d = kk.prepare(df[df.MatchDate >= "2018-07-01"].dropna(subset=["FTHome"]))
    state = kk.team_state(d)
    last_div = dict(zip(d.HomeTeam, d.Division)) | dict(zip(d.AwayTeam, d.Division))
    teams_by_div: dict[str, dict[str, Any]] = {}
    teams_by_country: dict[str, dict[str, Any]] = {}
    for team, val in state["teams"].items():
        tdiv = last_div.get(team)
        if tdiv:
            teams_by_div.setdefault(tdiv, {})[team] = val
            tc = div_country(tdiv)
            if tc:
                teams_by_country.setdefault(tc, {})[team] = val
    model = kk.load()
    from quantfoot.markets import hakem_kart as HK

    hakem_tablo = HK.yukle(once=ctx.day)
    joint_map = ctx.extra.get("joint_by_key") or {}
    n, unknown = 0, 0
    for m in ctx.matches:
        exp_div = m.league or primary_division(m.nesine_lig)
        exp_country = div_country(exp_div)
        if exp_div:
            if not exp_country or exp_country not in teams_by_country:
                unknown += 1
                continue
            pool = teams_by_div.get(exp_div)
            h = best_team(m.home, pool) if pool else None
            a = best_team(m.away, pool) if pool else None
            if not h or not a:
                c_pool = teams_by_country[exp_country]
                h = h or best_team(m.home, c_pool, min_sim=0.88)
                a = a or best_team(m.away, c_pool, min_sim=0.88)
        else:
            h = best_team(m.home, state["teams"], min_sim=0.88)
            a = best_team(m.away, state["teams"], min_sim=0.88)
            if h and a:
                ch, ca = div_country(last_div.get(h)), div_country(last_div.get(a))
                if not ch or ch != ca:
                    h = a = None
        if not h or not a or h == a:
            unknown += 1
            continue
        div = m.league or last_div.get(h)
        row = kk.live_row(state, h, a, div, m.x12, m.ou25)
        hakem = HK.fikstur_hakemi(div, h, ctx.day) if hakem_tablo else ""
        carpan = HK.carpan(hakem_tablo, div, hakem) if hakem else 1.0
        probs = model.line_probs(row, kart_carpani=carpan).iloc[0].to_dict()
        m.korner_kart = {k: float(v) for k, v in probs.items()}
        if hakem:
            m.korner_kart_hakem = {"hakem": hakem, "kart_carpani": round(carpan, 3)}
        if m.key in joint_map:
            book = build_market_book_from_joint(joint_map[m.key], division=m.league,
                                                calibrated_corner_card=m.korner_kart)
            nes_all = {**m.nesine, **m.nesine_yari, **m.nesine_ek}
            m.pazar_kitabi = summarize_market_book(book, nesine_odds=nes_all or None)
        if m.nesine_ek:
            kpicks = select_picks(m.korner_kart, m.nesine_ek)
            if kpicks["degerli"]:
                seen = {c["market"] for c in m.model_adaylari}
                m.model_adaylari = (m.model_adaylari + [asdict(p) for p in kpicks["degerli"] if p.market not in seen])[:6]
        n += 1
    return f"{n} maç (arşivde takımı bulunmayan {unknown})"


# ---------------------------------------------------------------------------------------------------- araştırma
def out_dir(ctx: Ctx) -> Path:
    return Path(ctx.args.cikti) if ctx.args.cikti else OUT_ROOT / ctx.day.isoformat()


def research_path(ctx: Ctx) -> Path:
    return Path(ctx.args.arastirma) if getattr(ctx.args, "arastirma", None) else out_dir(ctx) / "arastirma.json"


def _filled(value: Any) -> bool:
    return bool(str(value or "").strip())


def _research_excluded(row: dict) -> bool:
    home, _, away = str(row.get("mac") or "").partition(" - ")
    return excluded(row) or excluded({"home": home, "away": away})


def _research_fixtures(ctx: Ctx) -> list[Match]:
    """Açık bültendeki fiyatsız maçlar araştırma içindir, tercih akışına girmez."""
    from ileri_kayit import _pair_bulten

    matches = [m for m in ctx.matches if not excluded(asdict(m))]
    bulletin = {str(b["code"]): b for b in ctx.extra.get("bulten", [])
                if isinstance(b, dict) and b.get("code") is not None and not excluded(b)
                and any(b.get(k) for k in ("odds", "ek_odds", "yari_odds"))}
    linked = set()
    for match in matches:
        hit = _pair_bulten({"home": match.home, "away": match.away, "kickoff_utc": match.kickoff_utc, "x12": match.x12},
                           list(bulletin.values()))
        if hit:
            linked.add(str(hit["code"]))
    extra = {}
    for code, b in bulletin.items():
        if code in linked or not b.get("home") or not b.get("away"):
            continue
        try:
            kickoff = _utc(b["kickoff_utc"])
        except (KeyError, TypeError, ValueError):
            continue
        if kickoff <= ctx.now or kickoff.astimezone(TSI).date() != ctx.day:
            continue
        match = Match(str(b["home"]), str(b["away"]), kickoff.isoformat(), None, "Nesine", [], None,
                      nesine_lig=b.get("league"))
        extra[match.key] = match
    matches.extend(sorted(extra.values(), key=lambda m: (m.ko, m.key)))
    return matches[:ctx.args.en_fazla] if ctx.args.en_fazla else matches


def _research_found(value: Any) -> bool:
    text = str(value or "").strip().casefold().rstrip(".! ").replace("ı", "i")
    return bool(text) and text not in {
        "bulunamadi", "doğrulanamadi", "veri yok", "bilinmiyor", "n/a", "-", "—",
    }


def find_research(m: Match, entries: list[dict]) -> dict | None:
    """Aynı saat ve güvenli takım kimliği; birden çok aday varsa eşleşme yok."""
    time_label = m.ko.astimezone(TSI).strftime("%d.%m %H:%M")
    entries = [e for e in entries if not _research_excluded(e)]
    exact = [e for e in entries if e.get("id") == m.key
             and e.get("baslama_tsi") in (None, "", time_label)]
    if exact:
        return exact[0] if len(exact) == 1 else None
    hits = []
    for e in entries:
        if e.get("baslama_tsi") != time_label:
            continue
        home, sep, away = str(e.get("mac") or "").partition(" - ")
        if sep and min(fixture_similarity(home, m.home), fixture_similarity(away, m.away)) >= SAME_MATCH_SIM:
            hits.append(e)
    return hits[0] if len(hits) == 1 else None


def research_field_status(entry: dict | None) -> dict[str, str]:
    found = (entry or {}).get("arastirma") or {}
    return {k: ("bulundu" if _research_found(found.get(k)) else
                "doğrulanamadı" if _filled(found.get(k)) else "bekliyor") for k in ARASTIRMA_BASLIKLARI}


# Maça özel ve gün içinde açıklanan bilgiler: sabah "bulunamadı" yazılmış olsa da sonradan gelebilir.
GUN_ICI_BASLIKLAR = frozenset({"hakem", "sakat_cezali", "muhtemel_11", "haberler", "hava_saha"})


def st_oto_arastirma(ctx: Ctx) -> str:
    """Yerel arşiv, FPL ve açık ESPN verisinden ``arastirma.json`` boş başlıklarını otomatik doldurur.

    Mevcut (kullanıcı/yapay zekâ tarafından doldurulmuş) başlıkların veya bozuk JSON'un üzerine asla yazmaz. Bilerek
    "bulunamadı" yazılmış başlık da doludur; yalnız gün içinde açıklanan ``GUN_ICI_BASLIKLAR`` sonradan doldurulur.
    """
    matches = _research_fixtures(ctx)
    if not matches:
        raise Skip("araştırılacak uygun maç yok")
    from quantfoot.data.oto_arastirma import build_auto_research
    from quantfoot.data.rfef_fixture_evidence import exact_bulletin_rows

    path = research_path(ctx)
    old: dict | None = None
    if path.exists():
        try:
            old = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            raise Skip(f"{path.name} geçersiz JSON; üzerine yazılmadı")

    official_rows = exact_bulletin_rows(matches, ctx.extra.get("bulten") or [])
    auto_out, kadro_out = build_auto_research(matches, ctx.day, ctx.now, allow_network=True, verified_bulletin=official_rows)
    fpl_raw = ctx.extra.get("fpl_raw") or {}
    for m in matches:
        if m.key in fpl_raw:
            kadro_out.setdefault(m.key, {"tm_absences": {}, "teams": {}})["tm_absences"].update(fpl_raw[m.key])
    ctx.extra["kadro_research"] = kadro_out

    tpl = research_template(ctx, old)
    entries = tpl["maclar"]
    filled_matches = added_fields = 0
    for m in matches:
        entry = find_research(m, entries)
        auto = auto_out.get(m.key)
        if entry is None or not auto:
            continue
        ar = entry.setdefault("arastirma", {k: "" for k in ARASTIRMA_BASLIKLARI})
        changed = False
        for k, val in auto.get("arastirma", {}).items():
            bos = not _filled(ar.get(k)) or (k in GUN_ICI_BASLIKLAR and not _research_found(ar.get(k)))
            if _research_found(val) and bos:
                ar[k] = val
                added_fields += 1
                changed = True
        existing_src = set(entry.get("kaynaklar") or [])
        for src in auto.get("kaynaklar", []):
            if src and src not in existing_src:
                entry.setdefault("kaynaklar", []).append(src)
                existing_src.add(src)
                changed = True
        if changed:
            filled_matches += 1
    if not added_fields:
        raise Skip("arşiv/açık kaynak eşleşmesi yok veya başlıklar zaten dolu")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(tpl, ensure_ascii=False, indent=1), encoding="utf-8")
    return f"{filled_matches}/{len(matches)} maçta {added_fields} başlık otomatik dolduruldu"


def st_arastirma(ctx: Ctx) -> str:
    matches = _research_fixtures(ctx)
    if not matches:
        raise Skip("araştırılacak uygun maç yok")
    path = research_path(ctx)
    if not path.exists():
        raise Skip(f"{path.name} yok; şablon rapordan sonra yazılır, web araştırmasıyla doldurulmalı (AGENTS.md)")
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = [e for e in data.get("maclar") or [] if isinstance(e, dict) and not _research_excluded(e)]
    full = partial = empty = 0
    for m in matches:
        e = find_research(m, entries)
        found = (e or {}).get("arastirma") or {}
        filled = {k: str(found[k]).strip() for k in ARASTIRMA_BASLIKLARI if _filled(found.get(k))}
        markets = (e or {}).get("pazar_incelemesi") or {}
        checked = {str(i): str(markets[str(i)]).strip() for i in range(1, len(ARASTIRMA_PAZAR_AILELERI) + 1)
                   if _filled(markets.get(str(i)))}
        m.arastirma = {"basliklar": filled, "pazar_incelemesi": checked,
                       "eksik": [k for k in ARASTIRMA_BASLIKLARI if k not in filled],
                       "yorum": str((e or {}).get("yorum") or "").strip(),
                       "kaynaklar": [str(x) for x in (e or {}).get("kaynaklar") or [] if _filled(x)],
                       "celisen": celisen_secimler(e), "baglam": baglam_ozeti(e, m)}
        status = research_field_status(e)
        m.arastirma["durum"] = status
        m.arastirma["eksik"] = [k for k, state in status.items() if state != "bulundu"]
        if all(state == "bekliyor" for state in status.values()):
            empty += 1
        elif m.arastirma["eksik"]:
            partial += 1
        else:
            full += 1
    note = f"tam {full}, eksik başlıklı {partial}, araştırılmamış {empty} maç"
    if not full and not partial:
        raise Skip(f"{path.name} boş: {note}")
    return note


def research_template(ctx: Ctx, old: dict | None = None) -> dict:
    """Yeni maç ve başlıkları ekler; mevcut erkek maçlarına ait araştırmayı korur."""
    fields = dict.fromkeys(ARASTIRMA_BASLIKLARI, "")
    families = {str(i): "" for i, _ in enumerate(ARASTIRMA_PAZAR_AILELERI, 1)}
    old_entries = [
        {**e, "arastirma": {**fields, **(e.get("arastirma") or {})},
         "pazar_incelemesi": {**families, **(e.get("pazar_incelemesi") or {})}}
        for e in (old or {}).get("maclar") or [] if isinstance(e, dict) and not _research_excluded(e)
    ]
    entries = list(old_entries)
    for m in _research_fixtures(ctx):
        if find_research(m, old_entries):
            continue
        motor = _market_row(m.kapanis, ("MS 1", "MS X", "MS 2", "2.5 Üst", "KG Var")) if m.kapanis else ""
        entries.append({
            "id": m.key, "mac": f"{m.home} - {m.away}", "baslama_tsi": f"{m.ko.astimezone(TSI):%d.%m %H:%M}",
            "lig": m.nesine_lig or m.league or "", "motor": motor,
            "arastirma": dict(fields), "pazar_incelemesi": dict(families),
            "yorum": "", "celisen_secimler": [], "kaynaklar": [], "baglam": None,
        })
    return {
        "tarih": ctx.day.isoformat(),
        "nasil": ("Her maçın her başlığını kendi web arama/okuma aracınla araştır ve kısa, somut yaz (sayı, tarih, "
                  "isim). Bulamadığına \"bulunamadı\" yaz; asla uydurma. Kaynakları 'site - sayfa adresi - tarih' "
                  "olarak ekle. 'yorum': araştırma motorun olasılıklarını destekliyor mu, hangi yöne çekiyor. "
                  "'celisen_secimler': araştırmanın açıkça ters düştüğü seçimler (ör. [\"MS 1\"], [\"2.5 Üst\"]; "
                  "maçın tamamıysa [\"hepsi\"]); bunlar tercihten çıkarılır. Destekliyor ya da belirsizse boş bırak. "
                  "Kadın maçını araştırma; kategori doğrulanamıyorsa dışarıda bırak. "
                  "Her aileyi ayrı yaz: açık/kapalı, hesaplandı, veri-model eksik veya tercih dışı. "
                  "Hesapta kullanılan motoru ve kaynağını göster. "
                  "İsteğe bağlı 'baglam': {\"faktorler\": [{\"tur\", \"etkilenen\": ev/dep/gol, \"yon\": 1/-1, "
                  "\"siddet\": 0-3, \"kaynak_url\", \"kaynak_zamani\"}], \"risk\": dusuk/orta/yuksek, \"no_bet\"}; "
                  "yüksek risk ya da no_bet güven kademesini PAS yapar, olasılığı değiştirmez. "
                  "Sonra komutu tekrar çalıştır; rapor araştırmayla birleşir."),
        "basliklar": {k: f"{label}: {hint}" for k, (label, hint) in ARASTIRMA_BASLIKLARI.items()},
        "pazar_aileleri": {str(i): label for i, label in enumerate(ARASTIRMA_PAZAR_AILELERI, 1)},
        "maclar": entries,
    }


HEPSI = {"hepsi", "tümü", "tumu", "tum", "tüm", "all"}


def _secim_anahtari(name: Any) -> str:
    """Seçim adını karşılaştırmak için sadeleştirir: "2,5 Üst" -> "2.5 üst", " ms  1 " -> "ms 1"."""
    return " ".join(str(name or "").replace(",", ".").lower().split())


def baglam_ozeti(entry: dict | None, m: Match) -> dict[str, Any] | None:
    """Araştırmanın ``baglam`` alanı (``llm_baglam.BaglamRaporu``): PAS bayrağı ve sınırlı düzeltmenin önizlemesi.

    Düzeltme yalnız gösterilir; resmî olasılık ve tercih değişmez (AGENTS.md: kişisel yorum olasılığı değiştirmez).
    Şemaya uymayan kayıt yok sayılır ve nedeni yazılır.
    """
    raw = (entry or {}).get("baglam")
    if not isinstance(raw, dict):
        return None
    from pydantic import ValidationError

    from quantfoot.models.llm_baglam import BaglamRaporu, sinirli_duzeltme

    try:
        rapor = BaglamRaporu(mac=f"{m.home} - {m.away}", **{k: v for k, v in raw.items() if k != "mac"})
    except (ValidationError, TypeError) as exc:
        return {"gecersiz": str(exc).splitlines()[0]}
    out: dict[str, Any] = {"risk": rapor.risk, "no_bet": rapor.no_bet, "pas": rapor.no_bet or rapor.risk == "yuksek"}
    k = m.kapanis or {}
    if all(isinstance(k.get(s), (int, float)) for s in ("MS 1", "MS X", "MS 2")):
        r = sinirli_duzeltme((k["MS 1"], k["MS X"], k["MS 2"]), k.get("2.5 Üst"), rapor, m.ko)
        out["onizleme"] = {"MS 1": round(r["p1x2"][0], 4), "MS X": round(r["p1x2"][1], 4),
                           "MS 2": round(r["p1x2"][2], 4),
                           **({"2.5 Üst": round(r["p_ust25"], 4)} if r["p_ust25"] is not None else {}),
                           "kullanilan_faktor": len(r["kullanilan"]), "yok_sayilan_faktor": len(r["yok_sayilan"])}
    return out


GUVEN_YOLU = ROOT / "data" / "calibration" / "guven_kademesi.json"
GUVEN_PAZARLARI = (("MS", ("MS 1", "MS X", "MS 2")), ("2.5", ("2.5 Üst", "2.5 Alt")), ("KG", ("KG Var", "KG Yok")))


def st_guven(ctx: Ctx) -> str:
    """Kapanış Motoru olasılıklarına güven kademesi (Tier A/B/C/PAS); eşikler walk-forward ile öğrenildi."""
    _need_matches(ctx)
    from quantfoot.models.guven_kademesi import KademeEsikleri, kademe

    path = GUVEN_YOLU
    if not path.exists():
        raise Skip("data/calibration/guven_kademesi.json yok (scripts/faz7_dogrulama.py üretir)")
    cfg = json.loads(path.read_text(encoding="utf-8"))["pazarlar"]
    n = 0
    for m in ctx.matches:
        if not m.kapanis:
            continue
        r = m.arastirma or {}
        celisen = r.get("celisen") or []
        pas_baglam = bool((r.get("baglam") or {}).get("pas"))
        out: dict[str, Any] = {}
        gol_eski = m.gol_yasi_h(ctx.now) is not None and not m.gol_taze(ctx.now)
        for pazar, secenekler in GUVEN_PAZARLARI:
            if gol_eski and pazar != "MS":  # eski 2.5 fiyatı yalnız gösterilir, kademe almaz
                continue
            probs = [m.kapanis.get(s) for s in secenekler]
            if pazar not in cfg or not all(isinstance(x, (int, float)) for x in probs):
                continue
            c = cfg[pazar]
            e = KademeEsikleri(*(math.inf if c.get(k) is None else float(c[k]) for k in ("A", "B", "C")))
            i = max(range(len(probs)), key=lambda j: probs[j])
            q = c.get("konformal_q80")
            tekil = None if q is None else sum(1 for x in probs if x >= 1 - q) == 1
            pas = pas_baglam or _celisiyor(secenekler[i], celisen)
            out[pazar] = {"secim": secenekler[i], "olasilik": round(float(probs[i]), 4),
                          "kademe": kademe(float(probs[i]), e, konformal_tekil=tekil, pas=pas),
                          **({"neden": "araştırma/bağlam"} if pas else {})}
        m.guven = out
        n += bool(out)
    return f"{n} maç (güven etiketi; değer onayı değildir)"


BERABERLIK_YOLU = ROOT / "data" / "calibration" / "beraberlik_kademesi.json"


def beraberlik_kademesi(p_x: float, cfg: dict) -> dict[str, Any] | None:
    """MS X olasılığının geçmiş dağılımdaki yeri: en dar (en güçlü) uyan kademe; hiçbirine girmiyorsa None."""
    uyan = [k for k in cfg.get("kademeler", []) if p_x >= float(k["esik"])]
    if not uyan:
        return None
    k = min(uyan, key=lambda x: float(x["dilim"]))
    return {"olasilik": round(float(p_x), 4), "kademe": k["ad"], "dilim": k["dilim"],
            "gecmis_gercek": k["gecmis_gercek"]}


def st_beraberlik(ctx: Ctx) -> str:
    """Beraberlik kademesi: maçın MS X olasılığı geçmiş maçların ilk %40 / %20 / %10'una giriyor mu
    (scripts/kademe_karnesi.py). Olasılığı değiştirmez, değer onayı değildir."""
    _need_matches(ctx)
    if not BERABERLIK_YOLU.exists():
        raise Skip("data/calibration/beraberlik_kademesi.json yok (scripts/kademe_karnesi.py --esik-kaydet üretir)")
    cfg = json.loads(BERABERLIK_YOLU.read_text(encoding="utf-8"))
    n = 0
    for m in ctx.matches:
        p_x = (m.kapanis or {}).get("MS X")
        r = beraberlik_kademesi(float(p_x), cfg) if isinstance(p_x, (int, float)) else None
        m.beraberlik = r or {}
        n += r is not None
    return f"{n} beraberlik adayı (sıralama etiketi; değer onayı değildir)"


def celisen_secimler(entry: dict | None) -> list[str]:
    """Araştırma kaydının ``celisen_secimler`` alanı (liste ya da virgüllü metin); boş/eksikse []."""
    raw = (entry or {}).get("celisen_secimler")
    items = raw.split(";") if isinstance(raw, str) else raw if isinstance(raw, list) else []
    return [_secim_anahtari(x) for x in items if _filled(x) and str(x).strip().lower() not in ("yok", "-")]


def _celisiyor(market: Any, celisen: list[str]) -> bool:
    return bool(celisen) and (any(c in HEPSI for c in celisen) or _secim_anahtari(market) in celisen)


def st_eleme(ctx: Ctx) -> str:
    """Fiyatı eski maçın tercihini ve araştırmanın çeliştiği seçimleri çıkarır; kadro/fikstür riski yalnız nottur."""
    _need_matches(ctx)
    from quantfoot.data.kadro_kontrol import kadro_karar

    stale = {id(m) for m in stale_matches(ctx)}
    kadro_map = ctx.extra.get("kadro_research") or {}
    fpl_raw = ctx.extra.get("fpl_raw") or {}
    n_stale = n_celiski = 0
    for m in ctx.matches:
        celisen = (m.arastirma or {}).get("celisen") or []
        kadro_res = kadro_map.get(m.key)
        if kadro_res is None and m.key in fpl_raw:
            kadro_res = {"tm_absences": fpl_raw[m.key], "teams": {}}
        if id(m) in stale:
            age = m.price_age_h(ctx.now)
            neden = (f"fiyat {age:.1f} sa eski" if age is not None else "fiyatın zaman damgası yok") + \
                f" (sınır {TAZE_FIYAT_SA:g} sa); taze fiyatla yeniden çalıştır"
            if m.tercih:
                m.elenen.append({"secim": "tüm tercihler", "neden": neden})
                m.tercih = {}
                n_stale += 1
            if m.model_adaylari:
                m.model_adaylari = []
        else:
            if celisen and m.tercih:
                likeliest, value = m.tercih.get("en_olasi"), m.tercih.get("degerli") or []
                keep = [p for p in value if not _celisiyor(p["market"], celisen)]
                gone = [p["market"] for p in value if _celisiyor(p["market"], celisen)]
                if likeliest and _celisiyor(likeliest["market"], celisen):
                    gone.append(likeliest["market"])
                    likeliest = None
                if gone:
                    m.elenen += [{"secim": g, "neden": "araştırma motorla çelişiyor"} for g in dict.fromkeys(gone)]
                    n_celiski += 1
                m.tercih = {"en_olasi": likeliest, "degerli": keep}
            if kadro_res:
                karar = kadro_karar(kadro_res, "")
                if karar["karar"] == "uyari" and karar["gerekce"]:
                    note = f"Kadro/fikstür uyarısı: {karar['gerekce']}"
                    if note not in m.notlar:
                        m.notlar.append(note)
            if m.model_adaylari:
                m.model_adaylari = [
                    p for p in m.model_adaylari
                    if not _celisiyor(p["market"], celisen)
                ]
        if celisen and m.nesine_ad:
            before = len(ctx.value_rows)
            kept_rows = []
            removed_cel = False
            for r in ctx.value_rows:
                same = [str(r.get("home")), str(r.get("away"))] == m.nesine_ad
                if same and celisen and _celisiyor(r.get("selection"), celisen):
                    removed_cel = True
                    continue
                kept_rows.append(r)
            ctx.value_rows = kept_rows
            if len(ctx.value_rows) < before:
                if removed_cel and not any(e["neden"].startswith("araştırma") for e in m.elenen):
                    m.elenen.append({"secim": "değer listesi", "neden": "araştırma motorla çelişiyor"})
                    n_celiski += 1
    # Miktar tavanları (maç %2, gün %10) yalnız listede kalan seçimlere göre: çıkarılan seçim günün tavanını
    # paylaşmasın (önceden miktar elemeden önce hesaplanıyor, kalan seçimler gereksiz küçülüyordu).
    from quantfoot.strategy.bahis_miktari import miktar_ekle

    ctx.value_rows = miktar_ekle(ctx.value_rows)
    return f"eski fiyatlı {n_stale} maçın tercihi, araştırmayla çelişen {n_celiski} maçın seçimi elendi"


def st_tam_dosya(ctx: Ctx) -> str:
    _need_matches(ctx)
    n = ctx.args.tam_dosya
    if not n:
        raise Skip("--tam-dosya verilmedi")
    if not os.environ.get("API_FOOTBALL_KEY") and not (ROOT / ".env").exists():
        raise Skip("API_FOOTBALL_KEY yok")
    done, failed = 0, []
    for m in ctx.matches[:n]:
        r = _run([sys.executable, "scripts/tam_analiz.py", "--tarih", ctx.day.isoformat(), "--ev", m.home,
                  "--dep", m.away, "--gecmis-yok"], timeout=300)
        if r.returncode == 0:
            done += 1
            m.notlar.append("tam maç dosyası: tahminler/<AI>/<tarih>/mac_dosyalari_tam/")
        else:
            failed.append(m.title)
    if failed and not done:
        raise RuntimeError(f"hiçbir maç dosyası üretilemedi ({len(failed)} deneme)")
    return f"{done}/{min(n, len(ctx.matches))} maç dosyası"


# ---------------------------------------------------------------------------------------------------- rapor
def _market_row(probs: dict[str, float], names: tuple[str, ...]) -> str:
    return " · ".join(f"{k} {_pct(probs[k])}" for k in names if k in probs)


def _trusted_source(source):
    from quantfoot.markets.nesine_deger import source_rank

    return source_rank(source) < 3 or str(source).lower() in {"smarkets", "matchbook"}


def _price_issue(odds, size, source, age):
    from quantfoot.markets.nesine_deger import makul_marj

    if not _valid(odds, size):
        return "eksik veya geçersiz fiyat"
    if not makul_marj(odds):
        return "marj sınır dışında"
    if not _trusted_source(source):
        return "doğrulanmamış kaynak"
    if age is None or not 0 <= age <= TAZE_FIYAT_SA:
        return "eski veya geçersiz zaman"
    return None


def report_match(match, now):
    """Only the filtered value list is actionable. Keep the legacy comparison field for readers."""
    from quantfoot.markets.selection_policy import MAX_EDGE, market_min_edge
    row = asdict(match)
    age = match.price_age_h(now)
    fresh = age is not None and 0 <= age <= TAZE_FIYAT_SA
    main_issue = _price_issue(match.x12, 3, match.source, age)
    goal_age = _age_h({"fetched_utc": match.ou25_fetched_utc}, now)
    goal_issue = _price_issue(match.ou25, 2, match.ou25_source, goal_age)
    issues = {k: v for k, v in (("MS", main_issue), ("2.5", goal_issue)) if v}
    if match.ko <= now:
        issues["maç"] = "başladı"
    research = match.arastirma or {}
    row["veri_kalitesi"] = {
        "fiyat_sorunlari": issues,
        "eksik_basliklar": [k for k in ARASTIRMA_BASLIKLARI if k not in (research.get("basliklar") or {})],
        "incelenen_aile": len(research.get("pazar_incelemesi") or {}),
        "toplam_aile": len(ARASTIRMA_PAZAR_AILELERI),
        "bagimsiz_piyasa_oyu": int(not main_issue and match.ko > now),
    }
    approved = [p for p in row["tercih"].get("degerli", [])
                if not main_issue and match.ko > now and p["odds"] > 1.0
                and (not goal_issue or p["market"] in {"MS 1", "MS X", "MS 2"})
                and market_min_edge(p["market"]) <= p["edge"] < MAX_EDGE]
    # A single time-stamped quote can provide a diagnostic, not a new approval.
    from quantfoot.models.consensus_engine import (
        SourceQuote, dynamic_rho, liquidity_weighted_consensus, quarter_kelly_stake,
    )

    for idx, p in enumerate(approved):
        fair = p.get("probability")
        if fair is None:
            fair = (1.0 + p["edge"]) / p["odds"]
        p["ceyrek_kelly"] = round(quarter_kelly_stake(
            p["market"], fair, p["odds"], correlated_bets_same_slate=idx,
        ), 4)
    gate = {"kullanilabilir": False, "neden": "fiyat_yok", "dinamik_rho": None, "yalniz_tani": True}
    raw_quotes = match.x12_quotes or (
        [{"source": match.source or "", "x12": match.x12, "fetched_utc": match.fetched_utc, "spread": None}]
        if _valid(match.x12, 3) else []
    )
    if raw_quotes:
        quotes = []
        for q in raw_quotes:
            q_age = _age_h({"fetched_utc": q.get("fetched_utc")}, now)
            if q_age is None or not math.isfinite(q_age) or q_age < 0 or not _valid(q.get("x12"), 3):
                continue
            sp = q.get("spread")
            try:
                spread = float(sp) if sp is not None else None
            except (TypeError, ValueError):
                continue
            quotes.append(SourceQuote(
                str(q.get("source") or ""), tuple(float(o) for o in q["x12"]), age_hours=q_age,
                spread=spread,
            ))
        if not quotes:
            gate["neden"] = "zaman_damgasi_gecersiz"
        else:
            try:
                cr = liquidity_weighted_consensus(quotes, max_age_hours=TAZE_FIYAT_SA, max_exchange_spread=0.04)
            except ValueError:
                gate["neden"] = "fiyat_kalite_filtresi"
            else:
                gate.update(kullanilabilir=cr.usable_for_betting, neden=cr.reason,
                            etkin_marj=round(cr.effective_margin, 4), kaynak_sayisi=len(cr.sources_used))
    over = (match.kapanis or {}).get("2.5 Üst")
    if not main_issue and not goal_issue and isinstance(over, (float, int)) and 0 < over < 1:
        # Scenario heuristic, not a calibrated estimate used by the closing engine.
        gate["dinamik_rho"] = round(dynamic_rho(1.6 + 2.2 * over), 4)
    row["konsensus_kapisi"] = gate
    row["onayli_secimler"] = approved
    row["karar"] = "DEĞER" if approved else "PAS"
    row["fiyat_taze"] = fresh
    row["veri_kaynaklari"] = {
        "kapanis": {"motor": "Kapanış Motoru", "girdi": "keskin_piyasa", "kaynak": match.source,
                    "ou25_kaynak": match.ou25_source, "ou25_fetched_utc": match.ou25_fetched_utc, "fetched_utc": match.fetched_utc,
                    "bagimsiz_oy_grubu": "piyasa"},
        "yari": {"motor": "Yarı Motoru", "girdi": "kapanis_skor_tablosu", "ust_motor": "Kapanış Motoru",
                 "bagimsiz_oy_grubu": "piyasa", "bagimsiz_uc_motor_onayi_sayilir_mi": False},
        "korner_kart": {"motor": "Korner/Kart LightGBM v2", "girdi": "takim_formu_ve_keskin_oran",
                        "etiket": "Model tahmini", "resmi_kasa_onayi": False},
    }
    return row


EN_AZ_ORAN = 1.20  # listelerde görünen en düşük Nesine oranı; motor kuralı değil, ekran süzgeci (--en-az-oran)


def _oran_tabani(ctx: Ctx) -> float:
    return float(getattr(ctx.args, "en_az_oran", EN_AZ_ORAN))


def confidence_rankings(matches, now, en_az_oran=1.0):
    """Rank already eligible offers by probability, keeping policy approval separate.

    ``en_az_oran``: bundan düşük oranlı seçenekler sıralamaya alınmaz (olasılığa göre sıralama en düşük oranları üste
    taşır)."""
    approved, model_only = [], []
    for match in matches:
        if excluded(asdict(match)):
            continue
        row = report_match(match, now)
        issues = row["veri_kalitesi"]["fiyat_sorunlari"]
        if "MS" in issues or "maç" in issues:
            continue
        official = {p["market"] for p in row["onayli_secimler"]}
        for bucket, picks in ((approved, row["onayli_secimler"]), (model_only, match.model_adaylari)):
            for pick in picks:
                market, odds, prob = pick["market"], pick["odds"], pick.get("probability")
                if (prob is None or not math.isfinite(prob) or not 0 <= prob <= 1
                        or not math.isfinite(odds) or odds <= 1.0 or odds < en_az_oran
                        or not any(offers.get(market) == odds for offers in
                                   (match.nesine, match.nesine_yari, match.nesine_ek))):
                    continue
                if bucket is model_only and (market in official
                        or ("2.5" in issues and market not in match.korner_kart)):
                    continue
                bucket.append({**pick, "home": match.home, "away": match.away,
                               "kickoff_utc": match.kickoff_utc})
    for bucket in (approved, model_only):
        bucket.sort(key=lambda p: (-p["probability"], p["kickoff_utc"], p["home"], p["away"], p["market"]))
    return {"onayli_secimler": approved, "model_tahminleri": model_only}


def comparable_two_motors(ctx):
    """Same fixture and exact native full-match target; Yarı never participates."""
    from quantfoot.markets.selection_policy import MIN_EDGE, market_min_edge

    by_key = {}
    for m in ctx.matches:
        by_key[m.key] = m if m.key not in by_key else None
    out = []
    for first in ctx.extra.get("ilk_motor_maclar", []):
        match = by_key.get(first.get("keskin_mac_anahtari"))
        if (match is None or first.get("eski_arsiv") or first.get("eslesme") != "güncel"
                or excluded(asdict(match))):
            continue
        report = report_match(match, ctx.now)
        issues = report["veri_kalitesi"]["fiyat_sorunlari"]
        if "MS" in issues or "maç" in issues:
            continue
        official = {p["market"]: p for p in report["onayli_secimler"]}
        offered = {**match.nesine, **match.nesine_ek}
        for market in match.kapanis_yerel_pazarlar:
            if (market_min_edge(market) > MIN_EDGE
                    or ("2.5" in issues and market not in {"MS 1", "MS X", "MS 2"})):
                continue
            odds = offered.get(market)
            if odds is None or not math.isfinite(odds) or odds <= 1.0:
                continue
            probs = {"ilk": first["olasiliklar"].get(market), "kapanis": match.kapanis.get(market)}
            if any(p is None or not math.isfinite(p) or not 0 <= p <= 1 for p in probs.values()):
                continue
            out.append({"home": match.home, "away": match.away, "kickoff_utc": match.kickoff_utc,
                        "market": market, "odds": odds, "olasiliklar": probs,
                        "onayli": official.get(market, {}).get("odds") == odds,
                        "dusuk_olasilik": min(probs.values()),
                        "edge": official.get(market, {}).get("edge")})
    return sorted(out, key=lambda p: (-p["dusuk_olasilik"], p["kickoff_utc"], p["home"], p["market"]))


def strongest_shared_matches(rows, *, approved=True, en_az_oran=1.0):
    """One exact target per fixture, ranked by the weaker engine's probability; never mixes approval statuses.

    No fixed probability floor or list length: every shared fixture is ranked.
    """
    eligible = [r for r in rows if r["onayli"] is approved and r.get("odds", math.inf) >= en_az_oran]
    eligible.sort(key=lambda r: (-min(r["olasiliklar"].values()), -max(r["olasiliklar"].values()),
                                 -(r.get("edge") or 0.0), r["kickoff_utc"], r["home"], r["away"], r["market"]))
    chosen = {}
    for row in eligible:
        chosen.setdefault((row["kickoff_utc"], row["home"], row["away"]), row)
    return list(chosen.values())


def render(ctx: Ctx, stages: list[Stage]) -> str:
    lines = [f"# Günün maçları – {ctx.day:%d.%m.%Y}", ""]
    gen = ctx.refs_meta.get("generated_utc")
    lines.append(f"Hazırlanma: {ctx.now.astimezone(TSI):%d.%m.%Y %H:%M} TSİ · fiyat dosyası: "
                 f"{_utc(gen).astimezone(TSI):%d.%m %H:%M} TSİ" if gen else
                 f"Hazırlanma: {ctx.now.astimezone(TSI):%d.%m.%Y %H:%M} TSİ")
    lines.append(f"Maç: {len(ctx.matches)} (başlamış ve atlanan: {ctx.skipped_started})")
    lines += ["", "## Adımlar", ""]
    for s in stages:
        mark = {"tamam": "✓", "atlandı": "–", "hata": "✗"}[s.status]
        lines.append(f"- {mark} **{s.name}**: {s.note or s.status}")
    gaps = [s for s in stages if s.status != "tamam"]
    lines += ["", "## Eksik kalanlar", ""]
    if gaps:
        lines += [f"- {s.name} ({s.status}): {s.note}" for s in gaps]
    todo = [m for m in ctx.matches if not m.arastirma or m.arastirma["eksik"]]
    if todo:
        lines.append(f"- Web araştırması eksik maçlar ({len(todo)}/{len(ctx.matches)}): "
                     + ", ".join(f"{m.home} - {m.away}" + (f" ({len(m.arastirma['eksik'])} başlık)"
                                                           if m.arastirma.get("basliklar") else "")
                                 for m in todo[:20]) + (" ..." if len(todo) > 20 else "")
                     + f". {research_path(ctx).name} doldurulup komut tekrar çalıştırılmalı.")
    stale = stale_matches(ctx)
    if stale:
        lines.append(f"- Fiyatı {TAZE_FIYAT_SA:g} saatten eski maçlar ({len(stale)}/{len(ctx.matches)}): "
                     + ", ".join(f"{m.home} - {m.away}" for m in stale[:20]) + (" ..." if len(stale) > 20 else "")
                     + ". Olasılıklar eski fiyatla hesaplandı; `gh workflow run oran-tazele.yml` ile fiyatlar "
                     "yenilenip birkaç dakika sonra komut tekrar çalıştırılmalı.")
    if not gaps and not todo and not stale:
        lines.append("- Yok.")

    lines += ["", "## Nesine oranı keskin adil oranın üstünde kalan seçenekler", "",
              "Ölçüm bilgisidir, öneri değildir. Bu listenin canlı sonucu ileri kayıtta ölçülür "
              "(`reports/ileri_kayit/GENEL.md`); Nesine'nin marjı yüzünden beklenen getiri çoğunlukla eksidir.", ""]
    if any(s.name == "deger" and s.status == "tamam" for s in stages):
        if ctx.value_rows:
            for r in ctx.value_rows[:15]:
                k_not = {"tek_borsa_fiyati": " · ⚠ tek borsa",
                         "dogrulanmis_kaynak_yok": " · ⚠ kaynak konsensüsü doğrulanamadı"}.get(r.get("kaynak_kalite"), "")
                saat = f"{_utc(r['kickoff_utc']).astimezone(TSI):%H:%M} " if r.get("kickoff_utc") else ""
                lines.append(f"- {saat}{r['home']} - {r['away']}: {r['selection']} @ {r['nesine_odds']:.2f} (adil "
                             f"{r['fair_odds']:.2f}, avantaj %{100 * r['ev']:.1f}, {r['sharp_source']}{k_not})")
        else:
            lines.append("- Eşiği geçen seçenek yok.")
    else:
        lines.append("- Bülten oranı okunamadı; Nesine kıyası yok.")

    taban = _oran_tabani(ctx)
    ranked = confidence_rankings(ctx.matches, ctx.now, taban)
    lines += ["", "## En yüksek olasılıklı seçenekler (fiyat kontrolünden geçen, tüm uygun pazarlar)", "",
              f"Bu ve sonraki sıralamalarda Nesine oranı {taban:.2f} altındaki seçenekler gösterilmez "
              "(`--en-az-oran`). Süzgeç kârlılık göstergesi değildir: ölçülen hiçbir oran bandı kârlı değil.", ""]
    lines.extend(
        f"- {p['home']} - {p['away']}: {p['market']} @ {p['odds']:.2f} (olasılık %{100 * p['probability']:.2f})"
        for p in ranked["onayli_secimler"][:15]
    )
    if not ranked["onayli_secimler"]:
        lines.append("- Fiyat kontrolünden geçen seçenek yok.")
    if ranked["model_tahminleri"]:
        lines += ["", "## Yüksek olasılıklı model tahminleri (onay değil)", ""]
        lines.extend(
            f"- {p['home']} - {p['away']}: {p['market']} @ {p['odds']:.2f} (olasılık %{100 * p['probability']:.2f})"
            for p in ranked["model_tahminleri"][:15]
        )
    lines += ["", "## İlk ve Kapanış ortak karşılaştırma", "",
              "Aynı maç ve hedef; iki olasılıktan düşük olanına göre sıralı. Yarı Motoru kullanılmaz."]
    comparable = comparable_two_motors(ctx)
    strongest = strongest_shared_matches(comparable, en_az_oran=taban)
    lines += ["", "### Ortak onaylı maçlar (iki motorun düşük olasılığına göre sıralı)", ""]
    for row in strongest:
        ps = row["olasiliklar"]
        lines.append(f"- {row['home']} - {row['away']}: {row['market']} @ {row['odds']:.2f}; "
                     f"İlk %{100 * ps['ilk']:.2f} / Kapanış %{100 * ps['kapanis']:.2f}")
    if not strongest:
        lines.append("- Ortak onaylı seçenek yok.")
    model_shortlist = strongest_shared_matches(comparable, approved=False, en_az_oran=taban)
    if model_shortlist:
        lines += ["", "### En güçlü ortak model tahminleri (onay değil)", ""]
        for row in model_shortlist:
            ps = row["olasiliklar"]
            lines.append(f"- {row['home']} - {row['away']}: {row['market']} @ {row['odds']:.2f}; "
                         f"İlk %{100 * ps['ilk']:.2f} / Kapanış %{100 * ps['kapanis']:.2f}")
    lines += ["", "### Diğer karşılaştırma kayıtları (listeyi doldurmaz)", ""]
    for row in [r for r in comparable if r["odds"] >= taban and r not in strongest and r not in model_shortlist][:15]:
        ps = row["olasiliklar"]
        status = "Onaylı" if row["onayli"] else "Karşılaştırma, onay değil"
        lines.append(f"- {row['home']} - {row['away']}: {row['market']} @ {row['odds']:.2f}; "
                     f"İlk %{100 * ps['ilk']:.2f} / Kapanış %{100 * ps['kapanis']:.2f}; {status}")
    if not comparable:
        lines.append("- Aynı maç, pazar ve çizgide iki doğrulanabilir olasılık yok.")
    lines += ["", "## Maçlar", ""]
    for m in ctx.matches:
        lig = f" · {m.league}" if m.league else ""
        lines.append(f"### {m.title}{lig}")
        ou = f" · 2.5 Üst/Alt {m.ou25[0]:.2f} / {m.ou25[1]:.2f}" if m.ou25 else " · 2.5 fiyatı yok"
        if m.ou25 and not m.gol_taze(ctx.now):
            gol_yas = m.gol_yasi_h(ctx.now)
            ou += f" ({gol_yas:.1f} sa önce: ESKİ, gol pazarları yalnız bilgi)" if gol_yas is not None else " (zaman damgası yok)"
        fetched = f", {_utc(m.fetched_utc).astimezone(TSI):%H:%M} TSİ" if m.price_age_h(ctx.now) is not None else ", zaman damgası yok"
        report = report_match(m, ctx.now)
        issues = report["veri_kalitesi"]["fiyat_sorunlari"]
        if issues:
            lines.append("- Fiyat kontrolü · " + " · ".join(f"{k} {v}" for k, v in issues.items()))
        age = m.price_age_h(ctx.now)
        if age is not None and age > TAZE_FIYAT_SA:
            fetched += f", {age:.1f} sa önce: ESKİ"
        lines.append(f"- Keskin fiyat ({m.source}{fetched}): MS {m.x12[0]:.2f} / {m.x12[1]:.2f} / {m.x12[2]:.2f}{ou}")
        if m.kapanis:
            gol = "" if m.ou25 else " (2.5 fiyatı yok: gol pazarları gösterilmiyor)"
            lines.append(f"- Kapanış Motoru: {_market_row(m.kapanis, KAPANIS_SHOW)}{gol}")
            if any(k in m.kapanis for k in KOMBINE_SHOW):
                lines.append(f"- Kombine: {_market_row(m.kapanis, KOMBINE_SHOW)}")
        if m.yari:
            top = sorted(((k, v) for k, v in m.yari.items() if k.startswith("İY/MS")), key=lambda kv: -kv[1])
            lines.append(f"- Yarı Motoru: {_market_row(m.yari, YARI_SHOW)}")
            lines.append("- İY/MS: " + " · ".join(f"{k[6:]} {_pct(v)}" for k, v in top))
            if any(k in m.yari for k in GOL_SHOW):
                lines.append(f"- Gol (Yarı Motoru): {_market_row(m.yari, GOL_SHOW)}")
        if m.skorlar:
            lines.append(f"- Skor tahmini: {score_line(m.skorlar)}")
        if m.guven:
            lines.append("- Güven kademesi (değer onayı değildir): " + " · ".join(
                f"{g['secim']} {_pct(g['olasilik'])} → {g['kademe']}" for g in m.guven.values()))
        if m.sezon_sonu:
            z = m.sezon_sonu
            lines.append(f"- Sezon sonu (ligde en çok {z['kalan']} maç kaldı; piyasa bu maçlarda golü az fiyatlıyor): "
                         + " · ".join(f"{k} {_pct(z['once'][k])} → {_pct(z['sonra'][k])}" for k in z["once"]))
        if m.beraberlik:
            b = m.beraberlik
            lines.append(f"- Beraberlik kademesi: {b['kademe']} (MS X {_pct(b['olasilik'])}; geçmiş maçlarda en yüksek "
                         f"%{round(100 * b['dilim'])} dilim, bu dilimde beraberlik {_pct(b['gecmis_gercek'])}; "
                         "değer onayı değildir)")
        bag = (m.arastirma or {}).get("baglam") or {}
        if bag.get("onizleme"):
            o = bag["onizleme"]
            lines.append(f"- Bağlam düzeltmesi önizlemesi (deney, olasılığı değiştirmez): MS {_pct(o['MS 1'])} / "
                         f"{_pct(o['MS X'])} / {_pct(o['MS 2'])}, risk {bag['risk']}"
                         + (" · PAS" if bag.get("pas") else ""))
        if m.korner_kart:
            expected = ", ".join(f"{name.lower()} {m.korner_kart[name]:.1f}"
                                 for name in ("Beklenen korner", "Beklenen kart") if name in m.korner_kart)
            markets = _market_row(m.korner_kart, KORNER_SHOW)
            details = " · ".join(x for x in (expected, markets) if x)
            lines.append(f"- Korner/kart (Model tahmini): {details or 'ayrıntı yok'}")
            if m.korner_kart_hakem:
                hk = m.korner_kart_hakem
                lines.append(f"- Hakem: {hk['hakem']} (kart çarpanı ×{hk['kart_carpani']:.2f}, Model tahmini)")
        if m.oran_kaymasi:
            sig = ", ".join(f"{k}: {v['sinyal']}" for k, v in m.oran_kaymasi.items() if v["sinyal"] != "nötr")
            lines.append(f"- Oran kayması: {sig or 'belirgin sinyal yok'}")
        for side, team in (("ev", m.home), ("dep", m.away)):
            e = m.eksikler.get(side)
            if not e:
                continue
            body = "; ".join(e["liste"]) if e["liste"] else "yok"
            lines.append(f"- FPL eksikleri {team}{' ⚠ kritik' if e['kritik'] else ''}: {body}")
        r = m.arastirma
        if r.get("basliklar"):
            found = sum(1 for t in r["basliklar"].values() if t.strip().lower() != BULUNAMADI)
            lines.append(f"- Araştırma ({len(ARASTIRMA_BASLIKLARI)} başlığın {found} tanesinde bilgi bulundu):")
            for k, text in r["basliklar"].items():
                lines.append(f"  - {ARASTIRMA_BASLIKLARI[k][0]}: {text}")
            if r["eksik"]:
                lines.append("  - Araştırılmadı: " + ", ".join(ARASTIRMA_BASLIKLARI[k][0] for k in r["eksik"]))
        else:
            lines.append("- Araştırma: yapılmadı")
        if r.get("pazar_incelemesi"):
            lines.append(f"- Pazar incelemesi ({len(r['pazar_incelemesi'])}/{len(ARASTIRMA_PAZAR_AILELERI)}):")
            for key, value in r["pazar_incelemesi"].items():
                lines.append(f"  - {ARASTIRMA_PAZAR_AILELERI[int(key) - 1]}: {value}")
        if r.get("yorum"):
            lines.append(f"- Araştırma yorumu: {r['yorum']}")
        if r.get("kaynaklar"):
            lines.append("- Kaynaklar: " + "; ".join(r["kaynaklar"]))
        if m.nesine or m.nesine_yari:
            if m.nesine:
                offers = " · ".join(f"{k} {v:.2f}" for k, v in m.nesine.items())
                lines.append(f"- Nesine: {offers}")
            if m.nesine_yari:
                iy_offers = " · ".join(f"{k} {v:.2f}" for k, v in list(m.nesine_yari.items())[:6])
                lines.append(f"- Nesine İY/MS: {iy_offers}")
            likeliest, value = m.tercih.get("en_olasi"), report["onayli_secimler"]
            if issues:
                likeliest = None
            if m.elenen:
                lines.append("- Listeden çıkarılan: " + "; ".join(f"{e['secim']} ({e['neden']})" for e in m.elenen))
            if m.elenen and not m.tercih:
                lines.append("- Fiyat eski: Nesine kıyası yapılmadı.")
            elif value:
                lines.append("- Adil oranın üstündeki Nesine seçenekleri (öneri değil): " + "; ".join(
                    f"{p['market']} @ {p['odds']:.2f} (olasılık {_pct(p['probability'])}, avantaj "
                    f"%{100 * p['edge']:.1f})" for p in value))
                if report["konsensus_kapisi"].get("neden") == "tek_borsa_fiyati":
                    lines.append("- Kaynak kapısı: tek borsa kaynağı veya doğrulanmamış iki-borsa uyumu "
                                 "(1X2 tanısı; onay durumunu değiştirmez).")
            elif issues:
                lines.append("- Fiyat kontrolü geçmedi: Nesine kıyası yapılmadı.")
            elif likeliest:
                lines.append(f"- Adil oranın üstünde Nesine seçeneği yok. En olası "
                             f"seçenek: {likeliest['market']} @ {likeliest['odds']:.2f} "
                             f"({_pct(likeliest['probability'])}, beklenen getiri %{100 * likeliest['edge']:.1f})")
            else:
                lines.append("- Gerçek oranla seçenek yok.")
        else:
            lines.append("- Nesine: bülten oranı yok.")
        if m.model_adaylari:
            lines.append("- Ek pazar adayları (Model tahmini, çoklu büro doğrulaması yok): " + "; ".join(
                f"{p['market']} @ {p['odds']:.2f} ({_pct(p['probability'])}, avantaj %{100 * p['edge']:.1f})"
                for p in m.model_adaylari))
        for n in m.notlar:
            lines.append(f"- Not: {n}")
        lines.append("")
    ilk_motor = ctx.extra.get("ilk_motor_maclar") or []
    if ilk_motor:
        lines += ["## İlk Motor • Nesine (karşılaştırma, bahis onayı değildir)", ""]
        for row in ilk_motor:
            lig = f" · {row['league']}" if row.get("league") else ""
            if row.get("eski_arsiv"):
                lig += f" • eski arşiv ({row['son_veri']}), uzlaşma dışı"
            elif (ctx.day - dt.date.fromisoformat(row["son_veri"])).days > 30:
                lig += f" • arşivdeki son maç {row['son_veri']}"
            probs = _market_row(row.get("olasiliklar") or {}, ("MS 1", "MS X", "MS 2", "2.5 Üst", "KG Var"))
            nes = " · ".join(f"{k} {v:.2f}" for k, v in (row.get("nesine") or {}).items())
            lines.append(f"- {row['baslama_tsi']} {row['home']} - {row['away']}{lig}: {probs} | Nesine: {nes}")
            for market, pair in row.get("karsilastirma", {}).items():
                lines.append(f"  - {market} • İlk {pair['ilk']} / Kapanış {pair['kapanis']} ({pair['durum']})")
            if row.get("yari_ayri"):
                lines.append("  - Yarı • ayrı hedef, bağımsız oy sayılmaz")
        lines.append("")
    for row in ctx.extra.get("ilk_motor_atlanan", []):
        lines.append(f"- Atlandı • {row['home']} – {row['away']} • {row['neden']}")
    lines.append("Olasılıklar garanti değildir; bahis tavsiyesi değildir. Fiyatları maçtan önce yeniden kontrol et.")
    return "\n".join(lines) + "\n"


def st_rapor(ctx: Ctx, stages: list[Stage]) -> Path:
    out = out_dir(ctx)
    out.mkdir(parents=True, exist_ok=True)
    if "ilk_bulten" in ctx.extra:
        from dataclasses import replace
        from ileri_kayit import _pair_bulten
        bulletin = [b for b in ctx.extra["ilk_bulten"] if not excluded(b) and
                    any(b.get(k) for k in ("odds", "ek_odds", "yari_odds"))]
        ctx = replace(ctx, matches=[m for m in ctx.matches if _pair_bulten(
            {"home": m.home, "away": m.away, "kickoff_utc": m.kickoff_utc, "x12": m.x12}, bulletin)])
    if ctx.matches or ctx.extra.get("bulten"):
        rpath = research_path(ctx)
        old = None
        if rpath.exists():
            try:
                old = json.loads(rpath.read_text(encoding="utf-8"))
            except ValueError:  # bozuk dosyanın üstüne yazma; raporda adım hatası zaten görünür
                old = False
        if old is not False:
            tpl = research_template(ctx, old)
            if tpl != old and (old is not None or tpl["maclar"]):
                rpath.parent.mkdir(parents=True, exist_ok=True)
                rpath.write_text(json.dumps(tpl, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "rapor.md").write_text(render(ctx, stages), encoding="utf-8")
    comparable = comparable_two_motors(ctx)
    payload = {"tarih": ctx.day.isoformat(), "hazirlanma_utc": ctx.now.isoformat(timespec="seconds"),
               "fiyat_dosyasi": ctx.refs_meta, "adimlar": [asdict(s) for s in stages],
               "deger_listesi": ctx.value_rows,
               "olasilik_siralama": confidence_rankings(ctx.matches, ctx.now, _oran_tabani(ctx)),
               "ilk_kapanis_ortak_karsilastirma": comparable,
               "en_guclu_ortak_maclar": strongest_shared_matches(comparable, en_az_oran=_oran_tabani(ctx)),
               "en_guclu_ortak_model_tahminleri": strongest_shared_matches(comparable, approved=False, en_az_oran=_oran_tabani(ctx)),
               "maclar": [report_match(m, ctx.now) for m in ctx.matches],
               "ilk_motor_atlanan": ctx.extra.get("ilk_motor_atlanan", []),
               "ilk_motor_maclar": ctx.extra.get("ilk_motor_maclar") or []}
    (out / "rapor.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return out / "rapor.md"


STAGES: list[tuple[str, Callable[[Ctx], str]]] = [
    ("guncelle", st_guncelle), ("mac_listesi", st_mac_listesi), ("sakatlar", st_sakatlar),
    ("kapanis", st_kapanis), ("yari", st_yari), ("sezon_sonu", st_sezon_sonu),
    ("deger", st_deger), ("ilk_motor", st_ilk_motor),
    ("oran_kaymasi", st_oran_kaymasi), ("korner_kart", st_korner_kart), ("oto_arastirma", st_oto_arastirma),
    ("arastirma", st_arastirma), ("guven", st_guven), ("beraberlik", st_beraberlik), ("eleme", st_eleme), ("tam_dosya", st_tam_dosya),
]


def run_stages(ctx: Ctx, stages=STAGES, log=print) -> list[Stage]:
    done: list[Stage] = []
    for name, fn in stages:
        if name in ctx.args.atla:
            done.append(Stage(name, "atlandı", "--atla ile kapatıldı"))
            continue
        t = time.monotonic()
        try:
            note, status = fn(ctx) or "", "tamam"
        except Skip as exc:
            note, status = str(exc), "atlandı"
        except Exception as exc:  # noqa: BLE001 - bir adım düşerse diğerleri çalışmaya devam eder
            note, status = f"{type(exc).__name__}: {str(exc)[:240]}", "hata"
            traceback.print_exc(file=sys.stderr)
        done.append(Stage(name, status, note, round(time.monotonic() - t, 1)))
        log(f"[{status:7}] {name}: {note}")
    return done


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tarih", help="YYYY-MM-DD, TSİ (varsayılan bugün)")
    ap.add_argument("--arastirma", type=Path, help="araştırma dosyası (varsayılan <rapor klasörü>/arastirma.json)")
    ap.add_argument("--bulten", type=Path, help="kayıtlı Nesine bülten JSON'u (verilmezse indirilir)")
    ap.add_argument("--referans", default=str(REFS))
    ap.add_argument("--git-yok", action="store_true", help="git pull yapma")
    ap.add_argument("--oran-tazele", type=float, default=0, metavar="SAAT",
                    help="yerelde fetch_global_odds --light SAAT çalıştır (Türkiye'den kaynaklar kapalı olabilir)")
    ap.add_argument("--tam-dosya", type=int, default=0, metavar="N", help="ilk N maç için tam maç dosyası")
    ap.add_argument("--en-fazla", type=int, default=0, help="en fazla bu kadar maç (0 = hepsi)")
    ap.add_argument("--en-az-oran", type=float, default=EN_AZ_ORAN,
                    help="olasılık sıralamalarında gösterilecek en düşük Nesine oranı (varsayılan %(default)s; 1 = süzme)")
    ap.add_argument("--atla", nargs="*", default=[], choices=[n for n, _ in STAGES], help="atlanacak adımlar")
    ap.add_argument("--cikti", help="rapor klasörü (varsayılan tahminler/gunluk/<tarih>)")
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    now = dt.datetime.now(dt.timezone.utc)
    day = dt.date.fromisoformat(args.tarih) if args.tarih else now.astimezone(TSI).date()
    ctx = Ctx(args=args, now=now, day=day)
    stages = run_stages(ctx)
    try:
        path = st_rapor(ctx, stages)
    except Exception as exc:  # noqa: BLE001
        print(f"Rapor yazılamadı: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    bad = [s.name for s in stages if s.status == "hata"]
    rel = (lambda x: x.relative_to(ROOT) if x.is_relative_to(ROOT) else x)
    print(f"\nRapor: {rel(path)}" + (f" · eksik adım: {', '.join(bad)}" if bad else ""))
    todo = sum(1 for m in ctx.matches if not m.arastirma or m.arastirma["eksik"])
    if todo:
        print(f"Web araştırması bekleyen maç: {todo}/{len(ctx.matches)} → {rel(research_path(ctx))} doldurulup "
              "komut tekrar çalıştırılmalı (AGENTS.md).")
    if bad:  # rapor yazıldı ama bir adım düştü: başarılı görünmesin
        print(f"::error title=gunun-maclari::hata veren adım: {', '.join(bad)}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
