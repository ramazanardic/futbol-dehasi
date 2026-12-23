"""Karne ekranının verisi: ileri kayıttaki maç öncesi tahminler ile doğrulanmış sonuçların gün gün karşılaştırması.

Ölçüm burada yapılmaz: hangi tahminin sayılacağı, sonucun doğrulanması ve doğru sayısı
``evaluation.ileri_kayit``'tan (``prematch``, ``join``, ``market_scores``, ``Score``), beraberlik sayımı
``evaluation.hata_analizi.motor_hatalari``'ndan gelir. Günler ``write_reports`` ile aynı bölünür; bu yüzden sayılar
``reports/ileri_kayit/gunluk/<gün>.md`` ile aynıdır. Eklenen tek sayı "beklenen doğru": en olası seçeneklerin
olasılıklarının toplamı.

Tüm dönem bir kez hesaplanır ve uygulama klasöründe saklanır; defter dosyaları değişmedikçe yeniden hesaplanmaz.
"""

from __future__ import annotations

import datetime as dt
import math
import threading
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable

from quantfoot.data import fixture_scope
from quantfoot.evaluation import hata_analizi as HA
from quantfoot.evaluation import ileri_kayit as IK
from quantfoot.evaluation.metrics import wilson_interval
from quantfoot.uygulama import ligler, motor, yollar

# Ekrandaki pazarlar ve sırası; tanımları (alan, seçenekler) IK.GROUPS'tan okunur.
PAZARLAR = ("MS (1X2)", "2.5 Alt/Üst", "KG", "1.5 Alt/Üst", "3.5 Alt/Üst", "İY (1X2)", "2Y (1X2)", "İY/MS")
GRUPLAR = {ad: (alan, secenekler) for ad, alan, secenekler in IK.GROUPS}
SERI_GUN = 14
YANILMA_SAYISI = 8
GUVEN_ESIGI = 0.70
DILIM_PAZARLARI = ("MS (1X2)", "2.5 Alt/Üst", "KG")
DILIMLER = (("%50'den az", 0.0, 0.5), ("%50–60", 0.5, 0.6), ("%60–70", 0.6, 0.7), ("%70–80", 0.7, 0.8),
            ("%80–90", 0.8, 0.9), ("%90 ve üstü", 0.9, 1.01))
TURLER = ("tahminler", "sonuclar", "secimler", "nesine")  # read_canonical'ın okudukları

_KILIT = threading.Lock()
_BELLEK: dict[str, dict[str, Any]] = {}


def _secim_adi(secenekler: tuple[str, ...], i: int) -> str:
    if len(secenekler) > 1:
        ad = secenekler[i]
        return ad.replace("0", "X") if ad.startswith("İY/MS") else ad
    return secenekler[0] if i == 0 else secenekler[0].replace("Üst", "Alt").replace("Var", "Yok")


def _tahminler(satir: dict[str, Any], sonuc: IK.Joined | None) -> dict[str, dict[str, Any]]:
    """Pazar -> modelin en olası seçeneği, olasılığı ve (sonuç doğrulandıysa) tuttu mu."""
    out = {}
    for pazar in PAZARLAR:
        alan, secenekler = GRUPLAR[pazar]
        vec = IK._vector(satir.get(alan) or {}, secenekler)
        if vec is None:
            continue
        k = IK._index(secenekler, sonuc.ft, sonuc.ht) if sonuc else None
        tuttu = None
        if k is not None:
            puan = IK.Score()
            puan.add(vec, k)
            tuttu = bool(puan.hits)
        i = max(range(len(vec)), key=vec.__getitem__)
        out[pazar] = {"secim": _secim_adi(secenekler, i), "p": vec[i], "tuttu": tuttu}
    return out


def _pazar_ozeti(rows: list[IK.Joined]) -> dict[str, dict[str, Any]]:
    """Doğru sayısı ``IK.market_scores``'tan (rapordaki isabet × maç); beklenen aynı maçların olasılık toplamı."""
    olculen = {s["pazar"]: s["motor"] for s in IK.market_scores(rows)}
    p_listesi = defaultdict(list)
    for j in rows:
        for pazar, t in _tahminler(j.tahmin, j).items():
            if t["tuttu"] is not None:
                p_listesi[pazar].append(t["p"])
    out = {}
    for pazar in PAZARLAR:
        if m := olculen.get(pazar):
            ps = p_listesi[pazar]
            out[pazar] = {"n": m["n"], "dogru": round(m["isabet"] * m["n"]), "beklenen": sum(ps),
                          "sapma": math.sqrt(sum(p * (1 - p) for p in ps))}
    return out


def _takim_logolari(sonuc: dict[str, Any] | None) -> dict[str, str]:
    """ESPN sonucundaki takım kimliğinden logo adresi."""
    out = {}
    for o in ((sonuc or {}).get("gecmis_performans") or {}).get("players") or []:
        if o.get("side") in ("home", "away") and str(o.get("team_id") or "").isdigit():
            out.setdefault(o["side"], f"https://a.espncdn.com/i/teamlogos/soccer/500/{o['team_id']}.png")
    return out


def _mac(satir: dict[str, Any], j: IK.Joined | None, lig: str | None) -> dict[str, Any]:
    ko = IK.utc(satir["kickoff_utc"])
    logo = _takim_logolari(j.sonuc if j else None)
    return {"id": satir["id"], "ev": satir.get("home"), "dep": satir.get("away"), "baslama_utc": IK.iso(ko),
            "kayit_utc": satir["kayit_utc"], "saat": f"{ko.astimezone(IK.TSI):%H:%M}",
            "lig": motor.lig_adi(satir.get("lig")) or lig, "ft": j.ft if j else None, "ht": j.ht if j else None,
            "logo_ev": logo.get("home"), "logo_dep": logo.get("away"), "tahminler": _tahminler(satir, j)}


def _yargi(o: dict[str, Any]) -> dict[str, Any]:
    """Beklenen ile gerçekleşen farkı şansla açıklanabiliyor mu? Eşikler ölçüm modüllerinden."""
    fark = o["dogru"] - o["beklenen"]
    z = fark / o["sapma"] if o["sapma"] > 0 else 0.0
    if o["n"] < IK.SMALL_SAMPLE:
        yargi = "orneklem_kucuk"
    elif abs(z) < abs(HA.Z_ESIK):
        yargi = "sans"
    else:
        yargi = "eksik" if z < 0 else "fazla"
    return {**o, "fark": fark, "z": z, "yargi": yargi}


def _dilim(ad: str, olculen: list[dict[str, Any]]) -> dict[str, Any]:
    n, tutan = len(olculen), sum(o["tuttu"] for o in olculen)
    beklenen = sum(o["p"] for o in olculen)
    alt, ust = wilson_interval(tutan, n)
    return {"ad": ad, "n": n, "dogru": tutan, "beklenen": beklenen, "alt": alt, "ust": ust,
            "aralik_disi": not alt <= beklenen / n <= ust}


def _guven_dilimleri(rows: list[IK.Joined]) -> dict[str, list[dict[str, Any]]]:
    """Pazar -> en olası seçeneğin olasılık dilimine göre tutan ve beklenen; son satır toplam. Boş dilim yazılmaz."""
    olculen = defaultdict(list)
    for j in rows:
        for pazar, t in _tahminler(j.tahmin, j).items():
            if pazar in DILIM_PAZARLARI and t["tuttu"] is not None:
                olculen[pazar].append(t)
    return {pazar: [_dilim(ad, grup) for ad, alt, ust in DILIMLER if (grup := [o for o in ts if alt <= o["p"] < ust])]
            + [_dilim("Toplam", ts)] for pazar in DILIM_PAZARLARI if (ts := olculen[pazar])}


def _donem(t: list[dict], s: list[dict]) -> dict[str, Any]:
    rows = IK.join(t, s, [])
    kapanis = HA.motor_hatalari(t, s, []).get("Kapanış · MS") or {}
    alan, secenekler = GRUPLAR["MS (1X2)"]
    gunler = [IK.utc(j.tahmin["kickoff_utc"]).astimezone(IK.TSI).date().isoformat() for j in rows]
    return {"mac": len(rows), "ilk": min(gunler, default=None), "son": max(gunler, default=None),
            "pazarlar": {ad: _yargi(o) for ad, o in _pazar_ozeti(rows).items()},
            "beraberlik": {k: kapanis[k] for k in ("mac", "gercek_x", "beklenen_x", "kacan_x")} if kapanis else None,
            "dilimler": _guven_dilimleri(rows), "bantlar": IK.calibration(rows, secenekler, alan)}


def hesapla(kok: Path) -> dict[str, Any]:
    """Defterdeki bütün günler ve tüm dönem. Sonuçlar her gün için ``write_reports`` gibi o günün kimlikleriyle süzülür."""
    t, s = IK.Ledger(kok).read_canonical("tahminler", "sonuclar")
    nesine = ligler.nesine_ligleri(kok)
    gunler: dict[str, list[dict]] = defaultdict(list)
    for satir in IK.prematch(t).values():
        gunler[IK.utc(satir["kickoff_utc"]).astimezone(IK.TSI).date().isoformat()].append(satir)
    out = {}
    for gun, satirlar in sorted(gunler.items()):
        kimlikler = {r["id"] for r in satirlar}
        rows = IK.join(satirlar, [x for x in s if x.get("id") in kimlikler], [])
        sonuc = {j.tahmin["id"]: j for j in rows}
        maclar = [_mac(r, sonuc.get(r["id"]), nesine.get(r["id"])) for r in satirlar]
        maclar.sort(key=lambda m: (m["baslama_utc"], str(m["ev"])))
        out[gun] = {"kayitli": len(satirlar), "dogrulanan": len(rows), "pazarlar": _pazar_ozeti(rows), "maclar": maclar}
    # Aynı adla başka gün ESPN'de görülen takımın logosu; LiveScore sonuçlarında ve bekleyen maçlarda kimlik yok.
    logolar = {m[ad]: m[logo] for g in out.values() for m in g["maclar"]
               for ad, logo in (("ev", "logo_ev"), ("dep", "logo_dep")) if m[logo]}
    for g in out.values():
        for m in g["maclar"]:
            m["logo_ev"], m["logo_dep"] = logolar.get(m["ev"]), logolar.get(m["dep"])
    return {"gunler": out, "donem": _donem(t, s)}


# ------------------------------------------------------------------------------------------------------ önbellek
def _damga(dosyalar: Iterable[Path]) -> str:
    return "|".join(f"{p.parent.name}/{p.name}:{p.stat().st_size}:{p.stat().st_mtime_ns}" for p in dosyalar)


def _imza(kok: Path) -> dict[str, str]:
    """``defter``: kayıt dosyaları; ``kod``: hesabı yapan modüller (değişirse eski tablo hiç gösterilmez)."""
    moduller = (IK, HA, fixture_scope, ligler, motor)
    return {"defter": _damga(p for tur in TURLER for p in IK.ledger_files(kok, f"{tur}.jsonl")),
            "kod": _damga([*(Path(m.__file__) for m in moduller), Path(__file__)])}


def hazir_tablo(kok: Path | None = None) -> tuple[dict[str, Any] | None, bool]:
    """Beklemeden (hazır tablo, güncel mi). Defter yeni büyüdüyse son tablo "güncel değil" diye döner."""
    kok = kok or motor.ILERI_KAYIT
    imza = _imza(kok)
    kayit = _BELLEK.get(str(kok)) or yollar.json_oku(yollar.alt_klasor("karne") / "tablo.json", None)
    if not isinstance(kayit, dict) or kayit.get("kok") != str(kok) or kayit["imza"]["kod"] != imza["kod"]:
        return None, False
    _BELLEK[str(kok)] = kayit
    return kayit["veri"], kayit["imza"] == imza


def tablo(kok: Path | None = None) -> dict[str, Any]:
    """Güncel tablo; gerekiyorsa hesaplar ve uygulama klasörüne yazar."""
    kok = kok or motor.ILERI_KAYIT
    with _KILIT:  # ısıtma sürerken ikinci kez hesaplanmaz, biteni beklenir
        veri, guncel = hazir_tablo(kok)
        if guncel:
            return veri
        kayit = {"kok": str(kok), "imza": _imza(kok), "veri": hesapla(kok)}
        _BELLEK[str(kok)] = kayit
        try:
            yollar.json_yaz(yollar.alt_klasor("karne") / "tablo.json", kayit)
        except OSError as exc:  # önbelleğe yazılamasa da ekran açılır
            yollar.gunluge_yaz("Karne önbelleğe yazılamadı", exc)
        return kayit["veri"]


# ------------------------------------------------------------------------------------------------------ ekran
def gun_karnesi(veri: dict[str, Any], gun: str | None, now: dt.datetime) -> dict[str, Any]:
    """``tablo()`` verisinden bir TSİ gününün karnesi (varsayılan dün), son günlerin gidişi ve tüm dönem."""
    bugun = motor.tsi_gunu(now)
    dun = (bugun - dt.timedelta(days=1)).isoformat()
    gun = dt.date.fromisoformat(gun).isoformat() if gun else dun
    kayitli_gunler = [g for g in veri["gunler"] if g <= bugun.isoformat()]
    g = veri["gunler"].get(gun) or {"kayitli": 0, "dogrulanan": 0, "pazarlar": {}, "maclar": []}
    bekleyen = [{"id": m["id"], "home": m["ev"], "away": m["dep"], "kickoff_utc": m["baslama_utc"],
                 "kayit_utc": m["kayit_utc"]} for m in g["maclar"] if m["ft"] is None]
    olculen = [{"ev": m["ev"], "dep": m["dep"], "ft": m["ft"], "ht": m["ht"], "logo_ev": m["logo_ev"],
                "logo_dep": m["logo_dep"], "pazar": pazar, **t}
               for m in g["maclar"] for pazar, t in m["tahminler"].items() if t["tuttu"] is not None]
    guvenli = [o for o in olculen if o["p"] >= GUVEN_ESIGI]
    seri_ilk = (bugun - dt.timedelta(days=SERI_GUN)).isoformat()
    return {
        "gun": gun, "bugun": bugun.isoformat(), "dun": dun, "gunler": kayitli_gunler,
        "kayitli": g["kayitli"], "dogrulanan": g["dogrulanan"], "bekleyen": g["kayitli"] - g["dogrulanan"],
        "bekleme": IK.pending_result_counts(bekleyen, [], now),
        "pazarlar": [{"ad": ad, **(g["pazarlar"].get(ad) or {"n": 0})} for ad in PAZARLAR],
        "maclar": [{**m, "tahminler": None, "ms": m["tahminler"].get("MS (1X2)")} for m in g["maclar"]],
        "yanilan": sorted((o for o in olculen if not o["tuttu"]), key=lambda o: -o["p"])[:YANILMA_SAYISI],
        "guven": {"esik": GUVEN_ESIGI, "n": len(guvenli), "tutmayan": sum(not o["tuttu"] for o in guvenli),
                  "beklenen_tutmayan": sum(1 - o["p"] for o in guvenli)},
        "seri": [{"gun": k, "kayitli": v["kayitli"], **(v["pazarlar"].get("MS (1X2)") or {"n": 0})}
                 for k, v in veri["gunler"].items() if seri_ilk <= k <= dun],
        "donem": veri["donem"], "kucuk_orneklem": IK.SMALL_SAMPLE,
    }
