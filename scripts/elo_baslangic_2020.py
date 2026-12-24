"""Yerel kulüp Elo'su için 2020-01-01 başlangıç puanları (data/elo_baslangic_2020.json) ve ölçümü.

Depo 2020 öncesi maç tutmaz (data/veri_kesimi.json). Ama yerel Elo 2020'de her kulübü 1500'den başlatınca ilk
sezonları boşa gider. Bu betik, veri kesiminden önceki arşivi (``kaynak_commit``teki data/arsiv/maclar.csv.gz) yalnız
geçici olarak okur, 2019-12-31'e kadar aynı Elo kuralıyla (``elo_context._elo_step``) puan hesaplar ve sadece bugünkü
arşivde de oynayan kulüplerin puanını yazar. Eski maç satırları depoya girmez.

    python scripts/elo_baslangic_2020.py kur          # git geçmişinden eski arşivi okuyup puanları yazar
    python scripts/elo_baslangic_2020.py olc          # 2020+ arşivde başlangıç puanlı / 1500'den Elo kıyası
    python scripts/elo_baslangic_2020.py yedek-kur    # data/clubelo_fallback.json'ı başlangıç puanlarıyla yeniden kurar
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data import elo_context as ec  # noqa: E402

ARSIV = ROOT / "data" / "arsiv" / "maclar.csv.gz"
BASLANGIC = ROOT / "data" / "elo_baslangic_2020.json"
YEDEK = ROOT / "data" / "clubelo_fallback.json"
KESIM = "2020-01-01"


def arsiv_satirlari(path: Path, once: str | None = None) -> list[tuple[str, str, str, str, int, int]]:
    """``build_local_elo_from_archive`` ile aynı süzgeçler; ``once`` verilirse yalnız o tarihten önceki maçlar."""
    rows = []
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as fh:
        for row in csv.DictReader(fh):
            result = ec._completed_elo_result(row)
            if result is None or (once is not None and result[0] >= once):
                continue
            raw_h, raw_a = str(row.get("ev") or ""), str(row.get("dep") or "")
            if ec.espn_fixture_excluded(row, raw_h, raw_a, row.get("yarisma"), senior_only=True):
                continue
            if ec._RESERVE_RE.search(ec.normalize_team_key(raw_h)) or ec._RESERVE_RE.search(ec.normalize_team_key(raw_a)):
                continue
            hk, ak = ec._canonical_club_key(raw_h), ec._canonical_club_key(raw_a)
            if not hk or not ak or hk == ak:
                continue
            rows.append((result[0], str(row.get("yarisma") or ""), hk, ak, result[1], result[2]))
    return ec._drop_cross_source_duplicates(rows)


def _adaslar() -> dict[str, dict[str, str]]:
    """Aynı adlı kulüplerin ülke ayrımı; güncel arşivden, ``build_local_elo_from_archive`` ile aynı."""
    return ec.adas_haritasi(arsiv_satirlari(ARSIV))


def kur(eski_arsiv: Path | None) -> None:
    kesim = json.loads((ROOT / "data" / "veri_kesimi.json").read_text(encoding="utf-8"))
    commit = kesim["kaynak_commit"]
    with tempfile.TemporaryDirectory() as tmp:
        if eski_arsiv is None:
            eski_arsiv = Path(tmp) / "maclar.csv.gz"
            eski_arsiv.write_bytes(subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:data/arsiv/maclar.csv.gz"],
                                                  check=True, capture_output=True).stdout)
        eski = arsiv_satirlari(eski_arsiv, once=KESIM)
    adas = _adaslar()
    eski = ec._adaslari_ayir(eski, adas)
    elo: dict[str, float] = {}
    for _, comp, hk, ak, hg, ag in eski:
        ec._elo_step(elo, comp, hk, ak, hg, ag)
    guncel = {k for r in ec._adaslari_ayir(arsiv_satirlari(ARSIV), adas) for k in (r[2], r[3])}
    puan = {k: round(v, 1) for k, v in sorted(elo.items(), key=lambda kv: kv[1], reverse=True) if k in guncel}
    BASLANGIC.write_text(json.dumps({
        "aciklama": "Yerel kulüp Elo'sunun 2020-01-01 başlangıç puanları; maç satırı değil, yalnız puan.",
        "kaynak_commit": commit,
        "hesap_bitis": "2019-12-31",
        "islenen_mac": len(eski),
        "kulup": len(puan),
        "ratings": puan,
    }, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"{len(eski):,} eski maç, {len(puan):,} kulüp -> {BASLANGIC.relative_to(ROOT)}")


def olc() -> None:
    rows = ec._adaslari_ayir(arsiv_satirlari(ARSIV), _adaslar())
    tohum = ec.load_elo_start_ratings(BASLANGIC)
    sonuc: dict[str, list[float]] = {"1500": [], "baslangic": []}
    tarihler = [r[0] for r in rows]
    for ad, bas in (("1500", {}), ("baslangic", tohum)):
        elo = dict(bas)
        for _, comp, hk, ak, hg, ag in rows:
            exp_h = 1.0 / (1.0 + 10.0 ** (-(elo.get(hk, 1500.0) - elo.get(ak, 1500.0) + 55.0) / 400.0))
            obs = 1.0 if hg > ag else (0.5 if hg == ag else 0.0)
            sonuc[ad].append((exp_h - obs) ** 2)
            ec._elo_step(elo, comp, hk, ak, hg, ag)
    for bas in ("2021-01-01", "2024-01-01", "2025-01-01"):
        idx = [i for i, d in enumerate(tarihler) if d >= bas]
        a = [sonuc["1500"][i] for i in idx]
        b = [sonuc["baslangic"][i] for i in idx]
        fark = [y - x for x, y in zip(a, b, strict=True)]
        ort = sum(fark) / len(fark)
        se = math.sqrt(sum((f - ort) ** 2 for f in fark) / (len(fark) - 1) / len(fark))
        print(f"{bas}+  Brier 1500'den={sum(a) / len(a):.5f}  başlangıç puanlı={sum(b) / len(b):.5f}  "
              f"fark={ort:+.5f} (SE {se:.5f}) n={len(fark):,}")


def yedek_kur() -> None:
    ratings = ec.build_local_elo_from_archive(ARSIV, output_path=YEDEK, start_ratings=ec.load_elo_start_ratings(BASLANGIC))
    payload = json.loads(YEDEK.read_text(encoding="utf-8"))
    print(f"{len(ratings):,} kulüp, {payload['through_date']} -> {YEDEK.relative_to(ROOT)}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("komut", choices=["kur", "olc", "yedek-kur"])
    ap.add_argument("--eski-arsiv", type=Path, default=None, help="kur için: eski arşivin yolu (yoksa git geçmişi)")
    args = ap.parse_args()
    {"kur": lambda: kur(args.eski_arsiv), "olc": olc, "yedek-kur": yedek_kur}[args.komut]()


if __name__ == "__main__":
    main()
