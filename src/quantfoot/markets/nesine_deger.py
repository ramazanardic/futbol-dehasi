"""Nesine oranlarını keskin piyasanın (Pinnacle / borsa) marjsız adil olasılığıyla karşılaştırır.

Değerli bahis: ``Nesine oranı × adil olasılık − 1 ≥ eşik``. Adil olasılık, ``data/global_odds/latest/references.json``
içindeki keskin referanstan power devig ile alınır (Pinnacle varsa o, yoksa Betfair/Smarkets/Matchbook borsa orta
fiyatı). Nesine oranları giriş gerektirmeyen herkese açık bülten uç noktasından okunur.

Geçmiş ölçüm (``reports/research/nesine_deger.md``): ~%6 marjlı tek bir yumuşak büro (Bet365) Pinnacle'ın ön
kapanış adil oranını maçların ancak ~%0,1–0,5'inde geçiyor; bu seçimlerin getirisi istatistiksel olarak sıfırdan
ayırt edilemiyor ama kapanışa karşı (CLV) ortalaması eşik %2 ve üstünde pozitif. Bu liste garanti değildir; uzun
vadede ölçülecek tek şey kapanış oranına göre kazançtır.
"""

from __future__ import annotations

from quantfoot.data.fixture_scope import excluded
from collections import defaultdict
import datetime as dt
import json
import math
from pathlib import Path
from typing import Any, Iterable, Mapping

import numpy as np

from quantfoot.data.fixture_identity import MAX_GAP_MINUTES, same_nesine_fixture
from quantfoot.markets.selection_policy import MAX_SHARP_AGE_H
from quantfoot.models.probability_fusion import devig_power as _canonical_devig_power

NESINE_PREBULTEN_URL = "https://bulten.nesine.com/api/bulten/getprebultenfull"
NESINE_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Referer": "https://www.nesine.com/",
    "Accept": "application/json",
}
REFERENCES_PATH = Path(__file__).resolve().parents[3] / "data" / "global_odds" / "latest" / "references.json"

from quantfoot.models.kapanis_motoru import MAX_EDGE as MAX_EV  # noqa: E402  bunun üstü çoğunlukla yanlış eşleşme
from quantfoot.models.kapanis_motoru import MIN_EDGE as MIN_EV  # noqa: E402  %4: CLV'nin gürültüden ayrıştığı eşik
# Keskin fiyatın makul marj aralığı (Σ 1/oran). Borsa orta fiyatı 1,00, Pinnacle ~1,03–1,05, football-data'nın Betfair
# geri fiyatı 1,00–1,09. 11 Ara dosyasında 232 football-data satırının 7'si 1,13–2,97 (ör. FCSB–Sepsi 1,37/5,30/1,39;
# Otelul–Petrolul 1,01/1,01/1,01): ince piyasanın bozuk fiyatı. Aralık dışı fiyat keskin referans sayılmaz.
MARJ_ALT, MARJ_UST = 0.97, 1.12
MIN_NAME_SCORE = 0.80

MAX_KICKOFF_GAP_H = MAX_GAP_MINUTES / 60

PRE_MS, PRE_OU25 = 1, 12  # Nesine bülten pazar kimlikleri (MS, 2,5 Alt/Üst)

# İY ve İY/MS pazarları resmî kimlikleriyle okunur (``data/nesine_pazarlar.json``: 7 = 1. Yarı Sonucu, 5 = İlk
# Yarı/Maç Sonucu). Oranlar yalnız sağlamadır: kimlik ya da seçenek sırası değişirse pazar hiç yazılmaz. Eskiden İY
# "oranı en çok benzeyen üçlü pazar" diye seçiliyordu ve dengeli maçlarda 586 (ev sahibi hangi yarıda daha çok gol
# atar) İY sanılabiliyordu; İY/MS yoksa İY de atılıyordu.
PRE_IYMS, PRE_IY = 5, 7
HTFT_ORDER = ("1/1", "1/0", "1/2", "0/1", "0/0", "0/2", "2/1", "2/0", "2/2")
IYMS_TOL = 0.07   # MS toplamı farkı; yanlış sıra X'te ~0,12+ fark verir
IY_TOL = 0.05     # İY olasılıkları ile İY/MS ilk yarı toplamı farkı
# İY ile MS arasındaki kaba tutarlılık (12-19 Aralık 2026 ham kaydı, 1.312 maçta 12.020 İY oranı): ev payının
# (1/(1+2)) farkı −0,10…+0,06, beraberliğin MS'ye göre fazlası +0,09…+0,22 arasında. Sınırlar bunların dışında kalır.
IY_PAY_TOL = 0.15
IY_X_FAZLA = (0.04, 0.30)
IY_TOPLAM = (1.0, 1.35)  # Σ(1/oran); kayıtta 1,07–1,25 (çifte şans ~2,5)


MS_KG_SIRASI = ("MS 1 + KG Var", "MS 1 + KG Yok", "MS X + KG Var", "MS X + KG Yok", "MS 2 + KG Var", "MS 2 + KG Yok")
# 17 Ara 2026 öncesi ayrıştırıcının Nesine 1..6 konumlarına yanlışlıkla verdiği adlar
_ESKI_MS_KG = ("MS 1 + KG Var", "MS X + KG Var", "MS 2 + KG Var", "MS 1 + KG Yok", "MS X + KG Yok", "MS 2 + KG Yok")


def _ms_kg_hatasi(oranlar: Mapping[str, Any], adlar: tuple[str, ...]) -> float | None:
    """Konum adları ``adlar`` iken birleşik oranların aynı satırdaki MS oranlarıyla payı ne kadar ayrışıyor."""
    try:
        birlesik = [1 / float(oranlar[k]) for k in MS_KG_SIRASI]
        ms = [1 / float(oranlar[k]) for k in ("MS 1", "MS X", "MS 2")]
    except (KeyError, TypeError, ValueError, ZeroDivisionError):
        return None
    sb, sm = sum(birlesik), sum(ms)
    pay = dict(zip(adlar, (x / sb for x in birlesik)))  # konum i, adlar[i] adıyla saklanmış
    gercek = dict(zip(MS_KG_SIRASI, (pay[a] for a in adlar)))
    return sum(abs(gercek[f"MS {s} + KG Var"] + gercek[f"MS {s} + KG Yok"] - m / sm) for s, m in zip("1X2", ms))


# Düzeltilmiş ayrıştırıcının deftere yazdığı ilk satır 2026-12-17T11:15:14Z; son eski satır 11:00:05Z. Bu andan önce
# yazılan her satır eski adlandırmayla yazıldı (681 satırlık denetimde MS oranı olan 641 satırın hepsi bununla uyumlu).
MS_KG_DUZELTME_UTC = dt.datetime(2026, 12, 17, 11, 10, tzinfo=dt.timezone.utc)


def _eski_okuma(oranlar: Mapping[str, Any]) -> dict[str, Any]:
    """Eski kayıtta konum i'nin oranı _ESKI_MS_KG[i] adıyla saklandı: konum sırasına geri dizip doğru adı verir."""
    return {MS_KG_SIRASI[i]: oranlar[ad] for i, ad in enumerate(_ESKI_MS_KG)}


def _kayit_zamani(kayit_utc: Any) -> dt.datetime | None:
    if kayit_utc is None:
        return None
    try:
        t = dt.datetime.fromisoformat(str(kayit_utc).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def ms_kg_duzelt(oranlar: Mapping[str, Any], kayit_utc: Any = None) -> dict[str, Any]:
    """Eski kayıtlardaki yanlış adlı MS + KG oranlarını düzeltir; doğru satırı ve yetersiz veriyi değiştirmez.

    1. Satırda MS 1/X/2 oranı varsa ve iki okumadan biri açıkça tutarlıysa (sapma farkı ≥ 0,1) o okuma seçilir:
       doğru sırada sapma ~0,01, yanlış adlandırmada ~0,2–0,5'tir.
    2. Aksi halde (MS oranı yok ya da iki takım denk olduğu için ayrışma belirsiz) kayıt zamanı karar verir:
       ``MS_KG_DUZELTME_UTC`` öncesi satırlar eski ayrıştırıcıdan çıktı ve yeniden adlandırılır.
    3. Zaman da yoksa satıra dokunulmaz.
    """
    out = dict(oranlar)
    if not all(k in oranlar for k in MS_KG_SIRASI):
        return out
    eski_okuma = _eski_okuma(oranlar)
    if all(k in oranlar for k in ("MS 1", "MS X", "MS 2")):
        ms = {k: oranlar[k] for k in ("MS 1", "MS X", "MS 2")}
        dogru = _ms_kg_hatasi({**{k: oranlar[k] for k in MS_KG_SIRASI}, **ms}, MS_KG_SIRASI)
        eski = _ms_kg_hatasi({**eski_okuma, **ms}, MS_KG_SIRASI)
        if dogru is not None and eski is not None and abs(dogru - eski) >= 0.1:
            if eski < dogru:
                out.update(eski_okuma)
            return out
    t = _kayit_zamani(kayit_utc)
    if t is not None and t < MS_KG_DUZELTME_UTC:
        out.update(eski_okuma)
    return out


def _odd(x: Any) -> float | None:
    if isinstance(x, bool):
        return None
    try:
        o = float(x)
    except (TypeError, ValueError):
        return None
    return o if math.isfinite(o) and o > 1.01 else None


def makul_marj(odds: Iterable[Any]) -> bool:
    """Oranlar geçerli ve toplam ters oran (1 + marj) ``MARJ_ALT``–``MARJ_UST`` arasında mı."""
    try:
        vals = [float(o) for o in odds]
    except (TypeError, ValueError):
        return False
    if len(vals) < 2 or not all(math.isfinite(v) and v > 1.0 for v in vals):
        return False
    return MARJ_ALT <= sum(1.0 / v for v in vals) <= MARJ_UST


def devig_power(odds: Iterable[float]) -> list[float] | None:
    """Power devig: Σ (1/o)^k = 1. Uzun oranı sıfıra itmez (Goto'nun aksine).

    Hesap tek kanonik uygulamadadır (``probability_fusion.devig_power``); burada yalnız geçersiz girdi ``None`` döner.
    """
    try:
        items = list(odds)
        if any(isinstance(o, (bool, np.bool_)) for o in items):
            return None
        return _canonical_devig_power([float(o) for o in items])
    except (TypeError, ValueError, OverflowError):
        return None


def nesine_adil(odds: Iterable[float]) -> list[float] | None:
    """Nesine oranlarının marjsız olasılıkları: orantılı yöntem, (1/o) / Σ(1/o).

    Nesine payı ~%23; Power bu kadar büyük payda favoriyi şişirip uzun oranı eziyor. 11-23 Aralık 2026 defterinde
    983 maçta Power'lı Nesine olasılığı orantılıdan 0,0107 log-loss kötüydü ve motor Nesine'yi geçiyor görünüyordu;
    orantılıda fark 0,0003 (sıfırdan ayrılmıyor). Dar marjlı keskin fiyatlarda (Pinnacle, borsa) ``devig_power`` kalır.
    """
    if devig_power(items := list(odds)) is None:  # aynı geçerlilik denetimi
        return None
    inv = [1.0 / float(o) for o in items]
    return [v / sum(inv) for v in inv]


def _parse_time(value: Any) -> dt.datetime | None:
    if value in (None, ""):
        return None
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        ts = float(value) / (1000.0 if value > 1e11 else 1.0)
        return dt.datetime.fromtimestamp(ts, tz=dt.timezone.utc)
    s = str(value).strip().replace("Z", "+00:00")
    try:
        t = dt.datetime.fromisoformat(s)
    except ValueError:
        return None
    if t.tzinfo is None:  # Nesine saatleri TSİ (UTC+3)
        t = t.replace(tzinfo=dt.timezone(dt.timedelta(hours=3)))
    return t.astimezone(dt.timezone.utc)


def league_names(payload: Mapping[str, Any]) -> dict[str, str]:
    """Bültenin lig tablosu: lig kodu -> lig adı.

    Gerçek bültende maç satırında lig adı yoktur; maçın ``LC`` alanı ``sg.LA`` listesindeki ligin ``LID``'sidir
    (11 Ara canlı bülten: ``LA`` = ``[{"LID": 584, "N": "Türkiye Süper Ligi", ...}]``). ``LN`` yalnız bazı yan
    listelerde (``EWMA``) bulunur; testler onu kullandığı için o da okunur. Anahtar metin: ``LC`` bazen sayı bazen
    metin gelir."""
    out: dict[str, str] = {}
    for lg in ((payload or {}).get("sg") or {}).get("LA") or []:
        if isinstance(lg, Mapping) and lg.get("LID") is not None and lg.get("N"):
            out[str(lg["LID"])] = str(lg["N"]).strip()
    return out


def parse_prebulten(payload: Mapping[str, Any], include_closed: bool = False) -> list[dict[str, Any]]:
    """Nesine maç öncesi bülteninden futbol maçlarının açık MS ve 2,5 Alt/Üst oranları (``odds``), tanınabildiyse
    açık İY ve İY/MS oranları (``yari_odds``) ve bu pazarların açık/kapalı durumu (``durum``).

    Açık MS ya da 2,5 oranı olmayan maç atlanır; ``include_closed`` ile pazarları kapalı maçlar da (durumuyla) döner."""
    out = []
    ligler = league_names(payload)
    for e in ((payload or {}).get("sg") or {}).get("EA") or []:
        league_name = e.get("LN") or ligler.get(str(e.get("LC")))
        if isinstance(league_name, str) and ("Haftalık Bahisler" in league_name or "Özel Bahisler" in league_name):
            continue
        if e.get("TYPE") not in (1, None) or excluded(e) or excluded({"league": ligler.get(str(e.get("LC")))}):
            continue
        odds: dict[str, float] = {}
        by_id: dict[Any, list[tuple[bool, dict]]] = defaultdict(list)
        is_open: dict[Any, bool] = {}
        for m in e.get("MA") or []:
            oc = {o.get("N"): _odd(o.get("O")) for o in m.get("OCA") or []}
            mtid, opened = m.get("MTID"), not ("MS" in m and str(m.get("MS")) not in ("1",))
            by_id[mtid].append((opened, oc))
            is_open[mtid] = is_open.get(mtid, False) or opened
        every = []
        any_ms = {}
        for mtid, rows in by_id.items():
            # Do not use an open sibling's status to publish the suspended sibling's prices.
            active = is_open[mtid]
            vectors = [oc for opened, oc in rows if opened == active]
            oc = vectors[0]
            if any(candidate != oc for candidate in vectors[1:]):
                continue  # conflicting copies of this recognized market, no first/last wins
            every.append((mtid, oc))
            if mtid == PRE_MS and all(oc.get(n) for n in (1, 2, 3)):
                any_ms = {"MS 1": oc[1], "MS X": oc[2], "MS 2": oc[3]}
                if active:
                    odds.update(any_ms)
            elif active and mtid == PRE_OU25 and oc.get(1) and oc.get(2):
                odds.update({"2,5 Alt": oc[1], "2,5 Üst": oc[2]})
        yari, ids = half_markets(every, any_ms)
        durum = {name: ("açık" if is_open[mtid] else "kapalı")
                 for name, mtid in (("MS", PRE_MS), ("2,5 Alt/Üst", PRE_OU25), ("İY", ids.get("iy")),
                                    ("İY/MS", ids.get("iyms"))) if mtid is not None and mtid in is_open}
        yari = {k: v for k, v in yari.items()
                if is_open[ids["iyms"] if k.startswith("İY/MS") else ids["iy"]]}
        if not (odds or (include_closed and (yari or durum))):
            continue
        kickoff = _parse_time(e.get("ESD")) or _parse_time(f"{e.get('D', '')}T{e.get('T', '')}")
        ek = extended_markets(e.get("MA") or [])
        row = {"code": e.get("C"), "home": e.get("HN"), "away": e.get("AN"),
               "league": e.get("LN") or ligler.get(str(e.get("LC"))),
               "kickoff_utc": kickoff.isoformat() if kickoff else None, "odds": odds, "durum": durum}
        if yari:  # "odds" yalnız MS ve 2,5 kalır: onu okuyan eski kod değişmez
            row.update(yari_odds=yari, yari_mtid=ids)
        if ek:
            row["ek_odds"] = ek
        out.append(row)
    return out


def _sov_float(val: Any) -> float | None:
    if val in (None, ""):
        return None
    try:
        v = float(str(val).replace(",", "."))
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def _valid_pair(oc: Mapping[Any, float | None], min_margin: float = 0.99, max_margin: float = 1.35) -> bool:
    o1, o2 = oc.get(1), oc.get(2)
    if not (o1 and o2):
        return False
    total = (1.0 / float(o1)) + (1.0 / float(o2))
    return min_margin <= total <= max_margin


def extended_markets(markets: Iterable[Mapping[str, Any]]) -> dict[str, float]:
    """Nesine bülteninden ek pazarlar (KG, 2Y, 0.5–4.5, takım golü, gol aralığı, kombine, çifte şans, tek/çift).

    Çifte Şans (``MTID=3`` maç, ``8`` İY, ``10`` 2Y; sıra 1X, 12, X2) yalnız aynı bültendeki üçlü sonuçla
    (``MTID=1``, ``7``, ``9``) tutarlıysa alınır. Tek/Çift ``MTID=49`` maç, ``450`` İY (sıra Tek, Çift).
    """
    markets = list(markets)
    merged: dict[str, float] = {}
    conflicted: set[str] = set()
    trios: dict[Any, list[float]] = {}
    for m in markets:
        if "MS" in m and str(m.get("MS")) not in ("1",):
            continue
        if m.get("MTID") in (1, 7, 9):
            oc3 = {o.get("N"): _odd(o.get("O")) for o in m.get("OCA") or []}
            if all(oc3.get(n) for n in (1, 2, 3)):
                trios.setdefault(m.get("MTID"), [float(oc3[n]) for n in (1, 2, 3)])  # type: ignore[arg-type]
    for m in markets:
        out: dict[str, float] = {}
        if "MS" in m and str(m.get("MS")) not in ("1",):
            continue
        mtid = m.get("MTID")
        oc = {o.get("N"): _odd(o.get("O")) for o in m.get("OCA") or []}
        sov = _sov_float(m.get("SOV"))
        if mtid in _DC_MTID and all(oc.get(n) for n in (1, 2, 3)):
            dc = [float(oc[n]) for n in (1, 2, 3)]  # type: ignore[arg-type]
            ref = trios.get(_DC_MTID[mtid][1])
            if ref is not None and _dc_consistent(dc, ref):
                prefix = _DC_MTID[mtid][0]
                out.update({f"{prefix}ÇŞ 1X": dc[0], f"{prefix}ÇŞ 12": dc[1], f"{prefix}ÇŞ X2": dc[2]})
        elif mtid in (49, 450) and _valid_pair(oc):
            prefix = "" if mtid == 49 else "İY "
            out.update({f"{prefix}Tek": oc[1], f"{prefix}Çift": oc[2]})  # type: ignore[dict-item]
        elif mtid == 9 and all(oc.get(n) for n in (1, 2, 3)):
            out.update({"2Y 1": oc[1], "2Y X": oc[2], "2Y 2": oc[3]})  # type: ignore[dict-item]
        elif mtid == 207 and sov in (None, 0.5) and _valid_pair(oc):
            out.update({"0.5 Alt": oc[1], "0.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid == 11 and _valid_pair(oc):
            out.update({"1.5 Alt": oc[1], "1.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid == 13 and _valid_pair(oc):
            out.update({"3.5 Alt": oc[1], "3.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif (mtid == 581 or (mtid == 155 and sov == 4.5)) and _valid_pair(oc):
            out.update({"4.5 Alt": oc[1], "4.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid == 155 and sov in (0.5, 1.5, 3.5) and _valid_pair(oc):
            out.update({f"{sov:g} Alt": oc[1], f"{sov:g} Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid in (69, 209) and sov in (None, 0.5) and _valid_pair(oc):
            out.update({"İY 0.5 Alt": oc[1], "İY 0.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid in (14, 70) and sov in (None, 1.5) and _valid_pair(oc):
            out.update({"İY 1.5 Alt": oc[1], "İY 1.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid in (15, 71) and sov in (None, 2.5) and _valid_pair(oc):
            out.update({"İY 2.5 Alt": oc[1], "İY 2.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid == 281 and sov in (None, 1.5) and _valid_pair(oc):
            out.update({"2Y 1.5 Alt": oc[1], "2Y 1.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid == 212 and sov in (None, 0.5) and _valid_pair(oc):
            out.update({"Ev 0.5 Alt": oc[1], "Ev 0.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid == 256 and sov in (None, 0.5) and _valid_pair(oc):
            out.update({"Dep 0.5 Alt": oc[1], "Dep 0.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid == 20 and sov in (None, 1.5) and _valid_pair(oc):
            out.update({"Ev 1.5 Alt": oc[1], "Ev 1.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid in (29, 86) and sov in (None, 1.5) and _valid_pair(oc):
            out.update({"Dep 1.5 Alt": oc[1], "Dep 1.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid == 326 and sov in (None, 2.5) and _valid_pair(oc):
            out.update({"Ev 2.5 Alt": oc[1], "Ev 2.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid == 328 and sov in (None, 2.5) and _valid_pair(oc):
            out.update({"Dep 2.5 Alt": oc[1], "Dep 2.5 Üst": oc[2]})  # type: ignore[dict-item]
        elif mtid in (38, 287, 359, 368) and _valid_pair(oc):
            out.update({"KG Var": oc[1], "KG Yok": oc[2]})  # type: ignore[dict-item]
        elif mtid == 452 and _valid_pair(oc):
            out.update({"İY KG Var": oc[1], "İY KG Yok": oc[2]})  # type: ignore[dict-item]
        elif mtid == 599 and _valid_pair(oc):
            out.update({"2Y KG Var": oc[1], "2Y KG Yok": oc[2]})  # type: ignore[dict-item]
        elif mtid == 43 and all(oc.get(n) for n in (1, 2, 3, 4)):
            for n, label in ((1, "0-1 Gol"), (2, "2-3 Gol"), (3, "4-5 Gol"), (4, "6+ Gol")):
                out[label] = float(oc[n])  # type: ignore[arg-type]
        elif mtid == 48 and all(oc.get(n) for n in (1, 2, 3)):
            for n, label in ((1, "En Çok Gol 1Y"), (2, "En Çok Gol Eşit"), (3, "En Çok Gol 2Y")):
                out[label] = float(oc[n])  # type: ignore[arg-type]
        elif mtid == 342:
            for n, side in ((4, "1"), (5, "X"), (6, "2")):
                if oc.get(n):
                    out[f"MS {side} + 1.5 Üst"] = float(oc[n])  # type: ignore[arg-type]
        elif mtid == 343:
            for n, label in ((1, "MS 1 + 2.5 Alt"), (2, "MS X + 2.5 Alt"), (3, "MS 2 + 2.5 Alt"),
                             (4, "MS 1 + 2.5 Üst"), (5, "MS X + 2.5 Üst"), (6, "MS 2 + 2.5 Üst")):
                if oc.get(n):
                    out[label] = float(oc[n])  # type: ignore[arg-type]
        elif mtid == 272 and sov in (3.5, 4.5):
            line = f"{sov:g}"
            for n, label in ((1, f"MS 1 + {line} Alt"), (2, f"MS X + {line} Alt"), (3, f"MS 2 + {line} Alt"),
                             (4, f"MS 1 + {line} Üst"), (5, f"MS X + {line} Üst"), (6, f"MS 2 + {line} Üst")):
                if oc.get(n):
                    out[label] = float(oc[n])  # type: ignore[arg-type]
        elif mtid == 414:
            # Nesine sırası sonuç başına Var/Yok çiftidir (17 Ara 2026, 405 maçta MS ve KG oranlarıyla doğrulandı).
            for n, label in enumerate(MS_KG_SIRASI, start=1):
                if oc.get(n):
                    out[label] = float(oc[n])  # type: ignore[arg-type]
        elif mtid == 446:
            for n, label in ((1, "2.5 Alt + KG Var"), (2, "2.5 Üst + KG Var"),
                             (3, "2.5 Alt + KG Yok"), (4, "2.5 Üst + KG Yok")):
                if oc.get(n):
                    out[label] = float(oc[n])  # type: ignore[arg-type]
        elif mtid == 410 and sov == 3.5:
            for n, label in ((1, "3.5 Alt + KG Var"), (2, "3.5 Üst + KG Var"),
                             (3, "3.5 Alt + KG Yok"), (4, "3.5 Üst + KG Yok")):
                if oc.get(n):
                    out[label] = float(oc[n])  # type: ignore[arg-type]
        elif mtid in (6, 268) and sov in (-3.0, -2.0, -1.0, 1.0, 2.0, 3.0) and all(oc.get(n) for n in (1, 2, 3)):
            h = int(sov)
            out.update({f"Hnd({h:+d}) 1": oc[1], f"Hnd({h:+d}) X": oc[2], f"Hnd({h:+d}) 2": oc[3]})  # type: ignore[dict-item]
        elif mtid in (777, 779):
            bound = 6 if mtid == 777 else 3
            prefix = "Skor " if mtid == 777 else "İY Skor "
            for o in m.get("OCA") or []:
                odd = _odd(o.get("O"))
                on = str(o.get("ON") or "").strip().replace(":", "-")
                parts = on.split("-")
                if odd and len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
                    x, y = int(parts[0]), int(parts[1])
                    if 0 <= x <= bound and 0 <= y <= bound:
                        out[f"{prefix}{x}-{y}"] = float(odd)
        elif mtid == 216 and sov in (8.5, 9.5, 10.5) and _valid_pair(oc):
            out.update({f"Korner {sov:g} Alt": oc[1], f"Korner {sov:g} Üst": oc[2]})  # type: ignore[dict-item]
        # Rows for the same logical market can arrive more than once (even with different MTIDs).
        # One conflicting outcome invalidates that quote's whole vector, independent of order.
        if conflicted.intersection(out) or any(key in merged and merged[key] != value for key, value in out.items()):
            conflicted.update(out)
            for key in out:
                merged.pop(key, None)
        else:
            merged.update(out)
    return merged


# Çifte Şans pazar kimliği → (etiket öneki, tutarlılık için aynı yarının üçlü sonuç kimliği).
_DC_MTID: dict[int, tuple[str, int]] = {3: ("", 1), 8: ("İY ", 7), 10: ("2Y ", 9)}
DC_TOL = 0.06


def _dc_consistent(dc: list[float], trio: list[float]) -> bool:
    """Çifte şans oranlarının ima ettiği olasılıklar (1X, 12, X2) üçlü sonucun ikili toplamlarına yakın mı.

    Kimlik ya da sıra yanlış okunursa fark büyür ve pazar alınmaz.
    """
    if not (all(math.isfinite(o) and o > 1.0 for o in dc + trio)):
        return False
    inv = [1.0 / o for o in dc]
    if not 1.94 <= sum(inv) <= 2.70:  # Nesine çifte şans payı yüksek: toplam çoğunlukla ~2,5
        return False
    q = [2.0 * v / sum(inv) for v in inv]
    t = [1.0 / o for o in trio]
    p = [v / sum(t) for v in t]
    implied = [p[0] + p[1], p[0] + p[2], p[1] + p[2]]
    return max(abs(a - b) for a, b in zip(q, implied)) <= DC_TOL


def _full(oc: Mapping[Any, float | None], n: int) -> list[float] | None:
    """N 1..n'in hepsi geçerli ve fazlası yoksa oranlar (sırayla)."""
    keys = {k for k, v in oc.items() if v}
    if keys != set(range(1, n + 1)):
        return None
    return [float(oc[i]) for i in range(1, n + 1)]  # type: ignore[arg-type]


def _both(odds: list[float]) -> list[list[float]]:
    """Marj iki yolla atılır (power ve orantılı); büro marjı hangi biçimde koyduysa biri ona yakın düşer."""
    inv = [1.0 / o for o in odds]
    prop = [v / sum(inv) for v in inv]
    return [devig_power(odds) or prop, prop]


def _iy_tutarli(o3: list[float], ms_odds: list[float]) -> bool:
    """Üçlü oran bu maçın ilk yarı sonucu olabilir mi: ev payı MS'ye yakın, beraberlik MS'dekinden belirgin yüksek."""
    if not IY_TOPLAM[0] <= sum(1.0 / o for o in o3) <= IY_TOPLAM[1]:
        return False
    h, m = ([v / sum(inv) for v in inv] for inv in ([1.0 / o for o in o3], [1.0 / o for o in ms_odds]))
    return (abs(h[0] / (h[0] + h[2]) - m[0] / (m[0] + m[2])) <= IY_PAY_TOL
            and IY_X_FAZLA[0] <= h[1] - m[1] <= IY_X_FAZLA[1])


def half_markets(markets: Iterable[tuple[Any, Mapping[Any, float | None]]],
                 ms_odds: Mapping[str, float]) -> tuple[dict[str, float], dict[str, Any]]:
    """Maçın açık pazarlarından İY ve İY/MS oranları ({"İY 1": .., "İY/MS 2/1": ..}) ve pazar kimlikleri.

    Pazar resmî kimliğiyle bulunur; İY/MS'nin MS toplamı ve İY'nin İY/MS'ye (varsa) ve MS'ye uyumu sağlamadır, tutmayan
    pazar yazılmaz. İY/MS kapalı ya da yoksa İY yine okunur. MS yoksa boş döner.
    """
    trio = [ms_odds.get(k) for k in ("MS 1", "MS X", "MS 2")]
    if not all(trio):
        return {}, {}
    ms = [float(o) for o in trio]  # type: ignore[arg-type]
    by_id = dict(markets)
    out: dict[str, float] = {}
    ids: dict[str, Any] = {}
    o9 = _full(by_id.get(PRE_IYMS) or {}, 9)
    if o9:
        gap = min(max(abs(sum(p9[j::3]) - ms_p[j]) for j in range(3)) for p9, ms_p in zip(_both(o9), _both(ms)))
        if gap > IYMS_TOL:
            o9 = None
    if o9:
        out.update({f"İY/MS {k}": round(o, 2) for k, o in zip(HTFT_ORDER, o9)})
        ids["iyms"] = PRE_IYMS
    o3 = _full(by_id.get(PRE_IY) or {}, 3)
    if o3 and _iy_tutarli(o3, ms):
        if not o9 or min(max(abs(sum(p9[3 * j: 3 * j + 3]) - p3[j]) for j in range(3))
                         for p9, p3 in zip(_both(o9), _both(o3))) <= IY_TOL:
            out.update({"İY 1": round(o3[0], 2), "İY X": round(o3[1], 2), "İY 2": round(o3[2], 2)})
            ids["iy"] = PRE_IY
    return out, ids


def market_catalog(payload: Mapping[str, Any]) -> dict[str, int]:
    """Bültendeki açık pazar kimlikleri ve kaç maçta göründükleri ("MTID/seçenek sayısı" → maç). Tanı için."""
    seen: dict[str, int] = {}
    ligler = league_names(payload)
    for e in ((payload or {}).get("sg") or {}).get("EA") or []:
        league_name = e.get("LN") or ligler.get(str(e.get("LC")))
        if isinstance(league_name, str) and ("Haftalık Bahisler" in league_name or "Özel Bahisler" in league_name):
            continue
        if e.get("TYPE") not in (1, None) or excluded(e) or excluded({"league": ligler.get(str(e.get("LC")))}):
            continue
        for m in e.get("MA") or []:
            if "MS" in m and str(m.get("MS")) not in ("1",):
                continue
            key = f"{m.get('MTID')}/{len(m.get('OCA') or [])}"
            seen[key] = seen.get(key, 0) + 1
    return dict(sorted(seen.items(), key=lambda kv: -kv[1]))


def fetch_prebulten(timeout: int = 30, session=None) -> dict[str, Any]:
    """Herkese açık bülten JSON'u. Hata olursa nedenini ``RuntimeError`` ile açıkça bildirir."""
    import requests

    s = session or requests
    try:
        r = s.get(NESINE_PREBULTEN_URL, headers=NESINE_HEADERS, timeout=timeout)
    except Exception as exc:  # ağ / proxy / DNS
        raise RuntimeError(f"Nesine bültenine bağlanılamadı: {exc}") from exc
    if r.status_code != 200:
        raise RuntimeError(f"Nesine bülteni HTTP {r.status_code} döndü (erişim engeli veya uç nokta değişti).")
    try:
        return r.json()
    except ValueError as exc:
        raise RuntimeError("Nesine bülteni JSON değil (uç nokta değişmiş olabilir).") from exc


def load_references(path: Path | str = REFERENCES_PATH) -> list[dict[str, Any]]:
    p = Path(path)
    if not p.exists():
        return []
    data = json.loads(p.read_text(encoding="utf-8"))
    rows = data.get("references") or [] if isinstance(data, dict) else data
    return [r for r in rows if not excluded(r)]


def sharp_fair(ref: Mapping[str, Any]) -> dict[str, float]:
    """Keskin referanstan marjsız olasılıklar (MS üçlüsü ve 2,5 Alt/Üst)."""
    out: dict[str, float] = {}
    x12 = ref.get("x12")
    if x12 and len(x12) == 3 and all(_odd(o) for o in x12) and makul_marj(x12):
        p = devig_power(x12)
        if p:
            out.update({"MS 1": p[0], "MS X": p[1], "MS 2": p[2]})
    ou = ref.get("ou")
    if ou and len(ou) == 2 and ou[1] and all(_odd(o) for o in ou[1]) and makul_marj(ou[1]):
        line = float(ou[0])
        p = devig_power(ou[1])  # [Üst, Alt]
        if p and line == 2.5:
            out.update({"2,5 Üst": p[0], "2,5 Alt": p[1]})
        elif p and line in (1.5, 3.5, 4.5):
            out.update({f"{line:g} Üst": p[0], f"{line:g} Alt": p[1]})
    return out


def source_rank(source: Any) -> int:
    """Keskin kaynak sırası (küçük önce): 0 canlı Pinnacle, 1 canlı borsa orta fiyatı (Smarkets, Matchbook,
    Polymarket), 2 football-data dosyası, 3 diğer.

    football-data'nın fiyatı canlı değil: dosyadaki oranlar sitenin dosyayı güncellediği anda toplanır (hafta sonu
    maçları için çoğunlukla cuma, hafta içi için salı) ve Betfair için orta değil geri (back) fiyattır. Önceden
    "betfair" adı yüzünden borsalarla aynı sırada, 2.5 fiyatı ve büro sayısı yüzünden çoğu maçta canlı borsanın
    önüne geçiyordu (11 Ara: 151 maçta).

    Polymarket ölçümle canlı borsa sırasında (reports/research/polymarket_olcum.md, Eyl 2025–Ara 2026): maçtan
    5 dk önceki fiyatı aynı 2.677 maçta Betfair borsası kapanışıyla aynı isabette (1X2 log-loss 0,9879 / 0,9875,
    2,5 Alt/Üst 0,6686 / 0,6694), hacim diliminden bağımsız; 6 saat önceki fiyatı football-data'nın Betfair
    fiyatından iyi (0,9942 / 0,9948). Canlı satırlar yine hacim, likidite ve %4 aralık kapısından geçer."""
    s = str(source or "").lower()
    if "polymarket" in s:
        return 1
    if "football-data" in s:
        return 2
    return 0 if "pinnacle" in s else 1 if ("betfair" in s or "borsa" in s) else 3


_source_rank = source_rank


def match_reference(match: Mapping[str, Any], refs: list[Mapping[str, Any]],
                    min_score: float = MIN_NAME_SCORE) -> Mapping[str, Any] | None:
    """Ad benzerliği eşiği + başlama saati ile eşleşen keskin referanslardan kaynak önceliği en yüksek olanı
    (Pinnacle önce); eşit öncelikte en yeni fiyat, sonra ad benzerliği yüksek olan."""
    adaylar = matched_references(match, refs, min_score)
    return adaylar[0] if adaylar else None


def matched_references(match: Mapping[str, Any], refs: list[Mapping[str, Any]],
                       min_score: float = MIN_NAME_SCORE) -> list[Mapping[str, Any]]:
    """Maçla eşleşen bütün keskin referanslar, ``match_reference`` öncelik sırasıyla."""
    from quantfoot.data.fixture_identity import fixture_similarity as name_similarity

    if excluded(match):
        return []
    ko = _parse_time(match.get("kickoff_utc"))
    found: list[tuple[tuple[float, float, float], Mapping[str, Any]]] = []
    for r in refs:
        if excluded(r):
            continue
        sh = name_similarity(str(match.get("home") or ""), str(r.get("home") or ""))
        sa = name_similarity(str(match.get("away") or ""), str(r.get("away") or ""))
        if min(sh, sa) < min_score and not same_nesine_fixture(match, r):
            continue
        rko = _parse_time(r.get("kickoff_utc"))
        if not ko or not rko or abs((ko - rko).total_seconds()) / 3600 > MAX_KICKOFF_GAP_H:
            continue
        if not sharp_fair(r):
            continue
        # Eşik (0,80) aynı maçı zaten garanti ediyor; eşiği geçenler arasında kaynak önceliği ad benzerliğinden önce
        # gelir. Önceden ad yazımı biraz daha benzeyen zayıf kaynak (football-data dosyası) Pinnacle'ın önüne geçiyordu.
        # Eşit öncelikli iki borsadan yenisi kullanılır: 21 Ara'da Bac Ninh maçında 66 dakikalık Smarkets fiyatı, adı
        # Nesine yazımına daha çok benzediği için 6 dakikalık Matchbook fiyatının önüne geçmişti.
        fetched = _parse_time(r.get("fetched_utc"))
        found.append(((_source_rank(str(r.get("source"))), -fetched.timestamp() if fetched else math.inf, -(sh + sa)), r))
    return [r for _key, r in sorted(found, key=lambda item: item[0])]


# Aynı çekim turunda alınan borsa fiyatlarının saatleri arasındaki en büyük fark (turda ölçülen fark birkaç dakika,
# turlar arası yarım saat). Eşik seçimi değil, "aynı tur mu" sorusudur.
AYNI_TUR_DK = 10


def _dogrulayan_fiyatlar(refs: list[Mapping[str, Any]]) -> list[Mapping[str, Any]]:
    """Değeri doğrulaması gereken fiyatlar: varsa Pinnacle ve en yeni turdaki bütün borsalar; yoksa öncelikli referans.

    Önceki turdan kalan borsa fiyatı ne değer yazdırır (Bac Ninh, 21 Ara) ne de taze borsaların birlikte gösterdiği
    değeri engeller (Wiliete - Nouadhibou, 20 Ara: iki taze borsa +%12, 32 dakikalık Smarkets -%30).
    """
    pinnacle = [r for r in refs if _source_rank(str(r.get("source"))) == 0][:1]
    borsa = [r for r in refs if _source_rank(str(r.get("source"))) == 1]
    saat = [_parse_time(r.get("fetched_utc")) for r in borsa]
    en_yeni = max((t for t in saat if t), default=None)
    tur = [r for r, t in zip(borsa, saat)
           if t and en_yeni and (en_yeni - t).total_seconds() <= AYNI_TUR_DK * 60]
    return pinnacle + tur or refs[:1]


def value_bets(matches: list[Mapping[str, Any]], refs: list[Mapping[str, Any]], *, min_ev: float = MIN_EV,
               min_odds: float = 1.0, max_ev: float = MAX_EV, now: dt.datetime | None = None,
               max_age_h: float = MAX_SHARP_AGE_H, clock_skew_minutes: float = 0, dislanan: Iterable[str] | None = None) -> list[dict[str, Any]]:
    """Nesine oranı × keskin adil olasılık − 1 ≥ ``min_ev`` olan seçimler, EV'ye göre azalan.

    Olasılık, Pinnacle ile en yeni turdaki borsa fiyatlarının en düşüğüdür: değer, hepsi doğrularsa yazılır
    (``_dogrulayan_fiyatlar``).

    Her satırda ``miktar_pay``: kasanın önerilen oranı (``strategy/bahis_miktari.py``; 0 = Pas).
    ``dislanan``: lig karnesinin çıkardığı Nesine lig adları (``evaluation/lig_karnesi.py``); bu liglerin maçları
    listeye ve miktar tavanlarına girmez.
    """
    now = now or dt.datetime.now(dt.timezone.utc)
    if not math.isfinite(max_age_h) or max_age_h < 0:
        return []
    max_age_h = min(max_age_h, MAX_SHARP_AGE_H)
    skip = {str(x) for x in dislanan or ()}
    # Eski referanslar eşleşmeden önce elenir: yoksa ad/kaynak sırasıyla seçilen eski bir Pinnacle satırı, aynı maçın
    # taze borsa fiyatını gölgeler ve maç tümden atlanırdı.
    # Zaman damgası olmayan fiyat da eski sayılır (günün raporu da öyle sayıyor; önceden burada geçiyordu).
    from quantfoot.data.sharp_sources import checked_reference

    refs = [r for raw in refs if (r := checked_reference(raw, now, max_age_hours=max_age_h)) is not None
            and (f := _parse_time(r.get("fetched_utc"))) is not None
            and -clock_skew_minutes / 60 <= (now - f).total_seconds() / 3600 <= max_age_h]
    rows = []
    for m in matches:
        kickoff = _parse_time(m.get("kickoff_utc"))
        if kickoff is None or kickoff <= now or (skip and str(m.get("league") or "") in skip):
            continue
        adil = [(sharp_fair(r), r) for r in _dogrulayan_fiyatlar(matched_references(m, refs))]
        for sel, o in (m.get("odds") or {}).items():
            fiyatlar = [(f[sel], r) for f, r in adil if f.get(sel) is not None]
            if not fiyatlar or o < min_odds:
                continue
            p, ref = min(fiyatlar, key=lambda item: item[0])
            fetched = _parse_time(ref.get("fetched_utc"))
            age_h = (now - fetched).total_seconds() / 3600 if fetched else None
            ev = o * p - 1.0
            if min_ev <= ev < max_ev:
                rows.append({"home": m.get("home"), "away": m.get("away"), "league": m.get("league"),
                             "kickoff_utc": m.get("kickoff_utc"), "selection": sel, "nesine_odds": o,
                             "fair_prob": round(p, 4), "fair_odds": round(1 / p, 3), "ev": round(ev, 4),
                             "sharp_source": ref.get("source"), "sharp_fetched_utc": ref.get("fetched_utc"),
                             "sharp_kickoff_utc": ref.get("kickoff_utc"), "sharp_age_h": round(age_h, 1) if age_h is not None else None})
    rows.sort(key=lambda r: -r["ev"])
    from quantfoot.strategy.bahis_miktari import miktar_ekle

    return miktar_ekle(rows)  # çeyrek Kelly, seçim/maç %2, gün %10 tavanı (strategy/bahis_miktari.py)


def nesine_margin(odds: Mapping[str, float]) -> dict[str, float]:
    """Nesine'nin pazar başına marjı (bilgi amaçlı)."""
    out = {}
    trio = [odds.get(k) for k in ("MS 1", "MS X", "MS 2")]
    if all(trio):
        out["MS"] = sum(1 / o for o in trio) - 1
    pair = [odds.get(k) for k in ("2,5 Alt", "2,5 Üst")]
    if all(pair):
        out["2,5"] = sum(1 / o for o in pair) - 1
    return out
