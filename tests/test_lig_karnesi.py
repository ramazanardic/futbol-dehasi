"""Lig karnesi: lig lig CLV ve kâr, az örnekte dışlama yok, belirgin kaybettiren lig çıkar, değer listesi uyar."""

from __future__ import annotations

import datetime as dt
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import ileri_kayit as S  # noqa: E402

from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402
from quantfoot.evaluation import lig_karnesi as LK  # noqa: E402
from quantfoot.markets import nesine_deger as nd  # noqa: E402


def _picks(lig, n, clv_mean, sd=0.05, seed=1, tur="deger"):
    rnd = random.Random(seed)
    return [{"id": f"{lig}-{i}", "tur": tur, "secim": "MS 1", "oran": 2.0, "lig_adi": lig,
             "kayit_utc": f"2026-12-01T{i % 24:02d}:00:00+00:00", "clv": clv_mean + rnd.gauss(0, sd),
             "kar": 1.0 if i % 2 else -1.0, "tuttu": bool(i % 2)} for i in range(n)]


def test_small_samples_are_never_excluded():
    rows = LK.ozet(_picks("A Ligi", LK.MIN_N - 1, -0.20))
    assert rows[0]["clv_n"] == LK.MIN_N - 1 and not rows[0]["dislandi"]


def test_clearly_losing_league_is_excluded_noisy_one_is_not():
    rows = {r["lig"]: r for r in LK.ozet(_picks("Kötü", 80, -0.05) + _picks("Gürültülü", 80, -0.005, sd=0.11)
                                         + _picks("İyi", 80, 0.03, seed=3))}
    assert rows["Kötü"]["dislandi"] and rows["Kötü"]["clv"] + rows["Kötü"]["clv_ci"] < 0
    assert not rows["Gürültülü"]["dislandi"] and not rows["İyi"]["dislandi"]
    assert [r["lig"] for r in LK.ozet(_picks("Kötü", 80, -0.05) + _picks("İyi", 80, 0.03))][0] == "İyi"
    text = LK.render(list(rows.values()))
    assert "Dışlanan lig: Kötü." in text and "örnek az" not in text


def test_unknown_league_never_excluded_and_value_plus_alert_counted_once():
    rows = LK.ozet(_picks(None, 80, -0.10))
    assert rows[0]["lig"] == LK.BILINMIYOR and not rows[0]["dislandi"]
    both = _picks("B", 3, 0.02) + _picks("B", 3, 0.02, tur="uyari") + _picks("B", 3, 0.02, tur="en_guvenli")
    assert LK.ozet(both)[0]["secim"] == 3


def test_json_roundtrip_and_value_bets_filter(tmp_path, monkeypatch):
    rows = LK.ozet(_picks("Kötü", 80, -0.05))
    path = tmp_path / "lig_karnesi.json"
    path.write_text(LK.karne_json(rows), encoding="utf-8")
    assert LK.dislanan_ligler(path) == set()  # LIG_DISLAMA kapalı: karne yazılır ama lig dışlanmaz
    monkeypatch.setattr("quantfoot.markets.selection_policy.LIG_DISLAMA", True)
    assert LK.dislanan_ligler(path) == {"Kötü"}
    assert LK.dislanan_ligler(tmp_path / "yok.json") == set()
    payload = {"sg": {"EA": [{"TYPE": 1, "C": 1, "HN": "Galatasaray", "AN": "Fenerbahçe", "LN": "Kötü",
                              "ESD": "2026-12-12T20:00:00",
                              "MA": [{"MTID": 1, "MS": 1, "OCA": [{"N": 1, "O": 2.4}, {"N": 2, "O": 3.4},
                                                                   {"N": 3, "O": 3.0}]}]}]}}
    ref = {"source": "Smarkets (borsa)", "home": "Galatasaray", "away": "Fenerbahce",
           "kickoff_utc": "2026-12-12T17:00:00+00:00", "fetched_utc": "2026-12-12T13:55:00+00:00",
           "x12": [2.10, 3.60, 3.70]}
    now = dt.datetime(2026, 12, 12, 14, 0, tzinfo=dt.timezone.utc)
    bulten = nd.parse_prebulten(payload)
    assert nd.value_bets(bulten, [ref], now=now)
    assert nd.value_bets(bulten, [ref], now=now, dislanan={"Kötü"}) == []


def test_ozet_step_writes_league_report_from_ledger(tmp_path):
    led = IK.Ledger(tmp_path / "led")
    ko = "2026-12-12T17:00:00+00:00"
    led.append("tahminler", [{"id": "m1", "kickoff_utc": ko, "kayit_utc": "2026-12-12T09:00:00Z", "home": "A", "away": "B", "lig": None}])
    led.append("fiyatlar", [{"id": "m1", "kickoff_utc": ko, "kayit_utc": "2026-12-12T16:50:00+00:00",
                             "fetched_utc": "2026-12-12T16:50:00+00:00", "x12": [2.0, 3.5, 4.0], "ou25": None}])
    led.append("secimler", [{"id": "m1", "kickoff_utc": ko, "kayit_utc": "2026-12-12T10:00:00+00:00", "tur": "deger",
                             "secim": "MS 1", "oran": 2.2, "lig_adi": "Süper Lig"}])
    led.append("sonuclar", [{"id": "m1", "kickoff_utc": ko, "ft": [2, 0], "ht": None}])
    led.append("uyari", [{"id": "m1", "kickoff_utc": ko, "kayit_utc": "2026-12-12T12:00:00+00:00", "tur": "uyari",
                          "secim": "2.5 Üst", "oran": 2.0, "lig_adi": "Süper Lig"}])
    rap = tmp_path / "rap"
    assert S.main(["--adim", "ozet", "--kok", str(led.root), "--rapor", str(rap)]) == 0
    karne = json.loads((rap / "lig_karnesi.json").read_text(encoding="utf-8"))
    [row] = karne["ligler"]
    assert row["lig"] == "Süper Lig" and row["secim"] == 2 and row["clv_n"] == 1 and abs(row["kar"] - 0.2) < 1e-9
    assert karne["dislanan"] == []
    assert "| Süper Lig | 2 | 1 |" in (rap / "LIGLER.md").read_text(encoding="utf-8")
    assert "Anlık Nesine gecikme uyarısı" in (rap / "GENEL.md").read_text(encoding="utf-8")


def test_excluded_league_picks_are_still_recorded_and_marked(tmp_path):
    from test_ileri_kayit import T0, _bulten, _ref, _refs

    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, _bulten(), dislanan={"Süper Lig"})
    deger = [p for p in led.read("secimler") if p["tur"] == "deger"]
    assert deger and all(p["lig_disi"] and p["lig_adi"] == "Süper Lig" for p in deger)
