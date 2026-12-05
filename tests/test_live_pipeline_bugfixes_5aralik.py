"""5 Aralık canlı bülten denetiminde tespit edilen 5 hatanın regresyon testleri.

1. Sharp borsa eşleşmesi:
   - Aynı maçı veren iki farklı keskin borsa (Matchbook + Smarkets) Nesine kısaltma kullandığında
     _match() eşitlik bozucusunda birbirini iptal etmemeli.
   - Kulüp kısaltmaları, noktalı ekler (F.C., A.S.D.), güvenli kuruluş yılları, Türkçe ülke adları
     ve tek harfli baş harf kısaltmaları çok-kulüplü şehir kalkanlarını zayıflatmadan eşleşmeli.
2. fetch_global_odds: keep-alive session havuzu, dalgalı Smarkets çekimi ve 15 sn sezon arşivi eşiği.
3. tekli_liste: güncel nesine_global.json varken 9 dakikalık analyze_day() baştan çalışmamalı;
   references.json daha yeniyse analyze_day() yeniden çalışmalı.
4. mac_web_arastirma: --not-uret ve --not-oku doğrulanmış arastirma/ortak/ kayıtlarını yansıtmalı.
5. ortak_arastirma --liste: BrokenPipeError (| head) iz bırakmadan temiz çıkış 0 vermeli.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import sys
from argparse import Namespace
from pathlib import Path
from types import SimpleNamespace

import pytest
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

import fetch_global_odds as fgo
import mac_web_arastirma as mwa
import nesine_global as ng
import nesine_kupon as nk
import ortak_arastirma as oa_cli
import tekli_liste as tl
from quantfoot.data import ortak_arastirma as ORT
from quantfoot.data.nesine import NesineEvent
from quantfoot.data.oddsmath import _norm_team, _team_sim, is_initial_abbreviation

KO = dt.datetime(2026, 12, 5, 17, 30, tzinfo=dt.timezone.utc)


def _ev(home: str, away: str, code: int = 1001, minutes: int = 0) -> NesineEvent:
    return NesineEvent(code, home, away, KO + dt.timedelta(minutes=minutes), 1, [])


def _ref(home: str, away: str, source: str = "Matchbook (borsa)", league=None, minutes: int = 0) -> dict:
    return {
        "home": home,
        "away": away,
        "kickoff": KO + dt.timedelta(minutes=minutes),
        "source": source,
        "league": league,
        "x12": [2.10, 3.40, 3.60],
    }


def test_match_tiebreaker_keeps_dual_exchange_agreement_with_abbreviated_nesine_name():
    e = _ev("Villarreal", "R. Sociedad")
    mb = _ref("Villarreal", "Real Sociedad", source="Matchbook (borsa)", league=None)
    sm = _ref("Villarreal", "Real Sociedad", source="Smarkets (borsa)", league="41842975")
    hit, score = ng._match(e, [mb, sm], league="İspanya La Liga")
    assert hit is not None
    assert hit is ng._match(e, [sm, mb], league="İspanya La Liga")[0]
    assert score >= 0.85


def test_match_tiebreaker_still_rejects_same_book_duplicates_and_named_league_conflict():
    e = _ev("Villarreal", "R. Sociedad")
    dup1 = _ref("Villarreal", "Real Sociedad", source="Matchbook (borsa)")
    dup2 = _ref("Villarreal", "Real Sociedad", source="Matchbook (borsa)")
    assert ng._match(e, [dup1, dup2])[0] is None

    l1 = _ref("Villarreal", "Real Sociedad", source="Matchbook (borsa)", league="La Liga")
    l2 = _ref("Villarreal", "Real Sociedad", source="Smarkets (borsa)", league="Friendly")
    assert ng._match(e, [l1, l2])[0] is None


@pytest.mark.parametrize("nes_h,nes_a,ref_h,ref_a", [
    ("B. Leverkusen", "M'gladbach", "Bayer 04 Leverkusen", "Borussia Mönchengladbach"),
    ("E. Frankfurt", "Werder Bremen", "Eintracht Frankfurt", "Werder Bremen"),
    ("Frosinone", "Inter", "Frosinone", "Internazionale"),
    ("Nottingham F.", "Brighton", "Nottingham Forest", "Brighton & Hove Albion"),
    ("AC Monza", "Como 1907", "Monza", "Como"),
    ("Vallecano", "Levante", "Rayo Vallecano", "Levante UD"),
    ("Nürnberg", "Bochum", "1. FC Nürnberg", "VfL Bochum"),
    ("Başakşehir", "Fenerbahçe", "Istanbul Basaksehir FK", "Fenerbahçe SK"),
    ("S. Rotterdam", "NEC Nijmegen", "Sparta Rotterdam", "NEC"),
    ("MSK Zilina", "S. Trnava", "MŠK Žilina", "Spartak Trnava"),
    ("Forli", "Spezia", "Forlì F.C.", "Spezia"),
    ("Hollanda (K)", "Slovenya (K)", "Netherlands Women", "Slovenia Women"),
])
def test_sharp_fixture_matching_recovers_legitimate_aliases_and_abbreviations(nes_h, nes_a, ref_h, ref_a):
    e = _ev(nes_h, nes_a)
    r = _ref(ref_h, ref_a)
    hit, score = ng._match(e, [r])
    assert hit is r and score >= 0.85


@pytest.mark.parametrize("nes_h,nes_a,bad_h,bad_a", [
    ("Austin FC", "Los Angeles FC", "Austin FC", "Los Angeles Galaxy"),
    ("Manchester City", "Arsenal", "Manchester United", "Arsenal"),
    ("Real Madrid", "Sevilla", "Atletico Madrid", "Sevilla"),
    ("PSV", "Ajax", "FC Eindhoven", "Ajax"),
    ("Frankfurt 1899", "Mainz 05", "Eintracht Frankfurt", "Mainz 05"),
    ("Hollanda (K)", "Slovenya (K)", "Netherlands", "Slovenia"),
    ("Arsenal", "Chelsea", "Arsenal U21", "Chelsea U21"),
])
def test_anti_false_match_guards_remain_strict(nes_h, nes_a, bad_h, bad_a):
    e = _ev(nes_h, nes_a)
    bad = _ref(bad_h, bad_a)
    assert ng._match(e, [bad])[0] is None


def test_initial_abbreviation_guard():
    assert is_initial_abbreviation(_norm_team("S. Trnava"), _norm_team("Spartak Trnava")) is True
    assert is_initial_abbreviation(_norm_team("Los Angeles FC"), _norm_team("Los Angeles Galaxy")) is False
    assert is_initial_abbreviation(_norm_team("R. Madrid"), _norm_team("Real Madrid")) is False
    assert _team_sim("Real Madrid", "Atletico Madrid") == 0.0


def test_fetch_global_odds_uses_pooled_session_and_15s_season_history_threshold(tmp_path, monkeypatch):
    assert isinstance(fgo._HTTP_SESSION, requests.Session)
    csv_body = b"Date,HomeTeam,AwayTeam,FTHG,FTAG\n05/12/2026,Arsenal,Chelsea,2,1\n"
    monkeypatch.setattr(
        fgo,
        "_get",
        lambda url, **kw: SimpleNamespace(status_code=200, content=csv_body),
    )
    monkeypatch.setattr(fgo, "_time_left", lambda: 25.0)
    saved = fgo.fetch_season_history(season="2627", divisions=("E0",), out_dir=tmp_path)
    assert saved == 1
    assert (tmp_path / "season_2627" / "E0.csv").exists()

    monkeypatch.setattr(fgo, "_time_left", lambda: 10.0)
    saved_low = fgo.fetch_season_history(season="2627", divisions=("E1",), out_dir=tmp_path)
    assert saved_low == 0


def test_smarkets_skips_contracts_when_quotes_have_no_two_sided_book(monkeypatch):
    calls: list[str] = []
    ko = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=2)).strftime("%Y-%m-%dT%H:%M:%SZ")

    def fake_get(url: str, **params):
        calls.append(url)
        if "/events/" in url and "/markets/" not in url:
            if not params.get("start_datetime_min"):
                return SimpleNamespace(status_code=200, json=lambda: {"events": []})
            return SimpleNamespace(
                status_code=200,
                json=lambda: {"events": [{"id": "10", "name": "Alpha vs Beta", "start_datetime": ko, "parent_id": "1"}]},
            )
        if "/events/" in url and "/markets/" in url:
            return SimpleNamespace(
                status_code=200,
                json=lambda: {
                    "markets": [
                        {"id": "100", "event_id": "10", "name": "Full-time result", "market_type": {"name": "WINNER_3_WAY"}},
                    ]
                },
            )
        if "/quotes/" in url:
            return SimpleNamespace(status_code=200, json=lambda: {"c1": {"bids": [], "offers": []}})
        if "/contracts/" in url:
            raise AssertionError("contracts/ should be skipped when quotes have no two-sided book")
        return SimpleNamespace(status_code=404, json=lambda: {})

    monkeypatch.setattr(fgo, "_get", fake_get)
    monkeypatch.setattr(fgo, "_time_left", lambda: 500.0)
    refs = fgo.smarkets(window_hours=4)
    assert refs == []
    assert any("/quotes/" in u for u in calls)
    assert not any("/contracts/" in u for u in calls)


def test_tekli_liste_reuses_fresh_cached_nesine_global_and_refetches_if_older_than_refs(tmp_path, monkeypatch):
    date = "2026-12-05"
    area = tmp_path / "ai"
    day_dir = area / date
    day_dir.mkdir(parents=True)
    refs = tmp_path / "references.json"
    refs.write_text("{}", encoding="utf-8")
    snap = day_dir / "nesine_global.json"
    now = dt.datetime.now(nk.TSI)
    ko = (now + dt.timedelta(hours=2)).isoformat()
    sample_matches = [
        {
            "code": 100,
            "home": "Alpha",
            "away": "Beta",
            "league": "Premier League",
            "kickoff_iso": ko,
            "status": "fiyatlandı",
            "price_tier": "keskin",
            "reference": "Smarkets (borsa)",
            "ref_fetched_utc": now.astimezone(dt.timezone.utc).isoformat(),
            "selections": [],
        }
    ]
    snap.write_text(json.dumps({"matches": sample_matches}), encoding="utf-8")
    # Make snapshot newer than references.json
    t_now = dt.datetime.now().timestamp()
    os.utime(refs, (t_now - 60, t_now - 60))
    os.utime(snap, (t_now, t_now))

    monkeypatch.setattr(nk, "AI_AREA", area)
    monkeypatch.setattr(ng, "GLOBAL_FILE", refs)
    called = {"analyze": 0}

    def fake_analyze(*a, **kw):
        called["analyze"] += 1
        return sample_matches, {}, []

    monkeypatch.setattr(ng, "analyze_day", fake_analyze)
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: ({}, {}))

    out = tl.run(date, 1.50, 5, live_odds=False)
    assert out is not None and out.exists()
    assert called["analyze"] == 0  # reused cached nesine_global.json

    # Now make references.json newer than nesine_global.json -> must re-run analyze_day
    os.utime(refs, (t_now + 60, t_now + 60))
    tl.run(date, 1.50, 5, live_odds=False)
    assert called["analyze"] == 1


def test_not_uret_and_not_oku_reflect_verified_ortak_arastirma(tmp_path, monkeypatch, capsys):
    day = "2026-12-05"
    ortak_root = tmp_path / "ortak"
    notes_root = tmp_path / "arastirma"
    match = {
        "code": 9001,
        "home": "Alpha",
        "away": "Beta",
        "league": "Test Lig",
        "kickoff_iso": "2026-12-05T20:00:00+03:00",
        "status": "fiyatlandı",
        "price_tier": "keskin",
        "selections": [{"fair_prob": 0.75, "odds": 1.40, "name": "MS 1"}],
    }
    src = tmp_path / "nesine_global.json"
    src.write_text(json.dumps({"date": day, "matches": [match]}), encoding="utf-8")

    # Write a verified 'tam' ortak_arastirma document
    ts = "2026-12-05T12:00:00+03:00"
    doc = {
        "surum": 1,
        "tarih": day,
        "ai": "geminitahmin",
        "olusturma_zamani": ts,
        "mac": {"nesine_kodu": 9001, "ev": "Alpha", "deplasman": "Beta", "kickoff_iso": match["kickoff_iso"], "lig": "Test Lig"},
        "olgular": [
            {
                "alan": "eksik_oyuncu",
                "takim": "ev",
                "deger": {"oyuncu": "Ali Veli", "durum": "oynamiyor", "onem": 2, "neden": "sakat"},
                "kaynak_url": "https://example.com/haber",
                "alinti": "Ali Veli sakatligi nedeniyle bu hafta kadroda yer almayacak.",
                "erisim_zamani": ts,
            }
        ],
        "bulunamayan_alanlar": ["supheli_oyuncu", "kaleci_durumu", "tahmini_ilk11", "avrupa_kupa_yuku"],
    }
    monkeypatch.setenv("QUANTFOOT_ORTAK_ARASTIRMA", str(ortak_root))
    ORT.write_own(doc, root=ortak_root, environ={"QUANTFOOT_AI": "geminitahmin"})
    page = "x " * 250 + "Ali Veli sakatligi nedeniyle bu hafta kadroda yer almayacak."
    ORT.run_verification(day, root=ortak_root, online=True, fetch=lambda u: (200, page), now=dt.datetime.fromisoformat(ts))

    monkeypatch.setattr(mwa, "_collect_web", lambda ms, d, verbose=True: {"islenen": 0})
    mwa.cmd_not_uret(
        Namespace(
            tarih=day, girdi=str(src), mac=["9001"], bulten=False, lig=None,
            en_fazla=20, tum_maclar=False, not_klasoru=str(notes_root),
        )
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["arastirilan"] == 1
    assert payload["bos_kabuk"] == 0
    assert payload["notlar"][0]["arastirildi"] is True


def test_ortak_arastirma_cli_handles_broken_pipe_cleanly(monkeypatch):
    def _raise_pipe(_a):
        raise BrokenPipeError()

    monkeypatch.setattr(oa_cli, "cmd_liste", _raise_pipe)
    with pytest.raises(SystemExit) as exc:
        oa_cli.main(["--tarih", "2026-12-05", "--liste"])
    assert exc.value.code == 0
