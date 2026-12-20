"""İlk 11 güncellemesi: ESPN ayrıştırma, düzenli oyuncu eksikleri, kural ve betik (ağsız)."""

from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
from pathlib import Path

import pytest

from quantfoot.evaluation import ileri_kayit as IK
from quantfoot.markets import ilk11_guncelleme as M

ROOT = Path(__file__).resolve().parents[1]
POS = ["G", "CD", "CD", "LB", "RB", "CM", "CM", "AM", "LW", "RW", "CF"]
EFFECTS = {"own_GK": 0.0, "own_DEF": 0.0, "own_MID": 0.0, "own_FWD": 0.0,
           "opp_GK": 0.06, "opp_DEF": 0.03, "opp_MID": 0.0, "opp_FWD": 0.0}


def _xi(team: str, swap_gk: bool = False) -> list[tuple]:
    xi = [(f"{team}{i}", POS[i], f"Oyuncu {team}{i}") for i in range(11)]
    if swap_gk:
        xi[0] = (f"{team}yedekgk", "G", "Yedek kaleci")
    return xi


def _summary(home_xi, away_xi, league="eng.1"):
    def roster(side, tid, xi):
        players = [{"starter": True, "athlete": {"id": p[0], "displayName": p[2]}, "position": {"abbreviation": p[1]}}
                   for p in xi]
        players.append({"starter": False, "athlete": {"id": f"{tid}-sub"}, "position": {"abbreviation": "CM"}})
        return {"homeAway": side, "team": {"id": tid}, "roster": players}

    return {"rosters": [roster("home", "1", home_xi), roster("away", "2", away_xi)],
            "header": {"league": {"slug": league}, "competitions": [{"date": "2026-12-11T20:00Z"}]}}


def test_summary_starters_needs_two_full_elevens():
    st = M.summary_starters(_summary(_xi("H"), _xi("A")))
    assert st["home"]["team_id"] == "1" and len(st["away"]["xi"]) == 11 and st["league"] == "eng.1"
    assert M.summary_starters(_summary(_xi("H")[:10], _xi("A"))) is None
    assert M.summary_starters({"rosters": []}) is None


def test_parse_scoreboard_skips_finished():
    def ev(i, state):
        return {"id": str(i), "date": "2026-12-11T20:00Z", "competitions": [{
            "status": {"type": {"state": state}},
            "competitors": [{"homeAway": "home", "team": {"id": "1", "displayName": "Ev"}},
                            {"homeAway": "away", "team": {"id": "2", "displayName": "Dep"}}]}]}

    rows = M.parse_scoreboard({"events": [ev(1, "pre"), ev(2, "post"), ev(3, "in")]})
    assert [r["id"] for r in rows] == ["1", "3"] and rows[0]["home_names"] == ["Ev"]


def test_completed_league_events_newest_first_and_before():
    before = dt.datetime(2026, 12, 11, tzinfo=dt.timezone.utc)
    sched = {"events": [{"id": str(i), "date": f"2026-11-{i:02d}T15:00Z",
                         "competitions": [{"status": {"type": {"completed": i != 5, "name": "STATUS_FULL_TIME"}}}]} for i in range(1, 15)]}
    sched["events"].append({"id": "99", "date": "2026-12-12T15:00Z",
                            "competitions": [{"status": {"type": {"completed": True}}}]})
    ids = M.completed_league_events(sched, before, limit=3)
    assert ids == ["14", "13", "12"]


def test_missing_regulars_finds_dropped_keeper():
    hist = [_xi("H") for _ in range(10)]
    m = M.missing_regulars(hist, _xi("H", swap_gk=True))
    assert m.usable and m.by_group["GK"] == pytest.approx(1.0) and m.by_group["DEF"] == 0
    assert m.players[0]["ad"] == "Oyuncu H0"
    assert not M.missing_regulars(hist[:4], _xi("H")).usable


def test_historical_sub_labels_do_not_count_as_position_evidence():
    unknown = [(pid, "SUB", name) for pid, _, name in _xi("H")]
    st = M.summary_starters(_summary(unknown, _xi("A")))
    assert st["home"]["xi"] == unknown  # player IDs can still be genuine starters
    m = M.missing_regulars([_xi("H")] * 4 + [unknown] * 6, _xi("H", swap_gk=True))
    assert m.history == 4 and not m.usable
    clean = M.missing_regulars([unknown] * 5 + [_xi("H")] * 5, _xi("H", swap_gk=True))
    assert clean.history == 5 and clean.by_group["GK"] == pytest.approx(1.0)


def test_lineup_time_takes_earlier_bound():
    assert M.lineup_time("2026-12-11T19:30:00+00:00", "2026-12-11T20:00:00Z").startswith("2026-12-11T18:45")
    assert M.lineup_time("2026-12-11T18:00:00+00:00", "2026-12-11T20:00:00Z").startswith("2026-12-11T18:00")
    assert M.lineup_time(None, "2026-12-11T20:00:00Z") is None


def _miss(gk=0.0, history=10):
    return M.Missing(history=history, by_group={"GK": gk, "DEF": 0.0, "MID": 0.0, "FWD": 0.0})


def test_update_only_when_price_precedes_lineup():
    x12, ou = [2.1, 3.4, 3.6], [1.95, 1.9]
    kw = dict(league="E0", effects=EFFECTS)
    u = M.update_forecast(x12, ou, _miss(gk=1.0), _miss(), price_fetched="2026-12-11T10:00:00Z",
                          lineup_seen="2026-12-11T18:45:00Z", **kw)
    assert u.applied
    assert u.after["MS 2"] > u.before["MS 2"] and u.after["2.5 Üst"] > u.before["2.5 Üst"]
    assert u.yari_after["İY 2"] > u.yari_before["İY 2"]
    late = M.update_forecast(x12, ou, _miss(gk=1.0), _miss(), price_fetched="2026-12-11T19:00:00Z",
                             lineup_seen="2026-12-11T18:45:00Z", **kw)
    assert not late.applied and late.after == late.before and "sonra" in late.reason
    short = M.update_forecast(x12, ou, _miss(gk=1.0, history=3), _miss(), price_fetched="2026-12-11T10:00:00Z",
                              lineup_seen="2026-12-11T18:45:00Z", **kw)
    assert not short.applied and "yetersiz" in short.reason
    none = M.update_forecast(x12, ou, _miss(), _miss(), price_fetched="2026-12-11T10:00:00Z",
                             lineup_seen="2026-12-11T18:45:00Z", **kw)
    assert not none.applied


def test_no_ou_price_keeps_result_markets_only():
    u = M.update_forecast([2.1, 3.4, 3.6], None, _miss(gk=1.0), _miss(), price_fetched="2026-12-11T10:00:00Z",
                          lineup_seen="2026-12-11T18:45:00Z", league="E0", effects=EFFECTS)
    assert u.applied and "MS 1" in u.after and not any("Üst" in k for k in u.after)


# ------------------------------------------------------------------------------------------------ betik
def _script():
    spec = importlib.util.spec_from_file_location("ilk11_guncelle", ROOT / "scripts" / "ilk11_guncelle.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


class FakeEspn:
    calls = 0

    def __init__(self, lineup: bool = True):
        self.lineup = lineup

    def scoreboard(self, day):
        return [{"id": "777", "kickoff": "2026-12-11T20:00Z", "state": "pre", "home_names": ["Arsenal"],
                 "away_names": ["Chelsea"], "home_id": "1", "away_id": "2"}]

    def starters(self, eid):
        if not self.lineup:
            return None
        return M.summary_starters(_summary(_xi("H", swap_gk=True), _xi("A")))

    def team_history(self, league, team_id, before):
        return [_xi("H" if team_id == "1" else "A") for _ in range(10)]


def _ledger(tmp_path: Path, fetched="2026-12-11T09:00:00+00:00") -> IK.Ledger:
    led = IK.Ledger(tmp_path / "defter")
    led.append("tahminler", [{"id": "202612112000-arsenal-chelsea", "home": "Arsenal", "away": "Chelsea",
                              "kickoff_utc": "2026-12-11T20:00:00+00:00", "kayit_utc": fetched,
                              "fetched_utc": fetched, "kaynak": "Pinnacle",
                              "x12": [2.1, 3.4, 3.6], "ou25": [1.95, 1.9], "lig": "E0"}])
    return led


def test_script_writes_one_ledger_row_per_match(tmp_path, monkeypatch):
    mod = _script()
    mod._ISLENEN.clear()
    monkeypatch.setattr(M.kh, "load_effects", lambda: EFFECTS)
    led = _ledger(tmp_path)
    args = argparse.Namespace(kok=led.root, cikti=tmp_path / "cikti", ufuk=100, defter=True)
    now = dt.datetime(2026, 12, 11, 19, 0, tzinfo=dt.timezone.utc)
    rows = mod.run_once(args, espn=FakeEspn(), now=now, load_refs=lambda: None)
    assert len(rows) == 1 and rows[0]["uygulandi"]
    assert rows[0]["eksik"]["ev"][0]["mevki"] == "GK" and rows[0]["eksik"]["dep"] == []
    assert rows[0]["sonra"]["kapanis"]["MS 2"] > rows[0]["once"]["kapanis"]["MS 2"]
    assert len(led.read("kadro")) == 1
    assert mod.run_once(args, espn=FakeEspn(), now=now, load_refs=lambda: None) == []  # ikinci kez yazılmaz
    assert "Yedek" not in (tmp_path / "cikti" / "2026-12-11.md").read_text(encoding="utf-8")
    report = IK.render("t", led.read("tahminler"), [{"id": rows[0]["id"], "kickoff_utc": rows[0]["kickoff_utc"], "ft": [0, 2], "ht": [0, 1]}], [], [],
                       kadro=led.read("kadro"))
    assert "İlk 11 güncellemesi" in report and "MS (1X2) | 1 |" in report


def test_script_waits_when_lineup_missing_or_price_late(tmp_path, monkeypatch):
    mod = _script()
    mod._ISLENEN.clear()
    monkeypatch.setattr(M.kh, "load_effects", lambda: EFFECTS)
    now = dt.datetime(2026, 12, 11, 19, 0, tzinfo=dt.timezone.utc)
    led = _ledger(tmp_path)
    args = argparse.Namespace(kok=led.root, cikti=tmp_path / "c", ufuk=100, defter=True)
    assert mod.run_once(args, espn=FakeEspn(lineup=False), now=now, load_refs=lambda: None) == []
    assert led.read("kadro") == []
    led2 = _ledger(tmp_path / "b", fetched="2026-12-11T18:55:00+00:00")
    args2 = argparse.Namespace(kok=led2.root, cikti=tmp_path / "c2", ufuk=100, defter=True)
    rows = mod.run_once(args2, espn=FakeEspn(), now=now, load_refs=lambda: None)
    assert len(rows) == 1 and not rows[0]["uygulandi"] and rows[0]["once"] == rows[0]["sonra"]


def test_espn_outage_is_retried_not_recorded_as_short_history(tmp_path, monkeypatch):
    # Takım fikstürü okunamayınca eskiden "geçmiş yetersiz" satırı yazılıyor ve maç bir daha denenmiyordu.
    mod = _script()
    mod._ISLENEN.clear()
    monkeypatch.setattr(M.kh, "load_effects", lambda: EFFECTS)

    class Down(FakeEspn):
        def team_history(self, league, team_id, before):
            return None

    led = _ledger(tmp_path)
    args = argparse.Namespace(kok=led.root, cikti=tmp_path / "c", ufuk=100, defter=True)
    now = dt.datetime(2026, 12, 11, 19, 0, tzinfo=dt.timezone.utc)
    assert mod.run_once(args, espn=Down(), now=now, load_refs=lambda: None) == []
    assert led.read("kadro") == []
    rows = mod.run_once(args, espn=FakeEspn(), now=now + dt.timedelta(minutes=15), load_refs=lambda: None)
    assert len(rows) == 1 and rows[0]["uygulandi"]


def test_espn_team_history_none_when_schedule_unreadable(tmp_path):
    mod = _script()
    espn = mod.Espn(cache=tmp_path, session=object(), pause=0)
    espn.get = lambda url, **kw: None
    assert espn.team_history("eng.1", "1", dt.datetime(2026, 12, 11, tzinfo=dt.timezone.utc)) is None


def test_far_matches_are_not_candidates(tmp_path):
    mod = _script()
    mod._ISLENEN.clear()
    led = _ledger(tmp_path)
    assert mod.candidates(led, dt.datetime(2026, 12, 11, 12, 0, tzinfo=dt.timezone.utc)) == []
    assert len(mod.candidates(led, dt.datetime(2026, 12, 11, 19, 0, tzinfo=dt.timezone.utc))) == 1
    assert mod.candidates(led, dt.datetime(2026, 12, 11, 20, 30, tzinfo=dt.timezone.utc)) == []


def test_bekleyen_counts_without_network(tmp_path, capsys):
    """oran-tazele döngüsü işi yalnız bakılacak maç varken başlatır; --bekleyen ağa çıkmaz."""
    mod = _script()
    mod._ISLENEN.clear()
    led = _ledger(tmp_path)
    near = dt.datetime(2026, 12, 11, 19, 0, tzinfo=dt.timezone.utc)
    far = dt.datetime(2026, 12, 11, 12, 0, tzinfo=dt.timezone.utc)
    assert mod.main(["--kok", str(led.root), "--bekleyen"], now=near) == 0
    assert capsys.readouterr().out.strip() == "1"
    assert mod.main(["--kok", str(led.root), "--bekleyen"], now=far) == mod.BEKLEYEN_YOK
    assert capsys.readouterr().out.strip() == "0"


def test_kadro_scores_exclude_late_and_unverifiable_updates():
    base = dict(kickoff_utc="2026-12-11T20:00:00Z", uygulandi=True)
    rows = [dict(base, id=str(i), kayit_utc=stamp) for i, stamp in enumerate([
        "2026-12-11T22:59:59+03:00", "2026-12-11T20:00:00Z", "2026-12-11T20:00:01Z", None])]
    result = IK.kadro_scores(rows, [])
    assert result["kayit"] == result["uygulanan"] == 1
    assert result["haric"] == 3


def test_public_xi_is_archived_before_history_outage_and_exactly_once(tmp_path):
    mod = _script()
    mod._ISLENEN.clear()
    led = _ledger(tmp_path)
    args = argparse.Namespace(kok=led.root, cikti=tmp_path / "c", ufuk=100, defter=True)
    now = dt.datetime(2026, 12, 11, 19, 0, tzinfo=dt.timezone.utc)
    mid = led.read("tahminler")[0]["id"]
    led.append("fiyatlar", [
        {"id": mid, "kickoff_utc": "2026-12-11T20:00:00Z", "kayit_utc": "2026-12-11T18:57:00Z",
         "fetched_utc": "2026-12-11T18:53:00Z", "x12": [2.0, 3.4, 3.7], "kaynak": "borsa"},
        {"id": mid, "kickoff_utc": "2026-12-11T20:00:00Z", "kayit_utc": "2026-12-11T19:01:00Z",
         "fetched_utc": "2026-12-11T18:58:00Z", "x12": [2.5, 3.4, 3.0], "kaynak": "geç gelen"},
    ])

    class Down(FakeEspn):
        def team_history(self, league, team_id, before):
            assert led.read("mac_onu")  # raw observation persisted before the secondary lookup
            return None

    for delay in (0, 5):
        assert mod.run_once(args, espn=Down(), now=now + dt.timedelta(minutes=delay), load_refs=lambda: None) == []
    [row] = led.read("mac_onu")
    assert row["tur"] == "ilk11" and row["gozlem_utc"] == now.isoformat()
    assert len(row["ilk11"]["ev"]) == len(row["ilk11"]["dep"]) == 11
    assert row["fiyat_ilk"]["x12"] == [2.1, 3.4, 3.6]
    assert row["fiyat_son"]["x12"] == [2.0, 3.4, 3.7]
    assert led.read("kadro") == []


def test_started_match_is_never_written_to_prematch_archive(tmp_path, monkeypatch):
    mod = _script()
    mod._ISLENEN.clear()
    monkeypatch.setattr(M.kh, "load_effects", lambda: EFFECTS)
    led = _ledger(tmp_path)
    args = argparse.Namespace(kok=led.root, cikti=tmp_path / "c", ufuk=100, defter=True)
    now = dt.datetime(2026, 12, 11, 20, 1, tzinfo=dt.timezone.utc)
    [row] = mod.run_once(args, espn=FakeEspn(), now=now, load_refs=lambda: None)
    assert row["ilk11_mac_onu"] is False and not row["uygulandi"]
    assert row["once"] == row["sonra"]
    assert led.read("mac_onu") == []


def test_fpl_reasons_are_not_inferred_from_xi_and_can_be_saved_before_xi(tmp_path):
    mod = _script()
    mod._ISLENEN.clear()
    led = _ledger(tmp_path)
    args = argparse.Namespace(kok=led.root, cikti=tmp_path / "c", ufuk=100, defter=True)
    now = dt.datetime(2026, 12, 11, 19, 0, tzinfo=dt.timezone.utc)

    class Provider(FakeEspn):
        def fpl_status(self):
            return {"teams": [{"id": 1, "name": "Arsenal"}, {"id": 2, "name": "Chelsea"}],
                    "elements": [
                        {"id": 11, "team": 1, "web_name": "Bir", "status": "s", "news": "Banned"},
                        {"id": 12, "team": 1, "web_name": "İki", "status": "i", "news": "Ankle"},
                        {"id": 13, "team": 2, "web_name": "Üç", "status": "n", "news": "Unavailable"},
                        {"id": 14, "team": 2, "web_name": "Dört", "status": "a"},
                    ]}

    for second in (0, 5):
        assert mod.run_once(args, espn=Provider(lineup=False), now=now + dt.timedelta(seconds=second),
                            load_refs=lambda: None) == []
    [row] = led.read("mac_onu")
    assert row["tur"] == "fpl_durum"
    assert [p["durum"] for p in row["oyuncular"]["ev"]] == ["cezalı", "sakat"]
    assert [p["durum"] for p in row["oyuncular"]["dep"]] == ["uygun_değil"]
    assert led.read("kadro") == []


def test_pregame_report_counts_evidence_without_counting_late_rows(tmp_path):
    led = IK.Ledger(tmp_path / "defter")
    base = {"id": "arsenal-chelsea", "kickoff_utc": "2026-12-11T20:00:00Z", "gozlem_utc": "2026-12-11T19:00:00Z"}
    clean = {**base, "tur": "ilk11", "espn_id": "123", "ilk11": {"ev": _xi("H"), "dep": _xi("A")}}
    suspect = {**clean, "id": "other", "espn_id": "456", "ilk11": {
        "ev": [(pid, "SUB", name) for pid, _, name in _xi("H")], "dep": _xi("A")}}
    led.append("mac_onu", [clean, {**clean, "id": "alias"}, suspect, {**base, "tur": "fpl_durum"},
                          {**clean, "id": "late", "espn_id": "789", "gozlem_utc": base["kickoff_utc"]}])
    IK.write_reports(led, tmp_path / "r")
    report = (tmp_path / "r" / "GENEL.md").read_text(encoding="utf-8")
    assert "ESPN ilk 11 2 maç" in report and "FPL durum bilgisi 1 maç" in report
    assert "mevki bilgisi kullanılabilir 1 maç" in report
    assert "tahmin başarısı sayımına dahil değil" in report


def test_lineup_rejects_provider_kickoff_mismatch(tmp_path):
    mod = _script()
    rec, = _ledger(tmp_path).read("tahminler")
    now = IK.utc("2026-12-11T19:00Z")

    class ShiftedSummary(FakeEspn):
        def starters(self, eid):
            return {**super().starters(eid), "kickoff": "2026-12-11T20:15Z"}

    assert mod._observe(rec, ShiftedSummary(), FakeEspn().scoreboard(now.date()), lambda: now) is None
    shifted = [{**FakeEspn().scoreboard(now.date())[0], "kickoff": "2026-12-11T20:15Z"}]
    assert mod._observe(rec, FakeEspn(), shifted, lambda: now) is None


def test_lineup_uses_matching_provider_price_per_market(tmp_path):
    mod = _script()
    rec, = _ledger(tmp_path).read("tahminler")
    now = IK.utc("2026-12-11T19:00Z")
    newer = {**rec, "x12": [1.6, 4.5, 6.1], "fetched_utc": "2026-12-11T18:50Z",
             "kayit_utc": "2026-12-11T18:52Z", "x12_kickoff_utc": "2026-12-11T20:15Z",
             "ou25_kickoff_utc": rec["kickoff_utc"], "ou25_fetched_utc": "2026-12-11T18:49Z"}
    latest = mod.latest_price(rec, [newer], None, now)
    assert latest["x12"] == rec["x12"] and latest["ou25"] == newer["ou25"]


def test_lineup_correction_not_applied_to_late_goal_price(tmp_path, monkeypatch):
    mod = _script()
    monkeypatch.setattr(M.kh, "load_effects", lambda: EFFECTS)
    rec, = _ledger(tmp_path).read("tahminler")
    now = IK.utc("2026-12-11T19:00Z")
    espn = FakeEspn()
    price = {**rec, "ou25_fetched_utc": "2026-12-11T18:50Z"}
    row = mod.process(rec, price, espn, espn.scoreboard(now.date()), now)
    assert row is not None and not row["uygulandi"] and row["once"] == row["sonra"]


def test_kadro_scoring_rejects_shifted_or_backdated_observation():
    row = {"id": "a", "kickoff_utc": "2026-12-11T20:00Z", "kayit_utc": "2026-12-11T19:02Z",
           "ilk11_gozlem_utc": "2026-12-11T19:01Z", "ilk11_mac_onu": True, "uygulandi": True,
           "ilk11_kabul_utc": "2026-12-11T18:45Z", "fiyat_utc": "2026-12-11T18:30Z"}
    for invalid in ({"espn_kickoff_utc": "2026-12-11T20:15Z"}, {"ilk11_gozlem_utc": "2026-12-11T19:03Z"},
                    {"ou25": [2, 2], "ou25_fiyat_utc": "2026-12-11T18:50Z"}):
        result = IK.kadro_scores([{**row, **invalid}], [])
        assert result["haric"] == 1 and result["uygulanan"] == 0


def test_scoreboard_pre_does_not_override_started_summary(tmp_path, monkeypatch):
    mod = _script()
    monkeypatch.setattr(M.kh, "load_effects", lambda: EFFECTS)
    rec, = _ledger(tmp_path).read("tahminler")
    now = IK.utc("2026-12-11T19:00Z")

    class Started(FakeEspn):
        def starters(self, eid):
            return {**super().starters(eid), "state": "in"}

    espn = Started()
    row = mod.process(rec, {**rec, "ou25": None}, espn, espn.scoreboard(now.date()), now)
    assert row is not None and not row["ilk11_mac_onu"] and not row["uygulandi"]


def _past_event(mid, kickoff, *, phase="STATUS_FULL_TIME", completed=True):
    return {"id": mid, "date": kickoff, "competitions": [{"id": mid, "date": kickoff, "status": {
        "type": {"state": "post", "name": phase, "completed": completed}},
        "competitors": [{"homeAway": "home", "team": {"id": "1"}},
                        {"homeAway": "away", "team": {"id": "2"}}]}]}


def test_repeated_schedule_row_cannot_manufacture_five_prior_matches():
    match = _past_event("77", "2026-12-08T20:00Z")
    cutoff = IK.utc("2026-12-11T19:00Z")
    assert M.completed_league_events({"events": [match] * 5}, cutoff) == ["77"]


def test_history_excludes_void_too_recent_or_conflicting_kickoffs():
    cutoff = IK.utc("2026-12-11T19:00Z")
    good = _past_event("1", "2026-12-08T20:00Z")
    conflict = [_past_event("2", "2026-12-08T20:00Z"), _past_event("2", "2026-12-08T21:00Z")]
    void = _past_event("3", "2026-12-08T20:00Z", phase="STATUS_CANCELED")
    too_recent = _past_event("4", "2026-12-11T18:40Z")
    explicit_not_finished = _past_event("5", "2026-12-08T20:00Z", completed=False)
    assert M.completed_league_events({"events": [good, *conflict, void, too_recent, explicit_not_finished]}, cutoff) == ["1"]


def test_team_history_does_not_accept_shifted_or_unfinished_summary(tmp_path):
    mod = _script()
    espn = mod.Espn(cache=tmp_path, session=object(), pause=0)
    match = _past_event("77", "2026-12-08T20:00Z")
    valid = {**M.summary_starters(_summary(_xi("H"), _xi("A"))), "event_id": "77", "state": "post",
             "phase": "FT", "kickoff": match["date"]}
    espn.get = lambda *a, **k: {"events": [match]}
    cutoff = IK.utc("2026-12-11T19:00Z")
    for invalid in ({"kickoff": "2026-12-08T20:30Z"}, {"state": "in"}, {"event_id": "88"},
                    {"home": {**valid["home"], "team_id": "3"}}, {"away": {**valid["away"], "team_id": "1"}}):
        espn.past_starters = lambda _eid: {**valid, **invalid}
        assert espn.team_history("eng.1", "1", cutoff) == []
    espn.past_starters = lambda _eid: valid
    assert espn.team_history("eng.1", "1", cutoff) == [_xi("H")]


def test_unverifiable_legacy_cache_is_refetched(tmp_path, monkeypatch):
    import json

    mod = _script()
    espn = mod.Espn(cache=tmp_path, session=object(), pause=0)
    preview = M.summary_starters(_summary(_xi("H"), _xi("A")))
    (tmp_path / "77.json").write_text(json.dumps({k: preview[k] for k in ("home", "away")}), encoding="utf-8")
    modern = {**preview, "event_id": "77", "state": "post", "phase": "FT"}
    calls = []
    monkeypatch.setattr(espn, "starters", lambda eid: calls.append(eid) or modern)
    assert espn.past_starters("77")["event_id"] == "77"
    assert espn.past_starters("77")["event_id"] == "77" and calls == ["77"]


@pytest.mark.parametrize("with_goal_source", [True, False])
def test_early_price_trial_is_frozen_separately_and_graded(tmp_path, monkeypatch, with_goal_source):
    mod = _script()
    mod._ISLENEN.clear()
    monkeypatch.setattr(M.kh, "load_effects", lambda: EFFECTS)
    led = _ledger(tmp_path, fetched="2026-12-11T18:55:00+00:00")
    rec, = led.read("tahminler")
    early = {**rec, "x12_kickoff_utc": rec["kickoff_utc"],
             "ou25_kickoff_utc": rec["kickoff_utc"], "ou25_fetched_utc": "2026-12-11T18:44Z",
             "fetched_utc": "2026-12-11T18:30Z", "kayit_utc": "2026-12-11T18:44:30Z"}
    if with_goal_source:
        early["ou25_source"] = "Pinnacle"
    led.append("fiyatlar", [early])
    args = argparse.Namespace(kok=led.root, cikti=tmp_path / "c", ufuk=100, defter=True)
    now = IK.utc("2026-12-11T19:00Z")
    [row] = mod.run_once(args, espn=FakeEspn(), now=now, load_refs=lambda: None)
    assert row["uygulandi"] is False and row["once"] == row["sonra"]
    staged = row["erken_fiyat_deneyi"]
    assert staged["fiyat_utc"] == IK.iso(IK.utc(early["fetched_utc"]))
    assert staged["once"] != staged["sonra"] and led.read("kadro") == [row]
    result = {"id": rec["id"], "kickoff_utc": rec["kickoff_utc"], "kayit_utc": "2026-12-11T22:00Z",
              "ft": [0, 2]}
    joint = IK.KADRO_JOINT
    if not with_goal_source:
        assert joint not in staged["once"]["kapanis"] and joint not in staged["sonra"]["kapanis"]
        assert IK.kadro_trial_scores([row], [result])["sonuclanan"] == 1
        return
    for side in ("once", "sonra"):
        book = staged[side]["kapanis"]
        assert 0 < book[joint] <= min(book["2.5 Üst"], book["KG Var"])
        assert abs(book[joint] - book["2.5 Üst"] * book["KG Var"]) > .001
    def joint_rows(trial):
        stats = IK.kadro_trial_scores([{**row, "erken_fiyat_deneyi": trial}], [result])
        return [g for g in stats["gruplar"] if g["pazar"] == joint]
    assert joint_rows(staged)[0]["n"] == 1
    assert not joint_rows({**staged, "ou25_fiyat_utc": "2026-12-11T18:46Z"})
    assert not joint_rows({k: v for k, v in staged.items() if k != "ou25"})
    assert not joint_rows({**staged, "once": {"kapanis": {"KG Var": .6, "2.5 Üst": .6}}})
    assert IK.kadro_trial_scores([row], [result])["sonuclanan"] == 1
    assert IK.kadro_trial_scores([row], [result])["gruplar"][0]["fark"] < 0


def test_early_price_trial_requires_fixture_proof_and_will_not_borrow_late_totals(tmp_path):
    mod = _script()
    rec, = _ledger(tmp_path).read("tahminler")
    now = IK.utc("2026-12-11T19:00Z")
    early = {**rec, "x12_kickoff_utc": rec["kickoff_utc"],
             "ou25_kickoff_utc": rec["kickoff_utc"], "ou25_fetched_utc": "2026-12-11T18:55Z",
             "fetched_utc": "2026-12-11T18:30Z", "kayit_utc": "2026-12-11T18:56Z"}
    assert mod.early_lineup_price(rec, [early], now)["ou25"] is None
    for invalid in ({"x12_kickoff_utc": None}, {"fetched_utc": "2026-12-11T16:59Z"},
                    {"kayit_utc": "2026-12-11T19:01Z"}, {"fetched_utc": "2026-12-11T18:45Z"}):
        assert mod.early_lineup_price(rec, [{**early, **invalid}], now) == {}


def test_lineup_goalkeeper_subgroup_grades_joint_once_and_requires_both_roles():
    joint = IK.KADRO_JOINT
    row = dict(id="gk", kickoff_utc="2026-12-11T20:00Z", kayit_utc="2026-12-11T19:02Z",
               fiyat_utc="2026-12-11T18:30Z", ilk11_kabul_utc="2026-12-11T18:45Z",
               ou25_fiyat_utc="2026-12-11T18:30Z", ou25=[1.9, 1.9], uygulandi=True,
               eksik_grup={"ev": {"GK": 1}, "dep": {"GK": 0}},
               once={"kapanis": {joint: .4}}, sonra={"kapanis": {joint: .5}})
    final = dict(id="gk", kickoff_utc=row["kickoff_utc"], kayit_utc="2026-12-11T22:00Z", ft=[2, 1])
    stats = IK.kadro_scores([row, row], [final])
    assert stats["kaleci"][0]["n"] == 1 and stats["kaleci"][0]["fark"] < 0
    assert IK.kadro_scores([row], [{**final, "ft": [1, 1]}])["kaleci"][0]["fark"] > 0
    assert not IK.kadro_scores([{**row, "eksik_grup": {"ev": {"GK": 1}}}], [final])["kaleci"]
    assert not IK.kadro_scores([{**row, "ou25_fiyat_utc": None}], [final])["kaleci"]
