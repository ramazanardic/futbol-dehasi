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


def alert_check(**kwargs):
    base = {"match": "A - B", "selection": "MS 1", "odds": 1.4, "status": "refreshed",
            "code": 1, "key": "1|MS 1|0", "kickoff_iso": "2026-12-04T09:00:00+00:00",
            "old_p": .78, "new_p": .72, "delta_pp": -6.0, "same_reference_source": True}
    return {**base, **kwargs}


def test_lineup_alerts_only_for_verified_same_source_drop():
    checks = [alert_check(),
              alert_check(old_p=.73, new_p=.69, delta_pp=-4),  # would cross an irrelevant raw 70% floor
              alert_check(same_reference_source=False),
              alert_check(old_p=.78, new_p=.77, delta_pp=-6),  # inconsistent displayed drop
              alert_check(status="lineup_unverified")]
    alerts = KK.lineup_alerts(checks)
    assert len(alerts) == 1 and "ham piyasa P %78 → %72" in alerts[0]


def test_real_delivery_required_before_storing_and_same_names_do_not_collide(tmp_path):
    state = tmp_path / "lineup-alerts.json"
    checks = [alert_check(), alert_check(code=2)]
    assert KK.deliver_lineup_alerts(checks, state, sender=lambda message: False) == 0
    assert not state.exists()
    seen = []
    assert KK.deliver_lineup_alerts(checks, state, sender=lambda m: not seen.append(m)) == 2
    assert len(seen) == 2
    assert KK.deliver_lineup_alerts(checks, state, sender=lambda _: True) == 0
