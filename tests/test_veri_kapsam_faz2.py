"""Veri kapsam Faz 2/3 (28 Kas 2026): football-data sezon delikleri ve boş İY/istatistik hücrelerinin dış kaynakla
doldurulması — eski hücre asla değişmez, belirsiz eşleşme doldurulmaz, İY > FT yazılmaz."""

from __future__ import annotations

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
COLS = ["Division", "MatchDate", "MatchTime", "HomeTeam", "AwayTeam", "Form3Home", "Form5Home", "Form3Away", "Form5Away",
        "FTHome", "FTAway", "FTResult", "HTHome", "HTAway", "HTResult", "HomeCorners", "AwayCorners", "OddHome",
        "PSCHome", "Source"]


def _load(name: str):
    spec = importlib.util.spec_from_file_location(f"t_{name}", ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


