"""AI web-research integration, unlimited note generation, and API-Football prioritization tests."""

from __future__ import annotations

import datetime as dt
import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from quantfoot.data import arastirma_notu as AN  # noqa: E402
from quantfoot.data import free_absences as FA  # noqa: E402

TWO_SOURCES = [{"url": "https://example.com/preview", "baslik": "Preview"},
               {"url": "https://www.club-news.org/team-news", "baslik": "Team news"}]


def _mid_global_match(code: int = 99001, day: str = "2026-12-05") -> dict:
    ko = (dt.datetime.now(dt.timezone(dt.timedelta(hours=3))) + dt.timedelta(hours=4)).isoformat(timespec="seconds")
    now_utc = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    return {
        "code": code,
        "home": "Alpha FC",
        "away": "Beta United",
        "league": "İngiltere Championship",
        "kickoff": ko[:16].replace("T", " "),
        "kickoff_iso": ko,
        "status": "fiyatlandı",
        "price_tier": "global_buro",
        "reference": "OddsMath (Marathonbet)",
        "ref_fetched_utc": now_utc,
        "mu_home": 2.1,
        "mu_away": 1.6,
        "fair_1x2": [0.50, 0.27, 0.23],
        "research": {"teams": {}, "flags": [], "motivation": {}},
        "selections": [
            {
                "key": "2.5 Üst",
                "name": "2.5 Üst",
                "market": "2,5 Gol Alt/Üst",
                "selection": "2,5 Üst",
                "fair_prob": 0.74,
                "fair_odds": 1 / 0.74,
                "odds": 1.50,
                "ev": 0.74 * 1.50 - 1,
                "direct": True,
                "mbs": 1,
                "ref_fetched_utc": now_utc,
            }
        ],
    }


def test_ai_researched_note_enables_mid_global_in_gunluk_analiz_and_respects_veto():
    ga = importlib.import_module("gunluk_analiz")
    m = _mid_global_match()
    empty_shell = AN.empty_note("2026-12-05", 99001, "Alpha FC", "Beta United", m["kickoff_iso"], m["league"])

    pick_no_note, why_no_note = ga.best_pick(m, note=empty_shell)
    assert pick_no_note is None
    assert "araştırma eksik" in why_no_note

    researched = AN.merge_patch(
        empty_shell,
        {
            "takimlar": {
                "ev": {"kesin_eksik": [{"oyuncu": "John Doe", "rol": "GK", "onem": 3, "neden": "sakat"}]},
            },
            "hakem": {"ad": "Ref Name", "kaynak": "web"},
            "kaynaklar": TWO_SOURCES,
            "bacak_kararlari": [{"secim": "2.5 Üst", "karar": "onay", "gerekce": "hücumlar tam"}],
        },
        who="antigravity",
    )
    m2 = _mid_global_match()
    pick_ok, why_ok = ga.best_pick(m2, note=researched)
    assert pick_ok is not None and pick_ok["name"] == "2.5 Üst"
    assert "araştırmalı" in why_ok
    assert m2["research"]["ai_absences"]["home"]["gk1_out"] is True
    assert m2["research"]["referee"] == "Ref Name"

    vetoed = AN.merge_patch(
        researched,
        {"bacak_kararlari": [{"secim": "2.5 Üst", "karar": "veto", "gerekce": "kilit forvet sakat"}]},
        who="antigravity",
    )
    m3 = _mid_global_match()
    pick_vetoed, _ = ga.best_pick(m3, note=vetoed)
    assert pick_vetoed is None


def test_ai_researched_note_enables_mid_global_in_nesine_kupon():
    nk = importlib.import_module("nesine_kupon")
    m = _mid_global_match()
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
    empty_shell = AN.empty_note("2026-12-05", 99001, "Alpha FC", "Beta United", m["kickoff_iso"], m["league"])

    pools_empty = nk.candidates(
        [m], now, 1.20, 0.62, False, allow_mid_researched=True,
        notes={"99001": empty_shell}, calibration={}, market_calibration={}, keep_all=True,
    )
    assert pools_empty == []

    researched = AN.merge_patch(
        empty_shell,
        {
            "kaynaklar": TWO_SOURCES,
            "bacak_kararlari": [{"secim": "2.5 Üst", "karar": "onay", "gerekce": "internet araştırması temiz"}],
        },
        who="antigravity",
    )
    m2 = _mid_global_match()
    pools_ok = nk.candidates(
        [m2], now, 1.20, 0.62, False, allow_mid_researched=True,
        notes={"99001": researched}, calibration={}, market_calibration={}, keep_all=True,
    )
    assert len(pools_ok) == 1
    assert pools_ok[0][0]["name"] == "2.5 Üst"


def test_mac_web_arastirma_tum_maclar_unlimited_and_priority_ordered(tmp_path, monkeypatch, capsys):
    mwa = importlib.import_module("mac_web_arastirma")
    matches = [
        {"code": 1, "home": "H1", "away": "A1", "league": "L1", "kickoff": "2026-12-05 18:00",
         "kickoff_iso": "2026-12-05T18:00:00+03:00", "status": "fiyatlandı", "price_tier": "dusuk_guven",
         "research": {"web": {"tarih": "2026-12-05", "takimlar": {}, "haber": [], "bilinmiyor": []}}},
        {"code": 2, "home": "H2", "away": "A2", "league": "L2", "kickoff": "2026-12-05 20:00",
         "kickoff_iso": "2026-12-05T20:00:00+03:00", "status": "fiyatlandı", "price_tier": "keskin",
         "research": {"web": {"tarih": "2026-12-05", "takimlar": {}, "haber": [], "bilinmiyor": []}}},
        {"code": 3, "home": "H3", "away": "A3", "league": "L3", "kickoff": "2026-12-05 19:00",
         "kickoff_iso": "2026-12-05T19:00:00+03:00", "status": "özel bahis (maç değil) — fiyatlanmadı",
         "price_tier": "ozel_bahis"},
    ]
    girdi = tmp_path / "nesine_global.json"
    girdi.write_text(json.dumps({"matches": matches}), encoding="utf-8")
    not_dir = tmp_path / "arastirma"
    monkeypatch.setattr(
        sys, "argv",
        ["mac_web_arastirma.py", "--tarih", "2026-12-05", "--not-uret", "--tum-maclar", "--en-fazla", "0",
         "--girdi", str(girdi), "--not-klasoru", str(not_dir)],
    )
    mwa.main()
    out = json.loads(capsys.readouterr().out)
    assert [r["kod"] for r in out["notlar"]] == [2, 1]


def test_fetch_candidate_lineups_prioritizes_sharp_before_unpriced(tmp_path, monkeypatch):
    now = dt.datetime.fromisoformat("2026-12-05T15:00:00+03:00")
    early_unpriced = {
        "code": 10, "home": "Early FC", "away": "Other FC",
        "kickoff_iso": "2026-12-05T15:30:00+03:00", "price_tier": "dusuk_guven", "selections": [],
    }
    later_sharp = {
        "code": 20, "home": "Sharp Home", "away": "Sharp Away",
        "kickoff_iso": "2026-12-05T16:00:00+03:00", "price_tier": "keskin",
        "selections": [{"fair_prob": 0.72}],
    }
    fixtures = [
        {"id": 100, "kickoff": "2026-12-05T15:30:00+03:00", "home": "Early FC", "away": "Other FC"},
        {"id": 200, "kickoff": "2026-12-05T16:00:00+03:00", "home": "Sharp Home", "away": "Sharp Away"},
    ]
    seen_fids = []

    def fake_fetch(fid, **_kwargs):
        seen_fids.append(fid)
        return {"Sharp Home": {"lineup_confirmed": True}, "Sharp Away": {"lineup_confirmed": True}}

    monkeypatch.setattr(FA, "fetch_af_lineups", fake_fetch)
    got = FA.fetch_candidate_lineups([early_unpriced, later_sharp], now=now, max_fetch=1, fixtures=fixtures, cache_dir=tmp_path)
    assert seen_fids == [200]
    assert 20 in got


def test_derived_ev_floor_and_prioritized_checklist():
    ga = importlib.import_module("gunluk_analiz")
    m = {
        "status": "fiyatlandı",
        "reference": "Pinnacle",
        "league": "İngiltere Premier Lig",
        "selections": [
            {"name": "Deplasman 0.5 Üst", "market": "Dep", "selection": "0.5 Üst", "fair_prob": 0.68, "odds": 1.25, "ev": -0.15, "direct": False},
        ],
    }
    assert ga.best_pick(m)[0] is None

    n_low = AN.empty_note("2026-12-05", 1, "Low H", "Low A", "2026-12-05T15:00:00+03:00", "L1")
    n_sharp = AN.empty_note("2026-12-05", 2, "Sharp H", "Sharp A", "2026-12-05T19:00:00+03:00", "L2")
    summ = AN.research_summary(
        {"1": n_low, "2": n_sharp},
        matches=[{"code": 1, "price_tier": "dusuk_guven"}, {"code": 2, "price_tier": "keskin"}],
    )
    assert [r["kod"] for r in summ["bos_notlar"]] == ["2", "1"]
    md = AN.checklist_markdown("2026-12-05", summ)
    assert "Öncelikli boş kabuklar" in md
    assert md.index("Sharp H") < md.index("Low H")


def test_positional_cluster_penalty_and_diagnosis_shield(monkeypatch):
    """Live behaviour (only when the switch is on): non-linear xG shift and a coupon shield."""
    from quantfoot import settings
    from quantfoot.markets.lineup_xg import compute_lineup_shock
    from quantfoot.markets.market_diagnosis import diagnose_selection

    monkeypatch.setattr(settings, "CLUSTER_PENALTY_LIVE", True)
    s2 = compute_lineup_shock(1.4, 1.2, home_def_cluster_out=2, news_fresher_than_odds=True, max_shift=0.20)
    s4 = compute_lineup_shock(1.4, 1.2, home_def_cluster_out=4, news_fresher_than_odds=True, max_shift=0.20)
    assert s2.away_multiplier > 1.03
    assert s4.away_multiplier - s2.away_multiplier > s2.away_multiplier - 1.0  # non-linear exponential growth

    diag_alt = diagnose_selection(
        "3.5 Alt",
        0.72,
        {"reference": "Pinnacle", "league": "İngiltere Premier Lig", "home_def_cluster_out": 3},
        for_coupon=True,
    )
    assert not diag_alt.ok
    assert any("yığılması" in r for r in diag_alt.reasons)


def test_positional_cluster_penalty_is_shadow_only_by_default():
    """Unmeasured rule: computed and recorded, but never changes xG, probability or the coupon decision."""
    from quantfoot import settings
    from quantfoot.markets.lineup_xg import compute_lineup_shock
    from quantfoot.markets.market_diagnosis import diagnose_selection

    assert settings.CLUSTER_PENALTY_LIVE is False
    base = compute_lineup_shock(1.4, 1.2, news_fresher_than_odds=True, max_shift=0.20)
    shadow = compute_lineup_shock(1.4, 1.2, home_def_cluster_out=3, home_mid_cluster_out=2,
                                  news_fresher_than_odds=True, max_shift=0.20)
    assert (shadow.mu_home_adj, shadow.mu_away_adj, shadow.applied, shadow.flags) == (
        base.mu_home_adj, base.mu_away_adj, base.applied, base.flags
    )
    assert shadow.shadow_away_mult > 1.03 and shadow.shadow_flags
    assert all("gölge" in f for f in shadow.shadow_flags)

    ctx = {"reference": "Pinnacle", "league": "İngiltere Premier Lig"}
    plain = diagnose_selection("3.5 Alt", 0.72, ctx, for_coupon=True)
    diag = diagnose_selection("3.5 Alt", 0.72, {**ctx, "home_def_cluster_out": 3, "away_mid_cluster_out": 2},
                              for_coupon=True)
    assert (diag.ok, diag.p_adj, diag.reasons) == (plain.ok, plain.p_adj, plain.reasons)
    assert diag.shadow_p_penalty == 0.065
    assert len(diag.shadow_reasons) == 2


def test_fotmob_never_touches_network_and_t60_remains(tmp_path):
    from quantfoot.data.fotmob import FotMob
    from quantfoot.data.match_dossier import CachedHttp

    calls = []

    def fake_fetch(url, params, headers):
        calls.append(url)
        return 401, {"error": "unauthorized"}

    fm = FotMob(CachedHttp(tmp_path, fetch=fake_fetch), delay_s=0.0)
    assert fm.matches_on(dt.date(2026, 12, 5)) is None
    assert fm.details(12345) is None
    assert calls == []  # old switches never reach the network

    gt = importlib.import_module("gunluk_tahmin")
    assert gt.main(["--tarih", "2026-12-05", "--ai", "antigravitytahmin", "--t60", "--kuru"]) == 0


def _researched(note, sources):
    return AN.merge_patch(note, {"kaynaklar": sources,
                                 "bacak_kararlari": [{"secim": "2.5 Üst", "karar": "onay", "gerekce": "temiz"}]},
                          who="antigravity")


def test_unsourced_single_site_or_auto_sources_do_not_open_mid_global_gate():
    nk = importlib.import_module("nesine_kupon")
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
    m = _mid_global_match()
    shell = AN.empty_note("2026-12-05", 99001, "Alpha FC", "Beta United", m["kickoff_iso"], m["league"])
    auto = [{"url": "https://example.com/a", "not": AN.AUTO_SOURCE_NOTE},
            {"url": "https://other.com/b", "not": AN.AUTO_SOURCE_NOTE}]
    fotmob_pair = [{"url": "https://www.fotmob.com/matches/1"},
                   {"url": "https://example.com/a"}]
    for sources in ([], [{"url": "https://example.com/a"}],
                    [{"url": "https://example.com/a"}, {"url": "https://www.example.com/b"}],
                    [{"url": "https://example.com/a"}, {"url": "ftp://other.com/b"}], auto, fotmob_pair):
        note = _researched(shell, sources)
        m2 = _mid_global_match()
        assert not AN.has_full_research(m2, note), sources
        pools = nk.candidates([m2], now, 1.20, 0.62, False, allow_mid_researched=True,
                              notes={"99001": note}, calibration={}, market_calibration={}, keep_all=True)
        assert pools == [], sources
        assert m2["research"].get("ai_note_unsourced") is True
        assert not m2["research"].get("ai_note_researched")


def test_stale_or_post_kickoff_note_does_not_open_gate():
    m = _mid_global_match()
    shell = AN.empty_note("2026-12-05", 99001, "Alpha FC", "Beta United", m["kickoff_iso"], m["league"])
    note = _researched(shell, TWO_SOURCES)
    assert AN.is_sourced_research(note, m)
    ko = dt.datetime.fromisoformat(m["kickoff_iso"])
    for written in (ko - dt.timedelta(hours=49), ko + dt.timedelta(minutes=1)):
        stale = {**note, "guncelleme": written.isoformat()}
        assert not AN.is_sourced_research(stale, m)
        assert not AN.has_full_research(_mid_global_match(), stale)
    assert not AN.is_sourced_research({**note, "guncelleme": "dün"}, m)


def test_defender_onem3_not_flagged_as_top_scorer_out():
    m = _mid_global_match()
    shell = AN.empty_note("2026-12-05", 99001, "Alpha FC", "Beta United", m["kickoff_iso"], m["league"])
    note = AN.merge_patch(
        shell,
        {
            "takimlar": {
                "ev": {"kesin_eksik": [{"oyuncu": "Virgil CB", "rol": "CB", "onem": 3, "neden": "diz sakatlığı"}]},
                "dep": {"kesin_eksik": [{"oyuncu": "Star FW", "rol": "ST", "onem": 3, "neden": "kas sakatlığı"}]},
            },
            "kaynaklar": TWO_SOURCES,
        },
        who="antigravity",
    )
    assert AN.apply_note_to_match(m, note) is True
    assert m["research"]["ai_absences"]["home"]["def_core_out"] == 1
    assert m["research"]["ai_absences"]["home"]["top_scorer_out"] is False
    assert m["research"]["ai_absences"]["away"]["att_core_out"] == 1
    assert m["research"]["ai_absences"]["away"]["top_scorer_out"] is True
