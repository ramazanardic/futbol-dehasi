"""Yerel Nesine oran kaydı: yalnız değişen oran yazılır, ileri kayıt kimliği kullanılır (ağsız)."""

from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
from pathlib import Path

from quantfoot.evaluation import ileri_kayit as IK

ROOT = Path(__file__).resolve().parents[1]
NOW = dt.datetime(2026, 12, 12, 9, 0, tzinfo=dt.timezone.utc)


def _mod():
    spec = importlib.util.spec_from_file_location("oran_kaydi", ROOT / "scripts" / "oran_kaydi.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


def _payload(ms1=2.30):
    return {"sg": {"EA": [
        {"TYPE": 1, "C": 101, "HN": "Galatasaray", "AN": "Fenerbahçe", "LN": "Süper Lig", "ESD": "2026-12-12T20:00:00",
         "MA": [{"MTID": 1, "MS": 1, "OCA": [{"N": 1, "O": ms1}, {"N": 2, "O": 3.40}, {"N": 3, "O": 2.90}]},
                {"MTID": 12, "MS": 1, "OCA": [{"N": 1, "O": 1.80}, {"N": 2, "O": 1.95}]}]},
        {"TYPE": 1, "C": 104, "HN": "Uzak", "AN": "Maç", "ESD": "2026-12-20T20:00:00",
         "MA": [{"MTID": 1, "MS": 1, "OCA": [{"N": 1, "O": 2.0}, {"N": 2, "O": 3.0}, {"N": 3, "O": 4.0}]}]},
    ]}}


def _args(tmp_path, keskin=False):
    defter = IK.Ledger(tmp_path / "defter")
    defter.append("tahminler", [{"id": "202612121700-galatasaray-fenerbahce", "home": "Galatasaray",
                                 "away": "Fenerbahce", "kickoff_utc": "2026-12-12T17:00:00+00:00"}])
    return argparse.Namespace(kok=tmp_path / "kayit", defter=defter.root, ufuk=48, keskin=keskin, git_pull=False)


def test_records_only_changes_with_ledger_id(tmp_path):
    mod = _mod()
    args = _args(tmp_path)
    rec = mod.Recorder(args.kok)
    first = mod.run_once(args, rec, now=NOW, payload=_payload())
    assert first == {"nesine": "tamam", "mac": 1, "yeni": 1, "keskin": 0,  # uzak maç ufkun dışında
                     "baslamalar": ["2026-12-12T17:00:00+00:00"]}
    rows = IK.Ledger(args.kok).read("fiyatlar")
    r = rows[0]
    assert r["id"] == "202612121700-galatasaray-fenerbahce" and r["eslesme"] == "ileri_kayit"
    assert r["x12"] == [2.30, 3.40, 2.90] and r["ou25"] == [1.95, 1.80] and r["kaynak"] == "Nesine"
    assert {"id", "kayit_utc", "fetched_utc", "kaynak", "kickoff_utc", "x12", "ou25"} <= set(r)
    assert mod.run_once(args, rec, now=NOW + dt.timedelta(minutes=10), payload=_payload())["yeni"] == 0
    assert mod.run_once(args, rec, now=NOW + dt.timedelta(minutes=20), payload=_payload(2.25))["yeni"] == 1
    again = mod.Recorder(args.kok)  # yeniden başlayınca son durum dosyadan okunur
    assert again.add(mod.nesine_rows([{**m} for m in []], [], NOW)) == 0
    assert mod.run_once(args, again, now=NOW + dt.timedelta(minutes=30), payload=_payload(2.25))["yeni"] == 0
    assert len(IK.Ledger(args.kok).read("fiyatlar")) == 2


def test_sharp_prices_recorded_when_asked(tmp_path, monkeypatch):
    mod = _mod()
    args = _args(tmp_path, keskin=True)
    from quantfoot.markets import nesine_deger as nd

    ref = {"source": "Pinnacle (TheOddsAPI)", "home": "Galatasaray", "away": "Fenerbahce",
           "kickoff_utc": "2026-12-12T17:00:00+00:00", "fetched_utc": "2026-12-12T08:00:00+00:00",
           "x12": [2.10, 3.60, 3.70], "ou": [2.5, [1.85, 2.02]]}
    member = {"source": ref["source"], "at": ref["fetched_utc"]}
    ref.update(quote_members=[member], ou_quote_members=[member])
    monkeypatch.setattr(nd, "load_references", lambda *_a, **_k: [ref])
    out = mod.run_once(args, mod.Recorder(args.kok), now=NOW, payload=_payload())
    assert out["keskin"] == 1
    rows = IK.Ledger(args.kok).read("fiyatlar")
    assert {r["kaynak"] for r in rows} == {"Nesine", "Pinnacle (TheOddsAPI)"}
    sharp, = [r for r in rows if r["kaynak"] != "Nesine"]
    assert sharp["x12_kickoff_utc"] == sharp["ou25_kickoff_utc"] == ref["kickoff_utc"]
    wrong = {**ref, "kickoff_utc": "2026-12-12T17:15:00Z"}
    n = mod.nesine_rows(nd.parse_prebulten(_payload()), IK.Ledger(args.kok).read("tahminler"), NOW)
    assert mod.sharp_rows(n, [wrong]) == []


def test_unmatched_match_gets_own_id(tmp_path):
    mod = _mod()
    from quantfoot.markets import nesine_deger as nd

    rows = mod.nesine_rows(nd.parse_prebulten(_payload()), [], NOW)
    assert rows[0]["eslesme"] == "yok" and rows[0]["id"].startswith("202612121700-galatasaray-")
