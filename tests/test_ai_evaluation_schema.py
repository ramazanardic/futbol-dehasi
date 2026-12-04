"""The shared leaderboard must expose missing/invalid AI data, not report silent zero success."""

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import gun_degerlendirme as G  # noqa: E402


def _csv(path, fieldnames, items):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(items)


def test_incompatible_ai_file_is_reported_not_treated_as_zero_accuracy(tmp_path, monkeypatch):
    root = tmp_path / "tahminler"
    path = root / "geminitahmin" / "2026-11-21/mac_tahminleri.csv"
    _csv(path, ["kod", "mac", "ana_tahmin", "kalibre_olasilik_pct"],
         [{"kod": "MBS1-42", "mac": "Ev - Dep", "ana_tahmin": "MS 1",
           "kalibre_olasilik_pct": 75}])
    monkeypatch.setattr(G, "TAHMIN", root)
    monkeypatch.setattr(G, "label_names", lambda _p: {})
    report = G.evaluate("2026-11-21", results={42: {
        "completed": True, "ht": [1, 0], "ft90": [2, 0]}})
    stats = report["ais"]["geminitahmin"]
    assert stats["main_picks"] == 0
    assert stats["avg_pred"] is None
    assert stats["data_quality"]["schema"] == "incompatible"
    assert stats["data_quality"]["prediction_rows"] == 1
    assert stats["data_quality"]["missing_nesine_code"] == 1
    assert "incompatible" in G.to_markdown(report)


def test_invalid_1x2_probabilities_are_not_scored(tmp_path, monkeypatch):
    root = tmp_path / "tahminler"
    path = root / "chatgbttahmin" / "2026-11-21/mac_tahminleri.csv"
    _csv(path, ["nesine_kodu", "mac", "lig", "saat", "ana_secim_pazar",
                "ana_secim", "secim_adi", "olasilik", "nesine_oran",
                "olasilik_1", "olasilik_X", "olasilik_2"],
         [{"nesine_kodu": 42, "mac": "Ev - Dep", "lig": "test", "saat": "14:00",
           "ana_secim_pazar": "Karşılıklı Gol", "ana_secim": "Var",
           "secim_adi": "KG Var", "olasilik": "0.75", "nesine_oran": "1.50",
           "olasilik_1": "1.5", "olasilik_X": "-0.1", "olasilik_2": "-0.4"}])
    monkeypatch.setattr(G, "TAHMIN", root)
    monkeypatch.setattr(G, "label_names", lambda _p: {})
    report = G.evaluate("2026-11-21", results={42: {
        "completed": True, "ht": [1, 0], "ft90": [2, 1]}})
    stats = report["ais"]["chatgbttahmin"]
    assert stats["main_picks"] == 1
    assert stats["hits"] == 1
    assert stats["brier_1x2"] is None
    assert stats["n_1x2"] == 0
    assert stats["data_quality"]["invalid_1x2_distribution"] == 1


def test_unfinished_state_or_missing_regulation_cannot_count_even_with_completion_flag(tmp_path, monkeypatch):
    root = tmp_path / "tahminler"
    path = root / "chatgbttahmin" / "2026-11-21/mac_tahminleri.csv"
    _csv(path, ["nesine_kodu", "mac", "secim_adi", "nesine_oran", "olasilik_1", "olasilik_X", "olasilik_2"],
         [{"nesine_kodu": code, "mac": "Ev - Dep", "secim_adi": "MS 1", "nesine_oran": 2,
           "olasilik_1": .6, "olasilik_X": .2, "olasilik_2": .2} for code in (1, 2, 3)])
    monkeypatch.setattr(G, "TAHMIN", root)
    report = G.evaluate("2026-11-21", results={
        1: {"completed": True, "status": "Ksl.", "ht": [0, 0], "ft90": [1, 0]},
        2: {"completed": True, "status": "PEN", "ht": [0, 0], "ft90": None},
        3: {"completed": True, "status": "MS", "ht": [0, 0], "ft90": [1, 0]},
    })
    stats = report["ais"]["chatgbttahmin"]
    assert stats["main_picks"] == stats["n_1x2"] == 1
    assert stats["flat_return"] == 1.0
    assert stats["data_quality"]["invalid_result"] == 2


def test_stat_lookup_uses_local_fixture_day_and_includes_coupon_only_matches():
    pick = {"nesine_kodu": 5, "mac": "A - B", "tarih": "2026-11-21", "saat": "23:55"}
    leg = {"nesine_kodu": 6, "mac": "C - D", "tarih": "2026-11-21",
           "kickoff_iso": "2026-11-21T21:30:00+00:00"}
    idx = {r["code"]: r["date"] for r in G._result_index("2026-11-21", {"ai": ([pick], [leg])})}
    assert idx == {5: "2026-11-21", 6: "2026-11-22"}


def test_self_reported_pre_match_timestamp_is_archive_only(tmp_path, monkeypatch):
    root = tmp_path / "tahminler"
    path = root / "chatgbttahmin" / "2026-11-21/mac_tahminleri.csv"
    row = {"nesine_kodu": 42, "mac": "A - B", "secim_adi": "MS 1", "olasilik_1": .6,
           "olasilik_X": .2, "olasilik_2": .2, "kickoff_iso": "2026-11-21T19:00:00+00:00",
           "created_at": "2026-11-21T18:00:00+00:00"}
    _csv(path, list(row), [row])
    monkeypatch.setattr(G, "TAHMIN", root)
    result = {42: {"completed": True, "status": "MS", "ht": [0, 0], "ft90": [1, 0]}}
    stats = G.evaluate("2026-11-21", result)["ais"]["chatgbttahmin"]
    assert stats["hits"] == 1
    assert stats["reported_prematch"]["main_picks"] == stats["reported_prematch"]["n_1x2"] == 0


def test_karne_uses_latest_proven_pick_instead_of_edited_csv(tmp_path, monkeypatch):
    import datetime as dt
    from quantfoot.evaluation import forecast_evidence as F

    root = tmp_path / "tahminler"
    path = root / "chatgbttahmin" / "2026-11-21/mac_tahminleri.csv"
    path.parent.mkdir(parents=True)
    row = {"nesine_kodu": 42, "mac": "A - B", "secim_adi": "MS 2", "olasilik_1": .2,
           "olasilik_X": .2, "olasilik_2": .6, "kickoff_iso": "2026-11-21T19:00:00+00:00"}
    revised = {**row, "olasilik_1": .3, "olasilik_2": .5}
    capture = F.capture_match_forecasts
    for clock, pick in (("18:00", row), ("18:15", revised)):
        assert capture(path.parent, [pick], now=dt.datetime.fromisoformat(f"2026-11-21T{clock}:00+00:00")) == 1
    late_edit = {**revised, "secim_adi": "MS 1", "olasilik_1": .8, "olasilik_2": 0.}
    assert capture(path.parent, [late_edit], now=dt.datetime.fromisoformat("2026-11-21T19:01:00+00:00")) == 0
    _csv(path, list(row), [late_edit])
    monkeypatch.setattr(G, "TAHMIN", root)
    result = {42: {"completed": True, "status": "MS", "ht": [0, 0], "ft90": [1, 0],
                   "home": "A", "away": "B", "kickoff_iso": row["kickoff_iso"]}}
    stats = G.evaluate("2026-11-21", result)["ais"]["chatgbttahmin"]
    assert stats["hits"] == 1
    prematch = stats["reported_prematch"]
    assert (prematch["main_picks"], prematch["hits"], prematch["n_1x2"]) == (1, 0, 1)
    assert round(prematch["brier_1x2"], 6) == .78
    assert stats["data_quality"]["csv_differs_from_proof"] == 1


def test_nearly_normalized_1x2_is_scored_on_the_probability_simplex():
    import math
    base = {"olasilik_1": .6, "olasilik_X": .3, "olasilik_2": .1}
    scaled = {key: value * 1.019 for key, value in base.items()}
    errors = G._one_x_two(scaled, (1, 0))
    assert max(abs(a - b) for a, b in zip(errors, G._one_x_two(base, (1, 0)))) < 1e-12
    assert math.isclose(errors[1], -math.log(.6))
