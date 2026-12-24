"""ESPN'in herkese açık maç özetinden tüm erkek liglerinin maç istatistiği arşivi.

``data/matches.csv`` yalnız football-data kapsamındaki 38 ligi tutar; Nesine bülteninde ise her gün 150'yi aşkın lig
vardır. ESPN'in ``soccer/all`` skor tablosu yaklaşık 100 yarışmayı kapsar ve bunların çoğunda maç özeti şut, isabetli
şut, korner, faul, sarı/kırmızı kart verir (Şampiyonlar/Avrupa/Konferans Ligi, Suudi, Hindistan, Güney Amerika,
Afrika, kupalar...). Bu modül o maçları ``data/arsiv/espn_istatistik.csv.gz`` dosyasına ekler.

Kurallar:
- Kadın futbolu alınmaz: yarışma adı (``fixture_scope``) ve ESPN kodu (``.w.``, ``women``) iki kez denetlenir.
- Yalnız bitmiş maçlar; satır bir kez yazılır (ESPN olay kimliğiyle tekil), var olan satır değişmez.
- İstatistiği olmayan maç da skoruyla yazılır (istatistik hücreleri boş); sayı uydurulmaz.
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
from quantfoot.data.espn_lig import KITA, Kapsam, grup

DOSYA = REPO_ROOT / "data" / "arsiv" / "espn_istatistik.csv.gz"
SKOR_TABLOSU = "https://site.api.espn.com/apis/site/v2/sports/soccer/all/scoreboard"
OZET = "https://site.api.espn.com/apis/site/v2/sports/soccer/all/summary"
KAYNAK = "ESPN maç özeti (site.api.espn.com)"

# ESPN istatistik adı -> sütun eki
ISTATISTIK = {"totalShots": "sut", "shotsOnTarget": "isabet", "wonCorners": "korner", "foulsCommitted": "faul",
              "yellowCards": "sari", "redCards": "kirmizi", "possessionPct": "topa_sahip"}
SUTUNLAR = (["olay", "tarih", "saat_utc", "lig_kodu", "lig", "ev", "dep", "ev_gol", "dep_gol", "iy_ev", "iy_dep"]
            + [f"{y}_{s}" for s in ISTATISTIK.values() for y in ("ev", "dep")])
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


def _ilk_yari(ozet: Mapping[str, Any], ev_id: str, dep_id: str) -> tuple[int | None, int | None]:
    """``header`` takımlarının ``linescores`` ilk periyodu; yoksa boş."""
    comp = ((ozet.get("header") or {}).get("competitions") or [{}])[0]
    iy: dict[str, int | None] = {}
    for c in comp.get("competitors") or []:
        ls = c.get("linescores") or []
        v = _sayi((ls[0] or {}).get("displayValue")) if ls else None
        iy[str((c.get("team") or {}).get("id") or c.get("id"))] = int(v) if v is not None else None
    return iy.get(ev_id), iy.get(dep_id)


def ozet_satiri(olay: Mapping[str, Any], ozet: Mapping[str, Any] | None) -> dict[str, Any] | None:
    """Skor tablosu olayı + (varsa) özet -> arşiv satırı; bitmemiş, eksik ya da kadın maçı ``None``."""
    comp = (olay.get("competitions") or [{}])[0]
    if not ((comp.get("status") or olay.get("status") or {}).get("type") or {}).get("completed"):
        return None
    cs = {c.get("homeAway"): c for c in comp.get("competitors") or [] if isinstance(c, Mapping)}
    if "home" not in cs or "away" not in cs:
        return None
    ev, dep = (str((cs[k].get("team") or {}).get("displayName") or "").strip() for k in ("home", "away"))
    lig_bilgi = ((ozet or {}).get("header") or {}).get("league") or {}
    lig_kodu = str(lig_bilgi.get("slug") or (olay.get("season") or {}).get("slug") or "")
    lig = str(lig_bilgi.get("name") or "")
    eg, dg = _sayi(cs["home"].get("score")), _sayi(cs["away"].get("score"))
    if not ev or not dep or eg is None or dg is None or kadin_mi(lig_kodu, lig, ev, dep):
        return None
    zaman = str(comp.get("date") or olay.get("date") or "")
    try:
        t = dt.datetime.fromisoformat(zaman.replace("Z", "+00:00")).astimezone(dt.timezone.utc)
    except ValueError:
        return None
    satir: dict[str, Any] = {"olay": str(olay.get("id") or ""), "tarih": t.date().isoformat(), "saat_utc": t.strftime("%H:%M"),
                             "lig_kodu": lig_kodu, "lig": lig, "ev": ev, "dep": dep, "ev_gol": int(eg), "dep_gol": int(dg)}
    ev_id = str((cs["home"].get("team") or {}).get("id") or "")
    dep_id = str((cs["away"].get("team") or {}).get("id") or "")
    if ozet:
        iy_ev, iy_dep = _ilk_yari(ozet, ev_id, dep_id)
        if iy_ev is not None and iy_dep is not None and iy_ev <= eg and iy_dep <= dg:
            satir["iy_ev"], satir["iy_dep"] = iy_ev, iy_dep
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
    return satir


def oku(yol: Path = DOSYA) -> list[dict[str, str]]:
    if not yol.is_file():
        return []
    with gzip.open(yol, "rt", encoding="utf-8", newline="") as fh:
        return [r for r in csv.DictReader(fh)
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
        self._gruplar = {t: {g for r, _ in m if (g := grup(r.get("lig_kodu", "")))} for t, m in self.takimlar.items()}
        self._bul_onbellek: dict[tuple[str, str | None], str | None] = {}
        self._kelime: dict[str, set[str]] = {}
        for t in self.takimlar:
            for k in _kelimeler(t):
                self._kelime.setdefault(k, set()).add(t)

    @classmethod
    def yukle(cls, yol: Path = DOSYA) -> "Arsiv":
        return cls(oku(yol))

    def _dogrulandi(self, takim: str, g: str | None) -> bool:
        """Takımın arşivdeki yarışmaları ``g`` grubunu (ülke, kıta kulüp kupası, milli) kanıtlıyor mu?"""
        gruplar = self._gruplar.get(takim, set())
        if g not in KITA.values():
            return g in gruplar
        # Kıta kupası: aynı adla o kıtadan iki ülkenin takımı varsa ("River Plate") hangisi olduğu bilinemez.
        ulkeler = sum(KITA.get(x) == g for x in gruplar)
        return ulkeler == 1 or (ulkeler == 0 and g in gruplar)

    def takim_bul(self, ad: str, kapsam: Kapsam | None = None) -> str | None:
        """Arşivdeki takım adı; emin olunamazsa ``None`` (yanlış takımın verisi, verisizlikten kötüdür).

        ``kapsam`` (``espn_lig.mac_kapsami``) verilirse yalnız maçın ülkesinde ya da kıta kupasında oynadığı arşivden
        görülen takımlar adaydır; kapsam doğrulanamıyorsa sonuç ``None``. Verilmezse yalnız ada bakılır.

        Tam/takma ad eşleşmesi (1,0) tek ise kabul edilir. Benzerlik 0,9 ve üstü kabul edilir; yalnız alt küme eşleşmesi (0,88: "Tottenham" ~ "Tottenham Hotspur") en az
        6 harfli adda kabul edilir. Bu iki durumda ikinci en iyi aday 0,85'e ulaşıyorsa ad belirsiz sayılır.
        """
        g = kapsam.grup if kapsam else None
        if kapsam and g is None:
            return None
        if ad in self.takimlar and (g is None or self._dogrulandi(ad, g)):
            return ad
        if (ad, g) not in self._bul_onbellek:
            from quantfoot.data.fixture_identity import fixture_similarity

            adaylar = set().union(*(self._kelime.get(k, set()) for k in _kelimeler(ad)))  # ortak kelimesi olanlar
            puanlar = sorted(((fixture_similarity(ad, t), t) for t in adaylar
                              if t and (g is None or self._dogrulandi(t, g))), reverse=True)
            sonuc = None
            if puanlar:
                (p1, t1), p2 = puanlar[0], (puanlar[1][0] if len(puanlar) > 1 else 0.0)
                uzun = len(re.sub(r"[^A-Za-z0-9]", "", ad)) >= 6
                if (p1 >= .99 and p2 < .99) or (p2 < .85 and (p1 >= .9 or (p1 >= .88 and uzun))):
                    sonuc = t1
            self._bul_onbellek[ad, g] = sonuc
        return self._bul_onbellek[ad, g]

    def maclar(self, takim: str, kapsam: Kapsam | None = None) -> list[tuple[dict, str]]:
        """Takımın (satır, "ev"/"dep") maçları, yeniden eskiye.

        Arşiv takımı adıyla tutar; aynı adı iki ülke taşıyorsa ("Santos": Brezilya, Meksika) kapsamın ülkesine ait
        olduğu belli olmayan maçlar alınmaz.
        """
        hepsi = self.takimlar.get(takim, [])
        g = kapsam.grup if kapsam else None
        gruplar = self._gruplar.get(takim, set())
        ulkeler = {x for x in gruplar if x in KITA}
        # Ülkesinin kıtası dışında kıta kupası da adaş kulüp demektir ("Vitesse": Hollanda ve Burkina Faso).
        kulup = len(ulkeler | ((gruplar & set(KITA.values())) - {KITA[x] for x in ulkeler}))
        if g is None or kulup < 2:
            return hepsi
        kita = KITA.get(g, g)
        kitadan = {x for x in ulkeler if KITA[x] == kita}
        izinli = {g} | (kitadan | {kita} if len(kitadan) == 1 else set())
        return [(r, y) for r, y in hepsi if grup(r.get("lig_kodu", "")) in izinli]

    def takim_ortalamalari(self, ad: str, once: dt.date, *, son: int = 10,
                           kapsam: Kapsam | None = None) -> dict[str, Any] | None:
        """Son ``son`` istatistikli maçta takımın yaptığı/rakibin yaptığı şut, korner, kart adedi, faul ortalaması."""
        bulunan = self.takim_bul(ad, kapsam)
        if not bulunan:
            return None
        g = once.isoformat()
        maclar = [(r, y) for r, y in self.maclar(bulunan, kapsam) if r.get("tarih", "") < g and r.get("ev_sut") not in ("", None)][:son]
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


def arastirma_basliklari(arsiv: Arsiv, ev: str, dep: str, gun: dt.date, kapsam: Kapsam | None) -> dict[str, str]:
    """``korner_kart_faul`` ve ``lig_istatistik`` başlıkları için ESPN arşivi metni; veri yoksa boş sözlük.

    Takım, maçın ülkesi/kıtasıyla (``kapsam``) doğrulanır; maçın ligi bilinmiyorsa hiçbir başlık yazılmaz. Lig
    istatistiği yalnız maçın kendi ligindendir, takımın son oynadığı yarışmadan alınmaz.
    """
    out: dict[str, str] = {}
    if kapsam is None:
        return out
    parcalar = []
    for ad in (ev, dep):
        o = arsiv.takim_ortalamalari(ad, gun, kapsam=kapsam)
        if not o:
            continue
        parcalar.append(f"{o['takim']} son {o['n']} maç (son {o['son_tarih']}), yaptığı/rakibin yaptığı ortalama: "
                        f"şut {_f(o['sut_yap'])}/{_f(o['sut_yen'])}, isabetli {_f(o['isabet_yap'])}/{_f(o['isabet_yen'])}, "
                        f"korner {_f(o['korner_yap'])}/{_f(o['korner_yen'])}, kart adedi {_f(o['kart_yap'])}/{_f(o['kart_yen'])}, "
                        f"faul {_f(o['faul_yap'])}/{_f(o['faul_yen'])}")
    if parcalar:
        out["korner_kart_faul"] = "ESPN maç özeti arşivi: " + " | ".join(parcalar) + " (kart puanı ayrı tutulmaz)"
    if kapsam.lig and (lo := arsiv.lig_ozeti(kapsam.lig, gun)):
        t = (f"{lo['lig']} ({lo['n']} maç, {lo['ilk']}…{lo['son']}, ESPN arşivi): maç başı {lo['gol']:.2f} gol, "
             f"2.5 Üst %{100 * lo['ust25']:.0f}, KG Var %{100 * lo['kg']:.0f}")
        if lo["korner"] is not None:
            t += f", korner {lo['korner']:.1f}"
        if lo["kart"] is not None:
            t += f", kart adedi {lo['kart']:.1f}"
        out["lig_istatistik"] = t
    return out
