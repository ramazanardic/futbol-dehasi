import datetime as dt

import pytest

from test_audit_live_price_integrity import NOW, day, leg
from nesine_kupon import BulletinOdds, BulletinQuote, teams_from_match


@pytest.mark.parametrize("case", ["valid", "changed_fixture", "missing_evidence", "changed_p", "bare_map"])
def test_live_daily_audit_requires_same_fixture_and_consistent_saved_evidence(case, monkeypatch):
    monkeypatch.setattr("nesine_kupon.price_age_hours", lambda *a: 0.1)
    rows = [leg(1), leg(2)]
    live = BulletinOdds()
    saved = {}
    ko = NOW + dt.timedelta(hours=1)
    observed = NOW - dt.timedelta(minutes=5)
    for row in rows:
        code = int(row["nesine_kodu"])
        row["mac"] = f"Ev{code} - Dep{code}"
        evidence = {"kickoff_iso": ko.isoformat(), "decision_utc": NOW.isoformat(),
                    "odds_observed_at": observed.isoformat(), "odds_source": "nesine_bulletin"}
        row.update(evidence, kural_oncesi_olasilik=".8")
        entry = dict(evidence, code=code, key="1|MS 1|0", kickoff=ko.isoformat(),
                     odds=1.3, p_before_rules=.8, p=.8)
        if code == 1 and case == "missing_evidence":
            for field in evidence:
                entry.pop(field)
                row.pop(field)
        if code == 1 and case == "changed_p":
            row["kural_oncesi_olasilik"] = ".90"
        saved[row["kupon"], "1", str(code), row["secim_adi"]] = entry
        live[code] = {"1|MS 1|0": 1.3}
        current_ko = ko + dt.timedelta(hours=1) if code == 1 and case == "changed_fixture" else ko
        live.quotes[code, "1|MS 1|0"] = BulletinQuote(1.3, NOW, current_ko, teams_from_match(row["mac"]))
    result = day.audit_coupons(rows, live_legs=saved, live_odds=dict(live) if case == "bare_map" else live,
                               now=NOW, require_ref_age=True)
    assert result["ok"] is (case == "valid"), result
