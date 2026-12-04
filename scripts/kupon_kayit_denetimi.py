"""Shared audit of generated coupon JSON versus its CSV export, without live approval."""
from __future__ import annotations

import datetime as dt
import math

TSI = dt.timezone(dt.timedelta(hours=3))

from kupon_dosyalari import recorded_floor_violations
from quantfoot.coupons.coupon_rules import banko_shape_violations, leg_decision, portfolio_violations
from quantfoot.strategy import kupon_modu as KM
from quantfoot.evaluation.forecast_timing import aware_timestamp


def _num(value):
    try:
        n = float(str(value).replace(",", "."))
    except (TypeError, ValueError, OverflowError):
        return None
    return n if math.isfinite(n) else None


def _rounded_match(got, expected, digits):
    value = _num(expected)
    return value is not None and _num(got) == float(f"{value:.{digits}f}")


def audit_saved_coupon(rows, metadata, *, six_leg=False):
    """Return None for a legacy CSV, otherwise validate against the recorded mode and rerun its guard."""
    if not metadata or not ("decision_utc" in metadata or ("mode" in metadata and "coupons" in metadata)):
        return None
    mode = metadata.get("mode")
    issues = []
    result = {"mode": mode, "issues": issues, "total_odds": 0.0, "p_win": 0.0}
    if mode not in KM.MODES:
        issues.append("kupon modu JSON kaydında doğrulanamadı")
        return result
    saved = metadata.get("coupons")
    try:
        no = int(str(rows[0].get("kupon_no")))
        if no < 1 or not isinstance(saved, list):
            raise ValueError
        coupon = saved[no - 1]
        original = coupon["legs"]
        if not isinstance(original, list) or not original or len(rows) != len(original):
            raise ValueError
    except (IndexError, KeyError, ValueError, TypeError):
        issues.append("kupon numarası veya bacak sayısı JSON ve CSV arasında doğrulanamadı")
        return result
    if any(not isinstance(leg, dict) for leg in original):
        issues.append("JSON bacak kaydı geçersiz")
        return result
    by_code = {str(leg.get("code")): leg for leg in original}
    csv_codes = [str(row.get("nesine_kodu") or row.get("mac_no") or "") for row in rows]
    if (len(by_code) != len(original) or len(set(csv_codes)) != len(rows)
            or set(csv_codes) != set(by_code) or not all(k.isascii() and k.isdecimal() for k in by_code)):
        issues.append("maç kimliği JSON ve CSV arasında benzersiz değil veya eşleşmedi")
        return result
    floor = metadata.get("hard_min_probability")
    if floor is not None and (type(floor) not in (int, float) or not math.isfinite(floor) or not 0 <= floor <= 1):
        issues.append("talep edilen olasılık tabanı geçersiz")
        return result
    # Historic records may have neither decision nor quote evidence. Once either
    # artifact provides any live quote field, verify the complete timeline for
    # every leg; agreement between the artifacts is not proof of chronology.
    quote_fields = ("odds_source", "odds_observed_at")
    modern = ("decision_utc" in metadata
              or any(any(leg.get(key) for key in quote_fields) for leg in original)
              or any(any(row.get(key) for key in (*quote_fields, "decision_utc")) for row in rows))
    decision = aware_timestamp(metadata.get("decision_utc")) if modern else None
    for code, row in zip(csv_codes, rows):
        leg = by_code[code]
        name = str(row.get("secim_adi") or row.get("secim") or "").strip()
        final_p = _num(leg.get("p"))
        price = _num(leg.get("odds"))
        if (not name or name != leg.get("name") or type(leg.get("odds")) not in (int, float)
                or price is None or price <= 1
                or _num(row.get("nesine_oran") or row.get("oran")) != price):
            issues.append(f"{code}: seçim veya oran JSON ve CSV arasında eşleşmedi")
        if (type(leg.get("p")) not in (int, float) or final_p is None or not 0 <= final_p <= 1
                or not _rounded_match(row.get("olasilik"), final_p, 4)):
            issues.append(f"{code}: yazılan olasılık JSON ile eşleşmedi")
        if floor is not None and final_p is not None and final_p + 1e-12 < floor:
            issues.append(f"{code}: talep edilen olasılık tabanı karşılanmadı")
        expected_clocks = {k: leg.get(k) for k in ("kickoff_iso", "odds_observed_at", "odds_source")}
        expected_clocks["decision_utc"] = metadata.get("decision_utc")
        if any((row.get(k) or None) != (v or None) for k, v in expected_clocks.items()):
            issues.append(f"{code}: zaman veya fiyat kaynağı JSON ve CSV arasında eşleşmedi")
        if modern:
            observed = aware_timestamp(leg.get("odds_observed_at"))
            kickoff = aware_timestamp(leg.get("kickoff_iso"))
            expected_display = (("mac", leg.get("match")), ("pazar", leg.get("market")),
                                ("secim", leg.get("selection")))
            for field, value in expected_display:
                if not isinstance(value, str) or not value.strip() or str(row.get(field, "")) != value:
                    issues.append(f"{code}: gösterilen {field} JSON ile eşleşmedi")
            if kickoff is not None:
                local = kickoff.astimezone(TSI)
                date, clock = local.date().isoformat(), local.strftime("%H:%M")
                if (leg.get("kickoff") != f"{date} {clock}"
                        or row.get("tarih") != date or row.get("saat") != clock):
                    issues.append(f"{code}: gösterilen maç takvim günü veya saat kaydedilen başlangıçla eşleşmedi")
            if leg.get("odds_source") != "nesine_bulletin":
                issues.append(f"{code}: canlı fiyat kaynağı Nesine bülteni olarak doğrulanamadı")
            if decision is None or observed is None or kickoff is None or not observed <= decision < kickoff:
                issues.append(f"{code}: fiyat gözlemi ≤ seçim kararı < maç başlangıcı doğrulanamadı")
        before = _num(leg.get("p_before_rules"))
        csv_before = row.get("kural_oncesi_olasilik")
        if mode == "banko":
            if before is None or not 0 <= before <= 1 or before != _num(csv_before):
                issues.append(f"{code}: banko kural öncesi olasılığı doğrulanamadı")
            else:
                leg_check = leg_decision({**leg, "p": before})
                if not leg_check.ok:
                    issues.extend(f"{code}: {reason}" for reason in leg_check.reasons)
                if final_p is None or leg_check.p_cal is None or abs(final_p - leg_check.p_cal) > 1e-9:
                    issues.append(f"{code}: kaydedilen banko olasılığı yeniden hesaplanan değerle eşleşmedi")
        elif csv_before not in (None, "") and (before is None or _num(csv_before) != before):
            issues.append(f"{code}: kural öncesi olasılık JSON ile eşleşmedi")
    if issues:
        return result
    try:
        guard = KM.guard_legs(original, mode, at_selection=True)
    except (KeyError, TypeError, ValueError, OverflowError):
        issues.append("kuponun mod denetimi için geçersiz bacak kaydı")
        return result
    issues.extend(guard.errors)
    if mode == "banko":
        issues.extend(banko_shape_violations(len(original), guard.total_odds, six_leg_approved=six_leg))
        issues.extend(portfolio_violations(original))
    issues.extend(recorded_floor_violations(metadata, guard.total_odds, [float(leg["odds"]) for leg in original]))
    saved_guard = coupon.get("guard")
    if (not isinstance(saved_guard, dict) or saved_guard.get("mode") != mode or saved_guard.get("ok") is not True
            or not _rounded_match(saved_guard.get("p_win"), guard.p_win, 4)
            or not _rounded_match(saved_guard.get("total_odds"), guard.total_odds, 2)
            or not _rounded_match(coupon.get("nesine_odds"), guard.total_odds, 2)
            or (published := _num(coupon.get("probability"))) is None or abs(published - guard.p_win) > 1e-9):
        issues.append("son kupon olasılığı veya oranı yeniden hesaplanan mod kararıyla eşleşmedi")
    for row in rows:
        if not _rounded_match(row.get("kupon_tutma_olasiligi"), guard.p_win, 4):
            issues.append("CSV toplam tutma olasılığı son kupon kararıyla eşleşmedi")
            break
    for row in rows:
        if not _rounded_match(row.get("kupon_toplam_oran"), guard.total_odds, 2):
            issues.append("CSV toplam oranı son kupon kararıyla eşleşmedi")
            break
    result.update(total_odds=guard.total_odds, p_win=guard.p_win)
    return result
