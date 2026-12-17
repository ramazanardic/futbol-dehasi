"""İleri kayıt defteri (``data/ileri_kayit``) yalnız büyür: var olan bir satır silinemez ya da değiştirilemez.

Eski ``git diff --numstat`` denetimi ``.gz`` dosyalarında silmeyi göremiyordu (numstat ``-`` verir), sıkıştırmadan
önce çalışıyordu ve yalnız iki iş akışında vardı. Bu betik her ``<klasör>/<tür>`` için mantıksal akışı (önce
``<tür>.jsonl.gz``, ardından ``<tür>.jsonl``) açıp karşılaştırır: eski akış yeni akışın başı olmalıdır.

Tek izinli istisna, deponun tek kuralı: kadın futbolu satırları (``fixture_scope.excluded``) defterden çıkarılabilir.

Yeni satırların ``kayit_utc``'si de denetlenir: yazıldığı commit'ten (çalışma ağacında şimdiden) en çok 3 saat eski,
en çok 15 dakika ileri olabilir. Böylece "maç öncesi yazıldı" beyanı commit zamanıyla çapraz doğrulanır.

Kullanım:
  python scripts/defter_ekleme_denetimi.py                 # HEAD ile çalışma ağacı (iş akışı commit'ten önce)
  python scripts/defter_ekleme_denetimi.py --ref HEAD^1    # PR birleşme commit'i ile tabanı
  python scripts/defter_ekleme_denetimi.py --son-saat 30   # son 30 saatteki her commit ile ebeveyni (günlük CI)
"""
from __future__ import annotations

import argparse
import datetime as dt
import gzip
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
LEDGER = "data/ileri_kayit"
# Yeni satırın ``kayit_utc``'si yazıldığı commit'in (ya da şimdiki saatin) çevresinde olmalı. Geçmiş 30 saatte tüm
# türlerde fark birkaç dakika; sonuçlar en çok ~45 dk. Geriye tarihli satır (--simdi gibi) ve gelecek tarihli satır
# reddedilir. ``sonuclar`` maç sonrası gözlem, ``nesine_geriye`` bilinçli geriye dönük doldurma: alt sınır yok.
MAX_LAG = dt.timedelta(hours=3)
MAX_LEAD = dt.timedelta(minutes=15)
NO_LOWER_BOUND = {"sonuclar", "nesine_geriye"}


def _git(*args: str) -> bytes:
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True).stdout


def _stream_key(path: str) -> tuple[str, str] | None:
    p = PurePosixPath(path)
    name = p.name
    if name.endswith(".jsonl.gz"):
        return str(p.parent), name[: -len(".jsonl.gz")]
    if name.endswith(".jsonl"):
        return str(p.parent), name[: -len(".jsonl")]
    return None


def _assemble(files: dict[str, bytes]) -> dict[tuple[str, str], bytes]:
    """{yol: ham bayt} -> {(klasör, tür): açılmış akış}; ``.gz`` önce gelir (sıkıştırma onu düz dosyanın başına koyar)."""
    out: dict[tuple[str, str], list[tuple[int, bytes]]] = {}
    for path, raw in files.items():
        key = _stream_key(path)
        if key is None:
            continue
        gz = path.endswith(".gz")
        data = gzip.decompress(raw) if gz else raw
        out.setdefault(key, []).append((0 if gz else 1, data))
    return {k: b"".join(d for _, d in sorted(parts)) for k, parts in out.items()}


def files_at(ref: str, keys: set[tuple[str, str]] | None = None) -> dict[str, bytes]:
    names = _git("ls-tree", "-r", "--name-only", ref, "--", LEDGER).decode().split("\n")
    return {n: _git("show", f"{ref}:{n}") for n in names
            if n and _stream_key(n) and (keys is None or _stream_key(n) in keys)}


def files_in_tree() -> dict[str, bytes]:
    base = ROOT / LEDGER
    if not base.exists():
        return {}
    return {str(p.relative_to(ROOT).as_posix()): p.read_bytes() for p in base.rglob("*")
            if p.is_file() and _stream_key(p.name)}


def _excluded_line(line: bytes) -> bool:
    from quantfoot.data.fixture_scope import excluded

    try:
        row = json.loads(line)
    except ValueError:
        return False
    return isinstance(row, dict) and bool(excluded(row))


def _stamp(line: bytes) -> dt.datetime | None:
    try:
        row = json.loads(line)
        d = dt.datetime.fromisoformat(str(row["kayit_utc"]).replace("Z", "+00:00"))
    except (ValueError, KeyError, TypeError):
        return None
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


def time_errors(kind: str, added: list[bytes], ref: dt.datetime) -> list[str]:
    """Eklenen satırların kayıt saati, yazıldığı an (commit ya da şimdi) ile uyumlu mu."""
    late = early = 0
    sample = b""
    for line in added:
        t = _stamp(line)
        if t is None:
            continue
        if t > ref + MAX_LEAD:
            early += 1
            sample = sample or line
        elif kind not in NO_LOWER_BOUND and t < ref - MAX_LAG:
            late += 1
            sample = sample or line
    out = []
    if early:
        out.append(f"{early} yeni satırın kayıt saati yazıldığı andan sonra (gelecek tarihli)")
    if late:
        out.append(f"{late} yeni satırın kayıt saati yazıldığı andan {MAX_LAG} daha eski (geriye tarihli)")
    return [f"{e} (ör. {sample[:120]!r})" for e in out]


def compare(old: dict[tuple[str, str], bytes], new: dict[tuple[str, str], bytes],
            ref_time: dt.datetime | None = None) -> tuple[list[str], int]:
    """Hata satırları ve kural gereği çıkarılan (kadın futbolu) satır sayısı.

    ``ref_time`` verilirse eklenen satırların ``kayit_utc``'si de o ana göre denetlenir."""
    errors, purged = [], 0
    if ref_time is not None:
        for key, after in sorted(new.items()):
            before = old.get(key, b"")
            if after.startswith(before):
                added = after[len(before):].splitlines()
            else:
                gone = Counter(before.splitlines()) - Counter(after.splitlines())
                kept_n = len(before.splitlines()) - sum(gone.values())
                added = after.splitlines()[kept_n:]
            errors += [f"{key[0]}/{key[1]}: {e}" for e in time_errors(key[1], added, ref_time)]
    for key, before in sorted(old.items()):
        after = new.get(key, b"")
        if after.startswith(before):
            continue
        # CRLF -> LF gibi satır sonu dönüşümü içeriği değiştirmez; satırlar sonsuz karşılaştırılır
        old_lines = before.splitlines()
        new_lines = after.splitlines()
        removed = Counter(old_lines) - Counter(new_lines)
        bad = [ln for ln in removed.elements() if not _excluded_line(ln)]
        kept = list(old_lines)
        for ln in removed.elements():
            kept.remove(ln)
        name = f"{key[0]}/{key[1]}"
        if bad:
            errors.append(f"{name}: {len(bad)} satır silindi ya da değişti (ör. {bad[0][:120]!r})")
        elif new_lines[: len(kept)] != kept:
            errors.append(f"{name}: var olan satırların sırası değişti")
        else:
            purged += sum(removed.values())
    return errors, purged


def check_commit(sha: str) -> list[str]:
    parents = _git("rev-list", "--parents", "-n", "1", sha).decode().split()[1:]
    if not parents:
        return []  # sığ klonun sınırı ya da ilk commit: kıyaslanacak ebeveyn yok
    changed = _git("diff-tree", "--no-commit-id", "--name-only", "-r", parents[0], sha, "--", LEDGER)
    keys = {k for k in map(_stream_key, changed.decode().split("\n")) if k}
    if not keys:
        return []
    when = dt.datetime.fromtimestamp(int(_git("show", "-s", "--format=%ct", sha)), dt.timezone.utc)
    errors, _ = compare(_assemble(files_at(parents[0], keys)), _assemble(files_at(sha, keys)), when)
    return [f"{sha[:9]} {e}" for e in errors]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ref", default="HEAD", help="çalışma ağacının kıyaslanacağı commit")
    ap.add_argument("--son-saat", type=float, help="bu kadar saatteki her commit'i ebeveyniyle kıyasla")
    args = ap.parse_args(argv)
    if args.son_saat is not None:
        shas = _git("rev-list", f"--since={int(args.son_saat * 3600)} seconds ago", "HEAD", "--", LEDGER)
        errors = [e for sha in shas.decode().split() for e in check_commit(sha)]
        label = f"son {args.son_saat:g} saatteki commit'ler"
    else:
        errors, purged = compare(_assemble(files_at(args.ref)), _assemble(files_in_tree()),
                                 dt.datetime.now(dt.timezone.utc))
        label = f"{args.ref} ile çalışma ağacı"
        if purged:
            print(f"Bilgi: kadın futbolu kuralı gereği {purged} satır defterden çıkarıldı.")
    for e in errors:
        print(f"::error::{LEDGER} yalnız büyür: {e}")
    if not errors:
        print(f"Defter yalnız ekleme denetimi geçti ({label}).")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
