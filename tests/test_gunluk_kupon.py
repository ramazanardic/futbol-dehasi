"""Uçtan uca günlük kupon sarmalayıcısı ve sert kural kilidi (ağ yok, kota yok)."""

from __future__ import annotations

import csv
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import gunluk_tahmin as G  # noqa: E402


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


KUPON = _load("gunluk_kupon")
DOGRULA = _load("ai_cikti_dogrula")


def _write(path: Path, cols: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)


def _coupon_rows(legs):
    rows = []
    for i, (name, odds, p) in enumerate(legs):
        r = {c: "" for c in DOGRULA.COUPON_COLS}
        r.update(tarih="2026-11-29", kupon="kupon_2.5x", kupon_no="1", mac=f"Ev{i} - Dep{i}",
                 nesine_kodu=str(100 + i), secim_adi=name, secim=name,
                 nesine_oran=f"{odds:.2f}", olasilik=f"{p:.4f}")
        rows.append(r)
    return rows


def test_dry_run_lists_full_pipeline_and_validator(capsys, monkeypatch):
    monkeypatch.setenv("QUANTFOOT_AI", "geminitahmin")
    assert KUPON.main(["--kuru", "--tarih", "2026-11-29", "--ai", "geminitahmin"]) == 0
    out = capsys.readouterr().out
    assert "mac_web_arastirma.py" in out and "--not-uret" in out
    assert "ai_cikti_dogrula.py" in out
    assert "kupon_kur.py" in out and "--mod banko" in out
    assert list(G.STEPS) == ["bulten", "tahmin", "derin", "not", "kupon", "denetim", "dogrula"]


def test_hard_validate_clean_coupon_passes(tmp_path):
    _write(tmp_path / "kuponlar.csv", DOGRULA.COUPON_COLS,
           _coupon_rows([("İY 0.5 Üst", 1.30, 0.80), ("MS 1", 1.35, 0.78), ("2Y KG Yok", 1.25, 0.82)]))
    _write(tmp_path / "mac_tahminleri.csv", DOGRULA.MATCH_COLS, [])
    assert KUPON.main(["--dogrula-klasor", str(tmp_path)]) == 0
    code, rep = KUPON.hard_validate(tmp_path)
    assert code == 0 and rep["ok"]


def test_hard_validate_rule_violation_fails(tmp_path):
    # yasak aile + düşük P + bant dışı oran: paylaşılamaz
    _write(tmp_path / "kuponlar.csv", DOGRULA.COUPON_COLS,
           _coupon_rows([("KG Var", 1.40, 0.80), ("MS X", 1.30, 0.80), ("MS 1", 2.10, 0.80)]))
    _write(tmp_path / "mac_tahminleri.csv", DOGRULA.MATCH_COLS, [])
    assert KUPON.main(["--dogrula-klasor", str(tmp_path)]) == 1
    code, rep = KUPON.hard_validate(tmp_path)
    assert code == 1 and not rep["ok"]
    issues = " | ".join(rep["kuponlar"][0]["ihlaller"])
    assert "KG" in issues and "beraberlik" in issues


def test_honest_empty_coupon_is_not_a_violation(tmp_path):
    _write(tmp_path / "mac_tahminleri.csv", DOGRULA.MATCH_COLS, [])
    # kuponlar.csv yok: kurala uyan kupon kurulamadı (dürüst ret), ihlal değil
    assert KUPON.main(["--dogrula-klasor", str(tmp_path)]) == 0


def test_missing_dir_is_exit_2(tmp_path):
    assert KUPON.main(["--dogrula-klasor", str(tmp_path / "yok")]) == 2


def test_guide_is_linked_and_covers_daily_flow():
    root = ROOT
    guide = (root / "KUPON_REHBERI.md").read_text(encoding="utf-8")
    low = guide.lower()
    for needle in ("gunluk_kupon.py", "--not-yaz", "ai_cikti_dogrula", "p ≥ 0,70", "en az 1,20",
                   "boş kabuk", "dürüst", "yüksek oran", "60 istek", "kurallar.md",
                   "--bacak", "0,60", "0,65", "pazar çeşitliliği"):
        assert needle in low, needle
    for rel in ("AGENTS.md", "README.md", "GEMINI.md", "CLAUDE.md", ".github/copilot-instructions.md",
                ".agent/rules/kupon.md"):
        body = (root / rel).read_text(encoding="utf-8")
        assert "KUPON_REHBERI.md" in body, rel
        if rel.endswith("kupon.md"):
            continue
        # root docs use bare filename or markdown link
        assert "KUPON_REHBERI.md" in body
