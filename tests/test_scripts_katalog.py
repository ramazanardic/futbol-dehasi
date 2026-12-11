"""scripts/README.md her script'i listeliyor mu (katalog güncel kalsın)."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_every_script_is_listed_in_catalog() -> None:
    catalog = (ROOT / "scripts" / "README.md").read_text(encoding="utf-8")
    listed = set(re.findall(r"^- `([A-Za-z0-9_]+\.py)`", catalog, flags=re.MULTILINE))
    on_disk = {p.name for p in (ROOT / "scripts").glob("*.py")}
    assert not on_disk - listed, f"scripts/README.md'de eksik: {sorted(on_disk - listed)}"
    assert not listed - on_disk, f"scripts/README.md'de olup diskte olmayan: {sorted(listed - on_disk)}"
