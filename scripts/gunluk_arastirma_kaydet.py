#!/usr/bin/env python3
"""Günlük maç araştırmasını depoya kalıcı kaydeder: ``reports/daily/<tarih>/``.

    python scripts/gunluk_arastirma_kaydet.py                      # bugün (TSİ)
    python scripts/gunluk_arastirma_kaydet.py --tarih 2026-12-18 --ek maclar.md

``scripts/gunun_maclari.py`` çıktısı ``tahminler/gunluk/<tarih>/`` altında kalır ve git'e girmez. Araştırma bitince bu
komut ``rapor.md`` ile ``arastirma.json`` dosyasını ``reports/daily/<tarih>/`` altına kopyalar, ``kapsam.json``
(hangi başlığın kaç maçta bulunamadığı) yazar ve yoksa kısa bir ``README.md`` oluşturur. ``--ek`` ile verilen
dosyalar (örn. maç maç rapor) da kopyalanır. Kadın futbolu girdisi (AGENTS.md) kaydedilmez. Sonra ayrı bir PR açılır.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import gunun_maclari as G  # noqa: E402

HEDEF_KOK = G.ROOT / "reports" / "daily"


def kapsam(data: dict) -> tuple[dict, list[dict]]:
    """Kadın futbolu girdilerini atar, araştırılan maçlarda boş kalan başlıkları sayar."""
    rows = [e for e in data.get("maclar") or [] if isinstance(e, dict)]
    kept = [e for e in rows if not G._research_excluded(e)]
    researched = [e for e in kept if any(G._research_found(v) for v in (e.get("arastirma") or {}).values())]
    missing = {}
    for key, (label, _) in G.ARASTIRMA_BASLIKLARI.items():
        n = sum(1 for e in researched if not G._research_found((e.get("arastirma") or {}).get(key)))
        if n:
            missing[label] = n
    return {
        "tarih": data.get("tarih"),
        "mac_sayisi": len(kept),
        "arastirilan_mac": len(researched),
        "arastirilmayan_mac": len(kept) - len(researched),
        "kural_geregi_cikarilan": len(rows) - len(kept),
        "bulunamayan_basliklar": dict(sorted(missing.items(), key=lambda kv: -kv[1])),
    }, kept


def readme(tarih: str, k: dict, files: list[str]) -> str:
    lines = [f"# {tarih} maç araştırması", "",
             f"{k['mac_sayisi']} erkek futbolu maçı; {k['arastirilan_mac']} maçta web araştırması var. "
             "Bu sabit bir araştırma kaydıdır; maç sonrası güncellenmez.", "", "| Dosya | İçerik |", "|---|---|"]
    about = {"rapor.md": "Motor çıktısı ve araştırma, maç maç.", "arastirma.json": "Maçların araştırma notları.",
             "kapsam.json": "Hangi başlığın kaç maçta bulunamadığı."}
    lines += [f"| [{f}]({f}) | {about.get(f, 'Ek rapor.')} |" for f in files]
    if k["bulunamayan_basliklar"]:
        lines += ["", "Bulunamayanlar (araştırılan maçlar içinde): "
                  + ", ".join(f"{lbl} {n}" for lbl, n in k["bulunamayan_basliklar"].items()) + "."]
    return "\n".join(lines) + "\n"


def kaydet(tarih: str, kaynak: Path, hedef: Path, ek: list[Path], uzerine_yaz: bool = False) -> dict:
    src = kaynak / "arastirma.json"
    if not src.exists():
        raise SystemExit(f"{src} yok: önce scripts/gunun_maclari.py çalıştırılıp araştırma doldurulmalı")
    data = json.loads(src.read_text(encoding="utf-8"))
    k, kept = kapsam(data)
    hedef.mkdir(parents=True, exist_ok=True)
    (hedef / "arastirma.json").write_text(json.dumps({**data, "maclar": kept}, ensure_ascii=False, indent=1) + "\n",
                                          encoding="utf-8")
    (hedef / "kapsam.json").write_text(json.dumps(k, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    files = ["arastirma.json", "kapsam.json"]
    if (kaynak / "rapor.md").exists():
        shutil.copyfile(kaynak / "rapor.md", hedef / "rapor.md")
        files.insert(0, "rapor.md")
    for p in ek:
        if p.resolve() != (hedef / p.name).resolve():
            shutil.copyfile(p, hedef / p.name)
        files.append(p.name)
    if uzerine_yaz or not (hedef / "README.md").exists():
        (hedef / "README.md").write_text(readme(tarih, k, files), encoding="utf-8")
    return k


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--tarih", help="YYYY-MM-DD, TSİ (varsayılan bugün)")
    ap.add_argument("--kaynak", type=Path, help="varsayılan tahminler/gunluk/<tarih>")
    ap.add_argument("--hedef", type=Path, help="varsayılan reports/daily/<tarih>")
    ap.add_argument("--ek", type=Path, nargs="*", default=[], help="ayrıca kopyalanacak dosyalar")
    ap.add_argument("--uzerine-yaz", action="store_true", help="var olan README.md'yi yeniden yaz")
    a = ap.parse_args(argv)
    tarih = a.tarih or dt.datetime.now(G.TSI).date().isoformat()
    k = kaydet(tarih, a.kaynak or G.OUT_ROOT / tarih, a.hedef or HEDEF_KOK / tarih, a.ek, a.uzerine_yaz)
    print(json.dumps(k, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
