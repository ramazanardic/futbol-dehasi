"""One-page analysis of every Nesine match of a betting day, built fresh from that day's run.

    python scripts/gunluk_analiz.py --tarih 2026-11-20      # after nesine_global.py for the same day

Per match: price source and reliability, research (form, table, rest, absences), 1X2, expected goals, 2.5 Over,
BTTS, the three most likely scores, the most likely HT/FT, and the most probable bettable selection (Nesine odds
>= 1.20) under the coupon rules learned from the tracked results (no model HT/FT or second-half result legs,
no low-confidence prices, no correct-score style legs). Output: reports/daily/<date>/gunluk_analiz.md
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import re
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nesine_global import (  # noqa: E402
    DAILY,
    NESINE_ONLY_STATUS,
    TSI,
    classify_price_tier,
    is_sharp_source,
)
from quantfoot.coupons.coupon_rules import calibrate_p as calibrate_coupon_p, selection_bias_shrink  # noqa: E402
from quantfoot.data.iki_ayak import iki_ayak_karar  # noqa: E402
from quantfoot.data.kadro_kontrol import kadro_karar  # noqa: E402
from quantfoot.settings import VALUE_PICK_MIN_EV  # noqa: E402
from quantfoot.data import arastirma_notu as AN  # noqa: E402
from quantfoot.data.disabled_sources import discard_fotmob_snapshot  # noqa: E402
from quantfoot.markets.market_calibration import calibrate_market_probability, load_market_calibration  # noqa: E402
from quantfoot.markets.market_diagnosis import (  # noqa: E402
    diagnose_selection,
    rank_macro_coherent_scores,
)
from quantfoot.markets.market_reliability import (  # noqa: E402
    is_match_result_side,
    ms_prob_after_draw_risk,
    tail_adjust,
)
from quantfoot.strategy.coupon_builder import is_uncalibrated_competition  # noqa: E402

MID_GLOBAL_MIN_PROB = 0.62


def _has_full_research(m: dict, note: dict | None = None) -> bool:
    return AN.has_full_research(m, note)


def _form(r: dict, side: str) -> str:
    t = ((r or {}).get("teams") or {}).get(side) or {}
    tm = ((r or {}).get("tm_absences") or {}).get(side) or {}
    bits = []
    if t.get("form"):
        bits.append(t["form"])
    tab = t.get("table") or {}
    if tab.get("rank"):
        bits.append(f"{int(tab['rank'])}./{tab['size']}")
    elif tm.get("rank"):
        pts = f" {tm['points']}p" if tm.get("points") is not None else ""
        bits.append(f"TM #{tm['rank']}{pts}")
    if t.get("rest_days") not in (None, "-"):
        bits.append(f"{t['rest_days']}g dinlenme")
    out = [x["name"] for x in t.get("likely_absent") or [] if "rotasyon" not in x.get("reason", "")][:2]
    if out:
        bits.append("yok: " + ", ".join(out))
    if tm.get("gk1_out"):
        bits.append("⚠ 1.kaleci yok")
    elif tm.get("top_scorer_out"):
        bits.append("⚠ golcü yok")
    elif tm.get("critical_absences"):
        bits.append(f"{len(tm['critical_absences'])} kilit eksik")
    return " · ".join(bits) or "-"


def main_pick_floor(m: dict, note: dict | None = None) -> tuple[float | None, str]:
    """Minimum probability for this source, or the reason the match is ineligible."""
    tier = m.get("price_tier") or classify_price_tier(m["status"], m.get("reference"))
    if tier == "ozel_bahis":
        return None, "özel bahis (maç değil)"
    if tier == "dusuk_guven" or m["status"] == NESINE_ONLY_STATUS:
        return None, "düşük güven: kupona alınmaz"
    if m["status"] != "fiyatlandı":
        return None, "global fiyat yok"
    is_sharp = is_sharp_source(m.get("reference"))
    min_p = 0.55  # coupon leg floor; raw fair_prob >= 0.60 and derived >= 0.63 enforced in best_pick
    if not is_sharp:
        if not (m.get("reference") or "").startswith(("OddsMath (", "OddsPapi (", "API-Football (")):
            return None, "yalnız ESPN fiyatı (keskin değil)"
        r = m.get("research") or {}
        if not _has_full_research(m, note):
            return None, "orta güven — araştırma eksik, kupona alınmaz"
        if r.get("flags"):
            return None, "orta güven — risk/steam uyarısı var, kupona alınmaz"
        if is_uncalibrated_competition(m.get("league")):
            return None, "orta güven — kalibre edilmemiş yarışma"
        min_p = MID_GLOBAL_MIN_PROB
    return min_p, ("" if is_sharp else "orta güven · araştırmalı")




def finite_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def valid_probability(value) -> bool:
    return finite_number(value) and 0 <= value <= 1


def valid_offered_odds(value) -> bool:
    return finite_number(value) and value > 1


def valid_prices(match: dict) -> dict[str, float]:
    return {s["name"]: s["fair_prob"] for s in match.get("selections") or []
            if isinstance(s, dict) and isinstance(s.get("name"), str) and valid_probability(s.get("fair_prob"))}


def valid_score_dist(dist) -> dict:
    return {k: v for k, v in dist.items()
            if isinstance(k, str) and re.fullmatch(r"[0-9]+-[0-9]+", k) and valid_probability(v) and v > 0
            } if isinstance(dist, dict) else {}


def fresh_price_export(match: dict, now: dt.datetime, selection: dict | None = None) -> bool:
    from nesine_kupon import price_age_hours
    from quantfoot.evaluation.forecast_timing import aware_timestamp
    from quantfoot.settings import MAX_PRICE_AGE_H

    if now.utcoffset() is None:
        return False
    if match.get("status") == NESINE_ONLY_STATUS:
        stamp = aware_timestamp(match.get("nesine_captured_utc"))
        return bool(stamp and dt.timedelta(0) <= now - stamp <= dt.timedelta(hours=MAX_PRICE_AGE_H))
    age_h = price_age_hours(match, now, selection)
    return age_h is not None and 0 <= age_h <= MAX_PRICE_AGE_H


def best_pick(m: dict, note: dict | None = None, *, shadow: bool = False,
              report_candidate: bool = False) -> tuple[dict | None, str]:
    """Rank eligible selections using the same validated market curves and root-cause diagnostics as the coupon engine.

    shadow=True (yalnız tahmin tablosu): EV tabanını geçen yoksa, P tabanını ve vetoları geçen en olası seçimi
    "değer bahsi değil" etiketiyle döndürür — isabet takibi için; kupon/bildirim çağrıları bunu kullanmaz.
    """
    if report_candidate:
        shadow = False  # a report candidate must pass the usual safety gates
    if note is not None:
        AN.apply_note_to_match(m, note)
    min_p, reason = main_pick_floor(m, note=note)
    gate = None  # gölge modda güven kapısı (araştırma eksik / düşük güven) seçimi durdurmaz, yalnız etiketlenir
    if min_p is None:
        if not shadow:
            return None, reason
        gate, min_p = reason, 0.60  # ham P tabanı (RAW_MAIN_PICK_MIN_P) korunur
    calibration = load_market_calibration()
    res = m.get("research") or {}
    teams = res.get("teams") or {}
    tm = res.get("tm_absences") or {}
    ua = res.get("user_absences") or {}
    aa = res.get("ai_absences") or {}
    has_diag_ctx = (
        m.get("mu_home") is not None
        or m.get("mu_away") is not None
        or bool(teams)
        or bool(tm)
        or bool(ua)
        or bool(aa)
    )
    p_over25 = valid_prices(m).get("2.5 Üst")
    mot_reg = res.get("motivation_regime") or {}
    dead_rubber = bool(mot_reg.get("dead_rubber"))
    if not dead_rubber and isinstance(res.get("motivation"), dict):
        from quantfoot.markets.lineup_xg import assess_motivation_risk
        dead_rubber = assess_motivation_risk(res["motivation"].get("home"), res["motivation"].get("away")).dead_rubber
    ref_prof = res.get("referee_profile")
    ref_card_z = ref_prof.get("card_zscore") if isinstance(ref_prof, dict) else res.get("referee_card_zscore")
    cons_disp = m.get("consensus_dispersion") or {}
    consensus_kl = cons_disp.get("max_kl_divergence") if isinstance(cons_disp, dict) else None
    has_diag_ctx = has_diag_ctx or bool(m.get("steam_1x2")) or consensus_kl is not None or dead_rubber or ref_card_z is not None
    RAW_MAIN_PICK_MIN_P = 0.60  # 22 Kas ve 2 Ara'da < %60 bandı %33-%40 ile çöktü
    DERIVED_MAIN_PICK_MIN_P = 0.63  # keskin borsa kotasyonu olmayan (direct=False) türev seçimler için eşik
    eligible = []
    rejected_by_diagnosis = False
    rejected_by_value = False
    no_value = []  # P tabanını ve vetoları geçen ama EV tabanının altında kalanlar (gölge tercih adayları)
    fixture_note = note if note is not None and AN.matches_fixture(note, m) else None
    for selection in m.get("selections") or []:
        if (not isinstance(selection, dict) or not isinstance(selection.get("name"), str)
                or not valid_probability(selection.get("fair_prob")) or not valid_offered_odds(selection.get("odds"))
                or not finite_number(selection.get("ev"))):
            continue
        name = selection["name"]
        if note is not None and AN.matches_fixture(note, m) and AN.leg_verdict(note, name)["durum"] == "veto":
            rejected_by_diagnosis = True
            continue
        if (kadro_karar(res, name, note=fixture_note)["karar"] == "veto"
                or iki_ayak_karar(res, name)["karar"] == "veto"):
            rejected_by_diagnosis = True  # sabah kadro riski / rövanş bağlamı: P değişmez, bacak elenir
            continue
        direct = bool(selection.get("direct"))
        raw_min_p = RAW_MAIN_PICK_MIN_P if direct else DERIVED_MAIN_PICK_MIN_P
        if selection["odds"] < 1.20 or selection["ev"] > 0.25 or selection["fair_prob"] < raw_min_p:
            continue
        p = calibrate_market_probability(name, selection["fair_prob"], m.get("league"), calibration, direct=direct)
        if has_diag_ctx:
            p = tail_adjust(name, p)
            f1x2 = m.get("fair_1x2")
            if is_match_result_side(name) and isinstance(f1x2, (list, tuple)) and len(f1x2) == 3 and f1x2[1] is not None:
                p = ms_prob_after_draw_risk(p, float(f1x2[1]), p_over25)
            diag_ctx = {
                "mu_home": m.get("mu_home"),
                "mu_away": m.get("mu_away"),
                "fair_1x2": f1x2,
                "p_over25": p_over25,
                "reference": m.get("reference"),
                "league": m.get("league"),
                "direct": direct,
                "teams": teams,
                "flags": res.get("flags") or [],
                "steam_1x2": m.get("steam_1x2"),
                "consensus_gap": m.get("consensus_gap"),
                "consensus_kl": consensus_kl,
                "dead_rubber": dead_rubber,
                "referee_card_zscore": ref_card_z,
                "home_gk1_out": bool((tm.get("home") or {}).get("gk1_out") or (ua.get("home") or {}).get("gk_out") or (aa.get("home") or {}).get("gk1_out") or (teams.get("home") or {}).get("gk1_out")),
                "away_gk1_out": bool((tm.get("away") or {}).get("gk1_out") or (ua.get("away") or {}).get("gk_out") or (aa.get("away") or {}).get("gk1_out") or (teams.get("away") or {}).get("gk1_out")),
                "home_top_scorer_out": bool((tm.get("home") or {}).get("top_scorer_out") or (aa.get("home") or {}).get("top_scorer_out") or (teams.get("home") or {}).get("top_scorer_out")),
                "away_top_scorer_out": bool((tm.get("away") or {}).get("top_scorer_out") or (aa.get("away") or {}).get("top_scorer_out") or (teams.get("away") or {}).get("top_scorer_out")),
                "home_def_cluster_out": int((aa.get("home") or {}).get("def_core_out") or (tm.get("home") or {}).get("def_core_out") or (teams.get("home") or {}).get("def_core_out") or 0),
                "away_def_cluster_out": int((aa.get("away") or {}).get("def_core_out") or (tm.get("away") or {}).get("def_core_out") or (teams.get("away") or {}).get("def_core_out") or 0),
                "home_mid_cluster_out": int((aa.get("home") or {}).get("mid_core_out") or (tm.get("home") or {}).get("mid_core_out") or (teams.get("home") or {}).get("mid_core_out") or 0),
                "away_mid_cluster_out": int((aa.get("away") or {}).get("mid_core_out") or (tm.get("away") or {}).get("mid_core_out") or (teams.get("away") or {}).get("mid_core_out") or 0),
            }
            diag = diagnose_selection(name, p, diag_ctx, for_coupon=True)
            if not diag.ok:
                rejected_by_diagnosis = True
                continue
            if not diag.rehabilitated:
                p = min(p, calibrate_coupon_p(p, name))
            if diag.residual_adjustment < 0:
                p = min(1.0, max(0.0, p + float(diag.residual_adjustment)))
        p = min(1.0, max(0.0, p + selection_bias_shrink(p, name)))
        ev = p * selection["odds"] - 1
        if p >= min_p and ev <= 0.25:
            if report_candidate and ev <= 1e-12:
                continue
            if ev < VALUE_PICK_MIN_EV:
                rejected_by_value = True
                no_value.append({**selection, "fair_prob": p, "fair_odds": 1 / p, "ev": ev})
                continue
            eligible.append({**selection, "fair_prob": p, "fair_odds": 1 / p, "ev": ev})
    if gate is not None:  # 5 Ara (Ramazan): her maça en emin tercih, ama güven kapısından geçmediği için gölge
        pool = eligible + no_value
        if not pool:
            return None, gate
        pick = max(pool, key=lambda s: (s["fair_prob"], s["odds"]))
        return pick, f"değer bahsi değil — gölge tercih, kupona alınmaz ({gate})"
    if not eligible:
        if rejected_by_value:
            if shadow and no_value:
                pick = max(no_value, key=lambda s: (s["fair_prob"], s["odds"]))
                return pick, f"değer bahsi değil — gölge tercih (EV {100 * pick['ev']:+.1f}% < {100 * VALUE_PICK_MIN_EV:+.0f}%)"
            return None, f"uygun değer yok (EV < {100 * VALUE_PICK_MIN_EV:+.0f}%; kural gevşetilmedi)"
        if rejected_by_diagnosis:
            return None, "araştırma uyarısı: uygun ana seçim yok"
        if report_candidate:
            return None, "1,20+ ve fiyat eşiğini geçen uygun tekli yok"
        return None, ("orta güven — %62+ uygun seçim yok" if reason else "1,20+ uygun seçim yok")

    if report_candidate:
        return max(eligible, key=lambda s: (s["fair_prob"], s["ev"], s["odds"], s["name"])), reason

    # 5 Ara (Ramazan onayı): kâra göre seçim. 20–25 Kas'ta seçilen bacakların %97'si EV < −%10 idi; P ağırlıklı
    # sıralama Nesine'nin en pahalı fiyatladığı bacakları seçiyordu. Artık P tabanı + EV tabanı geçenler arasında
    # kalibre P ile EV eşit ağırlıkta (doğrudan kotasyona +3,5p); EV üstten +%10'da kırpılır (referans hatası avı yok).
    best = max(
        eligible,
        key=lambda s: (
            s["fair_prob"]
            + (0.035 if s.get("direct") else 0.0)
            + min(0.10, s["ev"]),
            s["fair_prob"],
            s["odds"],
        ),
    )
    flags = [reason] if reason else []
    if kadro_karar(res, best["name"], note=fixture_note)["karar"] == "veri_yok":
        flags.append("kadro verisi yok")  # sabah kadro riski ölçülemedi: sessizce geçilmez
    ia = iki_ayak_karar(res, best["name"])
    if ia["karar"] in ("uyari", "veri_yok"):
        flags.append(ia["gerekce"])
    return best, " · ".join(flags)


def report_decision(m: dict | None, now: dt.datetime, *, note: dict | None = None) -> dict:
    """Separate the published model likelihood from a narrowly screened report candidate."""
    from quantfoot.data.fixture_time import recorded_kickoff
    from quantfoot.evaluation.forecast_timing import aware_timestamp

    out = {"model_ms": "", "model_ms_p": None, "tekli_durum": "pas", "tekli_adi": "",
           "tekli_p": None, "tekli_oran": None, "tekli_basa_bas": None,
           "tekli_gerekce": "güncel maç verisi yok"}
    if m is None:
        return out
    status = m.get("status")
    f = m.get("fair_1x2")
    if (status in ("fiyatlandı", NESINE_ONLY_STATUS) and fresh_price_export(m, now)
            and isinstance(f, (tuple, list)) and len(f) == 3 and all(valid_probability(p) for p in f)
            and abs(sum(f) - 1.0) <= .001):
        peak = max(f)
        out.update(model_ms=" / ".join(n for n, p in zip(("1", "X", "2"), f) if p == peak),
                   model_ms_p=peak)
    ko = recorded_kickoff(m)
    if now.utcoffset() is None or ko is None or now >= ko:
        return {**out, "tekli_gerekce": "maç önü zamanı doğrulanamadı"}
    if status != "fiyatlandı" or m.get("research_block"):
        return {**out, "tekli_gerekce": "bağımsız fiyat veya araştırma yeterli değil"}
    price_at = aware_timestamp(m.get("nesine_captured_utc"))
    if not price_at or not dt.timedelta(0) <= now - price_at <= dt.timedelta(minutes=15):
        return {**out, "tekli_gerekce": "Nesine oranı güncel olarak doğrulanamadı"}
    candidates = [s for s in m.get("selections") or [] if isinstance(s, dict) and fresh_price_export(m, now, s)]
    pick, why = best_pick({**m, "selections": candidates}, note=note, report_candidate=True)
    if not pick:
        return {**out, "tekli_gerekce": why}
    return {**out, "tekli_durum": "aday", "tekli_adi": pick["name"], "tekli_p": pick["fair_prob"],
            "tekli_oran": pick["odds"], "tekli_basa_bas": 1 / pick["odds"],
            "tekli_gerekce": "rapor adayı, kupon veya oynama onayı değil"}


def main() -> None:
    from bahis_aileleri import format_top_five, top_five

    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tarih", default=dt.datetime.now(TSI).date().isoformat())
    args = ap.parse_args()
    d = DAILY / args.tarih
    data = discard_fotmob_snapshot(json.loads((d / "nesine_global.json").read_text(encoding="utf-8")))
    now = dt.datetime.now(TSI)
    ms = sorted(data["matches"], key=lambda m: m["kickoff"])
    notes = AN.load_day(args.tarih, root=DAILY.parent / "arastirma", matches=ms)
    for i, m in enumerate(ms):
        if m["status"] not in ("fiyatlandı", NESINE_ONLY_STATUS):
            continue
        if not fresh_price_export(m, now):
            ms[i] = {**m, "status": "fiyatsız", "price_tier": "fiyatsiz", "en_yuksek_5": [],
                     "stale_price": True}
            continue
        selections = [s for s in m.get("selections") or [] if isinstance(s, dict) and fresh_price_export(m, now, s)]
        # Recompute the presentation if the prepared ranking contained stale offers.
        if selections != (m.get("selections") or []):
            ms[i] = {k: v for k, v in m.items() if k != "en_yuksek_5"} | {"selections": selections}
    real_ms = [m for m in ms if (m.get("price_tier") or classify_price_tier(m["status"], m.get("reference"))) != "ozel_bahis"]
    sharp_ms = [m for m in real_ms if (m.get("price_tier") or classify_price_tier(m["status"], m.get("reference"))) == "keskin"]
    book_ms = [m for m in real_ms if (m.get("price_tier") or classify_price_tier(m["status"], m.get("reference"))) == "global_buro"]
    low = [m for m in real_ms if (m.get("price_tier") or classify_price_tier(m["status"], m.get("reference"))) == "dusuk_guven"]
    no_price = len(real_ms) - len(sharp_ms) - len(book_ms) - len(low)
    n_res = sum(1 for m in real_ms if AN.has_full_research(m, notes.get(str(m.get("code")))))
    n_spec = len(ms) - len(real_ms)
    spec_txt = f" (+{n_spec} haftalık özel bahis)" if n_spec else ""
    lines = [f"# {args.tarih} — günün bütün maçları ({len(real_ms)} maç{spec_txt}, analiz {data['generated_at'][11:16]} TSİ)", "",
             f"Global fiyatlı toplam: **{len(sharp_ms) + len(book_ms)}/{len(real_ms)}** "
             f"(**{len(sharp_ms)}** keskin borsa/Pinnacle/BetInAsia · **{len(book_ms)}** global büro orta güven) · "
             f"düşük güven (yalnız Nesine): **{len(low)}** · fiyatsız: {no_price} · "
             f"canlı araştırma (ESPN + Transfermarkt): **{n_res}** maç.", "",
             "Global referansı bulunamayan maçlar da aşağıda kalır. Yalnız Nesine verisinden üretilen tahminler düşük "
             "güvenlidir. En olası 1X2 yalnız model tahminidir; tekli adayı ayrı değerlendirilir. Tablo kupon değildir.", "",
             "Dünkü sonuçlardan uygulanan dersler: **keskin global** fiyatlı maçlar ile **iki takımı da araştırılmış, "
             "uyarısız ve ≥%62 olasılıklı orta güven global büro** (Marathonbet/1XBET) maçları (+2 puan ek belirsizlik "
             "payıyla) kupona aday olabilir; düşük güvenli (yalnız Nesine) tahminler kupona asla girmez; modelden "
             "türetilen İY/MS ve 2. yarı sonucu bacak olmaz.", "",
             "| Saat | Lig | Maç | Kaynak | 1 / X / 2 | Gol (ev-dep) | 2,5Ü | KG | En olası skorlar (model) | En olası İY/MS | En olası 1X2 (model) | "
             "Uygun tekli adayı (Nesine ≥1,20) veya pas | Ev (form / TM) | Dep (form / TM) | En yüksek 5 aile olasılığı | İY skorları | İki yarı KG | 6+ gol |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in real_ms:
        top = format_top_five(m["en_yuksek_5"] if "en_yuksek_5" in m else top_five(m))
        if m["status"] not in ("fiyatlandı", NESINE_ONLY_STATUS):
            why = "fiyat eski veya doğrulanamadı" if m.get("stale_price") else "fiyat yok"
            lines.append(f"| {m['kickoff'][11:]} | {m['league']} | {m['home']} - {m['away']} | {why} | - | - | - | - | - | - | - | Pas · {why} | {_form(m.get('research'), 'home')} | {_form(m.get('research'), 'away')} | {top} | - | - | - |")
            continue
        sel = valid_prices(m)
        f1x2 = m.get("fair_1x2") or [None] * 3
        dist = m.get("score_dist") or {}
        mkt_sc = {
            s["name"].replace("Skor ", ""): float(s["odds"])
            for s in m.get("selections") or []
            if str(s.get("name", "")).startswith("Skor ") and valid_offered_odds(s.get("odds"))
        }
        raw_ft = valid_score_dist(dist.get("ft"))
        mass = math.fsum(raw_ft.values())
        complete_ft = math.isclose(mass, 1.0, rel_tol=0.0, abs_tol=1e-3)
        # Keep bulletin shortlist probabilities absolute.
        if mass > 1.0 + 1e-3:
            raw_ft = {}
        ranked_ft = rank_macro_coherent_scores(
            raw_ft,
            f1x2=f1x2,
            p_o25=sel.get("2.5 Üst"),
            p_btts=sel.get("KG Var"),
            mu_home=m.get("mu_home"),
            mu_away=m.get("mu_away"),
            market_score_odds=mkt_sc or None,
            ref_ah=m.get("ref_ah"),
            steam_1x2=m.get("steam_1x2"),
        )
        scores = ", ".join(f"{k} %{v * 100:.0f}" for k, v in ranked_ft[:3]) or "-"
        if ranked_ft and not complete_ft:
            scores += " (kısmi dağılım)"
        elif mass > 1.0 + 1e-3:
            scores = "Geçersiz skor dağılımı"
        htft = next(iter((dist.get("htft") or {}).items()), None)
        ht_scores = ", ".join(f"{k} %{v * 100:.0f}" for k, v in list((dist.get("ht") or {}).items())[:3]) or "-"
        special = [f"%{sel[n] * 100:.1f}" if n in sel else "-" for n in ("İki Yarıda KG Var", "6+ Gol")]
        note = notes.get(str(m.get("code")))
        decision = report_decision(m, now, note=note)
        most = (f"{decision['model_ms']} · %{decision['model_ms_p'] * 100:.1f}"
                if decision["model_ms_p"] is not None else "Doğrulanamadı")
        pick_s = (f"{decision['tekli_adi']} · %{decision['tekli_p'] * 100:.1f} · "
                  f"{decision['tekli_oran']:.2f} (başa baş %{decision['tekli_basa_bas'] * 100:.1f})"
                  if decision["tekli_durum"] == "aday" else f"Pas · {decision['tekli_gerekce']}")
        tier = m.get("price_tier") or classify_price_tier(m["status"], m.get("reference"))
        if tier == "dusuk_guven":
            src = "düşük güven"
        elif tier == "global_buro":
            src = f"{m['reference']} [orta]"
        else:
            src = m["reference"].replace(" (football-data)", "").replace(" (borsa)", "")
        warn = []
        if m["mu_home"] + m["mu_away"] > 5:
            warn.append("aşırı gol beklentisi")
        if (m.get("research") or {}).get("flags"):
            warn.append("⚠ " + "; ".join(m["research"]["flags"]))
        lines.append(
            f"| {m['kickoff'][11:]} | {m['league']} | {m['home']} - {m['away']} | {src}{' · ' + ' · '.join(warn) if warn else ''} | "
            + (f"%{f1x2[0] * 100:.0f} / %{f1x2[1] * 100:.0f} / %{f1x2[2] * 100:.0f}" if f1x2[0] is not None else "-")
            + f" | {m['mu_home']:.2f}-{m['mu_away']:.2f} | "
            f"{'%' + format(sel['2.5 Üst'] * 100, '.0f') if '2.5 Üst' in sel else '-'} | "
            f"{'%' + format(sel['KG Var'] * 100, '.0f') if 'KG Var' in sel else '-'} | {scores} | "
            f"{(htft[0] + ' %' + format(htft[1] * 100, '.0f')) if htft else '-'} | {most} | {pick_s} | "
            f"{_form(m.get('research'), 'home')} | {_form(m.get('research'), 'away')} | {top} | {ht_scores} | {special[0]} | {special[1]} |")
    lines += ["", "Ayrıntılı maç dosyaları (her bahis ailesi, araştırma, skor tabloları): "
              f"`reports/daily/{args.tarih}/mac_dosyalari/<Nesine kodu>.md`."]
    (d / "gunluk_analiz.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(ms)} maç -> {(d / 'gunluk_analiz.md').relative_to(DAILY.parents[1])}")


if __name__ == "__main__":
    main()
