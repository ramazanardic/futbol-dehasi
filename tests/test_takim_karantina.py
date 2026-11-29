"""Takım karantina kuyruğu: tekil yazım, boş ad yok, anahtar kararlı."""

from __future__ import annotations

from quantfoot.data import takim_karantina as tk


def test_anahtar_strips_accents_and_punct():
    assert tk.anahtar("Atlético Madrid!") == tk.anahtar("Atletico Madrid")
    assert tk.anahtar("  F.C. Porto ") == "f c porto" or "porto" in tk.anahtar("F.C. Porto")


def test_kaydet_writes_once(tmp_path):
    q = tmp_path / "k.jsonl"
    assert tk.kaydet("test", "Beşiktaş", baglam={"lig": "T1"}, path=q) is True
    assert tk.kaydet("test", "Besiktas", path=q) is False  # aynı anahtar
    recs = tk.oku(q)
    assert len(recs) == 1
    assert recs[0]["kaynak"] == "test"
    assert recs[0]["ham_ad"] == "Beşiktaş"
    assert "ts_utc" in recs[0]


def test_empty_name_not_written(tmp_path):
    q = tmp_path / "k.jsonl"
    assert tk.kaydet("test", "   ", path=q) is False
    assert tk.oku(q) == []
