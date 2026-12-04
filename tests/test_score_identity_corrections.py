"""Corrections, fixture-evidence requirements and duplicate receipts."""
import datetime as dt
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import getiri_raporu as returns
import gun_degerlendirme as evaluations
import sonuc_defteri as ledger
from quantfoot.data.nesine import _merge_score_result, parse_results

KO = "2026-12-04T19:00:00+03:00"
DATE = "2026-12-04"


def _result(ft, **kwargs):
    return dict(state="bitti", completed=True, status="MS", ft90=ft, ht=[0, 0],
                result_source="Nesine", home="A", away="B", kickoff_iso=KO, **kwargs)


def test_recent_official_correction_replaces_current_grade_and_preserves_history(tmp_path):
    leg = dict(code=1, name="MS 1", match="A - B", kickoff_iso=KO, market="MS", odds=1.40, p=.80)
    coupons = [dict(id="test", date=DATE, legs=[leg])]
    original = ledger.grade_coupons(coupons, {1: _result([1, 0])})
    assert coupons[0]["status"] == "kazandı" and ledger.append_ledger(tmp_path, original) == 1
    wrong = dict(_result([0, 1]), away="Another team")
    assert ledger.grade_coupons(coupons, {1: wrong}) == []
    assert ledger.grade_coupons(coupons, {1: dict(wrong, away="B", result_source="FotMob")}) == []
    corrected = ledger.grade_coupons(coupons, {1: _result([0, 1])})
    assert coupons[0]["status"] == "kaybetti" and ledger.append_ledger(tmp_path, corrected) == 1
    assert ledger.append_ledger(tmp_path, corrected) == 0
    assert len(ledger.read_ledger(tmp_path)) == 1 and ledger.read_ledger(tmp_path)[0]["won"] == "0"
    history = json.loads(ledger.ledger_path(tmp_path).with_name("bacak_duzeltmeleri.jsonl").read_text(encoding="utf-8"))
    assert history["previous"]["won"] == "1" and history["replacement"]["won"] == 0


def test_verified_metrics_reject_changed_or_unbound_fixture():
    row = dict(nesine_kodu="1", mac="A - B", kickoff_iso=KO, secim_adi="MS 1",
               olasilik_1=".8", olasilik_X=".1", olasilik_2=".1")
    valid = _result([1, 0])
    def scores(result):
        return evaluations._verified_metrics({"1": row}, {1: result})
    assert scores(valid)["hits"] == 1
    assert scores(dict(valid, home="Other"))["n_1x2"] == 0
    assert scores(dict(valid, kickoff_iso="2026-12-04T20:00:00+03:00"))["n_1x2"] == 0
    date_only = dict(valid, fixture_dates=[DATE])
    del date_only["kickoff_iso"]
    assert scores(date_only)["hits"] == 1
    assert scores(dict(date_only, fixture_dates=["2026-12-05"]))["hits"] == 0
    assert scores({k: v for k, v in valid.items() if k not in ("home", "away", "kickoff_iso")})["hits"] == 0


def test_parser_preserves_fixture_identity_and_marks_conflicting_teams():
    m = {"C": 1, "HN": "A", "AN": "B", "ESD": round(dt.datetime.fromisoformat(KO).timestamp()*1000),
         "ST": "MS", "ES": [{"T": 2, "H": 0, "A": 0}, {"T": 3, "H": 1, "A": 0}]}
    official = parse_results({"d": [m]})[1]
    assert official["home"] == "A" and official["kickoff_iso"] == KO
    assert parse_results({"d": [m, dict(m, HN="Other")]})[1]["result_conflict"]
    duplicate = _merge_score_result(dict(official, fixture_dates=[DATE]), dict(official, fixture_dates=["2026-12-05"]))
    assert duplicate["fixture_dates"] == [DATE, "2026-12-05"]


def test_roi_counts_duplicate_receipt_once_and_isolates_conflicting_amounts(tmp_path):
    area = tmp_path / "defter"; area.mkdir()
    receipt = "coupon_id,stake_tl,coupon_screen,payout_tl\nR1,100,kazandı,160\n"
    for name in ("placed_bets_one.csv", "placed_bets_two.csv"):
        (area / name).write_text(receipt, encoding="utf-8")
    report = returns.ledger(tmp_path)
    assert (report.n, report.stake, report.payout) == (1, 100, 160)
    (area / "placed_bets_two.csv").write_text(receipt.replace("160", "155"), encoding="utf-8")
    report = returns.ledger(tmp_path)
    assert report.n == report.unknown_n == 1 and report.settled_n == 0


def test_roi_ignores_result_conflicts_on_normal_picks(tmp_path):
    (tmp_path / "takip_kayit.json").write_text(json.dumps({"1": {"s": {"MS 1": [.8, 1.40, True]}}}), encoding="utf-8")
    target = tmp_path / "takip_sonuc.json"
    for flags in ({"completed": True, "result_conflict": True}, {"completed": "true"}, {"completed": True}):
        target.write_text(json.dumps({"1": {**flags, "won": {"MS 1": True}}}), encoding="utf-8")
        stats = returns.selection_returns([tmp_path])
        assert bool(stats["fiyat"]) == (flags == {"completed": True})


def test_live_nesine_wire_names_and_two_zones_of_same_clock():
    # Same field shape served by GetUnliveMatches: long/display aliases and UTC/TSİ timestamps.
    from quantfoot.data.fixture_time import result_matches_fixture
    raw = {"C": 1, "HT": "Deportes Recoleta", "HTTR": "CD Recoleta",
           "AT": "San Luis", "ATTR": "San L. De Quillota",
           "matchDate": "2026-12-02T22:00:00Z", "MD": "2026-12-03T01:00:00+03:00",
           "ST": "MS", "ES": [{"T": 2, "H": 0, "A": 0}, {"T": 3, "H": 1, "A": 0}]}
    parsed = parse_results({"d": [raw]})[1]
    assert parsed["completed"] and parsed["kickoff_iso"] == raw["MD"]
    leg = dict(match="CD Recoleta - San L. De Quillota", kickoff_iso=raw["matchDate"])
    assert result_matches_fixture(leg, parsed, require_evidence=True)
    assert not result_matches_fixture(dict(leg, match="CD Recoleta U19 - San L. De Quillota"),
                                      parsed, require_evidence=True)
    merged = ledger.merge_tracking_result({}, parsed)
    assert result_matches_fixture(leg, merged, require_evidence=True)
    inconsistent = parse_results({"d": [dict(raw, MD="2026-12-03T02:00:00+03:00")]})[1]
    assert inconsistent["result_conflict"] and not inconsistent["completed"]
