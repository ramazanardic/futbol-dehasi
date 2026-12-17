"""Anlık Nesine gecikme taraması: Nesine oranı, taze borsa fiyatının adil oranını belirgin geçince deftere kayıt.

Nesine oranlarını keskin piyasadan geç günceller. ``nesine-uyari`` iş akışı 10 dakikada bir, başlamasına 8 saatten az
kalmış maçlar için Nesine bültenini ve Smarkets + Matchbook borsa fiyatlarını aynı anda okur; Nesine oranı × adil
olasılık − 1 eşiği geçen seçimi deftere yazar (``scripts/nesine_uyari.py``). Hiçbir yere mesaj gönderilmez.

Tek borsa kaynağında uyarı eşiği en az %6. Diğer uygun kaynaklarda eşik tam maç pazarlarında %4 (``ESIK``), yarı bağımlı pazarlarda %5 (``selection_policy.value_threshold``). Gerekçe
(``reports/research/nesine_deger.md``, football-data 2023+ dokunulmamış test): yumuşak oranın Pinnacle adil oranını %2
geçtiği seçimlerde kapanışa göre kazanç (CLV) Bet365'te +%0,6 (±2,3, sıfırdan ayrılmıyor), piyasanın en yüksek oranında
+%2,4; %4'te Bet365 +%2,5, en yüksek oranda +%3,6 (±0,7). Seyrek ve daha sağlam olanı
seçildi: %4 eşiği seçim sayısını yarıdan fazla azaltıp CLV'yi yükseltiyor.

Taze fiyat şartı: keskin fiyat aynı turda çekilir ve ``TAZE_DK``'dan eskiyse kullanılmaz; borsa defterinin alış-satış
aralığı %4'ten genişse (``fetch_global_odds.MAX_SPREAD``) fiyat zaten alınmaz. Maç iki borsada da varsa fark her
ikisine göre hesaplanır ve küçüğü alınır: biri eskimiş ya da ince defterse yanlış uyarı çıkmasın.
Kaynak kalitesi ``consensus_engine`` ile etiketlenir (``keskin_taze``, ``coklu_borsa_konsensus``, ``tek_borsa_fiyati``);
önceki keskin referans verilirse ``detect_steam_lag`` ile keskin piyasa hareketi (steam) ve Nesine gecikmesi ölçülür.
Aynı maç ve seçim için bir kez kaydedilir. Lig karnesinin dışladığı ligler uyarılmaz. Bahis tavsiyesi değildir.

İzleme etiketi: genç takım ve rezerv liglerindeki (U21, U23, Premier Lig 2, Profesyonel Gelişim Ligi) adaylar
``izleme="genc_lig"`` ile işaretlenir, eşik değişmez. Gerekçe (``reports/research/nesine_marj.md``, 11-17 Aralık
2026): Nesine fiyatının kapanış adil fiyatını geçtiği anların payı bu liglerde %8,2, diğer liglerde %0,23; iki zaman
parçasında da yüksek. Örnek küçük (20 maç, 5'inde görüldü), bu yüzden kural değil, ayrı izlenecek bir etiket.
"""

from __future__ import annotations

import datetime as dt
import math
import re
import unicodedata
from typing import Any, Iterable, Mapping

from quantfoot.data.fixture_scope import excluded
from quantfoot.markets import nesine_deger as nd
from quantfoot.markets.selection_policy import MAX_EDGE, value_threshold
from quantfoot.models.consensus_engine import SourceQuote, _provider, detect_steam_lag, liquidity_weighted_consensus

ESIK = 0.04          # uyarı eşiği (yukarıdaki gerekçe)
ESIK_TEK_BORSA = 0.06  # tek borsa kaynağında gürültüye karşı daha sıkı eşik
SUPHE_EV = 0.25      # üstünde "eşleşmeyi kontrol et" notu (yanlış eşleşme / askıya alınmamış eski oran olabilir)
PENCERE_H = 8.0      # başlamasına bundan az kalan maçlar
EN_YAKIN_DK = 5.0    # başlamasına bundan az kalan maç uyarılmaz (oynamaya vakit yok, oran kapanıyor)
TAZE_DK = 20.0       # keskin fiyat bundan eskiyse kullanılmaz
GENC_LIG = re.compile(r"\bu-?(19|21|23)\b|premier lig 2|gelişim ligi|gelisim ligi|rezerv|reserve|\bii\b", re.I)
SAAT_KAYMA_DK = 2.0  # fiyat saatinin turun saatinden bu kadar ileride olması saat farkı sayılır, fiyat atılmaz
TSI = dt.timezone(dt.timedelta(hours=3))
_TR = str.maketrans("çğıöşüâîûÇĞİÖŞÜ", "cgiosuaiucgiosu")

_DIRECT_BINARY = {
    "both teams to score": ("KG Var", "KG Yok"),
    "both teams to score in first half": ("İY KG Var", "İY KG Yok"),
    "both teams to score in second half": ("2Y KG Var", "2Y KG Yok"),
}
_DIRECT_3WAY = {
    "half-time result": ("İY 1", "İY X", "İY 2"),
    "second half result": ("2Y 1", "2Y X", "2Y 2"),
    "second-half result": ("2Y 1", "2Y X", "2Y 2"),
}
_DIRECT_OU_FULL = {
    "over/under 1.5": "1.5",
    "over/under 3.5": "3.5",
    "over/under 4.5": "4.5",
}
_DIRECT_OU_HT = {
    "first half over/under 0.5": "İY 0.5",
    "first half over/under 1.5": "İY 1.5",
    "first half over/under 2.5": "İY 2.5",
}
_DIRECT_WIN_BTTS = {
    "HOME_YES": "MS 1 + KG Var",
    "DRAW_YES": "MS X + KG Var",
    "AWAY_YES": "MS 2 + KG Var",
    "HOME_NO": "MS 1 + KG Yok",
    "DRAW_NO": "MS X + KG Yok",
    "AWAY_NO": "MS 2 + KG Yok",
}
_DIRECT_OU25_BTTS = {
    "YES_OVER": "2.5 Üst + KG Var",
    "YES_UNDER": "2.5 Alt + KG Var",
    "NO_OVER": "2.5 Üst + KG Yok",
    "NO_UNDER": "2.5 Alt + KG Yok",
}


def _slug(name: Any) -> str:
    text = unicodedata.normalize("NFKD", str(name or "").translate(_TR)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _utc(value: Any) -> dt.datetime | None:
    return nd._parse_time(value)


def anahtar(row: Mapping[str, Any]) -> str:
    """Aynı fırsatın kimliği: maç (Nesine kodu, yoksa adlar) + başlama günü + seçim. Oran değişse de aynı kalır."""
    ko = _utc(row.get("kickoff_utc"))
    day = ko.astimezone(TSI).date().isoformat() if ko else "?"
    mac = str(row.get("code")) if row.get("code") not in (None, "") else f"{_slug(row.get('home'))}-{_slug(row.get('away'))}"
    return f"{day}|{mac}|{nd_norm(row.get('selection'))}"


def mac_anahtari(key: str) -> str:
    """``anahtar`` değerinden maç kimliği (gün + maç); seçim kısmı atılır."""
    return "|".join(str(key).split("|", 2)[:2])


def genc_lig_mi(row: Mapping[str, Any]) -> bool:
    """Genç takım ya da rezerv ligi maçı mı (lig adı ya da takım adlarından)."""
    return any(GENC_LIG.search(str(row.get(k) or "")) for k in ("league", "home", "away"))


def nd_norm(sel: Any) -> str:
    return str(sel or "").replace(",", ".").strip()


def taze(refs: Iterable[Mapping[str, Any]], now: dt.datetime, taze_dk: float = TAZE_DK) -> list[Mapping[str, Any]]:
    """Yalnız ``taze_dk`` dakikadan yeni fiyatlar (``SAAT_KAYMA_DK``'dan fazla ileri tarihli olanlar da atılır)."""
    from quantfoot.data.sharp_sources import checked_reference

    out = []
    for raw in refs:
        r = checked_reference(raw, now, max_age_hours=taze_dk / 60)
        if r is None:
            continue
        f = _utc(r.get("fetched_utc"))
        if excluded(r) or f is None or not -dt.timedelta(minutes=SAAT_KAYMA_DK) <= now - f <= dt.timedelta(minutes=taze_dk):
            continue
        out.append(r)
    return out


def _by_prefix(contracts: Mapping[str, Any]) -> dict[str, float]:
    out: dict[str, float] = {}
    for k, v in contracts.items():
        try:
            p = float(v)
        except (TypeError, ValueError):
            continue
        if not 0.01 < p < 0.99:
            continue
        prefix = str(k).split("|", 1)[0].strip().upper()
        if prefix in out:
            return {}  # duplicated outcome is not an independently verified market
        out[prefix] = p
    return out


def direct_fair(ref: Mapping[str, Any]) -> dict[str, float]:
    """Keskin borsa kaydındaki doğrudan türev/yarı pazarlardan (KG, İY, 2Y, 3.5, MS+KG vb.) adil olasılıklar."""
    markets = ref.get("markets")
    if not isinstance(markets, Mapping):
        return {}
    out: dict[str, float] = {}
    for mname, contracts in markets.items():
        if not isinstance(contracts, Mapping) or not contracts:
            continue
        key = str(mname).strip().lower()
        by_type = _by_prefix(contracts)
        if not by_type:
            continue
        total = sum(by_type.values())
        if not 0.95 <= total <= 1.05:
            continue
        if key in _DIRECT_BINARY and {"YES", "NO"} == set(by_type):
            yes_lbl, no_lbl = _DIRECT_BINARY[key]
            out[yes_lbl] = by_type["YES"] / total
            out[no_lbl] = by_type["NO"] / total
        elif key in _DIRECT_3WAY and {"HOME", "DRAW", "AWAY"} == set(by_type):
            h_lbl, d_lbl, a_lbl = _DIRECT_3WAY[key]
            out[h_lbl] = by_type["HOME"] / total
            out[d_lbl] = by_type["DRAW"] / total
            out[a_lbl] = by_type["AWAY"] / total
        elif key in _DIRECT_OU_FULL and {"OVER", "UNDER"} == set(by_type):
            line = _DIRECT_OU_FULL[key]
            out[f"{line} Üst"] = by_type["OVER"] / total
            out[f"{line} Alt"] = by_type["UNDER"] / total
        elif key in _DIRECT_OU_HT and {"OVER", "UNDER"} == set(by_type):
            line = _DIRECT_OU_HT[key]
            out[f"{line} Üst"] = by_type["OVER"] / total
            out[f"{line} Alt"] = by_type["UNDER"] / total
        elif key == "winner and both teams to score" and set(_DIRECT_WIN_BTTS) == set(by_type):
            for tok, lbl in _DIRECT_WIN_BTTS.items():
                out[lbl] = by_type[tok] / total
        elif key == "both teams to score and over/under 2.5" and set(_DIRECT_OU25_BTTS) == set(by_type):
            for tok, lbl in _DIRECT_OU25_BTTS.items():
                out[lbl] = by_type[tok] / total
    return out


def _matched_refs(match: Mapping[str, Any], refs: Iterable[Mapping[str, Any]]) -> list[Mapping[str, Any]]:
    from quantfoot.data.fixture_identity import fixture_similarity as name_similarity

    ko = _utc(match.get("kickoff_utc"))
    if excluded(match):
        return []
    out = []
    for r in refs:
        if excluded(r) or _provider(str(r.get("source") or "")) is None:
            continue
        sh = name_similarity(str(match.get("home") or ""), str(r.get("home") or ""))
        sa = name_similarity(str(match.get("away") or ""), str(r.get("away") or ""))
        if min(sh, sa) < nd.MIN_NAME_SCORE:
            continue
        rko = _utc(r.get("kickoff_utc"))
        if not ko or not rko or abs((ko - rko).total_seconds()) / 3600 > nd.MAX_KICKOFF_GAP_H:
            continue
        out.append(r)
    return out


def _fair_for_selection(ref: Mapping[str, Any], sel: str, *, include_direct: bool = False) -> float | None:
    p = nd.sharp_fair(ref).get(sel)
    if p is not None:
        return float(p)
    if include_direct:
        dp = direct_fair(ref).get(sel)
        if dp is not None:
            return float(dp)
    return None


def _all_fair(match: Mapping[str, Any], sel: str, refs: Iterable[Mapping[str, Any]], *,
              include_direct: bool = False) -> list[tuple[float, str, Mapping[str, Any]]]:
    """Maçla eşleşen her taze referansın o seçim için adil olasılığı (kaynak adı ve ham kayıtla)."""
    out = []
    for r in _matched_refs(match, refs):
        p = _fair_for_selection(r, sel, include_direct=include_direct)
        if p is not None and math.isfinite(p) and 0 < p < 1:
            out.append((float(p), str(r.get("source") or "?"), r))
    return out


def _kaynak_kalitesi(sel: str, fairs: list[tuple[float, str, Mapping[str, Any]]],
                     now: dt.datetime, taze_dk: float) -> str:
    """``consensus_engine.liquidity_weighted_consensus`` ile kaynak kalitesi sınıflandırması."""
    quotes: list[SourceQuote] = []
    is_ms = sel in ("MS 1", "MS X", "MS 2")
    is_ou25 = nd_norm(sel) in ("2.5 Alt", "2.5 Üst")
    for _p, src, r in fairs:
        fetched = _utc(r.get("fetched_utc"))
        if fetched is None or fetched > now:
            continue
        age_h = (now - fetched).total_seconds() / 3600
        try:
            if is_ms and r.get("x12") and len(r["x12"]) == 3:
                odds, sp = r["x12"], r.get("x12_spread")
            elif is_ou25 and r.get("ou") and len(r["ou"]) == 2 and float(r["ou"][0]) == 2.5:
                odds, sp = r["ou"][1], r.get("ou_spread")
            else:
                continue
            quotes.append(SourceQuote(src, tuple(float(o) for o in odds), age_hours=age_h,
                                      spread=float(sp) if sp is not None else None))
        except (TypeError, ValueError):
            continue
    if quotes:
        try:
            return liquidity_weighted_consensus(
                quotes, max_age_hours=taze_dk / 60.0, max_exchange_spread=0.04,
            ).reason
        except ValueError:
            return "gecersiz_kaynak"
    # Direct markets use normalized quotes and don't expose comparable bid/ask
    # spread metadata here. Do not infer consensus or liquidity from that alone.
    return "tek_borsa_fiyati"


def _steam_bilgisi(match: Mapping[str, Any], sel: str, fairs, nesine_odds: float,
                   onceki_refs: Iterable[Mapping[str, Any]] | None, now: dt.datetime,
                   *, include_direct: bool = False) -> dict[str, Any]:
    if not onceki_refs:
        return {}
    previous = _all_fair(match, sel, onceki_refs, include_direct=include_direct)
    current_by_source = {}
    for p, src, ref in fairs:
        prov, observed = _provider(src), _utc(ref.get("fetched_utc"))
        if prov and observed and observed <= now:
            old = current_by_source.get(prov)
            if not old or observed > old[0]:
                current_by_source[prov] = (observed, p)
    historical = {}
    for p, src, ref in previous:
        prov, observed = _provider(src), _utc(ref.get("fetched_utc"))
        current = current_by_source.get(prov)
        if not current or not observed or not dt.timedelta(0) < current[0] - observed <= dt.timedelta(hours=6):
            continue
        if prov not in historical or observed > historical[prov][0]:
            historical[prov] = (observed, p)
    if not historical:
        return {}
    n = len(historical)
    before = sum(history[1] for history in historical.values()) / n
    after = sum(current_by_source[prov][1] for prov in historical) / n
    return detect_steam_lag(before, after, nesine_odds)


def _ek_aday_satirlari(near: list[Mapping[str, Any]], fresh: list[Mapping[str, Any]], *,
                       esik: float, dislanan: Iterable[str] | None) -> list[dict[str, Any]]:
    skip = {str(x) for x in dislanan or ()}
    rows: list[dict[str, Any]] = []
    for m in near:
        if skip and str(m.get("league") or "") in skip:
            continue
        extra_odds: dict[str, float] = {}
        for bucket in ("yari_odds", "ek_odds"):
            for sel, o in (m.get(bucket) or {}).items():
                try:
                    price = float(o)
                except (TypeError, ValueError):
                    continue
                if math.isfinite(price) and price > 1.0:
                    extra_odds[str(sel)] = price
        if not extra_odds:
            continue
        matched = _matched_refs(m, fresh)
        if not matched:
            continue
        for sel, o in extra_odds.items():
            fairs = [(float(dp), str(r.get("source") or "?"), r)
                     for r in matched if (dp := direct_fair(r).get(sel)) is not None]
            if not fairs:
                continue
            min_edge = value_threshold(sel, minimum=esik)
            ev, p, src = min(((o * fp - 1.0, fp, s) for fp, s, _r in fairs), key=lambda x: x[0])
            if min_edge <= ev < MAX_EDGE:
                rows.append({
                    "home": m.get("home"), "away": m.get("away"), "league": m.get("league"),
                    "kickoff_utc": m.get("kickoff_utc"), "selection": sel, "nesine_odds": o,
                    "fair_prob": round(p, 4), "fair_odds": round(1 / p, 3), "ev": round(ev, 4),
                    "sharp_source": src, "sharp_fetched_utc": fairs[0][2].get("fetched_utc"),
                    "sharp_age_h": 0.0,
                })
    return rows


def adaylar(bulten: list[Mapping[str, Any]], refs: list[Mapping[str, Any]], now: dt.datetime, *,
            esik: float = ESIK, pencere_h: float = PENCERE_H, taze_dk: float = TAZE_DK,
            dislanan: Iterable[str] | None = None, gun_kullanilan: Mapping[str, float] | None = None,
            mac_kullanilan: Mapping[str, float] | None = None, haric: Iterable[str] | None = None, coklu_kaynak_zorunlu: bool = False,
            onceki_refs: list[Mapping[str, Any]] | None = None, ek_pazarlar: bool = False) -> list[dict[str, Any]]:
    """Uyarı adayları: eşiği her taze borsaya göre geçen seçimler, EV'ye göre azalan, miktarlı.

    ``gun_kullanilan``: TSİ günü → o gün daha önce bildirilen uyarıların toplam payı (gün tavanı %10 için).
    ``mac_kullanilan``: ``mac_anahtari`` → o maça daha önce bildirilen uyarıların toplam payı (maç tavanı %2 için;
    yoksa gün içindeki her çalıştırma aynı maça yeniden %2 bağlayabilir).
    ``haric``: daha önce bildirilmiş anahtarlar (``anahtar``); miktar hesabından önce çıkarılır, yoksa payları
    ``gun_kullanilan`` içinde ve aday olarak iki kez sayılır ve yeni uyarıların miktarı gereksiz küçülür.
    ``coklu_kaynak_zorunlu``: True ise yalnız Pinnacle ya da 2+ uyumlu borsa (``coklu_borsa_konsensus``) geçer.
    ``onceki_refs``: önceki keskin fiyat anlık görüntüsü (varsa ``detect_steam_lag`` hesaplanır).
    ``ek_pazarlar``: True ise ``yari_odds`` ve ``ek_odds`` (İY, 2Y, KG, 3.5, 2Y KG, MS+KG) da taranır."""
    from quantfoot.strategy import bahis_miktari as bm

    lo, hi = now + dt.timedelta(minutes=EN_YAKIN_DK), now + dt.timedelta(hours=pencere_h)
    near = [b for b in bulten if (ko := _utc(b.get("kickoff_utc"))) is not None and lo < ko <= hi and not excluded(b)]
    fresh = taze(refs, now, taze_dk)
    if not near or not fresh:
        return []
    rows = nd.value_bets(near, fresh, min_ev=esik, now=now, max_age_h=taze_dk / 60.0, clock_skew_minutes=SAAT_KAYMA_DK, dislanan=dislanan)
    if ek_pazarlar:
        rows = list(rows) + _ek_aday_satirlari(near, fresh, esik=esik, dislanan=dislanan)
    by_key = {(b.get("home"), b.get("away"), b.get("kickoff_utc")): b for b in near}
    out = []
    seen_keys: set[str] = set()
    for r in rows:
        sel = str(r["selection"])
        odds = float(r["nesine_odds"])
        if not math.isfinite(odds) or odds <= 1.0:
            continue
        b = by_key.get((r.get("home"), r.get("away"), r.get("kickoff_utc"))) or {}
        fairs = _all_fair(r, sel, fresh, include_direct=ek_pazarlar)
        if not fairs:
            continue
        min_edge = value_threshold(sel, minimum=esik)
        p, _src, worst_ref = min(fairs, key=lambda x: x[0])
        ev = odds * p - 1.0
        if ev < min_edge or ev >= MAX_EDGE:
            continue  # bir borsa farkı doğrulamıyor ya da politika eşiği altında
        kalite = _kaynak_kalitesi(sel, fairs, now, taze_dk)
        if kalite not in {"keskin_taze", "coklu_borsa_konsensus"}:
            if (kalite != "tek_borsa_fiyati" or coklu_kaynak_zorunlu or " + " in sel
                    or ev + 1e-12 < max(min_edge, ESIK_TEK_BORSA)):
                continue
        row = {**r, "code": b.get("code")}
        if b.get("gozlem_utc") is not None:
            row["bulten_gozlem_utc"] = b["gozlem_utc"]
        key = anahtar(row)
        if (haric and key in haric) or key in seen_keys:
            continue
        seen_keys.add(key)
        item: dict[str, Any] = {
            **row,
            "fair_prob": round(p, 4),
            "fair_odds": round(1 / p, 3),
            "ev": round(ev, 4),
            "sharp_source": " + ".join(sorted({s for _p, s, _ref in fairs})),
            "sharp_n": len({_provider(s) for _, s, _ in fairs}),
            "sharp_fetched_utc": worst_ref.get("fetched_utc"),
            "sharp_evidence": [{"ko": ref.get("kickoff_utc"), "t": ref.get("fetched_utc")} for _, _, ref in fairs],
            "sharp_age_h": (now - _utc(worst_ref["fetched_utc"])).total_seconds() / 3600,
            "kaynak_kalite": kalite,
        }
        if genc_lig_mi({**b, **row}):
            item["izleme"] = "genc_lig"
        steam = _steam_bilgisi(r, sel, fairs, odds, onceki_refs, now, include_direct=ek_pazarlar)
        if steam:
            item["steam_delta"] = steam["steam_delta"]
            item["steam_lag_signal"] = steam["steam_lag_signal"]
        pm_ref = next((ref for _p, src, ref in fairs if _provider(src) == "polymarket"), None)
        if isinstance(pm_ref, Mapping):
            pm_meta = pm_ref.get("polymarket_meta") or {}
            if pm_meta.get("volume_usd"):
                item["polymarket_volume_usd"] = float(pm_meta["volume_usd"])
            side_map = {"MS 1": "HOME", "MS X": "DRAW", "MS 2": "AWAY"}
            side = side_map.get(str(sel).strip().upper())
            if side:
                d1h = ((pm_meta.get("steam") or {}).get(side) or {}).get("delta_1h")
                if isinstance(d1h, (int, float)) and not isinstance(d1h, bool) and -1.0 <= d1h <= 1.0:
                    item["polymarket_steam_1h"] = round(float(d1h), 4)
        out.append(item)
    out.sort(key=lambda r: -r["ev"])
    out = bm.miktar_ekle(out)
    # Maç tavanı o maça daha önce gönderilenlerle birlikte: kalan payı aşan yeni miktarlar küçültülür.
    mac_used = dict(mac_kullanilan or {})
    by_match: dict[str, list[dict]] = {}
    for r in out:
        by_match.setdefault(mac_anahtari(anahtar(r)), []).append(r)
    for mk, rs in by_match.items():
        room = max(0.0, bm.MAC_TAVAN - float(mac_used.get(mk, 0.0)))
        total = sum(float(r["miktar_pay"]) for r in rs)
        if total > room + 1e-12:
            for r in rs:
                r["miktar_pay"] = round(bm._asagi(float(r["miktar_pay"]) * room / total), 4)
    # Gün tavanı o gün daha önce gönderilenlerle birlikte: kalan bütçeyi aşan yeni miktarlar küçültülür.
    used = dict(gun_kullanilan or {})
    by_day: dict[str, list[dict]] = {}
    for r in out:
        by_day.setdefault(bm._gun(r.get("kickoff_utc")), []).append(r)
    for day, rs in by_day.items():
        room = max(0.0, bm.GUN_TAVAN - float(used.get(day, 0.0)))
        total = sum(float(r["miktar_pay"]) for r in rs)
        if total > room + 1e-12:
            for r in rs:
                r["miktar_pay"] = round(bm._asagi(float(r["miktar_pay"]) * room / total), 4)
    return out


def _oran(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


def mesaj(row: Mapping[str, Any], now: dt.datetime) -> str:
    """İş akışı günlüğüne yazılan düz uyarı metni."""
    ko = _utc(row.get("kickoff_utc"))
    ko_s = ko.astimezone(TSI).strftime("%d.%m %H:%M") if ko else "?"
    pay = float(row.get("miktar_pay") or 0.0)
    miktar = (f"kasanın %{100 * pay:.2f}'i (çeyrek Kelly; seçim ve maç başına %2, gün başına %10 tavan)".replace(".", ",")
              if pay > 0 else "Pas (çeyrek Kelly payı kasanın %0,25'inden az)")
    lines: list[str] = []
    lig = f" ({row['league']})" if row.get("league") else ""
    kod = f", Nesine kodu {row['code']}" if row.get("code") not in (None, "") else ""
    lines += [f"Nesine gecikme uyarısı: {row.get('home')} - {row.get('away')}{lig}",
              f"Başlama {ko_s} TSİ{kod}",
              f"- Pazar: {nd_norm(row.get('selection'))}",
              f"- Nesine oranı: {_oran(float(row['nesine_odds']))}",
              f"- Adil oran: {_oran(float(row['fair_odds']))} ({row.get('sharp_source')}, bu turda çekildi)",
              f"- Fark: %{100 * float(row['ev']):.1f}".replace(".", ","),
              f"- Önerilen miktar: {miktar}"]
    if row.get("steam_lag_signal"):
        delta_pct = f"+%{100 * float(row.get('steam_delta') or 0.0):.1f}".replace(".", ",")
        lines.append(f"- Piyasa hareketi (steam): {delta_pct} keskin olasılıkta artış (önceki gözleme göre)")
    if row.get("polymarket_volume_usd") or "polymarket_steam_1h" in row:
        pm_parts = []
        if row.get("polymarket_volume_usd"):
            pm_parts.append(f"hacim ${float(row['polymarket_volume_usd']):,.0f}")
        if "polymarket_steam_1h" in row:
            s1h = float(row["polymarket_steam_1h"])
            pm_parts.append(f"1s steam {'+' if s1h >= 0 else '-'}%{abs(100 * s1h):.1f}".replace(".", ","))
        lines.append(f"- Polymarket: {' · '.join(pm_parts)}")
    if row.get("kaynak_kalite") == "tek_borsa_fiyati":
        lines.append("- Kaynak notu: Tek borsa kaynağı (Pinnacle veya ikinci borsa onayı yok; dikkatli değerlendir).")
    if float(row["ev"]) >= SUPHE_EV:
        lines.append("- Fark çok büyük: yanlış eşleşme ya da Nesine'de askıya alınmamış eski oran olabilir; maçı ve "
                     "oranı kontrol et.")
    lines.append(f"Kontrol: {now.astimezone(TSI):%H:%M} TSİ. Oran bu arada değişmiş olabilir, oynamadan önce Nesine'de "
                 "bak. Nesine'de tek maç oynanamıyorsa (MBS) miktar geçerli değildir. Bahis tavsiyesi değildir.")
    return "\n".join(lines)
