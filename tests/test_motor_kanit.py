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
        kayit_utc="2026-12-12T16:01:00Z",
        motor_p={"MS 1": 0.5, "MS X": 0.2, "MS 2": 0.3},
        oranlar={"MS 1": 1.29, "MS X": 1.30, "MS 2": 3.0},
    )
    newer = dict(sample, kiyas_utc="2026-12-12T16:04:00Z", motor_p={"MS 1": 0.2, "MS X": 0.6, "MS 2": 0.2})
    df = mk.forward([newer, sample, sample], [result]).set_index("yontem")
    assert df.loc["motor", "getiri"] == 2 and df.loc["düşük oran", "getiri"] == -1
    assert df.n.sum() == 2
    for fields in [
        dict(fiyat_eski=True),
        dict(women=True),
        dict(kayit_utc=result["kickoff_utc"]),
        dict(model_fiyat_utc="2026-12-12T09:00:00Z"),
        dict(motor_p={}),
    ]:
        assert mk.forward([dict(sample, **fields)], [result]).empty
    assert mk.forward([sample], [result, dict(result, ft=[1, 1])]).empty
