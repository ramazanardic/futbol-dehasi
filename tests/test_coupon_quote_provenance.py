import datetime as dt
import json

import pytest

import ai_tahmin
import nesine_kupon as nk
from ai_history_audit import _quoted_price_timing
from quantfoot.data.nesine import NesineEvent, NesineSelection


def test_double_read_timestamps_the_actual_low_price_per_leg(monkeypatch):
    t1 = dt.datetime(2026, 12, 3, 20, 58, tzinfo=dt.timezone.utc)
    t2 = t1 + dt.timedelta(seconds=5)
    kickoff = t2 + dt.timedelta(hours=2)
    clocks = iter([t1, t2])
    snapshots = iter([(1.40, 1.60, 1.50), (1.55, 1.45, 1.50)])

    def events(prices):
        return [NesineEvent(i, "Ev", "Dep", kickoff, 1,
                            [NesineSelection(1, "Maç Sonucu", "1", "MS 1", price)])
                for i, price in enumerate(prices, 1)]

    monkeypatch.setattr(nk, "fetch_bulletin", lambda: events(next(snapshots)))
    monkeypatch.setattr(nk, "parse_bulletin", lambda payload: payload)
    monkeypatch.setattr(nk, "_utc_now", lambda: next(clocks), raising=False)
    odds, flicker = nk.read_bulletin_odds(gap_s=0)
    legs = [dict(code=i, key="1|MS 1|0", odds=p, match="Ev - Dep", selection="1")
            for i, p in enumerate((1.40, 1.45, 1.50), 1)]
    nk.recheck_odds([{"legs": legs}], odds, flicker)
    assert [x.get("odds_observed_at") for x in legs] == [t1.isoformat(), t2.isoformat(), t1.isoformat()]
    assert all(x["odds_source"] == "nesine_bulletin" for x in legs)


def test_recheck_without_evidence_clears_previous_price_timestamp():
    leg = dict(code=1, key="side", match="A - B", selection="1", odds=1.4,
               odds_observed_at="2026-12-03T20:00:00+00:00", odds_source="nesine_bulletin")
    nk.recheck_odds([{"legs": [leg]}], {1: {"side": 1.42}})
    assert leg["odds"] == 1.42
    assert "odds_observed_at" not in leg and "odds_source" not in leg


def test_csv_carries_provenance_and_never_infers_old_clock(tmp_path):
    day = tmp_path / "2026-12-03"
    day.mkdir()
    new_leg = dict(kickoff="2026-12-04 00:15", kickoff_iso="2026-12-03T21:15:00+00:00",
                   match="Ev - Dep", code=1, market="Maç Sonucu", selection="1", odds=1.4, p=.8,
                   odds_observed_at="2026-12-03T20:58:00+00:00", odds_source="nesine_bulletin")
    old_leg = {k: v for k, v in new_leg.items() if k not in ("kickoff_iso", "odds_observed_at", "odds_source")}
    for target, leg, meta in ((2, new_leg, {"decision_utc": "2026-12-03T20:59:00+00:00"}),
                              (3, old_leg, {"created": "2026-12-03T23:59:00+03:00"})):
        (day / f"kupon_{target}x_2359.json").write_text(json.dumps(
            {**meta, "coupons": [{"legs": [leg], "nesine_odds": 1.4, "probability": .8,
                                  "odds_checked_at": "23:59:00"}]}))
    new, old = ai_tahmin.coupon_rows(day.name, tmp_path)
    assert new["tarih"] == "2026-12-04"
    assert new.get("kickoff_iso") == new_leg["kickoff_iso"]
    assert new.get("odds_observed_at") == new_leg["odds_observed_at"]
    assert new.get("odds_source") == "nesine_bulletin"
    assert new.get("decision_utc") == "2026-12-03T20:59:00+00:00"
    assert _quoted_price_timing(new, day.name) == "prematch"
    assert not old.get("decision_utc") and not old.get("odds_observed_at")
    ai_tahmin._write(day / "kuponlar.csv", ai_tahmin.COUPON_COLS, [new, old])
    assert ai_tahmin._read(day / "kuponlar.csv")[0]["odds_observed_at"] == new_leg["odds_observed_at"]


@pytest.mark.parametrize("observed", ["2026-12-03T21:05:00+00:00", "2026-12-03T20:58:00"])
def test_archive_refuses_ambiguous_or_post_decision_new_quote(observed):
    row = dict(kickoff_iso="2026-12-03T21:15:00+00:00", odds_observed_at=observed,
               odds_source="nesine_bulletin", decision_utc="2026-12-03T20:59:00+00:00")
    assert _quoted_price_timing(row, "2026-12-03") == "unknown"


def test_daily_audit_rejects_a_changed_csv_quote_timestamp():
    from gunluk_tahmin import audit_coupons

    tz = dt.timezone.utc
    decision = dt.datetime(2026, 12, 3, 20, 59, tzinfo=tz)
    kickoff = decision + dt.timedelta(hours=2)
    observed = decision - dt.timedelta(seconds=5)
    rows = [dict(kupon="kupon_test", kupon_no="1", nesine_kodu=str(i), mac=f"Maç {i}",
                 secim_adi="MS 1", nesine_oran="1.45", olasilik=".82",
                 kickoff_iso=kickoff.isoformat(), decision_utc=decision.isoformat(),
                 odds_observed_at=observed.isoformat(), odds_source="nesine_bulletin") for i in (1, 2)]
    saved = {("kupon_test", "1", str(i), "MS 1"):
             dict(kickoff=kickoff.isoformat(), code=i, key="s", odds=1.45,
                  **{k: rows[i-1][k] for k in ("kickoff_iso", "decision_utc", "odds_observed_at", "odds_source")})
             for i in (1, 2)}
    args = dict(live_legs=saved, live_odds={i: {"s": 1.45} for i in (1, 2)}, now=decision)
    assert audit_coupons(rows, **args)["ok"]
    altered = [rows[0] | {"odds_observed_at": (observed - dt.timedelta(seconds=1)).isoformat()}, rows[1]]
    checked = audit_coupons(altered, **args)
    assert not checked["ok"]
    assert any("Maç 1" in msg and "oran kaydı" in msg for msg in checked["coupons"][0]["ihlaller"])
