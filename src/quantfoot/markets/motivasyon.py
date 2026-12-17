"""Sezon/turnuva motivasyon sinyali: Polymarket uzun vadeli piyasalarından takımın "oyunda ne var" ölçüsü.

Polymarket'te şampiyonluk, ilk 4 (Şampiyonlar Ligi), küme düşme ve tur atlama piyasaları evet/hayır sözleşmeleriyle
işlem görür ("Will Arsenal win the 2025–26 English Premier League?"). Evet fiyatı ``p`` o hedefin piyasa olasılığıdır.

Motivasyon ölçüsü: bir hedefin sonucu ne kadar **belirsizse** kalan maçlar o kadar önemlidir. Bernoulli varyansı
``4·p·(1−p)`` bu belirsizliği 0–1 aralığında verir (p = 0,5'te 1; p = 0 ya da 1'de 0, yani "hedefsiz" ya da
"işi bitmiş" takım). Takımın motivasyon skoru, hedefleri arasındaki en yüksek belirsizliktir; hangi hedeften geldiği
de yazılır. Skor araştırma/rapor girdisidir; ölçülmeden olasılığa karışmaz (AGENTS.md).
"""

from __future__ import annotations

import datetime as dt
import re
from typing import Any, Iterable, Mapping

__all__ = ["HEDEFLER", "fetch_uzun_vade", "hedef_cozumle", "motivasyon_skorlari", "uzun_vade_sozlesmeleri"]

UZUN_VADE_MAX_SPREAD = 0.10  # alış-satış farkı bundan genişse sözleşme kullanılmaz
TEK_TARAF_SINIR = 0.02  # tek taraflı defter yalnız uçta (≈0 ya da ≈1) kabul edilir

HEDEFLER = ("sampiyonluk", "ilk4", "kume_dusme", "tur_atlama")
_KALIPLAR: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("kume_dusme", re.compile(r"^will (?P<takim>.+?) be relegated(?: from (?:the )?(?P<lig>.+?))?\??$", re.I)),
    ("ilk4", re.compile(r"^will (?P<takim>.+?) finish (?:in )?(?:the )?top[ -]?4(?: (?:in|of) (?:the )?(?P<lig>.+?))?\??$",
                        re.I)),
    ("tur_atlama", re.compile(r"^will (?P<takim>.+?) (?:advance|qualify|reach)(?: to)? (?:the )?(?P<lig>.+?)\??$", re.I)),
    ("sampiyonluk", re.compile(r"^will (?P<takim>.+?) win (?:the )?(?P<lig>.+?)\??$", re.I)),
)
_KADIN = re.compile(r"\b(?:women'?s?|wsl|nwsl|ladies|frauen|femenina|feminine)\b", re.I)
# Tek maç sözleşmeleri ("Will Arsenal win on 2026-12-20?", "... vs ...") uzun vade değildir.
_TEK_MAC = re.compile(r"\bon \d{4}-\d{2}-\d{2}\b|\bvs?\.?\s|\b(?:match|game|today|tonight|half)\b", re.I)


def hedef_cozumle(soru: str) -> tuple[str, str, str] | None:
    """Sözleşme sorusu -> (hedef, takım, yarışma). Kadın futbolu ve tanınmayan soru ``None``."""
    s = " ".join(str(soru or "").split())
    if not s or _KADIN.search(s) or _TEK_MAC.search(s):
        return None
    for hedef, kalip in _KALIPLAR:
        if m := kalip.match(s):
            takim = m["takim"].strip()
            if not takim or len(takim) > 60:
                return None
            return hedef, takim, (m["lig"] or "").strip()
    return None


def _evet_fiyati(market: Mapping[str, Any]) -> float | None:
    outcomes = market.get("outcomes")
    prices = market.get("outcomePrices")
    if isinstance(outcomes, str) or isinstance(prices, str):
        import json

        try:
            outcomes = json.loads(outcomes) if isinstance(outcomes, str) else outcomes
            prices = json.loads(prices) if isinstance(prices, str) else prices
        except ValueError:
            return None
    if not isinstance(outcomes, list) or not isinstance(prices, list) or len(outcomes) != len(prices):
        return None
    if not outcomes or str(outcomes[0]).strip().casefold() != "yes":
        return None
    # Gamma bestBid/bestAsk "Yes" tarafıdır. outcomePrices geniş defterde anlamsız orta noktadır
    # (canlı örnek: alış 0,005 / satış 0,99 → "%49,75 Avrupa'ya katılır").
    def _f(x: Any) -> float | None:
        try:
            v = float(x)
        except (TypeError, ValueError):
            return None
        return v if 0.0 <= v <= 1.0 else None

    bid, ask = _f(market.get("bestBid")), _f(market.get("bestAsk"))
    if bid is not None and ask is not None:
        if ask < bid or ask - bid > UZUN_VADE_MAX_SPREAD:
            return None
        return (bid + ask) / 2.0
    if bid is None and ask is not None:
        return ask / 2.0 if ask <= TEK_TARAF_SINIR else None  # alıcısız ama neredeyse sıfır
    if ask is None and bid is not None:
        return (1.0 + bid) / 2.0 if bid >= 1.0 - TEK_TARAF_SINIR else None
    return None


def uzun_vade_sozlesmeleri(events: Iterable[Mapping[str, Any]], *, min_hacim_usd: float = 1_000.0,
                           simdi: dt.datetime | None = None) -> list[dict[str, Any]]:
    """Gamma ``/events`` kayıtlarından açık, yeterli hacimli uzun vade sözleşmeleri."""
    simdi = simdi or dt.datetime.now(dt.timezone.utc)
    out: list[dict[str, Any]] = []
    for ev in events:
        for m in ev.get("markets") or []:
            if not isinstance(m, Mapping) or m.get("closed") or m.get("active") is False:
                continue
            coz = hedef_cozumle(str(m.get("question") or ""))
            p = _evet_fiyati(m)
            if coz is None or p is None:
                continue
            try:
                hacim = float(m.get("volumeNum") or m.get("volume") or 0.0)
            except (TypeError, ValueError):
                hacim = 0.0
            if hacim < min_hacim_usd:
                continue
            hedef, takim, lig = coz
            out.append({"hedef": hedef, "takim": takim, "yarisma": lig or str(ev.get("title") or ""),
                        "p": round(p, 4), "hacim_usd": round(hacim, 2), "kontrol_utc": simdi.isoformat(timespec="seconds")})
    return out


def motivasyon_skorlari(sozlesmeler: Iterable[Mapping[str, Any]]) -> dict[str, dict[str, Any]]:
    """Takım -> {skor (0–1), hedef, p, hedefler}. Aynı takımın aynı hedefi birden çok kez varsa hacimlisi alınır."""
    en_iyi: dict[tuple[str, str], Mapping[str, Any]] = {}
    for s in sozlesmeler:
        k = (str(s["takim"]).casefold(), str(s["hedef"]))
        if k not in en_iyi or float(s.get("hacim_usd") or 0) > float(en_iyi[k].get("hacim_usd") or 0):
            en_iyi[k] = s
    takimlar: dict[str, dict[str, Any]] = {}
    for (_, hedef), s in en_iyi.items():
        p = float(s["p"])
        belirsizlik = round(4.0 * p * (1.0 - p), 4)
        t = takimlar.setdefault(str(s["takim"]), {"skor": 0.0, "hedef": None, "p": None, "hedefler": {}})
        t["hedefler"][hedef] = {"p": p, "belirsizlik": belirsizlik}
        if belirsizlik > t["skor"]:
            t.update(skor=belirsizlik, hedef=hedef, p=p)
    return takimlar


def fetch_uzun_vade(*, session: Any = None, en_fazla_sayfa: int = 3, sure_s: float = 40.0,
                    simdi: dt.datetime | None = None) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Gamma ``/events`` (futbol lig etiketleri) üzerinden açık uzun vade sözleşmelerini çeker; anahtarsız, ücretsiz."""
    import time

    from quantfoot.data.polymarket import GAMMA_API, _build_session, _request_json, fetch_sports_tags, tag_params

    sess = session or _build_session()
    bitis = time.monotonic() + max(5.0, sure_s)
    log: dict[str, Any] = {"etiket": 0, "sayfa": 0, "etkinlik": 0}
    gorulen: dict[str, Mapping[str, Any]] = {}
    for etiket in fetch_sports_tags(sess, deadline=bitis):
        if time.monotonic() >= bitis:
            break
        log["etiket"] += 1
        for sayfa in range(en_fazla_sayfa):
            batch = _request_json(sess, "GET", f"{GAMMA_API}/events",
                                  params={"active": "true", "closed": "false", **tag_params(etiket), "limit": 100,
                                          "offset": sayfa * 100},
                                  timeout=(6.0, 12.0), retries=1, deadline=bitis)
            log["sayfa"] += 1
            if not isinstance(batch, list) or not batch:
                break
            for ev in batch:
                if isinstance(ev, Mapping) and ev.get("id") is not None:
                    gorulen[str(ev["id"])] = ev
            if len(batch) < 100:
                break
    log["etkinlik"] = len(gorulen)
    return uzun_vade_sozlesmeleri(gorulen.values(), simdi=simdi), log
