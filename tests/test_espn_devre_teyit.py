from datetime import datetime, timedelta
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from espn_devre_teyit import recover  # noqa: E402
from quantfoot.evaluation import ileri_kayit as ik  # noqa: E402

KO = "2026-12-11T17:30:00+00:00"
STAMP = "2026-12-11T20:00:00+00:00"
NOW = datetime.fromisoformat(STAMP) + timedelta(days=5)
OLD = {"id": "m", "espn_event": "123", "espn_ev": "Atlas", "espn_dep": "Boreal",
       "kickoff_utc": KO, "kayit_utc": STAMP, "durum": "FT", "ft": [2, 0], "ht": [0, 0]}
FRESH = {"espn_event_id": "123", "completed": True, "status": "FT", "ht_evidence": "timeline", "ht": [1, 0],
         "ft90": [2, 0], "home": "Atlas", "away": "Boreal", "kickoff_iso": KO}


def test_append_keeps_raw_observation_and_is_idempotent(tmp_path):
    ledger = ik.Ledger(tmp_path)
    ledger.append("sonuclar", [OLD])
    report, proofs = recover(ledger, fetch=lambda eid: FRESH, clock=lambda: NOW)
    assert report["nedenler"] == {"dogrulandi": 1} and report["yazilan"] == 0
    assert ledger.read("sonuclar") == [OLD]
    report, _ = recover(ledger, fetch=lambda eid: FRESH, clock=lambda: NOW, write=True)
    assert report["yazilan"] == 1
    original, evidence = ledger.read("sonuclar")
    assert original == OLD and evidence == proofs[0]
    assert evidence["kayit_utc"] == STAMP and evidence["ht_verified_utc"] == ik.iso(NOW)
    assert ik.verified_results([original, evidence])["m"]["ht"] == [1, 0]
    assert recover(ledger, fetch=lambda _: pytest.fail("verified match re-fetched"),
                   clock=lambda: NOW, write=True)[0]["aday"] == 0


@pytest.mark.parametrize("changes, reason", [
    ({"away": "Atlas", "home": "Boreal"}, "takim_celisiyor"),
    ({"espn_event_id": None}, "olay_kimligi_celisiyor"),
    ({"espn_event_id": "999"}, "olay_kimligi_celisiyor"),
    ({"kickoff_iso": STAMP}, "saat_celisiyor"),
    ({"kickoff_iso": None}, "saat_yok"),
    ({"ht_evidence": "period_scores"}, "devre_kaniti_yok"),
    ({"ht": [3, 0]}, "devre_celisiyor"),
    ({"ft90": [3, 0]}, "ms_celisiyor"),
    ({"result_conflict": True}, "sonuc_kaniti_yok"),
])
def test_incomplete_or_conflicting_evidence_does_not_write(tmp_path, changes, reason):
    ledger = ik.Ledger(tmp_path)
    ledger.append("sonuclar", [OLD])
    report, proofs = recover(ledger, fetch=lambda _: FRESH | changes, clock=lambda: NOW, write=True)
    assert report["nedenler"] == {reason: 1}
    assert not proofs and ledger.read("sonuclar") == [OLD]


def test_conflict_in_old_rows_blocks_attempt(tmp_path):
    ledger = ik.Ledger(tmp_path)
    ledger.append("sonuclar", [OLD, OLD | {"ft": [2, 1]}])
    assert recover(ledger, fetch=lambda _: pytest.fail("ambiguous fixture re-fetched"),
                   clock=lambda: NOW)[0]["denenen"] == 0
