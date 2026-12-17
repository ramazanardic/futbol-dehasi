"""İY, İY/MS ve ilk yarı pazarlarının kapanış fiyatı kaydı ve CLV ölçümü."""

from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import ileri_kayit as S  # noqa: E402

from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402
from quantfoot.evaluation import yari_kapanis as YK  # noqa: E402

KO = "2026-12-17T20:00:00+00:00"
# 17 Aralık Smarkets kaydının biçimi (Fleetwood – Everton): 9 İY/MS sözleşmesi, biri %1'in altında.
HTFT = {"HOME_HOME|Fleetwood Town / Fleetwood Town": 0.0348, "HOME_AWAY|Fleetwood Town / Everton": 0.034,
        "HOME_DRAW|Fleetwood Town / Draw": 0.0297, "AWAY_HOME|Everton / Fleetwood Town": 0.0091,
        "AWAY_AWAY|Everton / Everton": 0.5129, "AWAY_DRAW|Everton / Draw": 0.034,
        "DRAW_HOME|Draw / Fleetwood Town": 0.0331, "DRAW_AWAY|Draw / Everton": 0.2151,
        "DRAW_DRAW|Draw / Draw": 0.0973}
HT = {"HOME|Fleetwood Town": 0.0934, "DRAW|Draw": 0.3483, "AWAY|Everton": 0.5583}
MARKETS = {"Half-time/full-time": HTFT, "Half-time result": HT,
           "First half over/under 1.5": {"UNDER|Under 1.5 goals": 0.6137, "OVER|Over 1.5 goals": 0.3863},
           "First half over/under 0.5": {"UNDER|Under 0.5 goals": 0.33, "OVER|Over 0.5 goals": 0.67},
           "First half over/under 2.5": {"UNDER|Under 2.5 goals": 0.88, "OVER|Over 2.5 goals": 0.12},
           "Both teams to score in first half": {"YES|Yes": 0.2, "NO|No": 0.8}}


def _close(probs, odds):
    return [1 / o for o in odds] == pytest.approx(probs, abs=1e-4)


# ------------------------------------------------------------------------------------------------ ayrıştırma
def test_half_market_odds_reads_exchange_markets_in_selection_order():
    got = IK.half_market_odds(MARKETS)
    assert set(got) == {"iy", "iyms", "iy05", "iy15", "iy25", "iykg"}
    assert _close([0.0934, 0.3483, 0.5583], got["iy"])
    # HTFT sırası: 1/1, 1/0, 1/2, 0/1, 0/0, 0/2, 2/1, 2/0, 2/2 (1 ev, 0 beraberlik, 2 deplasman).
    order = ["HOME_HOME", "HOME_DRAW", "HOME_AWAY", "DRAW_HOME", "DRAW_DRAW", "DRAW_AWAY",
             "AWAY_HOME", "AWAY_DRAW", "AWAY_AWAY"]
    by_prefix = {k.split("|")[0]: v for k, v in HTFT.items()}
    total = sum(by_prefix.values())
    assert _close([by_prefix[k] / total for k in order], got["iyms"])
    assert _close([0.3863, 0.6137], got["iy15"])  # Üst önce, Alt sonra
    assert _close([0.2, 0.8], got["iykg"])
    assert all(len(got[f]) == n for f, n in (("iy", 3), ("iyms", 9), ("iy05", 2), ("iy25", 2)))


def test_half_market_odds_matches_names_case_insensitively_and_normalises():
    # Polymarket büyük harf kullanır; toplam 1'den biraz farklı olsa da marjsız orana çevrilir.
    got = IK.half_market_odds({"First Half Over/Under 1.5": {"OVER|Over": 0.41, "UNDER|Under": 0.61}})
    assert _close([0.41 / 1.02, 0.61 / 1.02], got["iy15"])


@pytest.mark.parametrize("contracts", [
    {"HOME|a": 0.4, "DRAW|d": 0.3},                         # eksik sözleşme
    {"HOME|a": 0.4, "HOME|b": 0.3, "AWAY|c": 0.3},          # aynı sonuç iki kez
    {"HOME|a": 0.5, "DRAW|d": 0.3, "AWAY|c": 0.3},          # toplam 1.10: bozuk ya da eski fiyat
    {"HOME|a": 0.0, "DRAW|d": 0.5, "AWAY|c": 0.5},          # sıfır olasılık
    {"HOME|a": "?", "DRAW|d": 0.5, "AWAY|c": 0.5},          # sayı değil
    {"HOME|a": 0.4, "DRAW|d": 0.3, "AWAY|c": 0.3, "OTHER|x": 0.01},  # beklenmeyen sözleşme
])
def test_half_market_odds_rejects_incomplete_or_broken_books(contracts):
    assert "iy" not in IK.half_market_odds({"Half-time result": contracts})


def test_half_market_odds_skips_markets_whose_name_appears_twice():
    two = {"Half-time result": HT, "HALF-TIME RESULT": {"HOME|a": 0.3, "DRAW|d": 0.3, "AWAY|c": 0.4}}
    assert "iy" not in IK.half_market_odds(two)
    assert IK.half_market_odds(None) == {} and IK.half_market_odds({"Half-time result": None}) == {}


# ------------------------------------------------------------------------------------------------ kapanış
def _price_row(stamp, recorded, odds, field="iy", source="Smarkets (borsa)", ko=KO, mid="m"):
    return {"id": mid, "kickoff_utc": ko, "kayit_utc": recorded, field: odds, field + "_fetched_utc": stamp,
            field + "_source": source, field + "_kickoff_utc": ko}


def test_closing_prices_keeps_last_half_quote_and_drops_ambiguous_or_foreign_fixture():
    kickoffs = {"m": KO}
    early = _price_row("2026-12-17T18:00:00+00:00", "2026-12-17T18:05:00+00:00", [10.0, 3.0, 1.8])
    late = _price_row("2026-12-17T19:40:00+00:00", "2026-12-17T19:45:00+00:00", [11.0, 2.9, 1.78])
    after_ko = _price_row("2026-12-17T20:01:00+00:00", "2026-12-17T20:02:00+00:00", [5.0, 3.0, 2.5])
    got = IK.closing_prices([early, late, after_ko], kickoffs)["m"]
    assert got["iy"] == [11.0, 2.9, 1.78] and got["iy_fetched_utc"] == late["iy_fetched_utc"]
    assert got["iy_kayit_utc"] == late["kayit_utc"] and got["iy_source"] == "Smarkets (borsa)"
    # Aynı saatte iki farklı fiyat: hangisi doğru bilinmez, pazar ölçülmez.
    twin = {**late, "iy": [12.0, 2.8, 1.77], "iy_source": "Matchbook"}
    assert "iy" not in IK.closing_prices([early, late, twin], kickoffs).get("m", {})
    # Fiyatın kendi maç saati farklıysa başka maçtır.
    moved = {**late, "iy_kickoff_utc": "2026-12-17T21:00:00+00:00"}
    assert IK.closing_prices([early, moved], kickoffs)["m"]["iy"] == [10.0, 3.0, 1.8]


def test_fair_from_prices_reads_every_half_market():
    vec = IK.half_market_odds(MARKETS)
    fair = IK.fair_from_prices(vec)
    assert fair["İY 1"] == pytest.approx(0.0934, abs=1e-3)
    assert fair["İY/MS 2/2"] == pytest.approx(0.5129, abs=1e-3)
    assert fair["İY/MS 2/1"] == pytest.approx(0.0091, abs=1e-3)
    assert fair["İY 1.5 Üst"] + fair["İY 1.5 Alt"] == pytest.approx(1.0)
    assert {"İY 0.5 Üst", "İY 2.5 Alt", "İY KG Var", "İY KG Yok"} <= set(fair)
    assert IK.fair_from_prices({"iy": [1.5, 1.5]}) == {}  # yanlış uzunluk


def test_half_pick_gets_clv_only_from_a_close_seen_after_the_pick():
    t = [{"id": "m", "kayit_utc": "2026-12-17T10:00:00+00:00", "kickoff_utc": KO}]
    pick = {"id": "m", "tur": "yari_deger", "secim": "İY 2", "oran": 2.10,
            "kayit_utc": "2026-12-17T18:30:00+00:00"}
    before = _price_row("2026-12-17T18:00:00+00:00", "2026-12-17T18:05:00+00:00", [10.0, 3.0, 1.8])
    assert IK.settle_picks([pick], t, [], [before])[0]["clv"] is None
    after = _price_row("2026-12-17T19:40:00+00:00", "2026-12-17T19:45:00+00:00", [10.0, 2.5, 2.0])
    settled = IK.settle_picks([pick], t, [], [before, after])[0]
    assert settled["kapanis_adil"] == pytest.approx(0.5)
    assert settled["clv"] == pytest.approx(2.10 * 0.5 - 1)
    # İY/MS seçimi kendi alanının saatine bakar.
    htft = {**pick, "secim": "İY/MS 2/2", "oran": 2.4}
    iyms = _price_row("2026-12-17T19:40:00+00:00", "2026-12-17T19:45:00+00:00",
                      IK.half_market_odds(MARKETS)["iyms"], field="iyms")
    assert IK.settle_picks([htft], t, [], [iyms])[0]["clv"] == pytest.approx(2.4 * 0.5129 / 1.0 - 1, abs=2e-3)


# ------------------------------------------------------------------------------------------------ kayıt
def _ref(source="Smarkets (borsa)", fetched="2026-12-17T19:30:00+00:00", markets=MARKETS):
    return {"source": source, "home": "Fleetwood Town", "away": "Everton", "kickoff_utc": KO,
            "fetched_utc": fetched, "x12": [6.5, 4.2, 1.55], "ou": [2.5, [1.9, 2.0]], "markets": markets}


NOW = dt.datetime(2026, 12, 17, 19, 45, tzinfo=dt.timezone.utc)


def test_latest_prices_records_half_markets_only_when_asked():
    plain = S._latest_prices([_ref()], NOW, KO)
    assert plain["x12"] == [6.5, 4.2, 1.55]
    assert not any(k.startswith("iy") for k in plain)
    full = S._latest_prices([_ref()], NOW, KO, half=True)
    assert full["x12"] == plain["x12"]
    assert full["iyms"] == IK.half_market_odds(MARKETS)["iyms"]
    assert full["iy_fetched_utc"] == "2026-12-17T19:30:00+00:00"
    assert full["iy_source"] == "Smarkets (borsa)" and full["iy_kickoff_utc"] == KO
    assert {"iy", "iy05", "iy15", "iy25", "iykg"} <= set(full)


def test_latest_prices_skips_stale_or_untrusted_half_quotes():
    stale = S._latest_prices([_ref(fetched="2026-12-17T17:00:00+00:00")], NOW, KO, half=True)
    assert "iy" not in stale
    unknown = S._latest_prices([_ref(source="Bilinmeyen site")], NOW, KO, half=True)
    assert "iy" not in unknown
    # Yarı pazarı olmayan kayıt eski biçimi aynen yazar.
    bare = S._latest_prices([_ref(markets=None)], NOW, KO, half=True)
    assert set(bare) == set(S.BASE_PRICE_KEYS)


# ------------------------------------------------------------------------------------------------ Nesine CLV
def _nesine(stamp, odds, ev=None, **extra):
    row = {"id": "m", "kickoff_utc": KO, "kayit_utc": stamp, "oranlar": odds, "ev": ev or {}}
    row.update(extra)
    return row


def _ledgers():
    t = [{"id": "m", "kayit_utc": "2026-12-17T10:00:00+00:00", "kickoff_utc": KO}]
    close = _price_row("2026-12-17T19:40:00+00:00", "2026-12-17T19:45:00+00:00", [10.0, 2.5, 2.0])
    return t, [close]


def test_nesine_half_clv_uses_last_quote_before_the_close():
    t, f = _ledgers()
    rows = [
        _nesine("2026-12-17T12:00:00+00:00", {"İY 2": 1.80, "İY X": 2.30}, {"İY 2": -0.1}),
        _nesine("2026-12-17T19:00:00+00:00", {"İY 2": 2.20, "İY X": 2.30}, {"İY 2": 0.08, "İY X": 0.01}),
        _nesine("2026-12-17T19:50:00+00:00", {"İY 2": 3.00}, {"İY 2": 0.5}),   # kapanıştan sonra
        _nesine("2026-12-17T19:20:00+00:00", {"İY 2": 9.0}, fiyat_eski=True),  # eski bülten fiyatı
        _nesine("2026-12-17T19:30:00+00:00", {"İY 2": 9.0}, pazar_durum={"İY": "kapalı"}),
    ]
    q = {r["secim"]: r for r in YK.quotes(rows, t, f)}
    assert set(q) == {"İY 2", "İY X"}
    assert q["İY 2"]["oran"] == 2.20 and q["İY 2"]["clv"] == pytest.approx(2.20 * 0.5 - 1)
    assert q["İY 2"]["bant"] == "yuksek" and q["İY X"]["bant"] == "pozitif"
    assert q["İY X"]["clv"] == pytest.approx(2.30 * 0.4 - 1)


def test_nesine_half_clv_needs_matching_fixture_and_prematch_proof():
    t, f = _ledgers()
    moved = _nesine("2026-12-17T19:00:00+00:00", {"İY 2": 2.2}, kickoff_utc="2026-12-17T21:00:00+00:00")
    late = _nesine("2026-12-17T20:05:00+00:00", {"İY 2": 2.2})
    unproved = _nesine("2026-12-17T19:00:00+00:00", {"İY 2": 2.2}, bulten_gozlem_utc="2026-12-17T19:10:00+00:00")
    other = {**_nesine("2026-12-17T19:00:00+00:00", {"İY 2": 2.2}), "id": "x"}
    assert YK.quotes([moved, late, unproved, other], t, f) == []


def test_summary_averages_by_match_and_report_renders():
    rows = [{"id": "a", "pazar": "İY", "bant": "negatif", "clv": -0.10},
            {"id": "a", "pazar": "İY", "bant": "negatif", "clv": -0.30},
            {"id": "b", "pazar": "İY", "bant": "negatif", "clv": 0.00},
            {"id": "b", "pazar": "İY/MS", "bant": "yuksek", "clv": 0.20}]
    s = {(r["pazar"], r["bant"]): r for r in YK.summarize(rows)}
    neg = s[("İY", "negatif")]
    assert neg["secim"] == 3 and neg["mac"] == 2
    assert neg["clv"] == pytest.approx((-0.2 + 0.0) / 2)  # önce maç ortalaması
    assert neg["clv_ci"] == pytest.approx(1.96 * (0.02 ** 0.5) / 2 ** 0.5)
    assert neg["pozitif"] == 0 and s[("İY/MS", "yuksek")]["clv_ci"] is None
    t, f = _ledgers()
    text = YK.render([_nesine("2026-12-17T19:00:00+00:00", {"İY 2": 2.2}, {"İY 2": 0.08})], t, f)
    assert "| İY | EV ≥ %5 (seçim eşiği) | 1 | 1 | +%10.00 |" in text
    assert "Henüz ölçülebilir kayıt yok" in YK.render([], t, f)


def test_write_reports_adds_half_closing_report(tmp_path):
    ledger = IK.Ledger(tmp_path / "data")
    t, f = _ledgers()
    ledger.append("tahminler", t)
    ledger.append("fiyatlar", f)
    ledger.append("nesine", [_nesine("2026-12-17T19:00:00+00:00", {"İY 2": 2.2}, {"İY 2": 0.08})])
    out = tmp_path / "reports"
    assert out / "YARI_KAPANIS.md" in IK.write_reports(ledger, out)
    assert "+%10.00" in (out / "YARI_KAPANIS.md").read_text(encoding="utf-8")
    assert "YARI_KAPANIS.md" in (out / "GENEL.md").read_text(encoding="utf-8")
