#!/usr/bin/env python3
"""İleriye dönük tahmin defteri: maç öncesi kayıt, maç sonrası sonuç, haftalık özet.

    python scripts/ileri_kayit.py                       # üç adım: kaydet + sonuc + ozet
    python scripts/ileri_kayit.py --adim kaydet --bulten nesine.json
    python scripts/ileri_kayit.py --adim sikistir       # geçmiş kör pazar günleri ve Nesine arşivi
    python scripts/ileri_kayit.py --adim ozet           # yalnız raporları yeniden üret

GitHub Actions'taki ``ileri-kayit`` işi bunu saatte bir çalıştırır ve ``data/ileri_kayit/`` ile
``reports/ileri_kayit/`` değişikliklerini commit eder. Ayrıntı: ``src/quantfoot/evaluation/ileri_kayit.py``.

kaydet  ``references.json``'daki keskin fiyattan (Pinnacle varsa o, yoksa borsa) başlamasına ``--ufuk`` saatten az
        kalmış ve henüz kaydı olmayan her maç için Kapanış + Yarı Motoru olasılıklarını yazar. Kayıtlı ve başlamamış
        maçların fiyatı değiştiyse yeni fiyat satırı ekler (başlamadan önceki son satır = kapanış). Nesine bülteni
        okunabilirse değer listesini ve maç başına tercihi alınan oranla yazar; okunamazsa nedenini not eder.
        Eşleşen her maçın Nesine oranlarını (MS, 2,5, İY, İY/MS) motorun o anki olasılığı ve adil oranıyla
        ``nesine.jsonl``'a yazar (oran ya da taze fiyatla motor olasılığı değiştiğinde); İY ve İY/MS'te Yarı Motoru'nun değerli bulduğu seçimler
        ``yari_deger`` türüyle seçimlere girer ve ilk yarı skoruyla sonuçlanır.
        2.5 fiyatı olmayan maçta yalnız sonuç pazarları kaydedilir (SISTEM_HARITASI kuralı).
sonuc   başlamasının üstünden 90 dk geçmiş, sonucu olmayan maçları ESPN'de ad + başlama saatiyle eşler; doğrulanmış
        90 dakika skorunu (ve doğrulanabildiyse ilk yarıyı) ekler. 10 günde bulunamayan maç ölçüme girmez.
ozet    ``reports/ileri_kayit/GENEL.md``, ``haftalik/<yıl>-H<hafta>.md`` ve lig karnesi (``LIGLER.md`` +
        ``lig_karnesi.json``: kapanışı düzenli kaybettiren ligler değer listesinden ve uyarılardan çıkar;
        ``src/quantfoot/evaluation/lig_karnesi.py``).

Nesine okunabildiyse her çalışmada ``reports/ileri_kayit/son_oranlar.json`` baştan yazılır: başlamasına ``--son-ufuk``
saatten az kalmış her futbol maçının o anki açık MS, 2,5, İY ve İY/MS oranları ve bu pazarların açık/kapalı durumu.
Defter değil anlık görüntüdür (geçmişi git'te); okunamazsa önceki dosya kendi saatiyle kalır.

Hiçbir adım var olan satırı değiştirmez ya da silmez. Firecrawl ya da ücretli servis kullanılmaz.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import os
import subprocess
import sys
import traceback
from collections import Counter
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import gunun_maclari as G  # noqa: E402  (maç gruplama ve ad eşleme aynı kalsın)

from quantfoot.data.fixture_identity import fixture_key
from quantfoot.data.fixture_scope import excluded
from quantfoot.data.fixture_time import fixture_time
from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402

DEFAULT_ROOT = ROOT / "data" / "ileri_kayit"
DEFAULT_REPORTS = ROOT / "reports" / "ileri_kayit"
UFUK_H = 12.0              # başlamasına bundan az kalan maç kaydedilir
SONUC_BEKLE_DK = IK.RESULT_WAIT_MINUTES       # sorgu için alt sınır; sonuç için bitiş durumu ve skor kanıtı şart
SONUC_PENCERE_G = IK.RESULT_LOOKBACK_DAYS       # bundan eski maç için sonuç aranmaz
SON_UFUK_H = 24.0          # son_oranlar.json: başlamasına bundan az kalan maçlar
STEPS = ("kaydet", "sonuc", "ozet", "sikistir")
DEFAULT_STEPS = ("kaydet", "sonuc", "ozet")


def _version() -> str | None:
    sha = os.environ.get("GITHUB_SHA")
    try:
        r = subprocess.run(["git", "rev-parse", "--short=10", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                           timeout=10)
        if r.stdout.strip():
            return r.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return sha[:10] if sha else None


def _match_id(ref: dict) -> str:
    ko = IK.utc(ref["kickoff_utc"])
    return f"{ko:%Y%m%d%H%M}-{G._slug(str(ref['home']))}-{G._slug(str(ref['away']))}"


def _prices(head: dict, group: list[dict], now: dt.datetime) -> dict[str, Any]:
    ou_ref = G.goal_ref(group, now)
    return {"kaynak": str(head.get("source") or "?"), "fetched_utc": head.get("fetched_utc"),
            "x12": [round(float(x), 4) for x in head["x12"]], "ou25": G._ou25(ou_ref),
            "ou25_source": ou_ref.get("source"), "ou25_fetched_utc": ou_ref.get("fetched_utc")}


def _fetched(ref: dict) -> dt.datetime:
    try:
        return IK.utc(ref.get("fetched_utc"))
    except (TypeError, ValueError):
        return dt.datetime.min.replace(tzinfo=dt.timezone.utc)


BASE_PRICE_KEYS = ("x12", "fetched_utc", "kaynak", "x12_kickoff_utc", "ou25", "ou25_fetched_utc",
                   "ou25_source", "ou25_kickoff_utc")
# Yarı alanları yalnız fiyat bulunduğunda yazılır; eski satırların biçimi değişmez.
PRICE_KEYS = BASE_PRICE_KEYS + IK.HALF_PRICE_KEYS


def _latest_prices(group: list[dict], now: dt.datetime, kickoff: str, *, half: bool = False) -> dict[str, Any]:
    """Stamp each market with its actual provider fixture, not the merged group head.

    ``half`` adds the half-time markets (İY, İY/MS, first-half totals and BTTS) used for their closing CLV.
    """
    ko = fixture_time(kickoff)
    if ko is None:
        return {}

    def quote(field, prices, stamp, source, row):
        observed = fixture_time(row.get("fetched_utc"))
        if observed is None or not dt.timedelta(0) <= now - observed <= dt.timedelta(hours=IK.MAX_SHARP_AGE_H):
            return None
        return {field: prices, stamp: observed.isoformat(), source: row.get("source"),
                field + "_kickoff_utc": ko.isoformat()}

    observations = []
    from quantfoot.data.sharp_sources import checked_reference

    for raw in group:
        row = checked_reference(raw, now)
        if row is None or fixture_time(row.get("kickoff_utc")) != ko:
            continue
        x12 = ([round(float(o), 4) for o in row["x12"]] if G._sharp_x12(row) else None)
        bands = {"id": "fixture", "kickoff_utc": kickoff, "kayit_utc": now.isoformat()}
        if x12:
            bands.update(quote("x12", x12, "fetched_utc", "kaynak", row) or {})
        if (ou25 := G._ou25(row)):
            bands.update(quote("ou25", ou25, "ou25_fetched_utc", "ou25_source", row) or {})
        if half and not excluded(row) and G._trusted_source(row.get("source")):
            # İY, İY/MS, İY alt/üst ve İY KG kapanışı: yarı seçimlerinin CLV ölçümü bunlara dayanır.
            for field, odds in IK.half_market_odds(row.get("markets")).items():
                bands.update(quote(field, odds, field + "_fetched_utc", field + "_source", row) or {})
        observations.append(bands)
    merged = IK.closing_prices(observations, {"fixture": kickoff}).get("fixture", {})
    if not merged:
        return {}
    return {key: merged.get(key) for key in PRICE_KEYS if key in merged or key in BASE_PRICE_KEYS}


# Düşük eşikli ayrı liste (Ramazan, 17 Ara: "Eşiği düşür"). Değer listesine karışmaz ve değerli sayılmaz.
# Eşik scripts/esik_egrisi.py ile seçildi (11-18 Ara, 578 maç): MS, 2.5, İY, İY/MS'de EV ≥ -%8 günde ~3-4 öneri;
# kapanış keskin fiyatına göre beklenen getiri -%17 ± 2 (Nesine'nin ~%25 payı). -%5'te günde ~2, -%10'da ~7 öneri,
# kayıp her eşikte -%15..-%17. Değer eşiğini (MIN_EDGE) geçenler zaten değer listesinde, burada tekrar edilmez.
DUSUK_ESIK = -0.08
DUSUK_ESIK_PAZARLARI = ("MS 1", "MS X", "MS 2", "2.5 Üst", "2.5 Alt", "İY 1", "İY X", "İY 2")


def dusuk_esik_secimleri(probs: dict, offered: dict, esik: float = DUSUK_ESIK) -> list:
    """EV'si [esik, pazarın değer eşiği) aralığındaki seçimler, EV'ye göre azalan."""
    from quantfoot.markets.selection_policy import value_threshold
    from quantfoot.models.kapanis_motoru import MAX_EDGE, _pick

    out = []
    for market, odds in offered.items():
        if market not in probs or not (market in DUSUK_ESIK_PAZARLARI or market.startswith("İY/MS ")):
            continue
        try:
            o, p = float(odds), float(probs[market])
        except (TypeError, ValueError):
            continue
        if not (math.isfinite(o) and o > 1.0 and math.isfinite(p) and 0 < p < 1):
            continue
        ev = p * o - 1.0
        if esik <= ev < min(value_threshold(market), MAX_EDGE):
            out.append((market, p, o))
    return [_pick(*c) for c in sorted(out, key=lambda c: c[1] * c[2], reverse=True)]


def _probs(x12: list[float], ou25: list[float] | None, league: str | None,
           mac: tuple[str, str, str] | None = None) -> tuple[dict, dict, dict]:
    """(saklanacak Kapanış, tam Yarı, seçim için tam Kapanış) olasılıkları.

    ``mac`` (gün, ev, deplasman) verilirse ve maç ligin son üç haftasındaysa tek gol pazarları günlük rapordaki
    gibi kaydırılır (``gunun_maclari.st_sezon_sonu``)."""
    from quantfoot.models import yari_motoru as ym
    from quantfoot.models.kapanis_motoru import predict_from_odds

    full = G._result_only(predict_from_odds(x12, ou25), ou25)
    params = ym.load_params()
    grid = ym.score_grid(x12, ou25, params)
    joint_fh = ym.joint(grid, params.table(league))
    yari = G._result_only(ym.half_markets(joint_fh), ou25)
    if ou25 is not None:
        joint_ms = ym.joint(ym.score_grid(x12, ou25, params, full_time=True), params.table(league))
        extra_full, extra_half, _, _, _ = G.priced_goal_extensions(x12, ou25, league, params, joint_fh,
                                                                   joint_ms=joint_ms)
        for k, v in extra_half.items():
            yari.setdefault(k, v)
        full.update(extra_full)  # maç sonu tek ve kombine pazarlar Yarı'nın maç sonu skor çarpanlı tablosundan
        yari.update({k: extra_full[k] for k in IK.GOAL_RANGE_KEYS if k in extra_full})
    if mac is not None and ou25 is not None:
        r = G.sezon_sonu_kaydirmasi(league, *mac)
        if r is not None:
            from quantfoot.features import sezon_sonu as ss

            full, yari = ss.kaydir_pazarlar(full, r[1]), ss.kaydir_pazarlar(yari, r[1])
    return IK.slim(full, IK.KAPANIS_KEYS), yari, full


def _mac(head: dict, ko: dt.datetime) -> tuple[str, str, str]:
    """Sezon sonu kaydırması için (TSİ gün, ev, deplasman)."""
    return ko.astimezone(G.TSI).date().isoformat(), str(head["home"]), str(head["away"])


def _find_record(group: list[dict], candidates: list[dict]) -> dict | None:
    for rec in candidates:
        for r in group:
            if (abs(IK.utc(rec["kickoff_utc"]) - IK.utc(r["kickoff_utc"])) <= dt.timedelta(minutes=30)
                    and G.same_match(rec, r)):
                return rec
    return None


def _pair_bulten(rec: dict, bulten: list[dict], *, max_minutes: int = G.MAX_GAP_MINUTES) -> dict | None:
    """Kaydın Nesine maçı. Ad benzerliği yetmeyen kısaltmalarda (aynı saat, aynı fiyat) ``same_nesine_fixture`` bakar.

    ``rec["x12"]`` o anki keskin fiyat olmalı; yoksa ikinci yol yalnız bir tarafı kesin aynı olan maçı kabul eder."""
    from quantfoot.data.fixture_identity import fixture_similarity as name_similarity, same_nesine_fixture
    from quantfoot.data.verified_fixture_pairs import evidence_for
    from quantfoot.markets import nesine_deger as nd

    ko = IK.utc(rec["kickoff_utc"])
    candidates: dict[str, tuple[tuple[float, float], dict]] = {}
    kisaltma: dict[str, dict] = {}
    for b in bulten:
        if excluded(b) or b.get("code") is None:
            continue
        try:
            gap = abs((IK.utc(b.get("kickoff_utc")) - ko).total_seconds())
        except (TypeError, ValueError):
            continue
        if gap > max_minutes * 60:
            continue
        home = b.get("home") or ""
        away = b.get("away") or ""
        # Resmî fikstürle doğrulanmış tek sağlayıcı etiketi; Clydebank için genel bir takma ad değil.
        if (str(b["code"]) == "3373240" and home.casefold() == "clyde bank"
                and away.casefold() == "elgin city" and ko == IK.utc("2026-12-12T15:00:00Z")):
            home = "Clyde"
        score = (1.0 if evidence_for(rec, b) else
                 min(name_similarity(rec["home"], home), name_similarity(rec["away"], away)))
        key = str(b["code"])
        if score < nd.MIN_NAME_SCORE:
            if same_nesine_fixture(b, rec):
                kisaltma[key] = b
            continue
        rank = (score, -gap)
        if key not in candidates or rank > candidates[key][0]:
            candidates[key] = (rank, b)
    ranked = sorted(candidates.values(), key=lambda v: v[0], reverse=True)
    if not ranked and len(kisaltma) == 1:
        return next(iter(kisaltma.values()))
    if not ranked or (len(ranked) > 1 and ranked[0][0] == ranked[1][0]):
        return None
    return ranked[0][1]


def _nesine_groups(refs: list[dict], bulten: list[dict] | None, now: dt.datetime):
    """İki kaynak grubunu yalnız aynı tekil Nesine kodu ve yakın başlama saatiyle birleştir."""
    if not bulten:
        return [(group, None) for group in G.group_references(refs)]
    anchored: dict[str, tuple[list[dict], dict]] = {}
    unanchored = []
    def add(group: list[dict], b: dict) -> None:
        code = str(b["code"])
        if code not in anchored:
            anchored[code] = ([], b)
        anchored[code][0].extend(group)

    for group in G.group_references(refs):
        pairs = [(ref, _pair_bulten(ref, bulten, max_minutes=5)) for ref in group]
        codes = {str(b["code"]) for _, b in pairs if b is not None}
        if len(codes) == 1:
            add(group, next(b for _, b in pairs if b is not None))
        elif codes:
            # Ad temelli grup çelişiyorsa iki farklı Nesine maçının fiyatlarını ayır.
            for ref, b in pairs:
                if b is not None:
                    add([ref], b)
                else:
                    unanchored.append(([ref], None))
        else:
            unanchored.append((group, _pair_bulten(G.head_of(group, now), bulten)))
    return list(anchored.values()) + unanchored


def _pro_league(group, head, bulten, now):
    """Resolve only same-fixture evidence for the standard research ledger."""
    from quantfoot.data.engine_archive import primary_division
    from quantfoot.evaluation.pro_forward import nonleague_competition

    kickoff = fixture_time(head.get("kickoff_utc"))
    teams = fixture_key(head)
    if kickoff is None or teams is None:
        return None

    def exact(row):
        return fixture_time(row.get("kickoff_utc")) == kickoff and fixture_key(row) == teams

    # A matched bulletin at the same time may veto a regular-league assignment;
    # granting a code additionally requires the exact ordered identity.
    label = bulten.get("league") if bulten and fixture_time(bulten.get("kickoff_utc")) == kickoff else None
    if nonleague_competition(label):
        return None
    codes = set()
    for row in group:
        observed = fixture_time(row.get("fetched_utc"))
        if exact(row) and observed is not None and observed <= now:
            if nonleague_competition(row.get("league")):
                return None
            if code := G._fd_league(row.get("league")):
                codes.add(code)
    if label and exact(bulten) and (code := G._fd_league(primary_division(label))):
        codes.add(code)
    return next(iter(codes)) if len(codes) == 1 else None


def load_bulten(args, catalog: dict | None = None, every: list | None = None,
                *, now: dt.datetime | None = None) -> tuple[list[dict] | None, str]:
    """(bülten maçları ya da None, durum). Hata kaydı durur, iş durmaz.

    ``catalog`` verilirse bültendeki 3 ve 9 seçenekli açık pazar kimlikleri (İY ve İY/MS adayları) içine yazılır;
    ``every`` verilirse pazarları kapalı olanlar dahil bütün maçlar (durumlarıyla) eklenir."""
    from quantfoot.markets import nesine_deger as nd

    if args.nesine_yok:
        return None, "atlandı (--nesine-yok)"
    try:
        if args.bulten:
            payload = json.loads(Path(args.bulten).read_text(encoding="utf-8"))
        else:
            payload = nd.fetch_prebulten()
        if catalog is not None:
            catalog.update({k: v for k, v in nd.market_catalog(payload).items() if k.endswith(("/3", "/9"))})
        if every is not None:
            every.extend(nd.parse_prebulten(payload, include_closed=True))
        return nd.parse_prebulten(payload), "tamam"
    except Exception as exc:  # noqa: BLE001 - erişim engeli, değişen uç nokta: not düşülür
        if now is not None and not args.bulten:
            from quantfoot.evaluation import nesine_kayit as NK

            fallback = NK.bulten(Path(args.kok).parent / "nesine_kayit", now)
            if fallback:
                return fallback, f"taze yerel arşiv (canlı bülten okunamadı: {str(exc)[:120]})"
        return None, f"hata: {str(exc)[:200]}"


def global_secim_satirlari(rec: dict, group: list[dict], now: dt.datetime) -> list[dict[str, Any]]:
    """Global fiyat kuralına (``quantfoot.markets.global_fiyat``) uyan seçimler, maç başlamadan.

    Pinnacle fiyatı ve en yüksek büro oranı aynı The Odds API yanıtından (``en_iyi``) gelir; en taze yanıt alınır,
    en çok ``MAX_SHARP_AGE_H`` saat eski ve maçın başlama saati 5 dakikadan fazla oynamamış olmalı.
    Nesine seçimlerine karışmaz; yalnız ölçüm içindir (``data/ileri_kayit/*/global_secim.jsonl``).
    """
    from quantfoot.markets import global_fiyat as GF

    if excluded(rec):
        return []
    ko = IK.utc(rec["kickoff_utc"])
    if ko <= now:
        return []
    cands = []
    for r in group:
        best = r.get("en_iyi")
        if not isinstance(best, dict) or excluded(r):
            continue
        try:
            seen, rko = IK.utc(best["fetched_utc"]), IK.utc(r["kickoff_utc"])
        except (KeyError, TypeError, ValueError):
            continue
        if (abs(rko - ko) <= dt.timedelta(minutes=5) and seen < ko
                and dt.timedelta(0) <= now - seen <= dt.timedelta(hours=IK.MAX_SHARP_AGE_H)):
            cands.append((seen, best))
    if not cands:
        return []
    seen, best = max(cands, key=lambda x: x[0])
    return [{"id": rec["id"], "kickoff_utc": rec["kickoff_utc"], "kayit_utc": IK.iso(now), "home": rec.get("home"),
             "away": rec.get("away"), "lig": rec.get("lig"), "fetched_utc": IK.iso(seen), "kural": "p>=0.55, oran>=1.30, oran>adil",
             **row} for row in GF.secimler(best)]


def kaydet(ledger: IK.Ledger, refs_data: dict, now: dt.datetime, bulten: list[dict] | None,
           ufuk_h: float = UFUK_H, version: str | None = None, dislanan: set[str] | None = None,
           *, clock=None, bulten_gozlem: dt.datetime | None = None, stat_forecast=None,
           research: dict[str, list[tuple[str | None, dict]]] | None = None) -> dict[str, int]:
    from quantfoot.evaluation.ileri_piyasa import verified_at
    from quantfoot.models import gol_uzmani
    from quantfoot.evaluation.kor_pazar import forecasts as broad_forecasts
    from quantfoot.markets import nesine_deger as nd
    from quantfoot.models.kapanis_motoru import select_picks

    refs = []
    for r in refs_data.get("references") or []:
        try:
            if G._age_h(r, now) is not None and _fetched(r) <= now < IK.utc(r["kickoff_utc"]) and G._sharp_x12(r):
                refs.append(r)
        except (KeyError, ValueError, TypeError):
            continue
    existing = ledger.read("tahminler")
    by_id = IK.first_by_id(existing)
    owners, duplicates = ledger.nesine_identities()
    horizon = now + dt.timedelta(hours=ufuk_h)
    live = [t for t in existing if not excluded(t) and t["id"] not in duplicates
            and IK.utc(t["kickoff_utc"]) > now - dt.timedelta(hours=G.SAME_MATCH_GAP_H)]
    last_price: dict[str, dict] = {}
    for p in ledger.read("fiyatlar"):
        last_price[p["id"]] = p
    have_pick = {(p["id"], p["tur"], IK.norm_market(p["secim"])) for p in ledger.read("secimler")}
    last_nes: dict[str, dict] = {}
    for r in ledger.read("nesine"):
        last_nes[r["id"]] = r
    stamp = IK.iso(now)

    new_t, new_p, new_s, new_n, new_broad, new_g = [], [], [], [], [], []
    have_global = {(r["id"], r["secim"]) for r in ledger.read("global_secim")}
    ids = {t["id"] for t in existing}
    broad_ids = {r["id"] for r in ledger.read("kor_pazar")} if clock is not None else set()
    gol_uzmani_neden: Counter[str] = Counter()
    for group, b in _nesine_groups(refs, bulten, now):
        # Kayıt, raporla aynı fiyatı kullanır: taze satır önce (G.head_of). Önceden grubun ilk satırı (kaynak sırası)
        # alınıyordu; sabahki Pinnacle ya da football-data fiyatı taze borsa fiyatının yerine seçim üretiyordu.
        head = G.head_of(group, now)
        fresh = (G._age_h(head, now) is not None and G._age_h(head, now) <= G.TAZE_FIYAT_SA)
        ko = IK.utc(head["kickoff_utc"])
        code = str(b["code"]) if b is not None else None
        owner = by_id.get(owners.get(code))
        rec = _find_record(group, live)
        if (owner and abs(IK.utc(owner["kickoff_utc"]) - ko) <= dt.timedelta(minutes=5)
                and b is not None and _pair_bulten({**owner, "x12": head.get("x12")}, [b]) is not None):
            rec = owner
        prices = _prices(head, group, now)
        league = next((G._fd_league(r.get("league")) for r in group if G._fd_league(r.get("league"))), None)
        if not league and b and b.get("league") and b.get("kickoff_utc") and IK.utc(b["kickoff_utc"]) == ko:
            from quantfoot.data.engine_archive import primary_division
            league = G._fd_league(primary_division(b["league"]))
        if rec is None:
            if ko > horizon or not fresh:
                continue
            try:
                kap, yari, _ = _probs(prices["x12"], prices["ou25"], league, _mac(head, ko))
            except ValueError:
                continue
            mid = _match_id(head)
            while mid in ids:
                mid += "-2"
            ids.add(mid)
            rec = {"id": mid, "kayit_utc": stamp, "kickoff_utc": IK.iso(ko), "home": str(head["home"]),
                   "away": str(head["away"]), "lig": league, "lig_adi": (b or {}).get("league"),
                   "pro_lig": _pro_league(group, head, b, now), "kaynaklar": sorted({str(r.get("source")) for r in group}),
                   **prices, "kapanis": kap, "yari": IK.slim(yari, IK.YARI_KEYS), "surum": version,
                   "not": None if prices["ou25"] else "2.5 fiyatı yok: yalnız sonuç pazarları"}
            new_t.append(rec)
            live.append(rec)
            by_id[mid] = rec
        if IK.utc(rec["kickoff_utc"]) <= now:
            continue
        for row in global_secim_satirlari(rec, group, now):
            if (row["id"], row["secim"]) not in have_global:
                have_global.add((row["id"], row["secim"]))
                new_g.append(row)
        # A fixture already in the old report can enter the new ledger only while still upcoming,
        # with the current (not reconstructed) input prices and a real observation clock.
        if (clock is not None and fresh and rec["id"] not in broad_ids
                and ko <= horizon and abs(IK.utc(rec["kickoff_utc"]) - ko) <= dt.timedelta(minutes=5)):
            goal_seen = prices.get("ou25_fetched_utc")
            if prices["ou25"] is None or (goal_seen and dt.timedelta(0) <= now - IK.utc(goal_seen)
                                           <= dt.timedelta(hours=G.TAZE_FIYAT_SA)):
                try:
                    _, wide_half, wide_full = _probs(prices["x12"], prices["ou25"], league, _mac(head, ko))
                except ValueError:
                    wide_half, wide_full = {}, {}
                if wide_half or wide_full:
                    broad = broad_forecasts(prices["x12"], prices["ou25"], league, wide_full, wide_half)
                    if league and prices["ou25"] is not None:
                        try:
                            goals = gol_uzmani.forecast(league, rec["home"], rec["away"], now, ko, broad["Kapanış"],
                                                        gol_uzmani_neden)
                            if goals:
                                broad[gol_uzmani.NAME] = goals
                        except (ValueError, OSError, KeyError, TypeError, OverflowError) as exc:
                            print(f"Gol uzmanı atlandı ({exc})", file=sys.stderr)
                    if stat_forecast is not None and league:
                        context = stat_forecast(rec["home"], rec["away"], league, prices["x12"], prices["ou25"],
                                                tarih=IK.utc(rec["kickoff_utc"]).date())
                        if context:
                            broad["Korner/Kart"] = context
                    new_broad.append({
                        "id": rec["id"], "kickoff_utc": rec["kickoff_utc"], "kayit_utc": stamp, "surum": version,
                        "model_kickoff_utc": IK.iso(ko),
                        # Freeze the exact, possibly different, sources and input prices used by this row.
                        # The separate price archive may have picked a newer or different source.
                        **prices,
                        "markets": broad,
                    })
                    broad_ids.add(rec["id"])
        snapshots = _latest_prices(group, now, rec["kickoff_utc"], half=True)
        obs = {"id": rec["id"], "kickoff_utc": rec["kickoff_utc"], "kayit_utc": stamp, **snapshots}
        if (research is not None and fixture_time(rec["kickoff_utc"]) == ko
                and fixture_key(rec) is not None and fixture_key(rec) == fixture_key(head)):
            # A later verified league and a still-fresh quote are research inputs,
            # even when the original forecast and the quote ledger stay unchanged.
            verified_quotes = _latest_prices(
                [source for source in group if fixture_key(source) == fixture_key(rec)], now, rec["kickoff_utc"]
            )
            research.setdefault(rec["id"], []).append(
                (_pro_league(group, head, b, now), {**obs, **verified_quotes} if verified_quotes else {})
            )
        prev = last_price.get(rec["id"]) or {}
        if snapshots and any(prev.get(k) != snapshots.get(k) for k in PRICE_KEYS):
            new_p.append(obs)
            last_price[rec["id"]] = obs

        if b is None or _pair_bulten({**rec, "x12": head.get("x12")}, [b]) is None:
            continue
        if owner and owner["id"] != rec["id"]:
            continue  # aynı kodu ikinci tahmine bağlama (saat değişmiş olsa bile)
        owners[code] = rec["id"]
        base = {"id": rec["id"], "kickoff_utc": rec["kickoff_utc"], "kayit_utc": stamp, "nesine_kod": b.get("code"),
                "lig_adi": b.get("league")}
        board_state = b.get("durum") or {}
        pick_proof = {"bulten_kickoff_utc": b["kickoff_utc"], "model_kickoff_utc": IK.iso(ko)}
        if b.get("gozlem_utc") is not None:
            pick_proof["bulten_gozlem_utc"] = b["gozlem_utc"]
        elif bulten_gozlem is not None:
            pick_proof["bulten_gozlem_utc"] = bulten_gozlem.isoformat()
        goal_ref = G.goal_ref(group, now) if prices["ou25"] is not None else None
        if goal_ref is not None:
            pick_proof["gol_kickoff_utc"] = goal_ref.get("kickoff_utc")
        # Lig karnesinin dışladığı ligde de değer seçimi kaydedilir (``lig_disi``): ölçüm sürer, lig düzelirse döner.
        disi = {"lig_disi": True} if dislanan and str(b.get("league") or "") in dislanan else {}
        base["referans_utc"] = prices["fetched_utc"]
        base["gol_referans_utc"] = prices["ou25_fetched_utc"]
        for v in nd.value_bets([b], group, now=now, max_age_h=G.TAZE_FIYAT_SA):
            sel = IK.norm_market(v["selection"])
            if (rec["id"], "deger", sel) in have_pick:
                continue
            have_pick.add((rec["id"], "deger", sel))
            new_s.append({**base, **{k: v for k, v in pick_proof.items() if k != "gol_kickoff_utc"},
                          "model_kickoff_utc": v["sharp_kickoff_utc"], "gol_referans_utc": None,
                          "tur": "deger", "secim": sel, "oran": float(v["nesine_odds"]),
                          "adil_p": v["fair_prob"], "ev": v["ev"], "keskin": v["sharp_source"],
                          "referans_utc": v["sharp_fetched_utc"], **disi})
        offered = {G.NESINE_TO_MOTOR[k]: v for k, v in (b.get("odds") or {}).items() if k in G.NESINE_TO_MOTOR}
        yari_offered = {k: float(v) for k, v in (b.get("yari_odds") or {}).items()}
        if not offered and not yari_offered:
            continue
        try:
            _k, yari, full = _probs(prices["x12"], prices["ou25"], league, _mac(head, ko))
        except ValueError:
            continue
        ek_offered = {IK.norm_market(k): float(v) for k, v in (b.get("ek_odds") or {}).items()
                      if not k.startswith("Korner") and (k in full or k in yari)}
        oranlar = {**ek_offered, **{IK.norm_market(k): float(v) for k, v in (b.get("odds") or {}).items()},
                   **yari_offered}
        onceki_nes = last_nes.get(rec["id"]) or {}
        kiyas = {}
        if bulten_gozlem is not None:
            measured = clock() if clock is not None else now
            cutoff = min(ko, IK.utc(rec["kickoff_utc"]), IK.utc(b["kickoff_utc"]))
            if measured >= cutoff:
                continue
            kiyas = {"bulten_kickoff_utc": b["kickoff_utc"], "model_kickoff_utc": IK.iso(ko),
                     "bulten_gozlem_utc": IK.iso(bulten_gozlem), "model_fiyat_utc": prices["fetched_utc"],
                     "kiyas_utc": IK.iso(measured), "model_fiyat_kaynak": prices["kaynak"],
                     "model_ou25_kullanildi": prices["ou25"] is not None,
                     "model_ou25_utc": prices["ou25_fetched_utc"]}
        yeni_kanit = (kiyas and verified_at({**base, **kiyas, "kayit_utc": kiyas["kiyas_utc"]})
                      and (not verified_at(onceki_nes)
                           or IK.utc(kiyas["bulten_gozlem_utc"]) > IK.utc(onceki_nes["bulten_gozlem_utc"])
                           or not onceki_nes.get("model_kickoff_utc") or not onceki_nes.get("bulten_kickoff_utc")))
        row = nesine_row({**base, **kiyas, "pazar_durum": board_state}, oranlar, full, yari, b.get("yari_mtid"))
        # Nesine oranı aynı kalsa da keskin fiyat değişip motor olasılığı oynadıysa yeni satır: maç öncesi son satır en
        # taze fiyatla hesaplanmış olur (reports/research/zamanlama.md: MS log-loss anlamlı iyileşiyor).
        motor_degisti = fresh and bool(onceki_nes.get("motor_p")) and onceki_nes["motor_p"] != row["motor_p"]
        if (onceki_nes.get("oranlar") != oranlar or yeni_kanit or (fresh and onceki_nes.get("fiyat_eski"))
                or motor_degisti):
            new_n.append(row)
            last_nes[rec["id"]] = row
        if not fresh:
            continue
        picks = select_picks(full, offered)
        # "en_guvenli" kayıt türü artık en olası seçeneği (bilgi, oynanmaz) izler; geçmiş satırlarla süreklilik için
        # tür adı korunur. Öneri değildir: önerilen seçimler yalnız beklenen değer filtresinden geçen motor_deger'dir.
        chosen = ([("en_guvenli", picks["en_olasi"])] if picks["en_olasi"] else [])
        chosen += [("motor_deger", p) for p in picks["degerli"]]
        if yari_offered:
            chosen += [("yari_deger", p) for p in select_picks(yari, yari_offered)["degerli"]]
        chosen += [("dusuk_esik", p) for p in dusuk_esik_secimleri({**full, **yari}, {**offered, **yari_offered})]
        for tur, p in chosen:
            sel = IK.norm_market(p.market)
            if (rec["id"], tur, sel) in have_pick:
                continue
            have_pick.add((rec["id"], tur, sel))
            new_s.append({**base, **pick_proof, "tur": tur, "secim": sel, "oran": float(p.odds), "adil_p": p.probability,
                          "ev": p.edge, "keskin": prices["kaynak"], "pas": tur == "en_guvenli",
                          **({"dusuk_esik": DUSUK_ESIK} if tur == "dusuk_esik" else {})})
    if clock is not None:
        finished = clock()
        for batch in (new_t, new_p, new_s, new_n, new_broad, new_g):
            batch[:] = [row for row in batch
                        if finished < min(IK.utc(row["kickoff_utc"]),
                                          IK.utc(row.get("model_kickoff_utc", row["kickoff_utc"])))]
            for row in batch:
                row["kayit_utc"] = IK.iso(finished)
        expired = {r["id"] for r in new_t if any(
            finished - IK.utc(r[k]) > dt.timedelta(hours=G.TAZE_FIYAT_SA)
            for k in ("fetched_utc", "ou25_fetched_utc") if r.get(k))}
        for batch in (new_t, new_s, new_n, new_p, new_broad):
            batch[:] = [r for r in batch if r["id"] not in expired]
        new_g[:] = [r for r in new_g
                    if dt.timedelta(0) <= finished - IK.utc(r["fetched_utc"]) <= dt.timedelta(hours=IK.MAX_SHARP_AGE_H)]
        for batch in (new_t, new_s):
            batch[:] = [r for r in batch if all(
                dt.timedelta(0) <= finished - IK.utc(r[key]) <= dt.timedelta(hours=G.TAZE_FIYAT_SA)
                for key in ("fetched_utc", "ou25_fetched_utc", "referans_utc", "gol_referans_utc") if r.get(key))]
        new_broad[:] = [row for row in new_broad
                        if all(dt.timedelta(0) <= finished - IK.utc(row[key]) <= dt.timedelta(hours=2)
                               for key in ("fetched_utc", "ou25_fetched_utc") if row.get(key))]
    # Keep actual bulletin changes even when model inputs have expired.
    for row in new_n:
        observed = IK.utc(row["kayit_utc"])
        if any(not dt.timedelta(0) <= observed - IK.utc(row[k]) <= dt.timedelta(hours=G.TAZE_FIYAT_SA)
               for k in ("referans_utc", "gol_referans_utc") if row.get(k)):
            row.update(motor_p={}, adil_oran={}, ev={}, fiyat_eski=True)
    ledger.append("tahminler", new_t)
    ledger.append("fiyatlar", new_p)
    captured = (finished if clock is not None else now).isoformat()
    new_s = [{**row, "kayit_utc": captured} for row in new_s]
    new_s = [row for row in new_s if IK.pick_matches_fixture(row, row["kickoff_utc"])]
    ledger.append("secimler", new_s)
    ledger.append("nesine", new_n)
    ledger.append("global_secim", new_g)
    ledger.append("kor_pazar", new_broad, month_of=lambda r: IK.utc(r["kickoff_utc"]).astimezone(IK.TSI).date().isoformat())

    # Gölge modelin atladığı maçlar nedeniyle görünsün: eksik takım adı sessizce örneği daraltıyordu.
    golge = {"gol_uzmani_atlanan": dict(gol_uzmani_neden)} if gol_uzmani_neden else {}
    return {**golge, "global_secim": len(new_g), "yeni_tahmin": len(new_t), "fiyat": len(new_p), "secim": len(new_s), "nesine_oran": len(new_n), "kor_pazar": len(new_broad),
            "nesine_yari": sum(1 for r in new_n if any(k.startswith("İY") for k in r["oranlar"]))}


def nesine_row(base: dict, oranlar: dict[str, float], full: dict, yari: dict, mtid: dict | None) -> dict[str, Any]:
    """Nesine oranları + motorun aynı andaki olasılığı ve adil oranı (MS/2,5: Kapanış, İY ve İY/MS: Yarı Motoru).

    ``ev`` = Nesine oranı × motor olasılığı − 1; pozitif olan seçim motora göre değerli."""
    motor_p, adil, ev = {}, {}, {}
    for k, o in oranlar.items():
        p = (yari if k.startswith(("İY", "2Y ", "İki Yarıda ", "En Çok Gol")) else full).get(k)
        if p is None or not p > 0:
            continue
        motor_p[k] = float(p)
        adil[k] = round(1.0 / float(p), 2)
        ev[k] = round(o * float(p) - 1.0, 4)
    return {**base, "oranlar": oranlar, "motor_p": motor_p, "adil_oran": adil, "ev": ev,
            "pazar_kimlik": mtid or None}


def son_oranlar(rows: list[dict], now: dt.datetime, ufuk_h: float = SON_UFUK_H) -> str:
    """Başlamamış ve ``ufuk_h`` saat içinde başlayacak maçların güncel Nesine oranları (JSON, maç başına bir satır)."""
    keep = []
    for b in rows:
        if excluded(b):
            continue
        try:
            ko = IK.utc(b["kickoff_utc"])
        except (KeyError, TypeError, ValueError):
            continue
        if not now < ko <= now + dt.timedelta(hours=ufuk_h):
            continue
        oranlar = {**{IK.norm_market(k): float(v) for k, v in (b.get("odds") or {}).items()},
                   **{k: float(v) for k, v in (b.get("yari_odds") or {}).items()}}
        keep.append((ko, {"kod": b.get("code"), "ev": b.get("home"), "dep": b.get("away"), "lig": b.get("league"),
                          "kickoff_utc": IK.iso(ko), "oranlar": oranlar, "durum": b.get("durum") or {}}))
    keep.sort(key=lambda x: (x[0], str(x[1]["kod"])))
    lines = [json.dumps(m, ensure_ascii=False, sort_keys=True) for _, m in keep]
    head = json.dumps({"kayit_utc": IK.iso(now), "kaynak": "Nesine maç öncesi bülteni", "ufuk_saat": ufuk_h,
                       "mac_sayisi": len(lines),
                       "not": "Yalnız açık pazarların oranı yazılır; durum kapalı olan pazar o an oynanamaz."},
                      ensure_ascii=False, sort_keys=True)
    return head[:-1] + ', "maclar": [\n' + ",\n".join(lines) + "\n]}\n"


def _final_scores(rec: dict) -> tuple[list[int], list[int] | None, str] | None:
    """Doğrulanmış 90 dk skoru; ilk yarı yalnız güvenilir kanıtla."""
    from quantfoot.data.match_results import FINISHED
    from quantfoot.evaluation.espn_score_cache import safe_cached_espn_score
    from quantfoot.evaluation.settlement import _pair

    rec = safe_cached_espn_score(rec)
    if not isinstance(rec, dict) or rec.get("completed") is not True or rec.get("result_conflict"):
        return None
    status = rec.get("status")
    if status is not None and status not in FINISHED:
        return None
    ft = _pair(rec.get("ft90"))
    if ft is None or min(ft) < 0:
        return None
    ht = _pair(rec.get("ht"))
    if ht is not None and (min(ht) < 0 or ht[0] > ft[0] or ht[1] > ft[1]):
        ht = None
    return [int(ft[0]), int(ft[1])], ([int(ht[0]), int(ht[1])] if ht is not None else None), str(status or "")


def sonuc(ledger: IK.Ledger, now: dt.datetime, *, day_events: Callable | None = None,
          fetch_event: Callable | None = None, clock: Callable | None = None,
          nesine_kanit: dict[str, dict] | None = None, nesine_akis: Callable | None = None,
          fd_sonuclari: dict | None = None) -> dict[str, Any]:
    from quantfoot.data import espn_eslestir as SI
    from quantfoot.data import ev_toplama as ET

    use_secondary = day_events is None and fetch_event is None
    if nesine_kanit is None:
        nesine_kanit = ET.sonuc_kanitlari() if use_secondary else {}
    if nesine_akis is None and use_secondary:
        nesine_akis = ET.fetch_results
    clock = clock or ((lambda: dt.datetime.now(dt.timezone.utc)) if use_secondary else (lambda: now))
    if day_events is None:
        day_events = SI.espn_day_events
    if fetch_event is None:
        from quantfoot.evaluation.settlement import fetch_espn_result

        fetch_event = fetch_espn_result
    from quantfoot.data.verified_results import (fetch_day, football_data_sonuclari, football_data_sonucu, index_day,
                                                 match_by_name, secondary_targets)
    (results,) = ledger.read_canonical("sonuclar")
    done = {s["id"] for s in results}
    raw_results = ledger.read("sonuclar")
    used = {str(r["livescore_event"]) for r in raw_results if r.get("livescore_event")}
    used_espn = {str(r["espn_event"]) for r in raw_results if r.get("espn_event")}
    used_nesine = {str(r["nesine_event"]) for r in raw_results if r.get("nesine_event")}
    code_of = {mid: code for code, mid in ledger.nesine_identities()[0].items()} if nesine_kanit or nesine_akis else {}
    secondary = {}
    seen: set[str] = set()
    todo = []
    (predictions,) = ledger.read_canonical("tahminler")
    targets = secondary_targets(predictions) if use_secondary else {}
    for t in predictions:
        if t["id"] in done or t["id"] in seen:
            continue
        seen.add(t["id"])
        ko = IK.utc(t["kickoff_utc"])
        if now - dt.timedelta(days=SONUC_PENCERE_G) < ko <= now - dt.timedelta(minutes=SONUC_BEKLE_DK):
            todo.append(t)
    stats: dict[str, Any] = {"aranan": len(todo), "sonuc": 0, "espn_hata": [],
                             "sonuc_eslesmedi": 0, "sonuc_teyitsiz": 0, "sonuc_istek_hata": 0}
    if not todo:
        return stats
    days = sorted({(IK.utc(t["kickoff_utc"]).date() + dt.timedelta(days=k)).isoformat()
                   for t in todo for k in (-1, 0, 1)})
    pool: dict[str, dict] = {}
    for day in days:
        got = day_events(day)
        if got is None:
            stats["espn_hata"].append(day)
            continue
        for ev in got:
            pool.setdefault(ev["id"], ev)
    events_by_kickoff: dict[dt.datetime, list[dict]] = {}
    for event in pool.values():
        if (provider_ko := fixture_time(event.get("kickoff"))) is not None:
            events_by_kickoff.setdefault(provider_ko, []).append(event)
    from quantfoot.data.arsiv import espn_score_status
    from quantfoot.evaluation.settlement import ESPN_TEAM_COUNTS, _pair, stats_from

    rows = []
    fetched: dict[str, tuple[dict | None, dt.datetime]] = {}

    if fd_sonuclari is None:
        fd_sonuclari = football_data_sonuclari() if use_secondary else {}
    nesine_gunleri: dict[str, dict[str, dict]] = {}

    def nesine_gunu(day: str) -> dict[str, dict]:
        """Bir günün Nesine sonuç akışından kanıtlar; gün tur başına bir kez istenir."""
        if day not in nesine_gunleri:
            try:
                satirlar = ET.sonuc_satirlari(
                    ET.yanit_dogrula(nesine_akis(day), day, now.astimezone(IK.TSI).date()), day)
            except Exception:  # noqa: BLE001 - akış okunamazsa öbür kaynaklar sürer
                stats.setdefault("nesine_hata", []).append(day)
                satirlar = []
            stamp = IK.iso(clock())
            nesine_gunleri[day] = ET.kanitlar({"t": stamp, **r} for r in satirlar)
        return nesine_gunleri[day]

    def recover_nesine(fixture, kickoff) -> bool:
        """Kayıtlı ya da akıştan okunan Nesine sonucu; kimlik maçın kendi Nesine koduyla, isimle değil."""
        code = code_of.get(fixture["id"])
        proof = nesine_kanit.get(code) if code else None
        if code and proof is None and nesine_akis:
            proof = nesine_gunu(kickoff.astimezone(IK.TSI).date().isoformat()).get(code)
        if not proof or code in used_nesine:
            return False
        try:
            seen = IK.utc(proof["ilk_gorulme"])
        except (KeyError, TypeError, ValueError):
            return False
        if proof["gun"] != kickoff.astimezone(IK.TSI).date().isoformat() or seen <= kickoff or seen > clock():
            stats["nesine_teyitsiz"] = stats.get("nesine_teyitsiz", 0) + 1
            return False
        row = {"id": fixture["id"], "kickoff_utc": fixture["kickoff_utc"], "kayit_utc": IK.iso(seen),
               "ft": list(proof["ft"]), "ht": list(proof["ht"]) if proof.get("ht") else None,
               "durum": proof["durum"], "kaynak": "Nesine", "nesine_event": code,
               "kaynak_takimlar": {"home": proof.get("home"), "away": proof.get("away")}, "kaynak_lig": proof.get("lig")}
        if row["ht"] is not None:
            try:
                ht_seen = IK.utc(proof["ht_gorulme"])
            except (KeyError, TypeError, ValueError):
                ht_seen = None
            if ht_seen is None or ht_seen > clock():
                row["ht"] = None
            else:
                row["ht_verified_utc"] = IK.iso(ht_seen)
        used_nesine.add(code)
        rows.append(row)
        stats["nesine_sonuc"] = stats.get("nesine_sonuc", 0) + 1
        return True

    def recover_secondary(fixture, kickoff):
        mid = fixture["id"]
        if recover_nesine(fixture, kickoff):
            return
        # Depodaki football-data dosyaları: maçtan günler sonra gelir ama her büyük ligi kapsar.
        if fd_sonuclari and (proof := football_data_sonucu(fixture, kickoff, fd_sonuclari)):
            received = clock()
            if received > kickoff:
                rows.append({"id": mid, "kickoff_utc": fixture["kickoff_utc"], "kayit_utc": IK.iso(received), **proof})
                stats["football_data_sonuc"] = stats.get("football_data_sonuc", 0) + 1
                return
        if mid not in targets:
            return
        date = kickoff.astimezone(IK.TSI).date()
        if date not in secondary:
            payload = fetch_day(date)
            if not isinstance(payload, dict):
                stats.setdefault("ikincil_hata", []).append(date.isoformat())
                payload = {}
            secondary[date] = index_day(payload, date)
        proof = secondary[date].get(targets[mid]) or match_by_name(fixture, kickoff, secondary[date])
        if proof and proof["livescore_event"] not in used:
            received = clock()
            if received < now or received <= kickoff:
                return
            used.add(proof["livescore_event"])
            rows.append({"id": mid, "kickoff_utc": fixture["kickoff_utc"],
                         "kayit_utc": IK.iso(received), **proof})
            stats["ikincil_sonuc"] = stats.get("ikincil_sonuc", 0) + 1

    for t in todo:
        kickoff = IK.utc(t["kickoff_utc"])
        ev = SI.match_event(t, events_by_kickoff.get(kickoff, []))
        if ev is None:
            stats["sonuc_eslesmedi"] += 1
            recover_secondary(t, kickoff)
            continue
        eid = ev["id"]
        if str(eid) in used_espn:
            stats["sonuc_teyitsiz"] += 1
            continue
        if eid not in fetched:
            try:
                response = fetch_event(eid)
            except Exception:  # noqa: BLE001 - tek maçın hatası diğerlerini durdurmaz
                response = None
            fetched[eid] = response, clock()
        observed, seen_at = fetched[eid]
        if not isinstance(observed, dict) or str(observed.get("status") or "").startswith("hata:"):
            stats["sonuc_istek_hata"] += 1
            recover_secondary(t, kickoff)
            continue
        if (seen_at < now or seen_at <= kickoff
                or ("kickoff_iso" in observed and fixture_time(observed["kickoff_iso"]) != kickoff)
                or ("espn_event_id" in observed and str(observed["espn_event_id"]) != str(eid))):
            stats["sonuc_teyitsiz"] += 1
            continue
        got = _final_scores(observed)
        if got is None:
            stats["sonuc_teyitsiz"] += 1
            continue
        ft, ht, status = got

        details = {}
        if observed.get("ht_evidence"):
            details["ht_evidence"] = observed["ht_evidence"]
        if espn_score_status(status) == "FT":
            counts = {k: v for k, v in stats_from(observed).items() if v is not None and max(v) <= 40}
            if counts:
                details["stats"] = {**counts, "status": status, "stats_regulation": True}
            team_counts = {k: list(pair) for k in ESPN_TEAM_COUNTS.values()
                           if (pair := _pair(observed.get(k))) is not None
                           and max(pair) <= (2000 if k.endswith("passes") else 100)}
            for part, total in (("shots_on_target", "shots"), ("accurate_passes", "total_passes")):
                if part in team_counts and total in team_counts and any(
                        a > b for a, b in zip(team_counts[part], team_counts[total])):
                    team_counts.pop(part)
            if team_counts:
                details["takim_istatistikleri"] = {"90dk": team_counts, "kaynak": "ESPN"}
            performance = observed.get("prior_performance")
            if isinstance(performance, dict) and performance and observed.get("prior_performance_event_id") == str(eid):
                try:
                    observed_at = IK.utc(observed["prior_performance_seen_utc"])
                    if kickoff < observed_at <= seen_at:
                        details["gecmis_performans"] = {**performance, "kaynak": "ESPN",
                                                           "espn_event": str(eid), "gozlem_utc": IK.iso(observed_at)}
                except (KeyError, TypeError, ValueError):
                    pass
        used_espn.add(str(eid))
        rows.append({"id": t["id"], "kickoff_utc": t["kickoff_utc"], "kayit_utc": seen_at.isoformat(), "ft": ft, "ht": ht,
                     "durum": status, "espn_event": ev["id"], "espn_kickoff_utc": IK.iso(kickoff), "espn_ev": ev["home_names"][0],
                     "espn_dep": ev["away_names"][0], **details})
    stats["sonuc"] = ledger.append("sonuclar", rows)
    return stats


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--adim", nargs="*", choices=STEPS, default=list(DEFAULT_STEPS), help="çalışacak adımlar")
    ap.add_argument("--referans", default=str(G.REFS))
    ap.add_argument("--bulten", type=Path, help="kayıtlı Nesine bülten JSON'u (verilmezse indirilir)")
    ap.add_argument("--nesine-yok", action="store_true", help="Nesine'yi hiç deneme")
    ap.add_argument("--kok", type=Path, default=DEFAULT_ROOT, help="defter klasörü")
    ap.add_argument("--rapor", type=Path, default=DEFAULT_REPORTS, help="özet klasörü")
    ap.add_argument("--ufuk", type=float, default=UFUK_H, help="başlamasına bu kadar saat kalan maç kaydedilir")
    ap.add_argument("--son-ufuk", type=float, default=SON_UFUK_H,
                    help="son_oranlar.json'a başlamasına bu kadar saat kalan maçlar girer")
    ap.add_argument("--simdi", help="ISO saat (test için; varsayılan şimdi)")
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    problem = IK.fixed_clock_problem(args.simdi, [args.kok, args.rapor], [DEFAULT_ROOT, DEFAULT_REPORTS])
    if problem:
        print(f"::error::{problem}")
        return 2
    now = IK.utc(args.simdi) if args.simdi else dt.datetime.now(dt.timezone.utc)
    ledger = IK.Ledger(args.kok)
    run: dict[str, Any] = {"kayit_utc": IK.iso(now), "adim": args.adim}
    failed = False
    xg_jobs = []
    if "kaydet" in args.adim:
        try:
            refs = json.loads(Path(args.referans).read_text(encoding="utf-8"))
            run["referans_uretim"] = refs.get("generated_utc")
            catalog: dict[str, int] = {}
            every: list[dict] = []
            bulten, run["nesine"] = load_bulten(args, catalog, every, now=now)
            bulten_gozlem = (dt.datetime.now(dt.timezone.utc)
                             if run["nesine"] == "tamam" and not args.bulten and not args.simdi else None)
            if bulten_gozlem is not None:
                now = bulten_gozlem
            if run["nesine"] == "tamam":
                args.rapor.mkdir(parents=True, exist_ok=True)
                (args.rapor / "son_oranlar.json").write_text(son_oranlar(every, now, args.son_ufuk), encoding="utf-8")
            if catalog:
                run["nesine_pazar"] = catalog
            if bulten:
                run["nesine_yari_mac"] = sum(1 for b in bulten if b.get("yari_odds"))
            from quantfoot.evaluation.lig_karnesi import dislanan_ligler

            stat_forecast = None
            if not args.simdi:
                from quantfoot.evaluation.kor_pazar import corner_card_forecaster

                try:
                    stat_forecast = corner_card_forecaster(ROOT / "data/matches.csv", now.date())
                except (OSError, ValueError, ImportError) as exc:
                    run["korner_kart_durum"] = f"{type(exc).__name__}: {exc}"
                    print(f"::warning::Korner/kart kör kaydı bu turda atlandı: {exc}")
            research = {}
            run.update(kaydet(ledger, refs, now, bulten, args.ufuk, _version(), stat_forecast=stat_forecast,
                              research=research if not args.simdi else None,
                              dislanan=dislanan_ligler(args.rapor / "lig_karnesi.json"), bulten_gozlem=bulten_gozlem,
                              clock=None if args.simdi else lambda: dt.datetime.now(dt.timezone.utc)))
            if not args.simdi:
                from quantfoot.evaluation.pro_forward import record

                pro_diagnostics = {}
                run["pro"] = record(ledger, ROOT / "data/global_odds/latest", now,
                                    lambda: dt.datetime.now(dt.timezone.utc), _version(),
                                    diagnostics=pro_diagnostics, research=research, xg_jobs=xg_jobs)
                run["pro_kapsam"] = pro_diagnostics
                from quantfoot.evaluation.pro_expanded import record as record_expanded

                try:
                    run["pro_golge"] = record_expanded(ledger, ROOT / "data/global_odds/latest", refs, now,
                                                       lambda: dt.datetime.now(dt.timezone.utc), _version(),
                                                       horizon_hours=args.ufuk)
                except Exception as exc:  # noqa: BLE001 - araştırma akışı mevcut motorları durdurmaz
                    run["pro_golge_hata"] = f"{type(exc).__name__}: {exc}"[:300]
                    print(f"::warning::Pro ek lig arşivi bu turda atlandı: {exc}")

        except Exception as exc:  # noqa: BLE001
            failed = True
            run["kaydet_hata"] = f"{type(exc).__name__}: {exc}"[:300]
            traceback.print_exc()
    if "sonuc" in args.adim:
        try:
            run.update(sonuc(ledger, now))
        except Exception as exc:  # noqa: BLE001
            failed = True
            run["sonuc_hata"] = f"{type(exc).__name__}: {exc}"[:300]
            traceback.print_exc()
    if xg_jobs and not failed:
        try:
            from quantfoot.evaluation import pro_xg_shadow

            run["pro_xg"] = pro_xg_shadow.record(
                ledger, xg_jobs, lambda: dt.datetime.now(dt.timezone.utc), _version()
            )
        except Exception as exc:  # noqa: BLE001 - optional research cannot block settlement
            run["pro_xg_hata"] = f"{type(exc).__name__}: {exc}"[:300]
    if "kaydet" in args.adim or "sonuc" in args.adim:
        ledger.append("calisma", [run], month_of=lambda r: IK.month_key(r["kayit_utc"]))
    if "ozet" in args.adim:
        from quantfoot.evaluation import haftalik_karne as HK
        from quantfoot.evaluation import lig_karnesi as LK

        written = IK.write_reports(ledger, args.rapor) + LK.yaz(ledger, args.rapor)
        # Biten haftanın karnesi: sonuçların bir kısmı günler sonra gelir, hafta boyunca tazelenir.
        if HK.yaz(ledger, args.rapor / "HAFTALIK.md", now):
            written.append(args.rapor / "HAFTALIK.md")
        try:
            from quantfoot.evaluation import pro_xg_shadow

            path = args.rapor / "PRO_XG.md"
            path.write_text(pro_xg_shadow.report(ledger), encoding="utf-8")
            written.append(path)
        except Exception as exc:  # noqa: BLE001 - optional research cannot block reports
            print(f"::warning::Pro xG report skipped: {exc}")
        run["rapor"] = [str(p.relative_to(args.rapor)) if p.is_relative_to(args.rapor) else str(p) for p in written]
    if "sikistir" in args.adim:
        today_tsi = now.astimezone(IK.TSI).date().isoformat()
        changed = ledger.compress_old_days("kor_pazar", today_tsi)
        changed.extend(ledger.compress_nesine(today_tsi[:7]))
        run["sikistirilan"] = [str(p.relative_to(args.kok)) if p.is_relative_to(args.kok) else str(p) for p in changed]
    print(json.dumps(run, ensure_ascii=False, indent=1))
    if str(run.get("nesine", "")).startswith("hata"):
        print(f"::warning::Nesine bülteni okunamadı, bu çalışmada seçim kaydı yok: {run['nesine']}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
