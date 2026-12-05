"""Ortak araştırma alanı: listele / yaz / gün durumu (protokol: docs/ORTAK_ARASTIRMA.md).

    python scripts/ortak_arastirma.py --tarih 2026-12-05 --liste [--oncelik] [--girdi nesine_global.json | --bulten]
    QUANTFOOT_AI=claudetahmin python scripts/ortak_arastirma.py --tarih 2026-12-05 --yaz olgular.json
    python scripts/ortak_arastirma.py --tarih 2026-12-05 --durum

``--liste`` günün özel bahis dışındaki BÜTÜN maçlarını (hiçbirini atlamadan) ve ortak alandaki durumlarını yazar:
arastirilmadi / kismen / tam / celiski. ``--oncelik`` kupon adayı olabilecek iyi fiyatlı maçları öne alır.
``--yaz`` belgeyi şemaya göre doğrulayıp yalnız kendi dosyana yazar (``arastirma/ortak/<gün>/<kod>/<ai>.json``);
ardından ``scripts/ortak_arastirma_dogrula.py --tarih <gün> --ai <ai>`` çalıştır. Olgu yazılır, tercih/yüzde/oran yazılmaz.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data import ortak_arastirma as ORT  # noqa: E402

BANKO_P, BANKO_ODDS = 0.70, 1.20
_TIER_RANK = {"keskin": 0, "global_buro": 1, "dusuk_guven": 2}


def _special(m: dict) -> bool:
    return m.get("price_tier") == "ozel_bahis" or str(m.get("status") or "").startswith("özel bahis")


def _load_matches(day: str, girdi: str | None, bulten: bool) -> tuple[list[dict], str]:
    if bulten:
        from quantfoot.data.nesine import betting_day, fetch_bulletin, league_names, parse_bulletin

        payload = fetch_bulletin()
        leagues = league_names(payload)
        evs = [e for e in parse_bulletin(payload) if betting_day(e.kickoff) == day]
        return ([{"code": e.code, "home": e.home, "away": e.away, "league": leagues.get(e.league_code),
                  "kickoff_iso": e.kickoff.isoformat(), "price_tier": None} for e in evs], "canlı Nesine bülteni")
    if girdi:
        f = Path(girdi)
    else:
        from quantfoot.paths import ai_area

        f = ai_area(ROOT) / day / "nesine_global.json"
    if not f.exists():
        sys.exit(f"{f} yok: --girdi verin ya da --bulten kullanın")
    return json.loads(f.read_text(encoding="utf-8"))["matches"], str(f)


def _candidate(m: dict) -> bool:
    for s in m.get("selections") or []:
        try:
            if float(s.get("fair_prob")) >= BANKO_P and float(s.get("odds")) >= BANKO_ODDS:
                return True
        except (TypeError, ValueError):
            continue
    return False


def priority_key(m: dict) -> tuple:
    return (_TIER_RANK.get(str(m.get("price_tier") or ""), 3), 0 if _candidate(m) else 1,
            str(m.get("kickoff_iso") or m.get("kickoff") or ""), str(m.get("code")))


def list_rows(day: str, matches: list[dict], oncelik: bool = False, root: Path | None = None) -> list[dict]:
    real = [m for m in matches if not _special(m)]
    real.sort(key=priority_key if oncelik else (lambda m: (str(m.get("kickoff_iso") or m.get("kickoff") or ""), str(m.get("code")))))
    summ = ORT.day_summaries(day, real, root)
    rows = []
    for m in real:
        s = summ.get(str(m.get("code"))) or {}
        rows.append({"kod": str(m.get("code")), "saat": str(m.get("kickoff_iso") or m.get("kickoff") or "")[11:16],
                     "lig": m.get("league"), "mac": f"{m.get('home')} - {m.get('away')}",
                     "fiyat": m.get("price_tier") or "-", "aday": _candidate(m),
                     "durum": s.get("durum", "arastirilmadi"), "ai": s.get("ai", []), "sayilar": s.get("sayilar", {})})
    return rows


def cmd_liste(a) -> None:
    ms, src = _load_matches(a.tarih, a.girdi, a.bulten)
    rows = list_rows(a.tarih, ms, a.oncelik, Path(a.kok) if a.kok else None)
    for r in rows:
        c = r["sayilar"]
        print(f"{r['kod']}\t{r['saat']}\t{r['fiyat']}{'*' if r['aday'] else ''}\t{r['durum']}\t"
              f"dogrulandi={c.get('dogrulandi', 0)} dogrulanmamis={c.get('dogrulanmadi', 0) + c.get('erisilemedi', 0)}\t"
              f"{','.join(r['ai']) or '-'}\t{r['lig']}\t{r['mac']}")
    from collections import Counter

    cnt = Counter(r["durum"] for r in rows)
    print(f"{a.tarih}: {len(rows)} maç (özel bahis hariç {len(ms) - len(rows)}) · kaynak {src} · "
          + " · ".join(f"{k} {cnt.get(k, 0)}" for k in ("arastirilmadi", "kismen", "tam", "celiski"))
          + " · (* = banko adayı fiyatı var)")


def cmd_yaz(a) -> None:
    doc = json.loads(Path(a.yaz).read_text(encoding="utf-8"))
    doc.setdefault("tarih", a.tarih)
    if doc["tarih"] != a.tarih:
        sys.exit(f"belge tarihi {doc['tarih']} != --tarih {a.tarih}")
    try:
        p = ORT.write_own(doc, Path(a.kok) if a.kok else None)
    except (ValueError, PermissionError) as exc:
        sys.exit(f"yazılmadı: {exc}")
    print(f"kaydedildi: {p}")
    print(f"şimdi: python scripts/ortak_arastirma_dogrula.py --tarih {a.tarih} --ai {p.stem}")


def cmd_durum(a) -> None:
    root = Path(a.kok) if a.kok else None
    summ = ORT.day_summaries(a.tarih, None, root)
    from collections import Counter

    cnt = Counter(s["durum"] for s in summ.values())
    tot = Counter()
    for s in summ.values():
        tot.update(s["sayilar"])
    ver = ORT.load_verification(a.tarih, root)
    print(json.dumps({"tarih": a.tarih, "mac": len(summ), "tam": cnt.get("tam", 0), "kismen": cnt.get("kismen", 0),
                      "celiski": cnt.get("celiski", 0), "olgu": dict(tot),
                      "dogrulanmamis_olgu": tot.get("dogrulanmadi", 0) + tot.get("erisilemedi", 0),
                      "uydurma_suphesi": tot.get("alinti_bulunamadi", 0),
                      "son_dogrulama": ver.get("olusturma"), "dogrulama_cevrimici": ver.get("cevrimici")},
                     ensure_ascii=False, indent=1))


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tarih", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--liste", action="store_true")
    g.add_argument("--yaz", metavar="JSON")
    g.add_argument("--durum", action="store_true")
    ap.add_argument("--oncelik", action="store_true")
    ap.add_argument("--girdi", help="nesine_global.json (varsayılan: tahminler/<QUANTFOOT_AI>/<gün>/)")
    ap.add_argument("--bulten", action="store_true", help="maç listesini canlı Nesine bülteninden al (ağ)")
    ap.add_argument("--kok", help="varsayılan: arastirma/ortak")
    a = ap.parse_args(argv)
    try:
        if a.liste:
            cmd_liste(a)
        elif a.yaz:
            cmd_yaz(a)
        else:
            cmd_durum(a)
    except BrokenPipeError:
        raise SystemExit(0) from None


if __name__ == "__main__":
    import signal

    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main()
