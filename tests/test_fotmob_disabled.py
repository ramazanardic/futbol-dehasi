from quantfoot.data import arastirma_notu as notes
from quantfoot.data.disabled_sources import discard_fotmob_snapshot
from quantfoot.data.match_dossier import CachedHttp


def test_network_and_cached_body_blocked_even_when_old_cache_exists(tmp_path):
    calls = []
    http = CachedHttp(tmp_path, fetch=lambda *a: calls.append(a) or (200, {"test": True}))
    blocked = "https://images.fotmob.com./data"
    http._path(blocked, {}).write_text('{"t": 0, "body": {"stale": true}}')
    assert http.get(blocked, ttl_s=None) is None
    assert http.peek(blocked) is None
    assert not calls
    assert http.get("https://example.test") == {"test": True}


def test_archived_lineup_excluded_but_independent_espn_lineup_survives():
    doc = {"matches": [{"research": {"fotmob": {"home_lineup": {}}, "flags": ["FotMob: ilk 11", "ESPN: not"],
        "teams": {"home": {"name": "A", "lineup_announced": True, "fotmob_unavailable": ["x"]},
                  "away": {"name": "B", "lineup_announced": True,
                           "lineup_evidence": {"source": "espn", "current_xi_complete": True}}}}}]}
    filtered = discard_fotmob_snapshot(doc)["matches"][0]["research"]
    assert filtered["flags"] == ["ESPN: not"] and "home" not in filtered["teams"]
    assert filtered["teams"]["away"]["lineup_announced"]
    assert "fotmob" in doc["matches"][0]["research"]


def test_fotmob_note_is_not_decision_evidence():
    note = notes.empty_note("2026-12-05", 1, "A", "B", None, None)
    note["bacak_kararlari"] = [{"secim": "MS 1", "karar": "veto", "gerekce": "sakat", "kaynak": "FotMob"}]
    assert notes.validate(note)
    assert notes.leg_verdict(note, "MS 1")["durum"] == "not_yok"
