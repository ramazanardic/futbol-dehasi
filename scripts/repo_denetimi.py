"""Salt okunur depo denetimi. Kesin hatalar çıkış kodunu değiştirir."""
from __future__ import annotations

import json
import posixpath
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = re.compile(r"\bscripts/[\w.-]+\.(?:py|ps1)\b")
LINK = re.compile(r"\]\((?:<([^>]+)>|([^\s)]+))(?:\s+\"[^\"]*\")?\)")
TEXT = {".py", ".md", ".toml", ".ps1", ".yml", ".yaml", ".sh"}


def audit(root: Path, files: set[str]) -> tuple[list[str], list[str]]:
    errors, review = [], []
    directories = {p.as_posix() for f in files for p in Path(f).parents}
    callers = {}
    for name in sorted(files):
        path = root / name
        if not path.is_file():
            errors.append(f"{name} diskte yok")
            continue
        if re.fullmatch(r"(?:degerlendirme|docs/research/2026-11-degerlendirme)/\d{4}-\d{2}-\d{2}\.(json|md)", name):
            other = path.with_suffix(".md" if path.suffix == ".json" else ".json")
            if other.relative_to(root).as_posix() not in files:
                errors.append(f"{name} eş dosyası eksik")
            if path.suffix == ".json":
                try:
                    data = json.loads(path.read_text(encoding="utf-8"))
                except ValueError:
                    errors.append(f"{name} geçersiz JSON")
                    continue
                if not isinstance(data, dict) or not (data.get("ais") or data.get("matches")):
                    errors.append(f"{name} boş değerlendirme")
        if path.suffix not in TEXT and name != "Makefile":
            continue
        body = path.read_text(encoding="utf-8")
        if path.suffix == ".md":
            for link in LINK.finditer(body):
                url = urlsplit(link[1] or link[2])
                if url.scheme or url.netloc or not url.path:
                    continue
                target = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path))).lstrip("/")
                if target not in files and target not in directories:
                    errors.append(f"{name} bağlantı hedefi yok → {target}")
        if name.startswith(("docs/research/", "reports/", "tests/")) or name == "scripts/README.md":
            continue
        if name.startswith(".github/workflows/") or name == "Makefile" or path.suffix == ".md":
            for line in body.splitlines():
                if path.suffix != ".md" and line.lstrip().startswith("#"):
                    continue
                for ref in SCRIPT.findall(line):
                    if ref not in files:
                        errors.append(f"{name} eksik betik → {ref}")
        for word in set(re.findall(r"\b\w+\b", body)):
            callers.setdefault(word, set()).add(name)
    code_map = "docs/KOD_HARITASI.md"
    if code_map in files and (root / code_map).is_file():
        modules = {f for f in files if f.startswith("src/quantfoot/") and f.endswith(".py")
                   and not f.endswith("/__init__.py")}
        links = {m[1] for m in re.finditer(r"\]\(\.\./(src/quantfoot/[\w/]+\.py)\)",
                                         (root / code_map).read_text(encoding="utf-8"))}
        for missing in sorted(modules - links):
            errors.append(f"{code_map} eksik modül → {missing}")
    for name in sorted(files):
        p = Path(name)
        if name.startswith("scripts/") and p.suffix in {".py", ".ps1"} and not callers.get(p.stem, set()) - {name}:
            review.append(f"{name} için katalog ve testler dışında kullanım izi bulunamadı")
    return errors, review


def check_repo():
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    return audit(ROOT, set(files) - {""})


if __name__ == "__main__":
    errors, review = check_repo()
    for item in errors:
        print("HATA", item)
    for item in review:
        print("İNCELE", item)
    print(f"{len(errors)} hata, {len(review)} inceleme adayı")
    raise SystemExit(int(bool(errors)))
