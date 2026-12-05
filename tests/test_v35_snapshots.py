import datetime as dt
import json

import pytest

from mac_onu_uc_karsilastirma import _exclusive_json, main
from quantfoot.evaluation import v35_snapshots as v35
from quantfoot.evaluation.matchday_triplet import History, fingerprint
from test_matchday_triplet import KO, REV, archive, final, match


def packet(window="t60", *, proof=True, fresh=True, goals=True, impossible=False):
    at = KO - v35.WINDOWS[window]
    time = at.isoformat()
    raw = match(league="L", ref_1x2=[2.8, 3.8, 2.8], nesine_captured_utc=time,
                ref_1x2_members=[{"source": "Smarkets (borsa)", "at": time if fresh else
                                    (at-dt.timedelta(minutes=16)).isoformat()}])
    fixture = [{**raw, "status": "scheduled", "observed_at": time,
                "url": "https://example.com/fixture"}] if proof else []
    quotes = [{**raw, "market": market, "source": "Smarkets (borsa)", "origin": "direct_two_way",
               "odds": [10, 1.03] if impossible and market == "ft_ou_2_5" else
                       [1.03, 10] if impossible else [2, 2],
               "quote_at": time, "captured_at": time} for market in v35.CORE[1:]] if goals else []
    return at, raw, fixture, quotes


def cap(window="t60", **kw):
    at, raw, proof, quotes = packet(window, **kw)
    return v35.capture([raw], proof, quotes, History(archive()),
                       now=at, generated=at, revision=REV, window=window)


def test_cutoff_and_closed_window_fail_safely():
    t = KO - dt.timedelta(hours=1)
    assert v35.cut_for(KO, t, "t60") == t
    assert v35.cut_for(KO, t - dt.timedelta(minutes=15), "t60") == t
    assert v35.cut_for(KO, t + dt.timedelta(seconds=1), "t60") is None
    assert v35.cut_for(KO, t - dt.timedelta(minutes=16), "t60") is None
    at, raw, f, q = packet()
    assert v35.capture([raw], f, q, History(archive()), revision=REV, window="t60",
                       now=at+dt.timedelta(seconds=1), generated=at)["counts"] == {
                           "input_rows": 1, "outside_window": 1}


def test_missing_evidence_and_incompatible_goals_hide_combined_prediction():
    assert all(all(p is None for p in r["p"].values()) for r in cap(proof=False)["records"])
    for reasons, flags in [
        ("incomplete_core_market", {"fresh": False}),
        ("incomplete_core_market", {"goals": False}),
        ("incompatible_market_marginals", {"impossible": True}),
    ]:
        for r in cap(**flags)["records"]:
            assert r["p"]["combined"] is None and reasons in r["quality"]["missing"]
    side = v35.research_market_gate("corners")
    assert side["p"] is None and side["status"] != "core"


def test_future_fixture_proof_and_reordered_teams_are_rejected():
    at, raw, f, q = packet()
    for changed in ({**f[0], "observed_at": (at+dt.timedelta(seconds=1)).isoformat()},
                    {**f[0], "home": raw["away"], "away": raw["home"]},
                    {**f[0], "kickoff_iso": (KO+dt.timedelta(minutes=1)).isoformat()}):
        for r in v35.capture([raw], [changed], q, History(archive()), now=at, generated=at,
                             revision=REV, window="t60")["records"]:
            assert r["quality"]["fixture"] is None
            assert r["p"]["football"] is None


def test_paired_same_result_and_separate_windows_cli(tmp_path, capsys):
    first, second = cap("t24"), cap("t60")
    for item in (first, second):
        assert item["counts"]["complete_arms"] == 3
    packets = []
    for i, record in enumerate((first, second)):
        path = tmp_path / f"slot-{i}.json"
        _exclusive_json(path, record)
        with pytest.raises(FileExistsError):
            _exclusive_json(path, record)
        packets.append(str(path))
    result = tmp_path / "result.json"
    result.write_text(json.dumps([final()]), encoding="utf-8")
    main(["v35-olc", "--kayit", *packets, "--sonuc", str(result)])
    report = json.loads(capsys.readouterr().out)
    assert report["promotion_allowed"] is False
    assert len(report["groups"]) == 6
    for group in report["groups"].values():
        assert {m["n"] for m in group["metrics"].values()} == {1}
    assert all(g["metrics"]["football"]["n"] == 0 for g in v35.report(
        second["records"], [final(), final(ft90=[0, 0])])["groups"].values())


def test_tampered_receipt_is_rejected():
    row = cap()["records"][0]
    assert v35.report([{**row, "market": "ft_btts"}], [final()])["coverage"] == {"invalid_record": 1}
    payload = {k: v for k, v in row.items() if k != "sha256"}
    payload["recorded_at"] = KO.isoformat()
    assert v35.report([{**payload, "sha256": fingerprint(payload)}], [final()])["coverage"] == {"invalid_record": 1}



def test_replacement_only_in_t60_with_official_evidence_and_no_market_double_count():
    from quantfoot.evaluation.v35_replacement import attacking_replacement

    at, raw, proof, quotes = packet()
    ids = [f"p{i}" for i in range(11)]

    def player(pid, rate, asof=at, role="forward"):
        return dict(id=pid, role=role, minutes=1200, npxg_per90=rate, available_at=asof.isoformat())

    receipt = {**raw, "status": "official", "published_at": at.isoformat(), "observed_at": at.isoformat(),
               "url": "https://example.com/official-xi",
               "home": raw["home"], "away": raw["away"],
               "home_comparison": dict(starter_ids=ids, expected_minutes=75,
                                       absent=player("out", .65), replacement=player("p0", .25))}
    model_input = {**receipt, "home_replacement": receipt["home_comparison"]}
    plus = v35.capture([raw], proof, quotes, History(archive()), revision=REV, window="t60",
                       now=at, generated=at, lineup_rows=[model_input])
    plain = cap()
    for changed, original in zip(plus["records"], plain["records"]):
        assert changed["p"] == original["p"]
        assert "lineup_replacement" in changed["stages"]
        assert changed["quality"]["lineup"]["changes"][0]["delta_goals"] < 0
    bad = {**receipt["home_comparison"],
           "replacement": player("p0", .25, asof=at + dt.timedelta(seconds=1))}
    assert attacking_replacement({**model_input, "home_replacement": bad}, decision=at,
                                 goal_rates=(1.7, .9)) is None
    assert attacking_replacement({**model_input, "home_replacement": {**bad,
        "replacement": player("wrong", .25)}}, decision=at, goal_rates=(1.7, .9)) is None



def test_archive_league_is_not_guessed_from_team_names():
    at, raw, proof, quotes = packet()
    raw["league"] = "Another Competition"
    rows = v35.capture([raw], proof, quotes, History(archive()), revision=REV, window="t60",
                       now=at, generated=at)["records"]
    assert rows and all(row["p"]["football"] is None for row in rows)
    assert "archive_competition_not_verified" in rows[0]["quality"]["missing"]
