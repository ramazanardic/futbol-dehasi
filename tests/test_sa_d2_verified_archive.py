"""The Saudi Group 2 snapshot is available only after the observed time."""

import datetime as dt
from pathlib import Path

from quantfoot.data import engine_archive as engine


def test_saudi_verified_sample_enables_seven_group_two_fixtures_without_replay_leakage(tmp_path):
    source = Path(__file__).resolve().parents[1] / "data/arsiv/sa_d2_g2_verified_sample.csv"
    archive = tmp_path / "arsiv"
    archive.mkdir()
    (archive / source.name).write_bytes(source.read_bytes())
    day = dt.date(2026, 12, 15)
    group = "verified/sa.d2.g2"
    early = engine.history(tmp_path, day, dt.datetime(2026, 12, 14, 23, tzinfo=dt.timezone.utc))
    assert group not in early
    history = engine.history(tmp_path, day, dt.datetime(2026, 12, 15, 9, tzinfo=dt.timezone.utc))
    assert len(history[group]) == 72
    pairs = (
        ("AL Hada", "Jerash Club"), ("AL Jabil", "AL Washm"), ("AL Nojoom", "AL Sharq (Sar)"),
        ("AL Kawkab", "AL Shoulla"), ("AL Arabi (Sar)", "AL Lewaa Club"),
        ("Jubbah Club", "AL Rawdhah"), ("Najran SC", "Qilwah Club"),
    )
    for home, away in pairs:
        fixture = {"home": home, "away": away, "league": "Suudi Arabistan 2.Lig, 2. Grup"}
        p, reason = engine.resolve(fixture, history)
        assert reason is None and p[0] == group
        assert engine.resolve({**fixture, "league": "Suudi Arabistan 2.Lig, 1. Grup"}, history)[0] is None
