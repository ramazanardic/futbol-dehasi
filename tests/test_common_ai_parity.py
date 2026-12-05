"""Tüm 5 yapay zekânın aynı ortak sistemden, eşit koşullarla ve eşgüdümlü kurallarla çalıştığını doğrulayan CI koruma testleri."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

import gunluk_tahmin as G  # noqa: E402
from quantfoot.coupons.coupon_rules import leg_decision  # noqa: E402
from quantfoot.data import fotmob, understat  # noqa: E402
from quantfoot.markets.market_diagnosis import diagnose_selection  # noqa: E402
from quantfoot.paths import VALID_AIS  # noqa: E402


def _norm(text: str) -> str:
    return text.replace("\r\n", "\n").strip()


def test_all_ai_instruction_files_point_to_the_shared_contract():
    """Her giriş kendi konumundan aynı bağlayıcı kurallara ve güvenlik kilitlerine bağlanır."""
    agents = _norm((ROOT / "AGENTS.md").read_text(encoding="utf-8"))
    for needle in (
        "KURALLAR.md",
        "KUPON_REHBERI.md",
        "docs/ORTAK_SISTEM.md",
        "docs/ORTAK_ARASTIRMA.md",
        "scripts/gunluk_kupon.py",
        "scripts/gunluk_tahmin.py",
        "scripts/kasa_koruma.py",
        "scripts/oz_gelistirme.py",
        "scripts/gun_degerlendirme.py",
        "scripts/ai_cikti_dogrula.py",
        "scripts/ortak_arastirma_dogrula.py",
        "MATCH_COLS",
        "COUPON_COLS",
    ):
        assert needle in agents, f"AGENTS.md içinde eksik: {needle}"

    entry_files = (
        ("CLAUDE.md", ""),
        ("GEMINI.md", ""),
        (".github/copilot-instructions.md", "../"),
        (".agent/rules/kupon.md", "../../"),
    )
    for rel, prefix in entry_files:
        body = _norm((ROOT / rel).read_text(encoding="utf-8"))
        assert "\t" not in body, f"{rel} içinde bozuk sekme (tab) karakteri var!"
        for doc in ("KURALLAR.md", "AGENTS.md", "KUPON_REHBERI.md", "docs/ORTAK_SISTEM.md", "docs/ORTAK_ARASTIRMA.md"):
            assert f"]({prefix}{doc})" in body, f"{rel} -> {prefix}{doc} bağlantısı eksik!"
        for needle in (
            "scripts/gunluk_kupon.py",
            "scripts/ai_cikti_dogrula.py",
            "scripts/ortak_arastirma_dogrula.py",
            "scripts/gun_degerlendirme.py",
            "MATCH_COLS",
            "COUPON_COLS",
            "FotMob",
        ):
            assert needle in body, f"{rel} içinde zorunlu ortak kural eksik: {needle}"
        assert "kendi sonucunu yazma" in body.lower(), f"{rel} içinde kendi sonucunu yazma yasağı eksik!"


def test_no_stale_contradictory_rules_in_shared_docs():
    """Ortak kural ve rehber dosyalarında KURALLAR.md ile çelişen eski kurallar kalmamalıdır."""
    checked = (
        "AGENTS.md",
        "CLAUDE.md",
        "GEMINI.md",
        ".github/copilot-instructions.md",
        ".agent/rules/kupon.md",
        "tahminler/README.md",
        "README.md",
    )
    forbidden = (
        "FotMob dahil",
        "asla reddedilmez",
        "≤ 1,80",
        "1–5 maç; `6+` maç yasak",
    )
    for rel in checked:
        body = _norm((ROOT / rel).read_text(encoding="utf-8"))
        for bad in forbidden:
            assert bad not in body, f"{rel} içinde KURALLAR.md ile çelişen eski ifade var: {bad!r}"


def test_tahminler_readme_lists_all_five_ais_and_optional_ai_readmes_are_consistent():
    """tahminler/README.md 5 yapay zekânın tamamını listeler; varsa AI klasör README'leri ortak kurallara bağlıdır."""
    shared = _norm((ROOT / "tahminler" / "README.md").read_text(encoding="utf-8"))
    assert "../KURALLAR.md" in shared
    assert "../KUPON_REHBERI.md" in shared
    assert "../docs/ORTAK_SISTEM.md" in shared
    assert "../docs/ORTAK_ARASTIRMA.md" in shared
    for ai in sorted(VALID_AIS):
        assert f"{ai}/" in shared, f"tahminler/README.md içinde {ai}/ eksik!"
        readme = ROOT / "tahminler" / ai / "README.md"
        if not readme.exists():
            continue
        body = _norm(readme.read_text(encoding="utf-8"))
        assert f"QUANTFOOT_AI={ai}" in body
        assert "../../KURALLAR.md" in body
        assert "../../AGENTS.md" in body
        assert "../../KUPON_REHBERI.md" in body
        assert "../../docs/ORTAK_ARASTIRMA.md" in body
        assert "MATCH_COLS" in body and "COUPON_COLS" in body
        assert "ai_cikti_dogrula.py" in body
        for other in sorted(VALID_AIS - {ai}):
            assert f"{other}/" in body, f"{readme.relative_to(ROOT)} içinde {other}/ izolasyonu eksik!"


def test_ortak_arastirma_write_own_leaves_no_lock_clutter(tmp_path):
    """ortak_arastirma.write_own arastirma/ortak/ klasöründe artık .lock dosyası bırakmamalıdır."""
    from quantfoot.data import ortak_arastirma as OA

    doc = {
        "tarih": "2026-12-05",
        "mac": {
            "nesine_kodu": 999901,
            "ev": "Alfa",
            "deplasman": "Beta",
            "kickoff_iso": "2026-12-05T20:00:00+03:00",
            "lig": "Test Ligi",
        },
        "olgular": [],
        "bulunamayan_alanlar": ["hakem"],
    }
    written = OA.write_own(doc, root=tmp_path, environ={"QUANTFOOT_AI": "claudetahmin"})
    assert written.exists()
    assert list(tmp_path.rglob("*.lock")) == []


def test_all_five_ais_have_equal_data_access_and_identical_pipeline(monkeypatch):
    """5 yapay zekânın tamamı ortak boru hattı, kapalı FotMob kuralı ve karar motorunda birebir eşit davranır."""
    assert VALID_AIS == frozenset({
        "claudetahmin",
        "geminitahmin",
        "antigravitytahmin",
        "chatgbttahmin",
        "grokbottahmin",
    })

    sample_ctx = {
        "name": "İY 1.5 Alt",
        "odds": 1.30,
        "p": 0.76,
        "mu_home": 1.15,
        "mu_away": 0.85,
        "reference": "Pinnacle",
        "direct": True,
        "league": "İspanya La Liga",
        "flags": [],
    }
    expected_cmds = G.step_commands("2026-11-23", [2.5], py="py")
    expected_diag = diagnose_selection("İY 1.5 Alt", 0.76, sample_ctx, for_coupon=True)
    expected_dec = leg_decision(sample_ctx)

    for ai in sorted(VALID_AIS):
        monkeypatch.setenv("QUANTFOOT_AI", ai)
        assert fotmob.enabled() is False
        assert G.step_commands("2026-11-23", [2.5], py="py") == expected_cmds
        assert G.main(["--kuru", "--ai", ai, "--tarih", "2026-11-23"]) == 0
        assert diagnose_selection("İY 1.5 Alt", 0.76, sample_ctx, for_coupon=True) == expected_diag
        assert leg_decision(sample_ctx) == expected_dec


def test_no_single_ai_privilege_or_branded_user_agent_in_core_src():
    """Ortak src/quantfoot çekirdeğinde tek bir AI'ya özel User-Agent veya ayrıcalık kilidi bulunmamalıdır."""
    assert "GrokBot" not in fotmob.UA["User-Agent"]
    assert "GrokBot" not in understat.UA["User-Agent"]
    for py_file in sorted((ROOT / "src" / "quantfoot").rglob("*.py")):
        if py_file.name == "paths.py" or "__pycache__" in py_file.parts:
            continue
        text = py_file.read_text(encoding="utf-8")
        for ai in VALID_AIS:
            assert f'"{ai}"' not in text and f"'{ai}'" not in text, (
                f"{py_file.relative_to(ROOT)} içinde tek bir AI ({ai}) sabit kodlanmış!"
            )


def test_gunluk_tahmin_audit_reports_portfolio_exposure_guard():
    """audit_coupons tüm AI'lar için çapraz kupon portföy yoğunlaşmasını da raporlar."""
    rows = [
        {"kupon": "k1", "kupon_no": 1, "mac": f"Ev{i} - Dep{i}", "nesine_kodu": str(i),
         "secim_adi": "İY 0.5 Üst", "secim": "İY 0.5 Üst", "nesine_oran": "1.25", "olasilik": "0.80"}
        for i in range(5)
    ] + [
        {"kupon": "k2", "kupon_no": 1, "mac": f"Ev{i} - Dep{i}", "nesine_kodu": str(i),
         "secim_adi": "3.5 Alt" if i == 0 else "İY 0.5 Üst",
         "secim": "3.5 Alt" if i == 0 else "İY 0.5 Üst", "nesine_oran": "1.25", "olasilik": "0.80",
         "lig": "İngiltere Premier Lig" if i == 0 else ""}
        for i in (0, 10, 11, 12, 13)
    ]
    audit = G.audit_coupons(rows)
    assert not audit["ok"]  # tekil bacaklar geçse de portföy kuralı bağlayıcı
    port = audit["portfolio"]
    assert port["n_coupons"] == 2
    assert not port["ok"]  # maç 0 iki kuponda birden yer aldığı için portföyü reddeder
    assert port["concentration_score"] == 100.0
    md = G.audit_markdown("2026-11-23", "antigravitytahmin", audit)
    assert "Çapraz Kupon Portföy Yoğunlaşması" in md
