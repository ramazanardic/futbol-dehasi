import argparse
import json
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import banko_bant_kontrol as banko
import yuksek_oran_pazarlar as rare


def test_empty_probability_band_is_json_null_instead_of_nan():
    out = banko._band_table(pd.Series([.72]), pd.Series([1]))
    assert json.loads(json.dumps(out, allow_nan=False))[0]["ci95"] == [None, None]


def test_banko_report_does_not_cast_text_outcomes_to_wins(tmp_path):
    p = tmp_path / "rows.json"
    p.write_text(json.dumps([
        {"p": .72, "won": "KAYBETTI", "ihlal": [], "surum": "yeni"},
        {"p": .72, "won": False, "ihlal": [], "surum": "yeni"},
    ]))
    r = banko.ai_check(p)
    assert r["secim"] == 1 and r["hepsi"][-1]["isabet"] == 0


@pytest.mark.parametrize(("odds", "totals"), [([1, 3, 5], None), ([2, 3, float("nan")], None),
                                            ([2, 3, 5], [1.95, float("inf")]), (None, [1.9, 1.9])])
def test_special_prediction_rejects_invalid_odds_before_work(monkeypatch, odds, totals):
    monkeypatch.setattr(rare.ym, "load_params", lambda: pytest.fail("invalid odds reached model"))
    args = argparse.Namespace(oran=odds, ust_alt=totals, lig="E0", ev="A", dep="B", json=True, top=1)
    with pytest.raises(SystemExit):
        rare.tahmin(args)


def test_special_scan_does_not_promote_future_constituent_quote():
    from datetime import datetime

    now = datetime.fromisoformat("2026-12-02T18:00:00+00:00")
    m = {"code": 42, "status": "fiyatlandı", "kickoff_iso": "2026-12-02T20:00:00+00:00",
         "reference": "Book", "ref_fetched_utc": "2026-12-02T17:55:00+00:00",
         "selections": [{"name": "İY/MS 1/2", "fair_prob": .08, "key": "direct",
                         "reference_members": [{"source": "Book", "at": "2026-12-02T18:05:00+00:00"}]}]}
    row = rare.rank_specials([m], {42: {"direct": 10}}, now)["İY/MS 1/2"]
    assert not row["priced"]
    assert row["watch"][0]["odds"] is None


def test_clv_uses_selection_quote_alone_and_refuses_ambiguous_legacy_members():
    from quantfoot.evaluation.clv_ledger import _index_ng_selections

    x12 = "2026-12-02T18:00:00+00:00"
    goals = "2026-12-02T17:00:00+00:00"
    row = {"code": 42, "reference": "Pinnacle", "ref_fetched_utc": x12,
           "reference_members": [{"source": "Pinnacle", "at": x12}],
           "selections": [{"name": "2.5 Üst", "direct": True, "clv_ref_source": "Pinnacle",
                           "reference_members": [{"source": "Pinnacle", "at": goals}],
                           "ref_fetched_utc": goals, "fair_prob": .61, "key": "g"}]}
    lookup = lambda: _index_ng_selections({"matches": [row]})[(42, "2.5 Üst")]
    assert lookup()["quote_at"].isoformat() == goals
    row["selections"][0].pop("reference_members")
    assert lookup()["ref_source"] is None
