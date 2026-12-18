"""scripts/gunluk_arastirma_kaydet.py: araştırma depoya kopyalanır, kadın futbolu girmez, eksikler sayılır."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import gunluk_arastirma_kaydet as K  # noqa: E402


def _entry(mac, **found):
    return {"mac": mac, "baslama_tsi": "18.12 20:00", "arastirma": {"form": "", "sakat_cezali": "", **found}}


def test_kaydet_kopyalar_sayar_ve_kadin_futbolunu_atar(tmp_path):
    src = tmp_path / "gunluk"
    src.mkdir()
    data = {"tarih": "2026-12-18", "maclar": [
        _entry("Reims - Rouen", form="G G B", sakat_cezali="bulunamadı"),
        _entry("Lyon Kadın - PSG Kadın", form="G G G"),
        _entry("Waalwijk - Jong Ajax"),
    ]}
    (src / "arastirma.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    (src / "rapor.md").write_text("# rapor\n", encoding="utf-8")
    ek = tmp_path / "maclar.md"
    ek.write_text("# maç maç\n", encoding="utf-8")
    out = tmp_path / "reports" / "2026-12-18"

    k = K.kaydet("2026-12-18", src, out, [ek])

    saved = json.loads((out / "arastirma.json").read_text(encoding="utf-8"))
    assert [e["mac"] for e in saved["maclar"]] == ["Reims - Rouen", "Waalwijk - Jong Ajax"]
    assert k["kural_geregi_cikarilan"] == 1
    assert k["arastirilan_mac"] == 1 and k["arastirilmayan_mac"] == 1
    assert k["bulunamayan_basliklar"]["Sakat / cezalı"] == 1
    assert "Güncel form" not in k["bulunamayan_basliklar"]
    assert (out / "rapor.md").exists() and (out / "maclar.md").exists()
    assert "[maclar.md](maclar.md)" in (out / "README.md").read_text(encoding="utf-8")


def test_var_olan_readme_korunur(tmp_path):
    src = tmp_path / "gunluk"
    src.mkdir()
    (src / "arastirma.json").write_text(json.dumps({"tarih": "2026-12-18", "maclar": []}), encoding="utf-8")
    out = tmp_path / "out"
    out.mkdir()
    (out / "README.md").write_text("elle yazıldı\n", encoding="utf-8")
    K.kaydet("2026-12-18", src, out, [])
    assert (out / "README.md").read_text(encoding="utf-8") == "elle yazıldı\n"
