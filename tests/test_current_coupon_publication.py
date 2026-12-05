"""A provisional coupon and a withdrawn forecast must never masquerade as current."""
from __future__ import annotations

import copy
import datetime as dt
import json
from pathlib import Path
from subprocess import CompletedProcess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import ai_tahmin as pred
import gunluk_tahmin as daily
import kupon_dosyalari as files
import kupon_kontrol as watcher
import nesine_kupon as builder

AI = "chatgbttahmin"
TOKEN = "f" * 32


def _match(i, ko):
    now = dt.datetime.now(builder.TSI)
    return dict(status="fiyatlandı", reference="Pinnacle", ref_fetched_utc=now.isoformat(),
                kickoff_iso=ko.isoformat(), kickoff=ko.strftime("%Y-%m-%d %H:%M"), code=i,
                league="İngiltere Premier Lig", home=f"Ev{i}", away=f"Dep{i}", selections=[
                    dict(name="MS 1", key="1|MS 1|0", market="Maç Sonucu", selection="1", odds=1.30,
                         direct=True, fair_prob=.83, ev=.079, mbs=1, clv_ref_source="Pinnacle")])


def _book(matches):
    book = builder.BulletinOdds()
    observed = dt.datetime.now(builder.TSI)
    for m in matches:
        code = m["code"]
        s, = m["selections"]
        book[code] = {s["key"]: s["odds"]}
        book.quotes[code, s["key"]] = builder.BulletinQuote(s["odds"], observed, dt.datetime.fromisoformat(m["kickoff_iso"]), builder.fixture_teams(m["home"], m["away"]))
    return book


def test_failed_final_audit_keeps_previous_active_and_draft_cannot_enter_csv(tmp_path, monkeypatch):
    monkeypatch.setenv("QUANTFOOT_AI", AI)
    monkeypatch.setenv(files.STAGE_ENV, TOKEN)
    area = tmp_path / "tahminler" / AI
    monkeypatch.setattr(daily, "ROOT", tmp_path)
    monkeypatch.setattr(builder, "AI_AREA", area)
    monkeypatch.setattr(watcher, "AREA", area)
    now = dt.datetime.now(builder.TSI)
    date = now.date().isoformat()
    day = area / date
    m = [_match(i, now.replace(second=0, microsecond=0) + dt.timedelta(hours=2)) for i in range(1, 4)]
    monkeypatch.setattr(builder, "analyze_day", lambda *a, **kw: (copy.deepcopy(m), {}, []))
    monkeypatch.setattr(builder, "read_bulletin_odds", lambda: (_book(m), {}))
    md = "önceki onaylı kupon korunur"
    old = files.publish_coupon_files(day, 1.60, "karma", now - dt.timedelta(minutes=45),
        dict(mode="banko", created=(now-dt.timedelta(minutes=45)).isoformat(), coupons=[]), md)
    pred.refresh_coupon_csv(date, area)  # represent the prior active state
    draft = builder.main(["--tarih", date, "--hedef", "1.60", "--adet", "1", "--no-pull"], review=lambda *_: True)
    assert draft and draft.parent == files.staging_area(day, TOKEN)
    assert watcher.active_coupons(date) == {old.stem}
    assert pred.coupon_rows(date, area) == []
    assert files.build_coupon_files(day, TOKEN)[("1.6x", "karma", "banko")] == draft
    assert files.build_coupon_files(day, "7"*32)[("1.6x", "karma", "banko")] == old
    original_bytes = draft.read_bytes()
    with monkeypatch.context() as ctx:
        ctx.setattr(builder, "read_bulletin_odds", lambda: ({}, {}))
        rejected = daily.run_audit(date, AI, live=True, stage_token=TOKEN)
    assert not rejected["ok"]
    assert any("canlı Nesine oranı" in issue for c in rejected["coupons"] for issue in c["ihlaller"])
    assert draft.read_bytes() == original_bytes and old.with_suffix(".md").read_text(encoding="utf-8") == md
    assert watcher.active_coupons(date) == {old.stem}
    assert pred._read(day / "kuponlar.csv") == []
    approved = daily.run_audit(date, AI, live=True, stage_token=TOKEN)
    assert approved["ok"], approved
    active = files.latest_coupons(day)[("1.6x", "karma", "banko")]
    assert active != old and draft.is_file()
    assert watcher.active_coupons(date) == {active.stem}
    assert {r["kupon"] for r in pred._read(day / "kuponlar.csv")} == {active.stem}
    assert "Son canlı denetim geçti" in active.with_suffix(".md").read_text(encoding="utf-8")


def test_daily_only_passes_draft_token_to_build_and_matching_live_audit(tmp_path, monkeypatch):
    monkeypatch.setattr(daily, "ROOT", tmp_path)
    monkeypatch.delenv(files.STAGE_ENV, raising=False)
    monkeypatch.setattr(daily, "load_env_keys", lambda: [])
    seen = []
    def run(cmd, **kw):
        seen.append((Path(cmd[1]).name, kw["env"].get(files.STAGE_ENV)))
        return CompletedProcess(cmd, 0)
    def audit(date, ai, *, live, stage_token):
        assert live and ai == AI
        seen.append(("audit", stage_token))
        return {"ok": True}
    monkeypatch.setattr(daily.subprocess, "run", run)
    monkeypatch.setattr(daily, "run_audit", audit)
    assert daily.main(["--ai", AI, "--tarih", "2026-12-04", "--hedef", "2.5", "3.0",
                       "--yalniz", "tahmin", "kupon", "denetim", "dogrula"]) == 0
    assert seen[0] == ("ai_tahmin.py", None)
    assert seen[1][0] == seen[2][0] == "kupon_kur.py"
    assert seen[3] == ("audit", seen[1][1]) and len(seen[1][1]) == 32 and seen[2][1] == seen[1][1]
    assert seen[4] == ("ai_cikti_dogrula.py", None)


@pytest.mark.parametrize("state", ["withdrawn", "changed_time", "changed_team"])
def test_inactive_pre_match_row_is_archived_without_stale_suggestion(tmp_path, monkeypatch, state):
    now = dt.datetime(2026, 12, 4, 16, 0, tzinfo=pred.TSI)
    date = now.date().isoformat()
    m = _match(1, now + dt.timedelta(hours=2))
    m["ref_fetched_utc"] = now.isoformat()
    pick = dict(name="MS 1", market="MS", selection="1", odds=1.60, fair_prob=.79)
    monkeypatch.setattr(pred, "best_pick", lambda _, **__: (pick, ""))
    pred.export(date, [m], area=tmp_path, now=now)
    day = tmp_path / date
    active_path = day / "mac_tahminleri.csv"
    old, = pred._read(active_path)
    assert old["secim_adi"] == "MS 1" and old["nesine_oran"] == "1.6"
    next_time = now + dt.timedelta(minutes=10)
    if state == "withdrawn":
        bulletin = []
    else:
        start = next_time - dt.timedelta(minutes=5) if state == "changed_time" else now + dt.timedelta(hours=2)
        if state == "changed_team":
            next_time = start + dt.timedelta(minutes=5)
        replacement = _match(1, start)
        if state == "changed_team":
            replacement["away"] = "Başka takım"
        bulletin = [replacement]
    pred.export(date, bulletin, area=tmp_path, now=next_time)
    assert pred._read(active_path) == []
    assert json.loads((day / "mac_tahminleri_arsiv.json").read_text(encoding="utf-8")) == [old]


def test_legitimately_started_missing_match_preserves_its_verified_history():
    now = dt.datetime(2026, 12, 4, 16, 0, tzinfo=pred.TSI)
    date = now.date().isoformat()
    old = dict(nesine_kodu="1", mac="Ev1 - Dep1", kickoff_iso=(now-dt.timedelta(hours=1)).isoformat(),
               tarih=date, saat="15:00", secim_adi="MS 1", nesine_oran="1.6")
    assert pred.match_rows(date, [], {"1": old}, now) == [old]
