#!/usr/bin/env python3
"""Arşiv takım kataloğu ile matches.csv adlarını karşılaştır, eşleşmeyeni kuyruğa yaz.

    python scripts/takim_karantina.py
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.takim_karantina import anahtar, kaydet, oku  # noqa: E402


def scan(matches_path: Path, catalog_path: Path, queue: Path) -> dict:
    mac = pd.read_csv(matches_path, usecols=["HomeTeam", "AwayTeam"])
    names = sorted(set(mac["HomeTeam"].dropna().astype(str)) | set(mac["AwayTeam"].dropna().astype(str)))
    cat = pd.read_csv(catalog_path)
    col = "takim" if "takim" in cat.columns else cat.columns[0]
    catalog_keys = {anahtar(x) for x in cat[col].dropna().astype(str)}
    # anahtar sütunu varsa onu da kabul et
    if "anahtar" in cat.columns:
        catalog_keys |= {anahtar(x) for x in cat["anahtar"].dropna().astype(str)}
    yeni = 0
    for name in names:
        if anahtar(name) in catalog_keys:
            continue
        if kaydet("matches_vs_arsiv_takimlar", name, baglam={"division_scan": True}, path=queue):
            yeni += 1
    return {"mac_tekil": len(names), "katalog": len(catalog_keys), "yeni_karantina": yeni, "kuyruk": len(oku(queue))}


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--maclar", type=Path, default=ROOT / "data" / "matches.csv")
    p.add_argument("--katalog", type=Path, default=ROOT / "data" / "arsiv" / "takimlar.csv.gz")
    p.add_argument("--kuyruk", type=Path, default=ROOT / "data" / "quarantine" / "takim_eslesme.jsonl")
    args = p.parse_args()
    if not args.katalog.is_file():
        print(f"katalog yok: {args.katalog}", file=sys.stderr)
        return 2
    out = scan(args.maclar, args.katalog, args.kuyruk)
    print(
        f"matches.csv tekil takım {out['mac_tekil']}; katalog anahtarı {out['katalog']}; "
        f"yeni kuyruk {out['yeni_karantina']}; kuyruk toplam {out['kuyruk']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
