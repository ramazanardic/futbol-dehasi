"""GitHub'daki son oran kaydından maç başına veri kapsamı; tahmin/onay üretmez."""

import argparse
from collections import Counter, defaultdict
import datetime as dt
import json
from pathlib import Path

import gunun_maclari as G
from ileri_kayit import _pair_bulten
from quantfoot.data import engine_archive, oto_arastirma, rfef_fixture_evidence
from quantfoot.data.fixture_identity import fixture_key, fixture_similarity
from quantfoot.data.fixture_time import fixture_time as aware_timestamp
from quantfoot.evaluation import nesine_kayit
from quantfoot.markets.nesine_deger import MIN_NAME_SCORE


def research_bulletin(root, as_of, day, near_codes):
    """Replay the full observed day for research only, not the live or alert bulletin."""
    records = defaultdict(list)
    for row in nesine_kayit.oku(root, nesine_kayit.gun(as_of - dt.timedelta(days=9))):
        obs, kickoff = aware_timestamp(row.get("t")), aware_timestamp(row.get("ko"))
        code = row.get("kod")
        if code is not None and obs is not None and kickoff is not None and obs <= as_of and obs < kickoff:
            records[str(code)].append((obs, kickoff, row))
    out = []
    conflicts = 0
    near_codes = set(map(str, near_codes))
    for code, samples in records.items():
        latest = max(samples, key=lambda s: s[0])
        kickoff = latest[1]
        if kickoff <= as_of or kickoff.astimezone(G.TSI).date() != day:
            continue
        if any(G.excluded(r) for _, _, r in samples):
            continue
        named = [r for _, _, r in samples if r.get("home") and r.get("away")]
        keys = {fixture_key(r) for r in named}
        if not keys:
            continue
        if len(keys) != 1 or None in keys or any(o == latest[0] and ko != kickoff for o, ko, _ in samples):
            conflicts += 1
            continue
        # A reschedule may carry the team's name but must not inherit a different kickoff's prices.
        current = [r for _, ko, r in samples if ko == kickoff]
        by_code, _ = nesine_kayit.kapanis({**r, "kod": code} for r in current)
        price = nesine_kayit.piyasa(by_code[code])
        names = max((p for p in samples if p[2].get("home") and p[2].get("away")), key=lambda s: s[0])[2]
        out.append({
            "code": latest[2]["kod"], "home": names["home"], "away": names["away"], "league": names.get("lig"),
            "kickoff_utc": kickoff.isoformat(), "odds": {k.replace("2.5", "2,5"): v for k, v in price.items()},
            "nesine_son_gozlem_utc": latest[0].isoformat(),
            "nesine_gozlem_durumu": ("son_tur_yakin_kodu" if code in near_codes
                                    else "arsiv_gozlemi_guncel_durum_belirsiz"),
        })
    return sorted(out, key=lambda r: (r["kickoff_utc"], str(r["code"]))), conflicts


def reference_gap(row, matches, claimed):
    """Read-only diagnostics on the available reference snapshot, never an association."""
    kick = aware_timestamp(row.get("kickoff_utc"))
    if kick is None:
        return "bulten_saati_gecersiz"
    hits = set()
    for candidate in matches:
        if G.excluded(vars(candidate)):
            continue
        gap = abs((candidate.ko - kick).total_seconds()) / 60
        if gap > 24 * 60:
            continue
        home, away = candidate.home, candidate.away
        h = fixture_similarity(row["home"], home)
        a = fixture_similarity(row["away"], away)
        if min(h, a) >= MIN_NAME_SCORE:
            hits.add("aday_baska_koda_ayrildi" if gap <= G.MAX_GAP_MINUTES and id(candidate) in claimed
                     else "aday_kod_baglantisi_belirsiz" if gap <= G.MAX_GAP_MINUTES
                     else "saat_farki")
        elif gap <= G.MAX_GAP_MINUTES:
            rh = fixture_similarity(row["home"], away)
            ra = fixture_similarity(row["away"], home)
            if min(rh, ra) >= MIN_NAME_SCORE:
                hits.add("ev_dep_ters_aday")
            elif max(h, a) >= MIN_NAME_SCORE and min(h, a) >= 0.60:
                hits.add("iki_ad_dogrulanmadi")
    for state in ("aday_baska_koda_ayrildi", "aday_kod_baglantisi_belirsiz", "ev_dep_ters_aday",
                  "saat_farki", "iki_ad_dogrulanmadi"):
        if state in hits:
            return state
    return "bu_referans_kesitinde_aday_yok"


def audit(ctx, bulletin, *, allow_network=True):
    observed = {}
    for b in bulletin:
        ko = aware_timestamp(b.get("kickoff_utc"))
        if (b.get("code") is not None and b.get("home") and b.get("away") and not G.excluded(b)
                and ko is not None and ko > ctx.now and ko.astimezone(G.TSI).date() == ctx.day
                and not any(tag in str(b.get("league") or "") for tag in ("Haftalık Bahisler", "Özel Bahisler"))):
            observed[str(b["code"])] = b
    ctx.extra["bulten"] = list(observed.values())
    linked = defaultdict(list)
    for m in ctx.matches:
        if G.excluded(vars(m)):
            continue
        hit = _pair_bulten({"home": m.home, "away": m.away, "kickoff_utc": m.kickoff_utc}, ctx.extra["bulten"])
        if hit:
            linked[str(hit["code"])].append(m)

    claimed = {id(m) for candidates in linked.values() for m in candidates}
    fixtures, pairs, ambiguous = [], {}, set()
    for code, hit in observed.items():
        refs = linked[code]
        if len(refs) == 1:
            m = refs[0]
            m.nesine_lig = hit.get("league")
        else:
            # No approval engine call: still research the observed fixture without a reference.
            m = G.Match(hit["home"], hit["away"], hit["kickoff_utc"], None, "Nesine", [], None,
                        nesine_lig=hit.get("league"))
            if refs:
                ambiguous.add(id(m))
        fixtures.append(m)
        pairs[id(m)] = hit
    fixtures.sort(key=lambda m: (m.ko, m.key, str(pairs[id(m)]["code"])))
    if ctx.args.en_fazla:
        fixtures = fixtures[:ctx.args.en_fazla]
    groups = engine_archive.history(G.ROOT / "data", ctx.day, ctx.now)
    official = rfef_fixture_evidence.load(G.ROOT / "data", ctx.day, ctx.now)
    resolved = {k: engine_archive.resolve(hit, groups, rfef_index=official) for k, hit in pairs.items()}
    notes, _ = oto_arastirma.build_auto_research(
        fixtures, ctx.day, ctx.now, allow_network=allow_network, engine_groups=groups,
        verified_bulletin=rfef_fixture_evidence.exact_bulletin_rows(fixtures, observed.values()),
    )
    rows = []
    for m in fixtures:
        hit = pairs[id(m)]
        link, reason = resolved[id(m)]
        last = None
        if link:
            div, home, away = link
            frame = groups[div]
            dates = [frame.loc[(frame.HomeTeam == t) | (frame.AwayTeam == t), "MatchDate"].max().date()
                     for t in (home, away)]
            last = min(dates).isoformat()
            if (ctx.day - min(dates)).days > 90:
                reason = "arsiv_eski"
        fresh = m.price_age_h(ctx.now)
        price_state = ("piyasa_eslesmesi_belirsiz" if id(m) in ambiguous else
                       "piyasa_eslesmedi" if m.source == "Nesine" else
                       "referans_eski_veya_damgasiz" if fresh is None or fresh < 0 or not G.sharp_age_ok(fresh) else
                       "gol_referansi_yok" if not m.ou25 else "gol_referansi_eski_veya_damgasiz"
                       if (age := G._age_h({"fetched_utc": m.ou25_fetched_utc}, ctx.now)) is None
                       or not 0 <= age <= G.TAZE_FIYAT_SA else "sonuc_ve_gol_referansi_var")
        note = notes.get(m.key, {})
        rows.append({
            "kod": (hit or {}).get("code"), "ev": m.home, "dep": m.away,
            "baslama_utc": m.kickoff_utc, "lig": m.nesine_lig or m.league,
            "nesine_ev": hit["home"], "nesine_dep": hit["away"],
            "nesine_baslama_utc": hit["kickoff_utc"],
            "nesine_gozlem_durumu": hit.get("nesine_gozlem_durumu"),
            "nesine_son_gozlem_utc": hit.get("nesine_son_gozlem_utc"),
            "nesine_cozulen_pazar_sayisi": len(hit.get("odds") or {}),
            "ilk_motor_arsiv": reason or "girdi_hazir", "son_arsiv_tarihi": last,
            "kapanis_referans": price_state,
            "referans_eslesme_notu": (reference_gap(hit, ctx.matches, claimed)
                                      if price_state == "piyasa_eslesmedi" else None),
            "resmi_takvim": rfef_fixture_evidence.for_fixture(hit, official),
            "notlar": note.get("arastirma", {}), "kaynaklar": note.get("kaynaklar", []),
            "basliklar": {key: "araştırma notu" if value == "bulundu" else "henüz doğrulanmadı"
                         for key, value in G.research_field_status(note).items()},
        })
    return rows


def field_coverage(rows):
    """Count explicit notes and distinguish measured xG from its substitutes."""
    fields = {
        name: sum(row["basliklar"].get(name) == "araştırma notu" for row in rows)
        for name in G.ARASTIRMA_BASLIKLARI
    }
    goal = Counter()
    for row in rows:
        note = str(row["notlar"].get("gol_beklentisi") or "")
        if "Understat xG" in note:
            goal["olculen_xg_notu"] += 1
        if "Şut vekili" in note:
            goal["sut_vekili_notu"] += 1
        if "Korner/Kart model" in note:
            goal["korner_model_notu"] += 1
    return {
        "otomatik_not_olan_maclar": sum(bool(r["notlar"]) for r in rows),
        "basliklar": {name: {"not_var": n, "not_yok": len(rows) - n} for name, n in fields.items()},
        "gol_beklentisi_not_turleri": dict(goal),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cikti", type=Path, required=True)
    parser.add_argument("--ag-yok", action="store_true")
    parser.add_argument("--sabit-gozlem", action="store_true",
                        help="Tekrar üretilebilir inceleme için son turun saatinde dondur; canlı veri değildir.")
    args = parser.parse_args(argv)
    now = dt.datetime.now(dt.timezone.utc)
    root = G.ROOT / "data" / "nesine_kayit"
    status = nesine_kayit.durum_oku(root)
    observed_at = aware_timestamp(status.get("son_tur_utc"))
    if observed_at is None or observed_at > now + dt.timedelta(minutes=5):
        parser.exit(1, "Geçerli bülten gözlem saati yok.\n")
    if args.sabit_gozlem:
        now = observed_at
    day = now.astimezone(G.TSI).date()
    fresh = dt.timedelta(minutes=-5) <= now - observed_at <= dt.timedelta(minutes=nesine_kayit.UYARI_YAS_DK)
    bulletin, conflict_count = research_bulletin(root, min(now, observed_at), day, status.get("yakin", []) if fresh else [])
    bulletin = [b for b in bulletin if aware_timestamp(b["kickoff_utc"]) > now]
    if not bulletin:
        parser.exit(1, "Gün için arşivde gözlenmiş ileriki maç yok.\n")
    # Frozen replay must not mix historical fixture observations with a live source lookup.
    ctx = G.Ctx(G.build_parser().parse_args(["--git-yok"]), now, day)
    try:
        G.st_mac_listesi(ctx)
        ref_problem = None
    except (RuntimeError, OSError, ValueError) as exc:
        ref_problem = str(exc)
    rows = audit(ctx, bulletin, allow_network=not (args.ag_yok or args.sabit_gozlem))
    payload = {
        "tarih_tsi": ctx.day.isoformat(), "denetim_utc": now.isoformat(),
        "bulten": "Nesine arşivinde TSİ gününe ait gözlenmiş, başlamamış maçlar; açık pazar garantisi yok",
        "bulten_gozlem_utc": observed_at.isoformat(), "bulten_taze": fresh,
        "nesine_kimlik_celiskisi": conflict_count,
        "nesine_gozlem_durumlari": dict(Counter(r["nesine_gozlem_durumu"] for r in rows)),
        "referans_sorunu": ref_problem, "mac_sayisi": len(rows),
        "ilk_motor": dict(Counter(r["ilk_motor_arsiv"] for r in rows)),
        "kapanis": dict(Counter(r["kapanis_referans"] for r in rows)),
        "referans_eslesmeyen_ayrimi": dict(Counter(r["referans_eslesme_notu"] for r in rows
                                                  if r["referans_eslesme_notu"])),
        "maclar": rows,
    }
    args.cikti.parent.mkdir(parents=True, exist_ok=True)
    args.cikti.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = {k: payload[k] for k in ("mac_sayisi", "ilk_motor", "kapanis", "referans_sorunu")}
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
