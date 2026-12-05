#!/usr/bin/env python3
"""Ek maç arşivinin özetini diskteki tablolardan yeniden üret veya doğrula."""
from __future__ import annotations

import argparse
from collections import Counter
import csv
from datetime import date
from functools import lru_cache
import gzip
import json
from pathlib import Path
import re
import sys
from typing import Iterator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.arsiv import team_key  # noqa: E402
from quantfoot.paths import atomic_write_json  # noqa: E402

ARCHIVE = ROOT / "data" / "arsiv" / "maclar.csv.gz"
MATCH_FIELDS = {"tarih", "sezon", "yarisma", "tur", "ev", "dep", "iy_ev", "iy_dep", "kaynak"}
PROVENANCE_FIELDS = ("kaynak_ham_satir", "tekrar_ayiklanan")


def read_rows(path: Path, required: set[str]) -> Iterator[dict[str, str]]:
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        if not required.issubset(fields) or len(fields) != len(set(fields)):
            raise ValueError(f"{path.name}: beklenen tekil CSV sütunları bulunamadı")
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"{path.name}:{reader.line_num}: sütun sayısı başlıkla uyuşmuyor")
            yield row


def count_tables(archive: Path) -> dict:
    types: Counter[str] = Counter()
    sources: Counter[str] = Counter()
    competitions: dict[str, str] = {}
    competition_seasons: set[tuple[str, str]] = set()
    teams: set[str] = set()
    years: set[str] = set()
    half_scores = undated = 0
    normalized = lru_cache(maxsize=32768)(team_key)
    parsed_year = lru_cache(maxsize=65536)(lambda raw: date.fromisoformat(raw).year)
    for row in read_rows(archive, MATCH_FIELDS):
        comp, typ, source = (row[key].strip() for key in ("yarisma", "tur", "kaynak"))
        if not comp or not typ or not source:
            raise ValueError(f"{archive.name}: yarışma, tür veya kaynak alanı boş")
        if competitions.setdefault(comp, typ) != typ:
            raise ValueError(f"{archive.name}: {comp} için birden fazla yarışma türü var")
        types[typ] += 1
        sources[source] += 1
        season, raw_date = (row[key].strip() for key in ("sezon", "tarih"))
        if season:
            competition_seasons.add((comp, season))
        if raw_date:
            years.add(str(parsed_year(raw_date)).zfill(4))
        else:
            undated += 1
            if match := re.match(r"[0-9]{4}", season):
                years.add(match[0])
        teams.update(filter(None, (normalized(row["ev"]), normalized(row["dep"]))))
        half_scores += bool(row["iy_ev"].strip() and row["iy_dep"].strip())
    result = {
        "mac": sum(sources.values()),
        "yarisma": len(competitions),
        "takim": len(teams),
        "yil_araligi": [min(years), max(years)] if years else [],
        "yil_sayisi": len(years),
        "turlere_gore_mac": dict(sorted(types.items())),
        "turlere_gore_yarisma": dict(sorted(Counter(competitions.values()).items())),
        "kaynaga_gore_mac": dict(sorted(sources.items())),
        "iy_skoru_olan_mac": half_scores,
        "yarisma_sezon_cifti": len(competition_seasons),
        "tarihsiz_mac": undated,
    }
    player_rows = archive.with_name("oyuncular.csv.gz")
    if player_rows.is_file():
        player_sources = Counter(row["kaynak"] for row in read_rows(player_rows, {"kaynak"}))
        result["oyuncu_satiri"] = sum(player_sources.values())
        result["oyuncu_satiri_kaynaga_gore"] = dict(sorted(player_sources.items()))
    player_bios = archive.with_name("oyuncu_kunye.csv.gz")
    if player_bios.is_file():
        result["oyuncu_kunye"] = sum(1 for _ in read_rows(player_bios, {"oyuncu"}))
    return result


def summary_path(archive: Path) -> Path:
    return archive.with_name("ozet.json" if archive.name == ARCHIVE.name else f"{archive.name}.ozet.json")


def read_summary(path: Path) -> dict:
    if not path.exists():
        return {}
    result = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(result, dict):
        raise ValueError(f"{path.name}: özet bir JSON nesnesi olmalı")
    return result


def refresh_summary(archive: Path, *, out: Path | None = None, provenance: dict | None = None) -> dict:
    target = out if out is not None else summary_path(archive)
    if target.resolve() == archive.resolve():
        raise ValueError("Özet yolu maç arşiviyle aynı olamaz")
    if any(target.resolve() == archive.with_name(name).resolve()
           for name in ("oyuncular.csv.gz", "oyuncu_kunye.csv.gz", "takimlar.csv.gz", "yarismalar.csv")):
        raise ValueError("Özet yolu arşivin kaynak tablolarından biri olamaz")
    snapshot = count_tables(archive)
    existing = read_summary(target)
    metadata = existing if provenance is None else provenance
    result = {**{key: metadata[key] for key in PROVENANCE_FIELDS if key in metadata}, **snapshot}
    if existing != result or not target.exists():
        atomic_write_json(target, result, indent=1, trailing_newline=True)
    return result


def summary_differences(archive: Path, out: Path | None = None) -> list[str]:
    current = count_tables(archive)
    target = out if out is not None else summary_path(archive)
    saved = read_summary(target)
    if not target.exists():
        return [f"{target.name} bulunamadı"]
    return [
        f"{key}: özet={saved.get(key)!r}; tablolardan hesaplanan={current.get(key)!r}"
        for key in sorted(set(saved) | set(current))
        if key not in PROVENANCE_FIELDS and (key not in saved or key not in current or saved[key] != current[key])
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arsiv", type=Path, default=ARCHIVE)
    parser.add_argument("--ozet", type=Path)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--kontrol", action="store_true", help="Yazmadan karşılaştır; farkta çıkış kodu 1")
    modes.add_argument("--yaz", action="store_true", help="Yalnızca özet JSON dosyasını güncelle")
    args = parser.parse_args(argv)
    try:
        if args.kontrol:
            differences = summary_differences(args.arsiv, args.ozet)
            if differences:
                print("Arşiv özeti uyuşmuyor:\n" + "\n".join(differences), file=sys.stderr)
                return 1
            print("Arşiv özeti tablolardaki sayımlarla eşleşiyor.")
        else:
            report = refresh_summary(args.arsiv, out=args.ozet)
            print(f"Arşiv özeti hazır: {report['mac']} maç kaydı, {report['tarihsiz_mac']} tarihsiz kayıt.")
    except (OSError, EOFError, ValueError, csv.Error) as exc:
        print(f"Arşiv özeti denetlenemedi: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
