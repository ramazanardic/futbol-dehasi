"""Haftalık karne: ileri kayıttan geçen haftanın (pazartesi–pazar, TSİ) kısa özeti.

Kaynak yalnız ``data/ileri_kayit/`` defteridir (``ileri_kayit.py`` ve ``nesine_uyari.py`` yazar); bu modül hiçbir
satırı değiştirmez, ağa çıkmaz. Çıktı ``reports/ileri_kayit/HAFTALIK.md``: kısa, tablosuz Markdown. Pazartesi
sabahı okunmak üzere ``haftalik-karne`` iş akışı üretir.

Ölçüler (``ileri_kayit.settle_picks`` ile aynı tanımlar)
- Birim bahis: her seçime 1 birim; kâr = oran − 1 ya da −1.
- Çeyrek Kelly: ``strategy/bahis_miktari.miktar_ekle`` kuralı (çeyrek Kelly, seçim/maç %2, gün %10 tavanı) keskin adil
  olasılık ve alınan oranla yeniden hesaplanır; kâr kasanın yüzdesi olarak verilir. Aynı maç ve seçim birden çok
  listede çıktıysa bir kez oynanmış sayılır. Dışlanan ligdeki (``lig_disi``) ya da avantajsız seçim oynanmaz.
- CLV: alınan oran × kapanış adil olasılığı − 1. Kapanış fiyatı yalnız MS ve 2,5 için tutulur; İY ve İY/MS
  seçimlerinde CLV yoktur.
- Hafta: maçın başlama saatine göre (TSİ). Uyarıların haftası da maç saatine göredir.
- Nesine kapanışı: seçimin Nesine'deki başlamadan önceki son oranı. Kaynak önce Ramazan'ın bilgisayarının sık kaydı
  (``data/nesine_kayit``, 10 dakikada bir ve başlamaya 3 dakika kala), yoksa GitHub'ın saatlik kaydı
  (``data/ileri_kayit/*/nesine.jsonl``). Oran farkı = alınan oran / Nesine kapanış oranı − 1 (erken almak kazandırdı
  mı); Nesine CLV = alınan oran × Nesine kapanışının marjsız olasılığı − 1. İY ve İY/MS dahil bütün pazarlarda ölçülür.
"""

from __future__ import annotations

import datetime as dt
import math
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

from quantfoot.evaluation import ileri_kayit as IK
from quantfoot.evaluation import lig_karnesi as LK
from quantfoot.evaluation import nesine_kayit as NK

TSI = IK.TSI
AYLAR = ("Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım",
         "Aralık")
DEGERLI_TURLER = ("deger", "motor_deger", "yari_deger", "uyari")  # avantajlı görülen (oynanacak) seçimler
MOTORLAR: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("Kapanış Motoru (değerli seçim)", ("motor_deger",)),
    ("Yarı Motoru (İY, İY/MS değerli seçim)", ("yari_deger",)),
    ("Değer listesi (Nesine > keskin adil oran)", ("deger",)),
)
PAS_TURLERI = ("en_guvenli",)  # "en olası ≥1,30" tercih; raporda Pas, oynanmaz, motor başarısına sayılmaz
KARAR_N = 200   # kapanışı bilinen değerli seçim bundan azsa "karar için erken"
Z = 1.96


# ------------------------------------------------------------------------------------------------ zaman
def gecen_hafta(now: dt.datetime) -> tuple[dt.datetime, dt.datetime]:
    """``now``'dan önce biten son tam hafta: [pazartesi 00:00, sonraki pazartesi 00:00) TSİ."""
    today = now.astimezone(TSI).date()
    this_monday = today - dt.timedelta(days=today.weekday())
    start = dt.datetime.combine(this_monday - dt.timedelta(days=7), dt.time(0, 0), TSI)
    return start, start + dt.timedelta(days=7)


def _tarih(d: dt.date) -> str:
    return f"{d.day} {AYLAR[d.month - 1]} {d.year}"


def _in(row: Mapping[str, Any], start: dt.datetime, end: dt.datetime) -> bool:
    try:
        return start <= IK.utc(row["kickoff_utc"]) < end
    except (KeyError, TypeError, ValueError):
        return False


# ------------------------------------------------------------------------------------------------ biçim
def _num(x: float, nd: int = 2, signed: bool = False) -> str:
    s = f"{abs(x):.{nd}f}".replace(".", ",")
    if signed:
        return ("+" if x >= 0 else "−") + s
    return ("−" if x < 0 else "") + s


def _pct(x: float | None, nd: int = 1, signed: bool = True) -> str:
    if x is None:
        return "yok"
    return ("" if not signed else "+" if x >= 0 else "−") + "%" + f"{abs(100 * x):.{nd}f}".replace(".", ",")


# ------------------------------------------------------------------------------------------------ hesap
def _ci(xs: Sequence[float]) -> float | None:
    if len(xs) < 2:
        return None
    m = sum(xs) / len(xs)
    return Z * math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) / math.sqrt(len(xs))


def tekil(picks: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Aynı maç + seçim bir kez (önce kaydedilen)."""
    seen: set[tuple] = set()
    out = []
    for p in sorted(picks, key=lambda r: str(r.get("kayit_utc") or "")):
        key = (p.get("id"), p.get("secim"))
        if key in seen:
            continue
        seen.add(key)
        out.append(dict(p))
    return out


def kelly_ekle(picks: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Tekil değerli seçimlere çeyrek Kelly payı (``kelly_pay``, kasanın oranı) ve kârı (``kelly_kar``) ekler."""
    from quantfoot.strategy.bahis_miktari import miktar_ekle

    rows = [{**p, "home": p.get("id"), "away": None,
             "adil_p": None if p.get("lig_disi") else p.get("adil_p")} for p in picks]
    sized = miktar_ekle(rows, prob_key="adil_p", odds_key="oran")
    out = []
    for p, s in zip(picks, sized):
        pay = float(s.get("miktar_pay") or 0.0)
        kar = None
        if p.get("kar") is not None:
            kar = pay * (float(p["oran"]) - 1.0) if p.get("tuttu") else -pay
        out.append({**p, "kelly_pay": pay, "kelly_kar": kar})
    return out


def ozet(picks: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Seçim listesi özeti: sayılar, birim kâr/getiri, CLV, (varsa) çeyrek Kelly."""
    done = [p for p in picks if p.get("kar") is not None]
    clvs = [float(p["clv"]) for p in picks if p.get("clv") is not None]
    kar = sum(float(p["kar"]) for p in done)
    out: dict[str, Any] = {
        "secim": len(picks), "sonuclanan": len(done), "tutan": sum(1 for p in done if p.get("tuttu")),
        "bekleyen": len(picks) - len(done), "kar": kar, "getiri": kar / len(done) if done else None,
        "clv_n": len(clvs), "clv": sum(clvs) / len(clvs) if clvs else None, "clv_ci": _ci(clvs),
        "clv_pozitif": sum(1 for c in clvs if c > 0) / len(clvs) if clvs else None,
    }
    if any("kelly_pay" in p for p in picks):
        played = [p for p in picks if p.get("kelly_pay")]
        kdone = [p for p in played if p.get("kelly_kar") is not None]
        staked = sum(p["kelly_pay"] for p in kdone)
        kk = sum(p["kelly_kar"] for p in kdone)
        out.update(kelly_bahis=len(played), kelly_sonuclanan=len(kdone), kelly_yatirilan=staked, kelly_kar=kk,
                   kelly_getiri=kk / staked if staked else None)
    return out


def nesine_kapanis_ekle(picks: Sequence[Mapping[str, Any]], sik: Iterable[Mapping[str, Any]],
                        saatlik: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Seçimlere Nesine kapanış oranı (``nesine_kapanis``), oran farkı, Nesine CLV ve kaynağı ekler."""
    kaynaklar = [("sık kayıt", NK.kapanis(sik)), ("saatlik kayıt", NK.kapanis(saatlik))]
    out = []
    for p in picks:
        q = dict(p)
        for ad, (by_kod, by_id) in kaynaklar:
            row = by_kod.get(p.get("nesine_kod")) if p.get("nesine_kod") is not None else None
            row = row or by_id.get(p.get("id"))
            sel = IK.norm_market(p.get("secim", ""))
            oran = NK.piyasa(row).get(sel) if row else None
            if not oran:
                continue
            fair = NK.adil(row).get(sel)
            taken = float(p["oran"])
            q.update(nesine_kapanis=oran, nesine_fark=taken / oran - 1.0, nesine_kaynak=ad,
                     nesine_clv=taken * fair - 1.0 if fair else None)
            break
        out.append(q)
    return out


def veri(ledger: IK.Ledger, kayit_kok: Path | str | None = None) -> dict[str, Any]:
    """Defterin tamamı + ölçülmüş seçimler. ``kayit_kok``: sık Nesine kaydı (varsayılan defterin yanındaki
    ``nesine_kayit``; yoksa yalnız saatlik kayıt kullanılır)."""
    t, s, f, sec, c, u, n = (ledger.read(k) for k in ("tahminler", "sonuclar", "fiyatlar", "secimler", "calisma",
                                                      "uyari", "nesine"))
    kok = Path(kayit_kok) if kayit_kok is not None else Path(ledger.root).parent / "nesine_kayit"
    sik = NK.oku(kok)
    settled = nesine_kapanis_ekle(IK.settle_picks(sec + [x for x in u if x.get("id")], t, s, f), sik,
                                  NK.saatlik_satirlar(n))
    degerli = kelly_ekle(tekil(p for p in settled if p.get("tur") in DEGERLI_TURLER))
    return {"tahminler": t, "sonuclar": s, "calisma": c, "uyari": u, "settled": settled, "degerli": degerli,
            "sik_kayit": sik}


PAZAR_GRUPLARI = (("MS", ("MS ",)), ("2,5 Alt/Üst", ("2.5 ",)), ("İY", ("İY 1", "İY X", "İY 2")),
                  ("İY/MS", ("İY/MS ",)))


def nesine_ozet(picks: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    olc = [p for p in picks if p.get("nesine_kapanis")]
    farks = [float(p["nesine_fark"]) for p in olc]
    clvs = [float(p["nesine_clv"]) for p in olc if p.get("nesine_clv") is not None]
    return {"n": len(olc), "fark": sum(farks) / len(farks) if farks else None,
            "iyi": sum(1 for x in farks if x > 1e-9) / len(farks) if farks else None,
            "kotu": sum(1 for x in farks if x < -1e-9) / len(farks) if farks else None,
            "clv": sum(clvs) / len(clvs) if clvs else None, "clv_ci": _ci(clvs),
            "sik": sum(1 for p in olc if p.get("nesine_kaynak") == "sık kayıt")}


def _nesine_satir(baslik: str, picks: Sequence[Mapping[str, Any]]) -> str:
    o = nesine_ozet(picks)
    if not o["n"]:
        return f"- {baslik}: Nesine kapanış oranı bilinen değerli seçim yok."
    ci = f" ±{_pct(o['clv_ci'], 2, signed=False)}" if o.get("clv_ci") is not None else ""
    return (f"- {baslik}: {o['n']} seçim; alınan oran Nesine kapanışından ortalama {_pct(o['fark'], 2)} "
            f"(kapanıştan iyi {_pct(o['iyi'], 0, signed=False)}, kötü {_pct(o['kotu'], 0, signed=False)}); "
            f"Nesine CLV {_pct(o['clv'], 2)}{ci}.")


# ------------------------------------------------------------------------------------------------ metin
def _satir_ozet(o: Mapping[str, Any]) -> str:
    if not o["secim"]:
        return "seçim yok"
    parts = [f"{o['secim']} seçim", f"{o['sonuclanan']} sonuçlandı ({o['tutan']} tuttu, "
             f"{o['sonuclanan'] - o['tutan']} kaybetti)"]
    if o["bekleyen"]:
        parts.append(f"{o['bekleyen']} sonuç bekliyor")
    if o["sonuclanan"]:
        parts.append(f"birim kâr {_num(o['kar'], signed=True)} (getiri {_pct(o['getiri'])})")
    parts.append(f"CLV {_pct(o['clv'], 2)}" + (f" (n {o['clv_n']})" if o["clv_n"] else ""))
    return ", ".join(parts)


def _blok(baslik: str, o: Mapping[str, Any]) -> list[str]:
    lines = [f"## {baslik}", ""]
    if not o["secim"]:
        return lines + ["- Değerli seçim yok.", ""]
    lines.append(f"- Seçim: {o['secim']}; sonuçlanan {o['sonuclanan']}: {o['tutan']} kazanan, "
                 f"{o['sonuclanan'] - o['tutan']} kaybeden; sonuç bekleyen {o['bekleyen']}.")
    if o["sonuclanan"]:
        lines.append(f"- Birim bahis (her seçime 1 birim): kâr {_num(o['kar'], signed=True)} birim, "
                     f"getiri {_pct(o['getiri'])}.")
    else:
        lines.append("- Birim bahis: sonuçlanan seçim yok.")
    if o.get("kelly_bahis"):
        if o["kelly_sonuclanan"]:
            lines.append(f"- Çeyrek Kelly: {o['kelly_bahis']} bahis, sonuçlanan {o['kelly_sonuclanan']}; yatırılan "
                         f"kasanın {_pct(o['kelly_yatirilan'], 2, signed=False)}, kâr kasanın "
                         f"{_pct(o['kelly_kar'], 2)}, getiri {_pct(o['kelly_getiri'])}.")
        else:
            lines.append(f"- Çeyrek Kelly: {o['kelly_bahis']} bahis, henüz sonuçlanan yok.")
    elif "kelly_bahis" in o:
        lines.append("- Çeyrek Kelly: kurala göre oynanacak seçim çıkmadı (avantaj tavanın altında).")
    if o["clv_n"]:
        ci = f" ±{_pct(o['clv_ci'], 2, signed=False)}" if o.get("clv_ci") is not None else ""
        lines.append(f"- Kapanışa göre kazanç (CLV): ortalama {_pct(o['clv'], 2)}{ci} (n {o['clv_n']}); "
                     f"CLV'si pozitif seçim oranı {_pct(o['clv_pozitif'], 0, signed=False)}.")
    else:
        lines.append("- Kapanışa göre kazanç (CLV): kapanış fiyatı bilinen seçim yok.")
    return lines + [""]


def _yorum(tum: Mapping[str, Any], hafta: Mapping[str, Any]) -> str:
    n, m, ci = tum["clv_n"], tum["clv"], tum["clv_ci"]
    if n < KARAR_N or m is None or ci is None:
        ek = " Bu haftanın kâr ya da zararı şansla açıklanabilir." if hafta["sonuclanan"] else ""
        return (f"Henüz karar için erken: başlangıçtan bu yana kapanışı bilinen {n} değerli seçim var, güvenilir bir "
                f"yargı için en az {KARAR_N} gerekiyor.{ek}")
    if m - ci > 0:
        return (f"Değerli seçimler kapanış oranını düzenli yeniyor: ortalama CLV {_pct(m, 2)}, %95 alt sınır "
                f"{_pct(m - ci, 2)} ({n} seçim). Kâr/zarar yine de kısa vadede şansa açık.")
    if m + ci < 0:
        return (f"Değerli seçimler kapanış oranını düzenli kaybediyor: ortalama CLV {_pct(m, 2)}, %95 üst sınır "
                f"{_pct(m + ci, 2)} ({n} seçim). Sistem şu an piyasayı yenmiyor.")
    return (f"Kapanışa göre kazanç sıfırdan ayırt edilemiyor (ortalama {_pct(m, 2)} ±"
            f"{_pct(ci, 2, signed=False)}, {n} seçim): piyasayı yendiğine dair kanıt henüz yok.")


def render(v: Mapping[str, Any], start: dt.datetime, end: dt.datetime, now: dt.datetime) -> str:
    t, s, settled, degerli = v["tahminler"], v["sonuclar"], v["settled"], v["degerli"]
    hafta_t = [x for x in t if _in(x, start, end)]
    ids = {x["id"] for x in hafta_t}
    sonuc_ids = {x["id"] for x in s if x.get("ft") is not None}
    hafta_degerli = [p for p in degerli if _in(p, start, end)]
    hafta_settled = [p for p in settled if _in(p, start, end)]
    o_hafta, o_tum = ozet(hafta_degerli), ozet(degerli)
    son_gun = (end - dt.timedelta(days=1)).date()
    lines = ["# Haftalık karne", "",
             f"Üretildi: {now.astimezone(TSI):%Y-%m-%d %H:%M} TSİ",
             f"Kapsam: {_tarih(start.date())} pazartesi – {_tarih(son_gun)} pazar (maç başlama saati, TSİ)",
             "Kaynak: data/ileri_kayit (maç öncesi kaydedilen tahmin ve seçimler). Üreten: scripts/haftalik_karne.py.",
             ""]

    # Veri durumu
    lines += ["## Veri durumu", ""]
    if not hafta_t:
        lines.append("- Bu hafta ileri kayıtta maç yok; aşağıdaki haftalık bölümler boş, toplamlar başlangıçtan "
                     "bugüne.")
    else:
        bekleyen = len(ids - sonuc_ids)
        lines.append(f"- Kayıtlı maç: {len(hafta_t)}; sonucu doğrulanan {len(ids & sonuc_ids)}, sonuç bekleyen ya "
                     f"da ESPN'de bulunamayan {bekleyen}.")
        calisma = [c for c in v["calisma"] if _in({"kickoff_utc": c.get("kayit_utc")}, start, end)]
        nes = sum(1 for c in calisma if str(c.get("nesine") or "").startswith("hata"))
        espn = sum(1 for c in calisma if c.get("espn_hata"))
        if calisma:
            lines.append(f"- Kayıt çalışması: {len(calisma)}; Nesine okunamayan {nes}, ESPN günü okunamayan {espn}.")
        else:
            lines.append("- Bu haftaya ait kayıt çalışması özeti yok.")
    lines.append("")

    lines += _blok("Bu hafta: değerli seçimler", o_hafta)

    # Motor dökümü
    lines += ["## Motor dökümü (bu hafta)", ""]
    for ad, turler in MOTORLAR:
        lines.append(f"- {ad}: {_satir_ozet(ozet([p for p in hafta_settled if p.get('tur') in turler]))}.")
    lines.append("- İlk motor (fiyatsız ve canlı maçlar): ileri kayda seçim yazmıyor, bu karnede ölçülmüyor.")
    lines.append("- Not: İY ve İY/MS için keskin kapanış fiyatı tutulmadığından Yarı Motoru seçimlerinde CLV yok "
                 "(Nesine kapanışına göre ölçü aşağıda).")
    lines.append("")

    # Pas tercihleri: motor başarısından ayrı
    pas = [p for p in hafta_settled if p.get("tur") in PAS_TURLERI]
    lines += ["## Pas tercihleri (bu hafta, oynanmaz)", ""]
    lines.append(f"- Maç başına en güvenli tercih: {_satir_ozet(ozet(pas))}.")
    lines.append("- Bunlar değer değil, değerli seçimi olmayan maçta 1,30 ve üstü en olası seçenek; raporda Pas "
                 "yazar. Nesine marjıyla alındığı için CLV'si doğal olarak eksidir; yukarıdaki motor ve değerli "
                 "seçim sayılarına girmez.")
    lines.append("")

    # Lig karnesi (başlangıçtan bugüne; kural bütün geçmişe bakar)
    karne = LK.ozet([p for p in settled if p.get("tur") in LK.DEGER_TURLERI], t)
    olculen = [r for r in karne if r["clv"] is not None and r["lig"] != LK.BILINMIYOR]
    lines += ["## Lig karnesi (başlangıçtan bugüne, değer listesi + uyarılar)", ""]
    if not olculen:
        lines.append("- Lig adı ve kapanışı bilinen değer seçimi yok.")
    else:
        iyi = olculen[:3]
        kotu = [r for r in reversed(olculen) if r not in iyi][:3]

        def _lig(r: Mapping[str, Any]) -> str:
            return f"{r['lig']} (CLV {_pct(r['clv'], 2)}, {r['clv_n']} seçim)"

        lines.append("- En iyi: " + "; ".join(_lig(r) for r in iyi) + ".")
        if kotu:
            lines.append("- En kötü: " + "; ".join(_lig(r) for r in kotu) + ".")
    bilinmeyen = next((r for r in karne if r["lig"] == LK.BILINMIYOR), None)
    if bilinmeyen:
        lines.append(f"- Ligi bilinmeyen seçim: {bilinmeyen['secim']} (lig adı eski satırlarda yok).")
    disli = [r["lig"] for r in karne if r["dislandi"]]
    lines.append("- Dışlanan lig: " + (", ".join(disli) if disli else "yok") +
                 f" (kural: kapanışlı en az {LK.MIN_N} seçim ve CLV'nin %95 üst sınırı sıfırın altında).")
    lines.append("")

    # Nesine gecikme uyarıları
    u_hafta = [x for x in v["uyari"] if _in(x, start, end)]
    u_olc = tekil(p for p in hafta_settled if p.get("tur") == "uyari")
    lines += ["## Nesine gecikme uyarıları (bu hafta)", ""]
    if not u_hafta:
        lines.append("- Uyarı yok.")
    else:
        eslesmeyen = sum(1 for x in u_hafta if not x.get("id"))
        lines.append(f"- Uyarı: {len(u_hafta)}" + (f"; deftere eşlenemeyen (ölçülemeyen) {eslesmeyen}" if eslesmeyen
                                                    else "") + ".")
        lines.append(f"- Sonuç: {_satir_ozet(ozet(u_olc))}.")
    lines.append("")

    # Nesine kapanışı (sık kayıt varsa onunla): İY ve İY/MS dahil
    lines += ["## Nesine kapanışına göre (İY ve İY/MS dahil)", ""]
    lines.append(_nesine_satir("Bu hafta", hafta_degerli))
    for ad, prefix in PAZAR_GRUPLARI:
        grup = [p for p in hafta_degerli if str(p.get("secim", "")).startswith(prefix)]
        if any(p.get("nesine_kapanis") for p in grup):
            lines.append("  " + _nesine_satir(ad, grup))
    lines.append(_nesine_satir("Başlangıçtan bugüne", degerli))
    sik_mac = {r.get("kod") for r in v.get("sik_kayit") or [] if _in({"kickoff_utc": r.get("ko")}, start, end)}
    o_h = nesine_ozet(hafta_degerli)
    if sik_mac:
        lines.append(f"- Sık kayıt (bilgisayardan, 10 dakikada bir): bu hafta {len(sik_mac)} maç; ölçülen seçimlerin "
                     f"{o_h['sik']} tanesi bu kayıttan, kalanı saatlik kayıttan.")
    else:
        lines.append("- Sık kayıt (bilgisayardan, 10 dakikada bir) bu hafta yok; ölçü GitHub'ın saatlik kaydıyla "
                     "(kapanışa en çok bir saat kala oran).")
    lines.append("")

    lines += _blok("Başlangıçtan bugüne: değerli seçimler", o_tum)
    lines += ["## Yorum", "", _yorum(o_tum, o_hafta), ""]
    return "\n".join(lines)


def yaz(ledger: IK.Ledger, path, now: dt.datetime | None = None, kayit_kok: Path | str | None = None) -> bool:
    """``path``'e geçen haftanın karnesini yazar. İçerik (üretim saati hariç) değişmediyse dosyaya dokunmaz."""
    now = now or dt.datetime.now(dt.timezone.utc)
    start, end = gecen_hafta(now)
    text = render(veri(ledger, kayit_kok), start, end, now)
    path = Path(path)

    def _govde(x: str) -> list[str]:
        return [ln for ln in x.splitlines() if not ln.startswith("Üretildi: ")]

    if path.exists() and _govde(path.read_text(encoding="utf-8")) == _govde(text):
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True

