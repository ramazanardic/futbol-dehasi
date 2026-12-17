"""Tutmayan seçimlerin hata analizi: her kaybın olası nedeni ve tekrarlayan hata kalıpları.

İleri kayıt defterindeki (``data/ileri_kayit``) sonuçlanmış her seçim için:

* **Neden etiketleri** (kaybeden seçimde): seçim anında keskin fiyata göre EV < 0 (``negatif_ev``), kapanışa kadar
  fiyat aleyhe döndü (``kapanis_aleyhte``, CLV < 0), seçim anındaki keskin fiyat 2 saatten eski (``eski_fiyat``),
  keskin kaynak Pinnacle değil, borsa (``borsa_fiyati``), beklenen olasılık %40'ın altında yani kayıp zaten daha
  olası (``uzun_oran``). Hiçbiri yoksa ``varyans``: fiyat doğru ve değerliydi, kayıp beklenen sapma içinde.
* **Kalıplar**: pazar, tür, lig, oran bandı, fiyat yaşı, keskin kaynak ve EV bandına göre gruplar. Her grupta tutan
  sayısı beklenenle (kapanış adil olasılığı, yoksa seçim anındaki adil olasılık) karşılaştırılır:
  z = (tutan − beklenen) / √Σp(1−p). En az ``MIN_N`` sonuçlanmış seçimde z ≤ −1,96 ya da kapanış CLV'si %95 güvenle
  eksi ise grup "tekrarlayan hata" olarak işaretlenir.

Maç başına en güvenli tercih (``en_guvenli``) oynanmaz, raporda Pas yazar; motorun ve değerli seçimlerin hatasına
karışmasın diye neden ve kalıp hesabının dışında, ayrı bir bölümde özetlenir.

Kalıp bulunduğunda hiçbir kural otomatik değişmez; rapor öneri yazar, kararı insan verir. Haftalık karne
(``haftalik_karne.py``) geçen haftanın getirisini özetler; bu dosya kayıpların nedenine bakar, aynı şeyi saymaz.
"""

from __future__ import annotations

import datetime as dt
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

from quantfoot.evaluation import ileri_kayit as IK

MIN_N = 30            # kalıp işaretlemek için en az sonuçlanmış seçim
Z_ESIK = -1.96        # tutan sayısı beklenenden bu kadar standart sapma aşağıdaysa kalıp
ESKI_FIYAT_SAAT = 2.0
UZUN_ORAN_P = 0.40
PAS_TURLERI = ("en_guvenli",)  # değer değil, "en olası"; oynanmaz, hata analizine girmez
AYRI_TURLER = ("dusuk_esik",)  # düşük eşikli ayrı liste; değerli seçim hatasına karışmaz

NEDEN_ACIKLAMA = {
    "negatif_ev": "seçim anında keskin fiyata göre değersizdi (EV < 0)",
    "kapanis_aleyhte": "fiyat kapanışa kadar aleyhe döndü (CLV < 0)",
    "eski_fiyat": f"seçim anındaki keskin fiyat {ESKI_FIYAT_SAAT:g} saatten eskiydi",
    "borsa_fiyati": "keskin fiyat Pinnacle değil, borsa",
    "uzun_oran": f"beklenen olasılık %{UZUN_ORAN_P * 100:.0f}'ın altında, kayıp zaten daha olasıydı",
    "varyans": "fiyat doğru ve değerliydi; kayıp beklenen sapma içinde",
}

BOYUTLAR = ("pazar", "tur", "lig", "oran_bandi", "fiyat_yasi", "keskin", "ev_bandi")
BOYUT_AD = {"pazar": "Pazar", "tur": "Seçim türü", "lig": "Lig", "oran_bandi": "Oran bandı",
            "fiyat_yasi": "Fiyat yaşı", "keskin": "Keskin kaynak", "ev_bandi": "Seçim anı EV"}


# ------------------------------------------------------------------------------------------------ zenginleştirme
def pazar_ailesi(secim: str) -> str:
    s = IK.norm_market(secim)
    if s.startswith("İY/MS"):
        return "İY/MS"
    if s.startswith("MS "):
        return "MS"
    if s.startswith("İY ") and s[3:] in ("1", "X", "2"):
        return "İY"
    return s


def oran_bandi(o: float) -> str:
    for lo, hi in ((1.0, 1.5), (1.5, 2.0), (2.0, 3.0), (3.0, 5.0)):
        if lo <= o < hi:
            return f"{lo:.2f}–{hi:.2f}"
    return "5.00+"


def ev_bandi(ev: float | None) -> str:
    if ev is None:
        return "bilinmiyor"
    if ev < -0.05:
        return "EV < −%5"
    if ev < 0:
        return "EV −%5–0"
    if ev < 0.05:
        return "EV 0–%5"
    return "EV ≥ %5"


def _ts(row: Mapping[str, Any]) -> dt.datetime | None:
    try:
        return IK.utc(row.get("fetched_utc") or row["kayit_utc"])
    except (KeyError, ValueError, TypeError):
        return None


def fiyat_yaslari(secimler: Iterable[Mapping[str, Any]], fiyatlar: Iterable[Mapping[str, Any]],
                  tahminler: Iterable[Mapping[str, Any]]) -> dict[tuple, float]:
    """(id, kayit_utc) -> seçim anında elde olan en yeni keskin fiyatın yaşı (saat)."""
    zaman: dict[str, list[dt.datetime]] = defaultdict(list)
    for r in (*fiyatlar, *tahminler):
        t = _ts(r)
        if t is not None and r.get("id"):
            zaman[r["id"]].append(t)
    out: dict[tuple, float] = {}
    for p in secimler:
        try:
            t = IK.utc(p["kayit_utc"])
        except (KeyError, ValueError, TypeError):
            continue
        onceki = [x for x in zaman.get(p.get("id"), []) if x <= t]
        if onceki:
            out[(p.get("id"), p.get("kayit_utc"))] = (t - max(onceki)).total_seconds() / 3600.0
    return out


def nedenler(p: Mapping[str, Any]) -> list[str]:
    """Kaybeden seçimin olası nedenleri (birden çok olabilir)."""
    out = []
    ev = p.get("ev")
    if ev is not None and ev < 0:
        out.append("negatif_ev")
    if p.get("clv") is not None and p["clv"] < 0:
        out.append("kapanis_aleyhte")
    if p.get("fiyat_yasi_saat") is not None and p["fiyat_yasi_saat"] > ESKI_FIYAT_SAAT:
        out.append("eski_fiyat")
    keskin = str(p.get("keskin") or "").lower()
    if keskin and keskin != "bilinmiyor" and "pinnacle" not in keskin:
        out.append("borsa_fiyati")
    beklenen = p.get("beklenen_p")
    if beklenen is not None and beklenen < UZUN_ORAN_P:
        out.append("uzun_oran")
    return out or ["varyans"]


def zenginlestir(settled: Sequence[Mapping[str, Any]], secimler: Sequence[Mapping[str, Any]],
                 tahminler: Sequence[Mapping[str, Any]], fiyatlar: Sequence[Mapping[str, Any]],
                 nesine: Sequence[Mapping[str, Any]] = ()) -> list[dict]:
    lig = {t["id"]: t.get("lig") for t in tahminler if t.get("id")}
    lig_adi = {}
    for s in (*secimler, *nesine):
        if s.get("lig_adi"):
            lig_adi.setdefault(s.get("id"), s["lig_adi"])
    yas = fiyat_yaslari(secimler, fiyatlar, tahminler)
    out = []
    for p in settled:
        r = dict(p)
        r["pazar"] = pazar_ailesi(r["secim"])
        r["lig"] = lig_adi.get(r["id"]) or lig.get(r["id"]) or "bilinmiyor"
        r["oran_bandi"] = oran_bandi(float(r["oran"]))
        r["ev_bandi"] = ev_bandi(r.get("ev"))
        r["keskin"] = str(r.get("keskin") or "bilinmiyor")
        r["fiyat_yasi_saat"] = yas.get((r["id"], r.get("kayit_utc")))
        fy = r["fiyat_yasi_saat"]
        r["fiyat_yasi"] = ("bilinmiyor" if fy is None else "≤ 2 sa" if fy <= ESKI_FIYAT_SAAT else "> 2 sa")
        r["beklenen_p"] = r.get("kapanis_adil") if r.get("kapanis_adil") is not None else r.get("adil_p")
        if r.get("tuttu") is False:
            r["nedenler"] = nedenler(r)
        out.append(r)
    return out


# ------------------------------------------------------------------------------------------------ kalıplar
def grup_ozet(ps: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    done = [p for p in ps if p.get("tuttu") is not None]
    exp = [p for p in done if p.get("beklenen_p") is not None]
    tutan = sum(1 for p in done if p["tuttu"])
    row: dict[str, Any] = {"secim": len(ps), "sonuclanan": len(done), "tutan": tutan,
                           "kar": round(sum(float(p["kar"]) for p in done), 3)}
    if done:
        row["roi"] = row["kar"] / len(done)
    if exp:
        e = sum(float(p["beklenen_p"]) for p in exp)
        v = sum(float(p["beklenen_p"]) * (1 - float(p["beklenen_p"])) for p in exp)
        t = sum(1 for p in exp if p["tuttu"])
        row["beklenen_tutan"] = round(e, 2)
        row["z"] = round((t - e) / math.sqrt(v), 2) if v > 0 else None
    clvs = [float(p["clv"]) for p in ps if p.get("clv") is not None]
    if clvs:
        m = sum(clvs) / len(clvs)
        row["clv"] = m
        row["clv_n"] = len(clvs)
        if len(clvs) > 1:
            sd = math.sqrt(sum((x - m) ** 2 for x in clvs) / (len(clvs) - 1))
            row["clv_ust"] = m + 1.96 * sd / math.sqrt(len(clvs))
    return row


_TUR_ONCELIGI = {"deger": 0, "uyari": 1, "motor_deger": 2}


def _tekil_secimler(rows: Sequence[Mapping[str, Any]]) -> list[Mapping[str, Any]]:
    """Keep one view per canonical match and normalized selection, not one per label."""
    unique: dict[tuple, Mapping[str, Any]] = {}
    for row in rows:
        key = (row["id"], row["secim"])
        old = unique.get(key)
        rank = _TUR_ONCELIGI.get(row.get("tur"), len(_TUR_ONCELIGI))
        if old is None or rank < _TUR_ONCELIGI.get(old.get("tur"), len(_TUR_ONCELIGI)):
            unique[key] = row
    return list(unique.values())


def kaliplar(rows: Sequence[Mapping[str, Any]], min_n: int = MIN_N, *, tur_rows: Sequence[Mapping[str, Any]] | None = None) -> list[dict[str, Any]]:
    out = []
    for boyut in BOYUTLAR:
        groups: dict[str, list] = defaultdict(list)
        kaynak = tur_rows if boyut == "tur" and tur_rows is not None else rows
        for r in kaynak:
            groups[str(r.get(boyut))].append(r)
        for deger, ps in groups.items():
            o = grup_ozet(ps)
            neden = []
            if o["sonuclanan"] >= min_n and o.get("z") is not None and o["z"] <= Z_ESIK:
                neden.append("tutan beklenenden anlamlı az")
            if o.get("clv_n", 0) >= min_n and o.get("clv_ust") is not None and o["clv_ust"] < 0:
                neden.append("kapanışa göre sürekli kayıp (CLV < 0)")
            durum = "kalip" if neden else ("izleniyor" if max(o["sonuclanan"], o.get("clv_n", 0)) < min_n else "normal")
            out.append({"boyut": boyut, "deger": deger, **o, "durum": durum, "isaret": neden})
    return out


def oneri(k: Mapping[str, Any]) -> str:
    ad = f"{BOYUT_AD[k['boyut']]} = {k['deger']}"
    parca = []
    if k["boyut"] == "ev_bandi" and (k["deger"].startswith("EV <") or k["deger"].startswith("EV −")):
        parca.append("seçim anında keskin fiyata göre EV eksi olan seçimler tercih ediliyor; tercihe EV ≥ 0 şartı "
                     "koymayı değerlendir")
    if "kapanışa göre sürekli kayıp (CLV < 0)" in k["isaret"]:
        parca.append("fiyat bu grupta sürekli aleyhe dönüyor; seçimi daha geç (kapanışa yakın) almayı ya da grubu "
                     "değer listesinden çıkarmayı değerlendir")
    if "tutan beklenenden anlamlı az" in k["isaret"]:
        parca.append("motorun olasılığı bu grupta fazla iyimser; eşiği yükseltmeyi ya da grubu ayrı kalibre etmeyi "
                     "değerlendir")
    return f"{ad}: " + "; ".join(parca) + " (otomatik değişiklik yapılmadı)."


# ------------------------------------------------------------------------------------------------ rapor
def _pct(x: float | None, signed: bool = False) -> str:
    if x is None:
        return "–"
    s = f"{x * 100:+.1f}" if signed else f"{x * 100:.1f}"
    return "%" + s.replace(".", ",")


def _gun(kickoff: str) -> str:
    return IK.utc(kickoff).astimezone(IK.TSI).date().isoformat()


def motor_hatalari(tah, son, pro):
    """Count each verified forecast once, including matches with no value pick."""
    pro = IK.prematch(pro)
    stats = {}
    for j in IK.join(tah, son, []):
        t = j.tahmin
        prow = pro.get(t["id"], {})
        if prow and IK.utc(prow["kickoff_utc"]) != IK.utc(t["kickoff_utc"]):
            prow = {}
        for label, probs, prefix in (("Kapanış · MS", t.get("kapanis"), "MS"),
                                     ("Pro · MS", prow.get("pro"), "MS"),
                                     ("Yarı · İY", t.get("yari"), "İY"),
                                     ("Yarı · 2Y", t.get("yari"), "2Y")):
            keys = [f"{prefix} {side}" for side in ("1", "X", "2")]
            v = IK._vector(probs or {}, keys)
            observed = IK._index(keys, j.ft, j.ht)
            if v is None or observed is None:
                continue
            row = stats.setdefault(label, {"mac": 0, "yanlis": 0, "gercek_x": 0, "kacan_x": 0,
                                           "beklenen_x": 0.0, "karisim_matrisi": [[0]*3 for _ in range(3)]})
            predicted = max(range(3), key=v.__getitem__)
            row["karisim_matrisi"][predicted][observed] += 1
            row["mac"] += 1
            row["yanlis"] += int(predicted != observed)
            row["gercek_x"] += int(observed == 1)
            row["kacan_x"] += int(observed == 1 and predicted != 1)
            row["beklenen_x"] += v[1]
    for row in stats.values():
        row["beklenen_x"] = round(row["beklenen_x"], 2)
    return stats


def analiz(ledger: IK.Ledger, min_n: int = MIN_N) -> dict[str, Any]:
    sec, tah, son, fiy, nes, pro = ledger.read_canonical("secimler", "tahminler", "sonuclar", "fiyatlar", "nesine", "pro")
    settled = IK.settle_picks(sec, tah, son, fiy)
    tum = zenginlestir(settled, sec, tah, fiy, nes)
    tur_rows = [r for r in tum if r.get("tur") not in PAS_TURLERI + AYRI_TURLER]
    rows = _tekil_secimler(tur_rows)
    pas = [r for r in tum if r.get("tur") in PAS_TURLERI]
    kayip = [r for r in rows if r.get("tuttu") is False]
    neden_say = Counter(n for r in kayip for n in r["nedenler"])
    tek_neden = Counter(r["nedenler"][0] for r in kayip if len(r["nedenler"]) == 1)
    gunler = sorted({_gun(r["kickoff_utc"]) for r in rows if r.get("tuttu") is not None})
    son_gun = gunler[-1] if gunler else None
    k = kaliplar(rows, min_n, tur_rows=tur_rows)
    return {
        "motorlar": motor_hatalari(tah, son, pro),
        "toplam": grup_ozet(rows),
        "kayip_sayisi": len(kayip),
        "neden_dagilimi": dict(neden_say.most_common()),
        "tek_nedenli": dict(tek_neden.most_common()),
        "son_gun": son_gun,
        "son_gun_kayiplar": [
            {k_: r.get(k_) for k_ in ("id", "tur", "secim", "oran", "adil_p", "ev", "kapanis_adil", "clv", "lig",
                                     "fiyat_yasi_saat", "nedenler")}
            for r in kayip if son_gun and _gun(r["kickoff_utc"]) == son_gun],
        "son_gun_ozet": grup_ozet([r for r in rows if son_gun and _gun(r["kickoff_utc"]) == son_gun]),
        "kaliplar": k,
        "oneriler": [oneri(x) for x in k if x["durum"] == "kalip"],
        "min_n": min_n,
        "pas": {**grup_ozet(pas), "kayip": sum(1 for r in pas if r.get("tuttu") is False)},
    }


def render(a: Mapping[str, Any]) -> str:
    t = a["toplam"]
    L = ["# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar", "",
         "Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). "
         "Kaynak: `data/ileri_kayit` (yalnız okunur). "
         "Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.", ""]
    if a.get("motorlar"):
        L += ["## Motorların sonuç hataları", "",
              "Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. "
              "Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.", "",
              "| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |",
              "|---|---:|---:|---:|---:|---:|"]
        for label, row in a["motorlar"].items():
            L.append(f"| {label} | {row['mac']} | {row['yanlis']} | {row['gercek_x']} | "
                     f"{row['beklenen_x']:.2f} | {row['kacan_x']} |")
        L.append("")
    pas = a.get("pas") or {}
    pas_satir = []
    if pas.get("secim"):
        pas_satir = ["## Pas tercihleri (oynanmaz)", "",
                     "Maç başına en güvenli tercih değer değil, değerli seçimi olmayan maçta en olası "
                     "seçenek; raporda Pas yazar. Yukarıdaki nedenlere ve kalıplara girmez.", "",
                     f"Kayıtlı {pas['secim']}, sonuçlanan {pas['sonuclanan']}, tutan {pas['tutan']} (beklenen "
                     f"{pas.get('beklenen_tutan', '–')}). Oynansaydı kâr/zarar {pas['kar']:+.2f} birim, kapanışa "
                     f"göre CLV {_pct(pas.get('clv'), True)} ({pas.get('clv_n', 0)} seçim).", ""]
    if not t["sonuclanan"]:
        L += ["Henüz sonuçlanmış değerli seçim yok.", ""]
        return "\n".join(L + pas_satir) + "\n"
    L += [f"Sonuçlanan {t['sonuclanan']} değerli seçimden {t['tutan']} tuttu; beklenen {t.get('beklenen_tutan', '–')} "
          f"(z = {t.get('z', '–')}). Kâr/zarar {t['kar']:+.2f} birim, getiri {_pct(t.get('roi'), True)}, "
          f"kapanışa göre CLV {_pct(t.get('clv'), True)}.", ""]
    L += ["## Kayıpların nedenleri", "",
          "Bir kayıp birden çok nedene girebilir. Yalnız `varyans` etiketli kayıp, fiyatın doğru ve değerli olduğu, "
          "yani hata sayılmayan kayıptır.", "", "| Neden | Kayıp | Açıklama |", "|---|---|---|"]
    for n, c in a["neden_dagilimi"].items():
        L.append(f"| {n} | {c} | {NEDEN_ACIKLAMA[n]} |")
    L.append("")
    sg = a["son_gun_ozet"]
    L += [f"## Son gün: {a['son_gun']}", "",
          f"{sg['sonuclanan']} sonuçlanan seçim, {sg['tutan']} tuttu (beklenen {sg.get('beklenen_tutan', '–')}). "
          f"Kâr/zarar {sg['kar']:+.2f} birim.", ""]
    if a["son_gun_kayiplar"]:
        L += ["| Maç | Tür | Seçim | Oran | Beklenen | EV | CLV | Nedenler |", "|---|---|---|---|---|---|---|---|"]
        for r in a["son_gun_kayiplar"]:
            bek = r["kapanis_adil"] if r.get("kapanis_adil") is not None else r.get("adil_p")
            L.append(f"| {r['id']} | {r['tur']} | {r['secim']} | {float(r['oran']):.2f} | {_pct(bek)} | "
                     f"{_pct(r.get('ev'), True)} | {_pct(r.get('clv'), True)} | {', '.join(r['nedenler'])} |")
        L.append("")
    kal = [k for k in a["kaliplar"] if k["durum"] == "kalip"]
    L += ["## Tekrarlayan hata kalıpları", "",
          "Aynı maç ve seçim genel hesapta bir kez sayılır. Tür kırılımları çakışabilir; toplanmaz.", "",
          f"En az {a['min_n']} sonuçlanmış seçimde, tutan sayısı beklenenden anlamlı az (z ≤ −1,96) ya da kapanış "
          "CLV'si %95 güvenle eksi olan gruplar.", ""]
    if kal:
        L += ["| Boyut | Grup | Sonuçlanan | Tutan / beklenen | z | Getiri | CLV (n) | İşaret |",
              "|---|---|---|---|---|---|---|---|"]
        for k in sorted(kal, key=lambda x: (x.get("z") or 0)):
            L.append(f"| {BOYUT_AD[k['boyut']]} | {k['deger']} | {k['sonuclanan']} | {k['tutan']} / "
                     f"{k.get('beklenen_tutan', '–')} | {k.get('z', '–')} | {_pct(k.get('roi'), True)} | "
                     f"{_pct(k.get('clv'), True)} ({k.get('clv_n', 0)}) | {'; '.join(k['isaret'])} |")
        L += ["", "### Öneriler", ""] + [f"- {o}" for o in a["oneriler"]] + [""]
    else:
        L += ["Şimdilik yok.", ""]
    izl = [k for k in a["kaliplar"] if k["durum"] == "izleniyor" and k["sonuclanan"] >= 5
           and (k.get("z") is not None and k["z"] < -1.0)]
    if izl:
        L += ["## İzlenen gruplar (örnek az)", "", f"{a['min_n']} seçimin altında ama beklenenin altında giden gruplar; "
              "kalıp sayılmaz, örnek büyüdükçe izlenir.", "",
              "| Boyut | Grup | Sonuçlanan | Tutan / beklenen | z |", "|---|---|---|---|---|"]
        for k in sorted(izl, key=lambda x: x["z"]):
            L.append(f"| {BOYUT_AD[k['boyut']]} | {k['deger']} | {k['sonuclanan']} | {k['tutan']} / "
                     f"{k.get('beklenen_tutan', '–')} | {k['z']} |")
        L.append("")
    return "\n".join(L + pas_satir) + "\n"


def yaz(ledger: IK.Ledger, md_path: Path | str, json_path: Path | str, min_n: int = MIN_N) -> dict[str, Any]:
    a = analiz(ledger, min_n)
    Path(md_path).parent.mkdir(parents=True, exist_ok=True)
    Path(md_path).write_text(render(a), encoding="utf-8")
    Path(json_path).write_text(json.dumps(a, ensure_ascii=False, indent=1, default=str) + "\n", encoding="utf-8")
    return a
