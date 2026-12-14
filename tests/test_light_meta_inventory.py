from light_meta_inventory import compare_inventory
from timesfm_forward import utc


def test_inventory_detects_missing_and_modified_records():
    r={"run_id":"42","run_attempt":"1","code_sha":"abc"}
    ts="2026-12-16T13:00:00Z"
    good=dict(id=100,run_id=42,run_attempt=1,head_sha="abc",created_at=ts,
              digest="sha256:one",archive_digest="sha256:one")
    reports=[(r,utc(ts),100)]
    assert compare_inventory(reports,[good],[])["recent_inventory_consistent"]
    changed={**good,"archive_digest":"sha256:two"}
    assert compare_inventory(reports,[changed],[])["metadata_mismatch_ids"]==[100]
    missing={**good,"id":101}
    assert compare_inventory(reports,[good,missing],[])["missing_archive_ids"]==[101]
    assert not compare_inventory(reports,[good],[{"run_id":43}])["recent_inventory_consistent"]
