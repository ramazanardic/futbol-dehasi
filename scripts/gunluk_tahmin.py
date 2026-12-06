"""Ortak sistemin TEK giriş komutu: bir günün tahminlerini ve banko kuponunu her yapay zekâ için aynı hatla üretir.

    QUANTFOOT_AI=claudetahmin python scripts/gunluk_tahmin.py --tarih 2026-11-22
    python scripts/gunluk_tahmin.py --ai geminitahmin --tarih 2026-11-22 --hedef 2.5
    python scripts/gunluk_tahmin.py --ai grokbottahmin --kuru           # yalnız adımları yazdır, çalıştırma
    python scripts/gunluk_tahmin.py --ai chatgbttahmin --yalniz denetim # yalnız kuponlar.csv kural denetimi

Bağlayıcı belge: docs/ORTAK_SISTEM.md. Adımlar (sırayla, mevcut betikler yeniden kullanılır):

  1. bulten   scripts/nesine_global.py --date D        Nesine bülteni + keskin referanslar (Pinnacle/Smarkets/OddsMath),
                                                       marjsız adil fiyatlar, piyasa kalibrasyonu
  2. tahmin   scripts/ai_tahmin.py --tarih D           mac_tahminleri.csv (ortak biçim, başlamış maç satırı dondurulur)
  3. derin    scripts/derin_tahmin.py --tarih D        her maç için takım geçmişiyle sınanmış ana tercih
  4. not      scripts/mac_web_arastirma.py --not-uret  aday maçlara araştırma notu kabuğu; boş kabuk araştırılmış sayılmaz.
                                                       Kalanlar ``--not-yaz`` ile doldurulur, sonra kupon yeniden.
  5. kupon    scripts/kupon_kur.py --hedef H --mod banko   nesine_kupon.py + coupon_rules (P_düz ≥ %70, aile beyaz
                                                       listesi, beraberlik/KG/gol yasağı) + bacak bacak derin araştırma;
                                                       kuponlar.csv'yi yazar
  6. denetim  kuponlar.csv bu dosyadaki ``audit_coupons`` ile ortak kurallara göre denetlenir -> kupon_denetim.md
  7. dogrula  scripts/ai_cikti_dogrula.py              paylaşmadan önce kural kilidi; ihlalde çıkış 1, kupon önerilmez

Çıktılar yalnız tahminler/<QUANTFOOT_AI>/<tarih>/ altına yazılır; başka bir yapay zekânın klasörü okunmaz.
Bahis OYNANMAZ: kupon yalnız öneridir, kullanıcı onayı olmadan Nesine'de kupon yapılmaz.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.evaluation.forecast_timing import aware_timestamp  # noqa: E402
from quantfoot.coupons.coupon_rules import HARD_MAX_LEGS, DEFAULT_MIN_LEGS, banko_shape_violations, canonical_name, leg_decision, portfolio_violations  # noqa: E402
from quantfoot.coupons.system_builder import PortfolioExposureGuard, SystemLeg  # noqa: E402
from quantfoot.data.nesine import betting_day
from quantfoot.paths import VALID_AIS, QuantfootAIError, ai_name  # noqa: E402

TSI = dt.timezone(dt.timedelta(hours=3))
STEPS = ("bulten", "tahmin", "derin", "not", "kupon", "denetim", "dogrula")
DEFAULT_TARGET = 2.5  # banko: 5 bacak × ~1,21–1,25 ≈ 2,6–3,0; daha yüksek hedef banko kurallarıyla genelde kurulamaz


def step_commands(date: str, targets: list[float] | None, py: str = sys.executable,
                  ai: str | None = None) -> dict[str, list[list[str]]]:
    """Each step's subprocess command lines (denetim and the note checklist run in-process too)."""
    from kupon_paketi import package_commands

    s = str(ROOT / "scripts")
    dogrula = [py, f"{s}/ai_cikti_dogrula.py", "--tarih", date]
    if ai:
        dogrula += ["--ai", ai]
    return {
        "bulten": [[py, f"{s}/nesine_global.py", "--date", date, "--tum-istatistikler"],
                   [py, f"{s}/gunluk_analiz.py", "--tarih", date]],
        "tahmin": [[py, f"{s}/ai_tahmin.py", "--tarih", date]],
        "derin": [
            [py, f"{s}/derin_tahmin.py", "--tarih", date, "--tum-istatistikler"],
            [py, f"{s}/ekstrem_gol_analiz.py", "--tarih", date],
        ],
        "not": [[py, f"{s}/mac_web_arastirma.py", "--tarih", date, "--not-uret", "--tum-maclar", "--en-fazla", "0"]],
        "kupon": (package_commands(py, f"{s}/kupon_kur.py", date) if targets is None else
                  [[py, f"{s}/kupon_kur.py", "--hedef", f"{t:g}", "--tarih", date, "--mod", "banko"] for t in targets]),
        "denetim": [],
        "dogrula": [dogrula],
    }


def _f(x) -> float | None:
    try:
        value = float(str(x).replace(",", "."))
        return value if math.isfinite(value) else None
    except (TypeError, ValueError):
        return None


def _match_diag_context(m: dict, name: str) -> dict:
    """nesine_global.json maç kaydından market_diagnosis bağlamını çıkar."""
    f1x2 = m.get("fair_1x2") or []
    res = m.get("research") or {}
    teams = res.get("teams") or {}
    tm = res.get("tm_absences") or {}
    ua = res.get("user_absences") or {}
    aa = res.get("ai_absences") or {}
    sels = m.get("selections") or []
    sel_hit = next((x for x in sels if x.get("name") == name), None)
    p_over25 = next((float(x["fair_prob"]) for x in sels if x.get("name") == "2.5 Üst"), None)
    mot_reg = res.get("motivation_regime") or {}
    dead_rubber = bool(mot_reg.get("dead_rubber"))
    if not dead_rubber and isinstance(res.get("motivation"), dict):
        from quantfoot.markets.lineup_xg import assess_motivation_risk
        dead_rubber = assess_motivation_risk(
            res["motivation"].get("home"),
            res["motivation"].get("away"),
        ).dead_rubber
    ref_prof = res.get("referee_profile")
    ref_card_z = (
        ref_prof.get("card_zscore")
        if isinstance(ref_prof, dict)
        else res.get("referee_card_zscore")
    )
    cons_disp = m.get("consensus_dispersion") or {}
    return {
        "mu_home": m.get("mu_home"),
        "mu_away": m.get("mu_away"),
        "fair_1x2": f1x2 if len(f1x2) == 3 else None,
        "p1": float(f1x2[0]) if len(f1x2) == 3 else None,
        "p_draw": float(f1x2[1]) if len(f1x2) == 3 else None,
        "p2": float(f1x2[2]) if len(f1x2) == 3 else None,
        "p_over25": p_over25,
        "reference": m.get("reference"),
        "league": m.get("league"),
        "direct": bool(sel_hit.get("direct")) if sel_hit is not None else False,
        "teams": teams,
        "flags": res.get("flags") or [],
        "steam_1x2": m.get("steam_1x2"),
        "consensus_gap": m.get("consensus_gap"),
        "consensus_kl": cons_disp.get("max_kl_divergence") if isinstance(cons_disp, dict) else None,
        "dead_rubber": dead_rubber,
        "referee_card_zscore": ref_card_z,
        "home_gk1_out": bool((tm.get("home") or {}).get("gk1_out") or (aa.get("home") or {}).get("gk1_out") or (ua.get("home") or {}).get("gk_out") or (teams.get("home") or {}).get("gk1_out")),
        "away_gk1_out": bool((tm.get("away") or {}).get("gk1_out") or (aa.get("away") or {}).get("gk1_out") or (ua.get("away") or {}).get("gk_out") or (teams.get("away") or {}).get("gk1_out")),
        "home_top_scorer_out": bool((tm.get("home") or {}).get("top_scorer_out") or (aa.get("home") or {}).get("top_scorer_out") or (teams.get("home") or {}).get("top_scorer_out")),
        "away_top_scorer_out": bool((tm.get("away") or {}).get("top_scorer_out") or (aa.get("away") or {}).get("top_scorer_out") or (teams.get("away") or {}).get("top_scorer_out")),
        "home_def_cluster_out": max(int((tm.get("home") or {}).get("def_core_out") or 0), int((aa.get("home") or {}).get("def_core_out") or 0)),
        "away_def_cluster_out": max(int((tm.get("away") or {}).get("def_core_out") or 0), int((aa.get("away") or {}).get("def_core_out") or 0)),
        "home_mid_cluster_out": max(int((tm.get("home") or {}).get("mid_core_out") or 0), int((aa.get("home") or {}).get("mid_core_out") or 0)),
        "away_mid_cluster_out": max(int((tm.get("away") or {}).get("mid_core_out") or 0), int((aa.get("away") or {}).get("mid_core_out") or 0)),
    }


def _bulletin_name_from_key(key: object) -> str | None:
    """Undo the Nesine selection identity format, including its negation bit."""
    if not isinstance(key, str):
        return None
    market_id, sep, tail = key.partition("|")
    name, sep2, negate = tail.rpartition("|")
    if not (sep and sep2 and market_id.isascii() and market_id.isdecimal()
            and name and negate in ("0", "1")):
        return None
    return f"DEĞİL({name})" if negate == "1" else name


def audit_coupons(rows: list[dict], analysis_by_code: dict[str, dict] | None = None,
                  *, live_legs: dict | None = None, live_odds: dict | None = None,
                  now: dt.datetime | None = None, six_leg_stems: set[str] | None = None,
                  require_ref_age: bool = False, metadata_by_stem: dict[str, dict] | None = None) -> dict:
    """Ortak kupon kurallarını kuponlar.csv satırlarına uygula (docs/ORTAK_SISTEM.md §3).

    Kurallar: her bacak coupon_rules.leg_decision'dan geçer (düzeltilmiş P ≥ %70, oran ≥ 1,20, izinli
    aile, gizli tuzak yok); kupon 5–6 bacak; aynı maçtan tek bacak;
    aynı tercih iki kuponda yok. ``analysis_by_code`` verilirse maç bağlamı teşhis motoruna aktarılır.
    """
    now = now or dt.datetime.now(TSI)
    coupons: dict[str, list[dict]] = {}
    for r in rows:
        coupons.setdefault(f"{r.get('kupon', '')}#{r.get('kupon_no', '')}", []).append(r)
    seen_legs: dict[tuple[str, str], str] = {}
    guard = PortfolioExposureGuard(max_coupons_per_match=1, max_coupons_per_selection=1)
    out = []
    for cid, legs in coupons.items():
        issues: list[str] = []
        n = len(legs)
        codes = [str(leg.get("nesine_kodu") or leg.get("mac")) for leg in legs]
        if len(set(codes)) < len(codes):
            issues.append("aynı maçtan birden çok bacak")
        stem = legs[0].get("kupon", "")
        six = stem in (six_leg_stems or set())
        metadata = (metadata_by_stem or {}).get(stem, {})
        from kupon_kayit_denetimi import audit_saved_coupon
        saved_audit = audit_saved_coupon(legs, metadata, six_leg=six)
        p_total, odds_total = 1.0, 1.0
        sys_legs: list[SystemLeg] = []
        for leg in legs:
            name = (leg.get("secim_adi") or leg.get("secim") or "").strip()
            before_rules = leg.get("kural_oncesi_olasilik") or leg.get("olasilik")
            payload: dict = {"name": name, "odds": _f(leg.get("nesine_oran")), "p": _f(before_rules),
                             "league": leg.get("lig") or None, "reference": leg.get("fiyat_kaynagi") or None}
            m = (analysis_by_code or {}).get(str(leg.get("nesine_kodu") or ""))
            if m is not None:
                payload.update(_match_diag_context(m, name))
            checked_odds = _f(leg.get("nesine_oran"))
            if live_legs is not None:
                saved = live_legs.get((leg["kupon"], str(leg["kupon_no"]), str(leg["nesine_kodu"]), name))
                if not saved or not saved.get("key") or not saved.get("kickoff"):
                    issues.append(f"{leg.get('mac')} — canlı kontrol için kupon kaydı eksik")
                else:
                    if require_ref_age and _bulletin_name_from_key(saved["key"]) != name:
                        issues.append(f"{leg.get('mac')} — canlı Nesine seçim kimliği kaydedilen tercih ile eşleşmedi")
                    try:
                        kickoff = dt.datetime.fromisoformat(saved["kickoff"])
                        if kickoff.tzinfo is None:
                            kickoff = kickoff.replace(tzinfo=TSI)
                    except (ValueError, TypeError):
                        kickoff = None
                    if kickoff is None:
                        issues.append(f"{leg.get('mac')} — başlama saati doğrulanamadı")
                    elif kickoff <= now:
                        issues.append(f"{leg.get('mac')} — maç başladı")
                    evidence_fields = ("kickoff_iso", "decision_utc", "odds_observed_at", "odds_source")
                    if require_ref_age or saved.get("decision_utc") or leg.get("decision_utc") or saved.get("odds_source"):
                        feed_kickoff = aware_timestamp(saved.get("kickoff_iso"))
                        decision = aware_timestamp(saved.get("decision_utc"))
                        observed = aware_timestamp(saved.get("odds_observed_at"))
                        if not (feed_kickoff is not None and decision is not None and observed is not None
                                and observed <= decision <= now and decision < feed_kickoff
                                and kickoff == feed_kickoff
                                and saved.get("odds_source") == "nesine_bulletin"
                                and checked_odds == _f(saved.get("odds"))
                                and all(leg.get(k) == saved.get(k) for k in evidence_fields)):
                            issues.append(f"{leg.get('mac')} — maç öncesi oran kaydı JSON ve CSV arasında doğrulanamadı")
                    if require_ref_age and saved_audit is None:
                        saved_input, saved_output = _f(saved.get("p_before_rules")), _f(saved.get("p"))
                        csv_input = _f(leg.get("kural_oncesi_olasilik"))
                        csv_output = _f(leg.get("olasilik"))
                        if not (saved_input is not None and 0 <= saved_input <= 1
                                and saved_output is not None and 0 <= saved_output <= 1
                                and csv_input == saved_input and csv_output == float(f"{saved_output:.4f}")):
                            issues.append(f"{leg.get('mac')} — olasılık kaydı JSON ve CSV arasında doğrulanamadı")
                    if not live_odds:
                        issues.append(f"{leg.get('mac')} — canlı Nesine oranı doğrulanamadı")
                    elif require_ref_age:
                        from nesine_kupon import confirmed_quote
                        try:
                            live_quote = confirmed_quote(live_odds, int(leg["nesine_kodu"]), saved["key"], kickoff, now,
                                                         expected_match=saved.get("match") or leg.get("mac") or "")
                        except (TypeError, ValueError):
                            live_quote = None
                        if live_quote is None:
                            issues.append(f"{leg.get('mac')} — aynı maç ve başlama saati için canlı Nesine oranı doğrulanamadı")
                        elif checked_odds is None or abs(live_quote.price - checked_odds) > 1e-9:
                            issues.append(f"{leg.get('mac')} — Nesine oranı değişti ({live_quote.price:.2f})")
                    else:
                        try:
                            raw_price = live_odds.get(int(saved["code"]), {}).get(saved["key"])
                        except (KeyError, ValueError, TypeError):
                            raw_price = None
                        current = _f(raw_price)
                        if raw_price is None:
                            issues.append(f"{leg.get('mac')} — seçim bültende açık değil")
                        elif current is None or current <= 1.0:
                            issues.append(f"{leg.get('mac')} — güncel Nesine oranı doğrulanamadı")
                        elif checked_odds is None or abs(current - checked_odds) > 1e-9:
                            issues.append(f"{leg.get('mac')} — Nesine oranı değişti ({current:.2f})")
                    if require_ref_age:
                        from nesine_kupon import MAX_PRICE_AGE_H, price_age_hours
                        evidence = saved if "ref_fetched_utc" in saved or "reference_members" in saved else (m or {})
                        age = price_age_hours(evidence, now, saved)
                        if age is None or not 0 <= age <= MAX_PRICE_AGE_H:
                            issues.append(f"{leg.get('mac')} — taze referans fiyatı doğrulanamadı")
                    # Reuse the same diagnosis inputs the builder used.
                    payload.update({k: value for k, value in saved.items() if value is not None})
                    payload.update(name=name, odds=checked_odds, p=_f(before_rules))
            if saved_audit is None:
                dec = leg_decision(payload)
                if not dec.ok:
                    issues.append(f"{leg.get('mac')} — {name}: " + "; ".join(dec.reasons))
                checked_probability = dec.p_cal
            else:
                checked_probability = _f(leg.get("olasilik"))
            p_total *= checked_probability if checked_probability is not None else 0.0
            odds_total *= checked_odds or 0.0
            mid = str(leg.get("nesine_kodu") or leg.get("mac"))
            cname = canonical_name(name)
            sys_legs.append(SystemLeg(
                match_id=mid,
                match=str(leg.get("mac") or mid),
                name=cname,
                odds=float(checked_odds or 0.0),
                p=float(checked_probability if checked_probability is not None else 0.0),
            ))
            key = (mid, cname)
            if key in seen_legs and seen_legs[key] != cid:
                issues.append(f"{leg.get('mac')} — {name}: aynı tercih {seen_legs[key]} kuponunda da var")
            seen_legs.setdefault(key, cid)
        if saved_audit is None:
            issues.extend(banko_shape_violations(n, odds_total, six_leg_approved=six))
            from kupon_dosyalari import recorded_floor_violations
            issues.extend(recorded_floor_violations(metadata, odds_total, [x.odds for x in sys_legs]))
            issues.extend(portfolio_violations(sys_legs))
        else:
            issues.extend(saved_audit["issues"])
            odds_total, p_total = saved_audit["total_odds"], saved_audit["p_win"]
        guard.register_coupon(cid, sys_legs)
        out.append({"kupon": cid, "bacak": n, "toplam_oran": round(odds_total, 2),
                    "tutma_olasiligi": round(p_total, 4), "ihlaller": issues})
    pa = guard.audit()
    return {
        "coupons": out,
        "ok": pa.ok and all(not c["ihlaller"] for c in out),
        "portfolio": {
            "ok": pa.ok,
            "n_coupons": pa.n_coupons,
            "duplicate_selections": pa.duplicate_selections,
            "overexposed_matches": pa.overexposed_matches,
            "concentration_score": pa.concentration_score,
        },
    }


def audit_markdown(date: str, ai: str, audit: dict) -> str:
    lines = [f"# Kupon kural denetimi — {ai} — {date}", "",
             "Kurallar: docs/ORTAK_SISTEM.md §3. Tutma olasılığı = düzeltilmiş bacak P'lerinin çarpımı.", ""]
    if not audit["coupons"]:
        lines.append("Kupon yok (kurallara uyan kupon kurulamadı — bu dürüst sonuçtur, kural gevşetilmez).")
    for c in audit["coupons"]:
        durum = "UYGUN" if not c["ihlaller"] else "KURAL DIŞI — oynanmaz"
        lines.append(f"## {c['kupon']} — {durum}")
        lines.append(f"- {c['bacak']} bacak, toplam oran {c['toplam_oran']:.2f}, tutma olasılığı "
                     f"%{100 * c['tutma_olasiligi']:.1f} (≈ {('1/' + str(round(1 / c['tutma_olasiligi']))) if c['tutma_olasiligi'] > 0 else '—'})")
        lines += [f"- ⚠ {x}" for x in c["ihlaller"]]
        lines.append("")
    port = audit.get("portfolio") or {}
    if port.get("n_coupons", 0) > 1:
        lines.append("## Çapraz Kupon Portföy Yoğunlaşması")
        if not port.get("ok", True):
            lines.append("- **KURAL DIŞI:** portföyün tamamı onaylanmadı.")
        lines.append(
            f"- Yoğunlaşma skoru: **%{port.get('concentration_score', 0.0):.1f}** · "
            f"Tekrarlı tercih: **{len(port.get('duplicate_selections') or [])}** · "
            f"Birden çok kupona giren maç: **{len(port.get('overexposed_matches') or [])}**"
        )
        for om in (port.get("overexposed_matches") or [])[:10]:
            lines.append(f"- ⚠ Çapraz maruziyet: {om}")
        lines.append("")
    return "\n".join(lines) + "\n"


def run_audit(date: str, ai: str, *, current_files: set[str] | None = None,
              live: bool = False, stage_token: str | None = None) -> dict:
    from kupon_dosyalari import coupon_metadata, promote_coupons, staging_area

    area = ROOT / "tahminler" / ai
    day = area / date
    if stage_token:
        if not live or current_files is not None:
            raise ValueError("Taslak yalnız bağımsız canlı denetimle yayımlanabilir")
        from ai_tahmin import coupon_rows, refresh_coupon_csv

        source = staging_area(day, stage_token)
        drafts = {p: json.loads(p.read_text(encoding="utf-8")) for p in sorted(source.glob("kupon_*x_*.json"))}
        rows = coupon_rows(date, area, packets=drafts)
        if {p.stem for p in drafts} != {r["kupon"] for r in rows}:
            raise ValueError("Kupon taslağı boş veya eksik")
    else:
        source = day
        path = day / "kuponlar.csv"
        with path.open(encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames or "kupon" not in reader.fieldnames:
                raise ValueError(f"Kupon CSV başlığı eksik: {path}")
            rows = list(reader)
        if current_files is not None:
            rows = [row for row in rows if row["kupon"] in current_files]
            if current_files - {row["kupon"] for row in rows}:
                raise ValueError("Yeni kupon dosyası CSV’de eksik")
    stems = {r.get("kupon", "") for r in rows}
    metadata = ({path.stem: payload for path, payload in drafts.items()} if stage_token else
                {stem: coupon_metadata(source, stem) for stem in stems})
    six_leg_stems = {stem for stem, payload in metadata.items() if payload.get("mode") == "banko"
                     and isinstance(reason := payload.get("six_leg_reason"), str) and reason.strip()}
    analysis_by_code = None
    ng_path = day / "nesine_global.json"
    if ng_path.exists():
        try:
            ng = json.loads(ng_path.read_text(encoding="utf-8"))
            analysis_by_code = {str(m["code"]): m for m in ng.get("matches", [])}
        except (OSError, ValueError):
            analysis_by_code = None
    live_legs = live_odds = now = None
    if live and rows:
        from nesine_kupon import read_bulletin_odds

        live_legs = {}
        for stem in {row["kupon"] for row in rows}:
            # CSV values are identifiers, not paths.
            if Path(stem).name != stem or not stem.startswith("kupon_"):
                raise ValueError("Geçersiz kupon dosyası adı")
            data = metadata[stem]
            for index, coupon in enumerate(data.get("coupons", []), 1):
                for leg in coupon["legs"]:
                    live_legs[stem, str(index), str(leg["code"]), leg["name"]] = {
                        **leg, "decision_utc": data.get("decision_utc")}
        live_odds, _ = read_bulletin_odds()
        now = dt.datetime.now(TSI)
    audit = audit_coupons(rows, analysis_by_code=analysis_by_code, live_legs=live_legs, live_odds=live_odds,
                          now=now, six_leg_stems=six_leg_stems, require_ref_age=live, metadata_by_stem=metadata)
    if stage_token:
        audit["package_packets"] = []
    if stage_token and audit["ok"] and drafts:
        from ai_cikti_dogrula import validate_dir
        from kupon_dosyalari import latest_coupons

        active = latest_coupons(day)
        planned = {path: json.loads(path.read_text(encoding="utf-8")) for path in active.values()}
        for key, path in latest_coupons(source).items():
            previous = active.get(key)
            if previous is not None:
                planned.pop(previous, None)
            planned[path] = drafts[path]
        validated = validate_dir(day, prospective=planned)
        if not validated["ok"]:
            errors = validated["hatalar"] + [issue for c in validated["kuponlar"] for issue in c["ihlaller"]]
            raise ValueError("Yayın öncesi son doğrulama geçmedi: " + "; ".join(errors))
        names = promote_coupons(day, stage_token, drafts, now or dt.datetime.now(TSI))
        refresh_coupon_csv(date, area)
        audit["package_packets"] = [(names[path.stem], packet) for path, packet in drafts.items()]
        for row in audit["coupons"]:
            stem, number = row["kupon"].rsplit("#", 1)
            row["kupon"] = f"{names[stem]}#{number}"
    day.mkdir(parents=True, exist_ok=True)
    (day / "kupon_denetim.md").write_text(audit_markdown(date, ai, audit), encoding="utf-8")
    for c in audit["coupons"]:
        print(f"  {c['kupon']}: {c['bacak']} bacak, oran {c['toplam_oran']:.2f}, P %{100 * c['tutma_olasiligi']:.1f}"
              + ("" if not c["ihlaller"] else f" — {len(c['ihlaller'])} ihlal"))
    return audit


ENV_KEYS = ("API_FOOTBALL_KEY", "THE_ODDS_API_KEY", "ODDSPAPI_KEY")
ODDSPAPI_LEGACY_KEY = "ODDSPAPI_API_KEY"


def load_env_keys(env_file: Path | None = None, environ: dict | None = None) -> list[str]:
    """Git'e girmeyen .env'deki anahtarları (değerleri yazdırmadan) alt süreçlere aktar; ortamdaki değer önce gelir."""
    env_file = env_file or ROOT / ".env"
    environ = os.environ if environ is None else environ
    config = {}
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8-sig").splitlines():
            name, sep, value = line.partition("=")
            name, value = name.strip(), value.strip().strip('"').strip("'")
            if sep and name in (*ENV_KEYS, ODDSPAPI_LEGACY_KEY) and value:
                config.setdefault(name, value)
    config["ODDSPAPI_KEY"] = (environ.get(ODDSPAPI_LEGACY_KEY) or config.get("ODDSPAPI_KEY")
                            or config.get(ODDSPAPI_LEGACY_KEY))
    loaded = []
    for name in ENV_KEYS:
        if config.get(name) and not environ.get(name):
            environ[name] = config[name]
            loaded.append(name)
    return loaded


def _snapshot_stamp(path: Path) -> tuple[int, int] | None:
    try:
        stat = path.stat()
        return stat.st_mtime_ns, stat.st_size
    except OSError:
        return None


def capture_model_observation(snapshot: Path) -> None:
    """Only from a fresh bulletin. Local shadow evidence, never a release decision."""
    watched = ("scripts/nesine_global.py", "scripts/mac_onu_uc_karsilastirma.py",
               "src/quantfoot", "data/arsiv/maclar.csv.gz")
    try:
        def git(*args: str) -> str:
            return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True,
                                  text=True, timeout=15).stdout.strip()

        if git("status", "--porcelain", "--untracked-files=all", "--", *watched):
            raise ValueError("Model, pilot veya arşivin Git'e işlenmemiş değişiklikleri var")
        revision = git("rev-parse", "HEAD")
        dest = snapshot.parent / ("uclu_1x2_" + uuid.uuid4().hex + ".json")
        run = subprocess.run([sys.executable, str(ROOT / "scripts" / "mac_onu_uc_karsilastirma.py"),
                              "kaydet", "--analiz", str(snapshot),
                              "--arsiv", str(ROOT / "data" / "arsiv" / "maclar.csv.gz"),
                              "--revizyon", revision, "--kayit", str(dest)],
                             cwd=ROOT, timeout=120)
        if run.returncode:
            raise ValueError(f"Pilot kayıt oluşturmadı (çıkış {run.returncode})")
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"[model gözlem] {exc}; normal hat etkilenmedi.", file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tarih", default=betting_day())
    ap.add_argument("--ai", choices=sorted(VALID_AIS), help="QUANTFOOT_AI (verilmezse ortamdaki değer)")
    ap.add_argument("--hedef", type=float, nargs="*",
                    help="Açık özel hedefler (varsayılan ortak 12 kupon paketi; boş verilirse kupon kurulmaz)")
    ap.add_argument("--yalniz", nargs="*", choices=STEPS, help="Yalnız bu adımlar (varsayılan: hepsi)")
    ap.add_argument("--t60", action="store_true", help="Önümüzdeki 2 saatlik maçları hızla tazele (bulten --t60 → tahmin → kupon → denetim → dogrula)")
    ap.add_argument("--derin-veri", action="store_true", help="Başlamamış tüm maçlarda takım araştırması (varsayılan)")
    ap.add_argument("--atla", nargs="*", choices=STEPS, default=[], help="Bu adımları atla")
    ap.add_argument("--model-gozlem", action="store_true",
                    help="Yeni bültenle maç önü 1X2 üçlü araştırma kaydı; tahmini ve kuponu değiştirmez")
    ap.add_argument("--kuru", action="store_true", help="Komutları yazdır, çalıştırma")
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(line_buffering=True)  # adım satırları alt süreç çıktısıyla sıralı görünsün
    if args.ai:
        os.environ["QUANTFOOT_AI"] = args.ai
    os.environ.setdefault("PYTHONIOENCODING", "utf-8")
    os.environ.setdefault("TZ", "Europe/Istanbul")
    try:
        ai = ai_name()
    except QuantfootAIError as e:
        print(e, file=sys.stderr)
        return 2
    dt.date.fromisoformat(args.tarih)
    load_env_keys()
    default_steps = ["bulten", "tahmin", "kupon", "denetim", "dogrula"] if args.t60 else list(STEPS)
    steps = [s for s in (args.yalniz or default_steps) if s not in args.atla]
    if args.model_gozlem and "bulten" not in steps:
        ap.error("--model-gozlem yeni bir bülten gerektirir")
    package = args.hedef is None and not args.t60 and "kupon" in steps
    if package and "denetim" not in steps:
        steps.insert(steps.index("kupon") + 1, "denetim")
    targets = None if package else ([DEFAULT_TARGET] if args.hedef is None else args.hedef)
    cmds = step_commands(args.tarih, targets, ai=ai)
    from kupon_paketi import write_package
    if args.t60 and "bulten" in cmds:
        cmds["bulten"][0].append("--t60")
    snap_file = ROOT / "tahminler" / ai / args.tarih / "nesine_global.json"
    if ("bulten" in steps and "tahmin" in steps[steps.index("bulten") + 1:]) or (
        "bulten" not in steps and "tahmin" in steps and snap_file.is_file()
    ):
        cmds["tahmin"][0].append("--hazir-bulten")
    print(f"Ortak sistem — {ai} — {args.tarih}: {', '.join(steps)}")
    try:
        from quantfoot.data.api_budget import default_budget
        b = default_budget()
        budget_day = b.today
        api_before = b.used()
        print(f"API-Football bugün: {api_before if api_before is not None else 'bilinmiyor'}/{b.limit} istek")
    except Exception:  # noqa: BLE001 — bütçe yalnız bilgi amaçlı
        b, api_before = None, 0
    from kupon_dosyalari import STAGE_ENV

    coupon_day = ROOT / "tahminler" / ai / args.tarih
    stage_token = None
    for step in steps:
        if step == "kupon" and not args.kuru and "denetim" in steps[steps.index("kupon") + 1:]:
            stage_token = uuid.uuid4().hex
        for cmd in cmds[step]:
            print(f"[{step}] {' '.join(cmd)}")
            if args.kuru:
                continue
            env = os.environ.copy()
            env.pop(STAGE_ENV, None)
            if step == "kupon" and stage_token:
                env[STAGE_ENV] = stage_token
            observe = args.model_gozlem and step == "bulten" and Path(cmd[1]).name == "nesine_global.py"
            before = _snapshot_stamp(snap_file) if observe else None
            r = subprocess.run(cmd, cwd=ROOT, env=env)
            if r.returncode == 0 and observe:
                after = _snapshot_stamp(snap_file)
                if after is not None and after != before:
                    capture_model_observation(snap_file)
                else:
                    print("[model gözlem] Yeni bülten dosyası yok; eski dosya kullanılmadı.", file=sys.stderr)
            if r.returncode != 0:
                if (step, Path(cmd[1]).name) in (("derin", "ekstrem_gol_analiz.py"), ("bulten", "gunluk_analiz.py")):
                    print(f"[{step}] {Path(cmd[1]).name} raporu üretilemedi (çıkış {r.returncode}); kupon devam ediyor.", file=sys.stderr)
                    continue
                print(f"[{step}] çıkış kodu {r.returncode}", file=sys.stderr)
                return r.returncode
        if step == "not" and not args.kuru:
            try:
                from quantfoot.data import arastirma_notu as AN
                snap_matches = None
                snap_path = coupon_day / "nesine_global.json"
                if snap_path.is_file():
                    try:
                        snap_matches = json.loads(snap_path.read_text(encoding="utf-8")).get("matches")
                    except (OSError, ValueError):
                        snap_matches = None
                notes = AN.load_day(args.tarih, AN.default_root(), matches=snap_matches)
                summ = AN.research_summary(notes, matches=snap_matches)
                coupon_day.mkdir(parents=True, exist_ok=True)
                (coupon_day / "arastirma_ozet.md").write_text(
                    AN.checklist_markdown(args.tarih, summ), encoding="utf-8")
                print(f"  araştırma notu: {summ['arastirilan']} araştırılmış, "
                      f"{summ['bos_kabuk']} boş kabuk (araştırılmış sayılmaz), {summ['toplam']} not "
                      f"→ {coupon_day / 'arastirma_ozet.md'}")
                if summ["bos_kabuk"]:
                    print("  boş kabuklar --not-yaz ile doldurulmalı; kupon veto için notu yeniden çalıştırın "
                          "(--yalniz kupon denetim dogrula).")
            except Exception as exc:  # noqa: BLE001 — özet bilgi amaçlı, hattı durdurmaz
                print(f"  araştırma notu özeti yazılamadı: {exc}", file=sys.stderr)
        if step == "denetim" and not args.kuru:
            try:
                audit = run_audit(args.tarih, ai, live=True, stage_token=stage_token)
            except (OSError, ValueError, KeyError, TypeError, csv.Error) as exc:
                print(f"Kupon denetimi tamamlanamadı: {exc}", file=sys.stderr)
                if package and stage_token:
                    write_package(coupon_day, args.tarih, [], "Son doğrulama tamamlanamadı; paket yayımlanmadı.")
                return 2
            if package and stage_token:
                write_package(coupon_day, args.tarih, audit["package_packets"],
                              None if audit["ok"] else "Son canlı denetim geçilmedi; paket yayımlanmadı.")
                from kupon_adaylari import render_candidates
                render_candidates(coupon_day, dt.datetime.now(TSI))
            if not audit["ok"]:
                print("Kural dışı kupon var: kupon_denetim.md — bu kupon önerilmez/oynanmaz.", file=sys.stderr)
                return 3
    if not args.kuru and any(s in steps for s in ("tahmin", "kupon")):
        try:
            from quantfoot.evaluation.clv_ledger import record_daily_picks, update_closing_lines
            clv_info = record_daily_picks(ROOT / "tahminler" / ai, args.tarih)
            if clv_info.get("added", 0) > 0:
                print(f"[clv] {clv_info['added']} yeni seçim CLV defterine işlendi (toplam {clv_info['total_entries']})")
            snap = coupon_day / "nesine_global.json"
            if snap.is_file():
                update_closing_lines(Path(clv_info["ledger_path"]), json.loads(snap.read_text(encoding="utf-8")),
                                     date_filter=args.tarih)
        except Exception as exc:  # noqa: BLE001 — ölçüm hatası görünür; kupon üretimi bundan bağımsız
            print(f"[clv] maç önü kayıt/güncelleme tamamlanamadı: {exc}", file=sys.stderr)
    if not args.kuru:
        try:  # CLV raporu (takip/clv_raporu.md): yalnız ölçüm; hatası ya da gecikmesi hattın sonucunu değiştirmez
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / "clv_rapor.py")], cwd=ROOT,
                               env=os.environ.copy(), timeout=600)
            if r.returncode != 0:
                print(f"[clv] rapor üretilemedi (çıkış {r.returncode}); kupon etkilenmez.", file=sys.stderr)
        except (OSError, subprocess.SubprocessError) as exc:
            print(f"[clv] rapor üretilemedi: {exc}; kupon etkilenmez.", file=sys.stderr)
    if b is not None and not args.kuru:
        used = b.used()
        if used is None:
            print("API-Football ortak kota kaydı okunamadı.")
        elif api_before is None or b.today != budget_day or used < api_before:
            print(f"API-Football bugün ortak toplam: {used}/{b.limit} istek")
        else:
            print(f"API-Football çalışma sırasında ortak sayaç artışı: {used - api_before} (bugün {used}/{b.limit})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
