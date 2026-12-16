import datetime as dt
import math

from quantfoot.evaluation import kor_pazar as kp
from quantfoot.models import kapanis_motoru, yari_motoru

KO = dt.datetime(2026, 12, 12, 16, tzinfo=dt.timezone.utc)


def row(mid="a", *, observed=-20, quote=-30, markets=None):
    return {"id": mid, "kickoff_utc": KO.isoformat(),
            "kayit_utc": (KO + dt.timedelta(minutes=observed)).isoformat(),
            "fetched_utc": (KO + dt.timedelta(minutes=quote)).isoformat(),
            "markets": markets or {"Yarı": {"İY/MS 1/2": 0.1}}}


def result(mid="a", *, ft=(1, 2), ht=(1, 0)):
    return {"id": mid, "kickoff_utc": KO.isoformat(), "kayit_utc": (KO + dt.timedelta(hours=3)).isoformat(),
            "ft": ft, "ht": ht}


def test_books_are_frozen_before_kickoff_once_and_late_prices_are_rejected():
    x = row()
    duplicate = row(observed=-10, markets={"Yarı": {"İY/MS 1/2": 0.99}})
    rows = [duplicate, x, row("late", observed=0), row("future-input", quote=-2), row("stale", quote=-180)]
    n, metrics = kp.score(rows, [result(mid) for mid in ("a", "late", "future-input", "stale")])
    assert n == 1
    assert metrics[0]["oldu"] == 1
    assert metrics[0]["p"] == 0.1 and math.isclose(metrics[0]["logloss"], -math.log(0.1))


def test_both_halves_goal_grading_and_missing_ht_no_guessing():
    p = {"Yarı": {s: .3 for s in ("İki Yarıda KG Var", "İki Yarıda KG Yok", "İY Skor 1-1", "2Y 1.5 Üst",
                                  "Skor 2-2", "Ev 2Y 0.5 Üst", "İY/MS 1/2")}}
    _, report = kp.score([row(markets=p), row("missing", markets=p)],
                         [result(ft=(2, 2), ht=(1, 1)), result("missing", ft=(2, 2), ht=None)])
    m = {r["secim"]: (r["n"], r["oldu"]) for r in report}
    assert m == {"İki Yarıda KG Var": (1, 1), "İki Yarıda KG Yok": (1, 0), "İY Skor 1-1": (1, 1),
                 "2Y 1.5 Üst": (1, 1), "Skor 2-2": (2, 2), "Ev 2Y 0.5 Üst": (1, 1), "İY/MS 1/2": (1, 0)}
    _, other = kp.score([row(markets=p)], [result(ft=(2, 1), ht=(1, 1))])
    assert {r["secim"]: r["oldu"] for r in other}["İki Yarıda KG Yok"] == 1


def test_build_uses_existing_models_and_keeps_goal_scopes_separate():
    x, ou = [2.1, 3.6, 3.7], [1.9, 1.9]
    k, y = kapanis_motoru.predict_from_odds(x, ou), yari_motoru.predict_from_odds(x, ou)
    actual = kp.forecasts(x, ou, "E0", k, y)
    assert actual["Yarı"]["İY/MS 0/2"] == round(y["İY/MS 0/2"], 6)
    assert math.isclose(actual["Yarı"]["Ev 2Y 0.5 Üst"] + actual["Yarı"]["Ev 2Y 0.5 Alt"], 1.0)
    assert actual["Yarı"]["2Y 4.5 Üst"] <= actual["Yarı"]["4.5 Üst"]
    assert "Skor 4-2" in actual["Yarı"] and "7.5 Üst" in actual["Yarı"]
    assert kp.forecasts(x, None, None, {"MS X": .3}, {"İY 1": .4}) == {
        "Kapanış": {"MS X": .3}, "Yarı": {"İY 1": .4},
    }


def test_corner_and_card_predictions_require_actual_published_counts():
    rows = [row(markets={"Korner/Kart": {"Korner 9.5 Üst": .6, "Kart 3.5 Üst": .4}})]
    assert kp.score(rows, [result()])[1] == []
    actual = result() | {"stats": {"corners": (5, 6), "yellows": (1, 2), "reds": (0, 1),
                                   "status": "STATUS_FULL_TIME", "stats_regulation": True}}
    assert {r["secim"]: r["oldu"] for r in kp.score(rows, [actual])[1]} == {"Korner 9.5 Üst": 1, "Kart 3.5 Üst": 1}
    actual["stats"].pop("reds")
    assert [r["secim"] for r in kp.score(rows, [actual])[1]] == ["Korner 9.5 Üst"]


def test_asian_push_and_half_loss_are_separate_classes():
    selections = {"Yarı / Asya": {"Asya 2.00 Üst": [.5, 0, .2, 0, .3], "Asya 2.25 Üst": [.5, 0, 0, .2, .3]}}
    _, scores = kp.score([row(markets=selections)], [result(ft=(1, 1), ht=None)])
    assert {m["secim"] for m in scores if m["oldu"]} == {"Asya 2.00 Üst — iade", "Asya 2.25 Üst — yarım yattı"}


def test_exact_score_ranks_first_and_top_three_not_other_bucket():
    labels = {}
    for prefix in ("", "İY ", "2Y "):
        labels.update({f"{prefix}Skor 1-0": .2, f"{prefix}Skor 2-0": .15, f"{prefix}Skor 0-0": .15,
                       f"{prefix}Skor 0-2": .10, f"{prefix}Skor Diğer": .4})
    p = {"Yarı": labels}
    forecasts = [row(markets=p), row("nohalf", markets=p), row("late", observed=0, markets=p)]
    results = [result(ft=(2, 0), ht=(1, 0)), result("nohalf", ft=(0, 0), ht=None),
               result("late", ft=(1, 0), ht=(1, 0))]
    scores = {r["devre"]: r for r in kp.exact_score_summary(forecasts, results)}
    assert {k: (r["n"], r["ilk1"], r["ilk3"]) for k, r in scores.items()} == {
        "MS": (2, 0, 2), "İY": (1, 1, 1), "2Y": (1, 1, 1),
    }
    assert math.isclose(scores["MS"]["p1"], .2)
    assert math.isclose(scores["MS"]["p3"], .5)
    assert kp.exact_score_summary([row(markets=p)], [result(ft=(7, 0), ht=(0, 0))])[0]["ilk3"] == 0
    assert "Kesin skor: ilk tahmin ve ilk üç" in kp.render(forecasts, results)


def test_same_espn_event_for_distinct_ids_is_quarantined():
    forecasts = [row("later", observed=-20, markets={"Yarı": {"MS X": .8}}),
                 row("earlier", observed=-25, markets={"Yarı": {"MS X": .2}})]
    outcomes = [result(mid, ft=(1, 1), ht=(0, 0)) | {"espn_event": "777"}
                for mid in ("earlier", "later")]
    n, metrics = kp.score(forecasts, outcomes)
    assert (n, metrics) == (0, [])


def test_equal_market_input_benchmark_is_saved_but_not_a_new_motor():
    x, ou = [2.1, 3.6, 3.7], [1.9, 1.9]
    k = kapanis_motoru.predict_from_odds(x, ou)
    y = yari_motoru.predict_from_odds(x, ou)
    out = kp.forecasts(x, ou, "E0", k, y)
    ref = out[kp.REFERENCE]
    assert ref["MS X"] == out["Kapanış"]["MS X"] == out["Yarı"]["MS X"]
    assert all(0 < ref[key] < 1 for key in ("İY X", "2Y X", "İY/MS 0/0", "Skor 1-1", "İY Skor 0-0"))
    assert kp.REFERENCE not in kp.forecasts(x, None, "E0", k, y)


def test_paired_draw_check_uses_only_common_timely_data_and_keeps_halves_unverified():
    m = {"Yarı": {"MS X": .3, "İY X": .46}, kp.REFERENCE: {"MS X": .3, "İY X": .36}}
    predictions = [row(markets=m), row("legacy", markets={"Yarı": {"İY X": .75}}),
                   row("missing", markets=m), row("late", observed=1, markets=m)]
    outcomes = [result(ft=(1, 1), ht=(0, 0)), result("legacy", ft=(1, 1), ht=(0, 0)),
                result("missing", ft=(1, 0), ht=None), result("late", ft=(1, 1), ht=(0, 0))]
    paired = {r["pazar"]: r for r in kp.paired_draw_summary(predictions, outcomes)}
    assert paired["MS X"]["n"] == 2 and paired["MS X"]["oldu"] == 1
    assert paired["MS X"]["fark"] == 0
    assert paired["İY X"]["n"] == 1 and paired["İY X"]["oldu"] == 1
    assert paired["İY X"]["fark"] < 0
    assert "Aynı maçlarda beraberlik" in kp.render(predictions, outcomes)


def test_conflicting_or_unfinished_rows_cannot_settle_blind_markets():
    forecast = row(markets={"Yarı": {"MS X": .3, "İY X": .45}})
    a = result(ft=(1, 1), ht=(0, 0))
    for supplied in ([a, dict(a, ft=(1, 0))], [dict(a, result_conflict=True), a], [dict(a, durum="LIVE")]):
        assert kp.score([forecast], supplied) == (0, [])
        assert kp.score([forecast], supplied[::-1]) == (0, [])


def test_blind_score_preserves_ft_when_legacy_espn_half_zero_is_unverified():
    forecast = row(markets={"Yarı": {"MS X": .3, "İY X": .45}})
    legacy = dict(result(ft=(1, 1), ht=(0, 0)), espn_event="777", durum="STATUS_FULL_TIME")
    _, metrics = kp.score([forecast], [legacy])
    assert [m["secim"] for m in metrics] == ["MS X"]
    for confirmed in (dict(legacy, ht_evidence="timeline"), dict(legacy, ft=(0, 0))):
        _, metrics = kp.score([forecast], [confirmed])
        assert {m["secim"] for m in metrics} == {"MS X", "İY X"}


def test_paired_exact_score_comparison_does_not_pair_different_fixtures():
    exact = {"İY Skor 0-0": .44, "İY Skor 1-0": .16, "İY Skor 0-1": .10}
    half = "Yarı"
    ref = kp.REFERENCE
    forecasts = [
        row("only-model", markets={half: exact, ref: {"İY X": .4}}),
        row("only-reference", markets={half: {"İY X": .44}, ref: exact}),
        row("both", markets={half: exact, ref: exact}),
    ]
    outcomes = [result(r["id"], ft=(0, 0), ht=(0, 0)) for r in forecasts]
    report = kp._render_paired(forecasts, outcomes)
    assert "| İY | 1 | 1 / 1 | 1 / 1 |" in report
    assert "| İY | 2 | 2 / 2 | 2 / 2 |" not in report


def test_corner_card_forecaster_respects_exclusive_training_day(tmp_path, monkeypatch):
    from types import SimpleNamespace
    import pytest
    from quantfoot.markets import korner_kart_piyasa as kk

    before = dt.date(2026, 12, 12)
    model = SimpleNamespace(trained_until=before.isoformat())
    monkeypatch.setattr(kk, "load", lambda: model)
    archive = tmp_path / "stats.csv"
    archive.write_text("MatchDate,MatchTime,Division,HomeTeam,AwayTeam,HomeCorners,AwayCorners,"
                       "HomeYellow,AwayYellow,HomeRed,AwayRed\n"
                       "2026-12-11,12:00,E0,A,B,5,4,1,2,0,0\n"
                       "2026-12-12,12:00,E0,C,D,5,4,1,2,0,0\n", encoding="utf-8")

    def earlier_only(frame):
        assert frame.HomeTeam.tolist() == ["A"]
        return {}

    monkeypatch.setattr(kk, "team_state", earlier_only)
    assert callable(kp.corner_card_forecaster(archive, before))
    model.trained_until = "2026-12-13"
    with pytest.raises(ValueError, match="eğitim kesimi"):
        kp.corner_card_forecaster(archive, before)
