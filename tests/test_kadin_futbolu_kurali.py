"""Projedeki tek sabit kural: kadın futbolu hiçbir zaman tahmin edilmez ve incelenmez.

Bu testler filtrenin her veri girişinde çalıştığını ve depodaki verinin temiz kaldığını denetler.
"""
from __future__ import annotations

import gzip
import json
from pathlib import Path

import pandas as pd
import pytest

from quantfoot.data import espn_istatistik as ei
from quantfoot.data import xg_arsiv
from quantfoot.data.fixture_scope import excluded, kadin_disi, kadin_maskesi
from quantfoot.data.loader import load_matches

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def test_maske_lig_takim_ve_bayraklari_yakalar():
    df = pd.DataFrame({
        "Division": ["E0", "Liga F", "E0", "E0", "E0", "eng.w.1", "E0"],
        "HomeTeam": ["Arsenal", "Barcelona", "Chelsea (K)", "Arsenal W", "Wolves", "Arsenal", "Everton"],
        "AwayTeam": ["Chelsea", "Real Madrid", "Spurs", "Spurs", "Sheffield Wednesday", "Spurs", "Leeds"],
        "gender": ["", "", "", "", "", "", "female"],
    })
    assert kadin_maskesi(df).tolist() == [False, True, True, True, False, True, True]
    assert kadin_disi(df)["HomeTeam"].tolist() == ["Arsenal", "Wolves"]


def test_erkek_kulup_adlarindaki_nokta_w_yanlis_pozitif_degil():
    for name in ("K.FC.G.W. Amel A", "T.W. Waimes Faymonville", "FC Frauenfeld", "Wolverhampton"):
        assert not excluded({"home": name}), name
    for code in ("eng.w.1", "aus.w.1", "fc.wgermany1", "fifa.shebelieves", "HerLENS Cup"):
        assert excluded({"league_code": code}), code


def test_load_matches_kadin_satirlarini_atar(tmp_path):
    base = {"MatchDate": "2024-03-02", "FTHome": 1, "FTAway": 0, "FTResult": "H",
            "OddHome": 2.0, "OddDraw": 3.2, "OddAway": 3.8}
    rows = [dict(base, Division="E0", HomeTeam="Arsenal", AwayTeam="Chelsea"),
            dict(base, Division="E0", HomeTeam="Arsenal Women", AwayTeam="Chelsea Women"),
            dict(base, Division="Frauen-Bundesliga", HomeTeam="Wolfsburg", AwayTeam="Bayern")]
    pd.DataFrame(rows).to_csv(tmp_path / "matches.csv", index=False)
    df = load_matches(data_dir=tmp_path, min_date="2020-01-01")
    assert df["HomeTeam"].tolist() == ["Arsenal"]


def test_espn_istatistik_okuma_ve_yazma_kadin_satirini_almaz(tmp_path):
    yol = tmp_path / "espn.csv.gz"
    rows = [{"olay": "1", "tarih": "2026-03-01", "lig_kodu": "eng.1", "lig": "Premier League", "ev": "A", "dep": "B"},
            {"olay": "2", "tarih": "2026-03-01", "lig_kodu": "fifa.shebelieves", "lig": "HerLENS Cup",
             "ev": "Canada", "dep": "Colombia"}]
    ei.yaz(rows, yol)
    assert [r["olay"] for r in ei.oku(yol)] == ["1"]


def test_xg_arsivi_kadin_satirini_yazmaz_ve_okumaz(tmp_path):
    yol = tmp_path / "xg.csv.gz"
    satir = {"tarih": "2025-01-10", "lig": "EPL", "sezon": 2024, "ev": "Arsenal", "dep": "Chelsea",
             "hg": 1, "ag": 0, "ev_xg": 1.2, "dep_xg": 0.4}
    xg_arsiv.write_xg([satir, dict(satir, ev="Arsenal Women", dep="Chelsea Women")], yol)
    assert [r["ev"] for r in xg_arsiv.read_xg(yol)] == ["Arsenal"]


def _csv_dosyalari():
    # Lig kimlik tablosu (espn_ligler.csv) kadın liglerini tanıyıp dışlamak için kodları tutar; veri değildir.
    meta = {"espn_ligler.csv"}
    files = [DATA / "matches.csv", DATA / "lig_oranlari.csv", DATA / "lig_yari_oranlari.csv", DATA / "tipsaudit.csv"]
    files += sorted((DATA / "arsiv").glob("*.csv*")) + sorted((DATA / "xg").glob("*.csv.gz"))
    files += sorted((DATA / "global_odds").glob("latest/**/*.csv"))
    return [f for f in files if f.is_file() and f.name not in meta]


@pytest.mark.parametrize("path", _csv_dosyalari(), ids=lambda p: str(p.relative_to(ROOT)))
def test_depodaki_tablolarda_kadin_futbolu_yok(path):
    df = pd.read_csv(path, low_memory=False, dtype=str, comment="#" if path.suffix == ".csv" else None,
                     encoding_errors="replace")
    for col in ("league", "lig", "lig_kodu"):
        if col in df.columns:
            df[col] = df[col].fillna("")
    mask = kadin_maskesi(df)
    if "lig_kodu" in df.columns:
        mask |= df["lig_kodu"].map(lambda v: excluded({"league_code": v}))
    if path.name == "lig_yari_oranlari.csv":
        mask |= df["lig"].map(lambda v: excluded({"league_code": v}))
    assert not mask.any(), df[mask].head(5).to_dict("records")


def _jsonl_dosyalari():
    return sorted(p for p in DATA.rglob("*.jsonl*") if p.suffix in {".jsonl", ".gz"})


@pytest.mark.parametrize("path", _jsonl_dosyalari(), ids=lambda p: str(p.relative_to(ROOT)))
def test_kayitlarda_kadin_futbolu_yok(path):
    opener = gzip.open if path.suffix == ".gz" else open
    bad = []
    with opener(path, "rt", encoding="utf-8") as fh:
        for line in fh:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict) and excluded(row):
                bad.append(row.get("id") or row.get("kod"))
    assert not bad, bad[:5]


def test_kural_dosyasi_yalniz_kadin_futbolu_kuralini_tasir():
    text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "kadın futbolu" in text.casefold()
    for eski in ("1,25", "Çifte Şans", "%60", "Resmî kasa", "2 saatten"):
        assert eski not in text, eski
    for yonlendirme in ("CLAUDE.md", "GEMINI.md"):
        assert "@AGENTS.md" in (ROOT / yonlendirme).read_text(encoding="utf-8")


def test_csv_okuyucu_dosyayi_bulur():
    # Tarama boş liste döndürüp sessizce geçmesin.
    assert any(p.name == "maclar.csv.gz" for p in _csv_dosyalari())
    assert _jsonl_dosyalari()


def test_isaretsiz_espn_kadin_ligleri_kimlikten_elenir():
    from quantfoot.data.fixture_scope import excluded

    for lig in ("20955", "23633", "23286", "22060", "22946"):
        assert excluded({"uid": f"s:600~l:{lig}~e:1", "name": "Toulouse at Paris Saint-Germain"})
        assert excluded({"l": lig, "h": "Paris Saint-Germain", "a": "Toulouse"})
    assert excluded({"league": "USL Super League"})
    assert not excluded({"uid": "s:600~l:3955~e:1", "league": "Greek Super League"})


def test_kadin_ligi_adlari_ve_espn_kimlikleri_taninir():
    import csv
    import re
    from pathlib import Path

    from quantfoot.data import fixture_scope as fs

    for lig in ("Toppserien", "Elitettan", "Norgesmesterskapet Kvinner", "Kvindeligaen", "Kansallinen Naisten Liiga", "Ekstraliga kobiet",
                "Úrvalsdeild kvenna", "I. liga ženy", "WE League", "WK League", "Nadeshiko League", "SWPL 1", "Algarve Cup",
                "Svenska Cupen Dam", "WU19 Euro", "liga-f", "copa-de-la-reina"):
        assert fs.excluded({"league": lig, "home": "A", "away": "B"}), lig
    for lig in ("FA Cup", "Liga FPD", "Superliga", "1. HNL", "Amsterdamse Cup", "Bundesliga", "WAFU Cup"):
        assert not fs.excluded({"league": lig, "home": "A", "away": "B"}), lig
    root = Path(__file__).resolve().parents[1]
    with open(root / "data/arsiv/espn_ligler.csv", encoding="utf-8", newline="") as fh:
        kadin = {r["id"] for r in csv.DictReader(fh) if re.search(r"\.w\.|\.w$|women|wwc|wworld|femen|reina", r["slug"])}
    assert len(kadin) > 20 and kadin <= fs._ESPN_LEAGUE_IDS
