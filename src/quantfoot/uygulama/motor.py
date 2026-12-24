"""Uygulamanın motor köprüsü: deponun hazır tahmin yollarını çağırır, olasılık hesaplamaz.

- Günün listesi: ``gunun_maclari`` ``mac_listesi`` + ``kapanis`` adımları (raporla aynı maçlar, aynı MS olasılıkları).
- Keskin fiyatlı maç analizi: ``mac_listesi`` → ``kapanis`` → ``yari`` → ``sezon_sonu`` → ``korner_kart``, ardından
  Yarı Motoru'nun ortak dağılımından 20 pazar ailesi (``market_book``) ve otomatik araştırma (``oto_arastirma``).
- Fiyatı olmayan maç: ``gunun_maclari.st_ilk_motor``'un kullandığı İlk Motor (``engine_archive``, yerel arşiv + Elo).

Kural: kadın futbolu hiçbir adımda yer almaz (``fixture_scope.excluded``); maçın kadın maçı olmadığı
doğrulanamıyorsa analiz yapılmaz ve nedeni döner.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import math
import sys
import threading
from dataclasses import asdict
from pathlib import Path
from typing import Any, Callable

from quantfoot.data.fixture_scope import excluded
from quantfoot.paths import REPO_ROOT
from quantfoot.uygulama import ligler

ROOT = REPO_ROOT
ILERI_KAYIT = ROOT / "data" / "ileri_kayit"
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

TSI = dt.timezone(dt.timedelta(hours=3))
Ilerleme = Callable[[str, str], None]  # (adım anahtarı, durum: "basladi" | "tamam" | "atlandi" | "hata")

ADIM_ADLARI = {
    "kapsam": "Kapsam denetimi (kadın futbolu kuralı)",
    "eslestir": "Maç ve fiyat eşleştirme",
    "mac_listesi": "Keskin fiyat listesi",
    "kapanis": "Kapanış Motoru",
    "yari": "Yarı Motoru",
    "sezon_sonu": "Sezon sonu ayarı",
    "korner_kart": "Korner / kart modeli",
    "ilk_motor": "İlk Motor (yerel arşiv + Elo)",
    "arastirma": "Otomatik araştırma (arşiv, ESPN, FPL)",
    "pazarlar": "20 pazar ailesi",
}

AILELER = (
    ("1", "Maç sonucu", ("1. Maç Sonucu",)),
    ("2", "Çifte şans", ("2. Çifte Şans",)),
    ("3", "Beraberlikte iade", ("3. Beraberlikte İade",)),
    ("4", "Alt/Üst", ("4. Alt/Üst",)),
    ("5", "Toplam gol aralığı", ("5. Toplam Gol Aralığı",)),
    ("6", "Tek/Çift", ("6. Tek/Çift",)),
    ("7", "Karşılıklı gol", ("7. Karşılıklı Gol",)),
    ("8", "Avrupa handikabı", ("8. Avrupa Handikabı",)),
    ("9", "Asya handikabı ve Asya Alt/Üst", ("9. Asya Handikabı", "9b. Asya Alt/Üst")),
    ("10", "Doğru skor", ("10. Doğru Skor",)),
    ("11", "İlk yarı", ("11. İlk Yarı",)),
    ("12", "İkinci yarı", ("12. İkinci Yarı",)),
    ("13", "İY/MS", ("13. İY/MS",)),
    ("14", "Takım golleri", ("14. Takım Golleri",)),
    ("15", "Gol zamanı", ("15. Gol Zamanı",)),
    ("16", "Golcü", ("16. Golcü",)),
    ("17", "Oyuncu özel", ("17. Oyuncu Özel",)),
    ("18", "Korner", ("18. Korner",)),
    ("19", "Kart", ("19. Kart",)),
    ("20", "Kombine", ("20. Kombine",)),
)
SONUC_AILELERI = {"1", "2", "11", "12", "13"}  # 2.5 fiyatı yokken gunun_maclari'nın tuttuğu sonuç pazarları
OYUNCU_YOK = "Oyuncu kadrosu ve oyuncu fiyatı verisi yok; motor bu aileyi hesaplamıyor."

# Kullanıcının yazdığı takma adlar (Türkçe / İngilizce) -> arşivde ve fiyat listesinde aranan ad.
TAKMA_ADLAR = {
    "gs": "Galatasaray", "cimbom": "Galatasaray", "aslan": "Galatasaray",
    "fb": "Fenerbahçe", "fener": "Fenerbahçe", "fenerbahce": "Fenerbahçe",
    "bjk": "Beşiktaş", "besiktas": "Beşiktaş", "kartal": "Beşiktaş",
    "ts": "Trabzonspor", "trabzon": "Trabzonspor",
    "basaksehir": "Başakşehir", "ibfk": "Başakşehir",
    "barca": "Barcelona", "barça": "Barcelona", "barselona": "Barcelona",
    "real": "Real Madrid", "madrid": "Real Madrid", "atletico": "Atletico Madrid", "atleti": "Atletico Madrid",
    "man utd": "Manchester United", "man united": "Manchester United", "manu": "Manchester United",
    "man city": "Manchester City", "city": "Manchester City",
    "spurs": "Tottenham", "tottenham": "Tottenham", "gunners": "Arsenal",
    "psg": "Paris Saint-Germain", "paris": "Paris Saint-Germain",
    "bayern": "Bayern Munich", "bayern münih": "Bayern Munich", "bayern munih": "Bayern Munich",
    "bvb": "Dortmund", "dortmund": "Dortmund", "leverkusen": "Leverkusen",
    "juve": "Juventus", "inter": "Inter", "milan": "Milan", "roma": "Roma", "napoli": "Napoli",
    "ajax": "Ajax", "benfica": "Benfica", "porto": "Porto", "sporting": "Sporting",
}


def _gm():
    import gunun_maclari as gm

    return gm


def tsi_gunu(now: dt.datetime | None = None) -> dt.date:
    return (now or dt.datetime.now(dt.timezone.utc)).astimezone(TSI).date()


def _sade(text: str) -> str:
    return _gm()._slug(str(text or "")).replace("-", " ")


def takma_ad_coz(ad: str) -> str:
    ad = " ".join(str(ad or "").split())
    return TAKMA_ADLAR.get(ad.casefold(), TAKMA_ADLAR.get(_sade(ad), ad))


def yuzde(p: Any) -> float | None:
    try:
        v = float(p)
    except (TypeError, ValueError):
        return None
    return round(v, 6) if math.isfinite(v) else None


# ---------------------------------------------------------------------------------------------------- kapsam
def kapsam_nedeni(ev: str, dep: str, lig: str | None = None, satir: dict | None = None) -> str | None:
    """Kadın futbolu kuralı: kadın maçıysa ret nedeni, değilse None. Belirsizlik ``excluded``'ın kendi kuralıdır."""
    if not str(ev or "").strip() or not str(dep or "").strip():
        return "İki takım adı da gerekli."
    if excluded({"home": ev, "away": dep, "league": lig or ""}) or (satir is not None and excluded(satir)):
        return ("Kadın futbolu kapsam dışı: bu maç tahmin edilmez ve incelenmez (AGENTS.md tek kural, "
                "fixture_scope filtresi).")
    return None


# ---------------------------------------------------------------------------------------------------- referanslar
_REF_ONBELLEK: dict[str, Any] = {}
_KILIT = threading.Lock()


def referans_yolu() -> Path:
    """Depodaki fiyat dosyası; dal ilerletilemiyorsa ``otomatik.Git``in ayrıca okuduğu daha yeni kopya."""
    from quantfoot.uygulama import yollar

    return yollar.veri_dosyasi("data/global_odds/latest/references.json", _gm().REFS)


def referans_imzasi(path: Path | None = None) -> str:
    path = path or referans_yolu()
    try:
        st = path.stat()
    except OSError:
        return "yok"
    return f"{st.st_size}-{int(st.st_mtime)}"


def referanslar(path: Path | None = None) -> dict[str, Any]:
    path = path or referans_yolu()
    imza = referans_imzasi(path)
    with _KILIT:
        hit = _REF_ONBELLEK.get(str(path))
        if hit and hit[0] == imza:
            return hit[1]
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            data = {"references": []}
        _REF_ONBELLEK[str(path)] = (imza, data)
        return data


def lig_adi(kod: Any) -> str | None:
    """football-data kodu ("T1") ya da fiyat kaynağının lig kimliği -> okunur lig adı; tanınmayan değerler None
    (sağlayıcı kimliği gösterilmez)."""
    from quantfoot.data.engine_archive import LEAGUES

    k = str(kod or "").strip()
    if not k:
        return None
    for name, code in LEAGUES.items():
        if code == k:
            return name
    if k in ligler.KAYNAK_LIGI:
        return ligler.KAYNAK_LIGI[k]
    if k.replace("-", "").isalpha() and "-" in k and not k.endswith("games"):
        return " ".join(w.capitalize() for w in k.split("-") if not w.isdigit())
    return None


def _ham_lig(m: Any, refs: list[dict]) -> str | None:
    """Maçın fiyat satırlarındaki ilk okunur lig adı (gunun_maclari yalnız football-data kodunu tutar); hiçbirinde
    yoksa aynı maçın ileri kayıttaki Nesine lig adı."""
    gm = _gm()
    if m.league and (ad := lig_adi(m.league)):
        return ad
    kimlikler = []
    for r in refs:
        try:
            if gm.same_match({"home": m.home, "away": m.away, "kickoff_utc": m.kickoff_utc}, r):
                if ad := lig_adi(r.get("league")):
                    return ad
                # ileri_kayit._match_id ile aynı kimlik; aynı maç başka kaynağın takım adıyla kayıtlı olabilir
                kimlikler.append(f"{gm._utc(r['kickoff_utc']):%Y%m%d%H%M}-{gm._slug(str(r['home']))}-"
                                 f"{gm._slug(str(r['away']))}")
        except (KeyError, TypeError, ValueError):
            continue
    nesine = ligler.nesine_ligleri(ILERI_KAYIT)
    return next((nesine[k] for k in kimlikler if k in nesine), None)


# ---------------------------------------------------------------------------------------------------- ESPN
# football-data kodu -> marka kitindeki lig logosu (logolar/lig/<anahtar>.png). ESPN'in lig logo kimliği fikstür
# verisinden güvenilir çıkmadığı (uid lig kimliği logo kimliği değil) için başka lig logosu indirilmez.
MARKA_LIG = {"E0": "eng.1", "SP1": "esp.1", "F1": "fra.1", "D1": "ger.1", "I1": "ita.1", "P1": "por.1", "T1": "tur.1"}


def _espn_payload(day: dt.date) -> dict | None:
    """ESPN ``all/scoreboard`` (depo ``web_research`` önbelleğiyle). Testte ve ``QF_WEB_RESEARCH=0`` iken ağa çıkmaz."""
    import os

    if os.environ.get("PYTEST_CURRENT_TEST") or os.environ.get("QF_WEB_RESEARCH") == "0":
        return None
    try:
        from quantfoot.data.web_research import CACHE, ESPN_SB, Http

        data = Http(cache_dir=CACHE, timeout=8).get(
            "ESPN scoreboard", ESPN_SB, params={"dates": day.strftime("%Y%m%d"), "limit": 1000}, ttl=5400)
        return data if isinstance(data, dict) else None
    except Exception:  # noqa: BLE001 - ağ yoksa liste logosuz ve ESPN lig adı olmadan açılır
        return None


def _slug_ligi(slug: str) -> str | None:
    """ESPN sezon kimliği ("2026-27-english-premier-league") -> "English Premier League"."""
    import re

    m = re.match(r"^\d{4}(?:-\d{2})?-(.+)$", slug)
    if not m:  # "regular-season", "round-of-16" gibi aşama adları lig adı değildir
        return None
    parts = [p for p in m.group(1).split("-") if p and not p.isdigit()]
    return " ".join(p.capitalize() for p in parts) or None


def espn_gunu(day: dt.date) -> list[dict[str, Any]]:
    """ESPN günlük fikstürü (depo önbelleğiyle, 90 dk). Ağ yoksa ya da testte boş liste. Kadın maçları işaretlenir."""
    payload = _espn_payload(day) or {}
    out = []
    for ev in payload.get("events") or []:
        try:
            comp = (ev.get("competitions") or [{}])[0]
            cs = {c.get("homeAway"): c for c in comp.get("competitors") or []}
            sides = {}
            for side in ("home", "away"):
                team = (cs.get(side) or {}).get("team") or {}
                names = [n for n in dict.fromkeys(team.get(k) for k in ("displayName", "shortDisplayName", "name"))
                         if isinstance(n, str) and n]
                sides[side] = {"names": names, "logo": team.get("logo"), "id": team.get("id")}
            if not sides["home"]["names"] or not sides["away"]["names"]:
                continue
            slug = str((ev.get("season") or {}).get("slug") or "")
            # altGameNote yarışmanın ESPN'deki adıdır ("Greek Super League", "Coupe de France, Round of 64")
            yarisma = str(comp.get("altGameNote") or "")
            lig = (ev.get("league") or {}).get("name") or yarisma.split(", ")[0].strip() or _slug_ligi(slug)
            kadin = (excluded(ev) or excluded({"league": yarisma})
                     or excluded(ev.get("season") or {})
                     or excluded({"home": sides["home"]["names"][0], "away": sides["away"]["names"][0],
                                  "league": lig or ""})
                     or any(excluded((cs.get(s) or {}).get("team") or {}) for s in ("home", "away")))
            out.append({"id": str(ev.get("id") or ""), "utc": comp.get("date") or ev.get("date"), "lig": lig,
                        "home": sides["home"], "away": sides["away"],
                        "kadin": bool(kadin)})
        except (AttributeError, TypeError, IndexError):
            continue
    return out


def espn_eslestir(ev_adi: str, dep_adi: str, kickoff_utc: str | None, olaylar: list[dict],
                  tolerans_dk: float = 30) -> dict | None:
    """Aynı saat (verildiyse) ve iki takım adı tutan tek ESPN maçı; belirsizse None."""
    from quantfoot.data.fixture_identity import fixture_similarity

    ko = None
    if kickoff_utc:
        try:
            ko = _gm()._utc(kickoff_utc)
        except (TypeError, ValueError):
            ko = None
    adaylar = []
    for e in olaylar:
        if ko is not None:
            try:
                if abs((_gm()._utc(e["utc"]) - ko).total_seconds()) > tolerans_dk * 60:
                    continue
            except (KeyError, TypeError, ValueError):
                continue
        sh = max((fixture_similarity(ev_adi, n) for n in e["home"]["names"]), default=0.0)
        sa = max((fixture_similarity(dep_adi, n) for n in e["away"]["names"]), default=0.0)
        if min(sh, sa) >= 0.80:
            adaylar.append((min(sh, sa), e))
    if not adaylar:
        return None
    adaylar.sort(key=lambda x: -x[0])
    if len(adaylar) > 1 and adaylar[0][0] - adaylar[1][0] < 0.02:
        return None
    return adaylar[0][1]


# ---------------------------------------------------------------------------------------------------- günün listesi
def yeni_ctx(day: dt.date, now: dt.datetime, referans: Path | None = None):
    gm = _gm()
    argv = ["--git-yok", "--tarih", day.isoformat(), "--referans", str(referans or referans_yolu())]
    return gm.Ctx(args=gm.build_parser().parse_args(argv), now=now, day=day)


def adimlari_calistir(ctx, adlar: list[str], ilerleme: Ilerleme | None = None) -> list[dict[str, Any]]:
    """``gunun_maclari.run_stages`` ile istenen adımlar, sırası korunarak; her adım ilerlemeye bildirilir."""
    gm = _gm()
    by_name = dict(gm.STAGES)
    out = []
    for ad in adlar:
        if ilerleme:
            ilerleme(ad, "basladi")
        stage = gm.run_stages(ctx, [(ad, by_name[ad])], log=lambda *_: None)[0]
        durum = {"tamam": "tamam", "atlandı": "atlandi"}.get(stage.status, "hata")
        if ilerleme:
            ilerleme(ad, durum)
        out.append({"ad": ad, "baslik": ADIM_ADLARI.get(ad, ad), "durum": durum, "not": stage.note,
                    "sn": stage.seconds})
    return out


NESINE_EN_ESKI_SA = 3.0  # saatlik yazılır; bundan eski oran ekranda gösterilmez


def nesine_oranlari(now: dt.datetime) -> tuple[list[dict[str, Any]], str | None]:
    """Saatlik işin yazdığı güncel Nesine oranları, bülten satırı biçiminde; dosya yok ya da eskiyse boş."""
    from quantfoot.uygulama import otomatik, yollar

    veri = yollar.json_oku(yollar.veri_dosyasi(otomatik.NESINE_ORANLARI), {})
    try:
        utc = str(veri["kayit_utc"])
        if not 0 <= (now - _gm()._utc(utc)).total_seconds() <= NESINE_EN_ESKI_SA * 3600:
            return [], None
        return [{"code": r["kod"], "home": r["ev"], "away": r["dep"], "kickoff_utc": r["kickoff_utc"],
                 "league": r.get("lig"), "odds": r.get("oranlar") or {}} for r in veri["maclar"]], utc
    except (KeyError, TypeError, ValueError):
        return [], None


def _nesine_ms(m: Any, bulten: list[dict[str, Any]]) -> list[float | None] | None:
    from ileri_kayit import _pair_bulten

    hit = _pair_bulten({"home": m.home, "away": m.away, "kickoff_utc": m.kickoff_utc, "x12": m.x12}, bulten) if bulten else None
    oran = [((hit or {}).get("odds") or {}).get(k) for k in ("MS 1", "MS X", "MS 2")]
    return oran if any(oran) else None


def _liste_satiri(m: Any, now: dt.datetime, lig: str | None, espn: dict | None,
                  bulten: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    age = m.price_age_h(now)
    ko = m.ko.astimezone(TSI)
    return {
        "anahtar": m.key, "gun": ko.date().isoformat(), "saat": f"{ko:%H:%M}", "baslama_utc": m.kickoff_utc,
        "ev": m.home, "dep": m.away,
        "lig": (lig_adi(m.league) if m.league else None) or lig or (espn or {}).get("lig") or "Diğer ligler",
        "lig_kodu": m.league, "lig_logo": MARKA_LIG.get(m.league or ""),
        "logo_ev": ((espn or {}).get("home") or {}).get("logo"),
        "logo_dep": ((espn or {}).get("away") or {}).get("logo"),
        "ms": [yuzde(m.kapanis.get(k)) for k in ("MS 1", "MS X", "MS 2")],
        "ust25": yuzde(m.kapanis.get("2.5 Üst")), "kg": yuzde(m.kapanis.get("KG Var")),
        "gol_fiyati": m.ou25 is not None, "eski_gol_fiyati": m.ou25 is not None and not m.gol_taze(now),
        "nesine_ms": _nesine_ms(m, bulten or []), "kaynak": m.source,
        "fiyat_yasi_sa": None if age is None else round(age, 2),
        "eski_fiyat": age is None or not 0 <= age <= _gm().TAZE_FIYAT_SA,
    }


def _cakisma_isaretle(satirlar: list[dict[str, Any]]) -> None:
    """Bir takım aynı saatte iki maçta görünüyorsa kaynaktaki kayıtlardan en az biri yanlıştır; ikisi de işaretlenir."""
    for r in satirlar:
        takim = {_sade(r["ev"]), _sade(r["dep"])}
        r["cakisma"] = next((f"{o['ev']} - {o['dep']}" for o in satirlar if o is not r
                             and o["baslama_utc"] == r["baslama_utc"] and takim & {_sade(o["ev"]), _sade(o["dep"])}), None)


def gun_listesi(day: dt.date, now: dt.datetime | None = None, *, referans: Path | None = None,
                espn: bool = True) -> dict[str, Any]:
    """Bir TSİ gününün başlamamış, keskin fiyatlı maçları (gunun_maclari ile aynı süzgeç) ve MS olasılıkları."""
    now = now or dt.datetime.now(dt.timezone.utc)
    ctx = yeni_ctx(day, now, referans)
    adimlar = adimlari_calistir(ctx, ["mac_listesi", "kapanis"])
    refs = (referanslar(referans).get("references") or []) if ctx.matches else []
    olaylar = espn_gunu(day) if espn and ctx.matches else []
    satirlar, elenen = [], 0
    bulten, nesine_utc = nesine_oranlari(now)
    for m in ctx.matches:
        hit = espn_eslestir(m.home, m.away, m.kickoff_utc, olaylar) if olaylar else None
        lig = _ham_lig(m, refs)
        if (hit and hit["kadin"]) or kapsam_nedeni(m.home, m.away, lig, asdict(m)):
            elenen += 1
            continue
        satirlar.append(_liste_satiri(m, now, lig, hit, bulten))
    satirlar.sort(key=lambda r: (r["baslama_utc"], r["lig"], r["ev"]))
    _cakisma_isaretle(satirlar)
    return {"gun": day.isoformat(), "hazirlanma_utc": now.isoformat(timespec="seconds"),
            "fiyat_dosyasi": ctx.refs_meta, "referans_imzasi": referans_imzasi(referans),
            "nesine_utc": nesine_utc, "baslamis": ctx.skipped_started, "kapsam_disi": elenen, "maclar": satirlar, "adimlar": adimlar}


def emin_dilimleri() -> dict[str, Any] | None:
    """"En emin" sıralamasında gösterilen geçmiş isabet (``scripts/emin_dilimleri.py`` üretir)."""
    try:
        return json.loads((ROOT / "data" / "calibration" / "emin_dilimleri.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


# ---------------------------------------------------------------------------------------------------- karne
def karne_notlari() -> dict[str, dict[str, Any]]:
    """``scripts/pazar_karnesi.py`` arşiv ölçümünden pazar başına kalibrasyon özeti (varsa)."""
    data = {}
    try:
        data = json.loads((ROOT / "reports" / "research" / "pazar_karnesi.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    arsiv = data.get("arsiv") or {}
    out = {}
    for pazar, v in (arsiv.get("pazarlar") or {}).items():
        if isinstance(v, dict) and v.get("n"):
            out[pazar] = {"n": v.get("n"), "ece": v.get("ece"), "beceri": v.get("brier_beceri"),
                          "auc": v.get("auc"), "gercek": v.get("gercek"), "tahmin": v.get("tahmin")}
    if out:
        out["_ozet"] = {"mac": arsiv.get("mac"), "lig": arsiv.get("lig"), "donem": arsiv.get("donem")}
    return out


# ---------------------------------------------------------------------------------------------------- pazar paketi
def _etiket(label: str) -> str:
    from quantfoot.markets.market_book import _to_nesine_label

    return _to_nesine_label(label)


def aileler_paketi(book: dict | None, duz: dict[str, float], *, sadece_sonuc: bool,
                   neden_yok: str) -> list[dict[str, Any]]:
    """20 pazar ailesi: her aile hesaplandı / gösterilmiyor / veri yok durumu ve seçenekleri.

    Değerler önce gunun_maclari'nın raporladığı düz sözlükten (Kapanış + Yarı Motoru), yoksa aynı ortak dağılımdan
    kurulan pazar kitabından alınır."""
    out = []
    for no, ad, anahtarlar in AILELER:
        if no in ("16", "17"):
            out.append({"no": no, "ad": ad, "durum": "veri yok", "neden": OYUNCU_YOK, "secenekler": []})
            continue
        if sadece_sonuc and no not in SONUC_AILELERI:
            out.append({"no": no, "ad": ad, "durum": "gösterilmiyor", "neden": neden_yok, "secenekler": []})
            continue
        secenekler: dict[str, float] = {}
        asya: list[dict[str, Any]] = []
        for k in anahtarlar:
            for label, v in ((book or {}).get(k) or {}).items():
                if isinstance(v, (int, float)) and math.isfinite(float(v)):
                    lab = _etiket(label)
                    secenekler[lab] = float(duz.get(lab, v))
                elif hasattr(v, "win") and hasattr(v, "push"):  # Asya çizgileri: kazanç, iade, yarım
                    asya.append({"ad": label.replace(".00", "").replace(".50", ".5"), "p": yuzde(v.win),
                                 "iade": yuzde(v.push), "yarim_kazanc": yuzde(getattr(v, "half_win", 0.0)),
                                 "yarim_kayip": yuzde(getattr(v, "half_lose", 0.0))})
        if asya:
            out.append({"no": no, "ad": ad, "durum": "hesaplandı", "neden": "", "asya": True, "secenekler": asya})
            continue
        if not secenekler and sadece_sonuc:
            on_ek = {"1": ("MS ",), "2": ("ÇŞ ",), "11": ("İY ",), "12": ("2Y ",), "13": ("İY/MS ",)}[no]
            secenekler = {k: float(v) for k, v in duz.items()
                          if k.startswith(on_ek) and not any(w in k for w in ("Üst", "Alt", "KG", "Skor", "+"))}
        if no == "4":
            for k, v in duz.items():
                if k.endswith(("Üst", "Alt")) and k.split()[0].replace(".", "").isdigit() and len(k.split()) == 2:
                    secenekler.setdefault(k, float(v))
        if no == "11":
            secenekler.update({k: float(v) for k, v in duz.items() if k.startswith("İY ") and k not in secenekler
                               and not k.startswith("İY/MS")})
        if no == "12":
            secenekler.update({k: float(v) for k, v in duz.items() if k.startswith("2Y ") and k not in secenekler})
        if secenekler:
            out.append({"no": no, "ad": ad, "durum": "hesaplandı", "neden": "",
                        "secenekler": [{"ad": k, "p": yuzde(v)} for k, v in secenekler.items()]})
        else:
            out.append({"no": no, "ad": ad, "durum": "veri yok", "neden": neden_yok or "Motor bu maçta üretmedi.",
                        "secenekler": []})
    return out


def skor_tablosu(duz: dict[str, float], boyut: int = 7) -> dict[str, Any] | None:
    hucre = [[0.0] * boyut for _ in range(boyut)]
    var = False
    for k, v in duz.items():
        if not k.startswith("Skor ") or k.endswith("Diğer"):
            continue
        try:
            h, a = (int(x) for x in k[5:].split("-"))
        except ValueError:
            continue
        if h < boyut and a < boyut:
            hucre[h][a] = yuzde(v) or 0.0
            var = True
    if not var:
        return None
    return {"boyut": boyut, "hucreler": hucre, "diger": yuzde(duz.get("Skor Diğer"))}


def iyms_tablosu(duz: dict[str, float]) -> list[list[float | None]] | None:
    sira = ("1", "0", "2")
    tablo = [[yuzde(duz.get(f"İY/MS {a}/{b}")) for b in sira] for a in sira]
    return tablo if any(v is not None for row in tablo for v in row) else None


def alt_ust_merdiveni(duz: dict[str, float]) -> list[dict[str, Any]]:
    out = []
    for c in ("0.5", "1.5", "2.5", "3.5", "4.5", "5.5", "6.5"):
        ust = duz.get(f"{c} Üst")
        alt = duz.get(f"{c} Alt")
        if ust is None and alt is not None:
            ust = 1.0 - float(alt)
        if ust is not None:
            out.append({"cizgi": c, "ust": yuzde(ust)})
    return out


ARASTIRMA_SIRASI = ("form", "ic_dis", "lig_durumu", "aralarindaki", "sakat_cezali", "muhtemel_11", "hakem",
                    "lig_istatistik", "korner_kart_faul", "gol_beklentisi", "oyuncu_istatistik", "haberler",
                    "hava_saha", "fikstur", "motivasyon", "teknik_direktor", "takim_gucu", "devre_performansi",
                    "taktik_eslesme", "oran_hareketi")


def arastirma_paketi(mac: Any, day: dt.date, now: dt.datetime, *, ag: bool = True,
                     lig: str | None = None) -> dict[str, Any]:
    """``oto_arastirma.build_auto_research``: yerel arşivden form, iç/dış, lig durumu, aralarındaki maçlar;
    FPL'den Premier Lig sakatları; ESPN'den hakem, stat, açıklandıysa ilk 11 ve haberler. Boş kalan başlıkları
    ``takim_arastirmasi`` (devreler, oyuncular, muhtemel eksikler, hedef, seri) doldurur; varsa ``yapay_zeka``
    kaydındaki haberler dolu başlığın da sonuna eklenir (gerçek ceza haberi, tahmini eksik listesinin altında kalmasın).
    ``lig``: maç kaydında lig yoksa ESPN arşivindeki takım ve lig için kullanılacak lig adı ya da arşiv kodu."""
    from quantfoot.data import takim_arastirmasi
    from quantfoot.data.oto_arastirma import build_auto_research
    from quantfoot.uygulama import yapay_zeka

    gm = _gm()
    auto, _ = build_auto_research([mac], day, now, allow_network=ag, lig_adlari={mac.key: lig} if lig else None)
    hit = auto.get(mac.key) or {}
    bas = dict(hit.get("arastirma") or {})
    kaynaklar = list(hit.get("kaynaklar") or [])
    ek = {k: v for k, v in takim_arastirmasi.basliklar(
              mac.home, mac.away, day, ag=ag, lig=getattr(mac, "nesine_lig", None) or mac.league or lig).items()
          if not gm._research_found(str(bas.get(k) or "").strip())}
    if ek:
        bas.update(ek)
        kaynaklar.append(f"{takim_arastirmasi.KAYNAK} - {day.isoformat()}")
    yz, yz_kaynak = yapay_zeka.basliklar(mac.key)
    for k, v in yz.items():
        eski = str(bas.get(k) or "").strip()
        bas[k] = f"{eski} | Haberlerden: {v}" if gm._research_found(eski) else v
        kaynaklar += [x for x in yz_kaynak[k] if x not in kaynaklar]
    basliklar = []
    for k in ARASTIRMA_SIRASI:
        etiket = gm.ARASTIRMA_BASLIKLARI.get(k, (k, ""))[0]
        metin = str(bas.get(k) or "").strip()
        basliklar.append({"anahtar": k, "baslik": etiket, "metin": metin if gm._research_found(metin) else ""})
    bulunan = sum(1 for b in basliklar if b["metin"])
    return {"basliklar": basliklar, "kaynaklar": kaynaklar, "bulunan": bulunan,
            "toplam": len(basliklar)}


def _mac_bilgisi(m: Any, lig: str | None) -> dict[str, Any]:
    ko = m.ko.astimezone(TSI)
    return {"anahtar": m.key, "ev": m.home, "dep": m.away, "baslama_utc": m.kickoff_utc,
            "gun": ko.date().isoformat(), "saat": f"{ko:%H:%M}", "lig": (lig_adi(m.league) if m.league else None) or lig,
            "lig_kodu": m.league, "lig_logo": MARKA_LIG.get(m.league or "")}


def _korner_paketi(m: Any, kaynak: str) -> dict[str, Any] | None:
    kk = m.korner_kart or {}
    if not kk:
        return None
    return {"kaynak": kaynak,
            "beklenen_korner": yuzde(kk.get("Beklenen korner")), "beklenen_kart": yuzde(kk.get("Beklenen kart")),
            "ev_korner": yuzde(kk.get("Beklenen ev korner")), "dep_korner": yuzde(kk.get("Beklenen dep korner")),
            "ev_kart": yuzde(kk.get("Beklenen ev kart")), "dep_kart": yuzde(kk.get("Beklenen dep kart")),
            "hakem": (m.korner_kart_hakem or {}).get("hakem"),
            "cizgiler": [{"ad": k, "p": yuzde(v)} for k, v in kk.items() if not k.startswith("Beklenen")]}


# ---------------------------------------------------------------------------------------------------- analizler
def _arastirma_hatasi(exc: Exception) -> str:
    from quantfoot.uygulama.yollar import gunluge_yaz

    gunluge_yaz("Otomatik araştırma", exc)
    return "kaynaklara ulaşılamadı; ayrıntı gunluk.txt'de"


class KapsamDisi(Exception):
    """Analiz yapılmadı: kadın maçı ya da kadın maçı olmadığı doğrulanamadı."""


def _bildir(ilerleme: Ilerleme | None, ad: str, durum: str) -> None:
    if ilerleme:
        ilerleme(ad, durum)


def fiyatli_analiz(day: dt.date, anahtar: str, now: dt.datetime | None = None, *, ilerleme: Ilerleme | None = None,
                   referans: Path | None = None, ag: bool = True) -> dict[str, Any]:
    """Keskin fiyatlı maç: gunun_maclari adımları tek maçta, sonra 20 aile ve otomatik araştırma."""
    gm = _gm()
    now = now or dt.datetime.now(dt.timezone.utc)
    ctx = yeni_ctx(day, now, referans)
    adimlar = adimlari_calistir(ctx, ["mac_listesi"], ilerleme)
    secili = [m for m in ctx.matches if m.key == anahtar]
    if not secili:
        raise LookupError("Maç güncel fiyat listesinde yok (başlamış ya da fiyatı kalkmış olabilir).")
    m = secili[0]
    refs = referanslar(referans).get("references") or []
    lig = _ham_lig(m, refs)
    if neden := kapsam_nedeni(m.home, m.away, lig, asdict(m)):
        raise KapsamDisi(neden)
    ctx.matches = [m]
    adimlar += adimlari_calistir(ctx, ["kapanis", "yari", "sezon_sonu", "korner_kart"], ilerleme)

    _bildir(ilerleme, "pazarlar", "basladi")
    book = None
    joint = (ctx.extra.get("joint_by_key") or {}).get(m.key)
    if joint is not None:
        from quantfoot.markets.market_book import build_market_book_from_joint

        book = build_market_book_from_joint(joint, division=m.league, calibrated_corner_card=m.korner_kart or None)
    duz = {**{_etiket(k): float(v) for fam, blk in (book or {}).items() if not fam.startswith("_")
              for k, v in (blk or {}).items() if isinstance(v, (int, float))},
           **m.yari, **m.kapanis}
    sadece_sonuc = m.ou25 is None
    neden_yok = ("Keskin 2.5 Alt/Üst fiyatı yok: gol pazarları yalnız MS fiyatından türeyeceği için gösterilmez "
                 "(günün maçları raporuyla aynı kural).") if sadece_sonuc else ""
    aileler = aileler_paketi(book, duz, sadece_sonuc=sadece_sonuc, neden_yok=neden_yok)
    _bildir(ilerleme, "pazarlar", "tamam")

    _bildir(ilerleme, "arastirma", "basladi")
    try:
        arastirma = arastirma_paketi(m, day, now, ag=ag, lig=lig)
        _bildir(ilerleme, "arastirma", "tamam")
    except Exception as exc:  # noqa: BLE001 - araştırma düşerse olasılıklar yine gösterilir
        arastirma = {"basliklar": [], "kaynaklar": [], "bulunan": 0, "toplam": 0,
                     "hata": _arastirma_hatasi(exc)}
        _bildir(ilerleme, "arastirma", "hata")

    age = m.price_age_h(now)
    eksikler = []
    if sadece_sonuc:
        eksikler.append("Keskin 2.5 fiyatı yok: gol, KG, skor, handikap, korner/kart aileleri gösterilmiyor.")
    elif not m.gol_taze(now):
        gol_yas = m.gol_yasi_h(now)
        eksikler.append(f"2.5 Alt/Üst fiyatı {f'{gol_yas:.1f} saatlik' if gol_yas is not None else 'zaman damgasız'} "
                        f"(sınır {gm.TAZE_FIYAT_SA:g} saat): gol, KG ve skor olasılıkları eski fiyata dayanıyor, "
                        "seçim için kullanılmaz.")
    if age is None or not 0 <= age <= gm.TAZE_FIYAT_SA:
        eksikler.append(f"Fiyat {gm.TAZE_FIYAT_SA:g} saatten eski: olasılıklar eski fiyata dayanıyor.")
    if not m.korner_kart and not sadece_sonuc:
        eksikler.append("Korner/kart modeli takımları arşivde bulamadı: korner ve kart lig tabanından.")
    eksikler += [n for n in m.notlar]
    eksikler += [f"{a['baslik']}: {a['not']}" for a in adimlar if a["durum"] == "hata"]
    if arastirma.get("hata"):
        eksikler.append(f"Otomatik araştırma çalışmadı ({arastirma['hata']}).")
    elif arastirma["toplam"] and arastirma["bulunan"] < arastirma["toplam"]:
        eksikler.append(f"Araştırma başlıklarının {arastirma['toplam'] - arastirma['bulunan']}/"
                        f"{arastirma['toplam']} tanesi ücretsiz kaynaklarda bulunamadı.")
    return {
        "tur": "fiyatli", "motor": "Kapanış + Yarı Motoru",
        "motor_notu": ("Keskin piyasa fiyatı var: Kapanış Motoru (1X2 + 2.5 fiyatına oturtulmuş skor tablosu) ve "
                       "Yarı Motoru (İY, 2Y, İY/MS). Günün maçları raporuyla aynı yol."),
        "mac": _mac_bilgisi(m, lig),
        "fiyat": {"kaynak": m.source, "x12": m.x12, "ou25": m.ou25, "ou25_kaynak": m.ou25_source,
                  "kaynaklar": m.sources, "yas_sa": None if age is None else round(age, 2),
                  "alindi_utc": m.fetched_utc, "ou25_alindi_utc": m.ou25_fetched_utc,
                  "ou25_eski": m.ou25 is not None and not m.gol_taze(now)},
        "ana": {k: yuzde(duz.get(k)) for k in ("MS 1", "MS X", "MS 2", "2.5 Üst", "KG Var")},
        "aileler": aileler, "skor_tablosu": None if sadece_sonuc else skor_tablosu(duz),
        "en_olasi_skorlar": m.skorlar, "iyms": iyms_tablosu(duz),
        "alt_ust": [] if sadece_sonuc else alt_ust_merdiveni(duz),
        "korner_kart": None if sadece_sonuc else _korner_paketi(m, "Korner/Kart modeli (takım formu + keskin fiyat)"),
        "arastirma": arastirma, "eksikler": eksikler, "adimlar": adimlar, "karne": karne_notlari(),
        "olusturma_utc": now.isoformat(timespec="seconds"),
    }


_TARIH_ONBELLEK: dict[str, Any] = {}
_TARIH_KILIT = threading.Lock()  # arşiv yüklemesi uzun sürer: referans okuyan açılış çağrısını bekletmesin


def _arsiv_gruplari(day: dt.date, now: dt.datetime) -> dict:
    from quantfoot.data.engine_archive import history

    k = day.isoformat()
    with _TARIH_KILIT:
        if k not in _TARIH_ONBELLEK:
            _TARIH_ONBELLEK.clear()
            _TARIH_ONBELLEK[k] = history(ROOT / "data", day, now)
        return _TARIH_ONBELLEK[k]


def arsiv_takimlari(ev: str, dep: str, day: dt.date, now: dt.datetime, lig: str | None = None):
    """İki takımı aynı yarışmanın yerel arşivinde bulur: (bölüm, ev, dep) ya da None.

    Lig verildiyse ``engine_archive.resolve``; yoksa iki takımın birlikte en çok maçı olan bölüm (ulusal lig
    kodları kupalardan önce)."""
    from quantfoot.data import engine_archive as ea

    groups = _arsiv_gruplari(day, now)
    if lig:
        pair, _ = ea.resolve({"home": ev, "away": dep, "league": lig}, groups)
        if pair:
            return pair
    adaylar = []
    for div, g in groups.items():
        pool = set(g.HomeTeam) | set(g.AwayTeam)
        h, a = ea.identify(ev, pool, div), ea.identify(dep, pool, div)
        if not h or not a or h == a:
            continue
        nh = int(((g.HomeTeam == h) | (g.AwayTeam == h)).sum())
        na = int(((g.HomeTeam == a) | (g.AwayTeam == a)).sum())
        if min(nh, na) < 4:
            continue
        son = max(g.loc[(g.HomeTeam == t) | (g.AwayTeam == t), "MatchDate"].max() for t in (h, a))
        adaylar.append((bool(_gm().FD_CODE.match(div)), son, min(nh, na), div, h, a))
    if not adaylar:
        return None
    adaylar.sort(reverse=True)
    _, _, _, div, h, a = adaylar[0]
    return div, h, a


def ilk_motor_analiz(ev: str, dep: str, day: dt.date, now: dt.datetime | None = None, *,
                     kickoff_utc: str | None = None, lig: str | None = None, ilerleme: Ilerleme | None = None,
                     ag: bool = True, not_: str = "") -> dict[str, Any]:
    """Keskin fiyatı olmayan maç: gunun_maclari.st_ilk_motor'un İlk Motor'u (yerel arşiv gol ortalamaları + Elo)."""
    from quantfoot.data import engine_archive as ea
    from quantfoot.markets.market_book import build_market_book_from_joint
    from quantfoot.models import yari_motoru as ym

    gm = _gm()
    now = now or dt.datetime.now(dt.timezone.utc)
    _bildir(ilerleme, "ilk_motor", "basladi")
    pair = arsiv_takimlari(ev, dep, day, now, lig)
    if not pair:
        _bildir(ilerleme, "ilk_motor", "hata")
        raise KapsamDisi(f"“{ev}” ve “{dep}” aynı yarışmanın yerel arşivinde (2023+, en az 4 maç) bulunamadı ve "
                         "keskin fiyat listesinde de yok. Maç doğrulanamadığı (kadın maçı olmadığı da) için "
                         "analiz yapılmadı.")
    div, h, a = pair
    group = _arsiv_gruplari(day, now)[div]
    probs, halves = ea.estimate_with_halves(group, h, a, day, division=div)
    grid = ea._estimate_grid(group, h, a, day)
    if not probs or grid is None:
        _bildir(ilerleme, "ilk_motor", "hata")
        raise KapsamDisi("İlk Motor bu iki takım için yeterli geçmiş bulamadı (son 25 maçta en az 4).")
    params = ym.load_params()
    joint = ym.joint(ym.fit_to_engine_grid(grid), params.table(div))
    _bildir(ilerleme, "ilk_motor", "tamam")

    _bildir(ilerleme, "pazarlar", "basladi")
    book = build_market_book_from_joint(gm._half_joint_to_h1_h2(joint), division=div)
    duz = {**{_etiket(k): float(v) for fam, blk in book.items() if not fam.startswith("_")
              for k, v in (blk or {}).items() if isinstance(v, (int, float))},
           **{k: float(v) for k, v in halves.items()}, **{k: float(v) for k, v in probs.items()}}
    aileler = aileler_paketi(book, duz, sadece_sonuc=False, neden_yok="")
    for aile in aileler:
        if aile["no"] in ("18", "19") and aile["durum"] == "hesaplandı":
            aile["neden"] = "Lig tabanı: takıma özel korner/kart modeli keskin fiyat ister."
    _bildir(ilerleme, "pazarlar", "tamam")

    son = min(group.loc[(group.HomeTeam == t) | (group.AwayTeam == t), "MatchDate"].max().date() for t in (h, a))
    ko = kickoff_utc or dt.datetime.combine(day, dt.time(12), tzinfo=TSI).astimezone(dt.timezone.utc).isoformat()
    mac = gm.Match(home=ev, away=dep, kickoff_utc=ko, league=div if gm.FD_CODE.match(div) else None,
                   source="İlk Motor", x12=[], ou25=None)
    _bildir(ilerleme, "arastirma", "basladi")
    try:
        arastirma = arastirma_paketi(mac, day, now, ag=ag, lig=lig or div)
        _bildir(ilerleme, "arastirma", "tamam")
    except Exception as exc:  # noqa: BLE001
        arastirma = {"basliklar": [], "kaynaklar": [], "bulunan": 0, "toplam": 0,
                     "hata": _arastirma_hatasi(exc)}
        _bildir(ilerleme, "arastirma", "hata")
    eksikler = ["Keskin piyasa fiyatı yok: olasılıklar yalnız yerel arşivdeki sonuçlardan; "
                "fiyatlı maçlara göre güven düşük."]
    if (day - son).days > 90:
        eksikler.append(f"Arşivdeki son maç {son}: 90 günden eski, form bilgisi bayat.")
    elif (day - son).days > 30:
        eksikler.append(f"Arşivdeki son maç {son}: son 30 günün maçları eksik olabilir (ya da lig arada).")
    eksikler.append("Korner ve kart lig tabanından (takıma özel model keskin fiyat ister).")
    if not_:
        eksikler.insert(0, not_)
    if arastirma.get("hata"):
        eksikler.append(f"Otomatik araştırma çalışmadı ({arastirma['hata']}).")
    lig_ad = lig or lig_adi(div) or div
    bilgi = _mac_bilgisi(mac, lig_ad)
    bilgi["arsiv"] = {"bolum": div, "ev": h, "dep": a, "son_veri": str(son)}
    if not kickoff_utc:
        bilgi["saat"] = None
    return {
        "tur": "ilk_motor", "motor": "İlk Motor",
        "motor_notu": ("Keskin fiyat yok: İlk Motor yerel arşivden (2023+) zaman ağırlıklı gol ortalamaları, "
                       "lig içi Elo ve takımların geçmiş maç fiyatlarıyla, öğrenilmiş modelle skor tablosu kurar; yarılar Yarı Motoru'nun İY | MS tablosundan. "
                       "Günün maçları raporundaki fiyatsız maç yolu."),
        "mac": bilgi, "fiyat": None,
        "ana": {k: yuzde(duz.get(k)) for k in ("MS 1", "MS X", "MS 2", "2.5 Üst", "KG Var")},
        "aileler": aileler, "skor_tablosu": skor_tablosu(duz),
        "en_olasi_skorlar": gm.score_predictions(grid, halves, has_goal_price=False),
        "iyms": iyms_tablosu(duz), "alt_ust": alt_ust_merdiveni(duz), "korner_kart": None,
        "arastirma": arastirma, "eksikler": eksikler,
        "adimlar": [{"ad": "ilk_motor", "baslik": ADIM_ADLARI["ilk_motor"], "durum": "tamam",
                     "not": f"{lig_ad}: {h} - {a}, son veri {son}", "sn": 0}],
        "karne": {}, "olusturma_utc": now.isoformat(timespec="seconds"),
    }


def referans_bul(ev: str, dep: str, now: dt.datetime, *, referans: Path | None = None,
                 gun_siniri: int = 10) -> tuple[dict | None, bool]:
    """Fiyat listesinde iki takımın başlamamış en yakın maçı: (satır, takımlar ters mi). Kadın satırları atlanır."""
    from quantfoot.data.fixture_identity import fixture_similarity
    from quantfoot.data.sharp_sources import checked_reference

    gm = _gm()
    best = None
    for raw in referanslar(referans).get("references") or []:
        ref = checked_reference(raw, now)
        if ref is None or excluded(ref):
            continue
        try:
            ko = gm._utc(ref["kickoff_utc"])
        except (KeyError, TypeError, ValueError):
            continue
        if not now < ko <= now + dt.timedelta(days=gun_siniri):
            continue
        for ters, (x, y) in enumerate(((ev, dep), (dep, ev))):
            s = min(fixture_similarity(x, str(ref.get("home") or "")), fixture_similarity(y, str(ref.get("away") or "")))
            if s >= gm.SAME_MATCH_SIM and (best is None or (ko, -s) < (best[0], -best[1])):
                best = (ko, s, ref, bool(ters))
    return (best[2], best[3]) if best else (None, False)


def elle_analiz(ev: str, dep: str, now: dt.datetime | None = None, *, ilerleme: Ilerleme | None = None,
                referans: Path | None = None, ag: bool = True) -> dict[str, Any]:
    """Kullanıcının yazdığı iki takım: kapsam denetimi → fiyat listesi → Kapanış + Yarı ya da İlk Motor."""
    gm = _gm()
    now = now or dt.datetime.now(dt.timezone.utc)
    ev_ad, dep_ad = takma_ad_coz(ev), takma_ad_coz(dep)
    _bildir(ilerleme, "kapsam", "basladi")
    if neden := kapsam_nedeni(ev, dep) or kapsam_nedeni(ev_ad, dep_ad):
        _bildir(ilerleme, "kapsam", "hata")
        raise KapsamDisi(neden)
    _bildir(ilerleme, "kapsam", "tamam")

    _bildir(ilerleme, "eslestir", "basladi")
    ref, ters = referans_bul(ev_ad, dep_ad, now, referans=referans)
    not_ = ""
    if ref is not None:
        ko = gm._utc(ref["kickoff_utc"])
        day = ko.astimezone(TSI).date()
        olaylar = espn_gunu(day) if ag else []
        hit = espn_eslestir(str(ref["home"]), str(ref["away"]), ref["kickoff_utc"], olaylar) if olaylar else None
        if (hit and hit["kadin"]) or kapsam_nedeni(str(ref["home"]), str(ref["away"]), lig_adi(ref.get("league")), ref):
            _bildir(ilerleme, "eslestir", "hata")
            raise KapsamDisi("Kadın futbolu kapsam dışı: bu maç tahmin edilmez ve incelenmez.")
        _bildir(ilerleme, "eslestir", "tamam")
        ctx = yeni_ctx(day, now, referans)
        adimlari_calistir(ctx, ["mac_listesi"])
        key = next((m.key for m in ctx.matches if gm.same_match(
            {"home": m.home, "away": m.away, "kickoff_utc": m.kickoff_utc}, ref)), None)
        if key:
            out = fiyatli_analiz(day, key, now, ilerleme=ilerleme, referans=referans, ag=ag)
            if ters:
                out["eksikler"].insert(0, f"Ev sahibi fiyat listesine göre {out['mac']['ev']}: takım sırası "
                                          "düzeltildi.")
            if hit:
                out["mac"].update(logo_ev=hit["home"]["logo"], logo_dep=hit["away"]["logo"],
                                  lig=out["mac"]["lig"] or hit.get("lig"))
            return out
        not_ = ("Maç fiyat listesinde var ama günün maçları süzgecinden geçmedi (fiyat eski, marj bozuk ya da "
                "güvenilir kaynak değil): İlk Motor kullanıldı.")
        ev_ad, dep_ad = str(ref["home"]), str(ref["away"])
        return _ilk_motor_espnli(ev_ad, dep_ad, day, now, ref["kickoff_utc"], lig_adi(ref.get("league")),
                                 hit, ilerleme, ag, not_)
    # Fiyat listesinde yok: ESPN'de önümüzdeki günlerde maçı ara (saat, lig ve kapsam denetimi için).
    hit, day = None, tsi_gunu(now)
    if ag:
        for i in range(8):
            d = tsi_gunu(now) + dt.timedelta(days=i)
            for ters_dene, (x, y) in enumerate(((ev_ad, dep_ad), (dep_ad, ev_ad))):
                h = espn_eslestir(x, y, None, espn_gunu(d))
                if h:
                    hit, day = h, d
                    if ters_dene:
                        ev_ad, dep_ad = dep_ad, ev_ad
                        not_ = "Ev sahibi ESPN fikstürüne göre düzeltildi."
                    break
            if hit:
                break
    if hit and hit["kadin"]:
        _bildir(ilerleme, "eslestir", "hata")
        raise KapsamDisi("Kadın futbolu kapsam dışı: ESPN bu maçı kadın yarışması olarak listeliyor.")
    _bildir(ilerleme, "eslestir", "tamam")
    if hit:
        try:
            gun_utc = gm._utc(hit["utc"])
            if gun_utc <= now:
                hit = None
            else:
                day = gun_utc.astimezone(TSI).date()
        except (TypeError, ValueError, KeyError):
            hit = None
    return _ilk_motor_espnli(ev_ad, dep_ad, day, now, hit["utc"] if hit else None, hit.get("lig") if hit else None,
                             hit, ilerleme, ag, not_)


def _ilk_motor_espnli(ev, dep, day, now, kickoff, lig, hit, ilerleme, ag, not_):
    out = ilk_motor_analiz(ev, dep, day, now, kickoff_utc=kickoff, lig=None, ilerleme=ilerleme, ag=ag, not_=not_)
    if lig:
        out["mac"]["lig"] = lig
    if hit:
        out["mac"].update(logo_ev=hit["home"]["logo"], logo_dep=hit["away"]["logo"])
    elif not kickoff:
        out["eksikler"].insert(0, "Maç önümüzdeki 8 günün ESPN fikstüründe bulunamadı: saat yok, olasılıklar bugün "
                                  "oynansaydı diye hesaplandı.")
    return out


def analiz_kimligi(sonuc: dict[str, Any]) -> str:
    m = sonuc.get("mac") or {}
    base = f"{m.get('gun')}-{m.get('ev')}-{m.get('dep')}-{sonuc.get('olusturma_utc')}"
    return hashlib.sha1(base.encode("utf-8")).hexdigest()[:12]
