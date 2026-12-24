"""Nesine – keskin piyasa değer listesi."""

from __future__ import annotations

import datetime as dt

from quantfoot.markets import nesine_deger as nd

NOW = dt.datetime(2026, 12, 12, 10, 0, tzinfo=dt.timezone.utc)


def _payload():
    return {"sg": {"EA": [
        {"TYPE": 1, "C": 101, "HN": "Galatasaray", "AN": "Fenerbahçe", "LN": "Süper Lig", "ESD": "2026-12-12T20:00:00",
         "MA": [{"MTID": 1, "MS": 1, "OCA": [{"N": 1, "O": 2.30}, {"N": 2, "O": 3.40}, {"N": 3, "O": 2.90}]},
                {"MTID": 12, "MS": 1, "OCA": [{"N": 1, "O": 1.80}, {"N": 2, "O": 1.95}]}]},
        {"TYPE": 1, "C": 102, "HN": "Kapalı", "AN": "Pazar", "ESD": "2026-12-12T20:00:00",
         "MA": [{"MTID": 1, "MS": 0, "OCA": [{"N": 1, "O": 2.0}, {"N": 2, "O": 3.0}, {"N": 3, "O": 4.0}]}]},
        {"TYPE": 2, "C": 103, "HN": "Basket", "AN": "Maçı", "MA": []},
    ]}}


def _ref(**kw):
    r = {"source": "Pinnacle (TheOddsAPI)", "home": "Galatasaray", "away": "Fenerbahce",
         "kickoff_utc": "2026-12-12T17:00:00+00:00", "fetched_utc": "2026-12-12T08:00:00+00:00",
         "x12": [2.10, 3.60, 3.70], "ou": [2.5, [1.85, 2.02]]}
    r.update(kw)
    if "TheOddsAPI" in r["source"]:
        member = {"source": r["source"], "at": r["fetched_utc"]}
        r.setdefault("quote_members", [member])
        r.setdefault("ou_quote_members", [member] if r.get("ou") else [])
    return r


def test_parse_skips_closed_markets_and_other_sports():
    rows = nd.parse_prebulten(_payload())
    assert [r["code"] for r in rows] == [101]
    assert rows[0]["odds"] == {"MS 1": 2.30, "MS X": 3.40, "MS 2": 2.90, "2,5 Alt": 1.80, "2,5 Üst": 1.95}
    assert rows[0]["kickoff_utc"].startswith("2026-12-12T17:00")  # TSİ -> UTC


def test_league_name_comes_from_league_table():
    """Canlı bültende maç satırında LN yok: lig adı LC -> sg.LA[LID].N ile bulunur (11 Ara: 511 maçın hepsi boştu)."""
    pay = _payload()
    ev = pay["sg"]["EA"][0]
    del ev["LN"]
    ev["LC"] = 584
    pay["sg"]["LA"] = [{"LID": 584, "N": "Türkiye Süper Ligi", "CC": "TR"}, {"LID": "12", "N": "İngiltere 2. Lig"}]
    assert nd.parse_prebulten(pay)[0]["league"] == "Türkiye Süper Ligi"
    ev["LC"] = "584"  # kod metin gelse de eşleşir
    assert nd.parse_prebulten(pay)[0]["league"] == "Türkiye Süper Ligi"
    ev["LC"] = 999  # tabloda yoksa boş kalır, hata vermez
    assert nd.parse_prebulten(pay)[0]["league"] is None
    ev["LN"] = "Süper Lig"  # satırda ad varsa o kullanılır
    assert nd.parse_prebulten(pay)[0]["league"] == "Süper Lig"
    assert nd.league_names({}) == {} and nd.league_names({"sg": {"LA": [{"LID": 1}, "x"]}}) == {}


def test_devig_power_sums_to_one_and_keeps_longshot():
    p = nd.devig_power([1.03, 13.0, 26.0])
    assert abs(sum(p) - 1) < 1e-9 and p[2] > 0.005


def test_nesine_margin_is_removed_proportionally():
    odds = [1.16, 4.18, 6.82]  # Nesine'nin gerçek MS üçlüsü, payı ~%25
    p = nd.nesine_adil(odds)
    assert abs(sum(p) - 1) < 1e-12
    assert all(abs(p[i] / p[0] - odds[0] / odds[i]) < 1e-12 for i in (1, 2))
    assert p[0] < nd.devig_power(odds)[0]  # Power favoriyi şişirir
    assert nd.nesine_adil([1.0, 2.0]) is None and nd.nesine_adil([float("nan"), 2.0]) is None


def test_value_bets_lists_only_edges_above_threshold():
    rows = nd.value_bets(nd.parse_prebulten(_payload()), [_ref()], now=NOW)
    sels = {r["selection"]: r for r in rows}
    assert "MS 1" in sels and sels["MS 1"]["ev"] >= nd.MIN_EV
    assert all(r["ev"] >= nd.MIN_EV for r in rows)
    assert "MS 2" not in sels  # Nesine 2.90 < adil ~3.9
    assert rows == sorted(rows, key=lambda r: -r["ev"])


def test_stale_wrong_time_or_wrong_team_reference_is_ignored():
    m = nd.parse_prebulten(_payload())
    assert nd.value_bets(m, [_ref(fetched_utc="2026-12-11T08:00:00+00:00")], now=NOW) == []
    assert nd.value_bets(m, [_ref(kickoff_utc="2026-12-13T17:00:00+00:00")], now=NOW) == []
    assert nd.value_bets(m, [_ref(home="Besiktas")], now=NOW) == []


def test_low_odds_are_kept_and_implausible_edges_are_dropped():
    m = [{"home": "Galatasaray", "away": "Fenerbahçe", "kickoff_utc": "2026-12-12T17:00:00+00:00",
          "odds": {"MS 1": 1.25, "MS 2": 9.0}}]
    low = nd.value_bets(m, [_ref(x12=[1.20, 6.0, 15.0])], now=NOW, min_ev=-1.0)
    assert any(r["selection"] == "MS 1" for r in low)
    m[0]["odds"]["MS 1"] = 1.24
    below = nd.value_bets(m, [_ref(x12=[1.20, 6.0, 15.0])], now=NOW, min_ev=-1.0)
    assert any(r["selection"] == "MS 1" for r in below)  # sabit alt oran yok
    floor = nd.value_bets(m, [_ref(x12=[1.20, 6.0, 15.0])], now=NOW, min_ev=-1.0, min_odds=1.25)
    assert all(r["selection"] != "MS 1" for r in floor)  # çağıran isterse kendi alt sınırını koyar
    big = nd.value_bets(m, [_ref(x12=[1.5, 4.0, 5.0])], now=NOW, min_ev=0.0)
    assert all(r["ev"] < nd.MAX_EV for r in big)


def test_pinnacle_preferred_over_exchange():
    m = nd.parse_prebulten(_payload())
    ex = _ref(source="Smarkets (borsa)", x12=[2.5, 3.4, 3.0])
    pin = _ref()
    assert nd.match_reference(m[0], [ex, pin]) is pin
    # Borsa daha yüksek olasılık söylese de değer Pinnacle'ınkini aşan bir olasılıkla hesaplanmaz.
    fair = nd.sharp_fair(pin)
    rows = nd.value_bets(m, [ex, pin], now=NOW, min_ev=-1.0)
    assert rows and all(r["fair_prob"] <= round(fair[r["selection"]], 4) for r in rows)


def test_stale_pinnacle_does_not_hide_fresh_exchange_price():
    # Eski Pinnacle satırı ad/kaynak sırasıyla önce seçilip yaşı yüzünden atılınca maç tümden kayboluyordu.
    m = nd.parse_prebulten(_payload())
    old = _ref(fetched_utc="2026-12-11T08:00:00+00:00")  # 26 saat önce
    fresh = _ref(source="Smarkets (borsa)", fetched_utc="2026-12-12T09:50:00+00:00")
    rows = nd.value_bets(m, [old, fresh], now=NOW)
    assert rows and {r["sharp_source"] for r in rows} == {"Smarkets (borsa)"}


def test_fetch_reports_http_error(monkeypatch):
    class R:
        status_code = 403

    class S:
        def get(self, *a, **k):
            return R()

    try:
        nd.fetch_prebulten(session=S())
    except RuntimeError as exc:
        assert "403" in str(exc)
    else:  # pragma: no cover
        raise AssertionError("hata bekleniyordu")


def test_parse_prebulten_extracts_extended_markets_with_double_chance_and_odd_even():
    pay = _payload()
    pay["sg"]["EA"][0]["MA"].extend([
        {"MTID": 3, "MS": 1, "OCA": [{"N": 1, "O": 1.35}, {"N": 2, "O": 1.25}, {"N": 3, "O": 1.50}]},  # Çifte Şans
        {"MTID": 9, "MS": 1, "OCA": [{"N": 1, "O": 2.45}, {"N": 2, "O": 2.55}, {"N": 3, "O": 3.10}]},  # 2. Yarı Sonucu
        {"MTID": 38, "MS": 1, "OCA": [{"N": 1, "O": 1.72}, {"N": 2, "O": 1.98}]},  # KG Var/Yok
        {"MTID": 13, "MS": 1, "OCA": [{"N": 1, "O": 1.32}, {"N": 2, "O": 2.85}]},  # 3,5 Alt/Üst
        {"MTID": 20, "MS": 1, "SOV": "1.5", "OCA": [{"N": 1, "O": 1.65}, {"N": 2, "O": 2.05}]},  # Ev 1,5
        {"MTID": 343, "MS": 1, "OCA": [{"N": 1, "O": 4.40}, {"N": 4, "O": 3.30}]},  # MS & 2,5
        {"MTID": 446, "MS": 1, "OCA": [{"N": 2, "O": 2.25}, {"N": 3, "O": 2.40}]},  # 2,5 & KG
        {"MTID": 10, "MS": 1, "OCA": [{"N": 1, "O": 1.33}, {"N": 2, "O": 1.45}, {"N": 3, "O": 1.48}]},  # 2Y ÇŞ
        {"MTID": 8, "MS": 1, "OCA": [{"N": 1, "O": 1.20}, {"N": 2, "O": 1.60}, {"N": 3, "O": 1.40}]},  # İY ÇŞ
        {"MTID": 49, "MS": 1, "OCA": [{"N": 1, "O": 1.90}, {"N": 2, "O": 1.85}]},  # Tek/Çift
        {"MTID": 450, "MS": 1, "OCA": [{"N": 1, "O": 2.00}, {"N": 2, "O": 1.75}]},  # İY Tek/Çift
    ])
    row = nd.parse_prebulten(pay)[0]
    assert row["odds"] == {"MS 1": 2.30, "MS X": 3.40, "MS 2": 2.90, "2,5 Alt": 1.80, "2,5 Üst": 1.95}
    ek = row["ek_odds"]
    assert ek["KG Var"] == 1.72 and ek["KG Yok"] == 1.98
    assert ek["2Y 1"] == 2.45 and ek["3.5 Üst"] == 2.85 and ek["Ev 1.5 Üst"] == 2.05
    assert ek["MS 1 + 2.5 Üst"] == 3.30 and ek["2.5 Üst + KG Var"] == 2.25
    assert (ek["ÇŞ 1X"], ek["ÇŞ 12"], ek["ÇŞ X2"]) == (1.35, 1.25, 1.50)
    assert (ek["2Y ÇŞ 1X"], ek["2Y ÇŞ 12"], ek["2Y ÇŞ X2"]) == (1.33, 1.45, 1.48)
    assert not any(k.startswith("İY ÇŞ") for k in ek)  # İY üçlü sonucu yok: tutarlılık denetlenemez
    assert (ek["Tek"], ek["Çift"], ek["İY Tek"], ek["İY Çift"]) == (1.90, 1.85, 2.00, 1.75)


def test_double_chance_must_match_the_same_list_result_prices():
    trio = [2.30, 3.40, 2.90]
    assert nd._dc_consistent([1.35, 1.25, 1.50], trio)
    assert not nd._dc_consistent([1.50, 1.25, 1.35], trio)  # sıra kayması
    assert not nd._dc_consistent([2.30, 3.40, 2.90], trio)  # üçlü sonuç çifte şans sanılmış
    assert not nd._dc_consistent([1.35, 1.0, 1.50], trio)


def test_live_value_floor_never_accepts_reference_older_than_two_hours():
    matches = nd.parse_prebulten(_payload())
    just_old = _ref(fetched_utc=(NOW - dt.timedelta(hours=2, seconds=1)).isoformat())
    assert nd.value_bets(matches, [_ref()], now=NOW)
    assert nd.value_bets(matches, [just_old], now=NOW) == []
    assert nd.value_bets(matches, [just_old], now=NOW, max_age_h=12.0) == []


def test_value_list_does_not_return_started_matches():
    matches = nd.parse_prebulten(_payload())
    start = dt.datetime.fromisoformat(matches[0]["kickoff_utc"])
    fresh = _ref(fetched_utc=(start - dt.timedelta(minutes=2)).isoformat())
    assert nd.value_bets(matches, [fresh], now=start - dt.timedelta(seconds=1))
    assert nd.value_bets(matches, [fresh], now=start) == []


def test_scalar_power_devig_rejects_non_decimal_prices():
    for invalid in (None, True, 0, 0.99, 1, float("inf"), float("nan"), "bad"):
        assert nd.devig_power([2.1, invalid, 3.1]) is None


def test_conflicting_open_extra_market_cannot_silently_replace_existing_quote():
    payload = _payload()
    markets = payload["sg"]["EA"][0]["MA"]
    first = {"MTID": 38, "MS": 1, "OCA": [{"N": 1, "O": 1.9}, {"N": 2, "O": 1.9}]}
    conflicting = {"MTID": 38, "MS": 1, "OCA": [{"N": 1, "O": 1.8}, {"N": 2, "O": 2.0}]}
    unchanged = {"MTID": 11, "MS": 1, "OCA": [{"N": 1, "O": 1.9}, {"N": 2, "O": 1.9}]}
    markets.extend([first, conflicting, first, unchanged])
    [row] = nd.parse_prebulten(payload)
    assert "KG Var" not in row["ek_odds"] and "KG Yok" not in row["ek_odds"]
    assert row["ek_odds"]["1.5 Alt"] == 1.9


def test_equivalent_extra_market_quotes_collapse_but_suspended_copy_is_ignored():
    pair = {"MTID": 38, "MS": 1, "OCA": [{"N": 1, "O": 1.9}, {"N": 2, "O": 1.9}]}
    stale = {"MTID": 38, "MS": 0, "OCA": [{"N": 1, "O": 1.5}, {"N": 2, "O": 2.5}]}
    assert nd.extended_markets([stale, pair, pair]) == {"KG Var": 1.9, "KG Yok": 1.9}


# 21 Aralık 2026, Bac Ninh - Dong A Thanh Hoa: references.json'daki gerçek iki satır (git c6c9d111) ve Nesine oranı.
_BAC_NOW = dt.datetime(2026, 12, 21, 9, 46, tzinfo=dt.timezone.utc)
_BAC_ESKI = {"home": "Bac Ninh FC", "away": "Thanh Hóa FC", "source": "Smarkets (borsa)",
             "kickoff_utc": "2026-12-21T11:00:00Z", "fetched_utc": "2026-12-21T08:40:00+00:00",
             "x12": [2.4292, 3.377, 3.4222]}
_BAC_TAZE = {"home": "Bac Ninh FC", "away": "Dong A Thanh Hoa", "source": "Matchbook (borsa)",
             "kickoff_utc": "2026-12-21T11:00:00.000Z", "fetched_utc": "2026-12-21T09:40:04+00:00",
             "x12": [1.8739, 3.6298, 5.2398]}


def _bac(away="Thanh Hóa FC", **odds):
    return [{"home": "Bac Ninh", "away": away, "kickoff_utc": "2026-12-21T11:00:00+00:00",
             "odds": odds or {"MS 2": 3.84}}]


def test_older_exchange_price_cannot_create_value_the_fresh_one_denies():
    assert nd.value_bets(_bac(), [_BAC_ESKI], now=_BAC_NOW)  # tek fiyat eskisi olsaydı +%12 değer yazılırdı
    for away in ("Thanh Hóa FC", "Dong A Thanh Hoa"):  # ad yazımı sonucu değiştirmez
        for refs in ([_BAC_ESKI, _BAC_TAZE], [_BAC_TAZE, _BAC_ESKI]):
            assert nd.value_bets(_bac(away), refs, now=_BAC_NOW) == []
            assert nd.match_reference(_bac(away)[0], refs) is _BAC_TAZE


def test_value_confirmed_by_every_price_is_kept_with_the_lowest_probability():
    [row] = nd.value_bets(_bac(**{"MS 2": 5.9}), [_BAC_ESKI, _BAC_TAZE], now=_BAC_NOW)
    assert row["sharp_source"] == "Matchbook (borsa)" and row["sharp_fetched_utc"] == _BAC_TAZE["fetched_utc"]
    assert row["fair_prob"] == round(nd.sharp_fair(_BAC_TAZE)["MS 2"], 4)


def test_soft_bookmaker_row_does_not_veto_exchange_value():
    ucuz = {**_BAC_TAZE, "source": "football-data", "x12": [1.5, 4.2, 7.5]}
    [row] = nd.value_bets(_bac(**{"MS 2": 5.9}), [_BAC_TAZE, ucuz], now=_BAC_NOW)
    assert row["sharp_source"] == "Matchbook (borsa)"


def test_leftover_price_does_not_block_value_the_fresh_exchanges_agree_on():
    # 20 Aralık 2026, Wiliete - Nouadhibou, 15:09 UTC: piyasa döndü, Smarkets fiyatı önceki turdan kaldı.
    now = dt.datetime(2026, 12, 20, 15, 10, tzinfo=dt.timezone.utc)

    def ref(source, minute, p2):
        rest = (1 - p2) / 2
        return {"home": "Wiliete", "away": "Nouadhibou", "source": source, "kickoff_utc": "2026-12-20T16:00:00Z",
                "fetched_utc": f"2026-12-20T{minute}:00+00:00", "x12": [1 / rest, 1 / rest, 1 / p2]}

    m = [{"home": "Wiliete", "away": "Nouadhibou", "kickoff_utc": "2026-12-20T16:00:00Z", "odds": {"MS 2": 3.8}}]
    fresh = [ref("Polymarket (borsa)", "15:09", 0.300), ref("Matchbook (borsa)", "15:08", 0.296)]
    [row] = nd.value_bets(m, [ref("Smarkets (borsa)", "14:38", 0.183), *fresh], now=now)
    assert row["sharp_source"] == "Matchbook (borsa)" and row["fair_prob"] == 0.296
    assert nd.value_bets(m, [ref("Smarkets (borsa)", "15:07", 0.183), *fresh], now=now) == []
