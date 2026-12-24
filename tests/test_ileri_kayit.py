"""İleriye dönük tahmin defteri: yalnız ekleme, tekrar kayıt yok, kapanış fiyatı, sonuç eşleme, CLV ve özet."""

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

T0 = dt.datetime(2026, 12, 12, 8, 0, tzinfo=dt.timezone.utc)
KO = "2026-12-12T17:00:00+00:00"


def _ref(home="Galatasaray", away="Fenerbahce", ko=KO, source="Pinnacle (TheOddsAPI)", x12=(2.10, 3.60, 3.70),
         ou=(1.85, 2.02), fetched="2026-12-12T07:30:00+00:00"):
    row = {"source": source, "home": home, "away": away, "kickoff_utc": ko, "fetched_utc": fetched,
           "x12": list(x12), "ou": [2.5, list(ou)] if ou else None}
    if "TheOddsAPI" in source:
        member = {"source": source, "at": fetched}
        row.update(quote_members=[member], ou_quote_members=[member] if ou else [])
    return row


def _refs(*refs):
    return {"generated_utc": "2026-12-12T07:30:00+00:00", "references": list(refs)}


def _bulten(ms=(2.30, 3.40, 2.90), ou=(1.80, 1.95)):
    from quantfoot.markets import nesine_deger as nd

    payload = {"sg": {"EA": [{"TYPE": 1, "C": 101, "HN": "Galatasaray", "AN": "Fenerbahçe", "LN": "Süper Lig",
                              "ESD": "2026-12-12T20:00:00",
                              "MA": [{"MTID": 1, "MS": 1, "OCA": [{"N": i + 1, "O": o} for i, o in enumerate(ms)]},
                                     {"MTID": 12, "MS": 1, "OCA": [{"N": 1, "O": ou[0]}, {"N": 2, "O": ou[1]}]}]}]}}
    return nd.parse_prebulten(payload)


def _lines(root: Path) -> dict[str, list[str]]:
    return {p.name: p.read_text(encoding="utf-8").splitlines() for p in sorted(root.glob("*/*.jsonl"))}


# ------------------------------------------------------------------------------------------------ kaydet
def test_records_once_within_horizon_and_merges_sources(tmp_path):
    led = IK.Ledger(tmp_path)
    far = _ref(home="Ajax", away="PSV", ko="2026-12-13T19:00:00+00:00")
    refs = _refs(_ref(), _ref(source="Matchbook (borsa)", away="Fenerbahçe SK"), far)
    out = S.kaydet(led, refs, T0, None)
    assert out == {"global_secim": 0, "yeni_tahmin": 1, "fiyat": 1, "secim": 0, "nesine_oran": 0, "nesine_yari": 0, "kor_pazar": 0}
    [t] = led.read("tahminler")
    assert t["kaynak"] == "Pinnacle (TheOddsAPI)" and len(t["kaynaklar"]) == 2
    assert abs(sum(t["kapanis"][k] for k in ("MS 1", "MS X", "MS 2")) - 1) < 1e-3
    assert {"2.5 Üst", "KG Var", "İY/MS 1/1"} <= set(t["kapanis"]) | set(t["yari"])
    # Bir saat sonra aynı fiyat: yeni satır yok.
    out = S.kaydet(led, refs, T0 + dt.timedelta(hours=1), None)
    assert out == {"global_secim": 0, "yeni_tahmin": 0, "fiyat": 0, "secim": 0, "nesine_oran": 0, "nesine_yari": 0, "kor_pazar": 0}
    # Ertesi gün 08:00'de, başlamasına 11 saat kalan maç kaydedilir.
    assert S.kaydet(led, refs, T0 + dt.timedelta(hours=24), None)["yeni_tahmin"] == 0
    refreshed = _refs({**far, "fetched_utc": (T0 + dt.timedelta(hours=24)).isoformat()})
    out = S.kaydet(led, refreshed, T0 + dt.timedelta(hours=24), None)
    assert out["yeni_tahmin"] == 1 and len(led.read("tahminler")) == 2


def test_ledger_is_append_only_and_price_changes_add_rows(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, None)
    before = _lines(tmp_path)
    moved = _ref(x12=(1.95, 3.70, 4.10), fetched="2026-12-12T15:30:00+00:00")
    out = S.kaydet(led, _refs(moved), T0 + dt.timedelta(hours=8, minutes=31), None)
    after = _lines(tmp_path)
    assert out["yeni_tahmin"] == 0 and out["fiyat"] == 1
    for name, rows in before.items():
        assert after[name][: len(rows)] == rows  # eski satırlar aynen duruyor
    [t] = led.read("tahminler")
    assert t["x12"] == [2.10, 3.60, 3.70]  # tahmin ilk kayıttaki fiyatla kalır
    # Başlamış maça fiyat yazılmaz.
    assert S.kaydet(led, _refs(_ref(fetched="2026-12-12T17:30:00+00:00")), T0 + dt.timedelta(hours=10), None)[
        "fiyat"] == 0


def test_without_ou25_only_result_markets_are_kept(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref(ou=None)), T0, None)
    [t] = led.read("tahminler")
    assert set(t["kapanis"]) == {"MS 1", "MS X", "MS 2"}
    assert "İY 1.5 Üst" not in t["yari"] and "İY 1" in t["yari"] and t["not"]


def test_nesine_picks_are_recorded_once_with_taken_odds(tmp_path):
    led = IK.Ledger(tmp_path)
    out = S.kaydet(led, _refs(_ref()), T0, _bulten())
    picks = led.read("secimler")
    assert out["secim"] == len(picks) > 0
    turs = {p["tur"] for p in picks}
    assert {"deger", "en_guvenli"} <= turs
    deger = [p for p in picks if p["tur"] == "deger"]
    assert all(p["secim"] in ("MS 1", "MS X", "MS 2", "2.5 Üst", "2.5 Alt") for p in picks)
    assert any(p["secim"] == "MS 1" and p["oran"] == 2.30 for p in deger)
    assert all(p["oran"] >= 1.30 for p in picks)
    # Oran değişse de aynı seçim ikinci kez yazılmaz.
    assert S.kaydet(led, _refs(_ref()), T0 + dt.timedelta(hours=1), _bulten(ms=(2.40, 3.40, 2.90)))["secim"] == 0


def test_nesine_row_follows_fresh_sharp_price_with_same_odds(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, _bulten())
    later = T0 + dt.timedelta(hours=1)
    # Nesine oranı ve keskin fiyat aynı: yeni satır yok.
    assert S.kaydet(led, _refs(_ref(fetched="2026-12-12T08:45:00+00:00")), later, _bulten())["nesine_oran"] == 0
    # Nesine oranı aynı, keskin fiyat değişti: motor olasılığı yeni fiyatla yeniden yazılır.
    moved = _ref(x12=(1.95, 3.70, 4.10), fetched="2026-12-12T08:50:00+00:00")
    assert S.kaydet(led, _refs(moved), later, _bulten())["nesine_oran"] == 1
    old, new = led.read("nesine")
    assert old["oranlar"] == new["oranlar"] and new["motor_p"]["MS 1"] > old["motor_p"]["MS 1"]


def test_bulten_errors_are_noted_not_fatal(tmp_path, monkeypatch):
    from quantfoot.markets import nesine_deger as nd

    def boom(*a, **k):
        raise RuntimeError("Nesine bülteni HTTP 403 döndü")

    monkeypatch.setattr(nd, "fetch_prebulten", boom)
    args = S.build_parser().parse_args([])
    bulten, status = S.load_bulten(args)
    assert bulten is None and status.startswith("hata") and "403" in status


# ------------------------------------------------------------------------------------------------ sonuç
def _events(day):
    return [{"id": "777", "kickoff": "2026-12-12T17:00Z", "home_names": ["Galatasaray"],
             "away_names": ["Fenerbahce", "Fenerbahçe"]},
            {"id": "778", "kickoff": "2026-12-12T17:05Z", "home_names": ["Ajax"], "away_names": ["PSV"]}]


def _espn(ft=(2, 1), ht=(1, 0), **kw):
    return {"completed": True, "status": "FT", "ft90": list(ft), "ht": list(ht) if ht else None,
            "ht_evidence": "timeline", **kw}


def test_results_matched_by_name_and_time_once(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, None)
    early = S.sonuc(led, T0 + dt.timedelta(hours=10, minutes=20), day_events=_events, fetch_event=lambda e: _espn())
    assert early["aranan"] == 0  # 90 dakikalık en erken sonuç sorgusu dolmadı
    later = T0 + dt.timedelta(hours=12)
    got = S.sonuc(led, later, day_events=_events, fetch_event=lambda e: _espn())
    assert got["sonuc"] == 1
    [r] = led.read("sonuclar")
    assert r["ft"] == [2, 1] and r["ht"] == [1, 0] and r["espn_event"] == "777"
    assert r["ht_evidence"] == "timeline"
    assert S.sonuc(led, later, day_events=_events, fetch_event=lambda e: _espn())["aranan"] == 0



def test_finished_match_is_verified_without_waiting_two_and_a_half_hours(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, None)
    at = IK.utc(KO) + dt.timedelta(minutes=105)
    seen = []
    def fetch(event):
        seen.append(event)
        return _espn(shots=[17, 9], shots_on_target=[3, 3], total_passes=[535, 344])

    run = S.sonuc(led, at, day_events=_events, fetch_event=fetch)
    assert seen == ["777"] and run["sonuc"] == 1
    [row] = led.read("sonuclar")
    assert row["takim_istatistikleri"] == {
        "90dk": {"shots": [17, 9], "shots_on_target": [3, 3], "total_passes": [535, 344]},
        "kaynak": "ESPN",
    }


def test_result_run_distinguishes_match_gap_and_unverified_score(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref(), _ref(home="Missing Home", away="Missing Away")), T0, None)
    run = S.sonuc(led, T0 + dt.timedelta(hours=12), day_events=_events,
                  fetch_event=lambda e: {"completed": False, "status": "LIVE"})
    assert run["aranan"] == 2 and run["sonuc"] == 0
    assert run["sonuc_eslesmedi"] == 1 and run["sonuc_teyitsiz"] == 1
    assert led.read("sonuclar") == []

@pytest.mark.parametrize("rec", [
    {"completed": False, "status": "Postponed"},
    _espn(result_conflict=True),
    {"completed": True, "status": "FT", "ft90": [-1, 0], "ht": None},
])
def test_unconfirmed_results_are_not_written(tmp_path, rec):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, None)
    got = S.sonuc(led, T0 + dt.timedelta(hours=12), day_events=_events, fetch_event=lambda e: rec)
    assert got["sonuc"] == 0 and led.read("sonuclar") == []


def test_impossible_half_is_dropped_full_time_kept(tmp_path):
    assert S._final_scores(_espn(ft=(1, 0), ht=(2, 0)))[:2] == ([1, 0], None)


def test_espn_day_failure_is_reported(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, None)
    got = S.sonuc(led, T0 + dt.timedelta(hours=12), day_events=lambda d: None, fetch_event=lambda e: _espn())
    assert got["sonuc"] == 0 and len(got["espn_hata"]) == 3


# ------------------------------------------------------------------------------------------------ ölçüm
@pytest.mark.parametrize("market,ft,ht,expected", [
    ("MS 1", (2, 1), None, True), ("MS X", (1, 1), None, True), ("MS 2", (2, 1), None, False),
    ("2.5 Üst", (2, 1), None, True), ("2,5 Alt", (2, 1), None, False), ("KG Var", (2, 0), None, False),
    ("Ev 1.5 Üst", (2, 0), None, True), ("Dep 1.5 Üst", (2, 1), None, False),
    ("İY 1", (2, 1), (1, 0), True), ("İY/MS 0/1", (2, 1), (1, 1), True), ("İY/MS 1/1", (2, 1), (1, 1), False),
    ("İY 1.5 Üst", (3, 1), (1, 0), False), ("2Y 1.5 Üst", (3, 1), (1, 0), True),
    ("İki Yarıda KG Var", (2, 2), (1, 1), True), ("İki Yarıda KG Var", (2, 2), (2, 1), False),
    ("İki Yarıda 1.5 Üst", (4, 1), (1, 1), True), ("İki Yarıda 1.5 Üst", (4, 1), (1, 0), False),
    ("İki Yarıda 1.5 Üst Değil", (4, 1), (1, 0), True), ("4-5 Gol", (4, 1), None, True), ("0-1 Gol", (1, 0), None, True),
    ("İY KG Var", (2, 2), (1, 1), True), ("2Y KG Var", (2, 2), (1, 1), True), ("İY 0.5 Üst", (1, 0), (0, 0), False),
    ("İY 1", (2, 1), None, None),
])
def test_outcome(market, ft, ht, expected):
    assert IK.outcome(market, ft, ht) is expected


def test_closing_price_is_last_before_kickoff():
    rows = [{"id": "a", "kayit_utc": "2026-12-12T08:00:00+00:00", "fetched_utc": "2026-12-12T07:00:00+00:00",
             "x12": [2.0, 3.5, 4.0]},
            {"id": "a", "kayit_utc": "2026-12-12T16:00:00+00:00", "fetched_utc": "2026-12-12T15:50:00+00:00",
             "x12": [1.9, 3.6, 4.4]},
            {"id": "a", "kayit_utc": "2026-12-12T18:00:00+00:00", "fetched_utc": "2026-12-12T17:30:00+00:00",
             "x12": [1.2, 6.0, 15.0]}]
    assert IK.closing_prices(rows, {"a": KO})["a"]["x12"] == [1.9, 3.6, 4.4]


def test_clv_and_flat_stake_profit(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, _bulten())
    S.kaydet(led, _refs(_ref(x12=(1.90, 3.70, 4.30), fetched="2026-12-12T16:30:00+00:00")),
             T0 + dt.timedelta(hours=8, minutes=31), None)
    S.sonuc(led, T0 + dt.timedelta(hours=12), day_events=_events, fetch_event=lambda e: _espn())
    settled = IK.settle_picks(*(led.read(k) for k in ("secimler", "tahminler", "sonuclar", "fiyatlar")))
    ms1 = next(p for p in settled if p["tur"] == "deger" and p["secim"] == "MS 1")
    fair = IK.fair_from_prices({"x12": [1.90, 3.70, 4.30]})["MS 1"]
    assert ms1["clv"] == pytest.approx(2.30 * fair - 1)
    assert ms1["tuttu"] is True and ms1["kar"] == pytest.approx(1.30)
    summary = {r["tur"]: r for r in IK.pick_summary(settled)}
    assert summary["deger"]["sonuclanan"] >= 1


def test_scores_and_report(tmp_path):
    led = IK.Ledger(tmp_path / "d")
    S.kaydet(led, _refs(_ref()), T0, _bulten())
    S.sonuc(led, T0 + dt.timedelta(hours=12), day_events=_events, fetch_event=lambda e: _espn())
    rows = IK.join(*(led.read(k) for k in ("tahminler", "sonuclar", "fiyatlar")))
    scores = {s["pazar"]: s for s in IK.market_scores(rows)}
    assert scores["MS (1X2)"]["motor"]["n"] == 1 and scores["MS (1X2)"]["motor"]["isabet"] == 1.0
    assert scores["MS (1X2)"]["kapanis_piyasa"]["n"] == 1
    assert "İY/MS" in scores
    written = IK.write_reports(led, tmp_path / "r")
    text = (tmp_path / "r" / "GENEL.md").read_text(encoding="utf-8")
    assert "Örneklem küçük (1 maç)" in text and "MS (1X2)" in text and "CLV" in text
    assert (tmp_path / "r" / "haftalik" / "2026-H50.md").exists()
    assert IK.write_reports(led, tmp_path / "r") == [] and written  # içerik aynıysa dosyalar yeniden yazılmaz


def test_broken_line_is_skipped_not_rewritten(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, None)
    p = next(tmp_path.glob("*/tahminler.jsonl"))
    with p.open("a", encoding="utf-8") as fh:
        fh.write('{"id": "yarim')
    raw = p.read_text(encoding="utf-8")
    assert len(led.read("tahminler")) == 1 and p.read_text(encoding="utf-8") == raw


def test_main_runs_all_steps_offline(tmp_path):
    refs = tmp_path / "references.json"
    refs.write_text(json.dumps(_refs(_ref())), encoding="utf-8")
    rc = S.main(["--referans", str(refs), "--nesine-yok", "--kok", str(tmp_path / "d"), "--rapor",
                 str(tmp_path / "r"), "--adim", "kaydet", "ozet", "--simdi", T0.isoformat()])
    assert rc == 0
    [run] = IK.Ledger(tmp_path / "d").read("calisma")
    assert run["yeni_tahmin"] == 1 and run["nesine"].startswith("atlandı")
    assert (tmp_path / "r" / "GENEL.md").exists()
    assert (tmp_path / "r" / "HAFTALIK.md").exists()  # biten haftanın karnesi saatlik çalışmada tazelenir


def test_closing_rows_follow_the_freshest_source(tmp_path):
    led = IK.Ledger(tmp_path)
    pin = _ref(fetched="2026-12-12T07:00:00+00:00")
    S.kaydet(led, _refs(pin), T0, None)
    fresh = _ref(source="Smarkets (borsa)", x12=(1.95, 3.70, 4.20), ou=None, fetched="2026-12-12T15:23:00+00:00")
    S.kaydet(led, _refs(pin, fresh), T0 + dt.timedelta(hours=8, minutes=31), None)
    last = led.read("fiyatlar")[-1]
    assert last["kaynak"] == "Smarkets (borsa)" and last["x12"] == [1.95, 3.70, 4.20]
    assert last["ou25"] is None and last["ou25_fetched_utc"] is None
    [t] = led.read("tahminler")
    assert t["kaynak"] == "Pinnacle (TheOddsAPI)"  # tahmin günlük akıştaki gibi Pinnacle önce


def test_report_without_results_has_no_empty_market_table(tmp_path):
    led = IK.Ledger(tmp_path / "d")
    S.kaydet(led, _refs(_ref()), T0, _bulten())
    IK.write_reports(led, tmp_path / "r")
    text = (tmp_path / "r" / "GENEL.md").read_text(encoding="utf-8")
    assert "Henüz sonuçlanmış maç yok" in text and "| Pazar |" not in text and "| Tür |" in text


def test_hourly_ledger_is_started_by_the_odds_refresh_loop():
    """GitHub cron'u güvenilmez: ileri-kayit'i saatte bir oran-tazele döngüsü başlatır, :47 cron'u yedek kalır."""
    wf = (ROOT / ".github" / "workflows" / "oran-tazele.yml").read_text(encoding="utf-8")
    loop = wf.split("name: Fiyatları yenile (döngü)")[1].split("name: Zinciri sürdür")[0]
    assert "gh workflow run ileri-kayit.yml --ref main" in loop
    assert "GH_TOKEN: ${{ github.token }}" in loop and "actions: write" in wf
    # Kayıt fiyat yenilendikten sonra başlar ki en taze fiyatı görsün.
    assert loop.index("if git push -q; then") < loop.index("gh workflow run ileri-kayit.yml")
    kayit = int(wf.split('KAYIT_DK: "')[1].split('"')[0])
    aralik = int(wf.split('ARALIK_DK: "')[1].split('"')[0])
    assert kayit == 60 and kayit % aralik == 0
    # Başlatılamazsa döngü durmaz.
    assert 'echo "ileri-kayit başlatılamadı"' in loop
    ik = (ROOT / ".github" / "workflows" / "ileri-kayit.yml").read_text(encoding="utf-8")
    assert "workflow_dispatch:" in ik and 'cron: "47 * * * *"' in ik
    assert "group: ileri-kayit" in ik and "cancel-in-progress: false" in ik


def test_clv_needs_closing_price_seen_after_the_pick():
    from quantfoot.evaluation import ileri_kayit as IK

    t = [{"id": "m", "kayit_utc": "2026-12-11T09:00:00Z", "kickoff_utc": "2026-12-11T17:00:00+00:00"}]
    pick = {"id": "m", "tur": "deger", "secim": "2.5 Üst", "oran": 2.1, "kayit_utc": "2026-12-11T16:53:00+00:00"}
    old = {"id": "m", "kayit_utc": "2026-12-11T16:53:00+00:00", "fetched_utc": "2026-12-11T07:02:00+00:00",
           "ou25": [1.9, 1.9]}
    fresh = {**old, "ou25_fetched_utc": "2026-12-11T16:58:00Z", "fetched_utc": "2026-12-11T16:58:00+00:00", "kayit_utc": "2026-12-11T16:58:00+00:00"}
    assert IK.settle_picks([pick], t, [], [old])[0]["clv"] is None
    clv = IK.settle_picks([pick], t, [], [old, fresh])[0]["clv"]
    assert clv is not None and abs(clv - (2.1 * 0.5 - 1)) < 1e-9


def test_second_half_uses_score_difference_and_full_precision(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, _bulten())
    [t] = led.read("tahminler")
    assert sum(t["yari"][k] for k in ("2Y 1", "2Y X", "2Y 2")) == pytest.approx(1, abs=0.0002)
    assert IK.outcome("2Y 2", [3, 2], [3, 0])
    assert IK.outcome("2Y X", [2, 1], [1, 0])
    assert IK.outcome("2Y 1", [1, 1], None) is None
    assert IK.outcome("2Y X", [1, 1], [2, 0]) is None
    _, half, full = S._probs([2.1, 3.6, 3.7], [1.9, 1.9], None)
    row = S.nesine_row({}, {"2Y X": 3, "İY 1.5 Alt": 2}, full, half, None)
    assert row["motor_p"]["2Y X"] == half["2Y X"]
    assert row["ev"]["İY 1.5 Alt"] == round(2 * half["İY 1.5 Alt"] - 1, 4)


def test_benchmark_uses_only_common_fixtures():
    t = {"kapanis": {"MS 1": .8, "MS X": .1, "MS 2": .1}}
    rows = [IK.Joined(t, {"ft": [1, 0]}, {"x12": [2, 3, 4]}), IK.Joined(t, {"ft": [0, 1]}, None)]
    [score] = IK.market_scores(rows)
    assert score["motor"]["n"] == 2
    assert score["eslesen_motor"]["n"] == score["kapanis_piyasa"]["n"] == 1
    assert score["eslesen_motor"]["isabet"] == 1
    assert score["motor"]["isabet"] == .5


def test_odds_band_excludes_upper_boundary_and_pending_profit():
    pick = {"tur": "test", "kar": .8, "tuttu": True, "oran": 1.8, "clv": None}
    lines = IK._pick_section([pick, {**pick, "oran": 5, "kar": -1, "tuttu": False},
                              {**pick, "oran": 2, "kar": None, "clv": .02}])
    assert "| test | 1 | %100.0 | +%80.0 | 1 | +%2.00 |" in lines


def _hazem_refs():
    return _refs(
        _ref("Al-Ettifaq", "Al-Hazem Saudi Club", source="Matchbook (borsa)"),
        _ref("Al-Ettifaq", "Al Hazm", source="Smarkets (borsa)"),
    )


def test_same_nesine_code_groups_provider_aliases_before_prediction(tmp_path, monkeypatch):
    from quantfoot.data import fixture_identity
    monkeypatch.setattr(fixture_identity, "_FIXTURE_NAME_ALIASES", {})
    led = IK.Ledger(tmp_path)
    bulten = [{**_bulten()[0], "code": 3389756, "home": "AL Ettifaq", "away": "AL Hazem"}]
    assert S.kaydet(led, _hazem_refs(), T0, bulten)["yeni_tahmin"] == 1
    [rec] = led.read("tahminler")
    [row] = led.read("nesine")
    assert rec["id"] == row["id"]
    assert row["nesine_kod"] == 3389756
    assert set(rec["kaynaklar"]) == {"Matchbook (borsa)", "Smarkets (borsa)"}


def test_nesine_pair_must_be_close_and_unambiguous():
    rec = _ref()
    [row] = _bulten()
    assert S._pair_bulten(rec, [{**row, "kickoff_utc": "2026-12-12T19:00:00+00:00"}]) is None
    assert S._pair_bulten(rec, [row, {**row, "code": 102}]) is None
    assert S._pair_bulten(rec, [{**row, "kickoff_utc": "2026-12-12T17:20:00+00:00"}, row]) == row


def test_historical_duplicate_keeps_first_prediction_without_rewriting(tmp_path):
    led = IK.Ledger(tmp_path)
    old = [{**ref, "id": S._match_id(ref), "kayit_utc": T0.isoformat()} for ref in _hazem_refs()["references"]]
    assert led.append("tahminler", old) == 2
    for rec in old:
        led.append("nesine", [{"id": rec["id"], "kickoff_utc": KO, "nesine_kod": 3389756}])
    before = _lines(tmp_path)
    (tahminler,) = led.read_canonical("tahminler")
    assert tahminler == [min(old, key=lambda row: (row["kayit_utc"], row["id"]))]
    assert _lines(tmp_path) == before


def test_historical_reschedule_is_not_silently_merged(tmp_path):
    led = IK.Ledger(tmp_path)
    old = {"id": "old", "kickoff_utc": KO, "kayit_utc": T0.isoformat()}
    new = {**old, "id": "new", "kickoff_utc": "2026-12-12T18:00:00+00:00"}
    led.append("tahminler", [old, new])
    led.append("nesine", [{**rec, "nesine_kod": 3373023} for rec in (old, new)])
    assert led.read_canonical("tahminler") == [[old, new]]


def test_failed_live_feed_uses_only_fresh_archive_and_keeps_chindia_link(tmp_path, monkeypatch):
    from quantfoot.evaluation import nesine_kayit as NK
    from quantfoot.markets import nesine_deger as nd

    def unavailable():
        raise RuntimeError("live unavailable")

    row = {**_bulten()[0], "code": 3373549, "home": "Chindia", "away": "Dumbravita"}
    monkeypatch.setattr(nd, "fetch_prebulten", unavailable)
    monkeypatch.setattr(NK, "bulten", lambda root, now: [row] if now == T0 else None)
    args = S.build_parser().parse_args(["--kok", str(tmp_path / "defter")])
    bulten, status = S.load_bulten(args, now=T0)
    assert "arşiv" in status and bulten == [row]
    led = IK.Ledger(tmp_path / "defter")
    S.kaydet(led, _refs(_ref("FC Chindia Targoviste", "CSC Dumbrăviţa")), T0, bulten)
    assert led.read("nesine")[0]["nesine_kod"] == 3373549
    assert S.load_bulten(args, now=T0 + dt.timedelta(minutes=21))[0] is None
    args.nesine_yok = True
    assert S.load_bulten(args, now=T0)[0] is None


def test_fixture_identity_rejects_rivals_squads_and_late_starts():
    ref = _ref("QPR", "Manchester City")
    assert S.G.same_match(ref, {**ref, "home": "Queens Park Rangers"})
    for changed in ({"away": "Manchester United"}, {"away": "Manchester City U21"},
                    {"kickoff_utc": IK.iso(IK.utc(ref["kickoff_utc"]) + dt.timedelta(minutes=31))}):
        assert not S.G.same_match(ref, {**ref, **changed})


def test_pre_match_clocks_and_goal_provenance(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, _bulten(), clock=lambda: IK.utc(KO))
    assert all(not led.read(kind) for kind in ("tahminler", "secimler", "nesine", "fiyatlar"))
    t = {"id": "m", "kickoff_utc": KO, "kayit_utc": IK.iso(T0)}
    late = {**t, "kayit_utc": KO}
    assert IK.prematch([late, t]) == {"m": t}
    assert IK.settle_picks([{**late, "tur": "deger", "secim": "MS 1", "oran": 2}], [t], [], []) == []
    quote = {**t, "kayit_utc": IK.iso(T0 + dt.timedelta(hours=1)), "fetched_utc": IK.iso(T0 + dt.timedelta(hours=1)),
             "ou25_fetched_utc": IK.iso(T0), "ou25": [2, 2], "x12": [2, 3, 4]}
    for market, expected in (("2.5 Üst", False), ("MS 1", True)):
        pick = {**t, "tur": "deger", "secim": market, "oran": 2}
        [graded] = IK.settle_picks([pick], [t], [], [quote])
        assert (graded["clv"] is not None) == expected


def test_wide_ledger_starts_with_a_real_clock_and_remains_append_only(tmp_path):
    led = IK.Ledger(tmp_path)
    refs = _refs(_ref())
    assert S.kaydet(led, refs, T0, None)["kor_pazar"] == 0  # no frozen forecasts from a replay
    finished = T0 + dt.timedelta(seconds=5)
    assert S.kaydet(led, refs, T0, None, clock=lambda: finished)["kor_pazar"] == 1
    (row,) = led.read("kor_pazar")
    assert row["kayit_utc"] == IK.iso(finished)
    assert "İY/MS 1/2" in row["markets"]["Yarı"]
    assert S.kaydet(led, refs, T0, None, clock=lambda: finished)["kor_pazar"] == 0
    assert led.read("kor_pazar") == [row]

def test_wide_archive_keeps_exact_cross_source_inputs(tmp_path):
    led = IK.Ledger(tmp_path)
    x12 = _ref(ou=None, fetched="2026-12-12T07:50:00+00:00")
    uo = _ref(source="Smarkets (borsa)", x12=(2.08, 3.62, 3.72), ou=(1.91, 1.98),
              fetched="2026-12-12T07:55:00+00:00")
    finished = T0 + dt.timedelta(seconds=5)
    assert S.kaydet(led, _refs(x12, uo), T0, None, clock=lambda: finished)["kor_pazar"] == 1
    (row,) = led.read("kor_pazar")
    assert (row["kaynak"], row["x12"], row["fetched_utc"]) == (
        x12["source"], x12["x12"], x12["fetched_utc"],
    )
    assert (row["ou25_source"], row["ou25"], row["ou25_fetched_utc"]) == (
        uo["source"], uo["ou"][1], uo["fetched_utc"],
    )
    assert S.kaydet(led, _refs(x12, uo), T0, None, clock=lambda: finished)["kor_pazar"] == 0
    assert led.read("kor_pazar") == [row]


@pytest.mark.parametrize("stamp_offset,event_id,saved", [(-1, "777", False), (109, "777", True),
                                                         (121, "777", False), (109, "778", False)])
def test_result_append_stores_only_observed_regulation_performance(tmp_path, stamp_offset, event_id, saved):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, None)
    ko = IK.utc(KO)
    sample = {"shots_by_half": {"iy": [3, 2], "2y": [1, 4]}}
    stamp = IK.iso(ko + dt.timedelta(minutes=stamp_offset))
    at = ko + dt.timedelta(minutes=120)
    def fetch(_):
        return _espn(prior_performance=sample, prior_performance_event_id=event_id, prior_performance_seen_utc=stamp)
    assert S.sonuc(led, at, day_events=_events, fetch_event=fetch, clock=lambda: at)["sonuc"] == 1
    [row] = led.read("sonuclar")
    if saved:
        assert row["gecmis_performans"] == {**sample, "kaynak": "ESPN", "espn_event": "777", "gozlem_utc": stamp}
    else:
        assert "gecmis_performans" not in row
    assert S.sonuc(led, at, day_events=_events, fetch_event=fetch, clock=lambda: at)["sonuc"] == 0
    assert led.read("sonuclar") == [row]


def test_ledger_compresses_only_past_day_partitions_and_reads_both(tmp_path):
    led = IK.Ledger(tmp_path)
    led.append("kor_pazar", [{"id": "d1", "kickoff_utc": "2026-12-11T17:00:00+00:00"}], month_of=lambda r: "2026-12-11")
    led.append("kor_pazar", [{"id": "d3", "kickoff_utc": "2026-12-13T17:00:00+00:00"}], month_of=lambda r: "2026-12-13")
    led.append("kor_pazar", [{"id": "m1", "kickoff_utc": "2026-12-01T17:00:00+00:00"}], month_of=lambda r: "2026-12")
    changed = led.compress_old_days("kor_pazar", "2026-12-13")
    assert changed == [tmp_path / "2026-12-11" / "kor_pazar.jsonl", tmp_path / "2026-12-11" / "kor_pazar.jsonl.gz"]
    assert not (tmp_path / "2026-12-11" / "kor_pazar.jsonl").exists()
    assert (tmp_path / "2026-12-11" / "kor_pazar.jsonl.gz").exists()
    assert (tmp_path / "2026-12-13" / "kor_pazar.jsonl").exists()
    assert (tmp_path / "2026-12" / "kor_pazar.jsonl").exists()
    assert {r["id"] for r in led.read("kor_pazar")} == {"d1", "d3", "m1"}


def test_alias_preserves_result_and_distinct_picks(tmp_path):
    led = IK.Ledger(tmp_path)
    first = {**_ref("Inter Milan", "Torino"), "id": "a", "kayit_utc": T0.isoformat()}
    second = {**first, "id": "b", "home": "Internazionale", "kayit_utc": (T0 + dt.timedelta(minutes=5)).isoformat()}
    led.append("tahminler", [first, second])
    led.append("sonuclar", [{"id": "b", "kickoff_utc": KO, "ft": [3, 3]}])
    led.append("secimler", [{"id": "b", "kickoff_utc": KO, "secim": "MS 1"}])
    pred, result, picks = led.read_canonical("tahminler", "sonuclar", "secimler")
    assert pred == [first] and result[0]["id"] == picks[0]["id"] == "a"
    assert led.read("sonuclar")[0]["id"] == "b"
    led.append("nesine", [{"id": i, "kickoff_utc": KO, "nesine_kod": i} for i in ("a", "b")])
    assert len(led.read_canonical("tahminler")[0]) == 2


def test_prices_expiring_during_run_cannot_seed_prediction(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, _bulten(), clock=lambda: T0 + dt.timedelta(hours=2))
    assert all(not led.read(k) for k in ["tahminler", "secimler", "nesine", "kor_pazar", "fiyatlar"])


def test_secondary_only_unambiguous_regulation_and_correct_squad():
    from quantfoot.data.verified_results import index_day
    event = dict(Eid="77", Eps="FT", Esd=20261212200000, T1=[{"Nm": "Galatasaray"}],
                 T2=[{"Nm": "Fenerbahçe"}], Tr1="2", Tr2="1", Trh1="0", Trh2="0")

    def index(*evs, league="Süper Lig"):
        return index_day({"Stages": [{"Snm": league, "Events": list(evs)}]}, T0.date())

    assert list(index(event).values())[0]["ft"] == [2, 1]
    assert not index(event, dict(event, Eid="78"))
    assert not index(event, league="Kadın Süper Ligi")
    for invalid in [dict(Eps="AET"), dict(Eps="HT"), dict(Tr1OR="1"), dict(Trh2="3"), dict(Tr1="-1")]:
        assert not index(dict(event, **invalid))


def test_secondary_result_is_attached_once_for_unmatched_fixture(tmp_path, monkeypatch):
    from quantfoot.data import espn_eslestir, verified_results
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, None)
    event = dict(Eid="77", Eps="FT", Esd=20261212200000, T1=[{"Nm": "Galatasaray"}],
                 T2=[{"Nm": "Fenerbahçe"}], Tr1="2", Tr2="1", Trh1="0", Trh2="0")
    monkeypatch.setattr(espn_eslestir, "espn_day_events", lambda day: [])
    monkeypatch.setattr(verified_results, "fetch_day", lambda day: {"Stages": [{"Events": [event]}]})
    now = T0 + dt.timedelta(hours=12)
    assert S.sonuc(led, now, clock=lambda: now)["ikincil_sonuc"] == 1
    assert S.sonuc(led, now, clock=lambda: now)["sonuc"] == 0
    [row] = led.read("sonuclar")
    assert row["kaynak"] == "LiveScore" and "espn_event" not in row and row["ft"] == [2, 1]


def test_result_conflicts_are_order_independent_and_raw_rows_survive(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, None)
    [pred] = led.read("tahminler")
    a = dict(id=pred["id"], kickoff_utc=KO, ft=[2, 1], ht=[1, 1])
    for b in (dict(a, ft=[3, 1]), dict(a, ht=[0, 0]), dict(a, result_conflict=True)):
        for rows in ([a, b], [b, a]):
            assert IK.join([pred], rows, []) == []
    assert not IK.join([pred], [dict(a, kickoff_utc=IK.iso(T0))], [])
    assert not IK.join([pred], [dict(a, ht=[4, 1])], [])
    assert not IK.join([pred], [dict(a, durum="LIVE")], [])
    assert len(IK.join([pred], [a, a], [])) == 1
    led.append("sonuclar", [a, dict(a, ft=[3, 1])])
    assert led.read_canonical("sonuclar") == [[]]
    assert len(led.read("sonuclar")) == 2


def test_regulation_requires_explicit_extra_time_and_penalty_evidence():
    from quantfoot.data.verified_results import index_day
    base = dict(Eid="777", Eps="AET", Esd=20261212200000, T1=[{"Nm": "Atlas"}],
                T2=[{"Nm": "Boreal"}], Tr1="2", Tr2="1", Trh1="0", Trh2="1",
                Tr1OR="1", Tr2OR="1", Tr1ET="1", Tr2ET="0")

    def index(*events):
        return list(index_day({"Stages": [{"Events": events and list(events)}]}, T0.date()).values())

    assert index(base)[0]["ft"] == [1, 1]
    assert not index(dict(base, Tr1ET="0"))
    assert not index(base, dict(base, Esd=20261212210000))
    pens = dict(base, Eps="AP", Tr1="1", Tr1ET="0", Trp1="4", Trp2="3")
    assert index(pens)[0]["ft"] == [1, 1]
    assert not index(dict(pens, Trp2="4"))
    assert not index(dict(pens, Tr1OR=None))


def test_reviewed_pair_must_be_unique_in_same_slot():
    from quantfoot.data.verified_results import secondary_targets
    a = dict(id="a", home="Antalyaspor", away="Manisa Futbol Kulubu", kickoff_utc=KO, kayit_utc=IK.iso(T0))
    assert secondary_targets([a])["a"][1] == ("antalyaspor", "manisa")
    assert not secondary_targets([a, dict(a, id="b", away="Manisa")])
    assert not IK.verified_results([dict(a, ft=[1, 1], espn_event="22"),
                                    dict(a, id="b", ft=[1, 1], espn_event="22")])


def test_league_from_explicit_bulletin_mapping_only(tmp_path):
    for name, expected in [("Türkiye Süper Ligi", "T1"), ("Bilinmeyen Lig", None)]:
        led = IK.Ledger(tmp_path / name)
        board = _bulten()
        board[0]["league"] = name
        S.kaydet(led, _refs(_ref()), T0, board)
        [pred] = led.read("tahminler")
        assert pred["lig"] == expected and pred["lig_adi"] == name


def test_same_nesine_odds_record_a_fresh_evidence_window(tmp_path, monkeypatch):
    from types import SimpleNamespace

    class FixedClock(dt.datetime):
        current = T0

        @classmethod
        def now(cls, tz=None):
            return cls.current.astimezone(tz) if tz else cls.current.replace(tzinfo=None)

    monkeypatch.setattr(S, "dt", SimpleNamespace(**{**vars(dt), "datetime": FixedClock}))
    led = IK.Ledger(tmp_path)
    refs = _refs(_ref())
    board = _bulten()
    S.kaydet(led, refs, T0, board, bulten_gozlem=T0)
    old, = led.read("nesine")
    later = T0 + dt.timedelta(hours=1)
    FixedClock.current = later
    assert S.kaydet(led, refs, later, board, bulten_gozlem=later)["nesine_oran"] == 1
    before, new = led.read("nesine")
    assert old == before and old["oranlar"] == new["oranlar"]
    assert new["bulten_gozlem_utc"] == IK.iso(later)
    assert not S.kaydet(led, refs, later, board, bulten_gozlem=later)["nesine_oran"]


def test_verified_fixture_pair_is_scoped_to_exact_code_league_names_and_kickoff():
    ref = {"home": "Al-Shabab Riyadh", "away": "Neom SC", "kickoff_utc": "2026-12-16T14:45:00Z"}
    row = {"code": 3392102, "home": "AL Shabab (Sar)", "away": "Neom SC",
           "league": "Suudi Arabistan Pro Lig", "kickoff_utc": "2026-12-16T14:45:00+00:00"}
    assert S._pair_bulten(ref, [row]) == row
    from quantfoot.data.verified_fixture_pairs import evidence_for

    assert evidence_for(ref, row)
    # Kanıt tablosu yalnız bu kod ve lige bağlıdır; aynı saat + kesin "Neom SC" ise maçı genel kural da tanır.
    for other_id in ({"code": 3392103}, {"league": "Hazırlık"}):
        assert evidence_for(ref, {**row, **other_id}) is None
        assert S._pair_bulten(ref, [{**row, **other_id}]) == {**row, **other_id}
    for wrong in ({"away": "Other Club"},
                  {"home": "AL Shabab (Sar) U19"}, {"kickoff_utc": "2026-12-16T14:46:00Z"}):
        assert evidence_for(ref, {**row, **wrong}) is None
        assert S._pair_bulten(ref, [{**row, **wrong}]) is None
    assert S._pair_bulten({**ref, "kickoff_utc": "2026-12-16T14:44:00Z"}, [row]) is None
    assert S._pair_bulten({**ref, "home": ref["away"], "away": ref["home"]}, [row]) is None
    other = {**row, "code": 444, "home": ref["home"]}
    assert S._pair_bulten(ref, [row, other]) is None  # Never bypass a tied competitor.


def test_bulletin_replay_uses_injected_clock_not_wall_clock(tmp_path, monkeypatch):
    from types import SimpleNamespace

    class FutureWallClock(dt.datetime):
        @classmethod
        def now(cls, tz=None):
            return IK.utc(KO) + dt.timedelta(days=1)

    monkeypatch.setattr(S, "dt", SimpleNamespace(**{**vars(dt), "datetime": FutureWallClock}))
    stamp = T0 + dt.timedelta(seconds=20)
    for test_dir, clock, expected in (("replay", None, T0), ("clocked", lambda: stamp, stamp)):
        ledger = IK.Ledger(tmp_path / test_dir)
        assert S.kaydet(ledger, _refs(_ref()), T0, _bulten(), bulten_gozlem=T0, clock=clock)["nesine_oran"] == 1
        row, = ledger.read("nesine")
        assert row["kiyas_utc"] == row["kayit_utc"] == IK.iso(expected)


def test_closing_rejects_stale_ms_and_keeps_fresh_market_separately():
    fresh = {"id": "a", "kayit_utc": "2026-12-12T16:30:00+00:00",
             "fetched_utc": "2026-12-12T14:30:00+00:00", "x12": [2.0, 3.5, 4.0]}
    stale = {"id": "a", "kayit_utc": "2026-12-12T16:59:00+00:00",
             "fetched_utc": "2026-12-12T14:58:59+00:00", "x12": [2.1, 3.5, 3.8],
             "ou25_fetched_utc": "2026-12-12T16:58:00+00:00", "ou25": [1.85, 2.05]}
    closed = IK.closing_prices([fresh, stale], {"a": KO})["a"]
    assert closed["x12"] == fresh["x12"]
    assert closed["ou25"] == stale["ou25"]
    assert "x12" not in IK.closing_prices([stale], {"a": KO})["a"]


def test_closing_keeps_separate_recording_times_for_ms_and_total():
    earlier = {"id": "a", "kayit_utc": "2026-12-12T16:00Z", "fetched_utc": "2026-12-12T15:50Z",
               "x12": [2.0, 3.5, 4.0]}
    later = {"id": "a", "kayit_utc": "2026-12-12T16:50Z", "ou25_fetched_utc": "2026-12-12T16:49Z",
             "ou25": [1.8, 2.2]}
    record = IK.closing_prices([earlier, later], {"a": KO})["a"]
    assert record["kayit_utc"] == earlier["kayit_utc"]
    assert record["ou25_kayit_utc"] == later["kayit_utc"]


def test_seen_after_rejects_markets_without_an_observed_closing_price():
    row = {"fetched_utc": "2026-12-16T16:50:00Z", "ou25_fetched_utc": "2026-12-16T16:40:00Z"}
    pick = "2026-12-16T16:45:00Z"
    assert IK._seen_after(row, pick, "MS 1")
    assert not IK._seen_after(row, pick, "2.5 Üst")
    assert not IK._seen_after(row, pick, "İY/MS 1/1")


def test_late_halftime_evidence_does_not_delay_known_full_time():
    early = dict(id="a", kickoff_utc=KO, kayit_utc="2026-12-12T22:00:00+00:00",
                 ft=[1, 1], ht=None)
    proof = dict(early, kayit_utc="2026-12-15T09:00:00+00:00", ht=[0, 0],
                 ht_verified_utc="2026-12-15T10:00:00+00:00")
    for rows in ([early, proof], [proof, early]):
        result = IK.verified_results(rows)["a"]
        assert result["ht"] == [0, 0]
        assert IK.result_known_at(result) == IK.utc(early["kayit_utc"])
        assert IK.result_known_at(result, needs_half=True) == IK.utc(proof["ht_verified_utc"])
    assert IK.result_known_at(early, needs_half=True) is None
    assert IK.result_known_at(dict(proof, ht_verified_utc="broken"), needs_half=True) is None
    assert IK.result_known_at(dict(proof, ht_verified_utc="2026-01-01T00:00:00Z"), needs_half=True) is None


def test_result_for_shifted_provider_kickoff_is_not_backdated_to_forecast(tmp_path):
    ledger = IK.Ledger(tmp_path)
    S.kaydet(ledger, _refs(_ref()), T0, None)
    ahead = T0 + dt.timedelta(hours=12)
    shifted = [{**_events(None)[0], "kickoff": "2026-12-12T17:15:00Z"}]
    got = S.sonuc(ledger, ahead, day_events=lambda _: shifted, fetch_event=lambda _: _espn(), clock=lambda: ahead)
    assert got["sonuc"] == 0 and not ledger.read("sonuclar")


def test_result_availability_is_when_provider_response_was_observed(tmp_path):
    ledger = IK.Ledger(tmp_path)
    S.kaydet(ledger, _refs(_ref()), T0, None)
    started = T0 + dt.timedelta(hours=12)
    observed = started + dt.timedelta(minutes=4)
    S.sonuc(ledger, started, day_events=_events, fetch_event=lambda _: _espn(), clock=lambda: observed)
    result, = ledger.read("sonuclar")
    assert IK.result_known_at(result) == observed
    assert IK.utc(result["espn_kickoff_utc"]) == IK.utc(KO)


def test_verified_results_rejects_disagreeing_explicit_provider_kickoff():
    row = dict(id="a", kickoff_utc=KO, ft=[1, 0], espn_kickoff_utc="2026-12-12T17:10:00Z")
    assert not IK.verified_results([row], {"a": {"kickoff_utc": KO}})


def test_result_ignores_score_when_summary_conflicts_with_scoreboard_kickoff(tmp_path):
    ledger = IK.Ledger(tmp_path)
    S.kaydet(ledger, _refs(_ref()), T0, None)
    now = T0 + dt.timedelta(hours=12)
    assert S.sonuc(ledger, now, day_events=_events, clock=lambda: now,
                   fetch_event=lambda _: _espn(kickoff_iso="2026-12-12T17:15:00Z"))["sonuc"] == 0


def test_settlement_rejects_wrong_fixture_or_future_input_before_dedup():
    t = {"id": "m", "kickoff_utc": KO, "kayit_utc": IK.iso(T0)}
    pick = {**t, "tur": "deger", "secim": "MS 1", "oran": 2.0}
    for wrong in ({"kickoff_utc": "2026-12-12T16:45Z"}, {"bulten_kickoff_utc": "2026-12-12T17:15Z"},
                  {"model_kickoff_utc": "2026-12-12T16:45Z"}, {"referans_utc": "2026-12-12T08:01Z"},
                  {"gol_referans_utc": "2026-12-12T08:01Z"}, {"bulten_gozlem_utc": "2026-12-12T08:01Z"},
                  {"keskin_kanit": [{"t": IK.iso(T0), "ko": "2026-12-12T16:45Z"}]}):
        [settled] = IK.settle_picks([{**pick, **wrong}, {**pick, "oran": 2.1}], [t], [], [])
        assert settled["oran"] == 2.1, wrong


def test_daily_pick_persists_billboard_and_model_kickoff(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, _bulten(), bulten_gozlem=T0)
    picks = led.read("secimler")
    assert picks
    for pick in picks:
        assert IK.utc(pick["bulten_kickoff_utc"]) == IK.utc(KO)
        assert IK.utc(pick["model_kickoff_utc"]) == IK.utc(KO)
        assert IK.utc(pick["bulten_gozlem_utc"]) == T0


def test_closing_selects_source_kickoff_for_each_market_independently():
    base = {"id": "a", "kickoff_utc": KO, "kayit_utc": "2026-12-12T16:59Z",
            "fetched_utc": "2026-12-12T16:58Z", "ou25_fetched_utc": "2026-12-12T16:57Z",
            "x12": [1.8, 3.7, 4.7], "ou25": [2.0, 1.9]}
    bad = {**base, "x12_kickoff_utc": "2026-12-12T17:15Z", "ou25_kickoff_utc": KO}
    assert IK.closing_prices([bad], {"a": KO})["a"].get("x12") is None
    assert IK.closing_prices([bad], {"a": KO})["a"]["ou25"] == base["ou25"]
    assert not IK.closing_prices([{**base, "kickoff_utc": "2026-12-12T17:15Z"}], {"a": KO})


def test_closing_conflict_at_latest_same_observation_is_not_order_dependent():
    base = {"id": "a", "kickoff_utc": KO, "kayit_utc": "2026-12-12T16:59Z",
            "fetched_utc": "2026-12-12T16:58Z", "ou25_fetched_utc": "2026-12-12T16:57Z",
            "x12": [1.8, 3.7, 4.7], "ou25": [2.0, 1.9]}
    other = {**base, "x12": [1.9, 3.7, 4.7]}
    for rows in ([base, other], [other, base]):
        closing = IK.closing_prices(rows, {"a": KO})["a"]
        assert "x12" not in closing and closing["ou25"] == [2.0, 1.9]


def test_closing_writer_only_repeats_unchanged_odds_with_new_observation(tmp_path):
    ledger = IK.Ledger(tmp_path)
    original = _ref()
    assert S.kaydet(ledger, _refs(original), T0, None)["fiyat"] == 1
    later = T0 + dt.timedelta(minutes=15)

    assert S.kaydet(ledger, _refs(original), later, None)["fiyat"] == 0
    fresh = {**original, "fetched_utc": IK.iso(later - dt.timedelta(minutes=1))}
    assert S.kaydet(ledger, _refs(fresh), later, None)["fiyat"] == 1

    first, second = ledger.read("fiyatlar")
    assert second["x12"] == first["x12"]
    assert second["ou25"] == first["ou25"]
    assert second["fetched_utc"] == fresh["fetched_utc"]
    assert second["kayit_utc"] == IK.iso(later)
    assert S.kaydet(ledger, _refs(fresh), later + dt.timedelta(minutes=1), None)["fiyat"] == 0


def test_closing_writer_keeps_exact_provider_kickoffs_independent(tmp_path):
    ledger = IK.Ledger(tmp_path)
    S.kaydet(ledger, _refs(_ref()), T0, None)
    now = T0 + dt.timedelta(minutes=15)
    current = {**_ref(), "ou": None, "fetched_utc": IK.iso(now - dt.timedelta(minutes=1))}
    shifted = {**_ref(), "kickoff_utc": "2026-12-12T17:15:00Z",
               "fetched_utc": IK.iso(now), "x12": [1.5, 4.5, 6.0]}
    S.kaydet(ledger, _refs(current, shifted), now, None)
    row = [r for r in ledger.read("fiyatlar") if r["kickoff_utc"] == KO][-1]
    assert row["fetched_utc"] == current["fetched_utc"]
    assert row["x12"] == current["x12"] and row["x12_kickoff_utc"] == KO
    assert row.get("ou25") is None


def test_research_pro_league_does_not_treat_cup_archive_as_competition(tmp_path):
    ledger = IK.Ledger(tmp_path)
    board = _bulten()
    board[0]["league"] = "İskoçya Lig Kupası"
    S.kaydet(ledger, _refs(_ref()), T0, board)
    (record,) = ledger.read("tahminler")
    assert record["lig"] == "SC0"  # existing model / research context is unchanged
    assert record["pro_lig"] is None


def test_research_pro_league_ignores_close_but_different_kickoff(tmp_path):
    shifted = dict(_ref(source="Smarkets (borsa)", ko="2026-12-12T17:10:00+00:00"), league="T1")
    ledger = IK.Ledger(tmp_path)
    S.kaydet(ledger, _refs(_ref(), shifted), T0, None)
    (record,) = ledger.read("tahminler")
    assert record["lig"] == "T1"
    assert record["pro_lig"] is None


def test_research_pro_league_keeps_exact_and_rejects_conflicting_codes(tmp_path):
    board = _bulten()
    board[0]["league"] = "Türkiye Süper Ligi"
    official = dict(_ref(), league="T1")
    conflict = dict(_ref(source="Smarkets (borsa)"), league="E0")
    for i, (refs, expected) in enumerate([([official], "T1"), ([official, conflict], None)]):
        ledger = IK.Ledger(tmp_path / str(i))
        S.kaydet(ledger, _refs(*refs), T0, board)
        (record,) = ledger.read("tahminler")
        assert record["pro_lig"] == expected


def test_rejected_provider_claim_reports_warning_without_blocking_verified_result():
    good_ko, bad_ko = "2026-12-16T16:00:00Z", "2026-12-16T17:00:00Z"
    preds = {"good": {"kickoff_utc": good_ko}, "wrong": {"kickoff_utc": bad_ko}}
    good = {"id": "good", "kickoff_utc": good_ko, "espn_kickoff_utc": good_ko,
            "espn_event": "123", "ft": [2, 0], "kayit_utc": "2026-12-16T19:30:00Z"}
    bad = dict(good, id="wrong", kickoff_utc=bad_ko, ft=[0, 2])
    expected = [{"provider": "espn_event", "event_id": "123", "rejected_id": "wrong",
                 "reason": "provider_kickoff_mismatch", "verified_ids": ["good"]}]
    for rows in ([good, bad], [bad, good], [bad, good, bad]):
        warnings = []
        assert IK.verified_results(rows, preds, identity_warnings=warnings) == {"good": good}
        assert warnings == expected
    warnings = []
    assert IK.verified_results([good, dict(bad, espn_kickoff_utc=bad_ko)], preds,
                               identity_warnings=warnings) == {}
    assert warnings == []


def test_mismatched_prediction_kickoff_is_reported_as_distinct_warning():
    ko = "2026-12-16T16:00:00Z"
    good = {"id": "good", "kickoff_utc": ko, "espn_kickoff_utc": ko,
            "espn_event": "123", "ft": [2, 0], "kayit_utc": "2026-12-16T19:30:00Z"}
    preds = {"good": {"kickoff_utc": ko}, "wrong": {"kickoff_utc": "2026-12-16T17:00:00Z"}}
    warnings = []
    assert IK.verified_results([dict(good, id="wrong"), good], preds, identity_warnings=warnings) == {"good": good}
    assert [x["reason"] for x in warnings] == ["prediction_kickoff_mismatch"]


def test_full_time_equivalent_goal_markets_share_a_single_probability_grid():
    _, _, full = S._probs([2.10, 3.4, 3.6], [1.9, 1.95], "E0")
    assert full["0-1 Gol"] == pytest.approx(full["1.5 Alt"], abs=1e-10)
    assert full["4-5 Gol"] + full["6+ Gol"] == pytest.approx(full["3.5 Üst"], abs=1e-10)


def test_ledger_failed_compression_keeps_both_original_files(tmp_path, monkeypatch):
    import gzip

    led = IK.Ledger(tmp_path)
    day = "2026-12-11"
    raw = tmp_path / day / "kor_pazar.jsonl"
    old = raw.with_suffix(".jsonl.gz")
    raw.parent.mkdir()
    raw.write_bytes(b'{"id":"new"}\n')
    old.write_bytes(gzip.compress(b'{"id":"old"}\n', mtime=0))
    before = old.read_bytes()
    write = gzip.GzipFile.write

    def failing_write(self, data):
        write(self, data[:5])
        raise OSError("interrupted compression")

    monkeypatch.setattr(gzip.GzipFile, "write", failing_write)
    with pytest.raises(OSError, match="interrupted compression"):
        led.compress_old_days("kor_pazar", "2026-12-13")
    assert old.read_bytes() == before
    assert raw.read_bytes() == b'{"id":"new"}\n'


def test_forward_clv_ignores_invalid_margin_and_keeps_last_valid_quote():
    good = {"id": "m", "kayit_utc": "2026-12-12T15:01:00+00:00", "fetched_utc": "2026-12-12T15:00:00+00:00",
            "x12": [2.1, 3.4, 3.6]}
    bad = {**good, "kayit_utc": "2026-12-12T16:00:00+00:00", "fetched_utc": "2026-12-12T15:59:00+00:00",
           "x12": [1.01, 1.01, 1.01], "ou25": [1.1, 1.1], "ou25_fetched_utc": "2026-12-12T15:59:00+00:00"}
    row = IK.closing_prices([good, bad], {"m": KO})["m"]
    assert row["x12"] == good["x12"] and "ou25" not in row
    assert IK.fair_from_prices(bad) == {}


def test_research_pairs_upcoming_fixture_when_league_evidence_arrives_later(tmp_path):
    from quantfoot.evaluation import performans_paneli, pro_forward

    ledger = IK.Ledger(tmp_path / "ledger")
    ref = _ref()
    S.kaydet(ledger, _refs(ref), T0, None)
    first, = ledger.read("tahminler")
    assert first["pro_lig"] is None
    history = tmp_path / "odds" / "season_2627" / "T1.csv"
    history.parent.mkdir(parents=True)
    history.write_text("Date,HomeTeam,AwayTeam,FTHG,FTAG\n" + "".join(
        f"{day:02}/12/2026,Galatasaray,Fenerbahce,{day % 3},{day % 2}\n" for day in range(1, 11)
    ), encoding="utf-8")
    now = T0 + dt.timedelta(minutes=10)
    research = {}
    stats = S.kaydet(ledger, _refs({**ref, "league": "T1"}), now, None, research=research)
    assert stats["fiyat"] == 0  # the same source observation is not appended twice
    assert pro_forward.record(ledger, tmp_path / "odds", now, lambda: now, "v", research=research) == 1
    result = {"id": first["id"], "kickoff_utc": KO, "kayit_utc": "2026-12-12T19:00:00+00:00", "ft": [2, 1]}
    [saved] = ledger.read("pro")
    joined = IK.Joined(first, result, None)
    comparison = performans_paneli.goal_comparison([joined], {first["id"]: saved})
    assert all(pair["Pro"]["n"] == pair["Kapan\u0131\u015f"]["n"] == 1 for pair in comparison.values())
    assert ledger.read("tahminler") == [first]


def test_espn_summary_failure_uses_verified_secondary_result(tmp_path, monkeypatch):
    from quantfoot.data import espn_eslestir, verified_results
    from quantfoot.evaluation import settlement

    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, None)
    event = dict(Eid="77", Eps="FT", Esd=20261212200000, T1=[{"Nm": "Galatasaray"}],
                 T2=[{"Nm": "Fenerbahce"}], Tr1="2", Tr2="1", Trh1="0", Trh2="0")
    espn = {"id": "88", "kickoff": KO, "home_names": ["Galatasaray"], "away_names": ["Fenerbahce"]}
    monkeypatch.setattr(espn_eslestir, "espn_day_events", lambda day: [espn])
    monkeypatch.setattr(verified_results, "fetch_day", lambda day: {"Stages": [{"Events": [event]}]})
    monkeypatch.setattr(settlement, "fetch_espn_result", lambda eid: None)
    now = T0 + dt.timedelta(hours=12)
    stats = S.sonuc(led, now, clock=lambda: now)
    assert stats["sonuc"] == stats["sonuc_istek_hata"] == stats["ikincil_sonuc"] == 1
    assert led.read("sonuclar")[0]["livescore_event"] == "77"


def test_missing_result_breakdown_distinguishes_search_window(tmp_path):
    now = T0 + dt.timedelta(days=11)
    offsets = [dt.timedelta(minutes=-1), dt.timedelta(minutes=20), dt.timedelta(minutes=90), dt.timedelta(days=10)]
    rows = [{"id": str(i), "kickoff_utc": IK.iso(now-offset), "kayit_utc": IK.iso(T0)}
            for i, offset in enumerate(offsets)]
    assert IK.pending_result_counts(rows + rows, [], now) == {
        "baslamadi": 1, "erken": 1, "dogrulanmadi": 1, "pencere_disi": 1
    }


def test_secondary_full_time_does_not_require_unavailable_half_time():
    from quantfoot.data.verified_results import index_day

    event = dict(Eid="77", Eps="FT", Esd=20261212200000, T1=[{"Nm": "Galatasaray"}],
                 T2=[{"Nm": "Fenerbahce"}], Tr1="2", Tr2="1")
    def parse(e):
        return index_day({"Stages": [{"Events": [e]}]}, T0.date())
    [result] = parse(event).values()
    assert result["ft"] == [2, 1] and result["ht"] is None
    assert not parse({**event, "Trh1": "3", "Trh2": "1"})
    assert not parse({**event, "Trh1": "garbage", "Trh2": "1"})


def _nesine_proof(**kw):
    base = {"ft": [2, 1], "ht": [1, 0], "durum": "FT", "gun": "2026-12-12", "ilk_gorulme": "2026-12-12T19:10:00+00:00",
            "ht_gorulme": "2026-12-12T19:10:00+00:00", "home": "Galatasaray", "away": "Fenerbahçe", "lig": "Süper Lig"}
    return {**base, **kw}


def test_nesine_code_settles_fixture_espn_cannot_match(tmp_path, monkeypatch):
    from quantfoot.data import espn_eslestir, verified_results

    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, _bulten())
    assert led.nesine_identities()[0]  # kod 101 -> tahmin
    monkeypatch.setattr(espn_eslestir, "espn_day_events", lambda day: [])
    monkeypatch.setattr(verified_results, "fetch_day", lambda day: {"Stages": []})
    now = T0 + dt.timedelta(hours=12)
    stats = S.sonuc(led, now, day_events=lambda day: [], fetch_event=lambda eid: None, clock=lambda: now,
                    nesine_kanit={"101": _nesine_proof()})
    assert stats["sonuc"] == stats["nesine_sonuc"] == 1
    [row] = led.read("sonuclar")
    assert row["kaynak"] == "Nesine" and row["nesine_event"] == "101"
    assert row["ft"] == [2, 1] and row["ht"] == [1, 0] and row["kayit_utc"] == "2026-12-12T19:10:00+00:00"
    (results,) = led.read_canonical("sonuclar")
    assert [r["ft"] for r in results] == [[2, 1]]
    # Aynı kod ikinci kez kullanılmaz.
    assert S.sonuc(led, now, day_events=lambda day: [], fetch_event=lambda eid: None, clock=lambda: now,
                   nesine_kanit={"101": _nesine_proof()})["aranan"] == 0


@pytest.mark.parametrize("proof", [
    _nesine_proof(gun="2026-12-13"),                          # başka günün maçı
    _nesine_proof(ilk_gorulme="2026-12-12T16:00:00+00:00"),   # başlamadan önce "görülmüş" skor
])
def test_nesine_result_needs_matching_day_and_post_kickoff_sighting(tmp_path, proof):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, _bulten())
    now = T0 + dt.timedelta(hours=12)
    stats = S.sonuc(led, now, day_events=lambda day: [], fetch_event=lambda eid: None, clock=lambda: now,
                    nesine_kanit={"101": proof})
    assert stats["sonuc"] == 0 and stats["nesine_teyitsiz"] == 1


def _nesine_akisi(*skorlar, st="MS"):
    """GetUnliveMatches biçiminde, 101 kodlu maçın verilen maç sonu skorlarıyla yanıtı."""
    return {"d": [{"C": 101, "ST": st, "HT": "Galatasaray", "AT": "Fenerbahçe", "L": "Süper Lig", "D": "20261212",
                   "ES": [{"T": 1, "H": h, "A": a}]} for h, a in skorlar]}


def _akisla_sonuc(led, akis, now):
    return S.sonuc(led, now, day_events=lambda day: [], fetch_event=lambda eid: None,
                   clock=lambda: now + dt.timedelta(minutes=1), nesine_kanit={}, nesine_akis=akis)


def test_nesine_feed_settles_fixture_without_stored_proof(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, _bulten())
    now, istenen = T0 + dt.timedelta(hours=12), []

    def akis(day):
        istenen.append(day)
        return _nesine_akisi((2, 1))

    stats = _akisla_sonuc(led, akis, now)
    assert stats["sonuc"] == stats["nesine_sonuc"] == 1 and istenen == ["2026-12-12"]
    [row] = led.read("sonuclar")
    assert row["ft"] == [2, 1] and row["nesine_event"] == "101"
    assert row["kayit_utc"] == IK.iso(now + dt.timedelta(minutes=1))
    # Sonucu gelen maç için akış bir daha istenmez.
    assert _akisla_sonuc(led, akis, now)["aranan"] == 0 and len(istenen) == 1


def test_nesine_feed_error_conflict_or_unfinished_leaves_match_open(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, _bulten())
    now = T0 + dt.timedelta(hours=12)

    def bozuk(day):
        raise OSError("erişim yok")

    stats = _akisla_sonuc(led, bozuk, now)
    assert stats["sonuc"] == 0 and stats["nesine_hata"] == ["2026-12-12"]
    assert _akisla_sonuc(led, lambda day: _nesine_akisi((2, 1), (1, 1)), now)["sonuc"] == 0
    assert _akisla_sonuc(led, lambda day: _nesine_akisi((2, 1), st="ERT"), now)["sonuc"] == 0


def test_changed_nesine_format_is_reported_not_counted_as_empty_day(tmp_path):
    led = IK.Ledger(tmp_path)
    S.kaydet(led, _refs(_ref()), T0, _bulten())
    now = T0 + dt.timedelta(hours=12)
    stats = _akisla_sonuc(led, lambda day: {"data": []}, now)
    assert stats["sonuc"] == 0 and stats["nesine_hata"] == ["2026-12-12"]


def test_football_data_file_settles_fixture_missing_elsewhere(tmp_path):
    from quantfoot.data.verified_results import football_data_sonuclari

    led = IK.Ledger(tmp_path / "d")
    S.kaydet(led, _refs(_ref()), T0, _bulten())
    [t] = led.read("tahminler")
    ko = IK.utc(t["kickoff_utc"])
    (tmp_path / "fd" / "season_2627").mkdir(parents=True)
    satir = f"T1,{ko:%d/%m/%Y},{ko:%H:%M},Galatasaray,Fenerbahce"  # aralıkta Londra = UTC
    dosya = tmp_path / "fd" / "season_2627" / "T1.csv"
    dosya.write_text("Div,Date,Time,HomeTeam,AwayTeam,FTHG,FTAG,HTHG,HTAG\n" + satir + ",2,1,1,0\n" + satir + ",,,,\n")
    now = T0 + dt.timedelta(hours=12)
    kwargs = {"day_events": lambda day: [], "fetch_event": lambda eid: None, "nesine_kanit": {},
              "clock": lambda: now + dt.timedelta(minutes=1)}
    stats = S.sonuc(led, now, fd_sonuclari=football_data_sonuclari(tmp_path / "fd"), **kwargs)
    assert stats["sonuc"] == stats["football_data_sonuc"] == 1
    [row] = led.read_canonical("sonuclar")[0]
    assert (row["ft"], row["ht"], row["kaynak"]) == ([2, 1], [1, 0], "football-data")
    # Aynı dakikada iki uygun satır varsa karar verilmez.
    dosya.write_text(dosya.read_text() + satir + ",0,0,0,0\n")
    led2 = IK.Ledger(tmp_path / "d2")
    S.kaydet(led2, _refs(_ref()), T0, _bulten())
    assert S.sonuc(led2, now, fd_sonuclari=football_data_sonuclari(tmp_path / "fd"), **kwargs)["sonuc"] == 0


def test_hourly_job_pushes_predictions_before_reports():
    """Rapor ya da sonuç adımı hata verse de o saatin tahmini gönderilmiş olmalı."""
    ik = (ROOT / ".github" / "workflows" / "ileri-kayit.yml").read_text(encoding="utf-8")
    kaydet, gonder = ik.index("--adim kaydet"), ik.index("- name: Tahminleri gönder")
    assert kaydet < gonder < ik.index("--adim sonuc ozet") < ik.index("- name: Sonuç ve raporları gönder")
    assert ik.count("python scripts/defter_ekleme_denetimi.py") == ik.count("git commit -q") == 2


def test_conflicting_espn_and_nesine_scores_block_the_match(tmp_path):
    rows = [{"id": "m", "kickoff_utc": KO, "kayit_utc": "2026-12-12T19:00:00+00:00", "ft": [2, 1], "durum": "FT",
             "kaynak": "Nesine", "nesine_event": "101"},
            {"id": "m", "kickoff_utc": KO, "kayit_utc": "2026-12-12T19:30:00+00:00", "ft": [2, 2], "durum": "FT",
             "espn_event": "9"}]
    assert IK.verified_results(rows) == {}
    # Aynı Nesine kodu iki maça bağlanamaz.
    twin = [{**rows[0]}, {**rows[0], "id": "n"}]
    assert IK.verified_results(twin) == {}


def test_defter_tekrar_eden_kimlikte_ilk_satir_esas(tmp_path):
    from quantfoot.evaluation.ileri_kayit import Ledger, first_by_id, ledger_health

    led = Ledger(tmp_path)
    base = {"id": "m1", "kickoff_utc": "2026-12-20T18:00:00+00:00", "kayit_utc": "2026-12-19T10:00:00+00:00",
            "home": "A", "away": "B", "p": 0.5}
    led.append("tahminler", [base, {**base, "p": 0.9, "kayit_utc": "2026-12-20T17:59:00+00:00"}])
    dups: list[str] = []
    rows = first_by_id(led.read("tahminler"), dups)
    assert rows["m1"]["p"] == 0.5 and dups == ["m1"]
    assert any("m1" in line for line in ledger_health(led))


def test_defter_bozuk_satirlari_sayar(tmp_path):
    from quantfoot.evaluation.ileri_kayit import Ledger, ledger_health

    led = Ledger(tmp_path)
    led.append("tahminler", [{"id": "m1", "kickoff_utc": "2026-12-20T18:00:00+00:00"}])
    p = led.path("tahminler", "2026-12")
    with p.open("a", encoding="utf-8") as fh:
        fh.write('{"id": "m2", "kick\n[1, 2]\n')
    assert [r["id"] for r in led.read("tahminler")] == ["m1"]
    assert led.bad_lines["tahminler"] == 2
    assert any("2 satır" in line for line in ledger_health(led))
    led2 = Ledger(tmp_path / "bos")
    assert ledger_health(led2) == []


def test_sabit_saat_gercek_deftere_yazamaz(tmp_path):
    from quantfoot.evaluation.ileri_kayit import fixed_clock_problem

    real = tmp_path / "data" / "ileri_kayit"
    assert fixed_clock_problem(None, [real], [real]) is None
    assert fixed_clock_problem("2026-12-11T10:00Z", [tmp_path / "test"], [real]) is None
    assert fixed_clock_problem("2026-12-11T10:00Z", [real], [real])
    assert fixed_clock_problem("2026-12-11T10:00Z", [real / "2026-12"], [real])
    assert S.main(["--simdi", "2026-12-11T10:00:00+00:00", "--adim", "ozet"]) == 2


def test_nadir_pazarda_taban_isabet_ve_beceri():
    s = IK.Score()
    for _ in range(19):
        s.add([0.1, 0.9], 1)  # hep "Alt" dedi, olmadı
    s.add([0.1, 0.9], 0)
    r = s.row()
    assert r["isabet"] == r["taban_isabet"] == 0.95
    assert r["brier_beceri"] is not None and r["brier_beceri"] > -1
    assert IK.Score().row() == {"n": 0}


def test_wilson_araligi_dusuk_bantta_sapmayi_gosterir():
    from quantfoot.evaluation.metrics import wilson_interval

    lo, hi = wilson_interval(1, 99)
    assert lo < 0.01 < hi < 0.067  # %6,7 tahmin, %1 gerçekleşme: tahmin aralığın dışında
    assert wilson_interval(0, 0) == (0.0, 1.0)
    lo, hi = wilson_interval(50, 100)
    assert abs((lo + hi) / 2 - 0.5) < 1e-9


def test_new_half_and_goal_range_groups_are_stored_and_scored():
    """Kayıt defteri istenen pazarları saklar ve ölçer: İY 0.5 Üst, İY/2Y KG, iki yarıda 1.5 Üst, gol aralığı."""
    groups = {name: keys for name, field, keys in IK.GROUPS if field == "yari"}
    for name in ("İY 0.5 Üst", "İY KG", "2Y KG", "İki Yarıda 1.5 Üst", "Gol aralığı"):
        assert name in groups and all(k in IK.YARI_KEYS for k in groups[name])
    _, yari, _ = S._probs([2.1, 3.4, 3.6], [1.95, 1.90], "E0")
    kept = IK.slim(yari, IK.YARI_KEYS)
    assert all(k in kept for k in IK.YARI_KEYS)
    assert sum(kept[k] for k in IK.GOAL_RANGE_KEYS) == pytest.approx(1.0, abs=1e-3)


def test_defter_tek_klasor_duzenini_zorlar(tmp_path):
    led = IK.Ledger(tmp_path)
    row = {"id": "a", "kickoff_utc": "2026-12-11T17:00:00+00:00"}
    with pytest.raises(ValueError):
        led.append("sonuclar", [row, {**row, "id": "b"}], month_of=lambda r: "2026-12" if r["id"] == "a" else "2026-12-11")
    assert not list(tmp_path.rglob("*.jsonl"))  # karışık partide hiçbir satır yazılmaz
    assert led.append("sonuclar", [row]) == 1 and (tmp_path / "2026-12" / "sonuclar.jsonl").exists()
    assert led.append("kor_pazar", [row], month_of=lambda r: "2026-12-11") == 1
    with pytest.raises(ValueError):
        led.append("kor_pazar", [row], month_of=lambda r: "../disari")


def test_goal_shadow_is_frozen_once_without_changing_primary_book(tmp_path, monkeypatch):
    from quantfoot.models import gol_uzmani as g

    led = IK.Ledger(tmp_path)
    refs = _refs(dict(_ref(), league="TR1"))
    trial = dict(zip(g.LABELS, [.61, .58, .47]))
    monkeypatch.setattr(g, "forecast", lambda *args: trial)
    S.kaydet(led, refs, T0, None, clock=lambda: T0 + dt.timedelta(seconds=5))
    (row,) = led.read("kor_pazar")
    assert row["markets"][g.NAME] == trial
    assert row["markets"]["Kapanış"]["2.5 Üst"] != trial["2.5 Üst"]
    monkeypatch.setattr(g, "forecast", lambda *args: {})
    S.kaydet(led, refs, T0, None, clock=lambda: T0 + dt.timedelta(seconds=10))
    assert led.read("kor_pazar") == [row]
