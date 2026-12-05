import datetime as dt

import pytest

import ai_tahmin as ai
import gunluk_analiz as ga

NOW = dt.datetime(2026, 12, 5, 10, tzinfo=dt.timezone.utc)
KO = NOW + dt.timedelta(hours=2)


def selection(name, p, odds):
    return {"name": name, "market": "test", "selection": name, "fair_prob": p,
            "odds": odds, "direct": True, "ev": p * odds - 1}


def match(*selections, **extra):
    return {"status": "fiyatlandı", "price_tier": "keskin", "reference": "Smarkets (borsa)",
            "code": 42, "home": "North", "away": "South", "league": "L",
            "fair_1x2": [.60, .20, .20], "kickoff_iso": KO.isoformat(),
            "kickoff": KO.strftime("%Y-%m-%d %H:%M"),
            "nesine_captured_utc": (NOW - dt.timedelta(minutes=4)).isoformat(),
            "selections": list(selections), **extra}


@pytest.fixture(autouse=True)
def isolated_calibration(monkeypatch):
    monkeypatch.setattr(ga, "load_market_calibration", lambda: {})
    monkeypatch.setattr(ga, "calibrate_market_probability", lambda name, p, *a, **k: p)
    monkeypatch.setattr(ga, "fresh_price_export", lambda *a: True)
    monkeypatch.setattr(ai, "fresh_price_export", lambda *a: True)
    # The fixture deliberately has no stored personal research notes.
    monkeypatch.setattr(ga.AN, "load_day", lambda *a, **k: {})


def test_forecast_remains_visible_when_price_fails_break_even():
    m = match(selection("MS 1", .75, 1.30))
    assert ga.best_pick(m)[0]["name"] == "MS 1"  # preserve the old analysis output
    decision = ga.report_decision(m, NOW)
    assert decision["model_ms"] == "1" and decision["model_ms_p"] == .60
    assert decision["tekli_durum"] == "pas" and decision["tekli_adi"] == ""


def test_new_candidate_uses_the_highest_probability_one_that_passes():
    m = match(selection("MS 1", .75, 1.30), selection("KG Var", .65, 1.65),
              selection("2.5 Alt", .70, 1.45))
    row, = ai.match_rows("2026-12-05", [m], now=NOW)
    assert row["model_ms_en_olasi"] == "1"
    assert row["model_ms_olasilik"] == "0.6000"
    assert row["tekli_aday_adi"] == "2.5 Alt" and row["tekli_aday_etiket"] == "aday"
    assert row["tekli_aday_oran"] == 1.45 and row["tekli_aday_basa_bas"] == "0.6897"
    assert set(row) == set(ai.MATCH_COLS)


@pytest.mark.parametrize("changes", [
    {"nesine_captured_utc": (NOW - dt.timedelta(minutes=16)).isoformat()},
    {"nesine_captured_utc": (NOW + dt.timedelta(seconds=1)).isoformat()},
    {"kickoff_iso": NOW.isoformat()},
    {"research_block": True},
])
def test_report_does_not_offer_stale_or_unverified_candidate(changes):
    decision = ga.report_decision(match(selection("2.5 Alt", .90, 1.20)) | changes, NOW)
    assert decision["tekli_durum"] == "pas" and not decision["tekli_adi"]


def test_no_after_kickoff_backfill_on_older_export():
    m = match(selection("2.5 Alt", .90, 1.20))
    old = {"mac": "North - South", "nesine_kodu": "42", "kickoff_iso": KO.isoformat(),
           "en_olasi_skor": "0-0 (0.120)"}
    row, = ai.match_rows("2026-12-05", [m], frozen={"42": old}, now=KO)
    assert "tekli_aday_adi" not in row and row["en_olasi_skor"] == old["en_olasi_skor"]


def test_report_keeps_tied_outcomes_and_rejects_sub_floor_price():
    m = match(selection("2.5 Alt", .90, 1.19), fair_1x2=[.4, .4, .2])
    decision = ga.report_decision(m, NOW)
    assert decision["model_ms"] == "1 / X" and decision["model_ms_p"] == .4
    assert decision["tekli_durum"] == "pas"


def test_markdown_labels_model_and_pass_separately(tmp_path, monkeypatch):
    import json
    import sys

    day = dt.date(2026, 12, 5).isoformat()
    folder = tmp_path / "reports" / "daily" / day
    folder.mkdir(parents=True)
    m = match(selection("MS 1", .75, 1.30), mu_home=1.5, mu_away=1.0)
    no_price = {**m, "code": 43, "status": "fiyatsız", "price_tier": "fiyatsiz", "selections": []}
    (folder / "nesine_global.json").write_text(json.dumps({"generated_at": NOW.isoformat(),
                                                            "matches": [m, no_price]}))
    monkeypatch.setattr(ga, "DAILY", folder.parent)
    monkeypatch.setattr(sys, "argv", ["gunluk_analiz.py", "--tarih", day])
    ga.main()
    lines = (folder / "gunluk_analiz.md").read_text(encoding="utf-8").splitlines()
    rows = [line for line in lines if line.startswith("|")]
    assert "En olası 1X2 (model)" in rows[0]
    assert "Uygun tekli adayı" in rows[0]
    assert all(row.count("|") == rows[0].count("|") for row in rows)
    assert "1 · %60.0" in rows[2] and "Pas ·" in rows[2]


def test_report_candidate_keeps_existing_research_veto(monkeypatch):
    monkeypatch.setattr(ga.AN, "apply_note_to_match", lambda *a: None)
    monkeypatch.setattr(ga.AN, "matches_fixture", lambda *a: True)
    monkeypatch.setattr(ga.AN, "leg_verdict", lambda *a: {"durum": "veto"})
    decision = ga.report_decision(match(selection("2.5 Alt", .80, 1.40)), NOW, note={"sample": True})
    assert decision["model_ms"] == "1"
    assert decision["tekli_durum"] == "pas" and not decision["tekli_adi"]
