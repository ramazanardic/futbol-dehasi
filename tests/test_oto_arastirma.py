"""Otomatik ön araştırma ve kadro risk kapısı birim testleri."""

from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import gunun_maclari as G  # noqa: E402
from quantfoot.data import oto_arastirma as OA  # noqa: E402


def _make_archive(tmp_path: Path) -> Path:
    data_dir = tmp_path / "data"
    data_dir.mkdir(parents=True)
    rows = []
    teams = ["Arsenal", "Chelsea", "Liverpool", "Everton", "Fulham", "Brentford"]
    day0 = dt.date(2026, 8, 15)
    for i in range(30):
        d = day0 + dt.timedelta(days=3 * i)
        h = teams[i % len(teams)]
        a = teams[(i + 1) % len(teams)]
        rows.append({
            "MatchDate": d.isoformat(), "Division": "E0", "HomeTeam": h, "AwayTeam": a,
            "FTHome": 2, "FTAway": 1, "FTResult": "H",
            "HomeShots": 15, "AwayShots": 8, "HomeTarget": 6, "AwayTarget": 3,
            "HomeCorners": 6, "AwayCorners": 4, "HomeYellow": 2, "AwayYellow": 2, "HomeRed": 0, "AwayRed": 0,
        })
    # Gelecek tarihli maç (sızıntı olmamalı!)
    rows.append({
        "MatchDate": "2026-12-15", "Division": "E0", "HomeTeam": "Arsenal", "AwayTeam": "Chelsea",
        "FTHome": 9, "FTAway": 9, "FTResult": "D",
        "HomeShots": 30, "AwayShots": 30, "HomeTarget": 15, "AwayTarget": 15,
        "HomeCorners": 12, "AwayCorners": 12, "HomeYellow": 5, "AwayYellow": 5, "HomeRed": 0, "AwayRed": 0,
    })
    pd.DataFrame(rows).to_csv(data_dir / "matches.csv", index=False)
    return data_dir


def test_build_auto_research_fills_verified_fields_without_future_leakage(tmp_path):
    data_dir = _make_archive(tmp_path)
    day = dt.date(2026, 12, 12)
    now = dt.datetime(2026, 12, 12, 10, 0, tzinfo=dt.timezone.utc)
    m = SimpleNamespace(
        key="1800-arsenal-chelsea", home="Arsenal", away="Chelsea", league="E0",
        korner_kart={"Beklenen korner": 10.2},
        eksikler={"ev": {"kaynak": "FPL", "liste": ["Saka [TOP_SCORER] – sakat"], "kritik": True}},
    )
    auto, kadro = OA.build_auto_research([m], day, now, data_root=data_dir, allow_network=False)
    rec = auto[m.key]
    ar = rec["arastirma"]
    assert "Arsenal son" in ar["form"] and "9-9" not in ar["form"]
    assert "iç saha" in ar["ic_dis"] and "deplasman" in ar["ic_dis"]
    assert "E0 (" in ar["lig_durumu"] and "E0 (" in ar["lig_istatistik"]
    assert "Arsenal" in ar["aralarindaki"] and "9-9" not in ar["aralarindaki"]
    assert "Şut vekili" in ar["gol_beklentisi"] and "10.2" in ar["gol_beklentisi"]
    assert "son maç" in ar["fikstur"]
    assert "Saka" in ar["sakat_cezali"]
    assert "hakem" not in ar  # uydurma yok
    assert rec["kaynaklar"]
    assert "rest_days" in kadro[m.key]["teams"]["home"]


def test_unpriced_first_engine_probs_produce_valid_distribution(tmp_path):
    data_dir = _make_archive(tmp_path)
    day = dt.date(2026, 12, 12)
    df = OA.load_archive_history(data_dir, before_day=day, min_year=2021)
    probs = OA.unpriced_first_engine_probs("Arsenal", "Chelsea", "E0", day, df, {"Arsenal": 1950.0, "Chelsea": 1820.0})
    assert probs is not None
    assert abs(probs["MS 1"] + probs["MS X"] + probs["MS 2"] - 1.0) < 1e-6
    assert 0.0 < probs["2.5 Üst"] < 1.0 and 0.0 < probs["KG Var"] < 1.0


def test_st_oto_arastirma_preserves_existing_values(tmp_path, monkeypatch):
    ref_path = tmp_path / "references.json"
    ref_path.write_text(json.dumps({
        "generated_utc": "2026-12-12T09:30:00+00:00",
        "references": [{
            "home": "Arsenal", "away": "Chelsea", "kickoff_utc": "2026-12-12T15:00:00+00:00",
            "source": "Pinnacle (TheOddsAPI)", "league": "E0",
            "x12": [1.80, 3.80, 4.40], "ou": [2.5, [1.85, 2.00]],
            "fetched_utc": "2026-12-12T09:30:00+00:00",
        }],
    }), encoding="utf-8")
    out_dir = tmp_path / "out"
    out_dir.mkdir()
    args = G.build_parser().parse_args(["--referans", str(ref_path), "--git-yok", "--cikti", str(out_dir)])
    ctx = G.Ctx(args=args, now=dt.datetime(2026, 12, 12, 10, 0, tzinfo=dt.timezone.utc), day=dt.date(2026, 12, 12))
    G.st_mac_listesi(ctx)
    tpl = G.research_template(ctx)
    tpl["maclar"][0]["arastirma"]["form"] = "Kullanıcı özel formu"
    (out_dir / "arastirma.json").write_text(json.dumps(tpl, ensure_ascii=False), encoding="utf-8")

    monkeypatch.setattr(
        "quantfoot.data.oto_arastirma.build_auto_research",
        lambda *a, **k: (
            {ctx.matches[0].key: {"arastirma": {"form": "OTOMATİK FORM", "fikstur": "3 gün önce maç"},
                                  "kaynaklar": ["Test kaynağı"]}},
            {ctx.matches[0].key: {"tm_absences": {}, "teams": {}}},
        ),
    )
    note = G.st_oto_arastirma(ctx)
    assert "1 başlık otomatik dolduruldu" in note
    saved = json.loads((out_dir / "arastirma.json").read_text(encoding="utf-8"))
    assert saved["maclar"][0]["arastirma"]["form"] == "Kullanıcı özel formu"
    assert saved["maclar"][0]["arastirma"]["fikstur"] == "3 gün önce maç"


def test_resolve_teams_blocks_cross_country_false_matches():
    rows = [
        {"MatchDate": pd.Timestamp("2026-10-01"), "Division": "I1", "HomeTeam": "Parma", "AwayTeam": "Verona"},
        {"MatchDate": pd.Timestamp("2026-10-02"), "Division": "E0", "HomeTeam": "Tottenham", "AwayTeam": "Arsenal"},
        {"MatchDate": pd.Timestamp("2026-10-03"), "Division": "E1", "HomeTeam": "Hull", "AwayTeam": "Leeds"},
        {"MatchDate": pd.Timestamp("2026-10-04"), "Division": "G1", "HomeTeam": "Kifisia", "AwayTeam": "OFI Crete"},
    ]
    df = pd.DataFrame(rows)
    # Endonezya'dan Arema -> İtalya'dan Parma'ya bağlanmamalı (ne lig=None iken ne nesine_league ile)
    assert OA._resolve_teams(df, "PSIM Yogyakarta", "Arema", None) == (None, None, None)
    assert OA._resolve_teams(df, "Parma", "Arsenal", None) == (None, None, None)
    assert OA._resolve_teams(df, "Parma", "Verona", None, nesine_league="Endonezya 1. Lig") == (None, None, "IDN")
    # Aynı ülke havuzu (E0 + E1 İngiltere kupa maçı) ve aynı lig eşleşmeleri çalışmalı
    assert OA._resolve_teams(df, "Hull City", "Tottenham", "E0") == ("Hull", "Tottenham", "E0")
    assert OA._resolve_teams(df, "Kifisia FC", "OFI Crete", None) == ("Kifisia", "OFI Crete", "G1")


def test_common_score_archive_is_shared_without_treating_sample_as_full_season(tmp_path, monkeypatch):
    from quantfoot.data import engine_archive

    root = _make_archive(tmp_path)
    dates = pd.date_range("2026-11-20", periods=6)
    youth = pd.DataFrame({
        "MatchDate": dates, "Division": "verified/pt.u23",
        "HomeTeam": "Benfica U23", "AwayTeam": "Estoril U23", "FTHome": 2, "FTAway": 1,
    })
    monkeypatch.setattr(engine_archive, "history", lambda *_: {"verified/pt.u23": youth})
    fixture = G.Match("Benfica U23", "Estoril U23", "2026-12-15T15:00:00Z", None, "Nesine", [], None,
                      nesine_lig="Portekiz U23 Next Gen Ligi")
    now = dt.datetime(2026, 12, 15, 10, tzinfo=dt.timezone.utc)
    archive, kadro = OA.build_auto_research([fixture], now.date(), now, data_root=root, allow_network=False)
    note = archive[fixture.key]
    assert note["arastirma"]["form"].startswith("Arşivdeki sonuç örneği")
    assert "lig_durumu" not in note["arastirma"] and "fikstur" not in note["arastirma"]
    assert "doğrulanmadı" not in note["arastirma"]["form"] and "veri" not in note["arastirma"]["form"]
    assert not kadro[fixture.key]["teams"]
