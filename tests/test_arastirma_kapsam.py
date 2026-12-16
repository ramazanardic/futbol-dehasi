"""Read-only research coverage guardrails."""

import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import arastirma_kapsam as A  # noqa: E402


def test_audit_keeps_open_fixture_without_reference_and_excludes_women(monkeypatch):
    seen = []
    monkeypatch.setattr(A.engine_archive, "history", lambda *_: {})

    def research(fixtures, *_args, **_kwargs):
        seen.extend(fixtures)
        return {m.key: {"arastirma": {"form": "iki maç sonucu"}} for m in fixtures}, {}

    monkeypatch.setattr(A.oto_arastirma, "build_auto_research", research)
    now = dt.datetime(2026, 12, 15, 8, tzinfo=dt.timezone.utc)
    ctx = A.G.Ctx(A.G.build_parser().parse_args([]), now, now.date())
    base = {"code": 1, "home": "Alpha", "away": "Beta", "league": "Test Lig",
            "kickoff_utc": "2026-12-15T14:00:00+00:00", "odds": {"MS 1": 1.5}}
    rows = A.audit(ctx, [base, {**base, "code": 2, "league": "Women's League", "home": "Gamma"}])
    assert [m.home for m in seen] == ["Alpha"]
    assert len(rows) == 1 and rows[0]["kod"] == 1
    assert rows[0]["ilk_motor_arsiv"] == "lig_yok"
    assert rows[0]["kapanis_referans"] == "piyasa_eslesmedi"
    assert rows[0]["basliklar"]["form"] == "araştırma notu"
    assert rows[0]["basliklar"]["hakem"] == "henüz doğrulanmadı"


def test_research_bulletin_uses_whole_day_without_future_or_conflicting_fixture_data(tmp_path, monkeypatch):
    ts = dt.timezone.utc
    now = dt.datetime(2026, 12, 15, 22, 25, tzinfo=ts)
    def row(code, kickoff, **kw):
        return {"kod": code, "t": "2026-12-15T22:00:00Z", "ko": kickoff,
                "home": "Alpha", "away": "Beta", "lig": "Test Lig", **kw}
    samples = [
        row(1, "2026-12-16T20:30:00Z", x12=[2.0, 3.0, 4.0]),
        row(2, "2026-12-16T16:10:00Z"),
        {**row(1, "2026-12-16T20:30:00Z", x12=[8.0, 9.0, 9.5]), "t": "2026-12-15T22:35:00Z"},
        {**row(3, "2026-12-16T18:00:00Z"), "lig": "Women's League"},
        row(4, "2026-12-16T20:30:00Z", x12=[1.2, 3.0, 4.0]),
        {**row(4, "2026-12-16T20:31:00Z"), "home": "Wrong Club"},
        row(5, "2026-12-16T22:30:00Z"),
        {**row(6, "2026-12-16T18:45:00Z"), "t": "2026-12-15T22:00:00"},
    ]
    monkeypatch.setattr(A.nesine_kayit, "oku", lambda *_: samples)
    rows, conflicts = A.research_bulletin(tmp_path, now, now.astimezone(A.G.TSI).date(), {2})
    assert conflicts == 1
    assert [r["code"] for r in rows] == [2, 1]
    assert rows[0]["odds"] == {} and rows[0]["nesine_gozlem_durumu"] == "son_tur_yakin_kodu"
    assert rows[1]["odds"]["MS 1"] == 2.0
    assert rows[1]["nesine_gozlem_durumu"] == "arsiv_gozlemi_guncel_durum_belirsiz"


def test_audit_reports_recorded_fixture_without_a_decoded_market(monkeypatch):
    monkeypatch.setattr(A.engine_archive, "history", lambda *_: {})
    monkeypatch.setattr(A.oto_arastirma, "build_auto_research", lambda *a, **k: ({}, {}))
    now = dt.datetime(2026, 12, 15, 8, tzinfo=dt.timezone.utc)
    ctx = A.G.Ctx(A.G.build_parser().parse_args([]), now, now.date())
    b = {"code": 7, "home": "Alpha", "away": "Beta", "league": "Test Lig",
         "kickoff_utc": "2026-12-15T20:00:00Z", "odds": {},
         "nesine_gozlem_durumu": "arsiv_gozlemi_guncel_durum_belirsiz"}
    rows = A.audit(ctx, [b])
    assert len(rows) == 1
    assert rows[0]["kod"] == 7
    assert rows[0]["nesine_gozlem_durumu"] == b["nesine_gozlem_durumu"]
    assert rows[0]["kapanis_referans"] == "piyasa_eslesmedi"


def test_reference_gap_is_read_only_and_distinguishes_time_order_and_no_candidate():
    row = {"home": "Gamba Osaka", "away": "Kashiwa Reysol", "kickoff_utc": "2026-12-16T10:00:00Z"}
    def m(home, away, ts):
        return A.G.Match(home, away, ts, "JAP", "test", [2, 3, 4], None)
    correct = m("Gamba Osaka", "Kashiwa Reysol", "2026-12-16T10:00:00Z")
    assert A.reference_gap(row, [correct], {id(correct)}) == "aday_baska_koda_ayrildi"
    assert A.reference_gap(row, [correct], set()) == "aday_kod_baglantisi_belirsiz"
    flipped = m("Kashiwa Reysol", "Gamba Osaka", "2026-12-16T10:00:00Z")
    assert A.reference_gap(row, [flipped], set()) == "ev_dep_ters_aday"
    moved = m("Gamba Osaka", "Kashiwa Reysol", "2026-12-16T14:00:00Z")
    assert A.reference_gap(row, [moved], set()) == "saat_farki"
    age = m("Gamba Osaka U19", "Kashiwa Reysol U19", "2026-12-16T10:00:00Z")
    assert A.reference_gap(row, [age], set()) == "bu_referans_kesitinde_aday_yok"


def test_field_coverage_doesnt_count_a_shot_proxy_as_measured_xg():
    rows = [
        {"basliklar": {"gol_beklentisi": "araştırma notu"}, "notlar": {"gol_beklentisi": "Şut vekili (gerçek xG değil)"}},
        {"basliklar": {"gol_beklentisi": "araştırma notu"}, "notlar": {"gol_beklentisi": "Celta son 5 Understat xG 1.50"}},
        {"basliklar": {"gol_beklentisi": "henüz doğrulanmadı"}, "notlar": {}},
    ]
    result = A.field_coverage(rows)
    assert result["basliklar"]["gol_beklentisi"] == {"not_var": 2, "not_yok": 1}
    assert result["gol_beklentisi_not_turleri"] == {"sut_vekili_notu": 1, "olculen_xg_notu": 1}
    assert result["basliklar"]["muhtemel_11"]["not_var"] == 0
