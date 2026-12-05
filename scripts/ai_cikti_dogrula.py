#!/usr/bin/env python3
"""Ortak AI çıktı doğrulayıcısı — her AI (Gemini dahil) aynı şemaya ve Ramazan'ın kurallarına uymak zorunda.

Kural onarımı (28 Kas 2026). Denetimde Gemini'nin kendi yazdığı sonuçlar 112 tercihin 17'sinde Nesine ile çelişti ve
kural dışı bacaklar (%48 isabet) kuralına uyanların (%68) çok altında kaldı. Bu betik bir gün klasörünü
(``tahminler/<ai>/<tarih>/``) okur ve şunları denetler:

1. **Ortak şema:** ``kuponlar.csv`` ve ``mac_tahminleri.csv`` ``scripts/ai_tahmin.py`` sütunlarını taşır.
2. **Kendi sonucunu yazma yasak:** sonuç/skor sütunu (``bacak_sonucu``, ``kupon_sonucu``, ``ana_sonuc``, ``ms_skoru`` ...)
   ya da KAZANDI/KAYBETTİ/TUTTU/YATTI hücresi olamaz. Sonuçlar yalnız ortak sonuç defterinden (Nesine) gelir;
   bilinmeyen sonuç "belirsiz"dir, uydurulmaz.
3. **Kupon kuralları (KURALLAR.md):** yeni kayıtlarda CSV, JSON ve kayıtlı mod kararı aynı olmalıdır.
   Eski, mod kanıtı taşımayan CSV'ler banko arşiv biçiminde incelenir; bu kontrol canlı fiyat onayı değildir.

Kullanım::

    python scripts/ai_cikti_dogrula.py --ai geminitahmin --tarih 2026-11-28
    python scripts/ai_cikti_dogrula.py --klasor tahminler/geminitahmin/2026-11-28 --json

Çıkış kodu: 0 = temiz, 1 = ihlal var (o çıktı kullanıcıya önerilmez), 2 = klasör/dosya yok.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
from collections.abc import Iterable, Mapping
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot import settings as S
from quantfoot.coupons.coupon_rules import (
    DEFAULT_MIN_LEGS,
    HARD_MAX_LEGS,
    canonical_name,
    match_in_multiple_coupons_reason,
    portfolio_violations,
    banko_shape_violations,
    weak_ref_banko_reason,
)

# scripts/ai_tahmin.py ile birebir aynı olmalı (tests/test_ai_cikti_dogrula.py denetler)
MATCH_COLS = ["tarih", "saat", "lig", "mac", "nesine_kodu", "olasilik_1", "olasilik_X", "olasilik_2",
              "beklenen_gol_ev", "beklenen_gol_dep", "en_olasi_skor", "ana_secim_pazar", "ana_secim",
              "nesine_oran", "olasilik", "fiyat_kaynagi", "guven", "not", "secim_adi", "en_yuksek_5_olasilik", "kickoff_iso", "analiz_parmak_izi",
              "model_ms_en_olasi", "model_ms_olasilik", "tekli_aday_etiket", "tekli_aday_adi",
              "tekli_aday_olasilik", "tekli_aday_oran", "tekli_aday_basa_bas", "tekli_aday_gerekce"]
COUPON_COLS = ["tarih", "kupon_turu", "kupon", "kupon_no", "kupon_toplam_oran", "kupon_tutma_olasiligi", "saat", "mac",
               "nesine_kodu", "pazar", "secim", "nesine_oran", "olasilik", "secim_adi", "kural_oncesi_olasilik",
               "kickoff_iso", "decision_utc", "odds_observed_at", "odds_source"]
OPTIONAL_QUOTE_COLS = {"kickoff_iso", "decision_utc", "odds_observed_at", "odds_source"}

MIN_LEG_P = 0.70
MIN_ODDS = S.MIN_LEG_ODDS

RESULT_COL = re.compile(r"sonuc|sonuç|skoru|kazand|kaybett|durum|degerlendirme|değerlendirme|result|outcome", re.IGNORECASE)
RESULT_CELL = re.compile(r"\b(KAZANDI|KAYBETT[İI]|TUTTU|YATTI|WON|LOST|İADE)\b", re.IGNORECASE)


def _p(x) -> float | None:
    """Olasılık: 0.74, "0,74" ya da "%74" / "74" kabul edilir."""
    if x is None:
        return None
    s = str(x).strip().replace(",", ".")
    pct = s.startswith("%") or s.endswith("%")
    if pct:
        s = s[1:].strip() if s.startswith("%") else s[:-1].strip()
    try:
        v = float(s)
    except ValueError:
        return None
    if not math.isfinite(v):
        return None
    p = v / 100.0 if pct or v > 1.0 else v
    return p if 0.0 <= p <= 1.0 else None


def _odds(x) -> float | None:
    if x is None or not str(x).strip():
        return None
    try:
        v = float(str(x).strip().replace(",", "."))
        return v if math.isfinite(v) else None
    except ValueError:
        return None


def leg_rule_issues(name: str, odds: float | None, p: float | None, *, league: str | None = None) -> list[str]:
    """Tek bacağın Ramazan kurallarına aykırılıkları (boş liste = uygun)."""
    issues: list[str] = []
    raw = (name or "").strip()
    if not raw:
        return ["seçim adı yok"]
    from quantfoot.coupons.pazar_politikasi import policy_reason
    valid_p = p is not None and math.isfinite(p) and 0.0 <= p <= 1.0
    pol = policy_reason(canonical_name(raw) or raw, p if valid_p else None, league, banko=True)
    if pol:
        issues.append(pol)
    if odds is None or not math.isfinite(odds):
        issues.append("oran yok veya geçersiz")
    elif odds < MIN_ODDS - 1e-9:
        issues.append(f"oran {odds:.2f} < {MIN_ODDS:.2f}")
    if not valid_p:
        issues.append("olasılık yok veya geçersiz (P sonlu ve 0–1 aralığında olmalı)")
    elif p < MIN_LEG_P - 1e-9:
        issues.append(f"P %{100 * p:.1f} < %70")
    return list(dict.fromkeys(issues))


def removed_pick_errors(rows: list[Mapping[str, str]]) -> list[str]:
    """Eski çıktı sözleşmesiyle uyumlu pazar yasağı denetimi."""
    from quantfoot.coupons.pazar_politikasi import user_removed_reason
    out = []
    for r in rows:
        for col in ("secim_adi", "ana_secim"):
            name = (r.get(col) or "").strip()
            if col == "ana_secim" and (r.get("ana_secim_pazar") or "").strip():
                name = name if user_removed_reason(name) else f"{r.get('ana_secim_pazar', '')} {name}"
            why = user_removed_reason(name) if name else None
            if why:
                out.append(f"mac_tahminleri.csv: {r.get('mac', '?')} ana seçim kaldırılan pazar ({why})")
                break
    return out


def check_schema(fieldnames: Iterable[str] | None, required: list[str], label: str) -> list[str]:
    fields = list(fieldnames or [])
    out: list[str] = []
    missing = [c for c in required if c not in fields]
    if missing:
        out.append(f"{label}: ortak şemada olan sütun eksik: {', '.join(missing)}")
    res_cols = [c for c in fields if RESULT_COL.search(c or "")]
    if res_cols:
        out.append(f"{label}: kendi sonucunu yazma yasak — sonuç/skor sütunu var: {', '.join(res_cols)}")
    return out


def check_result_cells(rows: list[Mapping[str, str]], label: str) -> list[str]:
    hits = 0
    for r in rows:
        for v in r.values():
            if isinstance(v, str) and RESULT_CELL.search(v):
                hits += 1
    return [f"{label}: kendi sonucunu yazma yasak — {hits} hücrede KAZANDI/KAYBETTİ benzeri sonuç var"] if hits else []


def audit_coupon_rows(rows: list[Mapping[str, str]], *, six_leg_stems: set[str] | None = None,
                      metadata_by_stem: dict[str, dict] | None = None) -> list[dict]:
    coupons: dict[str, list[Mapping[str, str]]] = {}
    for r in rows:
        cid = f"{r.get('kupon') or r.get('kupon_id') or ''}#{r.get('kupon_no') or ''}"
        coupons.setdefault(cid, []).append(r)
    out = []
    for cid, legs in coupons.items():
        issues: list[str] = []
        n = len(legs)
        matches = [str(x.get("nesine_kodu") or x.get("mac_no") or x.get("mac") or "") for x in legs]
        if len(set(matches)) < len(matches):
            issues.append("aynı maçtan birden çok bacak")
        stem = legs[0].get("kupon") or legs[0].get("kupon_id") or ""
        metadata = (metadata_by_stem or {}).get(stem, {})
        from kupon_kayit_denetimi import audit_saved_coupon
        saved_audit = audit_saved_coupon(legs, metadata, six_leg=stem in (six_leg_stems or set()))
        total = 1.0
        p_total = 1.0
        for leg in legs if saved_audit is None else ():
            name = (leg.get("secim_adi") or leg.get("secim") or leg.get("tercih") or "").strip()
            odds = _odds(leg.get("nesine_oran") or leg.get("oran"))
            p = _p(leg.get("olasilik") or leg.get("kural_oncesi_olasilik"))
            before = _p(leg.get("kural_oncesi_olasilik"))
            if str(leg.get("kural_oncesi_olasilik") or "").strip():
                if before is None or before < MIN_LEG_P - 1e-9:
                    issues.append(f"{leg.get('mac', '?')} — {name}: banko kural öncesi olasılığı yetersiz veya geçersiz")
                elif p is not None and p - before > 0.00005 + 1e-9:
                    issues.append(f"{leg.get('mac', '?')} — {name}: yazılan olasılık kural öncesi değerini aşıyor")
            for x in leg_rule_issues(name, odds, p, league=(leg.get("lig") or "").strip() or None):
                issues.append(f"{leg.get('mac', '?')} — {name}: {x}")
            total *= odds or 1.0
            p_total *= p if p is not None else 0.0
        if saved_audit is None:
            if any(r.get("decision_utc") or r.get("odds_source") == "nesine_bulletin" for r in legs):
                issues.append("maç öncesi yayımlanan CSV için kupon JSON ve mod kanıtı gerekli")
            issues.extend(banko_shape_violations(n, total, six_leg_approved=stem in (six_leg_stems or set())))
            from kupon_dosyalari import recorded_floor_violations
            issues.extend(recorded_floor_violations(metadata, total,
                                                   [_odds(r.get("nesine_oran") or r.get("oran")) or 0.0 for r in legs]))
        else:
            issues.extend(saved_audit["issues"])
            total, p_total = saved_audit["total_odds"], saved_audit["p_win"]
        port_legs = []
        for leg in legs:
            port_legs.append({
                "code": leg.get("nesine_kodu") or leg.get("mac_no") or "",
                "match": leg.get("mac") or "",
                "name": (leg.get("secim_adi") or leg.get("secim") or "").strip(),
                "p": _p(leg.get("olasilik") or leg.get("kural_oncesi_olasilik")),
                "kickoff": leg.get("saat") or "",
                "league": leg.get("lig") or "",
                "reference": leg.get("fiyat_kaynagi") or "",
            })
        for x in portfolio_violations(port_legs) if saved_audit is None else ():
            issues.append(x)
        for leg in port_legs if saved_audit is None else ():
            wr = weak_ref_banko_reason(leg.get("league"), leg.get("reference"))
            if wr:
                issues.append(f"{leg.get('match') or '?'} — {leg.get('name')}: {wr}")
        out.append({"kupon": cid, "bacak": n, "toplam_oran": round(total, 2),
                    "tutma_olasiligi": round(p_total, 4), "ihlaller": issues, "_port": port_legs})
    # banko: aynı maç birden çok kuponda
    multi = match_in_multiple_coupons_reason([c["_port"] for c in out], max_n=S.BANKO_MAX_COUPONS_PER_MATCH)
    if multi:
        out[0]["ihlaller"].append(multi)
    for c in out:
        c.pop("_port", None)
    return out


def _read(path: Path) -> tuple[list[str] | None, list[dict]]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        rd = csv.DictReader(fh)
        return rd.fieldnames, list(rd)


def validate_dir(day: Path, *, prospective: dict[Path, dict] | None = None) -> dict:
    errors: list[str] = []
    coupons: list[dict] = []
    kp, mp = day / "kuponlar.csv", day / "mac_tahminleri.csv"
    if prospective is None and not kp.exists() and not mp.exists():
        return {"klasor": str(day), "ok": False, "hatalar": ["kuponlar.csv / mac_tahminleri.csv yok"], "kuponlar": [],
                "eksik": True}
    match_meta = {}
    if mp.exists():
        f, rows = _read(mp)
        for row in rows:
            code = row.get("nesine_kodu")
            if code and code not in match_meta:
                match_meta[code] = row
        errors += check_schema(f, [c for c in MATCH_COLS if c not in {"kickoff_iso", "analiz_parmak_izi"}
                                     and not c.startswith(("model_ms_", "tekli_aday_"))], "mac_tahminleri.csv") + check_result_cells(rows, "mac_tahminleri.csv")
        errors += removed_pick_errors(rows)
    if kp.exists() or prospective is not None:
        if prospective is None:
            f, rows = _read(kp)
        else:
            from ai_tahmin import coupon_rows
            # Use the same packet-to-CSV builder as the actual publication.
            f, rows = COUPON_COLS, coupon_rows(day.name, day.parent, packets=prospective)
        errors += check_schema(f, [c for c in COUPON_COLS if c not in OPTIONAL_QUOTE_COLS], "kuponlar.csv") + check_result_cells(rows, "kuponlar.csv")
        rows = [{**row, **{key: row.get(key) or match_meta.get(row.get("nesine_kodu"), {}).get(key)
                           for key in ("lig", "fiyat_kaynagi")}} for row in rows]
        from kupon_dosyalari import coupon_metadata, six_leg_exception
        stems = {r.get("kupon", "") for r in rows}
        if prospective is None:
            metadata = {stem: coupon_metadata(day, stem) for stem in stems}
            six = {stem for stem in stems if six_leg_exception(day, stem)}
        else:
            metadata = {path.stem: obj for path, obj in prospective.items()}
            six = {stem for stem, obj in metadata.items() if obj.get("mode") == "banko"
                   and isinstance(reason := obj.get("six_leg_reason"), str) and reason.strip()}
        coupons = audit_coupon_rows(rows, six_leg_stems=six, metadata_by_stem=metadata)
    ok = not errors and all(not c["ihlaller"] for c in coupons)
    return {"klasor": str(day), "ok": ok, "hatalar": errors, "kuponlar": coupons, "eksik": False}


def to_markdown(rep: dict) -> str:
    lines = [f"# AI çıktı doğrulaması — {rep['klasor']}", "", "Kurallar: KURALLAR.md. Durum: "
             + ("**TEMİZ**" if rep["ok"] else "**İHLAL VAR — önerilmez**"), ""]
    lines += [f"- ⚠ {e}" for e in rep["hatalar"]]
    for c in rep["kuponlar"]:
        lines.append(f"## {c['kupon']} — {'UYGUN' if not c['ihlaller'] else 'KURAL DIŞI'}")
        lines.append(f"- {c['bacak']} bacak, toplam oran {c['toplam_oran']:.2f}, tutma olasılığı %{100 * c['tutma_olasiligi']:.1f}")
        lines += [f"- ⚠ {x}" for x in c["ihlaller"]]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ai")
    ap.add_argument("--tarih")
    ap.add_argument("--klasor")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.klasor:
        day = Path(a.klasor)
    elif a.ai and a.tarih:
        day = ROOT / "tahminler" / a.ai / a.tarih
    else:
        ap.error("--klasor ya da --ai ve --tarih gerekli")
    if not day.is_dir():
        print(f"Klasör yok: {day}")
        return 2
    rep = validate_dir(day)
    print(json.dumps(rep, ensure_ascii=False, indent=2) if a.json else to_markdown(rep))
    if rep.get("eksik"):
        return 2
    return 0 if rep["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
