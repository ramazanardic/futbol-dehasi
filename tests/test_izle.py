"""Maç günü izleyicisi ve ilk 11 sonrası uyarı seçimi."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import izle  # noqa: E402
import kupon_kontrol as KK  # noqa: E402


def test_steps_run_check_lineups_and_opportunities():
    cmds = izle.steps(py="py", ntfy=False)
    assert [c[2:] for c in cmds] == [["kontrol"], ["ilk11", "--bildir"], []]
    assert izle.steps(py="py", ntfy=True)[2][-1] == "--ntfy"


def test_lineup_alerts_only_for_real_drops():
    base = {"match": "A - B", "selection": "MS 1", "odds": 1.4, "status": "refreshed"}
    checks = [{**base, "old_p": 0.78, "new_p": 0.72, "delta_pp": -6.0},     # dropped 6 pp
              {**base, "old_p": 0.74, "new_p": 0.69, "delta_pp": -5.0 + 0.1},  # under the 0.70 floor
              {**base, "old_p": 0.78, "new_p": 0.76, "delta_pp": -2.0},     # small move
              {**base, "status": "lineup_unverified"}]
    alerts = KK.lineup_alerts(checks)
    assert len(alerts) == 2 and alerts[0].startswith("A - B MS 1: P %78 → %72")
