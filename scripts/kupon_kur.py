"""Build a coupon the safe way (user rules, 20 Nov): direct-price legs only and deep research on every leg before the
coupon is given.

    python scripts/kupon_kur.py --hedef 5
    python scripts/kupon_kur.py --hedef 10 --bacak 5
    python scripts/kupon_kur.py --hedef 10 --en-fazla-bacak 5 --mod risk
    python scripts/kupon_kur.py --hedef 10 -- --min-mac 4 --hic-kullanilmamis --mac-limit 2
    python scripts/kupon_kur.py --tekli --min-oran 1.50 --adet 5     # tekli liste (maç başına en yüksek P'li seçim)

Each round runs scripts/nesine_kupon.py (direct-price legs by default; maç öncesi sakat/kadro veto/uyarı notu
P'yi değiştirmeden eler), then scripts/derin_arastirma.py's checks on every leg. Team history comes from ESPN, else API-Football (scripts/api_gecmis.py), else the Wikipedia season table
(scripts/wiki_gecmis.py). A leg is ruled out and the coupon rebuilt (up to --tur rounds) when

* the leg's own bet clearly failed in both teams' games (verdict ⚠; on 20 Nov 3 of 4 ⚠ legs lost), or
* no source has enough history to test it ("geçmiş yetersiz"; 20 Nov: the worst losses came from such legs) —
  only ✓ / ~ legs stay; --kanitsiz lets untested legs in again.

There is no league / kick-off limit (user decision, 20 Nov).

Only a coupon that passes research is saved, together with its research (<coupon>_derin.md).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
from pathlib import Path
import sys

from quantfoot.markets import korner_banko as kb
from quantfoot.paths import ai_name
from quantfoot.evaluation.forecast_timing import aware_timestamp
from quantfoot.evaluation.research_binding import selection_basis

# Windows: a redirected stdout uses the ANSI code page (cp1254), where "≥" in the help text and messages crashes.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure") and (_stream.encoding or "").lower().replace("-", "") != "utf8":
        _stream.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import api_gecmis as af  # noqa: E402
import derin_arastirma as dr  # noqa: E402
import nesine_kupon  # noqa: E402
import openfootball_gecmis as of  # noqa: E402
import footballcharts_gecmis as fc  # noqa: E402
import openligadb_gecmis as ol  # noqa: E402
import openmatchday_gecmis as om  # noqa: E402
import wiki_gecmis as wg  # noqa: E402

AREA = dr.AREA
TSI = dr.TSI
VERDICT_STATS = ROOT / "data" / "calibration" / "verdict_stats.json"  # written by gun_degerlendirme.py
WEAK_MIN_N = 30          # settled "~" legs needed before their record may tighten the rule
WEAK_MAX_SHORTFALL = 0.05


def weak_legs_allowed(ai: str | None = None, path: Path | None = None) -> bool:
    """"~" (weakly supported) legs stay allowed unless enough of them settled and they hit clearly below the price."""
    if ai is None:
        ai = ai_name()
    if path is None:
        path = VERDICT_STATS
    try:
        g = json.loads(path.read_text(encoding="utf-8")).get(ai, {}).get("~") or {}
    except (OSError, ValueError):
        return True
    if g.get("n", 0) < WEAK_MIN_N or not g.get("p_n"):
        return True
    return g["won"] / g["n"] >= g["p_sum"] / g["p_n"] - WEAK_MAX_SHORTFALL


_CORNER_STATE: dict = {}


def corner_research(row: dict, m: dict, leg: dict) -> bool:
    """Total-corner legs: evidence is the two teams' REAL recent corner totals (data/matches.csv via
    ``markets/korner_banko``), judged by the same ``derin_arastirma.verdict`` thresholds as goal legs. Teams that do
    not resolve in one league, or fewer than 6 games with corner data per team, stay "geçmiş yetersiz" (leg dropped)."""
    name = leg.get("name") or ""
    if kb.parse_selection(name) is None:
        return False
    if "model" not in _CORNER_STATE:
        try:
            _CORNER_STATE["model"], _CORNER_STATE["df"] = kb.CornerBankoModel.from_repo(), kb._load_corner_games()
        except (OSError, ValueError, KeyError):
            _CORNER_STATE["model"] = _CORNER_STATE["df"] = None
    model, df = _CORNER_STATE["model"], _CORNER_STATE["df"]
    hist = kb.leg_history(model, df, m["home"], m["away"], name, m["kickoff_iso"][:10]) if model is not None else None
    if hist is None:
        hist = {"home_rate": None, "home_n": 0, "away_rate": None, "away_n": 0, "mean": None, "min_side": None}
    if min(hist.get("home_n") or 0, hist.get("away_n") or 0) < kb.MIN_HISTORY:
        v = "geçmiş yetersiz"
    else:
        v = dr.verdict(leg["p"], hist)
    if row["legs"]:
        row["legs"][0].update({k: x for k, x in hist.items() if k in (
            "home_rate", "home_n", "away_rate", "away_n", "mean", "min_side", "home_venue_rate", "home_venue_n",
            "away_venue_rate", "away_venue_n")})
        row["legs"][0]["verdict"] = v
        row["legs"][0]["kaynak"] = "data/matches.csv gerçek korner toplamları (son 10 maç)"
    return True


def research_leg(m: dict, leg: dict, fixtures: list[dict] | None) -> dict:
    """Research row of one leg: ESPN, API-Football, openfootball, OpenLigaDB, Football Charts, Open Matchday, then the Wikipedia season table."""
    row = dr.research_match(m, [{"name": leg.get("name"), "label": f"{leg['market']}: {leg['selection']}",
                                 "p": leg["p"], "odds": leg["odds"], "coupons": []}])
    if corner_research(row, m, leg):
        return row  # goal-score histories say nothing about corners
    if row["legs"] and row["legs"][0]["verdict"].startswith("geçmiş yetersiz"):
        if fixtures:
            try:
                af.research(row, m, fixtures)
            except af.ApiError:
                pass
        if row["legs"][0]["verdict"].startswith("geçmiş yetersiz"):
            of.research(row, m)  # openfootball: top divisions with half scores
        if row["legs"][0]["verdict"].startswith("geçmiş yetersiz"):
            ol.research(row, m)  # OpenLigaDB: German leagues incl. Regionalliga Nordost, women's Bundesliga
        if row["legs"][0]["verdict"].startswith("geçmiş yetersiz"):
            fc.research(row, m)  # Football Charts: 98 leagues, every result with the half score
        if row["legs"][0]["verdict"].startswith("geçmiş yetersiz"):
            om.research(row, m)  # Open Matchday: 2026/27 results of 75 competitions (lower leagues, U21)
        if row["legs"][0]["verdict"].startswith("geçmiş yetersiz"):
            wg.research(row, m)
    return row


def simulation_verdicts(date: str) -> dict[tuple[str, str], tuple[str, dt.datetime]]:
    """An unbound/legacy/broken report cannot block independently researched picks."""
    try:
        rows = json.loads((AREA / date / "simulasyon.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if not isinstance(rows, list):
        return {}
    evidence, seen, ambiguous = {}, set(), set()
    for row in rows:
        if (not isinstance(row, dict) or (at := aware_timestamp(row.get("evaluated_at"))) is None
                or not isinstance(row.get("bets"), list) or row.get("code") is None):
            continue
        for bet in row["bets"]:
            if not isinstance(bet, dict) or not isinstance(bet.get("key"), str) or not bet["key"]:
                continue
            key = (str(row["code"]), bet["key"])
            if key in seen:
                ambiguous.add(key)
            seen.add(key)
            basis = bet.get("selection_basis")
            if bet.get("verdict") == "çelişki" and isinstance(basis, str) and basis:
                evidence[key] = (basis, at)
    return {key: ev for key, ev in evidence.items() if key not in ambiguous}


def check(legs: list[dict], analysis: dict[str, dict], evidence: bool = True,
          fixtures: list[dict] | None = None, allow_weak: bool = True,
          sim: dict[tuple[str, str], tuple[str, dt.datetime]] | None = None,
          now: dt.datetime | None = None) -> tuple[list[tuple[dict, str]], list[dict]]:
    """(rejected legs with the reason, research rows)."""
    bad, rows = [], []
    sim = sim or {}
    now = now if now is not None else dt.datetime.now(dt.timezone.utc)
    ok_marks = ("✓", "~") if allow_weak else ("✓",)
    for leg in legs:
        m = analysis.get(str(leg["code"]))
        if not m:
            if evidence:
                bad.append((leg, "araştırma için maç verisi bulunamadı"))
            continue
        ev = sim.get((str(leg["code"]), leg.get("key")))
        ko = aware_timestamp(m.get("kickoff_iso"))
        if (ev and ko and ev[1] <= now < ko and now - ev[1] <= dt.timedelta(hours=nesine_kupon.MAX_PRICE_AGE_H)
                and ev[0] == selection_basis(m, leg.get("key"))):
            bad.append((leg, "simülasyon çelişki: piyasa, simülasyon ve takım geçmişi uyuşmuyor"))
            continue
        row = research_leg(m, leg, fixtures)
        rows.append(row)
        v = row["legs"][0]["verdict"] if row["legs"] else "geçmiş yetersiz"
        if v.startswith("⚠"):
            bad.append((leg, f"derin araştırma: {v} (geçmiş %{100 * (row['legs'][0]['mean'] or 0):.0f}, model %{100 * leg['p']:.0f})"))
        elif evidence and not v.startswith(ok_marks):
            bad.append((leg, "takım geçmişi hiçbir kaynakta yeterli değil (kanıtsız bacak)" if not v.startswith("~")
                        else "~ işaretli bacaklar ölçümde fiyatın altında kaldı (verdict_stats.json)"))
    return bad, rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--hedef", type=float, default=None, help="Hedef toplam oran (kupon modu; --tekli ile gerekmez)")
    ap.add_argument("--adet-kupon", type=int, choices=(1, 2), default=1, help="Aynı hedefte ayrı kupon sayısı")
    ap.add_argument("--tekli", action="store_true",
                    help="Tekli liste: maç başına oranı ≥ --min-oran olan en yüksek kalibre P'li izinli seçim, en iyi --adet")
    ap.add_argument("--min-oran", type=float, default=None, help="Bacak başına en düşük Nesine oranı (tekli varsayılan 1.50, kupon tabanı 1.20)")
    ap.add_argument("--adet", type=int, default=5, help="Tekli liste: kaç maç")
    ap.add_argument("--tarih", default=dt.datetime.now(TSI).date().isoformat())
    ap.add_argument("--tur", type=int, default=8, help="En çok yeniden kurma turu")
    ap.add_argument("--mod", choices=("banko", "risk"), default="banko",
                    help="Kupon modu (nesine_kupon.py --mod): banko varsayılan; risk yalnız kullanıcı açıkça isterse")
    ap.add_argument("--kanitsiz", action="store_true", help="Takım geçmişiyle test edilemeyen bacaklara da izin ver")
    ap.add_argument("--bacak", type=int, default=None, help="Tam bacak sayısı (ör. 5); nesine_kupon --bacak")
    ap.add_argument("--alti-bacak-gerekce", default="", help="Açık kullanıcı gerekçesi (banko --bacak 6 için)")
    ap.add_argument("--en-fazla-bacak", type=int, default=None, help="En fazla N bacak")
    ap.add_argument("--max-fiyat-yasi", type=float, default=None, metavar="SAAT",
                    help=f"Referans yaşı sınırı: varsayılan ve üst sınır {nesine_kupon.MAX_PRICE_AGE_H:g} saat. Yalnızca daraltılabilir.")
    ap.add_argument("ekstra", nargs="*", help="nesine_kupon.py'ye aynen geçen seçenekler ('--' sonrası)")
    args = ap.parse_args()
    try:
        nesine_kupon.publication_price_age_limit(args.max_fiyat_yasi)
    except ValueError as exc:
        ap.error(str(exc))
    if args.min_oran is not None and (not math.isfinite(args.min_oran) or args.min_oran < 1.20):
        ap.error("--min-oran sonlu ve en az 1,20 olmalıdır")
    if args.tekli:
        import tekli_liste
        threshold = 1.50 if args.min_oran is None else args.min_oran
        tekli_liste.run(args.tarih, threshold, max(1, args.adet), max_price_age_h=args.max_fiyat_yasi)
        return
    if args.hedef is None:
        ap.error("--hedef gerekli (ya da --tekli)")
    try:
        fixtures = af.day_fixtures(args.tarih)
    except (af.ApiError, OSError, ValueError) as e:
        fixtures = None
        print(f"API-Football kullanılamıyor ({e}); ESPN + Wikipedia ile devam")
    sims = simulation_verdicts(args.tarih)
    allow_weak = weak_legs_allowed()
    if not allow_weak:
        print("Ölçüm: ~ işaretli bacaklar fiyatın belirgin altında tuttu; yalnız ✓ bacaklar alınıyor")
    haric: list[str] = []
    log = []

    def review(legs, matches):
        nonlocal bad, rows
        bad, rows = check(legs, {str(m["code"]): m for m in matches}, evidence=not args.kanitsiz,
                          fixtures=fixtures, allow_weak=allow_weak, sim=sims)
        return not bad

    for rnd in range(1, args.tur + 1):
        bad, rows = [], []
        options = [*args.ekstra, "--hedef", f"{args.hedef:g}", "--tarih", args.tarih, "--adet", str(args.adet_kupon), "--kupasiz", "--no-pull", "--mod", args.mod]
        if args.min_oran is not None:
            options += ["--min-oran", str(args.min_oran)]
        if args.bacak is not None:
            options += ["--bacak", str(args.bacak)]
        if args.alti_bacak_gerekce:
            options += ["--alti-bacak-gerekce", args.alti_bacak_gerekce]
        if args.en_fazla_bacak is not None:
            options += ["--en-fazla-bacak", str(args.en_fazla_bacak)]
        if args.max_fiyat_yasi is not None:
            options += ["--max-fiyat-yasi", f"{args.max_fiyat_yasi:g}"]
        if haric:
            options.extend(["--haric", *haric])
        f = nesine_kupon.main(options, review=review)
        if f:
            (f.parent / f"{f.stem}_derin.md").write_text(dr.to_markdown(args.tarih, rows), encoding="utf-8")
            state = "taslak, son denetim bekleniyor" if f.parent.parent.name == ".kupon_taslaklari" else "kupon temiz"
            print(f"Tur {rnd}: {state} -> {f.with_suffix('.md')} (+ {f.stem}_derin.md)")
            for line in log:
                print("  çıkarılan:", line)
            return
        if not bad:
            break
        for leg, why in bad:
            key_s = f"{leg['code']}|{leg.get('key')}"
            haric.append(key_s)
            log.append(f"{leg['match']} — {leg['market']}: {leg['selection']} ({why})")
        print(f"Tur {rnd}: {len(bad)} bacak çıkarıldı, yeniden kuruluyor")
    if not bad:
        # Kullanıcı kuralı (Ramazan, 22 Kas; kural onarımı 28 Kas): banko bacakla kurulamıyorsa dürüstçe söyle,
        # kuralları gevşetip "yedek" kupon uydurma.
        print("Kurallara uyan banko kupon kurulamadı (dürüst ret: kural gevşetilmedi).")
        return
    print("Tur sınırına ulaşıldı; temiz kupon kurulamadı. Çıkarılanlar:")
    for line in log:
        print("  ", line)


if __name__ == "__main__":
    main()
