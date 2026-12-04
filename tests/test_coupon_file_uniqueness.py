from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import ai_tahmin
import kupon_dosyalari as files
import kupon_kontrol as watch
import nesine_kupon as build

DATE = "2026-12-04"
NOW = dt.datetime(2026, 12, 4, 11, 0, tzinfo=dt.timezone(dt.timedelta(hours=3)))


def export_payload(mode, code):
    return {"mode": mode, "created": NOW.isoformat(), "decision_utc": NOW.isoformat(),
            "coupons": [{"nesine_odds": 1.41, "probability": .78, "legs": [{
                "code": code, "name": "MS 1", "match": f"A{code} - B", "market": "Maç Sonucu",
                "selection": "1", "kickoff": f"{DATE} 16:00", "odds": 1.41, "p": .78}]}]}


def test_new_same_minute_publications_do_not_overwrite_under_concurrency(tmp_path):
    day = tmp_path / DATE
    day.mkdir()
    legacy = day / "kupon_5.5x_iyms_1100.json"
    legacy.write_text("old record")
    with ThreadPoolExecutor(4) as pool:
        paths = list(pool.map(lambda i: files.publish_coupon_files(day, 5.5, "iyms", NOW,
                              export_payload("banko" if i % 2 == 0 else "risk", i), f"md {i}"), range(6)))
    assert len(set(paths)) == 6 and legacy.read_text() == "old record"
    for p in paths:
        assert files.coupon_group(p) == ("5.5x", "iyms")
        leg = json.loads(p.read_text())["coupons"][0]["legs"][0]
        assert p.with_suffix(".md").read_text() == f"md {leg['code']}"


def test_modes_are_independent_in_csv_watcher_and_previous_exposure(tmp_path, monkeypatch):
    day = tmp_path / DATE
    banko = files.publish_coupon_files(day, 5, "karma", NOW, export_payload("banko", 1), "md")
    risk = files.publish_coupon_files(day, 5, "karma", NOW, export_payload("risk", 2), "md")
    newest_banko = files.publish_coupon_files(day, 5, "karma", NOW, export_payload("banko", 3), "md")
    assert set(files.latest_coupons(day).values()) == {newest_banko, risk}
    assert banko.is_file()
    assert {r["nesine_kodu"] for r in ai_tahmin.coupon_rows(DATE, tmp_path)} == {2, 3}

    monkeypatch.setattr(watch, "AREA", tmp_path)
    monkeypatch.setattr(build, "AI_AREA", tmp_path)
    assert watch.active_coupons(DATE) == {risk.stem, newest_banko.stem}
    assert {r["code"] for r in build.prior_coupon_legs(DATE, 5, mode="banko")} == {2}
    assert {r["code"] for r in build.prior_coupon_legs(DATE, 5, mode="risk")} == {3}
