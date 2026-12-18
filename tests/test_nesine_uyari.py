"""Anlık Nesine gecikme taraması: taze fiyat şartı, iki borsa kuralı, eşik, pencere, tek kayıt, lig dışlama."""

from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import nesine_uyari as S  # noqa: E402

from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402
from quantfoot.markets import nesine_deger as nd  # noqa: E402
from quantfoot.markets import nesine_uyari as NU  # noqa: E402

NOW = dt.datetime(2026, 12, 12, 14, 0, tzinfo=dt.timezone.utc)
KO = "2026-12-12T17:00:00+00:00"


def _payload(ms=(2.40, 3.40, 3.00), ou=(1.80, 1.95), ko="2026-12-12T20:00:00", league="Süper Lig", code=101):
    return {"sg": {"EA": [{"TYPE": 1, "C": code, "HN": "Galatasaray", "AN": "Fenerbahçe", "LN": league,
                           "ESD": ko,
                           "MA": [{"MTID": 1, "MS": 1, "OCA": [{"N": i + 1, "O": o} for i, o in enumerate(ms)]},
                                  {"MTID": 12, "MS": 1, "OCA": [{"N": 1, "O": ou[0]}, {"N": 2, "O": ou[1]}]}]}]}}


def _ref(source="Smarkets (borsa)", x12=(2.10, 3.60, 3.70), ou=(1.85, 2.02), fetched="2026-12-12T13:55:00+00:00",
         home="Galatasaray", away="Fenerbahce"):
    return {"source": source, "home": home, "away": away, "kickoff_utc": KO, "fetched_utc": fetched,
            "x12": list(x12), "ou": [2.5, list(ou)], "x12_spread": .02, "ou_spread": .02}


def _bulten(**kw):
    return nd.parse_prebulten(_payload(**kw))


def test_alerts_only_above_threshold_with_kelly_amount():
    rows = NU.adaylar(_bulten(), [_ref()], NOW)
    assert [r["selection"] for r in rows] == ["MS 1"]   # 2.40 × ~0.46 − 1 ≈ %10
    r = rows[0]
    assert r["ev"] >= NU.ESIK and r["nesine_odds"] == 2.40 and 0 < r["miktar_pay"] <= 0.02
    assert r["code"] == 101 and r["sharp_n"] == 1
    # Eşik %4: %2-%4 arası fark uyarı değildir (değer listesine girer ama uyarı defterine yazılmaz).
    fair = nd.devig_power([2.10, 3.60, 3.70])[0]
    odds = round(1.03 / fair, 2)
    assert NU.adaylar(_bulten(ms=(odds, 3.40, 3.00)), [_ref()], NOW) == []


def test_stale_sharp_price_never_alerts():
    old = _ref(fetched="2026-12-12T13:20:00+00:00")  # 40 dk önce
    assert NU.adaylar(_bulten(), [old], NOW) == []


def test_both_exchanges_must_confirm_the_edge():
    smarkets = _ref()
    matchbook = _ref(source="Matchbook (borsa)", x12=(2.45, 3.40, 3.00))  # Matchbook farkı doğrulamıyor
    assert NU.adaylar(_bulten(), [smarkets, matchbook], NOW) == []
    both = _ref(source="Matchbook (borsa)", x12=(2.12, 3.60, 3.65))
    [r] = NU.adaylar(_bulten(), [smarkets, both], NOW)
    assert r["sharp_n"] == 2 and "Matchbook" in r["sharp_source"] and "Smarkets" in r["sharp_source"]


def test_window_and_last_minutes_and_excluded_league():
    far = NOW - dt.timedelta(hours=9)  # maç 9 saat sonra: pencere dışı
    assert NU.adaylar(_bulten(), [_ref()], far, pencere_h=8) == []
    soon = dt.datetime(2026, 12, 12, 16, 57, tzinfo=dt.timezone.utc)  # başlamaya 3 dk
    assert NU.adaylar(_bulten(), [_ref(fetched="2026-12-12T16:55:00+00:00")], soon) == []
    assert NU.adaylar(_bulten(), [_ref()], NOW, dislanan={"Süper Lig"}) == []


def test_day_cap_counts_earlier_alerts():
    [r] = NU.adaylar(_bulten(), [_ref()], NOW, gun_kullanilan={"2026-12-12": 0.10})
    assert r["miktar_pay"] == 0.0


def test_message_has_all_fields_and_no_mention():
    [r] = NU.adaylar(_bulten(), [_ref()], NOW)
    text = NU.mesaj(r, NOW)
    for part in ("Galatasaray - Fenerbahçe", "Süper Lig", "MS 1", "Nesine oranı: 2,40",
                 "Adil oran", "Fark: %", "20:00 TSİ"):
        assert part in text, part
    assert "miktar" not in text.lower() and "kasa" not in text.lower() and "Kelly" not in text
    assert "@" not in text and "<!--" not in text


def test_key_is_stable_when_odds_change():
    [a] = NU.adaylar(_bulten(), [_ref()], NOW)
    [b] = NU.adaylar(_bulten(ms=(2.55, 3.40, 2.80)), [_ref()], NOW)
    assert NU.anahtar(a) == NU.anahtar(b)


def _run(tmp_path, monkeypatch, bulten=None):
    tmp_path.mkdir(parents=True, exist_ok=True)
    b = tmp_path / "b.json"
    b.write_text(json.dumps(bulten or _payload()), encoding="utf-8")
    r = tmp_path / "r.json"
    r.write_text(json.dumps({"references": [_ref()]}), encoding="utf-8")
    args = S.build_parser().parse_args(["--bulten", str(b), "--referans", str(r), "--kok", str(tmp_path / "led"),
                                        "--rapor", str(tmp_path / "rap")])
    return S.tur(args, NOW)


def test_one_ledger_row_per_opportunity_and_nothing_sent(tmp_path, monkeypatch):
    import requests

    def no_network(*args, **kwargs):
        raise AssertionError("tarama hiçbir yere mesaj göndermemeli")

    monkeypatch.setattr(requests, "post", no_network)
    monkeypatch.setattr(requests.Session, "post", no_network)
    out = _run(tmp_path, monkeypatch)
    assert out["yeni_uyari"] == 1 and out["kayit"] == 1 and "hata" not in out
    [row] = IK.Ledger(tmp_path / "led").read("uyari")
    assert row["tur"] == "uyari" and row["secim"] == "MS 1" and "bildirim" not in row
    assert row["lig_adi"] == "Süper Lig" and row["anahtar"] == NU.anahtar({**row, "code": 101, "selection": "MS 1"})
    # Oran biraz değişti: aynı fırsat, defterdeki anahtar ikinci kaydı önler.
    out = _run(tmp_path, monkeypatch, _payload(ms=(2.50, 3.40, 2.90)))
    assert out["yeni_uyari"] == 0 and len(IK.Ledger(tmp_path / "led").read("uyari")) == 1


def test_parser_has_no_notification_options():
    opts = {a for act in S.build_parser()._actions for a in act.option_strings}
    assert "--bahset" not in opts and not any("telegram" in o for o in opts)
    assert not hasattr(S, "GitHub") and not hasattr(S, "telegram")


def test_live_round_reads_clock_after_fetching_prices(tmp_path, monkeypatch, freeze_module_clock):
    # Canlı turda borsa fiyatları çekildiği anın saatini taşır; tur saati çekimden önce alınırsa fiyatlar "gelecekte"
    # kalır ve hiç uyarı çıkmazdı.
    real = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
    ko = real + dt.timedelta(hours=3)
    esd = ko.astimezone(NU.TSI).strftime("%Y-%m-%dT%H:%M:%S")
    fetched = real + dt.timedelta(seconds=30)  # fiyat, tur başladıktan sonra çekildi
    live = {**_ref(fetched=fetched.isoformat()), "kickoff_utc": ko.isoformat()}
    current = real

    def fetch(pencere):
        nonlocal current
        current = fetched
        return [live], []

    freeze_module_clock(S, lambda: current)
    monkeypatch.setattr(S, "taze_fiyatlar", fetch)
    b = tmp_path / "b.json"
    b.write_text(json.dumps(_payload(ko=esd)), encoding="utf-8")
    args = S.build_parser().parse_args(["--bulten", str(b), "--kok", str(tmp_path / "led"),
                                        "--rapor", str(tmp_path / "rap"), "--kuru"])
    out = S.tur(args, real)
    assert out["aday"] == 1 and out["yeni_uyari"] == 1
    assert IK.utc(out["kayit_utc"]) == fetched


def test_small_clock_skew_is_tolerated_but_future_prices_are_not():
    ahead = _ref(fetched="2026-12-12T14:01:00+00:00")
    assert len(NU.taze([ahead], NOW)) == 1
    far_ahead = _ref(fetched="2026-12-12T14:10:00+00:00")
    assert NU.taze([far_ahead], NOW) == []


def _two_match_payload():
    one = _payload()["sg"]["EA"][0]
    two = {**one, "C": 202, "HN": "Beşiktaş", "AN": "Trabzonspor"}
    return {"sg": {"EA": [one, two]}}


def test_already_sent_alert_does_not_eat_the_day_cap_twice():
    bulten = nd.parse_prebulten(_two_match_payload())
    refs = [_ref(), _ref(home="Besiktas", away="Trabzonspor")]
    rows = NU.adaylar(bulten, refs, NOW)
    assert len(rows) == 2
    sent_key = NU.anahtar(rows[0])
    used = {"2026-12-12": 0.085}  # gönderilen uyarı dahil o güne yazılmış pay
    # Gönderilen uyarı aday listesinde kalırsa kalan %1,5'i yeni uyarıyla paylaşır ve yeni miktar yarıya iner.
    [new] = NU.adaylar(bulten, refs, NOW, gun_kullanilan=used, haric={sent_key})
    assert NU.anahtar(new) != sent_key
    assert new["miktar_pay"] == min(rows[1]["miktar_pay"], 0.015)


def test_round_problems_make_the_step_fail():
    assert S.tur_sorunlari({"keskin": 5, "keskin_hata": ["smarkets: Timeout"]}) == []  # öbür borsa çalıştı
    assert S.tur_sorunlari({"keskin": 0, "keskin_hata": []}) == []  # pencerede maç yok
    assert S.tur_sorunlari({"keskin": 0, "keskin_hata": ["smarkets: x", "matchbook: y"]})
    assert S.tur_sorunlari({"keskin": 3, "keskin_hata": [], "hata": ["github: HTTP 502"]}) == ["github: HTTP 502"]


def test_main_returns_error_when_nesine_unreachable(monkeypatch, capsys, tmp_path):
    def down(*a, **k):
        raise RuntimeError("HTTP 403")

    monkeypatch.setattr(S, "tur", down)
    assert S.main(["--simdi", "2026-12-11T14:00:00+00:00", "--kok", str(tmp_path)]) == 1
    assert "::error" in capsys.readouterr().out
    monkeypatch.setattr(S, "tur", lambda args, now: {"keskin": 4, "keskin_hata": [], "aday": 0})
    assert S.main(["--simdi", "2026-12-11T14:00:00+00:00", "--kok", str(tmp_path)]) == 0
    # sabit saat gerçek deftere yazamaz (geçmiş tarihli kayıt)
    assert S.main(["--simdi", "2026-12-11T14:00:00+00:00"]) == 2


def test_source_quality_gate_and_single_exchange_warning():
    single = NU.adaylar(_bulten(), [_ref()], NOW)
    assert len(single) == 1 and single[0]["kaynak_kalite"] == "tek_borsa_fiyati"
    assert "Tek borsa kaynağı" in NU.mesaj(single[0], NOW)
    # Çoklu kaynak kapısı tek borsayı reddeder, Pinnacle ya da 2 uyumlu borsayı geçirir.
    assert NU.adaylar(_bulten(), [_ref()], NOW, coklu_kaynak_zorunlu=True) == []
    pinnacle = _ref(source="Pinnacle (canlı)")
    [p_row] = NU.adaylar(_bulten(), [pinnacle], NOW, coklu_kaynak_zorunlu=True)
    assert p_row["kaynak_kalite"] == "keskin_taze"
    assert "Tek borsa kaynağı" not in NU.mesaj(p_row, NOW)
    both = [_ref(), _ref(source="Matchbook (borsa)", x12=(2.12, 3.60, 3.65))]
    [c_row] = NU.adaylar(_bulten(), both, NOW, coklu_kaynak_zorunlu=True)
    assert c_row["kaynak_kalite"] == "coklu_borsa_konsensus"


def test_steam_lag_detection_in_adaylar_and_mesaj():
    # Keskin piyasada MS 1 adil olasılığı ~0.41'den ~0.46'ya (+%5) fırlamış, Nesine 2.40'ta gecikmiş.
    prev = _ref(x12=(2.40, 3.40, 3.15), fetched="2026-12-12T12:00:00+00:00")
    curr = _ref(x12=(2.10, 3.60, 3.70), fetched="2026-12-12T13:55:00+00:00")
    [row] = NU.adaylar(_bulten(), [curr], NOW, onceki_refs=[prev])
    assert row["steam_lag_signal"] is True
    assert row["steam_delta"] >= 0.03
    assert "Piyasa hareketi (steam)" in NU.mesaj(row, NOW)


def test_secondary_and_half_markets_enforce_five_percent_threshold():
    # Nesine bülteni + ek pazarlar (KG Var, 3.5 Üst) ve İY 1
    b = _bulten(ms=(2.00, 3.40, 3.60), ou=(1.85, 1.85))
    b[0]["ek_odds"] = {"KG Var": 2.00, "KG Yok": 1.75, "3.5 Üst": 3.10, "3.5 Alt": 1.30, "1X": 1.80, "Tek/Çift": 2.20}
    b[0]["yari_odds"] = {"İY 1": 2.61, "İY X": 2.10, "İY 2": 4.20}
    ref = {
        **_ref(x12=(2.05, 3.45, 3.65), ou=(1.88, 1.92)),
        "markets": {
            "Both teams to score": {"YES|Yes": 0.53, "NO|No": 0.47},       # KG Var: 2.00*0.53-1 = +%6.0 (>= %4)
            "Over/under 3.5": {"OVER|Over 3.5": 0.35, "UNDER|Under 3.5": 0.65},  # 3.5 Üst: 3.10*0.35-1 = +%8.5
            "Half-time result": {"HOME|GS": 0.40, "DRAW|Draw": 0.38, "AWAY|FB": 0.22},  # İY 1: 2.61*0.40-1 = +%4.4 (< %5!)
            "Odd or even score": {"ODD|Odd": 0.52, "EVEN|Even": 0.48},
        },
    }
    rows = NU.adaylar(b, [ref], NOW, ek_pazarlar=True)
    sels = {r["selection"] for r in rows}
    assert "KG Var" in sels and "3.5 Üst" in sels
    assert "İY 1" not in sels  # %4.4 yarı pazar eşiği (%5) altında
    assert "1X" not in sels and "Tek/Çift" not in sels
    # İY 1 oranı 2.70'e çıkınca (+%8.0 >= %5) geçer
    b[0]["yari_odds"]["İY 1"] = 2.70
    rows2 = NU.adaylar(b, [ref], NOW, ek_pazarlar=True)
    assert "İY 1" in {r["selection"] for r in rows2}


def test_cli_flags_coklu_kaynak_and_onceki_referans(tmp_path, monkeypatch):
    tmp_path.mkdir(parents=True, exist_ok=True)
    b = tmp_path / "b.json"
    b.write_text(json.dumps(_payload()), encoding="utf-8")
    r_prev = tmp_path / "prev.json"
    r_prev.write_text(json.dumps({"references": [_ref(x12=(2.40, 3.40, 3.15), fetched="2026-12-12T12:00:00+00:00")]}),
                      encoding="utf-8")
    r_curr = tmp_path / "curr.json"
    r_curr.write_text(json.dumps({"references": [_ref(), _ref(source="Matchbook (borsa)", x12=(2.12, 3.60, 3.65))]}),
                      encoding="utf-8")
    args = S.build_parser().parse_args([
        "--bulten", str(b), "--referans", str(r_curr), "--onceki-referans", str(r_prev),
        "--coklu-kaynak", "--kok", str(tmp_path / "led"), "--rapor", str(tmp_path / "rap"),
    ])
    out = S.tur(args, NOW)
    assert out["yeni_uyari"] == 1
    [row] = IK.Ledger(tmp_path / "led").read("uyari")
    assert row["kaynak_kalite"] == "coklu_borsa_konsensus"
    assert row["steam_lag_signal"] is True and row["steam_delta"] >= 0.03


def test_multisource_gate_does_not_invent_spreads_or_count_duplicate_exchange():
    one = _ref()
    second = _ref(source="Matchbook (borsa)")
    del second["x12_spread"]
    assert NU.adaylar(_bulten(), [one, second], NOW, coklu_kaynak_zorunlu=True) == []
    duplicate = _ref(source="Smarkets (alternate transport)")
    assert NU.adaylar(_bulten(), [one, duplicate], NOW, coklu_kaynak_zorunlu=True) == []


def test_steam_requires_strictly_earlier_observation_from_the_same_provider():
    current = _ref()
    future = _ref(x12=(2.4, 3.4, 3.15), fetched="2026-12-12T13:58:00+00:00")
    other = _ref(source="Matchbook (borsa)", x12=(2.4, 3.4, 3.15),
                 fetched="2026-12-12T12:00:00+00:00")
    [row] = NU.adaylar(_bulten(), [current], NOW, onceki_refs=[future, other])
    assert "steam_delta" not in row


def test_extra_markets_do_not_admit_women_bad_prices_or_unverified_combos():
    [row] = _bulten(ms=(2.0, 3.4, 3.6), ou=(1.85, 1.85))
    row["ek_odds"] = {"KG Var": "bad", "3.5 Üst": float("inf"), "MS 1 + KG Var": 4.0}
    ref = {**_ref(), "markets": {
        "Both teams to score": {"YES|Yes": .53, "NO|No": .47},
        "Over/under 3.5": {"OVER|Over": .35, "UNDER|Under": .65},
        "Winner and both teams to score": {
            "HOME_YES|A": .30, "DRAW_YES|B": .1, "AWAY_YES|C": .1,
            "HOME_NO|D": .2, "DRAW_NO|E": .1, "AWAY_NO|F": .2,
        },
    }}
    assert NU.adaylar([row], [ref], NOW, ek_pazarlar=True) == []
    row["ek_odds"] = {"KG Var": 2.0}
    assert NU.adaylar([{**row, "league": "Kadın Süper Lig"}], [ref], NOW, ek_pazarlar=True) == []
    assert NU.adaylar([row], [{**ref, "isWomen": True}], NOW, ek_pazarlar=True) == []


def test_direct_market_rejects_duplicate_or_extra_outcomes():
    ref = {"markets": {"Both teams to score": {"YES|A": .27, "YES|B": .53, "NO|No": .47}}}
    assert not NU.direct_fair(ref)
    ref = {"markets": {"Both teams to score": {"YES|Yes": .50, "NO|No": .48, "OTHER|Other": .02}}}
    assert not NU.direct_fair(ref)


def test_single_exchange_requires_six_percent_edge_while_consensus_keeps_four():
    # MS 1 adil olasılık ~0.46; oran = round(1.05 / fair, 2) -> %5 EV
    fair = nd.devig_power([2.10, 3.60, 3.70])[0]
    odds_5pct = round(1.05 / fair, 2)
    b = _bulten(ms=(odds_5pct, 3.40, 3.00))
    # Tek borsa %5 EV'de elenir (%6 altı)
    assert NU.adaylar(b, [_ref()], NOW) == []
    # İki uyumlu borsa veya Pinnacle %5 EV'de geçer (%4 üstü)
    both = [_ref(), _ref(source="Matchbook (borsa)", x12=(2.10, 3.60, 3.70))]
    [row] = NU.adaylar(b, both, NOW)
    assert row["kaynak_kalite"] == "coklu_borsa_konsensus"


def test_single_exchange_above_six_percent_keeps_strict_source_and_custom_floors():
    fair = nd.devig_power([2.10, 3.60, 3.70])[0]
    b = _bulten(ms=(round(1.067 / fair, 2), 3.40, 3.00))
    [accepted] = NU.adaylar(b, [_ref()], NOW)
    assert accepted["ev"] >= 0.06
    assert not NU.adaylar(b, [_ref()], NOW, esik=0.08)
    assert not NU.adaylar(b, [_ref()], NOW, coklu_kaynak_zorunlu=True)
    assert not NU.adaylar(b, [{**_ref(), "x12_spread": 0.10}], NOW)


def test_alert_ledger_link_needs_exact_unambiguous_kickoff():
    b = {"home": "Galatasaray", "away": "Fenerbahce", "kickoff_utc": KO}
    assert S._ledger_id(b, [{**b, "id": "old", "kickoff_utc": "2026-12-12T16:45:00Z"}]) is None
    assert S._ledger_id(b, [{**b, "id": "current"}]) == "current"
    assert S._ledger_id(b, [{**b, "id": "a"}, {**b, "id": "b"}]) is None


def test_alert_ledger_keeps_reference_evidence():
    b = {"home": "Galatasaray", "away": "Fenerbahce", "kickoff_utc": KO, "selection": "MS 1",
         "nesine_odds": 2.3, "fair_prob": .48, "ev": .104, "sharp_source": "Pinnacle",
         "sharp_fetched_utc": IK.iso(NOW), "sharp_evidence": [{"t": IK.iso(NOW), "ko": KO}]}
    r = S.kayit_satiri(b, NOW, "m")
    assert r["referans_utc"] == IK.iso(NOW)
    assert r["keskin_kanit"] == b["sharp_evidence"]


def test_match_cap_counts_earlier_alerts_on_the_same_match():
    [r] = NU.adaylar(_bulten(), [_ref()], NOW)
    assert r["miktar_pay"] > 0
    mk = NU.mac_anahtari(NU.anahtar(r))
    # Aynı maça önceki turda başka bir seçimle %2 bağlandıysa yeni seçim maç tavanını aşamaz.
    [full] = NU.adaylar(_bulten(), [_ref()], NOW, mac_kullanilan={mk: 0.02})
    assert full["miktar_pay"] == 0.0
    [part] = NU.adaylar(_bulten(), [_ref()], NOW, mac_kullanilan={mk: 0.015})
    assert part["miktar_pay"] == min(r["miktar_pay"], 0.005)
    # Başka maçın payı bu maçı etkilemez.
    [other] = NU.adaylar(_bulten(), [_ref()], NOW, mac_kullanilan={"2026-12-12|baska": 0.02})
    assert other["miktar_pay"] == r["miktar_pay"]


def test_ledger_match_usage_sums_selections_of_the_same_match():
    rows = [{"anahtar": "2026-12-12|101|MS 1", "miktar_pay": 0.01}, {"anahtar": "2026-12-12|101|2.5 Üst", "miktar_pay": 0.0075},
            {"anahtar": "2026-12-12|202|MS 2", "miktar_pay": 0.02}, {"miktar_pay": 0.5}]
    assert S._mac_kullanilan(rows) == {"2026-12-12|101": 0.0175, "2026-12-12|202": 0.02}


def test_genc_lig_izleme_etiketi():
    from quantfoot.markets.nesine_uyari import genc_lig_mi
    assert genc_lig_mi({"league": "İngiltere Profesyonel Gelişim Ligi"})
    assert genc_lig_mi({"league": "İngiltere Premier Lig 2, 1. Grup"})
    assert genc_lig_mi({"home": "Millwall U21", "away": "Charlton U21"})
    assert genc_lig_mi({"home": "Bayern Münih II", "away": "Unterhaching"})
    assert not genc_lig_mi({"league": "İngiltere Premier Lig", "home": "Arsenal", "away": "Chelsea"})
    assert not genc_lig_mi({"league": "İspanya Kral Kupası", "home": "Granada", "away": "Athletic Bilbao"})
