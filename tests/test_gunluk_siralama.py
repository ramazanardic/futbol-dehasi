import datetime as dt

import numpy as np
import pytest

from quantfoot.evaluation import gunluk_siralama as gs
from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.evaluation import kor_pazar as kp
from quantfoot.models import yari_motoru as ym

NOW = dt.datetime(2026, 12, 19, 20, tzinfo=dt.timezone.utc)
DAY = NOW.date()
KO = NOW.replace(hour=17)
RARE = "İki Yarıda KG Var"


def row(mid, p, hour=9):
    t = NOW.replace(hour=hour)
    return {"id": mid, "kickoff_utc": KO.isoformat(), "kayit_utc": t.isoformat(),
            "fetched_utc": t.isoformat(), "markets": {"Yarı": {RARE: p, "İki Yarıda KG Yok": 1-p}}}


def result(mid, ft=(2, 2), ht=(1, 1)):
    return {"id": mid, "kickoff_utc": KO.isoformat(), "kayit_utc": NOW.isoformat(), "ft": ft, "ht": ht}


def test_combinations_partition_the_exact_joint_not_independent_margins():
    j = np.zeros((ym.N,) * 4)
    for h, a, weight in [(0, 0, .2), (1, 0, .1), (2, 0, .3), (1, 1, .15), (0, 2, .25)]:
        j[h, a, h, a] = weight
    m = ym.half_markets(j)
    keys = [f"İY {side} & İY 1.5 Üst" for side in "1X2"]
    assert [m[k] for k in keys] == pytest.approx([.3, .15, .25])
    assert sum(m[k] for k in keys) == pytest.approx(m["İY 1.5 Üst"])
    assert m[keys[0]] != pytest.approx(m["İY 1"] * m["İY 1.5 Üst"])
    frozen = kp.forecasts([2.1, 3.6, 3.7], [1.9, 1.9], "E0", {}, m)
    r = dict(row("a", .1), markets=frozen)
    _, scores = kp.score([r], [result("a")])
    graded = {s["secim"]: s["oldu"] for s in scores if s["motor"] == "Yarı"}
    assert [graded[k] for k in keys] == [0, 1, 0]
    assert all(ik.outcome(k, (3, 3), None) is None for k in keys)
    assert not ik.outcome(keys[1], (3, 3), (0, 0))


def test_rank_before_settlement_never_promotes_the_next_fixture():
    records = [row("a", .3), row("b", .2), row("c", .1), row("d", .05)]
    results = [result("a", ht=None), result("b"), result("c", (2, 1)), result("d")]
    stats = gs.summarize(gs.rankings(records, now=NOW), {})
    assert stats[12, RARE, 1]["n"] == 0
    verified = {r["id"]: s for r, s in kp._verified_pairs(records, results)}
    stats = gs.summarize(gs.rankings(records, now=NOW), verified)
    assert stats[12, RARE, 1]["rate"] is None
    top = stats[12, RARE, 3]
    assert (top["selected"], top["hits"], top["n"]) == (3, 1, 2)
    assert top["expected"] == pytest.approx(.15)
    assert top["base"] == pytest.approx(2/3)
    assert top["brier"] == pytest.approx((.8**2 + .1**2)/2)
    assert (12, RARE, 5) not in stats
    assert {key[1] for key in stats} == {RARE}


def test_two_snapshots_dedup_cutoff_ties_and_stale_inputs():
    records = [row("b", .3), row("a", .3), row("a", .95, 10), row("later", .6, 15),
               row("too_late", 1, 16), row("started", .9, 17),
               dict(row("bad", .99), fetched_utc=NOW.replace(hour=6).isoformat()),
               dict(row("bad_ou", .99), ou25=[2., 2.]),
               dict(row("bad_price", .99), ou25_fetched_utc=NOW.replace(hour=10).isoformat()),
               dict(row("exact", .8), kickoff_utc=NOW.replace(hour=15).isoformat()),
               row("invalid", float("nan"))]
    groups = gs.rankings(reversed(records), now=NOW)
    assert [x.mid for x in groups[12, RARE, DAY]] == ["exact", "a", "b"]
    assert [x.mid for x in groups[18, RARE, DAY]] == ["later", "a", "b"]
    assert gs.rankings(records, now=NOW.replace(hour=8)) == {}
    assert gs.render(records, [], now=NOW) == gs.render(reversed(records), [], now=NOW)


def test_daily_depths_do_not_pool_dates_and_conflicts_are_unknown():
    records = [row(str(i), .9-i*.05) for i in range(11)]
    results = [result(str(i)) for i in range(11)] + [dict(result("0"), result_conflict=True)]
    prev = row("previous", .9)
    for key in ("kickoff_utc", "kayit_utc", "fetched_utc"):
        prev[key] = (ik.utc(prev[key]) - dt.timedelta(days=1)).isoformat()
    records.append(prev)
    verified = {r["id"]: s for r, s in kp._verified_pairs(records, results)}
    stats = gs.summarize(gs.rankings(records, now=NOW), verified)
    assert [stats[18, RARE, k]["selected"] for k in gs.DEPTHS] == [2, 3, 5, 10]
    assert [stats[18, RARE, k]["hits"] for k in gs.DEPTHS] == [0, 2, 4, 9]
    assert "0 / 0" in gs.render(records, results, now=NOW)


def test_report_is_automatic_and_does_not_impute_historical_combinations(tmp_path):
    ledger = ik.Ledger(tmp_path / "ledger")
    ledger.append("kor_pazar", [row("a", .12)], month_of=lambda r: DAY.isoformat())
    ledger.append("sonuclar", [result("a")])
    report = tmp_path / "out" / "GUNLUK_SIRALAMA.md"
    assert report in ik.write_reports(ledger, report.parent)
    body = gs.render([row("a", .12)], [result("a")], now=NOW)
    assert RARE in body and "İY X & İY 1.5 Üst" not in body
    assert report not in ik.write_reports(ledger, report.parent)


def test_goal_shadow_uses_same_pool_and_preserves_first_ungraded_selection():
    from quantfoot.models.gol_uzmani import LABELS, NAME

    records = []
    for i in range(6):
        r = row(str(i), .5)
        r["markets"]["Kapanış"] = dict.fromkeys(LABELS, .5 + .05*i)
        if i < 5:
            r["markets"][NAME] = dict.fromkeys(LABELS, .6 - .05*i)
        records.append(r)
    scores = [result(str(i), ft, (0, 0)) for i, ft in enumerate([(2, 1), (1, 1), (3, 0), (0, 0)])]
    report = gs.render(records, scores, now=NOW)
    assert "| 12 | KG Var | 1 | 1 | 0/0 · 1/1 |" in report
    assert f"| 12 | {NAME} | 1 | 1 | 1 | 1 |" in report
    assert gs.rankings(records, now=NOW)[12, "KG Var", DAY][0].mid == "5"


def test_selective_shadow_freezes_picks_before_result_and_tracks_pass_days():
    def items(probs):
        return [gs.Candidate(str(i), p, KO, NOW) for i, p in enumerate(probs)]

    first = items([.7, .65, .5, .4, .3])
    groups = {(12, "KG Var", dt.date(2026, 12, day)): picks for day, picks in
              [(20, first), (21, first), (22, items([.4]*5)), (23, first[:4])]}
    report = gs._selective(groups, {"0": result("0"), "2": result("2")})
    assert "| 12 | KG Var | 59.40% | 2 | 1 | 4/4 | 2 | 1/1 |" in report


def test_joint_forward_ranking_requires_settlement_of_both_lists():
    from quantfoot.models.gol_uzmani import LABELS, NAME

    items = [gs.Candidate(str(i), .5, KO, NOW) for i in range(5)]
    groups = {(12, LABELS[2], dt.date(2026, 12, 21)): items}
    a = dict(zip(LABELS, [.7, .55, .5]))
    b = dict(zip(LABELS, [.55, .7, .5]))
    first = {i.mid: {"markets": {"Kapanış": a, NAME: b if i.mid == "0" else a}} for i in items}
    grades = {str(i): result(str(i)) for i in range(5) if i != 0}
    assert "| 12 | İlk 3 | 0/1 | 0 | 0 | 0 / 0 | 0 / 0 |" in gs._paired_joint(groups, first, grades)
    grades["0"] = result("0", (1, 1))
    assert "| 12 | İlk 3 | 1/1 | 3 | 1 | 2 / 3 | 0 / 1 |" in gs._paired_joint(groups, first, grades)
