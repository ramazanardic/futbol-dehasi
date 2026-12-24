"""docs/SISTEM_HARITASI.md'deki iş tablosu ``.github/workflows`` ile aynı işleri ve ana saatleri anlatır."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
HARITA = (ROOT / "docs" / "SISTEM_HARITASI.md").read_text(encoding="utf-8").split("## 6. GitHub Actions")[1].split("\n## ")[0]
ISLER = {p.stem: p.read_text(encoding="utf-8") for p in (ROOT / ".github" / "workflows").glob("*.yml")}


def test_her_is_akisi_tabloda_ve_tablodaki_her_is_var():
    assert set(re.findall(r"^\| `([\w-]+)` \|", HARITA, re.M)) == set(ISLER)


def test_ana_saatler_cron_ile_ayni():
    saat = re.search(r'cron: "\d+ \*/(\d+) \* \* \*"', ISLER["oran-tazele"]).group(1)
    assert f"zincir koparsa {saat} sa'te bir cron" in HARITA and f"{saat} saatte bir cron" in ISLER["oran-tazele"]
    tam = [f"{int(s) + 3:02d}:00" for s in re.findall(r'cron: "0 (\d+) \* \* \*"', ISLER["global-odds"])]
    assert ", ".join(tam) + " TSİ tam" in HARITA
