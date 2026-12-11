#!/usr/bin/env python3
"""İleriye dönük tahmin defteri: maç öncesi kayıt, maç sonrası sonuç, haftalık özet.

    python scripts/ileri_kayit.py                       # üç adım: kaydet + sonuc + ozet
    python scripts/ileri_kayit.py --adim kaydet --bulten nesine.json
    python scripts/ileri_kayit.py --adim ozet           # yalnız raporları yeniden üret

GitHub Actions'taki ``ileri-kayit`` işi bunu saatte bir çalıştırır ve ``data/ileri_kayit/`` ile
``reports/ileri_kayit/`` değişikliklerini commit eder. Ayrıntı: ``src/quantfoot/evaluation/ileri_kayit.py``.

kaydet  ``references.json``'daki keskin fiyattan (Pinnacle varsa o, yoksa borsa) başlamasına ``--ufuk`` saatten az
        kalmış ve henüz kaydı olmayan her maç için Kapanış + Yarı Motoru olasılıklarını yazar. Kayıtlı ve başlamamış
        maçların fiyatı değiştiyse yeni fiyat satırı ekler (başlamadan önceki son satır = kapanış). Nesine bülteni
        okunabilirse değer listesini ve maç başına tercihi alınan oranla yazar; okunamazsa nedenini not eder.
        2.5 fiyatı olmayan maçta yalnız sonuç pazarları kaydedilir (SISTEM_HARITASI kuralı).
sonuc   başlamasının üstünden 2,5 saat geçmiş, sonucu olmayan maçları ESPN'de ad + başlama saatiyle eşler; doğrulanmış
        90 dakika skorunu (ve doğrulanabildiyse ilk yarıyı) ekler. 10 günde bulunamayan maç ölçüme girmez.
ozet    ``reports/ileri_kayit/GENEL.md`` ve ``haftalik/<yıl>-H<hafta>.md``.

Hiçbir adım var olan satırı değiştirmez ya da silmez. Firecrawl ya da ücretli servis kullanılmaz.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import traceback
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import gunun_maclari as G  # noqa: E402  (maç gruplama ve ad eşleme aynı kalsın)

from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402

DEFAULT_ROOT = ROOT / "data" / "ileri_kayit"
DEFAULT_REPORTS = ROOT / "reports" / "ileri_kayit"
UFUK_H = 12.0              # başlamasına bundan az kalan maç kaydedilir
SONUC_BEKLE_H = 2.5        # başlamadan bu kadar sonra sonuç aranır
SONUC_PENCERE_G = 10       # bundan eski maç için sonuç aranmaz
STEPS = ("kaydet", "sonuc", "ozet")


def _version() -> str | None:
    sha = os.environ.get("GITHUB_SHA")
    if sha:
        return sha[:10]
    try:
        r = subprocess.run(["git", "rev-parse", "--short=10", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                           timeout=10)
        return r.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def _match_id(ref: dict) -> str:
    ko = IK.utc(ref["kickoff_utc"])
    return f"{ko:%Y%m%d%H%M}-{G._slug(str(ref['home']))}-{G._slug(str(ref['away']))}"


def _prices(head: dict, group: list[dict]) -> dict[str, Any]:
    ou = next((G._ou25(r) for r in group if G._ou25(r)), None)
    return {"kaynak": str(head.get("source") or "?"), "fetched_utc": head.get("fetched_utc"),
            "x12": [round(float(x), 4) for x in head["x12"]], "ou25": ou}


def _fetched(ref: dict) -> dt.datetime:
    try:
        return IK.utc(ref.get("fetched_utc"))
    except (TypeError, ValueError):
        return dt.datetime.min.replace(tzinfo=dt.timezone.utc)


def _latest_prices(group: list[dict]) -> dict[str, Any]:
    """Kapanış için en taze fiyat: hafif yenilemeler yalnız borsaları tazelediği için Pinnacle'ın sabahki fiyatı
    öne geçmesin. 2.5 fiyatı aynı kaynaktan, yoksa grubun en taze 2.5 fiyatından."""
    fresh = sorted(group, key=_fetched, reverse=True)
    head = fresh[0]
    ou = G._ou25(head) or next((G._ou25(r) for r in fresh if G._ou25(r)), None)
    return {"kaynak": str(head.get("source") or "?"), "fetched_utc": head.get("fetched_utc"),
            "x12": [round(float(x), 4) for x in head["x12"]], "ou25": ou}


def _probs(x12: list[float], ou25: list[float] | None, league: str | None) -> tuple[dict, dict, dict]:
    """(saklanacak Kapanış, saklanacak Yarı, seçim için tam Kapanış) olasılıkları."""
    from quantfoot.models import yari_motoru as ym
    from quantfoot.models.kapanis_motoru import predict_from_odds

    full = G._result_only(predict_from_odds(x12, ou25), ou25)
    yari = G._result_only(ym.predict_from_odds(x12, ou25, division=league), ou25)
    return IK.slim(full, IK.KAPANIS_KEYS), IK.slim(yari, IK.YARI_KEYS), full


def _find_record(group: list[dict], candidates: list[dict]) -> dict | None:
    for rec in candidates:
        for r in group:
            if G.same_match({"home": rec["home"], "away": rec["away"], "kickoff_utc": rec["kickoff_utc"]}, r):
                return rec
    return None


def _pair_bulten(rec: dict, bulten: list[dict]) -> dict | None:
    from quantfoot.data.match_dossier import name_similarity
    from quantfoot.markets import nesine_deger as nd

    ko = IK.utc(rec["kickoff_utc"])
    best, score = None, 0.0
    for b in bulten:
        if b.get("kickoff_utc") and abs((IK.utc(b["kickoff_utc"]) - ko).total_seconds()) > 3 * 3600:
            continue
        s = min(name_similarity(rec["home"], str(b.get("home") or "")),
                name_similarity(rec["away"], str(b.get("away") or "")))
        if s > score:
            best, score = b, s
    return best if best is not None and score >= nd.MIN_NAME_SCORE else None


def load_bulten(args) -> tuple[list[dict] | None, str]:
    """(bülten maçları ya da None, durum). Hata kaydı durur, iş durmaz."""
    from quantfoot.markets import nesine_deger as nd

    if args.nesine_yok:
        return None, "atlandı (--nesine-yok)"
    try:
        if args.bulten:
            payload = json.loads(Path(args.bulten).read_text(encoding="utf-8"))
        else:
            payload = nd.fetch_prebulten()
        return nd.parse_prebulten(payload), "tamam"
    except Exception as exc:  # noqa: BLE001 - erişim engeli, değişen uç nokta: not düşülür
        return None, f"hata: {str(exc)[:200]}"


def kaydet(ledger: IK.Ledger, refs_data: dict, now: dt.datetime, bulten: list[dict] | None,
           ufuk_h: float = UFUK_H, version: str | None = None) -> dict[str, int]:
    from quantfoot.markets import nesine_deger as nd
    from quantfoot.models.kapanis_motoru import select_picks

    refs = []
    for r in refs_data.get("references") or []:
        try:
            if IK.utc(r["kickoff_utc"]) > now and G._valid(r.get("x12"), 3):
                refs.append(r)
        except (KeyError, ValueError, TypeError):
            continue
    existing = ledger.read("tahminler")
    horizon = now + dt.timedelta(hours=ufuk_h)
    live = [t for t in existing if IK.utc(t["kickoff_utc"]) > now - dt.timedelta(hours=G.SAME_MATCH_GAP_H)]
    last_price: dict[str, dict] = {}
    for p in ledger.read("fiyatlar"):
        last_price[p["id"]] = p
    have_pick = {(p["id"], p["tur"], IK.norm_market(p["secim"])) for p in ledger.read("secimler")}
    stamp = IK.iso(now)

    new_t, new_p, new_s = [], [], []
    ids = {t["id"] for t in existing}
    for group in G.group_references(refs):
        head = group[0]
        ko = IK.utc(head["kickoff_utc"])
        rec = _find_record(group, live)
        prices = _prices(head, group)
        league = next((G._fd_league(r.get("league")) for r in group if G._fd_league(r.get("league"))), None)
        if rec is None:
            if ko > horizon:
                continue
            try:
                kap, yari, _full = _probs(prices["x12"], prices["ou25"], league)
            except ValueError:
                continue
            mid = _match_id(head)
            while mid in ids:
                mid += "-2"
            ids.add(mid)
            rec = {"id": mid, "kayit_utc": stamp, "kickoff_utc": IK.iso(ko), "home": str(head["home"]),
                   "away": str(head["away"]), "lig": league, "kaynaklar": sorted({str(r.get("source")) for r in group}),
                   **prices, "kapanis": kap, "yari": yari, "surum": version,
                   "not": None if prices["ou25"] else "2.5 fiyatı yok: yalnız sonuç pazarları"}
            new_t.append(rec)
            live.append(rec)
        if IK.utc(rec["kickoff_utc"]) <= now:
            continue
        obs = {"id": rec["id"], "kickoff_utc": rec["kickoff_utc"], "kayit_utc": stamp, **_latest_prices(group)}
        prev = last_price.get(rec["id"])
        if prev is None or any(prev.get(k) != obs[k] for k in ("kaynak", "fetched_utc", "x12", "ou25")):
            new_p.append(obs)
            last_price[rec["id"]] = obs

        if not bulten:
            continue
        b = _pair_bulten(rec, bulten)
        if b is None:
            continue
        base = {"id": rec["id"], "kickoff_utc": rec["kickoff_utc"], "kayit_utc": stamp, "nesine_kod": b.get("code")}
        for v in nd.value_bets([b], group, now=now):
            sel = IK.norm_market(v["selection"])
            if (rec["id"], "deger", sel) in have_pick:
                continue
            have_pick.add((rec["id"], "deger", sel))
            new_s.append({**base, "tur": "deger", "secim": sel, "oran": float(v["nesine_odds"]),
                          "adil_p": v["fair_prob"], "ev": v["ev"], "keskin": v["sharp_source"]})
        offered = {G.NESINE_TO_MOTOR[k]: v for k, v in (b.get("odds") or {}).items() if k in G.NESINE_TO_MOTOR}
        if not offered:
            continue
        try:
            _k, _y, full = _probs(prices["x12"], prices["ou25"], league)
        except ValueError:
            continue
        picks = select_picks(full, offered, min_odds=G.MIN_ODDS)
        chosen = ([("en_guvenli", picks["en_guvenli"])] if picks["en_guvenli"] else [])
        chosen += [("motor_deger", p) for p in picks["degerli"]]
        for tur, p in chosen:
            sel = IK.norm_market(p.market)
            if (rec["id"], tur, sel) in have_pick:
                continue
            have_pick.add((rec["id"], tur, sel))
            new_s.append({**base, "tur": tur, "secim": sel, "oran": float(p.odds), "adil_p": p.probability,
                          "ev": p.edge, "keskin": prices["kaynak"]})
    ledger.append("tahminler", new_t)
    ledger.append("fiyatlar", new_p)
    ledger.append("secimler", new_s)
    return {"yeni_tahmin": len(new_t), "fiyat": len(new_p), "secim": len(new_s)}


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
          fetch_event: Callable | None = None) -> dict[str, Any]:
    from quantfoot.evaluation import self_improve as SI

    if day_events is None:
        day_events = SI.espn_day_events
    if fetch_event is None:
        from quantfoot.evaluation.settlement import fetch_espn_result

        fetch_event = fetch_espn_result
    done = {s["id"] for s in ledger.read("sonuclar")}
    seen: set[str] = set()
    todo = []
    for t in ledger.read("tahminler"):
        if t["id"] in done or t["id"] in seen:
            continue
        seen.add(t["id"])
        ko = IK.utc(t["kickoff_utc"])
        if now - dt.timedelta(days=SONUC_PENCERE_G) < ko <= now - dt.timedelta(hours=SONUC_BEKLE_H):
            todo.append(t)
    stats: dict[str, Any] = {"aranan": len(todo), "sonuc": 0, "espn_hata": []}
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
    events = list(pool.values())
    rows = []
    for t in todo:
        ev = SI.match_event({"home": t["home"], "away": t["away"], "kickoff_utc": t["kickoff_utc"]}, events)
        if ev is None:
            continue
        try:
            got = _final_scores(fetch_event(ev["id"]))
        except Exception:  # noqa: BLE001 - tek maçın hatası diğerlerini durdurmaz
            continue
        if got is None:
            continue
        ft, ht, status = got
        rows.append({"id": t["id"], "kickoff_utc": t["kickoff_utc"], "kayit_utc": IK.iso(now), "ft": ft, "ht": ht,
                     "durum": status, "espn_event": ev["id"], "espn_ev": ev["home_names"][0],
                     "espn_dep": ev["away_names"][0]})
    stats["sonuc"] = ledger.append("sonuclar", rows)
    return stats


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--adim", nargs="*", choices=STEPS, default=list(STEPS), help="çalışacak adımlar")
    ap.add_argument("--referans", default=str(G.REFS))
    ap.add_argument("--bulten", type=Path, help="kayıtlı Nesine bülten JSON'u (verilmezse indirilir)")
    ap.add_argument("--nesine-yok", action="store_true", help="Nesine'yi hiç deneme")
    ap.add_argument("--kok", type=Path, default=DEFAULT_ROOT, help="defter klasörü")
    ap.add_argument("--rapor", type=Path, default=DEFAULT_REPORTS, help="özet klasörü")
    ap.add_argument("--ufuk", type=float, default=UFUK_H, help="başlamasına bu kadar saat kalan maç kaydedilir")
    ap.add_argument("--simdi", help="ISO saat (test için; varsayılan şimdi)")
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    now = IK.utc(args.simdi) if args.simdi else dt.datetime.now(dt.timezone.utc)
    ledger = IK.Ledger(args.kok)
    run: dict[str, Any] = {"kayit_utc": IK.iso(now), "adim": args.adim}
    failed = False
    if "kaydet" in args.adim:
        try:
            refs = json.loads(Path(args.referans).read_text(encoding="utf-8"))
            run["referans_uretim"] = refs.get("generated_utc")
            bulten, run["nesine"] = load_bulten(args)
            run.update(kaydet(ledger, refs, now, bulten, args.ufuk, _version()))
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
    if "kaydet" in args.adim or "sonuc" in args.adim:
        ledger.append("calisma", [run], month_of=lambda r: IK.month_key(r["kayit_utc"]))
    if "ozet" in args.adim:
        written = IK.write_reports(ledger, args.rapor)
        run["rapor"] = [str(p.relative_to(args.rapor)) if p.is_relative_to(args.rapor) else str(p) for p in written]
    print(json.dumps(run, ensure_ascii=False, indent=1))
    if str(run.get("nesine", "")).startswith("hata"):
        print(f"::warning::Nesine bülteni okunamadı, bu çalışmada seçim kaydı yok: {run['nesine']}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
