"""Geçersiz sayılan seçim defterde kalır, karneye girmez."""
import json
from pathlib import Path

from quantfoot.evaluation import ileri_kayit as ik

KOK = Path(__file__).resolve().parents[1] / "data" / "ileri_kayit"
BAC_NINH = "202612211100-bac-ninh-fc-dong-a-thanh-hoa"


def test_yalniz_listedeki_satir_karneden_cikar(tmp_path):
    ay = tmp_path / "2026-12"
    ay.mkdir()
    (mid, tur, secim, an), = ik.GECERSIZ_SECIMLER
    temel = {"id": mid, "kickoff_utc": "2026-12-21T11:00:00+00:00"}
    (ay / "tahminler.jsonl").write_text(json.dumps(
        {**temel, "home": "Bac Ninh FC", "away": "Dong A Thanh Hoa", "kayit_utc": "2026-12-21T01:40:22+00:00"}) + "\n")
    satirlar = [{**temel, "tur": tur, "secim": secim, "kayit_utc": an, "oran": 3.84},
                {**temel, "tur": tur, "secim": secim, "kayit_utc": "2026-12-21T10:00:00+00:00", "oran": 3.84},
                {**temel, "tur": "en_guvenli", "secim": secim, "kayit_utc": an, "oran": 3.84},
                {**temel, "tur": tur, "secim": "MS 1", "kayit_utc": an, "oran": 1.95}]
    (ay / "secimler.jsonl").write_text("".join(json.dumps(r) + "\n" for r in satirlar))
    defter = ik.Ledger(tmp_path)
    assert defter.read_canonical("secimler")[0] == satirlar[1:]
    assert defter.read("secimler") == satirlar  # ham satır duruyor: yeni koşu aynı seçimi bir daha yazmaz


def test_gercek_defterde_yalniz_bac_ninh_secimi_eksik():
    defter = ik.Ledger(KOK)
    ham = defter.read("secimler")
    assert sum(map(ik.gecersiz_secim, ham)) == len(ik.GECERSIZ_SECIMLER) == 1
    kalan = [r for r in defter.read_canonical("secimler")[0] if r["id"] == BAC_NINH]
    assert [(r["tur"], r["secim"]) for r in kalan] == [("en_guvenli", "MS 1"), ("en_guvenli", "2.5 Alt")]
