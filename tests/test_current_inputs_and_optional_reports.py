"""Regressions for distinct forecast, simulation and live-quote inputs."""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from subprocess import CompletedProcess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import ai_tahmin as pred
import derin_tahmin as deep
import gunluk_tahmin as daily
import kupon_kur as checks
import nesine_global as bulletin
import nesine_kupon as coupon
import oran_firsat as opportunity
import simulasyon as sim
from quantfoot.evaluation.research_binding import match_basis, selection_basis

NOW = dt.datetime(2099, 12, 4, 9, tzinfo=dt.timezone.utc)
DAY = NOW.date().isoformat()
SOURCE = "Smarkets (borsa)"


def _at(minutes):
    return (NOW + dt.timedelta(minutes=minutes)).isoformat()


def _members(minutes):
    return [{"source": SOURCE, "at": _at(minutes)}]


def _match():
    return dict(code=1, home="A", away="B", league="İngiltere Premier Lig", status="fiyatlandı", reference=SOURCE,
                kickoff=f"{DAY} 14:00", kickoff_iso=_at(120), nesine_captured_utc=_at(-1),
                reference_members=_members(-20), ref_fetched_utc=_at(-20), fair_1x2=[.78, .15, .07],
                selections=[dict(key="key/1", name="MS 1", market="MS", selection="1", odds=1.50,
                                 fair_prob=.78, direct=True, mbs=1, ev=.17, clv_ref_source=SOURCE,
                                 reference_members=_members(-15), ref_fetched_utc=_at(-15))])


def _pick(odds=1.50):
    return dict(name="MS 1", label="MS: 1", key="key/1", market="MS", sel="1", odds=odds, p=.78,
                verdict="✓", mean=.75)


def _research(m, odds=1.50):
    return dict(code=1, kickoff_iso=m["kickoff_iso"], analiz_parmak_izi=match_basis(m), pick=_pick(odds))


def test_csv_uses_only_matching_research_but_keeps_valid_fresh_research(tmp_path, monkeypatch):
    monkeypatch.setattr(pred, "AREA", tmp_path)
    monkeypatch.setattr(deep, "AREA", tmp_path)
    day = tmp_path / DAY
    day.mkdir()
    current = _match()
    old = _match()
    old["selections"][0]["odds"] = 1.80
    path = day / "derin_tahminler.json"
    path.write_text(json.dumps([_research(old, 1.80)]))
    forecast = dict(nesine_kodu=1, kickoff_iso=current["kickoff_iso"], analiz_parmak_izi=match_basis(current),
                    secim_adi="MS 2", nesine_oran="1.60", olasilik="0.8100")
    csv_path = day / "mac_tahminleri.csv"
    pred._write(csv_path, pred.MATCH_COLS, [forecast])
    pred.apply_research_picks(DAY)
    assert (r := pred._read(csv_path)[0])["secim_adi"] == "MS 2" and r["olasilik"] == "0.8100"
    path.write_text(json.dumps([_research(current)]))
    # Even a corrupt or stale simulation file cannot rewrite research during CSV export.
    (day / "simulasyon.json").write_text("{")
    before = path.read_bytes()
    pred.apply_research_picks(DAY)
    assert (r := pred._read(csv_path)[0])["secim_adi"] == "MS 1" and r["nesine_oran"] == "1.5"
    assert path.read_bytes() == before
    path.write_text(json.dumps([{**_research(current), "analiz_parmak_izi": None}]))
    pred._write(csv_path, pred.MATCH_COLS, [forecast])
    pred.apply_research_picks(DAY)
    assert pred._read(csv_path)[0]["secim_adi"] == "MS 2"


def test_simulation_preserves_same_input_value_choice_but_not_old_snapshot(tmp_path, monkeypatch):
    monkeypatch.setattr(sim.dr, "AREA", tmp_path)
    monkeypatch.setattr(deep, "AREA", tmp_path)
    day = tmp_path / DAY
    day.mkdir()
    current = _match()
    row = dict(_research(current), pick=None, legs=[_pick()])
    path = day / "derin_tahminler.json"
    path.write_text(json.dumps([row]))
    bet = dict(key="key/1", label="MS: 1", name="MS 1", odds=1.50, market=.78, low=.75, verdict="üçlü onay")
    assert sim.update_picks(DAY, [dict(code=1, analiz_parmak_izi="old", bets=[bet])]) == 0
    assert json.loads(path.read_text())[0]["pick"] is None
    assert sim.update_picks(DAY, [dict(code=1, analiz_parmak_izi=match_basis(current), bets=[bet])]) == 1
    assert json.loads(path.read_text())[0]["pick"]["name"] == "MS 1"


def test_only_exact_timed_simulation_can_veto_then_independent_research_stays(tmp_path, monkeypatch):
    monkeypatch.setattr(checks, "AREA", tmp_path)
    day = tmp_path / DAY
    day.mkdir()
    m = _match()
    leg = dict(code=1, key="key/1", market="MS", selection="1")
    seen = []
    def research(match, leg, fixtures):
        seen.append(leg)
        return {"legs": [{"verdict": "✓", "mean": .80}]}
    monkeypatch.setattr(checks, "research_leg", research)
    artifact = day / "simulasyon.json"
    bet = dict(key="key/1", verdict="çelişki", selection_basis=selection_basis(m, "key/1"))
    for at, current, expected_veto in [
        (_at(-5), m, True), (_at(-241), m, False), (_at(3), m, False),
        (_at(-5), dict(m, away="C"), False), (_at(-5), dict(m, kickoff_iso=_at(200)), False),
        (_at(-5), dict(m, selections=[dict(m["selections"][0], odds=1.55)]), False),
    ]:
        artifact.write_text(json.dumps([dict(code=1, evaluated_at=at, bets=[bet])]))
        evidence = checks.simulation_verdicts(DAY)
        bad, _ = checks.check([leg], {"1": current}, sim=evidence, now=NOW)
        assert bool(bad) is expected_veto
    assert len(seen) == 5
    artifact.write_text(json.dumps([dict(code=1, bets=[dict(label="MS: 1", verdict="çelişki")])]))
    assert checks.simulation_verdicts(DAY) == {}
    artifact.write_text("{")
    assert checks.simulation_verdicts(DAY) == {}


def test_coupon_freshness_uses_selected_market_and_does_not_relax_stale_gate():
    m = dict(_match(), reference_members=_members(-241), ref_fetched_utc=_at(-241))
    opts = dict(min_odds=1.20, min_prob=.70, allow_espn=False, market_calibration=None, mode="banko")
    pools = coupon.candidates([m], NOW, **opts)
    assert len(pools) == 1 and pools[0][0]["ref_age_h"] == .25
    assert pools[0][0]["ref_fetched_utc"] == _at(-15)
    s = m["selections"][0]
    for members in (_members(-241), [], _members(1)):
        m["selections"] = [dict(s, reference_members=members)]
        assert coupon.candidates([m], NOW, **opts) == []


def test_live_scanner_samples_clock_after_receipt(tmp_path, monkeypatch, capsys):
    times = []
    real_dt = dt.datetime
    class Clock(real_dt):
        @classmethod
        def now(cls, tz=None):
            times.append("clock")
            return (NOW + dt.timedelta(seconds=11 * max(0, len(times) - 1))).astimezone(tz) if "fetch" in times else NOW.astimezone(tz)
    def analyze(*args, **kwargs):
        times.append("fetch")
        return [dict(_match(), nesine_captured_utc=_at(.1))], {}, []
    monkeypatch.setattr(opportunity.dt, "datetime", Clock)
    monkeypatch.setattr(opportunity, "DAILY", tmp_path)
    monkeypatch.setattr(bulletin, "analyze_day", analyze)
    assert opportunity.main(["--tarih", DAY]) == 0
    assert times == ["fetch", "clock"] and "MS 1" in capsys.readouterr().out


def test_specialty_report_failure_does_not_block_coupon_or_duplicate_sim(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(daily, "ROOT", tmp_path)
    monkeypatch.setattr(daily, "load_env_keys", lambda: [])
    calls = []
    def run(cmd, **kwargs):
        name = Path(cmd[1]).name
        calls.append(name)
        return CompletedProcess(cmd, 7 if name == "ekstrem_gol_analiz.py" else 0)
    monkeypatch.setattr(daily.subprocess, "run", run)
    assert daily.main(["--ai", "chatgbttahmin", "--tarih", DAY, "--yalniz", "derin", "kupon"]) == 0
    assert calls[:3] == ["derin_tahmin.py", "ekstrem_gol_analiz.py", "kupon_kur.py"]
    assert "simulasyon.py" not in calls and "kupon devam ediyor" in capsys.readouterr().err
