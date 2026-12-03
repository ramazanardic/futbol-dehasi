"""Club Elo izleme, global-odds zamanlaması ve dürüst referans belgeleri (Faz 2)."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("clubelo_izle", ROOT / "scripts" / "clubelo_izle.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _csv(path: Path, rows: list[tuple[str, str, str]], *, header: str | None = None) -> Path:
    lines = [header or "Rank,Club,Country,Level,Elo,From,To"]
    for i, (club, elo, day) in enumerate(rows, 1):
        lines.append(f"{i},{club},ENG,1,{elo},{day},{day}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def test_inspect_missing_file(tmp_path):
    M = _load()
    st = M.inspect(tmp_path / "yok.csv", today=__import__("datetime").date(2026, 11, 29))
    assert st["ok"] is False and st["status"] == "missing"
    assert "yok" in st["reason"]


def test_inspect_invalid_header(tmp_path):
    M = _load()
    p = tmp_path / "clubelo.csv"
    p.write_text("foo,bar\n1,2\n", encoding="utf-8")
    st = M.inspect(p)
    assert st["ok"] is False and st["status"] == "invalid"


def test_inspect_fresh_and_stale(tmp_path):
    import datetime as dt

    M = _load()
    today = dt.date(2026, 11, 29)
    fresh = _csv(tmp_path / "fresh.csv", [("Liverpool", "2040", "2026-11-29"), ("Arsenal", "2000", "2026-11-28")])
    st = M.inspect(fresh, today=today)
    assert st["ok"] is True and st["status"] == "ok"
    assert st["n_clubs"] == 2 and st["age_days"] == 0
    assert st["to"] == "2026-11-29"

    stale = _csv(tmp_path / "stale.csv", [("Liverpool", "2040", "2026-11-20")])
    st = M.inspect(stale, today=today)
    assert st["ok"] is False and st["status"] == "stale"
    assert st["age_days"] == 9


def test_inspect_two_day_fallback_is_still_ok(tmp_path):
    import datetime as dt

    M = _load()
    # elo_gorus.fetch already falls back up to 2 days
    p = _csv(tmp_path / "ok.csv", [("Ajax", "1800", "2026-11-27")])
    st = M.inspect(p, today=dt.date(2026, 11, 29))
    assert st["ok"] is True and st["status"] == "ok" and st["age_days"] == 2


def test_write_status_skips_identical_core(tmp_path):
    import datetime as dt

    M = _load()
    csv_path = _csv(tmp_path / "clubelo.csv", [("Ajax", "1800", "2026-11-29")])
    out = tmp_path / "clubelo_status.json"
    a = M.inspect(csv_path, today=dt.date(2026, 11, 29))
    assert M.write_status(a, out) is True
    b = dict(a)
    b["checked_utc"] = "2099-01-01T00:00:00+00:00"
    assert M.write_status(b, out) is False
    saved = json.loads(out.read_text(encoding="utf-8"))
    assert saved["checked_utc"] == a["checked_utc"]
    b["status"] = "stale"
    b["ok"] = False
    assert M.write_status(b, out) is True


def test_global_odds_workflow_is_scheduled_and_monitors_clubelo():
    wf = (ROOT / ".github" / "workflows" / "global-odds.yml").read_text(encoding="utf-8")
    assert wf.index("name: Commit data") < wf.index("name: Club Elo ratings")
    assert wf.index("name: Club Elo ratings") < wf.index("name: Club Elo monitor")
    elo = wf[wf.index("name: Club Elo ratings"): wf.index("name: Club Elo monitor")]
    assert "continue-on-error: true" in elo and "timeout-minutes: 4" in elo
    assert "timeout-minutes: 25" in wf
    assert "clubelo_izle.py" in wf
    assert "schedule:" in wf
    for cron in ('"0 2 * * *"', '"0 5 * * *"', '"0 14 * * *"', '"23 9-21/2 * * *"'):
        assert cron in wf, cron
    # keep manual trigger
    assert "workflow_dispatch:" in wf


def test_docs_state_live_exchange_refs_honestly():
    nesine = (ROOT / "docs" / "nesine.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    ortak = (ROOT / "docs" / "ORTAK_SISTEM.md").read_text(encoding="utf-8")
    fetch = (ROOT / "scripts" / "fetch_global_odds.py").read_text(encoding="utf-8")
    # 2026/27 football-data does not currently ship live Pinnacle (PSH/PH); PPH is Paddy Power
    for body in (nesine, fetch):
        assert "Paddy Power" in body
        assert "PSH" in body
    assert "05:00" in nesine and "TSİ" in nesine
    assert "02:00" in nesine  # UTC counterpart
    assert "clubelo_izle" in nesine
    # README must not list Pinnacle as if it were in the daily snapshot
    assert "Pinnacle, Smarkets, Matchbook, BetInAsia, OddsMath" not in readme
    assert "Matchbook" in readme and "Smarkets" in readme and "Betfair" in readme
    assert "global-odds.yml" in readme and "05:00, 08:00, 13:00, 17:00 TSİ" in readme
    assert "ile istek üzerine yenilenir" not in readme
    assert "Paddy Power" in ortak or "2026/27" in ortak
    assert "Pinnacle sütunu yok" in fetch or "Pinnacle columns" in fetch or "Pinnacle" in fetch
