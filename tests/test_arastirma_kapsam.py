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
