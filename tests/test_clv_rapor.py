"""scripts/clv_rapor.py — seçim başına keskin/Nesine CLV raporu (ağ yok, git geçmişi yok)."""

from __future__ import annotations

import csv
import datetime as dt
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
UTC = dt.timezone.utc


def _load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


R = _load("clv_rapor_t", "clv_rapor.py")

NOW = dt.datetime(2026, 11, 21, 12, 0, tzinfo=UTC)


@pytest.mark.parametrize("text,name", [
    ("2,5 Gol Alt/Üst: 2,5 Üst", "2.5 Üst"),
    ("Maç Sonucu: 1", "MS 1"),
    ("Çifte Şans: X-2", "ÇŞ 02"),
    ("Karşılıklı Gol: Var", "KG Var"),
    ("1. Yarı 1,5 Gol Alt/Üst: 1,5 Alt", "İY 1.5 Alt"),   # kapsam pazar adında: maç 1.5 Alt değil
    ("Ev Sahibi 1,5 Gol Alt/Üst: 1,5 Üst", "Ev 1.5 Üst"),
    ("Deplasman 1.Y Gol Alt/Üst: Dep İY 0.5 Alt", "Dep İY 0.5 Alt"),
    ("2. Yarı Karşılıklı Gol: Yok", "2Y KG Yok"),
    ("Gol Alt/Üst: 4.5 Alt", "4.5 Alt"),
    ("İlk Golü Hangi Takım Atar?: 1", "İlk Golü Hangi Takım Atar?: 1"),  # tanınmaz: fiyatlanmaz
])
def test_degerlendirme_pick_names(text, name):
    assert R.nesine_pick_name(text) == name


def test_ref_probability_only_direct_prices():
    ref = {"x12": [2.0, 4.0, 4.0], "ou": [2.5, [2.0, 2.0]]}
    assert R.ref_probability(ref, "MS 1") == pytest.approx(0.5)
    assert R.ref_probability(ref, "ÇŞ 02") == pytest.approx(0.5)
    assert R.ref_probability(ref, "2.5 Alt") == pytest.approx(0.5)
    assert R.ref_probability(ref, "3.5 Alt") is None      # referans başka çizgi: modelden türetilmez
    assert R.ref_probability(ref, "Ev 0.5 Üst") is None


def _write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def _fixture(tmp_path: Path) -> tuple[Path, Path]:
    """Bir gün: 2 ana seçim (biri kupon bacağı), 1 başlamamış maç, 1 değerlendirme seçimi."""
    root = tmp_path / "repo"
    area = root / "tahminler" / "claudetahmin"
    day = area / "2026-11-20"
    _write_csv(day / "mac_tahminleri.csv", [
        {"mac": "Alpha - Beta", "lig": "Test Ligi", "nesine_kodu": "101", "secim_adi": "MS 1", "nesine_oran": "1.50",
         "olasilik": "0.60", "kickoff_iso": "2026-11-20T21:00:00+03:00"},
        {"mac": "Gamma - Delta", "lig": "Test Ligi", "nesine_kodu": "102", "secim_adi": "2.5 Alt", "nesine_oran": "1.40",
         "olasilik": "0.62", "kickoff_iso": "2026-11-20T21:00:00+03:00"},
        {"mac": "Later - Match", "lig": "Test Ligi", "nesine_kodu": "103", "secim_adi": "MS 2", "nesine_oran": "1.80",
         "olasilik": "0.55", "kickoff_iso": "2026-11-23T21:00:00+03:00"},
    ])
    _write_csv(day / "kuponlar.csv", [
        {"mac": "Alpha - Beta", "nesine_kodu": "101", "secim_adi": "MS 1", "nesine_oran": "1.50", "olasilik": "0.60",
         "kickoff_iso": "2026-11-20T21:00:00+03:00", "decision_utc": "2026-11-20T10:00:00+00:00"},
    ])
    (day / "tahmin_clv.json").write_text(json.dumps({
        "101|MS 1": {"first_seen": "2026-11-20T13:00:00+03:00"}}), encoding="utf-8")
    # nesine_global'in iki çalıştırması: 09:00 ve 17:00 UTC; Smarkets MS 1 %60 → %64, Nesine 1.50 → 1.45
    snaps = [
        {"ts": "2026-11-20T12:00:00+03:00", "m": {"101": {"kickoff_iso": "2026-11-20T21:00:00+03:00", "s": {
            "1|MS 1|0": [1.50, 0.60, "Smarkets (borsa)", "2026-11-20T09:00:00+00:00"]}}}},
        {"ts": "2026-11-20T20:00:00+03:00", "m": {"101": {"kickoff_iso": "2026-11-20T21:00:00+03:00", "s": {
            "1|MS 1|0": [1.45, 0.64, "Smarkets (borsa)", "2026-11-20T16:30:00+00:00"]}}}},
    ]
    (day / "nesine_history.jsonl").write_text("\n".join(json.dumps(s) for s in snaps) + "\n", encoding="utf-8")
    # Gamma - Delta kapanışı references.json'dan (maçtan 1 sa önce); fetched_utc'siz eski satır yok sayılır
    refs = {"generated_utc": "2026-11-20T17:00:00+00:00", "references": [
        {"source": "Matchbook (borsa)", "home": "Gamma", "away": "Delta", "kickoff_utc": "2026-11-20T18:00:00+00:00",
         "fetched_utc": "2026-11-20T17:00:00+00:00", "x12": [2.0, 3.5, 4.0], "ou": [2.5, [2.5, 1.6666667]]},
        {"source": "Smarkets (borsa)", "home": "Gamma", "away": "Delta", "kickoff_utc": "2026-11-20T18:00:00+00:00",
         "x12": [2.0, 3.5, 4.0], "ou": [2.5, [1.1, 11.0]]},
        {"source": "Matchbook (borsa)", "home": "Epsilon", "away": "Zeta", "kickoff_utc": "2026-11-20T18:00:00+00:00",
         "fetched_utc": "2026-11-20T02:00:00+00:00", "x12": [1.5, 4.0, 7.0], "ou": None},
    ]}
    ref_path = root / "data" / "global_odds" / "latest" / "references.json"
    ref_path.parent.mkdir(parents=True)
    ref_path.write_text(json.dumps(refs), encoding="utf-8")
    deg = {"date": "2026-11-20", "matches": {
        "102": {"match": "Gamma - Delta", "league": "Test Ligi", "kickoff": "21:00", "ht": [0, 0], "ft": [1, 0],
                "picks": {"claudetahmin": {"pick": "2,5 Gol Alt/Üst: 2,5 Alt", "p": 0.62, "odds": 1.40, "won": True}}},
        "104": {"match": "Epsilon - Zeta", "league": "Başka Lig", "kickoff": "21:00", "ht": [0, 0], "ft": [0, 1],
                "picks": {"claudetahmin": {"pick": "Maç Sonucu: 1", "p": 0.65, "odds": 1.30, "won": False},
                          "geminitahmin": {"pick": "Maç Sonucu: 2", "p": 0.3, "odds": 3.0, "won": True}}},
        "101": {"match": "Alpha - Beta", "league": "Test Ligi", "kickoff": "21:00", "ht": [1, 0], "ft": [2, 0],
                "picks": {}},
    }}
    (root / "degerlendirme").mkdir()
    (root / "degerlendirme" / "2026-11-20.json").write_text(json.dumps(deg, ensure_ascii=False), encoding="utf-8")
    return root, area


def test_report_measures_open_to_close_and_nesine_value(tmp_path):
    root, area = _fixture(tmp_path)
    rep = R.build_report(area, root, tmp_path, "claudetahmin", days=None, max_close_hours=6.0, now=NOW)
    rows = {(r["code"], r["selection"]): r for r in rep["rows"]}
    assert set(rows) == {(101, "MS 1"), (102, "2.5 Alt"), (103, "MS 2"), (104, "MS 1")}  # yalnız kendi AI'sı

    a = rows[(101, "MS 1")]
    assert a["kupon"] is True and a["league"] == "Test Ligi"
    assert a["open_p"] == pytest.approx(0.60) and a["close_p"] == pytest.approx(0.64)
    assert a["clv_sharp"] == pytest.approx(0.64 / 0.60 - 1, abs=1e-5)
    assert a["clv_nesine"] == pytest.approx(1.50 * 0.64 - 1, abs=1e-5)
    assert a["nesine_move"] == pytest.approx(1.50 / 1.45 - 1, abs=1e-5)
    assert a["won"] is True                       # değerlendirme skorundan sonuçlandı (2-0)

    g = rows[(102, "2.5 Alt")]
    assert g["close_source"] == "Matchbook (borsa)" and g["close_gap_h"] == pytest.approx(1.0)
    assert g["close_p"] == pytest.approx(0.6, abs=1e-6)  # fetched_utc'siz bozuk satır (Alt 0.09) kullanılmadı
    assert g["clv_nesine"] is None and "seçim zamanı" in g["reason"]
    assert g["won"] is True and g["source"] == "mac_tahminleri.csv"

    assert rows[(103, "MS 2")]["reason"] == "maç henüz başlamadı" and rows[(103, "MS 2")]["close_p"] is None
    assert rows[(104, "MS 1")]["close_p"] is None and "16 sa" in rows[(104, "MS 1")]["reason"]

    assert rep["by_role"]["Kupon bacakları"]["n"] == 1
    assert rep["overall"]["n_kapanis"] == 1 and rep["overall"]["n_keskin"] == 1
    assert rep["by_prob"]["%55–65"]["n"] == 3
    md = R.render_markdown(rep)
    assert "Kupon bacakları" in md and "Alpha - Beta" in md and "Later - Match" not in md.split("## Kapanışlı")[1]


def test_main_writes_only_into_active_ai_takip(tmp_path, monkeypatch):
    root, area = _fixture(tmp_path)
    monkeypatch.setenv("QUANTFOOT_AI", "claudetahmin")
    assert R.main(["--kok", str(root)]) == 0
    written = sorted(p.relative_to(root).as_posix() for p in root.rglob("clv_raporu.*"))
    assert written == ["tahminler/claudetahmin/takip/clv_raporu.json", "tahminler/claudetahmin/takip/clv_raporu.md"]
    data = json.loads((area / "takip" / "clv_raporu.json").read_text(encoding="utf-8"))
    assert data["ai"] == "claudetahmin" and data["rows"]


def test_empty_area_still_reports(tmp_path, monkeypatch):
    monkeypatch.setenv("QUANTFOOT_AI", "claudetahmin")
    assert R.main(["--kok", str(tmp_path)]) == 0
    md = (tmp_path / "tahminler" / "claudetahmin" / "takip" / "clv_raporu.md").read_text(encoding="utf-8")
    assert "ölçülemiyor" in md


def test_daily_pipeline_ignores_clv_report_failure(tmp_path, monkeypatch):
    from subprocess import CompletedProcess

    G = _load("gunluk_tahmin_clv_t", "gunluk_tahmin.py")
    monkeypatch.setattr(G, "ROOT", tmp_path)
    calls = []

    def fake_run(cmd, **kw):
        calls.append(cmd)
        return CompletedProcess(cmd, 5 if str(cmd[-1]).endswith("clv_rapor.py") else 0)

    monkeypatch.setattr(G.subprocess, "run", fake_run)
    assert G.main(["--ai", "claudetahmin", "--tarih", "2026-11-21", "--yalniz", "bulten"]) == 0
    assert any(str(c[-1]).endswith("clv_rapor.py") for c in calls)


@pytest.mark.parametrize("decision", [None, NOW - dt.timedelta(hours=1), NOW])
def test_no_clv_without_a_prematch_decision(decision):
    kickoff = NOW - dt.timedelta(hours=1)
    observed = kickoff - dt.timedelta(hours=1)
    pick = R._pick(code=1, selection="MS 1", kickoff=kickoff, decision_at=decision, odds_taken=2.0)
    hist = {(1, "MS 1"): [
        {"p": p, "at": at, "seen": at, "kickoff": kickoff, "source": "Smarkets (borsa)",
         "via": "nesine_history", "nesine_odds": 1 / p}
        for p, at in [(0.5, observed - dt.timedelta(hours=1)), (0.6, observed)]
    ]}
    row = R.evaluate_pick(pick, hist, R.RefIndex([]), max_close_hours=6, now=NOW)
    assert row["close_p"] == 0.6
    assert row["clv_sharp"] is None
    assert row["clv_nesine"] is None
    assert row["nesine_move"] is None
    assert "seçim zamanı" in row["reason"]


@pytest.mark.parametrize("open_at", [None, NOW - dt.timedelta(hours=2)])
def test_ledger_opening_requires_timestamp_at_or_before_decision(open_at):
    kickoff = NOW - dt.timedelta(hours=1)
    pick = R._pick(code=1, selection="MS 1", kickoff=kickoff, decision_at=NOW - dt.timedelta(hours=3),
                   odds_taken=2.0, p_open_ledger=0.5, open_source_ledger="Smarkets (borsa)", open_at_ledger=open_at)
    close_at = kickoff - dt.timedelta(minutes=10)
    hist = {(1, "MS 1"): [{"p": 0.6, "at": close_at, "seen": close_at, "kickoff": kickoff,
                          "source": "Smarkets (borsa)", "via": "nesine_history", "nesine_odds": 1.7}]}
    row = R.evaluate_pick(pick, hist, R.RefIndex([]), max_close_hours=6, now=NOW)
    assert row["clv_sharp"] is None
    assert row["clv_nesine"] == pytest.approx(0.2)  # seçim oranı ile kapanış karşılaştırması bağımsız


def test_open_quote_must_have_been_observed_by_decision():
    kickoff = NOW - dt.timedelta(hours=1)
    decision = NOW - dt.timedelta(hours=3)
    pick = R._pick(code=1, selection="MS 1", kickoff=kickoff, decision_at=decision, odds_taken=2.0)
    hist = {(1, "MS 1"): [
        {"p": p, "at": at, "seen": seen, "kickoff": kickoff, "source": "Smarkets (borsa)",
         "via": "nesine_history", "nesine_odds": 1 / p}
        for p, at, seen in [
            (0.5, decision - dt.timedelta(minutes=10), decision + dt.timedelta(minutes=10)),
            (0.6, kickoff - dt.timedelta(minutes=10), kickoff - dt.timedelta(minutes=5)),
        ]
    ]}
    row = R.evaluate_pick(pick, hist, R.RefIndex([]), max_close_hours=6, now=NOW)
    assert row["clv_sharp"] is None
    assert row["clv_nesine"] == pytest.approx(0.2)


def test_merge_does_not_borrow_decision_time_from_another_price():
    base = R._pick(date="2026-11-20", code=1, selection="MS 1", odds_taken=2.0)
    other = dict(base, odds_taken=1.5, decision_at=NOW, p_open_ledger=0.5, open_at_ledger=NOW)
    merged, = R.merge_picks([base], [other])
    assert merged["odds_taken"] == 2.0
    assert merged["decision_at"] is None
    assert merged["p_open_ledger"] is None
