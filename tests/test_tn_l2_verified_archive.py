"""Group B results match the listed fixtures and cannot leak into earlier runs."""

import datetime as dt
from pathlib import Path

from quantfoot.data import engine_archive as engine


def test_verified_tunisia_group_b_supports_five_fixtures(tmp_path):
    source = Path(__file__).resolve().parents[1] / "data/arsiv/tn_l2_b_verified_sample.csv"
    root = tmp_path / "arsiv"
    root.mkdir()
    (root / source.name).write_bytes(source.read_bytes())
    day = dt.date(2026, 12, 15)
    early = engine.history(tmp_path, day, dt.datetime(2026, 12, 14, 23, tzinfo=dt.timezone.utc))
    div = "verified/tn.l2.b"
    assert div not in early
    groups = engine.history(tmp_path, day, dt.datetime(2026, 12, 15, 10, tzinfo=dt.timezone.utc))
    assert len(groups[div]) == 77
    fixtures = [
        ("AS Ariana", "ES Bouchamma"), ("CO Medenine", "Stade Gabesien"), ("EGS Gafsa", "Kalaa Sport"),
        ("Olympique Du Kef", "Jendouba Sport"), ("SC Moknine", "CS Korba"),
    ]
    for home, away in fixtures:
        pair, reason = engine.resolve({"home": home, "away": away, "league": "Tunus 2. Lig"}, groups)
        assert reason is None and pair[0] == div
    assert engine.resolve({"home": "AS Gabès", "away": "Sfax Railways", "league": "Tunus 2. Lig"}, groups)[0] is None
