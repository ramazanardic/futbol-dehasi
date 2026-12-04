import datetime as dt
import sys

import pytest

from test_coupon_mode_parity import STEM, saved_case, verdicts
from nesine_kupon import BulletinOdds, BulletinQuote, teams_from_match
from gunluk_tahmin import audit_coupons


NOW = dt.datetime(2026, 12, 4, 6, 0, tzinfo=dt.timezone.utc)


def make_modern(mode="banko"):
    rows, meta = saved_case(mode)
    meta[STEM]["decision_utc"] = NOW.isoformat()
    ko = NOW + dt.timedelta(hours=2)
    at = NOW - dt.timedelta(minutes=1)
    live, saved = BulletinOdds(), {}
    for row, leg in zip(rows, meta[STEM]["coupons"][0]["legs"]):
        evidence = dict(kickoff_iso=ko.isoformat(), odds_source="nesine_bulletin", odds_observed_at=at.isoformat())
        market = "İlk Yarı / Maç Sonucu" if mode == "yuksek_oran" else "Maç Sonucu"
        selection = "1/1" if mode == "yuksek_oran" else "1"
        leg.update(evidence, market=market, selection=selection, kickoff="2026-12-04 11:00",
                   ref_fetched_utc=at.isoformat(), key=f"1|{leg['name']}|0")
        row.update(evidence, decision_utc=NOW.isoformat(), tarih="2026-12-04", saat="11:00",
                   pazar=market, secim=selection)
        saved[STEM,"1",str(leg["code"]),leg["name"]] = {**leg,"decision_utc":NOW.isoformat()}
        live[leg["code"]] = {leg["key"]:leg["odds"]}
        live.quotes[leg["code"],leg["key"]] = BulletinQuote(leg["odds"],at,ko,teams_from_match(leg["match"]))
    return rows, meta, saved, live


@pytest.mark.parametrize("mode", ["banko", "risk", "yuksek_oran"])
@pytest.mark.parametrize("field", ["mac", "pazar", "secim", "tarih", "saat"])
def test_modern_offline_audits_reject_a_changed_display_field(mode, field):
    rows, meta, _, _ = make_modern(mode)
    assert all(not r["ihlaller"] for r in verdicts(rows, meta))
    rows[0][field] = "yanlış veri"
    assert all(r["ihlaller"] for r in verdicts(rows, meta))


@pytest.mark.parametrize("new_key", ["1|MS 2|0", "1|MS 1|1", "malformed"])
def test_live_audit_never_uses_prices_of_another_selection(new_key):
    rows, meta, saved, live = make_modern()
    assert audit_coupons(rows, metadata_by_stem=meta, live_legs=saved, live_odds=live, now=NOW, require_ref_age=True)["ok"]
    for entry in saved.values():
        code, old = entry["code"], entry["key"]
        live[code][new_key] = live[code].pop(old)
        live.quotes[code,new_key] = live.quotes.pop((code,old))
        entry["key"] = new_key
    assert not audit_coupons(rows, metadata_by_stem=meta, live_legs=saved, live_odds=live, now=NOW, require_ref_age=True)["ok"]


@pytest.mark.parametrize("floor", [None, "1.90"])
def test_safe_wrapper_passes_an_explicit_minimum_without_raising_coupon_default(floor, monkeypatch):
    import kupon_kur as safe
    received = []
    argv = ["kupon_kur.py", "--hedef", "5"] + (["--min-oran", floor] if floor else [])
    monkeypatch.setattr(sys, "argv", argv)
    monkeypatch.setattr(safe.af, "day_fixtures", lambda *_: [])
    monkeypatch.setattr(safe, "simulation_verdicts", lambda *_: {})
    monkeypatch.setattr(safe, "weak_legs_allowed", lambda: True)
    monkeypatch.setattr(safe.nesine_kupon, "main", lambda opts, **_: received.extend(opts))
    safe.main()
    if floor:
        assert float(received[received.index("--min-oran")+1]) == 1.9
    else:
        assert "--min-oran" not in received
