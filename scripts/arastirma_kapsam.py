"""GitHub'daki son oran kaydından maç başına veri kapsamı; tahmin/onay üretmez."""

import argparse
from collections import Counter
import datetime as dt
import json
from pathlib import Path

import gunun_maclari as G
from ileri_kayit import _pair_bulten
from quantfoot.data import engine_archive, oto_arastirma
from quantfoot.evaluation import nesine_kayit


def audit(ctx, bulletin, *, allow_network=True):
    ctx.extra["bulten"] = [
        b for b in bulletin if b.get("home") and b.get("away") and not G.excluded(b)
        and not any(tag in str(b.get("league") or "") for tag in ("Haftalık Bahisler", "Özel Bahisler"))
    ]
    # Fiyat kaynağı olmasa bile bülten maçları araştırma listesinde kalır.
    ctx.matches = [
        m for m in ctx.matches
        if _pair_bulten({"home": m.home, "away": m.away, "kickoff_utc": m.kickoff_utc}, ctx.extra["bulten"])
    ]
    fixtures = G._research_fixtures(ctx)
    groups = engine_archive.history(G.ROOT / "data", ctx.day, ctx.now)
    pairs = {}
    for m in fixtures:
        hit = _pair_bulten({"home": m.home, "away": m.away, "kickoff_utc": m.kickoff_utc}, ctx.extra["bulten"])
        pairs[id(m)] = hit
        if hit:
            m.nesine_lig = hit.get("league")
    notes, _ = oto_arastirma.build_auto_research(
        fixtures, ctx.day, ctx.now, allow_network=allow_network, engine_groups=groups,
    )
    rows = []
    for m in fixtures:
        hit = pairs[id(m)]
        link, reason = engine_archive.resolve(hit, groups) if hit else (None, "bulten_eslesmedi")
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
        price_state = ("piyasa_eslesmedi" if m.source == "Nesine" else
                       "referans_eski_veya_damgasiz" if fresh is None or not 0 <= fresh <= G.TAZE_FIYAT_SA else
                       "gol_referansi_yok" if not m.ou25 else "gol_referansi_eski_veya_damgasiz"
                       if (age := G._age_h({"fetched_utc": m.ou25_fetched_utc}, ctx.now)) is None
                       or not 0 <= age <= G.TAZE_FIYAT_SA else "sonuc_ve_gol_referansi_var")
        note = notes.get(m.key, {})
        rows.append({
            "kod": (hit or {}).get("code"), "ev": m.home, "dep": m.away,
            "baslama_utc": m.kickoff_utc, "lig": m.nesine_lig or m.league,
            "ilk_motor_arsiv": reason or "girdi_hazir", "son_arsiv_tarihi": last,
            "kapanis_referans": price_state,
            "notlar": note.get("arastirma", {}), "kaynaklar": note.get("kaynaklar", []),
            "basliklar": {key: "araştırma notu" if value == "bulundu" else "henüz doğrulanmadı"
                         for key, value in G.research_field_status(note).items()},
        })
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cikti", type=Path, required=True)
    parser.add_argument("--ag-yok", action="store_true")
    args = parser.parse_args(argv)
    now = dt.datetime.now(dt.timezone.utc)
    root = G.ROOT / "data" / "nesine_kayit"
    bulletin = nesine_kayit.bulten(root, now)
    if not bulletin:
        parser.exit(1, "Taze arşiv bülteni yok; eksik girdiyle kapsam raporu yazılmadı.\n")
    ctx = G.Ctx(G.build_parser().parse_args(["--git-yok"]), now, now.astimezone(G.TSI).date())
    try:
        G.st_mac_listesi(ctx)
        ref_problem = None
    except (RuntimeError, OSError, ValueError) as exc:
        ref_problem = str(exc)
    rows = audit(ctx, bulletin, allow_network=not args.ag_yok)
    payload = {
        "tarih_tsi": ctx.day.isoformat(), "denetim_utc": now.isoformat(),
        "bulten": f"Nesine arşivinin son turu; bugün ve başlangıcına {nesine_kayit.YAKIN_H:g} saatten az kalan maçlar",
        "bulten_gozlem_utc": nesine_kayit.durum_oku(root).get("son_tur_utc"),
        "referans_sorunu": ref_problem, "mac_sayisi": len(rows),
        "ilk_motor": dict(Counter(r["ilk_motor_arsiv"] for r in rows)),
        "kapanis": dict(Counter(r["kapanis_referans"] for r in rows)),
        "maclar": rows,
    }
    args.cikti.parent.mkdir(parents=True, exist_ok=True)
    args.cikti.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = {k: payload[k] for k in ("mac_sayisi", "ilk_motor", "kapanis", "referans_sorunu")}
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
