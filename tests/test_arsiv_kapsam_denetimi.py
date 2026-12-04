import datetime as dt
from pathlib import Path
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from arsiv_kapsam_denetimi import coverage


def test_archive_coverage_does_not_count_missing_or_conflicting_halftime_as_zero(tmp_path):
    p = tmp_path / "maclar.csv.gz"
    common = dict(yarisma="L", sezon="2025/26", tarih="2025-12-01", durum="FT",
                  hg=2, ag=1, iy_ev=0, iy_dep=0, dep="South", ham_skor="", kaynak="test")
    pd.DataFrame([
        dict(common, ev="North"),
        dict(common, ev="East", iy_ev=None, iy_dep=None),
        dict(common, ev="West"),
        dict(common, ev="West", hg=3),
        dict(common, ev="Far", tarih=""),
        dict(common, ev="Future", tarih="2019-12-31"),
        dict(common, ev="Cup", durum="AET"),
    ]).to_csv(p, index=False)
    before = p.read_bytes()
    out = coverage(p, dt.date(2020, 1, 1))
    assert out["archive_rows"] == 7 and out["missing_or_invalid_dates"] == 1
    assert out["dated_rows_in_window"] == 5 and out["conflicting_final_score_fixture_keys"] == 1
    assert out["eligible_regulation_matches"] == 2 and out["eligible_halftime_matches"] == 1
    assert out["eligible_matches_without_verified_halftime"] == 1
    assert out["competitions"]["L"] == {"regulation": 2, "halftime": 1}
    assert p.read_bytes() == before
