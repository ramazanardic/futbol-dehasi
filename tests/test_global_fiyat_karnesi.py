import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import global_fiyat_karnesi as g  # noqa: E402


def test_power_devig_sums_to_one():
    p = g.power_devig([1.9, 3.6, 4.4])
    assert abs(p.sum() - 1) < 1e-9 and p[0] > p[2]
    assert g.power_devig([1.0, 2.0]) is None


def test_secimler_and_run():
    rows = []
    for i in range(40):
        d = pd.Timestamp("2022-01-01") + pd.Timedelta(days=60 * i)
        rows.append(dict(MatchDate=d, Division="E0", FTHome=2, FTAway=0, PSHome=1.6, PSDraw=4.0, PSAway=6.0,
                         PSCHome=1.55, PSCDraw=4.1, PSCAway=6.5, MaxHome=1.75, MaxDraw=4.1, MaxAway=6.2,
                         PSOver25=1.9, PSUnder25=2.0, PSCOver25=1.9, PSCUnder25=2.0, MaxOver25=1.95, MaxUnder25=2.05))
    d = g.secimler(pd.DataFrame(rows))
    assert set(d.pazar) == {"MS", "2.5"} and np.isfinite(d.kapanis).all()
    o = g.run(d, 1.30)
    t = o["isabetli"]["0.00"]["test"]
    assert t["secim"] > 0 and t["isabet"] == 1.0 and t["getiri"] > 0
    assert "Global en iyi oranla" in g.write_md(o)
