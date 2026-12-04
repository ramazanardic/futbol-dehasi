import datetime as dt
import importlib.util
import json
from pathlib import Path

import pytest

from quantfoot.cli import _resolve_team_name, build_parser


@pytest.fixture
def dash():
    path = Path(__file__).resolve().parents[1] / "scripts/build_dashboard.py"
    spec = importlib.util.spec_from_file_location("qf_interface_dash", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def make_day(root, date="2026-11-25", matches=(10,)):
    folder = root / date
    folder.mkdir(parents=True)
    (folder / "nesine_global.json").write_text(json.dumps({
        "matches": [{"code": code, "home": "Ev", "away": "Dep", "kickoff": f"{date} 23:00", "status": "referans_yok"}
                    for code in matches],
    }), encoding="utf-8")
    return folder


@pytest.mark.parametrize("result", [
    {},
    {10: {"completed": True, "status": "MS", "ft90": [1, 0]}},
    {10: {"completed": True, "status": "1Y", "ht": [0, 0], "ft90": [1, 0]}},
    {10: {"completed": True, "status": "MS", "ht": [5, 0], "ft90": [1, 0]}},
])
def test_dashboard_skips_days_without_official_final_scores(tmp_path, monkeypatch, dash, result):
    calls = []
    def results(dates, **kwargs):
        calls.append(dates)
        return result
    monkeypatch.setattr(dash, "fetch_results", results, raising=False)
    make_day(tmp_path / "archive")
    p = dash.build_dashboard_data(daily_dir=tmp_path / "archive", out_dir=tmp_path / "out",
                                  calibration_path=tmp_path / "none", open_from="2026-11-26")
    assert json.loads(p.read_text())["dates"] == []
    assert not (p.parent / "2026-11-25.json").exists()
    assert calls == [["2026-11-25", "2026-11-26"]]


def test_dashboard_keeps_only_coupons_whose_legs_were_verified(tmp_path, monkeypatch, dash):
    valid = _verified_result()
    monkeypatch.setattr(dash, "fetch_results", lambda *a, **k: {10: valid}, raising=False)
    folder = make_day(tmp_path / "archive")
    (folder / "kupon_synthetic.json").write_text(json.dumps({
        "coupons": [{"legs": [{"code": 10}]}, {"legs": [{"code": 10}, {"code": 999}]}],
    }))
    p = dash.build_dashboard_data(daily_dir=folder.parent, out_dir=tmp_path / "out",
                                  calibration_path=tmp_path / "none", open_from="2026-11-26")
    latest = json.loads(p.read_text())["latest"]
    assert latest["date"] == "2026-11-25"
    assert latest["coupons"][0]["coupons"] == [{"legs": [{"code": 10}]}]


def test_dashboard_normalizes_supplied_aware_time_to_istanbul(dash):
    assert dash.current_betting_day(dt.datetime(2026, 11, 26, 5, 30, tzinfo=dt.timezone.utc)) == "2026-11-26"


@pytest.mark.parametrize("bad", ["-2", "nan", "inf", "-inf"])
def test_markets_parser_rejects_nonphysical_expected_goals(bad):
    with pytest.raises(SystemExit):
        build_parser().parse_args(["markets", f"--mu-home={bad}", "--mu-away=1.3"])


def test_known_team_ambiguity_is_not_resolved_silently():
    names = ["Newcastle United", "Newcastle Jets", "Liverpool"]
    with pytest.raises(ValueError, match="Newcastle"):
        _resolve_team_name("newcastle", names)
    assert _resolve_team_name("newcastle united", names) == "Newcastle United"


def test_dashboard_refuses_private_workspace_even_if_official_scores_exist(tmp_path, monkeypatch, dash):
    monkeypatch.setattr(dash, "ROOT", tmp_path)
    private = tmp_path / "tahminler" / "profile"
    make_day(private)
    with pytest.raises(ValueError, match="Özel AI"):
        dash.build_dashboard_data(daily_dir=private, out_dir=tmp_path / "out",
                                  calibration_path=tmp_path / "none", open_from="2026-11-26")
    assert not (tmp_path / "out").exists()


def test_dashboard_preserves_verified_history_during_transient_failure(tmp_path, monkeypatch, dash):
    valid = _verified_result()
    monkeypatch.setattr(dash, "fetch_results", lambda *a, **k: {10: valid})
    folder = make_day(tmp_path / "archive")
    args = dict(daily_dir=folder.parent, out_dir=tmp_path / "out",
                calibration_path=tmp_path / "none", open_from="2026-11-26")
    dashboard = dash.build_dashboard_data(**args)
    old = dashboard.parent / "2026-11-25.json"
    assert old.exists()
    original = old.read_bytes()
    make_day(folder.parent, "2026-11-24")
    unrelated = dashboard.parent / "2026-11-24.json"
    unrelated.write_text('{"unrelated": true}')
    def unavailable(*args, **kwargs):
        raise RuntimeError("Provider unavailable")
    monkeypatch.setattr(dash, "fetch_results", unavailable)
    assert [d["date"] for d in json.loads(dash.build_dashboard_data(**args).read_text())["dates"]] == ["2026-11-25"]
    assert old.read_bytes() == original
    assert unrelated.read_text() == '{"unrelated": true}'
    monkeypatch.setattr(dash, "fetch_results", lambda *a, **k: {})
    assert json.loads(dash.build_dashboard_data(**args).read_text())["dates"] == []
    assert not old.exists()
    assert unrelated.exists()



def _verified_result():
    return {"completed": True, "status": "MS", "ht": [0, 0], "ft90": [1, 0],
            "home": "Ev", "away": "Dep", "kickoff_iso": "2026-11-25T20:00:00Z"}


@pytest.mark.parametrize("changes", [
    {"home": "Another club"},
    {"kickoff_iso": "2026-11-25T21:00:00Z"},
    {"home": None},
    {"result_conflict": True},
])
def test_dashboard_cannot_certify_a_result_from_only_its_code(tmp_path, monkeypatch, dash, changes):
    result = {**_verified_result(), **changes}
    monkeypatch.setattr(dash, "fetch_results", lambda *a, **k: {10: result})
    folder = make_day(tmp_path / "archive")
    assert dash.build_day_payload(folder) is None
