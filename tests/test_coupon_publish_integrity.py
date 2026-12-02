import copy
import datetime as dt
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))


@pytest.fixture
def source(tmp_path, monkeypatch):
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
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: ({i: {f"k{i}": 1.3} for i in range(1,4)}, {}))
    return nk, rows, area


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
    (day / "nesine_global.json").write_text(json.dumps({"matches": rows}))
    plan, _, _ = kk.run(day.name)
    assert not plan.tickets


def test_daily_and_csv_apply_total_and_six_leg_exception(source):
    import gunluk_tahmin as gd
    import ai_cikti_dogrula as ad
    rows = [dict(kupon="kupon_X",kupon_no="1",nesine_kodu=str(i),secim_adi="MS 1",mac=f"Match {i}",
                 nesine_oran="1.80",olasilik=".80") for i in range(6)]
    assert any("20" in x for x in gd.audit_coupons(rows)["coupons"][0]["ihlaller"])
    for r in rows:
        r["nesine_oran"] = "1.30"
    assert not gd.audit_coupons(rows)["ok"]
    assert ad.audit_coupon_rows(rows)[0]["ihlaller"]


def test_kasa_abstains_if_second_live_check_changes_selection(source, monkeypatch):
    nk, rows, area = source
    import kasa_koruma as kk
    monkeypatch.setattr(kk, "ai_area", lambda _: area)
    initial = {i: {f"k{i}": 1.3} for i in range(1, 4)}
    changed = {**initial, 1: {"k1": 1.25}}
    reads = iter(((initial, {}), (changed, {})))
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: next(reads))
    day = area / dt.datetime.now(nk.TSI).date().isoformat()
    day.mkdir(parents=True)
    (day / "nesine_global.json").write_text(json.dumps({"matches": rows}))
    plan, _, _ = kk.run(day.name)
    assert not plan.tickets
    assert plan.total_staked_tl == 0
    assert any("Son canlı" in note for note in plan.notes)


def test_six_leg_exception_does_not_override_maximum_total(source):
    import gunluk_tahmin as gd
    import ai_cikti_dogrula as ad
    rows = [dict(kupon="kupon_X",kupon_no="1",nesine_kodu=str(i),secim_adi="MS 1",mac=f"Match {i}",
                 nesine_oran="1.30",olasilik=".80") for i in range(6)]
    assert gd.audit_coupons(rows, six_leg_stems={"kupon_X"})["ok"]
    assert not ad.audit_coupon_rows(rows, six_leg_stems={"kupon_X"})[0]["ihlaller"]
    for row in rows:
        row["nesine_oran"] = "1.8"
    assert not gd.audit_coupons(rows, six_leg_stems={"kupon_X"})["ok"]
    assert ad.audit_coupon_rows(rows, six_leg_stems={"kupon_X"})[0]["ihlaller"]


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
