import numpy as np
import pandas as pd
import pytest
import motor_kanit as mk


def test_freeze_same_day_keeps_first_even_if_missing():
    frame = pd.DataFrame(
        dict(
            Division=["A", "A", "B", "A"],
            MatchDate=[1, 1, 1, 2],
            MatchTime=[1, 2, 2, 3],
            lg_c=[np.nan, 8, 5, 9],
            lg_y=[3, 7, 8, 10],
            lg_fl=[13, 14, 16, 18],
        )
    )
    got = mk.freeze_days(frame)
    assert pd.isna(got.lg_c.iloc[1])
    assert got.lg_y.tolist() == [3, 3, 8, 10]
    assert got.lg_fl.tolist() == [13, 13, 16, 18]


def test_block_measure_is_paired():
    days = pd.date_range("2026-07-01", periods=14, freq="7D")
    y = np.ones(14)
    rows = [
        mk.record("A", "ms", "base", days, y, y, y * 0.4),
        mk.record("B", "ms", "base", days, y, y * 0.4, y),
        mk.record("C", "ms", "base", days, y, y, y),
        mk.record("D", "ms", "base", days[:2], y[:2], y[:2], y[:2]),
    ]
    assert mk.summarize(rows, 500).sonuc.tolist() == ["daha iyi", "daha kötü", "belirsiz", "yetersiz"]
    with pytest.raises(ValueError):
        mk.record("A", "MS", "base", days, y, y, np.full(14, np.nan))
    with pytest.raises(ValueError):
        mk.record("A", "MS", "base", days, y, y, y[:-1])


def test_forward_filters_and_deduplicates():
    result = dict(id="x", kickoff_utc="2026-12-12T17:00:00Z", ft=[0, 1], ht=[0, 0])
    sample = dict(
        id="x",
        nesine_kod=12,
        kickoff_utc=result["kickoff_utc"],
        model_fiyat_utc="2026-12-12T15:00:00Z",
        bulten_gozlem_utc="2026-12-12T16:01:00Z",
        kiyas_utc="2026-12-12T16:02:00Z",
        kayit_utc="2026-12-12T16:02:00Z",
        motor_p={"MS 1": 0.1, "MS X": 0.2, "MS 2": 0.7},
        oranlar={"MS 1": 1.24, "MS X": 1.25, "MS 2": 3.0},
    )
    newer = dict(sample, kiyas_utc="2026-12-12T16:04:00Z", kayit_utc="2026-12-12T16:04:00Z", motor_p={"MS 1": 0.2, "MS X": 0.6, "MS 2": 0.2})
    df = mk.forward([newer, sample, sample], [result]).set_index("yontem")
    assert df.loc["motor", "getiri"] == 2 and df.loc["düşük oran", "getiri"] == -1
    assert df.n.sum() == 2
    for fields in [
        dict(fiyat_eski=True),
        dict(pazar_durum={"MS": "kapalı"}),
        dict(kayit_utc="2026-12-12T16:01:00Z"),
        dict(women=True),
        dict(kayit_utc=result["kickoff_utc"]),
        dict(model_fiyat_utc="2026-12-12T09:00:00Z"),
        dict(motor_p={}),
    ]:
        assert mk.forward([dict(sample, **fields)], [result]).empty
    assert mk.forward([sample], [result, dict(result, ft=[1, 1])]).empty


def test_forward_standardizes_int_and_str_nesine_kod():
    result = dict(id="x", kickoff_utc="2026-12-12T17:00:00Z", ft=[1, 0], ht=[0, 0])
    base = dict(
        id="x",
        kickoff_utc=result["kickoff_utc"],
        model_fiyat_utc="2026-12-12T15:00:00Z",
        bulten_gozlem_utc="2026-12-12T16:01:00Z",
        kiyas_utc="2026-12-12T16:02:00Z",
        kayit_utc="2026-12-12T16:02:00Z",
        motor_p={"MS 1": 0.6, "MS X": 0.25, "MS 2": 0.15},
        oranlar={"MS 1": 1.80, "MS X": 3.40, "MS 2": 4.20},
    )
    rows = [
        dict(base, nesine_kod=12),
        dict(base, nesine_kod="12", kiyas_utc="2026-12-12T16:03:00Z", kayit_utc="2026-12-12T16:03:00Z"),
        dict(base, nesine_kod=" 12 ", kiyas_utc="2026-12-12T16:04:00Z", kayit_utc="2026-12-12T16:04:00Z"),
    ]
    df = mk.forward(rows, [result]).set_index("yontem")
    assert df.loc["motor", "n"] == 1
    assert df.loc["düşük oran", "n"] == 1


def test_forward_handles_corrupt_dates_and_logs_errors():
    result = dict(id="x", kickoff_utc="2026-12-12T17:00:00Z", ft=[1, 0], ht=[0, 0])
    valid = dict(
        id="x",
        nesine_kod=42,
        kickoff_utc=result["kickoff_utc"],
        model_fiyat_utc="2026-12-12T15:00:00Z",
        bulten_gozlem_utc="2026-12-12T16:01:00Z",
        kiyas_utc="2026-12-12T16:02:00Z",
        kayit_utc="2026-12-12T16:02:00Z",
        motor_p={"MS 1": 0.6, "MS X": 0.25, "MS 2": 0.15},
        oranlar={"MS 1": 1.80, "MS X": 3.40, "MS 2": 4.20},
    )
    bad_snapshots = [
        dict(valid, kayit_utc=""),
        dict(valid, kayit_utc=None),
        dict(valid, kayit_utc="bozuk"),
        dict(valid, kickoff_utc="bozuk"),
        valid,
    ]
    bad_results = [
        dict(id="bad", kickoff_utc="bozuk", ft=[1, 0]),
        result,
    ]
    errs = []
    df = mk.forward(bad_snapshots, bad_results, errors=errs).set_index("yontem")
    assert df.loc["motor", "n"] == 1
    assert len(errs) == 5


def test_detailed_metrics_and_af_bands():
    m = mk.compute_metrics_block([1, 0, 1, 0], [0.8, 0.5, 0.7, 0.4], odds=[2.2, 2.2, 2.2, 2.2], clv=[0.04, 0.02, 0.01, -0.01])
    assert m["n"] == 4 and m["isabet"] == 0.75 and m["secilen_n"] == 3
    assert m["roi"] > 0 and m["max_dd"] == 1.0
    assert abs(m["clv"] - 0.015) < 1e-9
    assert m["ci95_alt"] < m["brier"] < m["ci95_ust"]

    df_odds = pd.DataFrame(
        dict(
            season=[2026, 2026],
            MatchDate=pd.to_datetime(["2026-09-01", "2026-09-02"]),
            pazar=["MS 1", "MS X"],
            oran=[1.25, 3.20],
            ilk=[0.70, 0.30],
            piyasa=[0.72, 0.28],
            sonuc=[1, 0],
        )
    )
    bands = mk.evaluate_odds_bands(df_odds)
    assert set(bands["oran_grubu"]) == {"A (1.01-1.49)", "F (3.00+)"}


def test_live_evidence_uses_verified_results_and_market_specific_closing_time(tmp_path, monkeypatch):
    from quantfoot.evaluation import ileri_kayit as ik

    ko = "2026-12-16T17:00:00Z"
    early = "2026-12-16T16:30:00Z"
    before_pick = "2026-12-16T16:40:00Z"
    pick_time = "2026-12-16T16:45:00Z"
    after_pick = "2026-12-16T16:50:00Z"
    ids = ["valid", "late", "conflict"]
    forecasts = [dict(id=mid, kickoff_utc=ko, kayit_utc=early) for mid in ids]
    scores = [dict(id=mid, kickoff_utc=ko, ft=[3, 1], ht=[2, 0]) for mid in ids]
    scores[-1]["kickoff_utc"] = "2026-12-16T18:00:00Z"
    prices = [
        dict(id="valid", kayit_utc=after_pick, fetched_utc=after_pick, ou25_fetched_utc=before_pick,
             x12=[2, 3, 4], ou25=[1.9, 1.9]),
    ]
    picks = [
        dict(id=mid, tur="deger", secim=market, oran=odds, adil_p=0.6, kayit_utc=stamp)
        for mid, market, odds, stamp in [
            ("valid", "MS 1", 2.0, pick_time), ("valid", "2.5 Üst", 2.1, pick_time),
            ("valid", "İY/MS 1/1", 2.2, pick_time), ("late", "MS 1", 2.3, ko),
            ("conflict", "MS 1", 2.4, pick_time),
        ]
    ]
    monkeypatch.setattr(mk.bt, "ROOT", tmp_path)
    (tmp_path / "data" / "ileri_kayit").mkdir(parents=True)
    monkeypatch.setattr(ik.Ledger, "read_canonical", lambda self, *kinds: (forecasts, scores, prices, picks))
    rows = {row["oran"]: row for row in mk._forward_clv_rows()}
    assert set(rows) == {2.0, 2.1, 2.2}
    assert np.isfinite(rows[2.0]["clv"])
    assert np.isnan(rows[2.1]["clv"])
    assert np.isnan(rows[2.2]["clv"])


def test_nesine_kiyasi_sikistirilmis_gunleri_de_okur(tmp_path, monkeypatch):
    import gzip
    import json

    okunan = {}

    def forward(nesine, sonuclar, errors=None):
        okunan["n"] = [r["id"] for r in nesine]
        return pd.DataFrame(columns=["pazar"])

    kok = tmp_path / "data" / "ileri_kayit" / "2026-12"
    kok.mkdir(parents=True)
    satir = {"kayit_utc": "2026-12-10T10:00:00Z", "kickoff_utc": "2026-12-10T18:00:00Z", "home": "A", "away": "B"}
    (kok / "tahminler.jsonl").write_text("".join(json.dumps({**satir, "id": i}) + "\n" for i in ("eski", "yeni")))
    with gzip.open(kok / "nesine.jsonl.gz", "wt", encoding="utf-8") as fh:
        fh.write(json.dumps({**satir, "id": "eski"}) + "\n")
    (kok / "nesine.jsonl").write_text(json.dumps({**satir, "id": "yeni"}) + "\n")
    monkeypatch.setattr(mk.bt, "ROOT", tmp_path)
    monkeypatch.setattr(mk, "forward", forward)
    mk.nesine_check(tmp_path)
    assert sorted(okunan["n"]) == ["eski", "yeni"] and (tmp_path / "nesine_tum.csv").exists()
