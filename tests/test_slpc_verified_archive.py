"""Non-league score additions are scoped to Premier Central and the observation time."""

import datetime as dt
from pathlib import Path

from quantfoot.data import engine_archive as engine


def test_southern_central_archive_covers_four_matches(tmp_path):
    source = Path(__file__).resolve().parents[1] / "data/arsiv/eng_slpc_verified_sample.csv"
    archive = tmp_path / "arsiv"
    archive.mkdir()
    (archive / source.name).write_bytes(source.read_bytes())
    day = dt.date(2026, 12, 15)
    div = "verified/eng.slpc"
    early = engine.history(tmp_path, day, dt.datetime(2026, 12, 14, 23, tzinfo=dt.timezone.utc))
    assert div not in early
    groups = engine.history(tmp_path, day, dt.datetime(2026, 12, 15, 11, tzinfo=dt.timezone.utc))
    assert len(groups[div]) == 116
    fixtures = [
        ("Alvechurch", "Leighton Town"), ("Halesowen", "Peterborough S."),
        ("Real Bedford", "Kettering"), ("Stourbridge", "Anstey Nomads"),
    ]
    for home, away in fixtures:
        row = {"home": home, "away": away, "league": "İngiltere Güney Ligi, Merkez"}
        match, reason = engine.resolve(row, groups)
        assert reason is None and match[0] == div
        assert engine.resolve({**row, "league": "İngiltere Güney Ligi, Güney"}, groups)[0] is None
