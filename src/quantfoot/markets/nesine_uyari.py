"""Anlık Nesine gecikme uyarısı: Nesine oranı, taze borsa fiyatının adil oranını belirgin geçince bildirim.

Nesine oranlarını keskin piyasadan geç günceller. ``nesine-uyari`` iş akışı 10 dakikada bir, başlamasına 8 saatten az
kalmış maçlar için Nesine bültenini ve Smarkets + Matchbook borsa fiyatlarını aynı anda okur; Nesine oranı × adil
olasılık − 1 eşiği geçen seçimi bildirir (``scripts/nesine_uyari.py``).

Eşik %4 (``ESIK``). Gerekçe (``reports/research/nesine_deger.md``, football-data 2023+ dokunulmamış test): yumuşak
oranın Pinnacle adil oranını %2 geçtiği seçimlerde kapanışa göre kazanç (CLV) Bet365'te +%0,6 (±2,3, sıfırdan
ayrılmıyor), piyasanın en yüksek oranında +%2,4; %4'te Bet365 +%2,5, en yüksek oranda +%3,6 (±0,7). Bildirim telefona
gittiği için seyrek ve daha sağlam olanı seçildi: %4 eşiği seçim sayısını yarıdan fazla azaltıp CLV'yi yükseltiyor.
Günlük değer listesi %2 eşiğinde kalır.

Taze fiyat şartı: keskin fiyat aynı turda çekilir ve ``TAZE_DK``'dan eskiyse kullanılmaz; borsa defterinin alış-satış
aralığı %4'ten genişse (``fetch_global_odds.MAX_SPREAD``) fiyat zaten alınmaz. Maç iki borsada da varsa fark her
ikisine göre hesaplanır ve küçüğü alınır: biri eskimiş ya da ince defterse yanlış uyarı çıkmasın.
Aynı maç ve seçim için bir kez bildirilir. Lig karnesinin dışladığı ligler uyarılmaz. Bahis tavsiyesi değildir.
"""

from __future__ import annotations

import datetime as dt
import re
import unicodedata
from typing import Any, Iterable, Mapping

from quantfoot.markets import nesine_deger as nd

ESIK = 0.04          # bildirim eşiği (yukarıdaki gerekçe)
SUPHE_EV = 0.25      # üstünde "eşleşmeyi kontrol et" notu (yanlış eşleşme / askıya alınmamış eski oran olabilir)
PENCERE_H = 8.0      # başlamasına bundan az kalan maçlar
EN_YAKIN_DK = 5.0    # başlamasına bundan az kalan maç uyarılmaz (oynamaya vakit yok, oran kapanıyor)
TAZE_DK = 20.0       # keskin fiyat bundan eskiyse kullanılmaz
SAAT_KAYMA_DK = 2.0  # fiyat saatinin turun saatinden bu kadar ileride olması saat farkı sayılır, fiyat atılmaz
TSI = dt.timezone(dt.timedelta(hours=3))
_TR = str.maketrans("çğıöşüâîûÇĞİÖŞÜ", "cgiosuaiucgiosu")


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


def nd_norm(sel: Any) -> str:
    return str(sel or "").replace(",", ".").strip()


def taze(refs: Iterable[Mapping[str, Any]], now: dt.datetime, taze_dk: float = TAZE_DK) -> list[Mapping[str, Any]]:
    """Yalnız ``taze_dk`` dakikadan yeni fiyatlar (``SAAT_KAYMA_DK``'dan fazla ileri tarihli olanlar da atılır)."""
    out = []
    for r in refs:
        f = _utc(r.get("fetched_utc"))
        if f is None or not -dt.timedelta(minutes=SAAT_KAYMA_DK) <= now - f <= dt.timedelta(minutes=taze_dk):
            continue
        out.append(r)
    return out


def _all_fair(match: Mapping[str, Any], sel: str, refs: Iterable[Mapping[str, Any]]) -> list[tuple[float, str]]:
    """Maçla eşleşen her taze referansın o seçim için adil olasılığı (kaynak adıyla)."""
    from quantfoot.data.fixture_identity import fixture_similarity as name_similarity

    ko = _utc(match.get("kickoff_utc"))
    out = []
    for r in refs:
        sh = name_similarity(str(match.get("home") or ""), str(r.get("home") or ""))
        sa = name_similarity(str(match.get("away") or ""), str(r.get("away") or ""))
        if min(sh, sa) < nd.MIN_NAME_SCORE:
            continue
        rko = _utc(r.get("kickoff_utc"))
        if not ko or not rko or abs((ko - rko).total_seconds()) / 3600 > nd.MAX_KICKOFF_GAP_H:
            continue
        p = nd.sharp_fair(r).get(sel)
        if p:
            out.append((float(p), str(r.get("source") or "?")))
    return out


def adaylar(bulten: list[Mapping[str, Any]], refs: list[Mapping[str, Any]], now: dt.datetime, *,
            esik: float = ESIK, pencere_h: float = PENCERE_H, taze_dk: float = TAZE_DK,
            dislanan: Iterable[str] | None = None, gun_kullanilan: Mapping[str, float] | None = None,
            haric: Iterable[str] | None = None) -> list[dict[str, Any]]:
    """Uyarı adayları: eşiği her taze borsaya göre geçen seçimler, EV'ye göre azalan, miktarlı.

    ``gun_kullanilan``: TSİ günü → o gün daha önce bildirilen uyarıların toplam payı (gün tavanı %10 için).
    ``haric``: daha önce bildirilmiş anahtarlar (``anahtar``); miktar hesabından önce çıkarılır, yoksa payları
    ``gun_kullanilan`` içinde ve aday olarak iki kez sayılır ve yeni uyarıların miktarı gereksiz küçülür."""
    from quantfoot.strategy import bahis_miktari as bm

    lo, hi = now + dt.timedelta(minutes=EN_YAKIN_DK), now + dt.timedelta(hours=pencere_h)
    near = [b for b in bulten if (ko := _utc(b.get("kickoff_utc"))) is not None and lo < ko <= hi]
    fresh = taze(refs, now, taze_dk)
    if not near or not fresh:
        return []
    rows = nd.value_bets(near, fresh, min_ev=esik, now=now, max_age_h=taze_dk / 60.0, clock_skew_minutes=SAAT_KAYMA_DK, dislanan=dislanan)
    by_key = {(b.get("home"), b.get("away"), b.get("kickoff_utc")): b for b in near}
    out = []
    for r in rows:
        b = by_key.get((r.get("home"), r.get("away"), r.get("kickoff_utc"))) or {}
        fairs = _all_fair(r, r["selection"], fresh)
        if not fairs:
            continue
        odds = float(r["nesine_odds"])
        ev, p, _src = min(((odds * p - 1.0, p, s) for p, s in fairs), key=lambda x: x[0])
        if ev < esik:
            continue  # bir borsa farkı doğrulamıyor
        row = {**r, "code": b.get("code")}
        if haric and anahtar(row) in haric:
            continue
        out.append({**row, "fair_prob": round(p, 4), "fair_odds": round(1 / p, 3),
                    "ev": round(ev, 4), "sharp_source": " + ".join(sorted({s for _p, s in fairs})),
                    "sharp_n": len(fairs)})
    out.sort(key=lambda r: -r["ev"])
    out = bm.miktar_ekle(out)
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


def mesaj(row: Mapping[str, Any], now: dt.datetime, bahset: str | None = None, *, markdown: bool = True) -> str:
    """Bildirim metni (GitHub yorumu için Markdown; Telegram için düz)."""
    ko = _utc(row.get("kickoff_utc"))
    ko_s = ko.astimezone(TSI).strftime("%d.%m %H:%M") if ko else "?"
    pay = float(row.get("miktar_pay") or 0.0)
    miktar = (f"kasanın %{100 * pay:.2f}'i (çeyrek Kelly; seçim ve maç başına %2, gün başına %10 tavan)".replace(".", ",")
              if pay > 0 else "Pas (çeyrek Kelly payı kasanın %0,25'inden az)")
    b = "**" if markdown else ""
    lines = []
    if bahset and markdown:
        lines.append(f"@{bahset}")
    lig = f" ({row['league']})" if row.get("league") else ""
    kod = f", Nesine kodu {row['code']}" if row.get("code") not in (None, "") else ""
    lines += [f"{b}Nesine gecikme uyarısı: {row.get('home')} - {row.get('away')}{b}{lig}",
              f"Başlama {ko_s} TSİ{kod}",
              f"- Pazar: {nd_norm(row.get('selection'))}",
              f"- Nesine oranı: {_oran(float(row['nesine_odds']))}",
              f"- Adil oran: {_oran(float(row['fair_odds']))} ({row.get('sharp_source')}, bu turda çekildi)",
              f"- Fark: %{100 * float(row['ev']):.1f}".replace(".", ","),
              f"- Önerilen miktar: {miktar}"]
    if float(row["ev"]) >= SUPHE_EV:
        lines.append("- Fark çok büyük: yanlış eşleşme ya da Nesine'de askıya alınmamış eski oran olabilir; maçı ve "
                     "oranı kontrol et.")
    lines.append(f"Kontrol: {now.astimezone(TSI):%H:%M} TSİ. Oran bu arada değişmiş olabilir, oynamadan önce Nesine'de "
                 "bak. Nesine'de tek maç oynanamıyorsa (MBS) miktar geçerli değildir. Bahis tavsiyesi değildir.")
    if markdown:
        lines.append(f"<!-- uyari:{anahtar(row)} -->")
    return "\n".join(lines)


ISARET = re.compile(r"<!-- uyari:([^>]+?) -->")


def gonderilmis(yorumlar: Iterable[str]) -> set[str]:
    """GitHub yorumlarındaki gizli işaretlerden daha önce bildirilmiş anahtarlar."""
    out: set[str] = set()
    for body in yorumlar:
        out.update(m.strip() for m in ISARET.findall(str(body or "")))
    return out
