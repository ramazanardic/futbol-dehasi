"""Gecikmiş oran avcısı (scripts/oran_firsat.py)."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import oran_firsat as OF  # noqa: E402

NOW = dt.datetime(2026, 12, 4, 12, 0, tzinfo=dt.timezone.utc)


def _sel(name, odds, p, *, direct=True, age_min=20):
    at = (NOW - dt.timedelta(minutes=age_min)).isoformat()
    return {"key": name, "name": name, "odds": odds, "fair_prob": p, "fair_odds": round(1 / p, 3),
            "ev": round(p * odds - 1, 4), "mbs": 1, "direct": direct,
            "reference_members": [{"source": "Smarkets (borsa)", "at": at}], "clv_ref_source": "Smarkets (borsa)",
            "ref_fetched_utc": at}


def _match(sels, *, ko_h=3.0, seen_min=5, status="fiyatlandı"):
    ko = NOW + dt.timedelta(hours=ko_h)
    return {"code": 1, "kickoff": "2026-12-04 18:00", "kickoff_iso": ko.isoformat(), "home": "A", "away": "B",
            "league": "L", "status": status, "reference": "Smarkets (borsa)",
            "nesine_captured_utc": (NOW - dt.timedelta(minutes=seen_min)).isoformat(), "selections": sels}


def test_only_fresh_direct_plausible_value_before_kickoff():
    sels = [_sel("MS 1", 1.80, 0.60),                 # EV +8% -> listed
            _sel("MS 2", 5.00, 0.30),                 # EV +50%: data-error suspicion
            _sel("2.5 Üst", 1.90, 0.50),              # EV -5%
            _sel("İY/MS 1/1", 3.0, 0.40, direct=False),  # model-derived
            _sel("1.5 Üst", 1.15, 0.95),              # odds below 1.20
            _sel("KG Var", 2.0, 0.55, age_min=400)]   # stale sharp price
    rows = OF.opportunities([_match(sels)], NOW)
    names = [r["name"] for r in rows]
    assert names == ["MS 1"] and not {"2.5 Üst", "İY/MS 1/1", "1.5 Üst", "KG Var"} & set(names)
    assert all(r["ev"] <= OF.MAX_PLAUSIBLE_EV for r in rows)
    assert rows == sorted(rows, key=lambda r: -r["ev"])


def test_started_far_or_stale_bulletin_matches_are_skipped():
    s = [_sel("MS 1", 1.80, 0.60)]
    assert OF.opportunities([_match(s, ko_h=-0.1)], NOW) == []
    assert OF.opportunities([_match(s, ko_h=30)], NOW) == []
    assert OF.opportunities([_match(s, seen_min=120)], NOW) == []
    assert OF.opportunities([_match(s, status="fiyatlanmadı")], NOW) == []


def test_notify_sends_each_quote_once(tmp_path):
    calls = []

    class R:
        def raise_for_status(self):
            pass

    def post(url, data, timeout, headers):
        calls.append((url, data.decode("utf-8")))
        return R()

    rows = OF.opportunities([_match([_sel("MS 1", 1.80, 0.60)])], NOW)
    sent = tmp_path / "sent.json"
    assert OF.notify(rows, "konu", sent, post=post) == 1
    assert OF.notify(rows, "konu", sent, post=post) == 0
    assert len(calls) == 1 and calls[0][0] == "https://ntfy.sh/konu" and "MS 1 1.80" in calls[0][1]
    rows[0]["odds"] = 1.85  # price moved -> new alert
    assert OF.notify(rows, "konu", sent, post=post) == 1


def test_markdown_from_file(tmp_path, monkeypatch, capsys):
    f = tmp_path / "nesine_global.json"
    f.write_text(json.dumps({"date": None, "matches": []}), encoding="utf-8")
    assert OF.main(["--dosya", str(f)]) == 0
    assert "eşiği geçen fırsat yok" in capsys.readouterr().out


def test_report_does_not_accept_unknown_source_or_quote_later_than_bulletin():
    later = _sel("MS 1", 1.8, .60, age_min=2)
    unknown = _sel("MS 2", 1.8, .60)
    unknown["clv_ref_source"] = "Pinnacle değil"
    unknown["reference_members"][0]["source"] = "Pinnacle değil"
    assert OF.opportunities([_match([later, unknown])], NOW) == []


def test_report_recomputes_ev_and_ignores_broken_rows():
    no_value = _sel("MS 1", 1.8, .50)
    no_value["ev"] = .09
    bad = {**_sel("MS 2", 1.8, .60), "odds": float("inf")}
    valid = _sel("KG Var", 1.85, .60)
    valid["fair_odds"] = 9
    rows = OF.opportunities([_match([no_value, bad, valid])], NOW)
    assert [r["name"] for r in rows] == ["KG Var"]
    assert rows[0]["fair_odds"] == 1 / .60


def test_notification_only_marks_batch_that_was_sent(tmp_path):
    class Response:
        def raise_for_status(self):
            pass
    payloads = []
    def post(url, data, timeout, headers):
        payloads.append(data.decode())
        return Response()
    good = OF.opportunities([_match([_sel("MS 1", 1.8, .60)])], NOW)[0]
    rows = [dict(good, code=i) for i in range(11)]
    state = tmp_path / "state.json"
    assert OF.notify(rows, "example", state, post=post) == 10
    assert OF.notify(rows, "example", state, post=post) == 1
    assert OF.notify(rows, "example", state, post=post) == 0
    assert list(map(lambda b: len(b.splitlines()), payloads)) == [10, 1]
