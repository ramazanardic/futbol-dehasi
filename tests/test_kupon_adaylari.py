import json
from datetime import datetime, timedelta, timezone

import kupon_adaylari as ranked
from kupon_paketi import PACKAGE
from quantfoot.evaluation.research_binding import match_basis


def test_candidate_order_prefers_evidence_and_never_repeats_a_match():
    base = {"label": "MS 0", "goals": 2, "direct": True, "odds": 2}
    rows = [{**base, "code": code, "p": p, "backed": backed}
            for code, p, backed in [("1", .90, False), ("2", .61, True), ("2", .68, True), ("3", .75, False)]]
    out = ranked.shortlist(rows, "msx")
    assert [(r["code"], r["p"]) for r in out] == [("2", .68), ("1", .90), ("3", .75)]


def test_reports_missing_evidence_and_prior_only_without_inventing_odds(tmp_path):
    now = datetime(2026, 12, 6, 11, tzinfo=timezone.utc)
    prior = (now - timedelta(minutes=5)).isoformat()
    nxt = (now + timedelta(hours=2)).isoformat()
    old = (now - timedelta(hours=4)).isoformat()
    offer = {"key": "draw", "name": "MS 0", "fair_prob": .42, "odds": 2.40, "direct": True, "ref_fetched_utc": prior}
    m = {"code": 1, "home": "Home", "away": "Away", "league": "League", "kickoff_iso": nxt,
         "status": "fiyatlandı", "offered_selections": [offer], "selections": [offer], "reference": "Test"}
    snap = {"generated_at": prior, "matches": [
        m, {**m, "code": 2, "kickoff_iso": prior},
        {**m, "code": 3, "selections": [{**offer, "ref_fetched_utc": old}]},
        {**m, "code": 4, "offered_selections": []},
    ]}
    (tmp_path / "nesine_global.json").write_text(json.dumps(snap), encoding="utf-8")
    simulation = {"code": 1, "analiz_parmak_izi": match_basis(m), "evaluated_at": nxt,
                  "bets": [{"key": "draw", "sim": .99, "selection_basis": None}]}
    (tmp_path / "simulasyon.json").write_text(json.dumps([simulation]), encoding="utf-8")
    ranked.render_candidates(tmp_path, now)
    text = (tmp_path / "bahis_turu_adaylari.md").read_text(encoding="utf-8")
    scope = json.loads((tmp_path / "bahis_turu_arastirma_kapsami.json").read_text(encoding="utf-8"))
    normal_sections = [row[4] for row in PACKAGE]
    assert len(normal_sections) == len(set(normal_sections)) == 9
    assert [line[3:] for line in text.splitlines() if line.startswith("## ")] == [
        *normal_sections,
        "Özel analiz: maçın net skoru",
        "Özel analiz: 6+ gol (5,5 Üst)",
    ]
    assert "## Maç sonu beraberlik" in text and "· MS 0 ·" in text
    assert "simülasyon %99" not in text and "Yüzde üretilmedi" in text
    assert len(scope["maclar"]) == 4 and any("başlama saati" in m["durum"] for m in scope["maclar"])
