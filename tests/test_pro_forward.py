"""Exercise the real Pro recorder against a temporary append-only ledger."""
from __future__ import annotations

import datetime as dt

from quantfoot.evaluation import ileri_kayit as ik, pro_forward as pro

NOW = dt.datetime(2026, 12, 12, 9, tzinfo=dt.timezone.utc)
KO = NOW + dt.timedelta(hours=2)


def prepare(tmp_path):
    root = tmp_path / "odds"
    csv = root / "season_2627" / "E0.csv"
    csv.parent.mkdir(parents=True)
    header = "Date,HomeTeam,AwayTeam,FTHG,FTAG,HxG,AxG"
    training = [f"{i:02}/12/2026,North City,South Town,2,1,1.3,0.8" for i in range(1, 11)]
    late = ["12/12/2026,North City,South Town,20,0,,", "13/12/2026,North City,South Town,50,0,,"]
    csv.write_text("\n".join([header, *training, *late]), encoding="utf-8")
    ledger = ik.Ledger(tmp_path / "ledger")
    assert ledger.append("tahminler", [{"id": "fixture", "home": "North City", "away": "South Town",
                                        "lig": "E0", "kickoff_utc": ik.iso(KO), "kayit_utc": ik.iso(NOW)}]) == 1
    return ledger, root


def predict_only_prior(league, name, season, matches, _odds1, _odds2, batch, **options):
    assert (league, name, season) == ("E0", "E0", "2627")
    assert len(matches) == 10 and max(m.date for m in matches) == dt.date(2026, 12, 10)
    assert options == {"limit": 1, "use_kapanis": False, "auto_calibrate": False, "market_weight": 0.0}
    (fixture,) = batch
    return {"latest_result_date": "2026-12-10", "fixtures": [
        {"id": fixture.match_id, "kickoff_utc": fixture.kickoff_utc,
         "forecast": {"1x2": {"home": 0.51, "draw": 0.25, "away": 0.24}}},
    ]}


def test_pro_records_once_with_an_observed_prematch_timestamp(tmp_path, monkeypatch):
    ledger, root = prepare(tmp_path)
    monkeypatch.setattr(pro, "forecast_from_league_data", predict_only_prior)
    seen = NOW + dt.timedelta(seconds=33)
    assert pro.record(ledger, root, NOW, lambda: seen, "revision") == 1
    assert ledger.read("pro") == [{"id": "fixture", "lig": "E0", "kickoff_utc": ik.iso(KO),
                                   "kayit_utc": ik.iso(seen), "surum": "revision", "son_egitim_tarihi": "2026-12-10",
                                   "pro": {"MS 1": 0.51, "MS X": 0.25, "MS 2": 0.24}}]
    assert pro.record(ledger, root, NOW, lambda: seen, "revision") == 0
    assert len(ledger.read("pro")) == 1


def test_pro_does_not_write_a_prediction_completed_at_kickoff(tmp_path, monkeypatch):
    ledger, root = prepare(tmp_path)
    monkeypatch.setattr(pro, "forecast_from_league_data", predict_only_prior)
    diagnostics = {}
    assert pro.record(ledger, root, NOW, lambda: KO, "revision", diagnostics=diagnostics) == 0
    assert diagnostics["baslamadan_yetismedi"] == 1
    assert ledger.read("pro") == []


def test_pro_records_native_goal_probabilities_but_does_not_backfill(tmp_path, monkeypatch):
    ledger, root = prepare(tmp_path)

    def predict(*args, **options):
        result = predict_only_prior(*args, **options)
        result["fixtures"][0]["forecast"].update(
            over_under={line: {"over": p, "under": 1 - p}
                        for line, p in (("1.5", .7), ("2.5", .53), ("3.5", .31), ("4.5", .18))},
            btts={"yes": .55, "no": .45},
            team_totals={"home": {"1.5": {"over": .52, "under": .48}},
                         "away": {"1.5": {"over": .29, "under": .71}}},
        )
        return result

    monkeypatch.setattr(pro, "forecast_from_league_data", predict)
    assert pro.record(ledger, root, NOW, lambda: NOW, "v") == 1
    row, = ledger.read("pro")
    assert row["pro_gol"] == {"1.5 Üst": .7, "2.5 Üst": .53, "3.5 Üst": .31, "4.5 Üst": .18, "KG Var": .55,
                              "Ev 1.5 Üst": .52, "Dep 1.5 Üst": .29}
    assert pro.record(ledger, root, NOW, lambda: NOW + dt.timedelta(minutes=5), "v2") == 0
    assert pro.record(ledger, root, KO, lambda: KO, "v3") == 0
    assert ledger.read("pro") == [row]


def test_new_pro_record_freezes_current_verified_closing_without_rewriting_first(tmp_path, monkeypatch):
    ledger, root = prepare(tmp_path)
    monkeypatch.setattr(pro, "forecast_from_league_data", predict_only_prior)
    first, = ledger.read("tahminler")
    later = NOW + dt.timedelta(minutes=25)
    quote = {"id": first["id"], "kickoff_utc": ik.iso(KO), "kayit_utc": ik.iso(later),
             "fetched_utc": ik.iso(later - dt.timedelta(minutes=1)), "x12_kickoff_utc": ik.iso(KO),
             "x12": [2.1, 3.5, 3.9], "kaynak": "Pinnacle", "ou25": [1.9, 1.9],
             "ou25_fetched_utc": ik.iso(later), "ou25_kickoff_utc": ik.iso(KO), "ou25_source": "Pinnacle"}
    ledger.append("fiyatlar", [quote])
    seen = later + dt.timedelta(seconds=4)
    original = ledger.read("tahminler")
    diagnostics = {}
    assert pro.record(ledger, root, later, lambda: seen, "v", diagnostics=diagnostics) == 1
    assert diagnostics["eszamanli_kapanis"] == 1
    row, = ledger.read("pro")
    pair = row["kap_eszamanli"]
    assert pair["kayit_utc"] == row["kayit_utc"] == ik.iso(seen)
    assert pair["fetched_utc"] == quote["fetched_utc"]
    assert "2.5 Üst" in pair["kapanis"] and ledger.read("tahminler") == original


def test_pro_run_diagnostics_count_each_upcoming_fixture_once(tmp_path, monkeypatch):
    ledger, root = prepare(tmp_path)
    src = root / "season_2627" / "E0.csv"
    with src.open("a", encoding="utf-8") as file:
        file.write("\n10/12/2026,One Game,South Town,1,0,,\n")
    (src.parent / "E2.csv").write_text("Date,HomeTeam,AwayTeam,FTHG,FTAG\n01/12/2026,A,B,1,1\n",
                                       encoding="utf-8")
    base, = ledger.read("tahminler")
    ledger.append("tahminler", [
        {**base, "id": "unknown", "home": "No Archive Club"},
        {**base, "id": "thin_team", "home": "One Game"},
        {**base, "id": "no_league", "lig": None},
        {**base, "id": "no_csv", "lig": "E1"},
        {**base, "id": "too_short", "lig": "E2"},
        {**base, "id": "already"},
        {**base, "id": "finished", "kickoff_utc": ik.iso(NOW)},
    ])
    ledger.append("pro", [{**base, "id": "already"}])

    def predict(*args, **options):
        return {"latest_result_date": "2026-12-10", "fixtures": [
            {"id": fx.match_id, "kickoff_utc": fx.kickoff_utc,
             "forecast": {"1x2": {"home": .5, "draw": .25, "away": .25}}}
            for fx in args[6]
        ]}

    monkeypatch.setattr(pro, "forecast_from_league_data", predict)
    diagnostics = {}
    assert pro.record(ledger, root, NOW, lambda: NOW, "v", diagnostics=diagnostics) == 2
    assert diagnostics == {"gelecek_tekil": 7, "onceden_kayitli": 1, "lig_kodu_yok": 1,
                           "lig_arsivi_yok": 1, "lig_gecmisi_yetersiz": 1, "takim_eslesmedi": 1,
                           "motor_tahmin_uretmedi": 0, "baslamadan_yetismedi": 0,
                           "yeni_tahmin": 2, "ince_takim_gecmisi": 1, "eszamanli_kapanis": 0}
    assert {r["id"] for r in ledger.read("pro")} == {"already", "fixture", "thin_team"}


def test_pro_does_not_train_on_context_only_or_legacy_cup_codes(tmp_path, monkeypatch):
    ledger, root = prepare(tmp_path)
    base, = ledger.read("tahminler")
    ledger.append("tahminler", [
        {**base, "id": "cup", "lig_adi": "İskoçya Lig Kupası"},
        {**base, "id": "context-only", "pro_lig": None},
    ])
    monkeypatch.setattr(pro, "forecast_from_league_data", predict_only_prior)
    diagnostics = {}
    assert pro.record(ledger, root, NOW, lambda: NOW, "revision", diagnostics=diagnostics) == 1
    assert diagnostics["lig_kodu_yok"] == 2
    assert [r["id"] for r in ledger.read("pro")] == ["fixture"]


def test_history_collapses_identical_matches_and_excludes_score_conflicts(tmp_path):
    path = tmp_path / "season.csv"
    path.write_text(
        "Date,HomeTeam,AwayTeam,FTHG,FTAG,HxG,AxG\n"
        "02/12/2026,Atlas,Valley,0,0,,\n"
        "02/12/2026,Atlas,Valley,1,0,,\n"
        "01/12/2026,North City,South Town,2,1,,\n"
        "01/12/2026,North City,South Town,2,1,1.2,0.6\n"
        "01/12/2026,North City,South Town,2,1,1.2,0.6\n"
        "03/12/2026,South Town,North City,1,2,,\n"
        "04/12/2026,South Town,North City,-1,2,,\n"
        "12/12/2026,North City,South Town,9,0,7,0\n",
        encoding="utf-8",
    )
    matches = pro.history(path, NOW.date())
    assert [(m.home, m.away, m.home_goals, m.away_goals) for m in matches] == [
        ("North City", "South Town", 2, 1), ("South Town", "North City", 1, 2)]
    assert (matches[0].home_xg, matches[0].away_xg) == (1.2, .6)


def test_history_drops_only_conflicting_or_invalid_xg_not_verified_score(tmp_path):
    path = tmp_path / "season.csv"
    path.write_text(
        "Date,HomeTeam,AwayTeam,FTHG,FTAG,HxG,AxG\n"
        "01/12/2026,Atlas,Valley,0,0,1.2,0.8\n"
        "01/12/2026,Atlas,Valley,0,0,1.4,0.8\n"
        "02/12/2026,Valley,Atlas,1,0,inf,0.8\n",
        encoding="utf-8",
    )
    matches = pro.history(path, NOW.date())
    assert [(m.home_goals, m.away_goals) for m in matches] == [(0, 0), (1, 0)]
    assert all(m.home_xg is None and m.away_xg is None for m in matches)


def test_xg_shadow_publishes_same_fixture_without_changing_pro(tmp_path):
    from quantfoot.evaluation import pro_xg_shadow

    ledger, root = prepare(tmp_path)
    base_jobs = []
    assert pro.record(ledger, root, NOW, lambda: NOW, "v", xg_jobs=base_jobs) == 1
    [official] = ledger.read("pro")
    assert pro_xg_shadow.record(ledger, base_jobs, lambda: NOW, "v") == 1
    [control] = ledger.read("pro_xg")
    assert ledger.read("pro") == [official]
    assert pro_xg_shadow.record(ledger, base_jobs, lambda: NOW, "v") == 0
    assert control["id"] == official["id"] and control["pro_kayit_utc"] == official["kayit_utc"]
    assert control["kontrol"] != official["pro"]
    result = {"id": official["id"], "kickoff_utc": ik.iso(KO),
              "kayit_utc": ik.iso(KO + dt.timedelta(hours=2)), "ft": [1, 1]}
    (fixture,) = ledger.read("tahminler")
    ledger.append("sonuclar", [result])
    report = pro_xg_shadow.report(ledger)
    assert "1 tamamlanan ortak maç" in report
    assert "| 1X2 | 1 |" in report and "| MS X | 1 |" in report and "| KG Var | 1 |" in report
    assert len(pro_xg_shadow.scored([ik.Joined(fixture, result, None)], {"fixture": official},
                                  {"fixture": {**control, "kayit_utc": ik.iso(KO)}})["MS X"]) == 0


def test_xg_shadow_cannot_extend_forecast_window(tmp_path):
    from quantfoot.evaluation import pro_xg_shadow

    ledger, root = prepare(tmp_path)
    jobs = []
    assert pro.record(ledger, root, NOW, lambda: NOW, "v", xg_jobs=jobs) == 1
    assert pro_xg_shadow.record(ledger, jobs, lambda: NOW + dt.timedelta(minutes=6), "v") == 0
    assert ledger.read("pro_xg") == []
