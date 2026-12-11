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
  3. sakatlar       repodaki son sakat/cezalı kayıtları (Transfermarkt dosyaları + Premier Lig için FPL); yalnız ön bilgi
  4. kapanis        Kapanış Motoru: tam maç pazarları
  5. yari           Yarı Motoru: İY, İY/MS, iki yarıda KG
  6. deger          Nesine bülteni: keskin adil orana göre değerli seçimler ve maç başına tercih
  7. oran_kaymasi   oran kayması sinyali (yalnız Bet365 fiyatı olan maçlar)
  8. korner_kart    piyasa bilgili korner/kart modeli (Model tahmini)
  9. kadro_haber    doğrulanmış yeni sakat/cezalı haberleri
 10. arastirma      arastirma.json'daki web araştırmasını maçlara bağlar; boş başlıkları sayar
 11. eleme          fiyatı eski maçın tercihini ve araştırmanın ters düştüğü seçimleri çıkarır
 12. tam_dosya      --tam-dosya N ve API_FOOTBALL_KEY varsa ilk N maç için tam maç dosyası (scripts/tam_analiz.py)
 13. rapor          rapor.md + rapor.json; arastirma.json yoksa ya da yeni maç varsa şablonu yazar/tamamlar

Skor tahmini (5. adımda): Yarı Motoru'nun skor tablosundan (Kapanış Motoru tablosu + skor hücresi düzeltmesi) en olası
3 maç sonu, 2 ilk yarı ve 2 ikinci yarı skoru. 2.5 fiyatı olmayan maçta gol sayısı MS fiyatındaki beraberlik oranından
türetilir (kapanis_motoru.implied_over25); skorlar yazılır ama "düşük güven" diye işaretlenir.

Tercih eleme (araştırmadan sonra): fiyatı TAZE_FIYAT_SA'dan eski maçta tercih verilmez (değer listesine de girmez);
araştırma kaydının ``celisen_secimler`` alanında yazılı seçim ("hepsi" ise maçın tüm seçimleri) tercih ve değer
listesinden çıkarılır. Neden: 11 Aralık'ta sabahki eski fiyatla ve araştırmanın ters düştüğü bir seçim listede kaldı.

Fiyat tazeliği: fiyatlar GitHub Actions'ta oran-tazele işiyle (yarım saatte bir) yenilenir. Fiyatı TAZE_FIYAT_SA'dan eski
maçlar raporda işaretlenir; yenilemek için ``gh workflow run oran-tazele.yml`` çalıştırılıp birkaç dakika sonra komut
tekrarlanır.

Rapordaki hiçbir olasılık garanti değildir; bahis tavsiyesi değildir. Tercih yalnız gerçek bülten oranıyla verilir.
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

TSI = dt.timezone(dt.timedelta(hours=3))
REFS = ROOT / "data" / "global_odds" / "latest" / "references.json"
OUT_ROOT = ROOT / "tahminler" / "gunluk"
MIN_ODDS = 1.30
SAME_MATCH_SIM = 0.80
SAME_MATCH_GAP_H = 3.0
STALE_PRICE_H = 6.0  # fiyat dosyasının tamamı bundan eskiyse Actions bozuk olabilir
TAZE_FIYAT_SA = 2.0  # maçın fiyatı bundan eskiyse raporda "eski fiyat" uyarısı
SKOR_MS_N, SKOR_YARI_N = 3, 2
FD_CODE = re.compile(r"^(?:[A-Z]{1,3}\d{0,2}|[A-Z]{3})$")  # football-data lig kodu: E0, SP1, T1, ARG ...

KAPANIS_SHOW = ("MS 1", "MS X", "MS 2", "2.5 Üst", "2.5 Alt", "3.5 Üst", "KG Var", "KG Yok", "Ev 1.5 Üst",
                "Dep 1.5 Üst")
YARI_SHOW = ("İY 1", "İY X", "İY 2", "İY 1.5 Üst", "2Y 1.5 Üst", "İki Yarıda KG Var")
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
    "haberler": ("Diğer haberler", "iç karışıklık, maaş sorunu, transfer, özel durumlar"),
}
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
    kapanis: dict[str, float] = field(default_factory=dict)
    yari: dict[str, float] = field(default_factory=dict)
    korner_kart: dict[str, float] = field(default_factory=dict)
    oran_kaymasi: dict[str, Any] = field(default_factory=dict)
    eksikler: dict[str, Any] = field(default_factory=dict)
    kadro_haber: list[dict] = field(default_factory=list)
    nesine: dict[str, float] = field(default_factory=dict)
    tercih: dict[str, Any] = field(default_factory=dict)
    skorlar: dict[str, Any] = field(default_factory=dict)
    arastirma: dict[str, Any] = field(default_factory=dict)
    nesine_ad: list[str] = field(default_factory=list)  # bültendeki ev, dep adı (değer listesiyle eşleşme için)
    elenen: list[dict[str, str]] = field(default_factory=list)  # tercihten çıkarılan seçimler ve nedeni
    notlar: list[str] = field(default_factory=list)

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
            return max(0.0, (now - _utc(self.fetched_utc)).total_seconds() / 3600)
        except (TypeError, ValueError):
            return None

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
    no_absence_teams: list[str] = field(default_factory=list)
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


def _ou25(ref: dict) -> list[float] | None:
    ou = ref.get("ou")
    if isinstance(ou, list) and len(ou) == 2 and ou[0] == 2.5 and _valid(ou[1], 2):
        return [float(x) for x in ou[1]]
    return None


def _rank(ref: dict) -> tuple:
    s = str(ref.get("source") or "").lower()
    src = 0 if "pinnacle" in s else 1 if ("betfair" in s or "borsa" in s) else 2
    return (src, _ou25(ref) is None, -int(ref.get("n_books") or 0))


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
        if r.returncode != 0:
            raise RuntimeError(f"git pull başarısız: {(r.stderr or r.stdout).strip()[:300]}")
        notes.append("git pull tamam")
    if ctx.args.oran_tazele:
        r = _run([sys.executable, "scripts/fetch_global_odds.py", "--light", str(ctx.args.oran_tazele)])
        if r.returncode != 0:
            raise RuntimeError("yerel fiyat çekimi başarısız (Türkiye'den kaynaklar kapalı olabilir; "
                               f"Actions verisi kullanılıyor): {(r.stderr or r.stdout).strip()[-300:]}")
        notes.append(f"yerel hafif fiyat çekimi tamam ({ctx.args.oran_tazele} sa)")
    return "; ".join(notes)


def _tokens(name: str) -> set[str]:
    from quantfoot.data.match_dossier import _norm

    return {t for t in _norm(name).split() if len(t) >= 3}


def same_match(a: dict, b: dict) -> bool:
    """İki fiyat satırı aynı maç mı? İki taraf da benzer adlıysa evet. Başlama saati aynıysa (±5 dk) bir tarafın
    benzer olması ve öbür tarafın ortak bir kelime taşıması yeter ("NAC" / "NAC Breda", "Admira Wacker" /
    "FC Flyeralarm Admira")."""
    from quantfoot.data.match_dossier import name_similarity

    gap_h = abs((_utc(a["kickoff_utc"]) - _utc(b["kickoff_utc"])).total_seconds()) / 3600
    if gap_h > SAME_MATCH_GAP_H:
        return False
    sh = name_similarity(str(a["home"]), str(b["home"]))
    sa = name_similarity(str(a["away"]), str(b["away"]))
    if min(sh, sa) >= SAME_MATCH_SIM:
        return True
    if gap_h > 5 / 60 or max(sh, sa) < SAME_MATCH_SIM:
        return False
    weak = ("home", "away")[sh >= SAME_MATCH_SIM]
    ta, tb = _tokens(str(a[weak])), _tokens(str(b[weak]))
    return bool(ta & tb) or (not ta or not tb) and str(a[weak]).split()[0].lower() == str(b[weak]).split()[0].lower()


def group_references(refs: list[dict]) -> list[list[dict]]:
    """Aynı maçın farklı kaynaklardaki fiyatlarını bir araya toplar (ad benzerliği + başlama saati)."""
    groups: list[list[dict]] = []
    for ref in sorted(refs, key=_rank):
        for g in groups:
            head = g[0]
            if same_match(head, ref):
                g.append(ref)
                break
        else:
            groups.append([ref])
    return groups


def st_mac_listesi(ctx: Ctx) -> str:
    data = json.loads(Path(ctx.args.referans).read_text(encoding="utf-8"))
    ctx.refs_meta = {"generated_utc": data.get("generated_utc"), "full_utc": data.get("full_utc")}
    day_refs = []
    for ref in data.get("references") or []:
        try:
            ko = _utc(ref["kickoff_utc"])
        except (KeyError, ValueError, TypeError):
            continue
        if ko.astimezone(TSI).date() != ctx.day or not _valid(ref.get("x12"), 3):
            continue
        if ko <= ctx.now:
            ctx.skipped_started += 1
            continue
        day_refs.append(ref)
    for g in group_references(day_refs):
        head = g[0]
        ou = next((_ou25(r) for r in g if _ou25(r)), None)
        league = next((_fd_league(r.get("league")) for r in g if _fd_league(r.get("league"))), None)
        books = next((r.get("books_x12") for r in g if r.get("books_x12")), {}) or {}
        ctx.matches.append(Match(
            home=str(head["home"]), away=str(head["away"]), kickoff_utc=str(head["kickoff_utc"]), league=league,
            source=str(head.get("source") or "?"), x12=[float(x) for x in head["x12"]], ou25=ou, books_x12=books,
            fetched_utc=head.get("fetched_utc"), sources=sorted({str(r.get("source")) for r in g})))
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
        if age is None or age > TAZE_FIYAT_SA:
            out.append(m)
    return out


def _kayit_yasi(e: dict) -> str:
    """36 saatten eski Transfermarkt kaydının yaşı: ", 3 gün önce alındı, cezalılar eski olduğu için yok"."""
    h = e.get("kayit_saat")
    if h is None or h <= 36:
        return ""
    yas = f"{h / 24:.0f} gün" if h >= 48 else f"{h:.0f} saat"
    return f", {yas} önce alındı" + (", cezalılar eski olduğu için yok" if e.get("ceza_eski") else "")


def _absence_line(x: dict) -> str:
    imp = x.get("importance") or "UNKNOWN"
    tag = "" if imp == "UNKNOWN" else f" [{imp}]"
    why = f" ({x['reason']})" if x.get("reason") else ""
    return f"{x.get('name')}{tag}{why}"


def best_team(name: str, names: dict[str, Any], min_sim: float = SAME_MATCH_SIM) -> str | None:
    """En benzer kulüp adı. ``match_dossier.name_similarity`` kullanılır: "Al-Salt SC" ile "Real Salt Lake" gibi tek
    ortak kelimeli farklı kulüpleri reddeder; kadın/altyapı takımlarını ana takımla eşleştirmez."""
    from quantfoot.data.match_dossier import name_similarity

    if name in names:
        return name
    best, score = None, 0.0
    for n in names:
        s = name_similarity(name, n)
        if s > score:
            best, score = n, s
    return best if score >= min_sim else None


def match_tm_clubs(home: str, away: str, tm: dict[str, dict]) -> dict[str, str | None]:
    """Maçın iki takımı için Transfermarkt kulübü. Önce sıkı ad eşleşmesi (``best_team``); Türkçe/yerel yazım
    farkı için ("Legia Warszawa" / "Legia Varşova") gevşek eşleşme ancak öbür takım sıkı eşleşmiş ve iki kulüp
    aynı ligdeyse kabul edilir ("Fortuna Düsseldorf" -> "Fortuna Sittard" gibi yanlış eşleşmeleri önler)."""
    from quantfoot.data import free_absences as fa

    strict = {"ev": best_team(home, tm), "dep": best_team(away, tm)}
    out = dict(strict)
    for side, team, other in (("ev", home, "dep"), ("dep", away, "ev")):
        if out[side] or not strict[other]:
            continue
        loose = fa._match_key(team, tm)
        if loose and tm[loose].get("league_code") == tm[strict[other]].get("league_code"):
            out[side] = loose
    return out


def st_sakatlar(ctx: Ctx) -> str:
    _need_matches(ctx)
    from quantfoot.data import free_absences as fa

    tm = fa.tm_cache_records(max_age_h=ctx.args.sakat_saat, susp_max_age_h=ctx.args.ceza_saat)
    eski = sum(1 for r in tm.values() if r.get("ceza_eski"))
    notes = [f"Transfermarkt: son {ctx.args.sakat_saat:g} saatte {len(tm)} kulüp"
             + (f" ({eski} kulübün kaydı {ctx.args.ceza_saat:g} saatten eski, cezalılar gösterilmiyor)" if eski else "")]
    fpl: dict[str, dict] = {}
    try:  # Premier Lig: resmî FPL verisi ücretsiz ve anahtarsız
        fpl = fa.fetch_fpl()
        notes.append(f"FPL: {len(fpl)} kulüp")
    except Exception as exc:  # noqa: BLE001 - ağ yoksa Transfermarkt ile devam
        notes.append(f"FPL okunamadı ({type(exc).__name__})")
    missing: list[str] = []
    for m in ctx.matches:
        tm_keys = match_tm_clubs(m.home, m.away, tm)
        for side, team in (("ev", m.home), ("dep", m.away)):
            recs = [tm[k] for k in [tm_keys[side]] if k]
            if fpl and (key := best_team(team, fpl)):
                recs.append(fpl[key])
            if not recs:
                m.eksikler[side] = None
                missing.append(team)
                continue
            rec = fa.merge_records(*recs) or recs[0]
            items = [{**x, "durum": "sakat"} for x in rec.get("injuries") or []]
            items += [{**x, "durum": "cezalı"} for x in rec.get("suspensions") or []]
            m.eksikler[side] = {
                "kaynak": ", ".join(sorted({str(r.get("source")) for r in recs})),
                "liste": [f"{_absence_line(x)} – {x['durum']}" for x in items],
                "kritik": bool(rec.get("gk1_out") or rec.get("top_scorer_out")),
                "kayit_saat": max((float(r["kayit_saat"]) for r in recs if r.get("kayit_saat") is not None),
                                  default=None),
                "ceza_eski": any(r.get("ceza_eski") for r in recs),
            }
    ctx.no_absence_teams = missing
    notes.append(f"verisi olmayan takım: {len(missing)}")
    return "; ".join(notes)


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
            n += 1
            no_ou += m.ou25 is None
        except ValueError as exc:
            m.notlar.append(f"Kapanış Motoru: {exc}")
    return f"{n} maç (2.5 fiyatı olmayan {no_ou}: yalnız MS; gol pazarları gösterilmez)"


def st_yari(ctx: Ctx) -> str:
    _need_matches(ctx)
    from quantfoot.models import yari_motoru as ym

    params = ym.load_params()
    n = low = 0
    for m in ctx.matches:
        try:
            grid = ym.score_grid(m.x12, m.ou25, params)
            half = ym.half_markets(ym.joint(grid, params.table(m.league)))
        except ValueError as exc:
            m.notlar.append(f"Yarı Motoru: {exc}")
            continue
        m.yari = _result_only(half, m.ou25)
        m.skorlar = score_predictions(grid, half, has_goal_price=m.ou25 is not None)
        n += 1
        low += m.ou25 is None
    note = f"{n} maç; skor tahmini {n} maç"
    return note + (f" (2.5 fiyatı olmayan {low} maçta düşük güven)" if low else "")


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
    """Raporun skor satırı: maç sonu (3), ilk yarı (2), ikinci yarı (2). 2.5 fiyatı yoksa gol sayısı motorun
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
    _need_matches(ctx)
    from quantfoot.data.match_dossier import name_similarity
    from quantfoot.markets import nesine_deger as nd
    from quantfoot.models.kapanis_motoru import select_picks

    if ctx.args.bulten:
        payload = json.loads(Path(ctx.args.bulten).read_text(encoding="utf-8"))
        origin = f"kayıtlı bülten {ctx.args.bulten}"
    else:
        payload = nd.fetch_prebulten()  # RuntimeError: rapora "hata" olarak geçer
        origin = "Nesine canlı bülten"
    bulten = nd.parse_prebulten(payload)
    refs = nd.load_references(ctx.args.referans)
    from quantfoot.evaluation.lig_karnesi import dislanan_ligler

    # Değer listesi yalnız taze keskin fiyatla: eski fiyat maça kadar kaçabilir (11 Ara: MS 1 1,95 -> 2,91).
    ctx.value_rows = nd.value_bets(bulten, refs, now=ctx.now, dislanan=dislanan_ligler(), max_age_h=TAZE_FIYAT_SA)
    paired = 0
    for m in ctx.matches:
        best, score = None, 0.0
        for b in bulten:
            if b.get("kickoff_utc") and abs((_utc(b["kickoff_utc"]) - m.ko).total_seconds()) > 3 * 3600:
                continue
            s = min(name_similarity(m.home, str(b.get("home") or "")), name_similarity(m.away, str(b.get("away") or "")))
            if s > score:
                best, score = b, s
        if best is None or score < nd.MIN_NAME_SCORE:
            continue
        paired += 1
        m.nesine_ad = [str(best.get("home") or ""), str(best.get("away") or "")]
        m.nesine = {NESINE_TO_MOTOR[k]: v for k, v in (best.get("odds") or {}).items() if k in NESINE_TO_MOTOR}
        if m.kapanis and m.nesine:
            picks = select_picks(m.kapanis, m.nesine, min_odds=MIN_ODDS)
            m.tercih = {"en_guvenli": asdict(picks["en_guvenli"]) if picks["en_guvenli"] else None,
                        "degerli": [asdict(p) for p in picks["degerli"]]}
    return f"{origin}: {len(bulten)} maç, günün maçlarıyla eşleşen {paired}, değerli seçim {len(ctx.value_rows)}"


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

    from quantfoot.markets import korner_kart_piyasa as kk

    df = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"])
    d = kk.prepare(df[df.MatchDate >= "2018-07-01"].dropna(subset=["FTHome"]))
    state = kk.team_state(d)
    last_div = dict(zip(d.HomeTeam, d.Division)) | dict(zip(d.AwayTeam, d.Division))
    model = kk.load()
    n, unknown = 0, 0
    for m in ctx.matches:
        h = best_team(m.home, state["teams"])
        a = best_team(m.away, state["teams"])
        if not h or not a:
            unknown += 1
            continue
        div = m.league or last_div.get(h)
        row = kk.live_row(state, h, a, div, m.x12, m.ou25)
        probs = model.line_probs(row).iloc[0].to_dict()
        m.korner_kart = {k: float(v) for k, v in probs.items()}
        n += 1
    return f"{n} maç (arşivde takımı bulunmayan {unknown})"


def st_kadro_haber(ctx: Ctx) -> str:
    _need_matches(ctx)
    from quantfoot.data.match_dossier import name_similarity

    kh = _load_script("kadro_haber")
    signals, _notes = kh.run(ctx.now, 36.0, 72.0)
    hit = 0
    for s in signals:
        home, _, away = s.match.partition(" - ")
        for m in ctx.matches:
            if min(name_similarity(home, m.home), name_similarity(away, m.away)) >= SAME_MATCH_SIM:
                m.kadro_haber.append({"secim": s.selection, "fiyat": s.price_prob, "haberle": s.news_prob,
                                      "en_az_oran": s.min_odds, "durum": s.status, "haber": s.news})
                hit += 1
    return f"{len(signals)} sinyal, günün maçlarına düşen {hit}"


# ---------------------------------------------------------------------------------------------------- araştırma
def out_dir(ctx: Ctx) -> Path:
    return Path(ctx.args.cikti) if ctx.args.cikti else OUT_ROOT / ctx.day.isoformat()


def research_path(ctx: Ctx) -> Path:
    return Path(ctx.args.arastirma) if getattr(ctx.args, "arastirma", None) else out_dir(ctx) / "arastirma.json"


def _filled(value: Any) -> bool:
    return bool(str(value or "").strip())


def find_research(m: Match, entries: list[dict]) -> dict | None:
    """Maçın araştırma kaydı: önce kimlik (saat + takımlar), yoksa iki takım adı benzerliği (yazım farkı için)."""
    from quantfoot.data.match_dossier import name_similarity

    for e in entries:
        if e.get("id") == m.key:
            return e
    for e in entries:
        home, _, away = str(e.get("mac") or "").partition(" - ")
        if home and away and min(name_similarity(home, m.home), name_similarity(away, m.away)) >= SAME_MATCH_SIM:
            return e
    return None


def st_arastirma(ctx: Ctx) -> str:
    _need_matches(ctx)
    path = research_path(ctx)
    if not path.exists():
        raise Skip(f"{path.name} yok; şablon rapordan sonra yazılır, web araştırmasıyla doldurulmalı (AGENTS.md)")
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = [e for e in data.get("maclar") or [] if isinstance(e, dict)]
    full = partial = empty = 0
    for m in ctx.matches:
        e = find_research(m, entries)
        found = (e or {}).get("arastirma") or {}
        filled = {k: str(found[k]).strip() for k in ARASTIRMA_BASLIKLARI if _filled(found.get(k))}
        m.arastirma = {"basliklar": filled,
                       "eksik": [k for k in ARASTIRMA_BASLIKLARI if k not in filled],
                       "yorum": str((e or {}).get("yorum") or "").strip(),
                       "kaynaklar": [str(x) for x in (e or {}).get("kaynaklar") or [] if _filled(x)],
                       "celisen": celisen_secimler(e)}
        if not filled:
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
    """arastirma.json şablonu. Var olan kayıtlar (doldurulmuş araştırma) korunur; yalnız yeni maçlar eklenir."""
    old_entries = [e for e in (old or {}).get("maclar") or [] if isinstance(e, dict)]
    entries = list(old_entries)
    for m in ctx.matches:
        if find_research(m, old_entries):
            continue
        motor = _market_row(m.kapanis, ("MS 1", "MS X", "MS 2", "2.5 Üst", "KG Var")) if m.kapanis else ""
        entries.append({
            "id": m.key, "mac": f"{m.home} - {m.away}", "baslama_tsi": f"{m.ko.astimezone(TSI):%d.%m %H:%M}",
            "lig": m.league or "", "motor": motor,
            "arastirma": {k: "" for k in ARASTIRMA_BASLIKLARI},
            "yorum": "", "celisen_secimler": [], "kaynaklar": [],
        })
    return {
        "tarih": ctx.day.isoformat(),
        "nasil": ("Her maçın her başlığını kendi web arama/okuma aracınla araştır ve kısa, somut yaz (sayı, tarih, "
                  "isim). Bulamadığına \"bulunamadı\" yaz; asla uydurma. Kaynakları 'site - sayfa adresi - tarih' "
                  "olarak ekle. 'yorum': araştırma motorun olasılıklarını destekliyor mu, hangi yöne çekiyor. "
                  "'celisen_secimler': araştırmanın açıkça ters düştüğü seçimler (ör. [\"MS 1\"], [\"2.5 Üst\"]; "
                  "maçın tamamıysa [\"hepsi\"]); bunlar tercihten çıkarılır. Destekliyor ya da belirsizse boş bırak. "
                  "Sonra komutu tekrar çalıştır; rapor araştırmayla birleşir."),
        "basliklar": {k: f"{label}: {hint}" for k, (label, hint) in ARASTIRMA_BASLIKLARI.items()},
        "maclar": entries,
    }


HEPSI = {"hepsi", "tümü", "tumu", "tum", "tüm", "all"}


def _secim_anahtari(name: Any) -> str:
    """Seçim adını karşılaştırmak için sadeleştirir: "2,5 Üst" -> "2.5 üst", " ms  1 " -> "ms 1"."""
    return " ".join(str(name or "").replace(",", ".").lower().split())


def celisen_secimler(entry: dict | None) -> list[str]:
    """Araştırma kaydının ``celisen_secimler`` alanı (liste ya da virgüllü metin); boş/eksikse []."""
    raw = (entry or {}).get("celisen_secimler")
    items = raw.split(";") if isinstance(raw, str) else raw if isinstance(raw, list) else []
    return [_secim_anahtari(x) for x in items if _filled(x) and str(x).strip().lower() not in ("yok", "-")]


def _celisiyor(market: Any, celisen: list[str]) -> bool:
    return bool(celisen) and (any(c in HEPSI for c in celisen) or _secim_anahtari(market) in celisen)


def st_eleme(ctx: Ctx) -> str:
    """Fiyatı eski maçın tercihini ve araştırmanın ters düştüğü seçimleri tercihten ve değer listesinden çıkarır."""
    _need_matches(ctx)
    stale = {id(m) for m in stale_matches(ctx)}
    n_stale = n_celiski = 0
    for m in ctx.matches:
        celisen = (m.arastirma or {}).get("celisen") or []
        if id(m) in stale:
            age = m.price_age_h(ctx.now)
            neden = (f"fiyat {age:.1f} sa eski" if age is not None else "fiyatın zaman damgası yok") + \
                f" (sınır {TAZE_FIYAT_SA:g} sa); taze fiyatla yeniden çalıştır"
            if m.tercih:
                m.elenen.append({"secim": "tüm tercihler", "neden": neden})
                m.tercih = {}
                n_stale += 1
        elif celisen and m.tercih:
            safest, value = m.tercih.get("en_guvenli"), m.tercih.get("degerli") or []
            keep = [p for p in value if not _celisiyor(p["market"], celisen)]
            gone = [p["market"] for p in value if _celisiyor(p["market"], celisen)]
            if safest and _celisiyor(safest["market"], celisen):
                gone.append(safest["market"])
                safest = None
            if gone:
                m.elenen += [{"secim": g, "neden": "araştırma motorla çelişiyor"} for g in dict.fromkeys(gone)]
                n_celiski += 1
            m.tercih = {"en_guvenli": safest, "degerli": keep}
        if celisen and m.nesine_ad:
            before = len(ctx.value_rows)
            ctx.value_rows = [r for r in ctx.value_rows
                              if not ([str(r.get("home")), str(r.get("away"))] == m.nesine_ad
                                      and _celisiyor(r.get("selection"), celisen))]
            if len(ctx.value_rows) < before and not any(e["neden"].startswith("araştırma") for e in m.elenen):
                m.elenen.append({"secim": "değer listesi", "neden": "araştırma motorla çelişiyor"})
                n_celiski += 1
    return f"eski fiyatlı {n_stale} maçın tercihi, araştırmayla çelişen {n_celiski} maçın seçimi çıkarıldı"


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


def render(ctx: Ctx, stages: list[Stage]) -> str:
    from quantfoot.strategy.bahis_miktari import metin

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
    if ctx.no_absence_teams:
        lines.append(f"- Sakat/cezalı verisi bulunamayan takımlar ({len(ctx.no_absence_teams)}): "
                     + ", ".join(sorted(set(ctx.no_absence_teams))) + ". Güncel takım haberleri ayrıca "
                     "aranmalı; bulunamayan \"bilinmiyor\" kalır.")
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
    if not gaps and not ctx.no_absence_teams and not todo and not stale:
        lines.append("- Yok.")

    lines += ["", "## Değer listesi (Nesine oranı keskin adil oranın üstünde)", ""]
    if any(s.name == "deger" and s.status == "tamam" for s in stages):
        if ctx.value_rows:
            for r in ctx.value_rows[:15]:
                lines.append(f"- {r['home']} - {r['away']}: {r['selection']} @ {r['nesine_odds']:.2f} (adil "
                             f"{r['fair_odds']:.2f}, avantaj %{100 * r['ev']:.1f}, {r['sharp_source']}; "
                             f"{metin(r)})")
        else:
            lines.append("- Eşiği geçen seçim yok: Pas.")
    else:
        lines.append("- Bülten oranı okunamadı; değer listesi ve tercih yok.")

    lines += ["", "## Maçlar", ""]
    for m in ctx.matches:
        lig = f" · {m.league}" if m.league else ""
        lines.append(f"### {m.title}{lig}")
        ou = f" · 2.5 Üst/Alt {m.ou25[0]:.2f} / {m.ou25[1]:.2f}" if m.ou25 else " · 2.5 fiyatı yok"
        fetched = f", {_utc(m.fetched_utc).astimezone(TSI):%H:%M} TSİ" if m.fetched_utc else ", zaman damgası yok"
        age = m.price_age_h(ctx.now)
        if age is not None and age > TAZE_FIYAT_SA:
            fetched += f", {age:.1f} sa önce: ESKİ"
        lines.append(f"- Keskin fiyat ({m.source}{fetched}): MS {m.x12[0]:.2f} / {m.x12[1]:.2f} / {m.x12[2]:.2f}{ou}")
        if m.kapanis:
            gol = "" if m.ou25 else " (2.5 fiyatı yok: gol pazarları gösterilmiyor)"
            lines.append(f"- Kapanış Motoru: {_market_row(m.kapanis, KAPANIS_SHOW)}{gol}")
        if m.yari:
            top = sorted(((k, v) for k, v in m.yari.items() if k.startswith("İY/MS")), key=lambda kv: -kv[1])[:2]
            lines.append(f"- Yarı Motoru: {_market_row(m.yari, YARI_SHOW)} · İY/MS en olası "
                         + ", ".join(f"{k[6:]} {_pct(v)}" for k, v in top))
        if m.skorlar:
            lines.append(f"- Skor tahmini: {score_line(m.skorlar)}")
        if m.korner_kart:
            lines.append(f"- Korner/kart (Model tahmini): beklenen korner {m.korner_kart['Beklenen korner']:.1f}, "
                         f"kart {m.korner_kart['Beklenen kart']:.1f} · {_market_row(m.korner_kart, KORNER_SHOW)}")
        if m.oran_kaymasi:
            sig = ", ".join(f"{k}: {v['sinyal']}" for k, v in m.oran_kaymasi.items() if v["sinyal"] != "nötr")
            lines.append(f"- Oran kayması: {sig or 'belirgin sinyal yok'}")
        for side, team in (("ev", m.home), ("dep", m.away)):
            if side not in m.eksikler:
                continue
            e = m.eksikler[side]
            if e is None:
                lines.append(f"- Kayıtlı eksikler {team}: repoda kayıt yok")
            else:
                body = "; ".join(e["liste"]) if e["liste"] else "yok"
                lines.append(f"- Kayıtlı eksikler {team} ({e['kaynak']}, repodaki son kayıt{_kayit_yasi(e)})"
                             f"{' ⚠ kritik' if e['kritik'] else ''}: {body}")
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
        if r.get("yorum"):
            lines.append(f"- Araştırma yorumu: {r['yorum']}")
        if r.get("kaynaklar"):
            lines.append("- Kaynaklar: " + "; ".join(r["kaynaklar"]))
        for k in m.kadro_haber:
            lines.append(f"- Kadro haberi: {k['secim']} %{100 * k['fiyat']:.0f} → %{100 * k['haberle']:.0f} "
                         f"({k['durum']}); " + "; ".join(k["haber"]))
        if m.nesine:
            offers = " · ".join(f"{k} {v:.2f}" for k, v in m.nesine.items())
            lines.append(f"- Nesine: {offers}")
            safest, value = m.tercih.get("en_guvenli"), m.tercih.get("degerli") or []
            if m.elenen:
                lines.append("- Tercihten çıkarılan: " + "; ".join(f"{e['secim']} ({e['neden']})" for e in m.elenen))
            if m.elenen and not m.tercih:
                lines.append("- Tercih: Pas (fiyat eski).")
            elif value:
                lines.append("- Tercih (değerli): " + "; ".join(
                    f"{p['market']} @ {p['odds']:.2f} (olasılık {_pct(p['probability'])}, avantaj "
                    f"%{100 * p['edge']:.1f})" for p in value))
            elif safest:
                lines.append(f"- Tercih: değerli seçim yok, Pas. En olası ≥{MIN_ODDS:.2f}: {safest['market']} @ "
                             f"{safest['odds']:.2f} ({_pct(safest['probability'])}, beklenen getiri "
                             f"%{100 * safest['edge']:.1f})")
            else:
                lines.append(f"- Tercih: {MIN_ODDS:.2f} ve üstü oranla seçenek yok, Pas.")
        else:
            lines.append("- Tercih: bülten oranı yok, öneri yok.")
        for n in m.notlar:
            lines.append(f"- Not: {n}")
        lines.append("")
    lines.append("Olasılıklar garanti değildir; bahis tavsiyesi değildir. Fiyatları maçtan önce yeniden kontrol et.")
    return "\n".join(lines) + "\n"


def st_rapor(ctx: Ctx, stages: list[Stage]) -> Path:
    out = out_dir(ctx)
    out.mkdir(parents=True, exist_ok=True)
    if ctx.matches:
        rpath = research_path(ctx)
        old = None
        if rpath.exists():
            try:
                old = json.loads(rpath.read_text(encoding="utf-8"))
            except ValueError:  # bozuk dosyanın üstüne yazma; raporda adım hatası zaten görünür
                old = False
        if old is not False:
            tpl = research_template(ctx, old)
            if old is None or len(tpl["maclar"]) != len(old.get("maclar") or []):
                rpath.parent.mkdir(parents=True, exist_ok=True)
                rpath.write_text(json.dumps(tpl, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "rapor.md").write_text(render(ctx, stages), encoding="utf-8")
    payload = {"tarih": ctx.day.isoformat(), "hazirlanma_utc": ctx.now.isoformat(timespec="seconds"),
               "fiyat_dosyasi": ctx.refs_meta, "adimlar": [asdict(s) for s in stages],
               "sakat_verisi_olmayan": sorted(set(ctx.no_absence_teams)), "deger_listesi": ctx.value_rows,
               "maclar": [asdict(m) for m in ctx.matches]}
    (out / "rapor.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return out / "rapor.md"


STAGES: list[tuple[str, Callable[[Ctx], str]]] = [
    ("guncelle", st_guncelle), ("mac_listesi", st_mac_listesi), ("sakatlar", st_sakatlar),
    ("kapanis", st_kapanis), ("yari", st_yari), ("deger", st_deger),
    ("oran_kaymasi", st_oran_kaymasi), ("korner_kart", st_korner_kart), ("kadro_haber", st_kadro_haber),
    ("arastirma", st_arastirma), ("eleme", st_eleme), ("tam_dosya", st_tam_dosya),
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
    ap.add_argument("--sakat-saat", type=float, default=168.0,
                    help="bundan eski sakat dosyası okunmaz (sakatlık yavaş değişir; yaşı raporda yazılır)")
    ap.add_argument("--ceza-saat", type=float, default=36.0,
                    help="bundan eski dosyanın cezalıları gösterilmez (ceza bir maçta biter)")
    ap.add_argument("--tam-dosya", type=int, default=0, metavar="N", help="ilk N maç için tam maç dosyası")
    ap.add_argument("--en-fazla", type=int, default=0, help="en fazla bu kadar maç (0 = hepsi)")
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
