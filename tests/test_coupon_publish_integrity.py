import copy
import datetime as dt
import json
import sys
from pathlib import Path

import pytest
from quantfoot.data.arastirma_notu import load_day as real_load_day

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))


@pytest.fixture
def source(tmp_path, monkeypatch, request):
    monkeypatch.setenv("QUANTFOOT_AI", "chatgbttahmin")
    import nesine_kupon as nk
    import ai_tahmin
    now = dt.datetime.now(nk.TSI)
    future = now + dt.timedelta(hours=2)
    rows = [dict(status="fiyatlandı", reference="Pinnacle", ref_fetched_utc=now.isoformat(),
                 kickoff_iso=future.isoformat(), kickoff=future.strftime("%Y-%m-%d %H:%M"), code=i,
                 league="İngiltere Premier Lig", home=f"Ev{i}", away=f"Dep{i}", selections=[
                     dict(name="MS 1", key=f"k{i}", market="Maç Sonucu", selection="1", odds=1.3,
                          direct=True, fair_prob=.83, ev=.079, mbs=1)]) for i in range(1, 4)]
    area = tmp_path / "test" / "owned"
    monkeypatch.setattr(nk, "DAILY", area)
    monkeypatch.setattr(nk, "AI_AREA", area)
    monkeypatch.setattr(nk, "analyze_day", lambda *a, **k: (copy.deepcopy(rows), {}, []))
    monkeypatch.setattr(nk, "load_live_calibration", lambda: None)
    monkeypatch.setattr(nk.AN, "load_day", lambda *a, **k: {})
    monkeypatch.setattr(ai_tahmin, "export", lambda *a, **k: None)
    if not getattr(request, "param", False):
        monkeypatch.setattr(nk, "read_bulletin_odds", lambda: ({i: {f"k{i}": 1.3} for i in range(1,4)}, {}))
    return nk, rows, area


def _book(nk, rows, *, price_override=None, shift_hours=0, observed_at=None):
    book = nk.BulletinOdds()
    observed_at = observed_at or dt.datetime.now(nk.TSI)
    for m in rows:
        s = m["selections"][0]
        code, key = m["code"], s["key"]
        price = (price_override or {}).get(code, s["odds"])
        ko = dt.datetime.fromisoformat(m["kickoff_iso"]) + dt.timedelta(hours=shift_hours)
        book[code] = {key: price}
        book.quotes[code, key] = nk.BulletinQuote(price, observed_at, ko, nk.fixture_teams(m["home"], m["away"]))
    return book


@pytest.mark.parametrize("args", [["--hedef","10","--yontem","guvenli"],["--hedef","2","--min-oran","1.5"]])
def test_no_publish_under_requested_target_or_minimum(source, args):
    nk, _, area = source
    assert nk.main(args + ["--adet", "1"]) is None
    assert not list(area.rglob("kupon_*.json"))


def test_missing_member_rejected_despite_valid_scalar(source):
    nk, rows, _ = source
    m = dict(rows[0], reference_members=[{"source": "Pinnacle", "at": rows[0]["ref_fetched_utc"]},
                                           {"source": "Betfair", "at": None}])
    assert nk.price_age_hours(m, dt.datetime.now(nk.TSI)) is None


def test_kasa_fails_closed_without_prices(source, monkeypatch):
    nk, rows, area = source
    import kasa_koruma as kk
    monkeypatch.setattr(kk, "ai_area", lambda _: area)
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: ({}, {}))
    day = area / dt.datetime.now(nk.TSI).date().isoformat()
    day.mkdir(parents=True)
    (day / "nesine_global.json").write_text(json.dumps({"matches": rows}), encoding="utf-8")
    plan, _, _ = kk.run(day.name)
    assert not plan.tickets


def test_daily_and_csv_apply_total_and_six_leg_exception(source):
    import gunluk_tahmin as gd
    import ai_cikti_dogrula as ad
    rows = [dict(kupon="kupon_X",kupon_no="1",nesine_kodu=str(i),secim_adi="MS 1",mac=f"Match {i}",
                 nesine_oran="1.80",olasilik=".80") for i in range(6)]
    assert not any("toplam oran" in x for x in gd.audit_coupons(rows)["coupons"][0]["ihlaller"])
    for r in rows:
        r["nesine_oran"] = "1.30"
    assert not gd.audit_coupons(rows)["ok"]
    assert ad.audit_coupon_rows(rows)[0]["ihlaller"]


def test_kasa_abstains_if_second_live_check_changes_selection(source, monkeypatch):
    nk, rows, area = source
    import kasa_koruma as kk
    monkeypatch.setattr(kk, "ai_area", lambda _: area)
    initial = _book(nk, rows)
    changed = _book(nk, rows, price_override={1: 1.25})
    reads = iter(((initial, {}), (changed, {})))
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: next(reads))
    day = area / dt.datetime.now(nk.TSI).date().isoformat()
    day.mkdir(parents=True)
    (day / "nesine_global.json").write_text(json.dumps({"matches": rows}), encoding="utf-8")
    plan, _, _ = kk.run(day.name)
    assert not plan.tickets
    assert plan.total_staked_tl == 0
    assert any("Son canlı" in note for note in plan.notes)


def test_six_leg_exception_has_no_total_odds_cap(source):
    import gunluk_tahmin as gd
    import ai_cikti_dogrula as ad
    rows = [dict(kupon="kupon_X",kupon_no="1",nesine_kodu=str(i),secim_adi="MS 1",mac=f"Match {i}",
                 nesine_oran="1.30",olasilik=".80") for i in range(6)]
    assert gd.audit_coupons(rows, six_leg_stems={"kupon_X"})["ok"]
    assert not ad.audit_coupon_rows(rows, six_leg_stems={"kupon_X"})[0]["ihlaller"]
    for row in rows:
        row["nesine_oran"] = "1.8"  # 1,8^6 ≈ 34: 4 Ara'dan beri toplam oran tavanı yok
    assert gd.audit_coupons(rows, six_leg_stems={"kupon_X"})["ok"]
    assert not ad.audit_coupon_rows(rows, six_leg_stems={"kupon_X"})[0]["ihlaller"]


def test_persisted_threshold_metadata_blocks_old_partial_coupon(source):
    import gunluk_tahmin as gd
    import ai_cikti_dogrula as ad
    rows = [dict(kupon="kupon_X", kupon_no="1", nesine_kodu=str(i), secim_adi="MS 1", mac=f"Match {i}",
                 nesine_oran="1.30", olasilik=".80") for i in range(3)]
    meta = {"kupon_X":{"target":10, "hard_min_odds":1.5}}
    daily = gd.audit_coupons(rows, metadata_by_stem=meta)
    csv = ad.audit_coupon_rows(rows, metadata_by_stem=meta)
    assert not daily["ok"]
    assert len(csv[0]["ihlaller"]) == 2


def test_kasa_respects_active_ai_research_veto(source, monkeypatch):
    nk, rows, area = source
    import kasa_koruma as kk
    monkeypatch.setattr(kk, "ai_area", lambda _: area)
    monkeypatch.setattr(kk.AN, "load_day", real_load_day)
    quote = _book(nk, rows)
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: (quote, {}))
    day = area / dt.datetime.now(nk.TSI).date().isoformat()
    day.mkdir(parents=True)
    notes = area / "arastirma" / day.name
    notes.mkdir(parents=True)
    for i in range(1, 4):
        (notes / f"{i}.json").write_text(json.dumps({"mac": {"kod": i, "ev": rows[i-1]["home"], "dep": rows[i-1]["away"], "saat": rows[i-1]["kickoff_iso"]},
            "bacak_kararlari": [{"secim": "*", "karar": "veto", "gerekce": "Doğrulanamadı"}]}), encoding="utf-8")
    (day / "nesine_global.json").write_text(json.dumps({"matches": rows}), encoding="utf-8")
    plan, _, _ = kk.run(day.name)
    assert not plan.tickets
    assert plan.total_staked_tl == 0


def test_common_banko_gate_enforces_numeric_threshold_without_csv_context():
    from quantfoot.coupons.coupon_rules import leg_decision
    leg = dict(name="3.5 Alt", odds=1.42, p=.72, league="Portekiz Liga Portugal", reference="Pinnacle")
    result = leg_decision(leg)
    assert not result.ok and any("eşiği" in reason for reason in result.reasons)


def test_daily_live_audit_rejects_nonfinite_quote_and_handles_invalid_kickoff(source):
    import gunluk_tahmin as gt
    nk, _, _ = source
    now = dt.datetime.now(nk.TSI)
    rows = [dict(kupon="kupon_X", kupon_no="1", nesine_kodu=str(i), mac=f"M{i}",
                 secim_adi="MS 1", nesine_oran="1.45", olasilik=".82") for i in (1, 2)]
    key = lambda i: ("kupon_X", "1", str(i), "MS 1")
    saved = {key(1): dict(key="s", kickoff=(now + dt.timedelta(hours=3)).isoformat(), code=1),
             key(2): dict(key="s", kickoff="hatalı", code=2)}
    odds = {1: {"s": float("nan")}, 2: {"s": 1.45}}
    audit = gt.audit_coupons(rows, live_legs=saved, live_odds=odds, now=now)
    issues = audit["coupons"][0]["ihlaller"]
    assert not audit["ok"]
    assert any("M1" in issue and "doğrulanamadı" in issue for issue in issues)
    assert any("M2" in issue and "başlama saati" in issue for issue in issues)


@pytest.mark.parametrize("branch,dirty", [("dot/test", ""), ("main", " M notes.txt")])
def test_coupon_price_refresh_does_not_incorporate_updates_in_unrelated_worktree(monkeypatch, source, branch, dirty):
    import subprocess
    from types import SimpleNamespace
    nk, _, _ = source
    calls = []
    def git(cmd, **kwargs):
        calls.append(cmd)
        if cmd[:3] == ["git", "branch", "--show-current"]:
            return SimpleNamespace(returncode=0, stdout=branch + "\n", stderr="")
        if cmd[:3] == ["git", "status", "--porcelain=v1"]:
            return SimpleNamespace(returncode=0, stdout=dirty, stderr="")
        return SimpleNamespace(returncode=0, stdout="", stderr="")
    monkeypatch.setattr(subprocess, "run", git)
    reply = nk.refresh_global_data()
    assert reply != "güncel"
    assert calls and all(cmd[1] in ("branch", "status") for cmd in calls)


def test_coupon_price_refresh_only_fast_forwards_clean_main(monkeypatch, source):
    import subprocess
    from types import SimpleNamespace
    nk, _, _ = source
    calls = []
    def git(cmd, **kwargs):
        calls.append(cmd)
        return SimpleNamespace(returncode=0, stdout="main\n" if cmd[1] == "branch" else "", stderr="")
    monkeypatch.setattr(subprocess, "run", git)
    assert nk.refresh_global_data() == "güncel"
    assert ["git", "fetch", "-q", "origin", "main"] in calls
    assert ["git", "merge", "--ff-only", "-q", "FETCH_HEAD"] in calls
    assert not any(cmd[1] == "pull" for cmd in calls)


def test_final_publish_guard_uses_numeric_market_floor(source):
    nk, _, _ = source
    legs = [dict(code=i, name="3.5 Alt", odds=1.42, p=.72, direct=True, league="Portekiz Liga Portugal",
                 reference="Pinnacle", match=f"M{i}") for i in (1, 2, 3)]
    kept, notes = nk.apply_mode_guard([{"legs": legs}], "banko")
    assert not kept
    assert any("eşiği" in note for note in notes)


@pytest.mark.parametrize("source", [True], indirect=True)
@pytest.mark.parametrize("shift_hours", [0, 1])
def test_published_quote_must_match_the_feed_fixture_before_kickoff(source, monkeypatch, shift_hours):
    nk, rows, _ = source
    from quantfoot.data.nesine import NesineEvent, NesineSelection

    event_rows = [NesineEvent(m["code"], m["home"], m["away"],
                              dt.datetime.fromisoformat(m["kickoff_iso"]) + dt.timedelta(hours=shift_hours),
                              1, [NesineSelection(1, "Maç Sonucu", "1", "MS 1", 1.3)]) for m in rows]
    monkeypatch.setattr("time.sleep", lambda _: None)
    monkeypatch.setattr(nk, "fetch_bulletin", lambda: event_rows)
    monkeypatch.setattr(nk, "parse_bulletin", lambda payload: payload)
    monkeypatch.setattr(nk, "selection_key", lambda selection: "1|MS 1|0")
    for m in rows:
        m["selections"][0]["key"] = "1|MS 1|0"
        m["selections"][0]["clv_ref_source"] = "Pinnacle"
    date = dt.datetime.now(nk.TSI).date().isoformat()
    path = nk.main(["--tarih", date, "--hedef", "1.60", "--adet", "1", "--no-pull"], review=lambda *_: True)
    if shift_hours:
        assert path is None
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    decision = dt.datetime.fromisoformat(data["decision_utc"])
    provenance = data["run_record"]
    assert provenance["profile"] == "chatgbttahmin"
    assert provenance["mode"] == data["mode"] and provenance["inputs"]["analysis_matches"] == len(rows)
    assert dt.datetime.fromisoformat(provenance["nesine_observations"]["last_utc"]) <= decision
    assert "Çalışma kaydı" in path.with_suffix(".md").read_text(encoding="utf-8")
    for leg in data["coupons"][0]["legs"]:
        assert leg["opening_reference"]["source"] == "Pinnacle"
        assert leg["opening_reference"]["fair_prob"] == .83
        assert leg["odds_source"] == "nesine_bulletin"
        assert dt.datetime.fromisoformat(leg["odds_observed_at"]) <= decision < dt.datetime.fromisoformat(leg["kickoff_iso"])


@pytest.mark.parametrize("path_kind", ["tekli", "kasa"])
@pytest.mark.parametrize("shift_final", [False, True])
def test_other_live_outputs_require_correct_fixture_quote(source, monkeypatch, path_kind, shift_final):
    nk, rows, area = source
    import kasa_koruma as kk
    import nesine_global as ng
    import tekli_liste as tl

    start = dt.datetime.now(nk.TSI)
    day = area / start.date().isoformat()
    day.mkdir(parents=True)
    (day / "nesine_global.json").write_text(json.dumps({"matches": rows}), encoding="utf-8")
    monkeypatch.setattr(kk, "ai_area", lambda _: area)
    monkeypatch.setattr(ng, "analyze_day", lambda *a, **kw: (copy.deepcopy(rows), {}, []))

    final = (_book(nk, rows, shift_hours=int(shift_final)), {})
    reads = iter([final] if path_kind == "tekli" else [(_book(nk, rows), {}), final])
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: next(reads))
    if path_kind == "tekli":
        result = tl.run(day.name, 1.20, 3)
        assert bool("Ev1 - Dep1" in result.read_text(encoding="utf-8")) is not shift_final
        payload = json.loads(result.with_suffix(".json").read_text(encoding="utf-8"))
        legs = payload["rows"]
    else:
        plan, _, path = kk.run(day.name)
        assert bool(plan.tickets) is not shift_final
        payload = json.loads(path.read_text(encoding="utf-8"))
        legs = [leg for ticket in payload["tickets"] for leg in ticket["legs"]]
        if shift_final:
            assert plan.total_staked_tl == 0
    assert bool(legs) is not shift_final
    for leg in legs:
        assert leg["odds_source"] == "nesine_bulletin"
        assert (dt.datetime.fromisoformat(leg["odds_observed_at"])
                <= dt.datetime.fromisoformat(payload["decision_utc"]) < dt.datetime.fromisoformat(leg["kickoff_iso"]))

@pytest.mark.parametrize("minutes,expected", [(-1, True), (1, False)])
def test_quote_cannot_come_from_the_future(source, minutes, expected):
    nk, rows, _ = source
    decision = dt.datetime.now(nk.TSI)
    book = _book(nk, rows, observed_at=decision + dt.timedelta(minutes=minutes))
    assert bool(nk.confirmed_quote(book, 1, "k1", rows[0]["kickoff_iso"], decision)) == expected


@pytest.mark.parametrize("source_name, expected", [("Betfair (TheOddsAPI)", True), ("Pinnacle Not A Source", False)])
def test_kasa_uses_verified_selection_source_not_match_headline(source, monkeypatch, source_name, expected):
    nk, rows, area = source
    import kasa_koruma as kk
    monkeypatch.setattr(kk, "ai_area", lambda _: area)
    for row in rows:
        row["selections"][0]["reference_members"] = [{"source": source_name, "at": row["ref_fetched_utc"]}]
    book = _book(nk, rows)
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: (book, {}))
    day = area / dt.datetime.now(nk.TSI).date().isoformat()
    day.mkdir(parents=True)
    (day / "nesine_global.json").write_text(json.dumps({"matches": rows}), encoding="utf-8")
    plan, _, path = kk.run(day.name)
    assert bool(plan.tickets) is expected
    if expected:
        for ticket in json.loads(path.read_text(encoding="utf-8"))["tickets"]:
            for leg in ticket["legs"]:
                assert leg["reference_sources"] == [source_name]


def test_kasa_bad_context_does_not_abort_remaining_fixtures(source, monkeypatch):
    nk, rows, area = source
    import kasa_koruma as kk
    monkeypatch.setattr(kk, "ai_area", lambda _: area)
    rows[0]["fair_1x2"] = [.8, "invalid", .1]
    rows[0]["selections"][0]["mbs"] = "invalid"
    book = _book(nk, rows)
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: (book, {}))
    day = area / dt.datetime.now(nk.TSI).date().isoformat()
    day.mkdir(parents=True)
    (day / "nesine_global.json").write_text(json.dumps({"matches": rows}), encoding="utf-8")
    plan, _, _ = kk.run(day.name, legs_per_ticket=2)
    assert plan.tickets
    assert {leg.match_id for t in plan.tickets for leg in t.legs} == {"2", "3"}


@pytest.mark.parametrize("threshold,should_publish", [(.90, False), (.80, True)])
def test_explicit_probability_floor_is_hard_through_publication(source, monkeypatch, threshold, should_publish):
    import ai_tahmin
    import kupon_kayit_denetimi

    nk, rows, area = source
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: (_book(nk, rows), {}))
    date = dt.datetime.now(nk.TSI).date().isoformat()
    path = nk.main(["--tarih", date, "--hedef", "1.60", "--adet", "1",
                    "--min-olasilik", str(threshold)], review=lambda *_: True)
    assert bool(path) is should_publish
    if not should_publish:
        assert not list(area.rglob("kupon_*.json"))
        return
    metadata = json.loads(path.read_text(encoding="utf-8"))
    assert metadata["hard_min_probability"] == threshold
    exported = ai_tahmin.coupon_rows(date, area)
    assert all(float(row["olasilik"]) >= threshold for row in exported)
    assert not kupon_kayit_denetimi.audit_saved_coupon(exported, metadata)["issues"]
    invalid = {**metadata, "hard_min_probability": .90}
    assert any("talep edilen olasılık tabanı" in issue
               for issue in kupon_kayit_denetimi.audit_saved_coupon(exported, invalid)["issues"])


def test_search_uses_fallback_when_prior_coupons_consume_first_tier(source, monkeypatch):
    nk, rows, _ = source
    base = copy.deepcopy(rows[0])
    rows[:] = []
    for i in range(1, 9):
        selection = {**base["selections"][0], "key": f"k{i}", "odds": 1.30 if i < 6 else 1.23}
        rows.append({**base, "code": i, "home": f"Ev{i}", "away": f"Dep{i}", "selections": [selection]})
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: (_book(nk, rows), {}))
    monkeypatch.setattr(nk, "prior_coupon_legs", lambda *a, **k: [{"code": i, "key": f"k{i}"} for i in range(1, 6)])
    date = dt.datetime.now(nk.TSI).date().isoformat()
    path = nk.main(["--tarih", date, "--hedef", "1.50", "--adet", "1"], review=lambda *_: True)
    assert path is not None
    coupon, = json.loads(path.read_text(encoding="utf-8"))["coupons"]
    assert coupon["nesine_odds"] == 1.51 and coupon["guard"]["ok"]
    assert all(leg["code"] in (6, 7, 8) and leg["odds"] == 1.23 for leg in coupon["legs"])
    assert nk.main(["--tarih", date, "--hedef", "1.50", "--adet", "1", "--min-oran", "1.25"],
                   review=lambda *_: True) is None


@pytest.mark.parametrize("source", [True], indirect=True)
def test_team_change_cannot_share_live_price_by_same_code_market_and_clock(source, monkeypatch):
    from quantfoot.data.nesine import NesineEvent, NesineSelection
    nk, rows, area = source
    def events(other):
        return [NesineEvent(m["code"], "Başka takım" if other else m["home"], m["away"],
                            dt.datetime.fromisoformat(m["kickoff_iso"]), 1,
                            [NesineSelection(m["code"], "MS", "1", "MS 1", 1.30)]) for m in rows]
    monkeypatch.setattr(nk, "parse_bulletin", lambda payload: payload)
    monkeypatch.setattr(nk, "selection_key", lambda s: f"k{s.market_id}")
    reads = iter((events(False), events(True)))
    monkeypatch.setattr(nk, "fetch_bulletin", lambda: next(reads))
    assert nk.read_bulletin_odds(gap_s=0) == ({}, {})
    # Even when both reads agree, they cannot price a different earlier fixture.
    monkeypatch.setattr(nk, "fetch_bulletin", lambda: events(True))
    monkeypatch.setattr("time.sleep", lambda _: None)
    date = dt.datetime.now(nk.TSI).date().isoformat()
    assert nk.main(["--tarih", date, "--hedef", "1.60", "--adet", "1"]) is None
    assert not list(area.rglob("kupon_*.json"))


def test_registry_exposure_is_applied_before_optimization(source, monkeypatch):
    nk, rows, area = source
    rows[0]["selections"][0].update(fair_prob=.88, ev=.144)
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: (_book(nk, rows), {}))
    nk.KM.save_placed(area, [dict(id="open", status="açık",
                                  legs=[dict(code=1, kickoff_iso=rows[0]["kickoff_iso"])])])
    date = dt.datetime.now(nk.TSI).date().isoformat()
    path = nk.main(["--tarih", date, "--hedef", "1.60", "--adet", "1"])
    assert path is not None
    assert {leg["code"] for leg in json.loads(path.read_text(encoding="utf-8"))["coupons"][0]["legs"]} == {2, 3}


@pytest.mark.parametrize("source", [True], indirect=True)
@pytest.mark.parametrize("delay,should_publish", [(5, True), (20, False)])
def test_final_reference_age_is_checked_again_at_decision(source, monkeypatch, delay, should_publish):
    nk, rows, area = source
    stamp = dt.datetime.now(nk.TSI)
    for row in rows:
        row["selections"][0]["reference_members"] = [
            {"source": "Pinnacle", "at": (stamp - dt.timedelta(hours=2, minutes=50)).isoformat()},
            {"source": "Smarkets", "at": stamp.isoformat()},
        ]
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: (_book(nk, rows, observed_at=stamp), {}))
    monkeypatch.setattr(nk, "_utc_now", lambda: stamp + dt.timedelta(minutes=delay))
    path = nk.main(["--tarih", stamp.date().isoformat(), "--hedef", "1.60", "--adet", "1", "--no-pull"],
                   review=lambda *_: True)
    assert bool(path) == should_publish
    assert bool(list(area.rglob("kupon_*.json"))) == should_publish
