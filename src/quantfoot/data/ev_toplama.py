"""Ramazan'ın bilgisayarında toplanan ek veriler (``data/ev_toplama``): Nesine sonuçları ve kapanış teyidi.

``scripts/oran_kaydi.py --git-push`` her turda ``scripts/ev_toplama.py``'yi ayrı süreç olarak çalıştırır; yazılanlar
Nesine oran kaydıyla aynı commit'te GitHub'a gider. Ayrı süreç olduğu için buraya eklenen yeni işler bilgisayardaki
döngüyü yeniden başlatmadan (bir sonraki ``git pull``'dan sonra) çalışır.

Klasörler (gün TSİ; bugünden 4 gün eski düz dosya ``.jsonl.gz`` olur):

``nesine_sonuc/<YYYY-AA>/<YYYY-AA-GG>.jsonl``
    Nesine canlı skor sayfasının herkese açık sonuç akışı (``GetUnliveMatches``): Nesine'nin kendi maç koduyla
    (``kod`` = ``data/nesine_kayit``'taki ``kod``) biten, ertelenen ya da iptal edilen futbol maçları. Satır yalnız
    maç ilk kez görülünce ya da durumu/skoru değişince yazılır. ``st`` Nesine durumu (MS, UZT, PEN, Ert., İpt. ...),
    ``es`` ham skor listesi (``T`` 1 = son skor, 2 = ilk yarı, 3 = 90 dakika, 9 = penaltılar; ``H`` ev, ``A``
    deplasman), ``iy`` ve ``ms`` bu listeden çıkarılan ilk yarı ve 90 dakika skorları (yalnız biten maçta),
    ``ham`` akıştaki diğer alanlar (ilk günlerde hangi alanların geldiğini görmek için olduğu gibi). Akış yaklaşık
    14–20 gün geriye döner; ilk çalıştırma son 14 günü bir kez doldurur.

``kapanis_teyit/<YYYY-AA>/<YYYY-AA-GG>.jsonl``
    ``data/nesine_kayit`` yalnız **değişen** oranı yazar; oran değişmediyse maçın başlamadan önceki son satırı saatler
    önceye ait görünür ve o oranın başlama anında hâlâ geçerli olduğu kayıttan anlaşılmaz. Bu dosya maç başladıktan
    sonra bir satır yazar: ``son_gorulme`` = maçın bültende başlamadan önce görüldüğü son tur. O andaki oran,
    ``nesine_kayit``'ta ``son_gorulme``'den önceki son satırdır (o turda değişen yazılırdı). ``dk`` başlamaya kaç
    dakika kala görüldüğü.

Kadın futbolu hiçbir dosyaya yazılmaz (``fixture_scope.excluded``).
"""

from __future__ import annotations

import datetime as dt
import gzip
import json
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping

from quantfoot.data.fixture_scope import excluded
from quantfoot.data.match_results import FINISHED, finished_score_pairs

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_KOK = ROOT / "data" / "ev_toplama"
SONUC = "nesine_sonuc"
TEYIT = "kapanis_teyit"
RESULTS_URL = "https://ls.nesine.com/api/v2/LiveScore/GetUnliveMatches"  # Nesine canlı skor sayfasının akışı
TSI = dt.timezone(dt.timedelta(hours=3))
BASLAMADI = {"Başlamadı.", "Başlamadı", "BAS", ""}
SIKISTIR_GUN = 4        # bu kadar günden eski düz gün dosyası .gz olur (geç gelen sonuçlar için bekleme)
GERIYE_GUN = 14         # ilk çalıştırmada doldurulan gün sayısı
SURE_SN = 180.0         # bir turda sonuç sorgularına ayrılan en uzun süre (oran kaydı 300 sn sonra keser)


def gun(t: dt.datetime) -> str:
    return f"{t.astimezone(TSI):%Y-%m-%d}"


def _utc(s: Any) -> dt.datetime:
    t = dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def _iso(t: dt.datetime) -> str:
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _yol(kok: Path, alt: str, day: str) -> Path:
    return kok / alt / day[:7] / f"{day}.jsonl"


def _ekle(kok: Path, alt: str, day: str, rows: list[dict]) -> None:
    if not rows:
        return
    p = _yol(kok, alt, day)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n")


def satirlar(kok: Path | str, alt: str) -> list[dict]:
    """Bir klasörün bütün satırları (düz ve .gz), gün sırasıyla."""
    out: list[dict] = []
    base = Path(kok) / alt
    if not base.exists():
        return out
    for p in sorted(base.glob("*/*.jsonl*"), key=lambda p: (p.name.split(".")[0], p.suffix != ".gz")):
        if p.suffix not in (".jsonl", ".gz"):
            continue
        opener = gzip.open if p.suffix == ".gz" else open
        try:
            with opener(p, "rt", encoding="utf-8") as fh:  # type: ignore[operator]
                for line in fh:
                    line = line.strip()
                    if line:
                        try:
                            out.append(json.loads(line))
                        except ValueError:
                            continue
        except (OSError, EOFError):
            continue
    return out


def sikistir(kok: Path | str, now: dt.datetime) -> list[Path]:
    """``SIKISTIR_GUN``'den eski düz gün dosyalarını .gz yapar (aynı gün .gz varsa birleştirir)."""
    sinir = gun(now - dt.timedelta(days=SIKISTIR_GUN))
    changed: list[Path] = []
    for alt in (SONUC, TEYIT):
        for p in sorted((Path(kok) / alt).glob("*/*.jsonl")):
            if p.name.split(".")[0] >= sinir:
                continue
            gz = p.with_name(p.name + ".gz")
            data = p.read_bytes()
            if gz.exists():
                with gzip.open(gz, "rb") as fh:
                    data = fh.read() + data
            with gz.open("wb") as raw, gzip.GzipFile(fileobj=raw, mode="wb", mtime=0, filename="") as fh:
                fh.write(data)
            p.unlink()
            changed += [p, gz]
    return changed


# ------------------------------------------------------------------------------------------------ sonuçlar
def _gun_of(m: Mapping[str, Any], istenen: str) -> str:
    raw = str(m.get("D") or "")
    try:
        if len(raw) == 8 and raw.isdigit():
            return dt.datetime.strptime(raw, "%Y%m%d").date().isoformat()
        if raw:
            return dt.date.fromisoformat(raw[:10]).isoformat()
    except ValueError:
        pass
    return istenen


def sonuc_satirlari(payload: Mapping[str, Any] | None, istenen_gun: str) -> list[dict]:
    """GetUnliveMatches yanıtı -> başlamamış olanlar dışındaki erkek futbol maçları (kısa satır)."""
    out = []
    for m in (payload or {}).get("d") or []:
        if not isinstance(m, dict):
            continue
        try:
            kod = int(m["C"])
        except (KeyError, TypeError, ValueError):
            continue
        st = m.get("ST")
        st = st.strip() if isinstance(st, str) else ""
        es = m.get("ES") if isinstance(m.get("ES"), list) else []
        if st in BASLAMADI and not es:
            continue
        home, away, lig = m.get("HT"), m.get("AT"), m.get("L")
        if excluded(m) or excluded({"home": home, "away": away, "league": lig}):
            continue
        r: dict[str, Any] = {"kod": kod, "gun": _gun_of(m, istenen_gun), "st": st, "es": es,
                             "home": home, "away": away, "lig": lig}
        iy, ms = finished_score_pairs(m)
        if st in FINISHED and ms is not None:
            r["ms"] = list(ms)
            if iy is not None and all(h <= f for h, f in zip(iy, ms)):
                r["iy"] = list(iy)
        r["ham"] = {k: v for k, v in sorted(m.items()) if k not in ("C", "ST", "ES", "HT", "AT", "L")}
        out.append(r)
    return out


def _sonuc_imza(r: Mapping[str, Any]) -> str:
    return json.dumps([r.get("st"), r.get("es")], sort_keys=True)


def sonuc_yaz(kok: Path | str, rows: Iterable[Mapping[str, Any]], now: dt.datetime,
              onceki: Mapping[int, str] | None = None) -> int:
    """Yeni ya da durumu/skoru değişen maçları gün dosyasına ekler; yazılan satır sayısı."""
    kok = Path(kok)
    if onceki is None:
        onceki = {int(r["kod"]): _sonuc_imza(r) for r in satirlar(kok, SONUC) if r.get("kod") is not None}
    son = dict(onceki)
    by_day: dict[str, list[dict]] = {}
    stamp = _iso(now)
    for r in rows:
        if excluded(r):
            continue
        imza = _sonuc_imza(r)
        if son.get(int(r["kod"])) == imza:
            continue
        son[int(r["kod"])] = imza
        by_day.setdefault(str(r["gun"]), []).append({"t": stamp, **r})
    for day, lines in sorted(by_day.items()):
        _ekle(kok, SONUC, day, lines)
    if isinstance(onceki, dict):
        onceki.update(son)  # type: ignore[union-attr]
    return sum(len(v) for v in by_day.values())


def fetch_results(day: str, timeout: float = 20.0) -> dict:
    """Bir takvim gününün (YYYY-AA-GG) Nesine sonuç akışı (ham JSON)."""
    import requests

    r = requests.get(RESULTS_URL, params={"sportType": 1, "date": day}, timeout=timeout,
                     headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    return r.json()


def yanit_dogrula(payload: Any, day: str, bugun: dt.date) -> dict:
    """Akışın yanıtı beklenen biçimde mi: ``{"d": [maçlar]}``. Değilse ya da geçmiş bir gün boşsa ``ValueError``.

    Biçim değişince ``sonuc_satirlari`` boş liste döndürürdü; tur "başarılı" sayılır, gün bir daha sorulmazdı."""
    if not isinstance(payload, dict) or not isinstance(payload.get("d"), list):
        alanlar = ", ".join(map(str, list(payload)[:8])) if isinstance(payload, dict) else type(payload).__name__
        raise ValueError(f"beklenmeyen yanıt biçimi (alanlar: {alanlar or 'yok'})")
    if not payload["d"] and dt.date.fromisoformat(day) < bugun:
        raise ValueError(f"geçmiş gün boş geldi (alanlar: {', '.join(map(str, list(payload)[:8]))})")
    return payload


def sonuc_gunleri(now: dt.datetime, durum: Mapping[str, Any]) -> list[str]:
    """Bu tur sorulacak günler: ilk çalıştırmada son ``GERIYE_GUN`` gün; sonra 30 dakikada bir bugün ve dün,
    6 saatte bir 2-3 gün önce (geç gelen düzeltmeler). Bilgisayar kapalı kaldıysa ya da bir gün okunamadıysa
    aradaki günler de (en çok ``GERIYE_GUN``) sorulur."""
    bugun = now.astimezone(TSI).date()
    if not durum.get("dolduruldu"):
        return [(bugun - dt.timedelta(days=i)).isoformat() for i in range(GERIYE_GUN, -1, -1)]
    out = []

    def yas_dk(key: str) -> float:
        try:
            return (now - _utc(durum[key])).total_seconds() / 60
        except (KeyError, TypeError, ValueError):
            return float("inf")

    if yas_dk("son_sonuc") >= 29:
        out += [(bugun - dt.timedelta(days=1)).isoformat(), bugun.isoformat()]
    if yas_dk("son_geriye") >= 359:
        out = [(bugun - dt.timedelta(days=3)).isoformat(), (bugun - dt.timedelta(days=2)).isoformat(), *out]
    if out:
        en_eski = (bugun - dt.timedelta(days=GERIYE_GUN)).isoformat()
        eksik = {d for d in durum.get("eksik_gunler") or [] if en_eski <= str(d) < bugun.isoformat()}
        try:
            d = _utc(durum["son_sonuc"]).astimezone(TSI).date()
        except (KeyError, TypeError, ValueError):
            d = bugun
        while d < bugun:
            if d.isoformat() >= en_eski:
                eksik.add(d.isoformat())
            d += dt.timedelta(days=1)
        # Bugün ve dün önce: süre sınırı dolarsa eski günler sonraki tura kalır.
        yakin = [x for x in out if x >= (bugun - dt.timedelta(days=1)).isoformat()]
        out = [*yakin, *sorted((eksik | set(out)) - set(yakin), reverse=True)] if eksik - set(out) else out
    return out


# ------------------------------------------------------------------------------------------------ kapanış teyidi
def kayit_baslamalari(nesine_kayit_kok: Path | str, now: dt.datetime, gun_sayisi: int = 2) -> dict[str, str]:
    """``data/nesine_kayit``'tan son günlerdeki maç kodu -> başlama (UTC)."""
    from quantfoot.evaluation import nesine_kayit as NK

    ko: dict[str, str] = {}
    for r in NK.oku(nesine_kayit_kok, gun(now - dt.timedelta(days=gun_sayisi))):
        if r.get("kod") is not None and r.get("ko"):
            ko[str(r["kod"])] = str(r["ko"])
    return ko


def teyit_guncelle(kok: Path | str, durum_kayit: Mapping[str, Any], baslamalar: Mapping[str, str],
                   gorulen: dict[str, dict], now: dt.datetime) -> int:
    """Oran kaydının son turunda bültende görülen yakın maçların ``son_gorulme`` saatini tutar; başlamış maçlar için
    bir kez teyit satırı yazar. ``gorulen`` yerel durumdur (kod -> {ko, son, yazildi}); yerinde güncellenir."""
    try:
        tur = _utc(durum_kayit["son_tur_utc"])
    except (KeyError, TypeError, ValueError):
        tur = None
    if tur is not None:
        for kod in durum_kayit.get("yakin") or []:
            k = str(kod)
            ko = baslamalar.get(k)
            if not ko:
                continue
            try:
                if _utc(ko) <= tur:
                    continue
            except (TypeError, ValueError):
                continue
            g = gorulen.setdefault(k, {})
            if g.get("ko") != ko:
                g.clear()
                g["ko"] = ko
            if not g.get("son") or _utc(g["son"]) < tur:
                g["son"] = _iso(tur)
    by_day: dict[str, list[dict]] = {}
    for k, g in list(gorulen.items()):
        try:
            ko = _utc(g["ko"])
        except (KeyError, TypeError, ValueError):
            gorulen.pop(k, None)
            continue
        if g.get("yazildi") or ko > now or not g.get("son"):
            if ko < now - dt.timedelta(days=3):
                gorulen.pop(k, None)
            continue
        son = _utc(g["son"])
        by_day.setdefault(gun(ko), []).append(
            {"kod": int(k) if k.isdigit() else k, "ko": _iso(ko), "son_gorulme": _iso(son),
             "dk": round((ko - son).total_seconds() / 60, 1)})
        g["yazildi"] = True
    for day, rows in sorted(by_day.items()):
        _ekle(Path(kok), TEYIT, day, rows)
    return sum(len(v) for v in by_day.values())


# ------------------------------------------------------------------------------------------------ tur
def tur(kok: Path | str, nesine_kayit_kok: Path | str, yerel: dict, now: dt.datetime,
        fetch: Callable[[str], dict] | None = None, bekle: Callable[[float], None] | None = None,
        saat: Callable[[], float] | None = None, sure_sn: float = SURE_SN) -> dict[str, Any]:
    """Bir toplama turu. ``yerel`` bilgisayarda kalan durumdur (git'e girmez); yerinde güncellenir.

    Sonuç günleri ``sure_sn`` saniyeyi aşınca kalanlar sonraki tura bırakılır (oran kaydının süre sınırı içinde
    kalmak için)."""
    import time

    kok = Path(kok)
    saat = saat or time.monotonic
    basla = saat()
    fetch = fetch or fetch_results
    out: dict[str, Any] = {}
    # kapanış teyidi
    try:
        durum_kayit = json.loads((Path(nesine_kayit_kok) / "durum.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        durum_kayit = {}
    gorulen = yerel.setdefault("gorulen", {})
    out["teyit"] = teyit_guncelle(kok, durum_kayit, kayit_baslamalari(nesine_kayit_kok, now), gorulen, now)
    # sonuçlar
    gunler = sonuc_gunleri(now, yerel)
    dolan = set(yerel.get("dolan_gunler") or [])
    if not yerel.get("dolduruldu"):
        # Yarıda kalan ilk doldurmada okunmuş eski günleri tekrar sorma; bugün ve dün her zaman sorulur.
        yakin = {(now.astimezone(TSI).date() - dt.timedelta(days=k)).isoformat() for k in (0, 1)}
        gunler = [d for d in gunler if d in yakin or d not in dolan]
    yazilan, hatalar = 0, []
    if gunler:
        onceki = {int(r["kod"]): _sonuc_imza(r) for r in satirlar(kok, SONUC) if r.get("kod") is not None}
        basarili = 0
        okunan: set[str] = set()
        bugun = now.astimezone(TSI).date()
        for i, d in enumerate(gunler):
            if saat() - basla > sure_sn:
                out["ertelenen"] = len(gunler) - i
                break
            if i and bekle:
                bekle(2.0)  # Nesine'ye yük olmasın
            try:
                payload = yanit_dogrula(fetch(d), d, bugun)
            except Exception as exc:  # noqa: BLE001 - ağ hatası turu durdurmaz
                hatalar.append(f"{d}: {type(exc).__name__}: {str(exc)[:120]}".rstrip(": "))
                continue
            basarili += 1
            okunan.add(d)
            dolan.add(d)
            yazilan += sonuc_yaz(kok, sonuc_satirlari(payload, d), now, onceki)
        if basarili:
            stamp = _iso(now)
            if not yerel.get("dolduruldu"):
                if basarili == len(gunler):
                    yerel["dolduruldu"] = stamp
                    yerel["son_geriye"] = stamp
                    yerel.pop("dolan_gunler", None)
                else:
                    yerel["dolan_gunler"] = sorted(dolan)
            elif (bugun - dt.timedelta(days=3)).isoformat() in okunan:
                yerel["son_geriye"] = stamp
            yerel["son_sonuc"] = stamp
            # Okunamayan ya da süreye yetişmeyen geçmiş günler unutulmaz; okunana dek sonraki turlarda sorulur.
            eksik = [d for d in gunler if d not in okunan and d < bugun.isoformat()] if yerel.get("dolduruldu") else []
            if eksik:
                yerel["eksik_gunler"] = sorted(eksik)
            else:
                yerel.pop("eksik_gunler", None)
    out.update(sonuc=yazilan, sonuc_gun=len(gunler))
    if hatalar:
        out["hata"] = hatalar
    sikistir(kok, now)
    return out


# ------------------------------------------------------------------------------- değerlendirme için sonuç kanıtı
DURUM = {"MS": "FT", "FT": "FT", "UZT": "AET", "AET": "AET", "PEN": "PEN"}


def sonuc_kanitlari(kok: Path | str = DEFAULT_KOK) -> dict[str, dict[str, Any]]:
    """Kayıtlı Nesine sonuç satırlarının kanıtları (``kanitlar``)."""
    return kanitlar(satirlar(kok, SONUC))


def kanitlar(rows: Iterable[Mapping[str, Any]]) -> dict[str, dict[str, Any]]:
    """Nesine kodu -> çelişkisiz bitmiş maç skoru (90 dk ve varsa ilk yarı).

    Aynı kod için farklı skor görülürse kod tamamen dışarıda kalır. ``ilk_gorulme`` skorun ilk
    okunduğu andır; değerlendirme bu andan önce sonucu bilinmiş saymaz.
    """
    kanit: dict[str, dict[str, Any]] = {}
    celiski: set[str] = set()
    for r in rows:
        ms, durum = r.get("ms"), DURUM.get(str(r.get("st") or "").strip())
        if durum is None or not isinstance(ms, list) or excluded(r) or excluded(
                {"home": r.get("home"), "away": r.get("away"), "league": r.get("lig")}):
            continue
        kod = str(r.get("kod"))
        if not kod.isdigit() or not r.get("t") or not r.get("gun"):
            continue
        iy = r.get("iy") if isinstance(r.get("iy"), list) else None
        onceki = kanit.get(kod)
        if onceki is None:
            kanit[kod] = {"ft": ms, "ht": iy, "durum": durum, "gun": r["gun"], "ilk_gorulme": r["t"],
                          "ht_gorulme": r["t"] if iy else None, "home": r.get("home"), "away": r.get("away"), "lig": r.get("lig")}
            continue
        if onceki["ft"] != ms or onceki["gun"] != r["gun"] or (iy and onceki["ht"] and iy != onceki["ht"]):
            celiski.add(kod)
        elif iy and not onceki["ht"]:
            onceki["ht"], onceki["ht_gorulme"] = iy, r["t"]
    return {k: v for k, v in kanit.items() if k not in celiski}
