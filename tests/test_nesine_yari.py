"""Nesine İY ve İY/MS oranları: resmî pazar kimliğiyle okunur, oranlarla sağlanır, ileri kayda motor olasılığı ve adil oranla girer (ağsız)."""

from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import ileri_kayit as S  # noqa: E402

from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402
from quantfoot.markets import nesine_deger as nd  # noqa: E402

T0 = dt.datetime(2026, 12, 12, 8, 0, tzinfo=dt.timezone.utc)
KO = "2026-12-12T17:00:00+00:00"
MS = (2.30, 3.40, 2.90)
OU = (1.80, 1.95)


def _half_odds(ms=MS, margin9=0.25, margin3=0.10):
    """Yarı Motoru'ndan Nesine'ye benzer marjlı İY/MS ve İY oranları (sıra: 1/1 1/X 1/2 X/1 ... 2/2)."""
    from quantfoot.models import yari_motoru as ym

    y = ym.predict_from_odds(list(ms), [OU[1], OU[0]])
    p9 = [y[f"İY/MS {k}"] for k in nd.HTFT_ORDER]
    p3 = [y["İY 1"], y["İY X"], y["İY 2"]]
    return ([round(sum(p9) / (p * (1 + margin9)), 2) for p in p9],
            [round(sum(p3) / (p * (1 + margin3)), 2) for p in p3])


def _oca(odds):
    return [{"N": i + 1, "O": o} for i, o in enumerate(odds)]


def _payload(ms=MS, iyms=None, iy=None, mtid9=5, mtid3=7, extra=()):
    o9, o3 = _half_odds(ms)
    markets = [{"MTID": 1, "MS": 1, "OCA": _oca(ms)}, {"MTID": 12, "MS": 1, "OCA": _oca([OU[0], OU[1]])},
               {"MTID": mtid9, "MS": 1, "OCA": _oca(iyms or o9)}, {"MTID": mtid3, "MS": 1, "OCA": _oca(iy or o3)},
               *extra]
    return {"sg": {"EA": [{"TYPE": 1, "C": 101, "HN": "Galatasaray", "AN": "Fenerbahçe", "LN": "Süper Lig",
                           "ESD": "2026-12-12T20:00:00", "MA": markets}]}}


# ------------------------------------------------------------------------------------------------ bülten
def test_half_markets_are_read_by_official_id():
    adlar = json.loads((ROOT / "src/quantfoot/data/nesine_pazarlar.json").read_text(encoding="utf-8"))
    assert adlar[str(nd.PRE_IY)]["title"] == "1. Yarı Sonucu"
    assert list(adlar[str(nd.PRE_IYMS)]["outcomes"].values()) == [k.replace("0", "X") for k in nd.HTFT_ORDER]
    o9, o3 = _half_odds()
    # 586 (ev sahibi hangi yarıda daha çok gol atar) İY/MS'nin ilk yarı toplamına gerçek İY'den daha yakın: tuzak.
    inv = [1 / o for o in o9]
    yakin = [round(1.10 ** -1 / (sum(inv[3 * j: 3 * j + 3]) / sum(inv)), 2) for j in range(3)]
    trap = {"MTID": 586, "MS": 1, "OCA": _oca(yakin)}
    [m] = nd.parse_prebulten(_payload(extra=(trap,)))
    assert m["odds"] == {"MS 1": 2.30, "MS X": 3.40, "MS 2": 2.90, "2,5 Alt": 1.80, "2,5 Üst": 1.95}
    assert m["yari_mtid"] == {"iyms": 5, "iy": 7}
    assert m["yari_odds"]["İY/MS 2/1"] == o9[6] and m["yari_odds"]["İY/MS 1/0"] == o9[1]
    assert [m["yari_odds"][k] for k in ("İY 1", "İY X", "İY 2")] == o3
    # Gerçek İY pazarı askıdaysa 586 onun yerine geçmez.
    payload = _payload(extra=(trap,))
    payload["sg"]["EA"][0]["MA"][3]["MS"] = 0
    [m] = nd.parse_prebulten(payload)
    assert not any(k in m["yari_odds"] for k in ("İY 1", "İY X", "İY 2")) and m["durum"]["İY"] == "kapalı"


@pytest.mark.parametrize("ms", [(1.25, 6.5, 11.0), (2.30, 3.40, 2.90), (4.5, 3.9, 1.75)])
def test_first_half_result_is_kept_when_htft_market_is_missing(ms):
    _, o3 = _half_odds(ms)
    ms_odds = dict(zip(("MS 1", "MS X", "MS 2"), ms))
    yari, ids = nd.half_markets([(7, dict(enumerate(o3, 1)))], ms_odds)
    assert ids == {"iy": 7} and list(yari.values()) == o3
    # Kimlik başka bir pazara geçerse (çifte şans, MS'nin kendisi) sağlama pazarı düşürür.
    for bozuk in ([1.35, 1.30, 1.55], list(ms)):
        assert nd.half_markets([(7, dict(enumerate(bozuk, 1)))], ms_odds) == ({}, {})


@pytest.mark.parametrize("ms", [(1.25, 6.5, 11.0), (2.30, 3.40, 2.90), (4.5, 3.9, 1.75), (1.08, 12.0, 26.0)])
def test_wrong_outcome_order_is_rejected(ms):
    o9, _ = _half_odds(ms)
    ft_major = [o9[i] for i in (0, 3, 6, 1, 4, 7, 2, 5, 8)]  # 1/1 X/1 2/1 ... sırası: MS toplamı tutmaz
    yari, ids = nd.half_markets([(5, dict(enumerate(ft_major, 1)))], {"MS 1": ms[0], "MS X": ms[1], "MS 2": ms[2]})
    assert yari == {} and ids == {}
    yari, ids = nd.half_markets([(5, dict(enumerate(o9, 1)))], {"MS 1": ms[0], "MS X": ms[1], "MS 2": ms[2]})
    assert ids == {"iyms": 5} and len(yari) == 9


def test_no_ms_or_closed_market_gives_no_half_odds():
    o9, o3 = _half_odds()
    assert nd.half_markets([(5, dict(enumerate(o9, 1)))], {}) == ({}, {})
    payload = _payload()
    payload["sg"]["EA"][0]["MA"][2]["MS"] = 0  # İY/MS askıda
    [m] = nd.parse_prebulten(payload)
    # Kapalı İY/MS'in oranı tanımaya yarar ama yazılmaz; açık İY yazılır, durum kapalıyı gösterir.
    assert not any(k.startswith("İY/MS") for k in m["yari_odds"]) and "İY X" in m["yari_odds"]
    assert m["durum"] == {"MS": "açık", "2,5 Alt/Üst": "açık", "İY": "açık", "İY/MS": "kapalı"}
    # Bütün pazarları kapalı maç: normalde atlanır, istenirse durumuyla döner.
    for mk in payload["sg"]["EA"][0]["MA"]:
        mk["MS"] = 0
    assert nd.parse_prebulten(payload) == []
    [c] = nd.parse_prebulten(payload, include_closed=True)
    assert c["odds"] == {} and "yari_odds" not in c and set(c["durum"].values()) == {"kapalı"}


def test_market_catalog_counts_open_markets():
    cat = nd.market_catalog(_payload())
    assert cat == {"1/3": 1, "12/2": 1, "5/9": 1, "7/3": 1}


# ------------------------------------------------------------------------------------------------ ileri kayıt
def _ref(x12=(2.10, 3.60, 3.70), ou=(1.85, 2.02)):
    return {"source": "Pinnacle (TheOddsAPI)", "home": "Galatasaray", "away": "Fenerbahce", "kickoff_utc": KO,
            "fetched_utc": "2026-12-12T07:30:00+00:00", "x12": list(x12), "ou": [2.5, list(ou)]}


def _refs():
    return {"generated_utc": "2026-12-12T07:30:00+00:00", "references": [_ref()]}


def test_nesine_odds_rows_carry_motor_fair_odds_and_only_grow_on_change(tmp_path):
    led = IK.Ledger(tmp_path)
    out = S.kaydet(led, _refs(), T0, nd.parse_prebulten(_payload()))
    assert out["nesine_oran"] == 1 and out["nesine_yari"] == 1
    [row] = led.read("nesine")
    assert row["nesine_kod"] == 101 and row["pazar_kimlik"] == {"iyms": 5, "iy": 7}
    keys = {"MS 1", "MS X", "MS 2", "2.5 Üst", "2.5 Alt", "İY 1", "İY X", "İY 2",
            *(f"İY/MS {k}" for k in IK.HTFT)}
    assert set(row["oranlar"]) == keys and set(row["motor_p"]) == keys
    [t] = led.read("tahminler")
    p21 = row["motor_p"]["İY/MS 2/1"]
    assert p21 == pytest.approx(t["yari"]["İY/MS 2/1"], abs=1e-4)  # aynı fiyattan Yarı Motoru
    assert row["adil_oran"]["İY/MS 2/1"] == round(1 / p21, 2)
    assert row["ev"]["İY X"] == pytest.approx(row["oranlar"]["İY X"] * row["motor_p"]["İY X"] - 1, abs=1e-4)
    # Aynı oranlar: yeni satır yok. İY/MS değişince yeni satır, eskisi aynen durur.
    first = next(tmp_path.glob("*/nesine.jsonl")).read_text(encoding="utf-8")
    assert S.kaydet(led, _refs(), T0 + dt.timedelta(hours=1), nd.parse_prebulten(_payload()))["nesine_oran"] == 0
    o9, _ = _half_odds()
    o9[0] = round(o9[0] + 0.05, 2)
    assert S.kaydet(led, _refs(), T0 + dt.timedelta(hours=2),
                    nd.parse_prebulten(_payload(iyms=o9)))["nesine_oran"] == 1
    assert next(tmp_path.glob("*/nesine.jsonl")).read_text(encoding="utf-8").startswith(first)


def test_old_rows_with_another_market_as_first_half_are_not_read(tmp_path):
    oranlar = {"MS 1": 2.3, "İY 1": 3.59, "İY X": 1.84, "İY 2": 2.65, "2Y 1": 3.0}
    satir = {"id": "a", "kickoff_utc": KO, "kayit_utc": "2026-12-18T10:00:00+00:00", "oranlar": oranlar,
             "ev": {"MS 1": -0.1, "İY X": 0.01}, "motor_p": {"MS 1": 0.4}}
    led = IK.Ledger(tmp_path)
    led.append("nesine", [{**satir, "pazar_kimlik": {"iyms": 5, "iy": 586}},
                          {**satir, "id": "b", "pazar_kimlik": {"iyms": 5, "iy": 7}}, {**satir, "id": "c"}])
    a, b, c = led.read("nesine")
    assert set(a["oranlar"]) == {"MS 1", "2Y 1"} and set(a["ev"]) == {"MS 1"}
    assert b["oranlar"] == c["oranlar"] == oranlar


def _events(day):
    return [{"id": "777", "kickoff": "2026-12-12T17:00Z", "home_names": ["Galatasaray"],
             "away_names": ["Fenerbahce", "Fenerbahçe"]}]


def _value_payload():
    o9, o3 = _half_odds()
    o9[6] = round(o9[6] * 1.3, 2)  # 2/1 Nesine'de motora göre yüksek (avantaj %5–50 arası)
    return _payload(iyms=o9, iy=o3)


@pytest.mark.parametrize("ht, tuttu", [((0, 1), True), ((1, 1), False), (None, None)])
def test_half_value_picks_settle_with_first_half_score(tmp_path, ht, tuttu):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(), T0, nd.parse_prebulten(_value_payload()))
    yari = [p for p in led.read("secimler") if p["tur"] == "yari_deger"]
    assert any(p["secim"] == "İY/MS 2/1" for p in yari)
    assert all(p["secim"].startswith("İY") and 0.05 <= p["ev"] < 0.5 for p in yari)

    def espn(_e):
        return {"completed": True, "status": "FT", "ft90": [2, 1], "ht": list(ht) if ht else None,
                "ht_evidence": "timeline"}

    S.sonuc(led, T0 + dt.timedelta(hours=12), day_events=_events, fetch_event=espn)
    settled = IK.settle_picks(*(led.read(k) for k in ("secimler", "tahminler", "sonuclar", "fiyatlar")))
    p21 = next(p for p in settled if p["tur"] == "yari_deger" and p["secim"] == "İY/MS 2/1")
    assert p21["tuttu"] is tuttu
    assert p21["kar"] == (None if tuttu is None else (p21["oran"] - 1 if tuttu else -1.0))
    text = IK.render("t", *(led.read(k) for k in ("tahminler", "sonuclar", "fiyatlar", "secimler")))
    assert f"İlk yarı skoru doğrulanan: {0 if ht is None else 1}/1" in text
    assert "Yarı Motoru değerli seçimi" in text


def test_run_notes_market_catalog_and_half_count(tmp_path):
    refs = tmp_path / "references.json"
    refs.write_text(json.dumps(_refs()), encoding="utf-8")
    bulten = tmp_path / "nesine.json"
    bulten.write_text(json.dumps(_payload()), encoding="utf-8")
    rc = S.main(["--referans", str(refs), "--bulten", str(bulten), "--kok", str(tmp_path / "d"), "--rapor",
                 str(tmp_path / "r"), "--adim", "kaydet", "--simdi", T0.isoformat()])
    assert rc == 0
    [run] = IK.Ledger(tmp_path / "d").read("calisma")
    assert run["nesine_pazar"] == {"1/3": 1, "5/9": 1, "7/3": 1}
    assert run["nesine_yari_mac"] == 1 and run["nesine_yari"] == 1


def test_latest_odds_snapshot_has_open_odds_and_closed_status(tmp_path):
    payload = _payload()
    payload["sg"]["EA"][0]["MA"][2]["MS"] = 0  # İY/MS kapandı
    closed = {"TYPE": 1, "C": 102, "HN": "Kapalı", "AN": "Maç", "ESD": "2026-12-12T21:00:00",
              "MA": [{"MTID": 1, "MS": 0, "OCA": _oca([2.0, 3.0, 4.0])}]}
    far = {"TYPE": 1, "C": 103, "HN": "Uzak", "AN": "Maç", "ESD": "2026-12-14T21:00:00",
           "MA": [{"MTID": 1, "MS": 1, "OCA": _oca([2.0, 3.0, 4.0])}]}
    payload["sg"]["EA"] += [closed, far]
    refs = tmp_path / "references.json"
    refs.write_text(json.dumps(_refs()), encoding="utf-8")
    bulten = tmp_path / "nesine.json"
    bulten.write_text(json.dumps(payload), encoding="utf-8")
    args = ["--referans", str(refs), "--bulten", str(bulten), "--kok", str(tmp_path / "d"), "--rapor",
            str(tmp_path / "r"), "--adim", "kaydet", "--simdi", T0.isoformat()]
    assert S.main(args) == 0
    snap = json.loads((tmp_path / "r" / "son_oranlar.json").read_text(encoding="utf-8"))
    assert snap["kayit_utc"] == IK.iso(T0) and snap["mac_sayisi"] == 2  # uzak maç ufkun dışında
    gs, kapali = snap["maclar"]
    assert gs["kod"] == 101 and gs["oranlar"]["MS 1"] == 2.30 and gs["oranlar"]["2.5 Üst"] == 1.95
    assert "İY X" in gs["oranlar"] and not any(k.startswith("İY/MS") for k in gs["oranlar"])
    assert gs["durum"]["İY/MS"] == "kapalı" and gs["durum"]["İY"] == "açık"
    assert kapali["kod"] == 102 and kapali["oranlar"] == {} and kapali["durum"] == {"MS": "kapalı"}
    # Nesine okunamazsa önceki görüntü aynen kalır.
    before = (tmp_path / "r" / "son_oranlar.json").read_text(encoding="utf-8")
    assert S.main([*args[:2], "--nesine-yok", *args[4:]]) == 0
    assert (tmp_path / "r" / "son_oranlar.json").read_text(encoding="utf-8") == before


def test_suspended_duplicate_cannot_supply_prices_for_open_half_market():
    o9, o3 = _half_odds()
    for pos, mtid, original in [(2, 5, o9), (3, 7, o3)]:
        payload = _payload()
        markets = payload["sg"]["EA"][0]["MA"]
        # The suspended copy matches the other markets better; only the open copy is actionable.
        markets[pos]["MS"] = 0
        changed = [round(v * 1.02, 2) for v in original]
        markets.append({"MTID": mtid, "MS": 1, "OCA": _oca(changed)})
        [m] = nd.parse_prebulten(payload)
        label = ("İY/MS 1/1" if mtid == 5 else "İY 1")
        assert m["yari_odds"][label] == changed[0]


def test_conflicting_open_half_market_copies_do_not_supply_prices():
    _, odds = _half_odds()
    payload = _payload(extra=({"MTID": 7, "MS": 1, "OCA": _oca([v * 1.01 for v in odds])},))
    [m] = nd.parse_prebulten(payload)
    assert "İY X" not in m["yari_odds"]
    assert "İY/MS 0/0" in m["yari_odds"]
