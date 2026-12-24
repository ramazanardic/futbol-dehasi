"""ESPN'in herkese açık maç özetinden tüm erkek liglerinin maç istatistiği arşivi.

``data/matches.csv`` yalnız football-data kapsamındaki 38 ligi tutar; Nesine bülteninde ise her gün 150'yi aşkın lig
vardır. ESPN'in ``soccer/all`` skor tablosu yaklaşık 100 yarışmayı kapsar ve bunların çoğunda maç özeti şut, isabetli
şut, korner, faul, sarı/kırmızı kart verir (Şampiyonlar/Avrupa/Konferans Ligi, Suudi, Hindistan, Güney Amerika,
Afrika, kupalar...). Bu modül o maçları ``data/arsiv/espn_istatistik.csv.gz`` dosyasına ekler.

Kurallar:
- Kadın futbolu alınmaz: yarışma adı (``fixture_scope``) ve ESPN kodu (``.w.``, ``women``) iki kez denetlenir.
- Yalnız bitmiş maçlar; satır bir kez yazılır (ESPN olay kimliğiyle tekil), var olan satır değişmez.
- İstatistiği olmayan maç da skoruyla yazılır (istatistik hücreleri boş); sayı uydurulmaz. ESPN'in bütün sayıları 0
  gönderdiği maç da istatistiksizdir.
- Skor 90 dakikanın skorudur; ``bitis`` maçın nasıl bittiğini söyler (FT, AET, PEN; "?" kanıt yok). İlk yarı yalnız gol dakikası ya da
  dolu istatistik doğruluyorsa yazılır (sonuçlandırmadaki kanıt kuralı): ESPN küçük liglerde bilinmeyen devreye 0 yazar.
- 24 Aralık 2026 öncesi satırlarda ``bitis`` boştur; ``onar`` uzatmaya gidebilen yarışmaları yeniden okuyup doldurur.
- Ağ ya da kaynak hatası satır üretmez ve hata fırlatmaz: o gün/olay atlanır, sayaçta görünür.
"""

from __future__ import annotations

import csv
import datetime as dt
import gzip
import io
import re
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping

from quantfoot.data.fixture_scope import excluded
from quantfoot.paths import REPO_ROOT
from quantfoot.data.ad_anahtari import ascii_katla
from quantfoot.data.ulke import kita, lig_ulkesi, parantez_ulkesi, yarisma_ulkesi

DOSYA = REPO_ROOT / "data" / "arsiv" / "espn_istatistik.csv.gz"
SKOR_TABLOSU = "https://site.api.espn.com/apis/site/v2/sports/soccer/all/scoreboard"
OZET = "https://site.api.espn.com/apis/site/v2/sports/soccer/all/summary"
KAYNAK = "ESPN maç özeti (site.api.espn.com)"

# ESPN istatistik adı -> sütun eki
ISTATISTIK = {"totalShots": "sut", "shotsOnTarget": "isabet", "wonCorners": "korner", "foulsCommitted": "faul",
              "yellowCards": "sari", "redCards": "kirmizi", "possessionPct": "topa_sahip"}
SUTUNLAR = (["olay", "tarih", "saat_utc", "lig_kodu", "lig", "ev", "dep", "ev_gol", "dep_gol", "iy_ev", "iy_dep"]
            + [f"{y}_{s}" for s in ISTATISTIK.values() for y in ("ev", "dep")] + ["bitis"])
_STAT_SUTUN = [f"{y}_{s}" for s in ISTATISTIK.values() for y in ("ev", "dep")]
_SAYIM = [f"{y}_{s}" for s in ("sut", "korner", "faul") for y in ("ev", "dep")]
_DUZ_LIG = re.compile(r"[a-z]{3}\.\d")  # "tur.1": uzatması olmayan lig; kupa, eleme ve hazırlık kodları bu biçimde değil
_KADIN_KOD = re.compile(r"(?:^|\.)w(?:\.|$)|wom|wchamp|femen|frauen|reina", re.I)


def kadin_mi(lig_kodu: str, lig: str, ev: str = "", dep: str = "") -> bool:
    return bool(_KADIN_KOD.search(lig_kodu or "")) or excluded(
        {"league_code": lig_kodu, "league": lig, "home": ev, "away": dep})


def _sayi(x: Any) -> float | None:
    try:
        v = float(str(x).replace("%", "").strip())
    except (TypeError, ValueError):
        return None
    return v if v == v and v >= 0 else None


def _bos(x: Any) -> bool:
    return x in ("", None)


def temizle(satir: dict[str, Any]) -> dict[str, Any]:
    """Hepsi 0 gelen istatistiği ve kanıtı olmayan ilk yarıyı boşaltır (yazarken ve eski satırı okurken)."""
    if not any((_sayi(satir.get(k)) or 0) > 0 for k in _SAYIM):
        for k in _STAT_SUTUN:
            satir[k] = ""
        if _bos(satir.get("bitis")):  # kanıt kuralından önce yazılmış satır: devre skoru bilinmiyor
            satir["iy_ev"] = satir["iy_dep"] = ""
    return satir


def ozet_satiri(olay: Mapping[str, Any], ozet: Mapping[str, Any] | None) -> dict[str, Any] | None:
    """Skor tablosu olayı + (varsa) özet -> arşiv satırı; bitmemiş, eksik ya da kadın maçı ``None``."""
    from quantfoot.data.arsiv import espn_completed_phase
    from quantfoot.evaluation.settlement import parse_espn_score_evidence

    comp = (olay.get("competitions") or [{}])[0]
    durum = (comp.get("status") or olay.get("status") or {}).get("type") or {}
    if not durum.get("completed"):
        return None
    kanit = parse_espn_score_evidence(ozet, str(olay.get("id") or "") or None) if ozet else {}
    if kanit.get("result_conflict"):
        return None
    bitis = kanit.get("status") if kanit.get("completed") else espn_completed_phase(durum)
    cs = {c.get("homeAway"): c for c in comp.get("competitors") or [] if isinstance(c, Mapping)}
    if "home" not in cs or "away" not in cs:
        return None
    ev, dep = (str((cs[k].get("team") or {}).get("displayName") or "").strip() for k in ("home", "away"))
    lig_bilgi = ((ozet or {}).get("header") or {}).get("league") or {}
    lig_kodu = str(lig_bilgi.get("slug") or (olay.get("season") or {}).get("slug") or "")
    lig = str(lig_bilgi.get("name") or "")
    eg, dg = _sayi(cs["home"].get("score")), _sayi(cs["away"].get("score"))
    if kanit.get("completed"):
        eg, dg = kanit["ft90"]
    elif bitis != "FT":
        return None  # uzatmaya giden maçın 90 dakika skoru bilinmiyor
    if not ev or not dep or eg is None or dg is None or kadin_mi(lig_kodu, lig, ev, dep):
        return None
    zaman = str(comp.get("date") or olay.get("date") or "")
    try:
        t = dt.datetime.fromisoformat(zaman.replace("Z", "+00:00")).astimezone(dt.timezone.utc)
    except ValueError:
        return None
    satir: dict[str, Any] = {"olay": str(olay.get("id") or ""), "tarih": t.date().isoformat(), "saat_utc": t.strftime("%H:%M"),
                             "lig_kodu": lig_kodu, "lig": lig, "ev": ev, "dep": dep, "ev_gol": int(eg), "dep_gol": int(dg), "bitis": bitis}
    ev_id = str((cs["home"].get("team") or {}).get("id") or "")
    dep_id = str((cs["away"].get("team") or {}).get("id") or "")
    if ozet:
        if kanit.get("completed") and kanit.get("ht"):
            satir["iy_ev"], satir["iy_dep"] = kanit["ht"]
        for takim in ((ozet.get("boxscore") or {}).get("teams") or []):
            tid = str((takim.get("team") or {}).get("id") or "")
            yon = "ev" if tid == ev_id else "dep" if tid == dep_id else None
            if yon is None:
                continue
            for s in takim.get("statistics") or []:
                ek = ISTATISTIK.get(str(s.get("name")))
                if ek and (v := _sayi(s.get("displayValue"))) is not None:
                    satir[f"{yon}_{ek}"] = v
        for y in ("ev", "dep"):  # tutarsız şut/isabet satırı yazılmaz (şema kuralı)
            if satir.get(f"{y}_isabet") is not None and satir.get(f"{y}_sut") is not None \
                    and satir[f"{y}_isabet"] > satir[f"{y}_sut"]:
                satir.pop(f"{y}_isabet")
    return temizle(satir) if satir.get("ev_sut") is not None or satir.get("dep_sut") is not None else satir


def oku(yol: Path = DOSYA) -> list[dict[str, str]]:
    if not yol.is_file():
        return []
    with gzip.open(yol, "rt", encoding="utf-8", newline="") as fh:
        return [temizle({**dict.fromkeys(SUTUNLAR, ""), **r}) for r in csv.DictReader(fh)
                if not kadin_mi(r.get("lig_kodu", ""), r.get("lig", ""), r.get("ev", ""), r.get("dep", ""))]


def yaz(satirlar: Iterable[Mapping[str, Any]], yol: Path = DOSYA) -> None:
    satirlar = [r for r in satirlar if not kadin_mi(str(r.get("lig_kodu") or ""), str(r.get("lig") or ""),
                                                   str(r.get("ev") or ""), str(r.get("dep") or ""))]
    sirali = sorted(satirlar, key=lambda r: (str(r.get("tarih")), str(r.get("saat_utc")), str(r.get("olay"))))
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=SUTUNLAR, lineterminator="\n", extrasaction="ignore")
    w.writeheader()
    for r in sirali:
        w.writerow({k: ("" if r.get(k) is None else r[k]) for k in SUTUNLAR})
    out = io.BytesIO()
    with gzip.GzipFile(fileobj=out, mode="wb", mtime=0) as gz:
        gz.write(buf.getvalue().encode("utf-8"))
    yol.parent.mkdir(parents=True, exist_ok=True)
    gecici = yol.with_suffix(yol.suffix + ".tmp")
    gecici.write_bytes(out.getvalue())
    gecici.replace(yol)


def _varsayilan_get() -> Callable[[str, dict], dict | None]:
    import requests

    oturum = requests.Session()
    oturum.headers["User-Agent"] = "QuantFoot/3.0 (kisisel futbol arastirmasi)"

    def get(url: str, params: dict) -> dict | None:
        for deneme in range(3):
            try:
                r = oturum.get(url, params=params, timeout=15)
                if r.status_code == 200:
                    return r.json()
                if r.status_code in (400, 404):
                    return None
            except (requests.RequestException, ValueError):
                pass
            time.sleep(1.0 + deneme)
        return None
    return get


def guncelle(baslangic: dt.date, bitis: dt.date, *, yol: Path = DOSYA, get: Callable[[str, dict], dict | None] | None = None,
             bekle: float = 0.05, en_fazla: int | None = None, kaydet_her: int = 500,
             log: Callable[[str], None] = print) -> dict[str, int]:
    """``baslangic``–``bitis`` (dahil) günlerindeki bitmiş erkek maçlarını ekler; var olan olaylar atlanır."""
    get = get or _varsayilan_get()
    mevcut = {r["olay"]: r for r in oku(yol)}
    sayac = {"gun": 0, "gun_okunamadi": 0, "yeni": 0, "istatistikli": 0, "ozet_okunamadi": 0, "kadin_ya_da_eksik": 0}
    gun = baslangic
    bekleyen = 0
    while gun <= bitis and (en_fazla is None or sayac["yeni"] < en_fazla):
        sayac["gun"] += 1
        tablo = get(SKOR_TABLOSU, {"dates": gun.strftime("%Y%m%d"), "limit": 1000})
        if not isinstance(tablo, dict):
            sayac["gun_okunamadi"] += 1
        for olay in (tablo or {}).get("events") or []:
            oid = str(olay.get("id") or "")
            if not oid or oid in mevcut:
                continue
            if en_fazla is not None and sayac["yeni"] >= en_fazla:
                break
            if not ((olay.get("status") or {}).get("type") or {}).get("completed"):
                continue
            ozet = get(OZET, {"event": oid})
            if ozet is None:
                sayac["ozet_okunamadi"] += 1
            satir = ozet_satiri(olay, ozet if isinstance(ozet, dict) else None)
            if satir is None:
                sayac["kadin_ya_da_eksik"] += 1
                continue
            mevcut[oid] = satir
            sayac["yeni"] += 1
            bekleyen += 1
            sayac["istatistikli"] += satir.get("ev_sut") is not None
            if bekle:
                time.sleep(bekle)
            if bekleyen >= kaydet_her:  # uzun taramada ara kayıt: kesilirse emek kaybolmasın
                yaz(mevcut.values(), yol)
                bekleyen = 0
                log(f"{gun}: {sayac['yeni']} yeni maç ({sayac['istatistikli']} istatistikli)")
        gun += dt.timedelta(days=1)
    if bekleyen or not yol.is_file():
        yaz(mevcut.values(), yol)
    sayac["toplam"] = len(mevcut)
    return sayac


def onar(*, yol: Path = DOSYA, get: Callable[[str, dict], dict | None] | None = None, en_fazla: int = 600,
         bekle: float = 0.05) -> dict[str, int]:
    """``bitis`` sütunu olmadan yazılmış, uzatmaya gidebilecek maçları en yeniden başlayarak yeniden okur.

    Özet 90 dakika skorunu, bitişi ve doğrulanmış ilk yarıyı verir; istatistik hücreleri olduğu gibi kalır."""
    from quantfoot.evaluation.settlement import parse_espn_score_evidence

    get = get or _varsayilan_get()
    satirlar = oku(yol)
    bekleyen = [r for r in satirlar if _bos(r.get("bitis")) and not _DUZ_LIG.fullmatch(r.get("lig_kodu") or "")]
    bekleyen.sort(key=lambda r: r.get("tarih") or "", reverse=True)
    sayac = {"sorulan": 0, "onarilan": 0, "skoru_degisen": 0, "kanitsiz": 0, "kalan": len(bekleyen)}
    for r in bekleyen[:en_fazla]:
        sayac["sorulan"] += 1
        ozet = get(OZET, {"event": r["olay"]})
        kanit = parse_espn_score_evidence(ozet, r["olay"]) if isinstance(ozet, dict) else {}
        if not isinstance(ozet, dict):
            continue  # ağ hatası: sonraki turda yeniden sorulur
        if not kanit.get("completed"):
            r["bitis"], r["iy_ev"], r["iy_dep"] = "?", "", ""  # özet kanıt vermiyor: bir daha sorma, 90 dakika sayma
            sayac["kanitsiz"] += 1
            continue
        skor = [str(x) for x in kanit["ft90"]]
        sayac["skoru_degisen"] += skor != [str(r["ev_gol"]), str(r["dep_gol"])]
        r["ev_gol"], r["dep_gol"] = skor
        r["iy_ev"], r["iy_dep"] = kanit["ht"] or ("", "")
        r["bitis"] = kanit["status"]
        sayac["onarilan"] += 1
        if bekle:
            time.sleep(bekle)
    if sayac["onarilan"] or sayac["kanitsiz"]:
        yaz(satirlar, yol)
    sayac["kalan"] -= sayac["onarilan"] + sayac["kanitsiz"]
    return sayac


_PARANTEZ = re.compile(r"\([^)]*\)\s*$")
_MILLI = re.compile(r"^fifa\.(?:world|friendly)|^uefa\.(?:nations|euro(?:\.|_|$))|\.(?:nations|gold|asian|america|championship)|^global\.gulf")
_GENEL = frozenset({"deportivo", "sport", "sporting", "racing", "rangers", "olimpia", "nacional", "independiente", "municipal"})
_ULKE_LIGI = re.compile(r"[a-z]{3}\.(?:usl\.l?)?\d")  # "tur.1", "usa.usl.l1": ülke ligi; kupa ve play-off kodu değil
LIG_GUNCEL_GUN = 120  # takımın son lig maçı bundan eskiyse bugünkü ligi bilinmiyor sayılır
# Kıta kulüp kupası -> ESPN kodu; ad önce kıtayı söylüyorsa ("Afrika (CAF) Şampiyonlar Ligi") o kıtanınki
_KITA_KUPASI = ((r"\bcaf\b.*sampiyonlar", "caf.champions"), (r"\bcaf\b.*konfederasyon|konfederasyon kupasi", "caf.confed"),
                (r"\bafc\b.*(?:ligi 2|iki)", "afc.cup"), (r"\bafc\b.*sampiyonlar", "afc.champions"),
                (r"libertadores", "conmebol.libertadores"), (r"sudamericana", "conmebol.sudamericana"),
                (r"^(?:uefa )?(?:sampiyonlar ligi|champions league)", "uefa.champions"),
                (r"^(?:uefa )?(?:avrupa )?(?:konferans ligi|(?:europa )?conference league)", "uefa.europa.conf"),
                (r"^(?:uefa )?(?:avrupa ligi|europa league)", "uefa.europa"))
# football-data lig kodu -> ESPN kodu (24 Ara 2026: 395 maçta takımların ligiyle karşılaştırıldı, çelişki yok)
_FD_ESPN = {"E0": "eng.1", "E1": "eng.2", "E2": "eng.3", "E3": "eng.4", "EC": "eng.5", "SC0": "sco.1", "SC1": "sco.2",
            "SP1": "esp.1", "SP2": "esp.2", "I1": "ita.1", "I2": "ita.2", "D1": "ger.1", "D2": "ger.2", "F1": "fra.1",
            "F2": "fra.2", "N1": "ned.1", "B1": "bel.1", "P1": "por.1", "T1": "tur.1", "G1": "gre.1"}
_KUPA = re.compile(r"\bhazirlik|\bdostluk|\bfriendl|\bkupa|\bcup\b|\bcopa\b|\bcoppa\b|\bcoupe\b|\bpokal\b|\btaca\b|\btrophy\b")
_BAS_HARF = re.compile(r"^([A-Za-zÇĞİÖŞÜçğıöşü])\.\s*\S")
_KITA_KULUP = re.compile(r"sampiyonlar ligi|avrupa ligi|konferans ligi|libertadores|sudamericana|konfederasyon kupasi")


def mac_ulkesi(ad: str, lig: str | None) -> str | None:
    """Takımın ülkesi: önce adındaki kısaltma ("AL Hilal (Sdn)"), sonra maçın ligi."""
    return parantez_ulkesi(ad) or lig_ulkesi(lig or "")


def kita_kupasi(lig: str | None) -> str | None:
    """Maçın yarışması tanınan bir kıta kulüp kupasıysa ESPN kodu."""
    ad = ascii_katla(lig or "").replace("-", " ")
    return next((k for desen, k in _KITA_KUPASI if re.search(desen, ad)), None)


def _kelimeler(ad: str) -> set[str]:
    duz = ascii_katla(ad)
    return {k[:3] for k in re.findall(r"[a-z0-9]+", duz) if len(k) >= 3 and k not in {"club", "the", "united", "city"}}


class Arsiv:
    """Arşivi bir kez okuyup takım adı dizini kurar; sorgular ``once`` gününden önceki maçlarla sınırlıdır (sızıntı yok)."""

    def __init__(self, satirlar: Iterable[Mapping[str, str]]):
        self.satirlar = sorted((dict(r) for r in satirlar), key=lambda r: r.get("tarih", ""), reverse=True)
        self.takimlar: dict[str, list[tuple[dict, str]]] = {}
        for r in self.satirlar:
            for yon in ("ev", "dep"):
                self.takimlar.setdefault(r.get(yon, ""), []).append((r, yon))
        self._bul_onbellek: dict[tuple[str, str | None, bool], str | None] = {}
        self.milli = {t for t, rows in self.takimlar.items() if any(_MILLI.search(r.get("lig_kodu", "")) for r, _ in rows)}
        # takım adı -> ulusal lig ya da kupalarda oynadığı ülkeler; yalnız kıta kupası ya da hazırlık maçı olanda boş
        self.ulkeler = {t: {u for r, _ in rows if (u := yarisma_ulkesi(r.get("lig_kodu", "")))} for t, rows in self.takimlar.items()}
        # Birinci ligi arşivde olan ülkeler: kıta kupasına giden kulüpleri o ligde de görünür.
        self.ligli = {u for r in self.satirlar if re.fullmatch(r"[a-z]{3}\.1", k := r.get("lig_kodu", "")) and (u := yarisma_ulkesi(k))}
        self._kelime: dict[str, set[str]] = {}
        for t in self.takimlar:
            for k in _kelimeler(t):
                self._kelime.setdefault(k, set()).add(t)

    @classmethod
    def yukle(cls, yol: Path = DOSYA) -> "Arsiv":
        return cls(oku(yol))

    def maclari(self, takim: str, ad: str, lig: str | None = None) -> list[tuple[dict, str]]:
        """``takim_bul``un bulduğu takımın satırları; aynı adı taşıyan başka ülke kulübünün maçları ("Santos") çıkarılır."""
        ulke = mac_ulkesi(ad, lig)
        rows = self.takimlar.get(takim, [])
        if ulke is None or len(self.ulkeler.get(takim, ())) < 2:
            return rows
        return [(r, y) for r, y in rows if (yarisma_ulkesi(r["lig_kodu"]) or ulke) == ulke
                and ulke in (kita(r["lig_kodu"]) or {ulke})]

    def takim_bul(self, ad: str, lig: str | None = None) -> str | None:
        """Arşivdeki takım adı; emin olunamazsa ``None`` (yanlış takımın verisi, verisizlikten kötüdür).

        ``lig`` maçın ligidir (Nesine adı ya da football-data kodu): ülkesi biliniyorsa yalnız o ülkede oynayan kulüpler
        adaydır ("Barcelona (Ekv)" İspanya'nın Barcelona'sı, "U. Chile" Şili milli takımı değildir). Ülke bilinmiyorsa
        (kıta kupası, hazırlık) birden çok ülkede geçen ad belirsizdir.

        Tam/takma ad eşleşmesi (1,0) tek ise kabul edilir. Benzerlik 0,9 ve üstü kabul edilir; yalnız alt küme eşleşmesi (0,88: "Tottenham" ~ "Tottenham Hotspur") en az
        6 harfli adda kabul edilir. Bu iki durumda ikinci en iyi aday 0,85'e ulaşıyorsa ad belirsiz sayılır.
        """
        ulke = mac_ulkesi(ad, lig)
        kulup = ulke is not None or bool(_KITA_KULUP.search(ascii_katla(lig or "")))

        def uygun(t: str) -> bool:
            u = self.ulkeler[t]
            if kulup and not u and t in self.milli:
                return False
            if not ulke:
                return len(u) < 2
            if u:
                return ulke in u
            kitalar = [k for r, _ in self.takimlar[t] if (k := kita(r["lig_kodu"]))]
            # Suudi ligi arşivde varken yalnız Asya kupasında görünen kulüp (Katar'ın Al-Rayyan'ı) Suudi değildir.
            return all(ulke in k for k in kitalar) and not (kitalar and ulke in self.ligli)

        if ad in self.takimlar and uygun(ad):
            return ad
        anahtar = (ad, ulke, kulup)
        if anahtar not in self._bul_onbellek:
            from quantfoot.data.fixture_identity import fixture_similarity

            yalin = _PARANTEZ.sub("", ad).strip() if parantez_ulkesi(ad) else ad
            adaylar = set().union(*(self._kelime.get(k, set()) for k in _kelimeler(yalin)))  # ortak kelimesi olanlar
            uzun = len(re.sub(r"[^A-Za-z0-9]", "", ad)) >= 6

            def sec(adlar: Iterable[str]) -> str | None:
                puanlar = sorted(((fixture_similarity(yalin, t), t) for t in adlar), reverse=True)
                if not puanlar:
                    return None
                (p1, t1), p2 = puanlar[0], (puanlar[1][0] if len(puanlar) > 1 else 0.0)
                return t1 if (p1 >= .99 and p2 < .99) or (p2 < .85 and (p1 >= .9 or (p1 >= .88 and uzun))) else None

            sonuc = sec(t for t in adaylar if t and uygun(t))
            if sonuc and ascii_katla(sonuc) in _GENEL and ascii_katla(yalin) != ascii_katla(sonuc):
                sonuc = None  # "Deportivo Maritimo", "Deportivo" (La Coruña) değildir
            # "D. Tirana" (Dinamo), "SK Tirana" değildir: baş harf bulunan adda yoksa kulüp aynı şehrin başka takımı olabilir.
            if sonuc and (h := _BAS_HARF.match(yalin)) and fixture_similarity(yalin, sonuc) < .99 and not any(
                    k.startswith(ascii_katla(h[1])) for k in ascii_katla(sonuc).split()):
                sonuc = None
            # Ülkesi arşivden bilinmeyen aday (yalnız hazırlık/kıta maçı): bütün kulüpler içinde de tek olmalı.
            if ulke and sonuc and not self.ulkeler[sonuc] and sec(t for t in adaylar if t and t not in self.milli) != sonuc:
                sonuc = None
            self._bul_onbellek[anahtar] = sonuc
        return self._bul_onbellek[anahtar]

    def takim_ortalamalari(self, ad: str, once: dt.date, *, son: int = 10, lig: str | None = None) -> dict[str, Any] | None:
        """Son ``son`` istatistikli maçta takımın yaptığı/rakibin yaptığı şut, korner, kart adedi, faul ortalaması."""
        bulunan = self.takim_bul(ad, lig)
        if not bulunan:
            return None
        g = once.isoformat()
        maclar = [(r, y) for r, y in self.maclari(bulunan, ad, lig) if r.get("tarih", "") < g and r.get("ev_sut") not in ("", None)][:son]
        if len(maclar) < 3:
            return None

        def ort(ek: str, kendi: bool) -> float | None:
            v = []
            for r, y in maclar:
                taraf = y if kendi else ("dep" if y == "ev" else "ev")
                if ek == "kart":
                    s, k = _sayi(r.get(f"{taraf}_sari")), _sayi(r.get(f"{taraf}_kirmizi"))
                    x = None if s is None else s + (k or 0.0)
                else:
                    x = _sayi(r.get(f"{taraf}_{ek}"))
                if x is not None:
                    v.append(x)
            return round(sum(v) / len(v), 1) if len(v) >= 3 else None

        return {"takim": bulunan, "n": len(maclar), "son_tarih": maclar[0][0]["tarih"], "lig_kodu": maclar[0][0]["lig_kodu"],
                "lig": maclar[0][0]["lig"], **{f"{ek}_{'yap' if kendi else 'yen'}": ort(ek, kendi)
                                               for ek in ("sut", "isabet", "korner", "kart", "faul") for kendi in (True, False)}}

    def mac_takimlari(self, ev: str, dep: str, lig: str | None = None) -> tuple[str | None, str | None]:
        """Maçın iki takımı birlikte: ikisi aynı takıma bağlanıyorsa hiçbiri; maçın ülkesi bilinmiyorken yalnız benzeyen
        ad ("El-Ittihad" ~ "Al Ittihad") rakibi aynı ülkeden (ikisinin de ülkesi bilinmiyorsa aynı kıtadan) bulunmadıkça
        kabul edilmez."""
        from quantfoot.data.fixture_identity import fixture_similarity

        bulunan = [self.takim_bul(ad, lig) for ad in (ev, dep)]
        if bulunan[0] and bulunan[0] == bulunan[1]:
            return None, None

        def yer(t: str | None) -> set[Any]:
            return set() if not t else self.ulkeler[t] or {k for r, _ in self.takimlar[t] if (k := kita(r["lig_kodu"]))}

        if not kita_kupasi(lig) and not yer(bulunan[0]) & yer(bulunan[1]):
            for i, ad in enumerate((ev, dep)):
                if bulunan[i] and not mac_ulkesi(ad, lig) and fixture_similarity(ad, bulunan[i]) < .99:
                    bulunan[i] = None
        return bulunan[0], bulunan[1]

    def mac_ligi(self, ev: str, dep: str, once: dt.date, lig: str | None = None) -> str | None:
        """Maçın kendi yarışmasının ESPN kodu; doğrulanamıyorsa ``None``.

        football-data kodu ve kıta kupası adından tanınır. Ülke ligi, iki takımın da son lig maçını oynadığı ortak ligdir; ulusal kupa
        maçında lig ortalaması o maçı anlatmadığı için yazılmaz."""
        if kod := _FD_ESPN.get(lig or "") or kita_kupasi(lig):
            return kod
        if _KUPA.search(ascii_katla(lig or "").replace("-", " ")):
            return None
        g, eski = once.isoformat(), (once - dt.timedelta(days=LIG_GUNCEL_GUN)).isoformat()
        kodlar = []
        for t, a in zip(self.mac_takimlari(ev, dep, lig), (ev, dep)):
            kodlar.append(next((r["lig_kodu"] for r, _ in (self.maclari(t, a, lig) if t else [])
                                if eski <= r.get("tarih", "") < g and _ULKE_LIGI.fullmatch(r.get("lig_kodu", ""))), None))
        return kodlar[0] if kodlar[0] == kodlar[1] else None

    def lig_ozeti(self, lig_kodu: str, once: dt.date, *, gun: int = 365) -> dict[str, Any] | None:
        """Ligin ``once`` öncesi son ``gun`` günündeki maç başı gol, 2.5 Üst, KG ve (istatistikli maçlarda) korner/kart."""
        g, bas = once.isoformat(), (once - dt.timedelta(days=gun)).isoformat()
        rr = [r for r in self.satirlar if r.get("lig_kodu") == lig_kodu and bas <= r.get("tarih", "") < g]
        if len(rr) < 15:
            return None
        gol = [int(r["ev_gol"]) + int(r["dep_gol"]) for r in rr]
        kor = [a + b for r in rr if (a := _sayi(r.get("ev_korner"))) is not None and (b := _sayi(r.get("dep_korner"))) is not None]
        kart = [a + b + (_sayi(r.get("ev_kirmizi")) or 0) + (_sayi(r.get("dep_kirmizi")) or 0) for r in rr
                if (a := _sayi(r.get("ev_sari"))) is not None and (b := _sayi(r.get("dep_sari"))) is not None]
        return {"lig": rr[0]["lig"], "n": len(rr), "gol": sum(gol) / len(gol), "ust25": sum(x > 2 for x in gol) / len(gol),
                "kg": sum(int(r["ev_gol"]) > 0 and int(r["dep_gol"]) > 0 for r in rr) / len(rr),
                "korner": sum(kor) / len(kor) if len(kor) >= 10 else None,
                "kart": sum(kart) / len(kart) if len(kart) >= 10 else None, "ilk": rr[-1]["tarih"], "son": rr[0]["tarih"]}


def _f(x: float | None) -> str:
    return "bulunamadı" if x is None else f"{x:.1f}"


def arastirma_basliklari(arsiv: Arsiv, ev: str, dep: str, gun: dt.date, lig: str | None = None) -> dict[str, str]:
    """``korner_kart_faul`` ve ``lig_istatistik`` başlıkları için ESPN arşivi metni; veri yoksa boş sözlük."""
    out: dict[str, str] = {}
    parcalar, lig_kodu = [], arsiv.mac_ligi(ev, dep, gun, lig)
    for ad, takim in zip((ev, dep), arsiv.mac_takimlari(ev, dep, lig)):
        o = arsiv.takim_ortalamalari(ad, gun, lig=lig) if takim else None
        if not o:
            continue
        parcalar.append(f"{o['takim']} son {o['n']} maç (son {o['son_tarih']}), yaptığı/rakibin yaptığı ortalama: "
                        f"şut {_f(o['sut_yap'])}/{_f(o['sut_yen'])}, isabetli {_f(o['isabet_yap'])}/{_f(o['isabet_yen'])}, "
                        f"korner {_f(o['korner_yap'])}/{_f(o['korner_yen'])}, kart adedi {_f(o['kart_yap'])}/{_f(o['kart_yen'])}, "
                        f"faul {_f(o['faul_yap'])}/{_f(o['faul_yen'])}")
    if parcalar:
        out["korner_kart_faul"] = "ESPN maç özeti arşivi: " + " | ".join(parcalar) + " (kart puanı ayrı tutulmaz)"
    if lig_kodu and (lo := arsiv.lig_ozeti(lig_kodu, gun)):
        t = (f"{lo['lig']} ({lo['n']} maç, {lo['ilk']}…{lo['son']}, ESPN arşivi): maç başı {lo['gol']:.2f} gol, "
             f"2.5 Üst %{100 * lo['ust25']:.0f}, KG Var %{100 * lo['kg']:.0f}")
        if lo["korner"] is not None:
            t += f", korner {lo['korner']:.1f}"
        if lo["kart"] is not None:
            t += f", kart adedi {lo['kart']:.1f}"
        out["lig_istatistik"] = t
    return out
