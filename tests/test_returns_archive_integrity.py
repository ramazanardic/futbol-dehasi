import json

import getiri_raporu as report


def _write(root, date, row, *, won=True):
    day = root / date
    day.mkdir()
    (day / "takip_kayit.json").write_text(json.dumps({"1": row}), encoding="utf-8")
    (day / "takip_sonuc.json").write_text(json.dumps({"1": {
        "completed": True, "won": {"MS 1": won}, "stake_settlements": {"AH Ev +0.25": "half_win"},
    }}), encoding="utf-8")
    return day


def test_late_rows_never_grade_legacy_or_stake_sensitive_markets(tmp_path):
    day = _write(tmp_path, "2026-12-04", {
        "home": "A", "away": "B", "kickoff_iso": "2026-12-04T15:00:00Z",
        "recorded": "2026-12-04T18:01:00+03:00",
        "s": {"MS 1": [.8, 2., 0], "AH Ev +0.25": [.7, 2., 0]},
    })
    assert not any(report.selection_returns([day]).values())
    assert not report.stake_sensitive_returns([day])


def test_cross_day_snapshot_duplicates_use_earliest_known_quote(tmp_path):
    base = {"home": "A", "away": "B", "kickoff_iso": "2026-12-05T00:00:00Z"}
    r1 = _write(tmp_path, "2026-12-04", dict(base,
        recorded="2026-12-04T23:30:00Z", s={"MS 1": [.8, 2., 0], "AH Ev +0.25": [.7, 2., 0]}))
    r2 = _write(tmp_path, "2026-12-05", dict(base, kickoff_iso="2026-12-05T03:00:00+03:00",
        recorded="2026-12-05T02:50:00+03:00", s={"MS 1": [.8, 3., 0], "AH Ev +0.25": [.7, 3., 0]}))
    counts = {}
    assert report.selection_returns([r2, r1], timing_counts=counts)["fiyat"]["model"] == [1, 1., 1]
    assert report.stake_sensitive_returns([r2, r1], timing_counts=counts) == {"half_win": (1, .5)}
    assert counts == {"prematch": 2}


def test_unverified_history_is_explicitly_marked(tmp_path):
    day = _write(tmp_path, "2026-12-04", {"s": {"MS 1": [.8, 2., 0]}})
    counts = {}
    summary = report.selection_returns([day], timing_counts=counts)
    md = report.to_markdown([day], summary, report.LedgerSummary(), timing_counts=counts)
    assert counts == {"unknown": 1}
    assert "doğrulanamayan eski kayıt: 1" in md


def test_same_filename_merges_distinct_receipts_and_counts_same_id_once(tmp_path):
    shared = tmp_path / "shared"
    shared.mkdir()
    own = tmp_path / "defter"
    own.mkdir()
    header = "coupon_id,stake_tl,coupon_screen,payout_tl\n"
    (shared / "placed_bets_day.csv").write_text(header + "A,100,Kazandı,200\n", encoding="utf-8")
    local = own / "placed_bets_day.csv"
    local.write_text(header + "A,100,Kazandı,200\nB,150,Kaybetti,0\n", encoding="utf-8")
    led = report.ledger(tmp_path, shared)
    assert (led.n, led.stake, led.payout, led.unknown_n) == (2, 250, 200, 0)
    local.write_text(header + "A,100,Kazandı,160\nB,150,Kaybetti,0\n", encoding="utf-8")
    led = report.ledger(tmp_path, shared)
    assert (led.n, led.stake, led.payout, led.unknown_n) == (2, 150, 0, 1)
