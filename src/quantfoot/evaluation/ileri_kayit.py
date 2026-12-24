"""İleriye dönük tahmin defteri: motorun gerçek (maç öncesi kaydedilmiş) başarısı.

Geçmiş test (backtest) modeli kurarken görülen veriye dokunabilir; bu defter dokunamaz. Her tahmin maçtan önce zaman
damgasıyla yazılır, sonuç maçtan sonra ayrı dosyaya eklenir ve ölçüm yalnız ikisinin birleşiminden yapılır.

Dosyalar ``data/ileri_kayit/<YYYY-AA>/`` altında, başlama ayına göre (TSİ) bölünmüş, **yalnız eklenen** JSON satırları:

* ``tahminler.jsonl``  maç başına tek satır: ilk kayıt anındaki keskin fiyat, Kapanış ve Yarı Motoru olasılıkları
* ``fiyatlar.jsonl``   başlamadan önce keskin fiyatın her değişimi; başlamadan önceki son satır = kapanış fiyatı
* ``secimler.jsonl``   Nesine değer listesi ve maç başına tercih (alınan oran, o anki adil olasılık)
* ``nesine.jsonl[.gz]``     eşleşen maçın Nesine oranları (MS, 2,5, İY, İY/MS; yalnız değişince) ve motorun aynı andaki
                       olasılığı, adil oranı ve EV'si
* ``uyari.jsonl``     anlık Nesine gecikme uyarıları (kaldırılan ``nesine-uyari`` işi yazıyordu; geçmiş satırlar okunur)
* ``sonuclar.jsonl``   ESPN veya LiveScore ile doğrulanmış tam maç (ve varsa ilk yarı) skoru
* ``calisma.jsonl``    her çalışmanın özeti (kaç kayıt, hangi kaynak erişilemedi)

Bir satır bir kez yazılır; düzeltme gerekirse yeni satır eklenir, eskisi silinmez. Ölçüm: isabet, Brier, log-loss,
kalibrasyon, kapanış oranına göre CLV ve sabit 1 birimlik bahisle sanal kâr/zarar.
"""

from __future__ import annotations

from quantfoot.data.fixture_scope import excluded
from quantfoot.markets.selection_policy import MAX_SHARP_AGE_H, valid_market_odds
import datetime as dt
import gzip
import hashlib
import json
import math
import re
import tempfile
from collections import defaultdict
from contextlib import nullcontext
from dataclasses import dataclass, field as dc_field
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

NESINE_ROTATE_BYTES = 32 * 1024 * 1024
TSI = dt.timezone(dt.timedelta(hours=3))
RESULT_WAIT_MINUTES = 90
RESULT_LOOKBACK_DAYS = 10
KINDS = ("meta_golge", "pro", "pro_golge", "pro_xg", "tahminler", "fiyatlar", "secimler", "sonuclar", "calisma", "kadro",  # kadro: scripts/ilk11_guncelle.py
         "nesine", "uyari", "mac_onu", "kor_pazar", "faz6_golge",
         "global_secim")  # global_secim: global fiyat kuralının maç öncesi seçimleri (quantfoot.markets.global_fiyat)  # uyari: geçmiş anlık Nesine uyarıları (yazan iş Aralık 2026'da kaldırıldı)
# Geçersiz sayılan seçimler: satır defterde kalır (defter yalnız büyür), karnelere girmez. Anahtar satırı tek başına
# belirler: (maç kimliği, tür, seçim, kayıt anı). Buraya yalnız depo sahibinin onayladığı satır eklenir.
GECERSIZ_SECIMLER = {
    ("202612211100-bac-ninh-fc-dong-a-thanh-hoa", "deger", "MS 2", "2026-12-21T09:46:26.683829+00:00"):
        "66 dakikalık eski borsa fiyatıyla değer sanıldı; 6 dakikalık fiyatla beklenen getiri -%27 idi",
}
DAILY_KINDS = frozenset({"kor_pazar"})  # günlük klasöre yazılabilen tek tür; diğerleri yalnız YYYY-AA
FOLDER_MONTH = re.compile(r"\d{4}-\d{2}")
FOLDER_DAY = re.compile(r"\d{4}-\d{2}-\d{2}")
HTFT = ("1/1", "1/0", "1/2", "0/1", "0/0", "0/2", "2/1", "2/0", "2/2")



# Saklanan pazarlar. "Alt", "Yok" tümleyenidir; dosyayı küçük tutmak için yazılmaz.
SHARED_GOAL_KEYS = ("1.5 Üst", "2.5 Üst", "3.5 Üst", "4.5 Üst", "KG Var", "Ev 1.5 Üst", "Dep 1.5 Üst")
KAPANIS_KEYS = ("MS 1", "MS X", "MS 2", *SHARED_GOAL_KEYS)
# İY ve 2Y skoru: 0..3 her taraf + "Diğer" (Yarı Motoru'nun yazdığı 17 hücre; tümü olmadan ölçülmez).
HALF_SCORE_CELLS = tuple(f"{x}-{y}" for x in range(4) for y in range(4)) + ("Diğer",)
GOAL_RANGE_KEYS = ("0-1 Gol", "2-3 Gol", "4-5 Gol", "6+ Gol")
YARI_KEYS = ("2Y 1", "2Y X", "2Y 2", "İY 1", "İY X", "İY 2", *(f"İY/MS {x}" for x in HTFT), "İY 1.5 Üst", "2Y 1.5 Üst",
             "İki Yarıda KG Var", "5.5 Üst", "6.5 Üst", *(f"İY Skor {c}" for c in HALF_SCORE_CELLS),
             *(f"2Y Skor {c}" for c in HALF_SCORE_CELLS), "İY 0.5 Üst", "İY KG Var", "2Y KG Var", "İki Yarıda 1.5 Üst",
             *GOAL_RANGE_KEYS)

# Ölçüm grupları: (ad, motor alanı, seçimler). Tek seçimli grup ikili pazardır (olur / olmaz).
GROUPS: tuple[tuple[str, str, tuple[str, ...]], ...] = (
    ("MS (1X2)", "kapanis", ("MS 1", "MS X", "MS 2")),
    ("1.5 Alt/Üst", "kapanis", ("1.5 Üst",)),
    ("2.5 Alt/Üst", "kapanis", ("2.5 Üst",)),
    ("3.5 Alt/Üst", "kapanis", ("3.5 Üst",)),
    ("KG", "kapanis", ("KG Var",)),
    ("Ev 1.5 Üst", "kapanis", ("Ev 1.5 Üst",)),
    ("Dep 1.5 Üst", "kapanis", ("Dep 1.5 Üst",)),
    ("İY (1X2)", "yari", ("İY 1", "İY X", "İY 2")),
    ("2Y (1X2)", "yari", ("2Y 1", "2Y X", "2Y 2")),
    ("İY/MS", "yari", tuple(f"İY/MS {x}" for x in HTFT)),
    ("İY 1.5 Üst", "yari", ("İY 1.5 Üst",)),
    ("2Y 1.5 Üst", "yari", ("2Y 1.5 Üst",)),
    ("İki Yarıda KG", "yari", ("İki Yarıda KG Var",)),
    ("5.5 Alt/Üst", "yari", ("5.5 Üst",)),
    ("6.5 Alt/Üst", "yari", ("6.5 Üst",)),
    ("İY 0.5 Üst", "yari", ("İY 0.5 Üst",)),
    ("İY KG", "yari", ("İY KG Var",)),
    ("2Y KG", "yari", ("2Y KG Var",)),
    ("İki Yarıda 1.5 Üst", "yari", ("İki Yarıda 1.5 Üst",)),
    ("Gol aralığı", "yari", GOAL_RANGE_KEYS),
    ("İY skoru", "yari", tuple(f"İY Skor {c}" for c in HALF_SCORE_CELLS)),
    ("2Y skoru", "yari", tuple(f"2Y Skor {c}" for c in HALF_SCORE_CELLS)),
)
SMALL_SAMPLE = 300          # bundan az sonuçlanmış maçta "örneklem küçük" uyarısı
SMALL_BETS = 200            # bahis türünde aynı uyarı
CAL_BANDS = tuple(i / 10 for i in range(11))
EPS = 1e-12


# ------------------------------------------------------------------------------------------------ defter (yalnız ekleme)
def ledger_files(root: Path, filename: str) -> list[Path]:
    """Her bölümde önce arşiv, sonra sonradan eklenen düz satırlar."""
    plain = list(root.glob(f"*/{filename}"))
    if filename == "nesine.jsonl":
        # A reader may be the first command after an interrupted rotation.
        plain = [p for p in plain if not _already_archived(p)]
    return sorted(
        [*root.glob(f"*/{filename}.gz"), *plain],
        key=lambda p: (p.parent.name, p.suffix != ".gz"),
    )


def _partition_lock(path: Path):
    from filelock import FileLock

    return FileLock(str(path) + ".lock", timeout=60)


def _receipt(blob: bytes, raw: bytes) -> bytes:
    return hashlib.sha256(blob).digest() + hashlib.sha256(raw).digest()


def _already_archived(path: Path) -> bool:
    pending = path.with_suffix(".rotate.tmp")
    archive = path.with_suffix(".jsonl.gz")
    return (pending.exists() and archive.exists()
            and pending.read_bytes() == _receipt(archive.read_bytes(), path.read_bytes()))


def _archive_nesine(path: Path) -> Path:
    """Caller holds the writer lock. Preserve duplicate observations, including identical batches."""
    archive = path.with_suffix(".jsonl.gz")
    pending = path.with_suffix(".rotate.tmp")
    raw = path.read_bytes()
    if not raw.endswith(b"\n"):
        raise ValueError(f"Eksik son satır: {path}")
    old = archive.read_bytes() if archive.exists() else b""
    previous = gzip.decompress(old) if old else b""
    if previous and not previous.endswith(b"\n"):
        raise ValueError(f"Eksik son satır: {archive}")

    # A stop between replace and unlink leaves both files. Only a matching transaction
    # proves a retry. Comparing suffixes would silently lose genuinely repeated rows.
    if _already_archived(path) and previous.endswith(raw):
        path.unlink()
        pending.unlink()
        return archive

    with tempfile.NamedTemporaryFile(dir=path.parent, suffix=".tmp", delete=False) as f:
        stage = Path(f.name)
    try:
        with stage.open("wb") as f:
            f.write(old)  # preserve existing gzip members byte-for-byte
            with gzip.GzipFile(filename="", mode="wb", fileobj=f, mtime=0, compresslevel=6) as member:
                member.write(raw)
        candidate = stage.read_bytes()
        if gzip.decompress(candidate) != previous + raw:
            raise OSError(f"Nesine arşivi doğrulanamadı: {path}")
        pending.write_bytes(_receipt(candidate, raw))
        stage.replace(archive)
        path.unlink()
        pending.unlink()
    finally:
        stage.unlink(missing_ok=True)
    return archive


class Ledger:
    """``root/<YYYY-AA>/<tür>.jsonl`` dosyaları. Yalnız ekler; var olan satırı değiştiren yöntem yoktur."""

    def __init__(self, root: Path | str):
        self.root = Path(root)
        self.bad_lines: dict[str, int] = {}  # tür -> son okumada atlanan bozuk satır sayısı (yarım JSON, nesne değil)

    def path(self, kind: str, month: str) -> Path:
        if kind not in KINDS:
            raise ValueError(f"bilinmeyen tür: {kind}")
        return self.root / month / f"{kind}.jsonl"

    def append(self, kind: str, rows: Iterable[Mapping[str, Any]], month_of=None) -> int:
        """Satırları ay dosyalarının sonuna ekler. ``month_of(row)`` ayı verir (varsayılan: başlama ayı, TSİ)."""
        month_of = month_of or (lambda r: month_key(r["kickoff_utc"]))
        by_month: dict[str, list[str]] = defaultdict(list)
        for r in rows:
            by_month[month_of(r)].append(json.dumps(r, ensure_ascii=False, sort_keys=True))
        allowed = FOLDER_DAY if kind in DAILY_KINDS else FOLDER_MONTH
        wrong = sorted(m for m in by_month if not (FOLDER_MONTH.fullmatch(m) or allowed.fullmatch(m)))
        if wrong:  # tek kanonik düzen: ay klasörü; günlük klasör yalnız DAILY_KINDS için (hiçbir satır yazılmaz)
            raise ValueError(f"{kind} için geçersiz klasör: {', '.join(wrong)}")
        n = 0
        for month, lines in sorted(by_month.items()):
            p = self.path(kind, month)
            p.parent.mkdir(parents=True, exist_ok=True)
            with _partition_lock(p) if kind == "nesine" else nullcontext():
                if kind == "nesine" and p.with_suffix(".rotate.tmp").exists():
                    if p.exists():
                        _archive_nesine(p)
                    else:
                        p.with_suffix(".rotate.tmp").unlink()
                with p.open("a", encoding="utf-8") as fh:
                    for line in lines:
                        fh.write(line + "\n")
                        n += 1
        return n

    def read(self, kind: str) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        self.bad_lines[kind] = 0
        if not self.root.exists():
            return out
        for p in ledger_files(self.root, f"{kind}.jsonl"):
            opener = gzip.open if p.suffix == ".gz" else open
            try:
                with opener(p, "rt", encoding="utf-8") as fh:
                    for line in fh:
                        line = line.strip()
                        if not line:
                            continue
                        try:
                            row = json.loads(line)
                        except ValueError:
                            row = None  # yarım kalmış satır (yazma kesildi): ölçüme girmez, dosya yine değiştirilmez
                        if not isinstance(row, dict):
                            self.bad_lines[kind] += 1
                            continue
                        if kind == "nesine" and isinstance(row.get("oranlar"), dict):
                            # 17 Ara 2026 öncesi MS + KG oranları yanlış sonuç adıyla yazıldı; dosya değişmez, okurken düzelir
                            from quantfoot.markets.nesine_deger import PRE_IY, ms_kg_duzelt

                            duz = ms_kg_duzelt(row["oranlar"], row.get("kayit_utc"))
                            # ``ev`` kayıt anında yanlış adlı orandan hesaplandı; motor_p doğru adla yazıldığı için
                            # düzelen her oranın ev'i aynı formülle (oran × motor_p − 1) yeniden kurulur
                            ev, mp = row.get("ev"), row.get("motor_p")
                            if isinstance(ev, dict) and isinstance(mp, dict):
                                for k, o in duz.items():
                                    if o != row["oranlar"].get(k) and k in ev and isinstance(mp.get(k), (int, float)):
                                        ev[k] = round(float(o) * float(mp[k]) - 1.0, 4)
                            row["oranlar"] = duz
                            # 24 Ara 2026 öncesi 30 satırda başka bir üçlü pazar (586, 3) İY sanıldı: o oranlar okunmaz
                            kimlik = row.get("pazar_kimlik")
                            if isinstance(kimlik, dict) and kimlik.get("iy") not in (None, PRE_IY):
                                for alan in ("oranlar", "ev"):
                                    if isinstance(row.get(alan), dict):
                                        row[alan] = {k: v for k, v in row[alan].items()
                                                     if k not in ("İY 1", "İY X", "İY 2")}
                        out.append(row)
            except (OSError, EOFError):
                self.bad_lines[kind] += 1  # okunamayan dosya (bozuk gzip): sessizce kaybolmasın
                continue
        return out

    def compress_nesine(self, current_month: str) -> list[Path]:
        """Biten ayları ve 32 MiB büyüklüğe ulaşan Nesine bölümlerini kayıpsız arşivle."""
        if not FOLDER_MONTH.fullmatch(current_month):
            raise ValueError(current_month)
        changed = []
        for p in sorted(self.root.glob("*/nesine.jsonl")):
            month = p.parent.name
            if not FOLDER_MONTH.fullmatch(month):
                continue
            with _partition_lock(p):
                if not p.exists() or not p.stat().st_size:
                    continue
                if month < current_month or p.stat().st_size >= NESINE_ROTATE_BYTES or p.with_suffix(".rotate.tmp").exists():
                    changed.extend([p, _archive_nesine(p)])
        return changed

    def compress_old_days(self, kind: str, before_day: str) -> list[Path]:
        """``before_day`` (YYYY-MM-DD) öncesi günlük klasörlerdeki düz ``.jsonl`` dosyalarını ``.jsonl.gz`` yapar."""
        if not self.root.exists():
            return []
        changed: list[Path] = []
        for p in sorted(self.root.glob(f"*/{kind}.jsonl")):
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.parent.name) or p.parent.name >= before_day:
                continue
            raw_bytes = p.read_bytes()
            gz = p.with_name(p.name + ".gz")
            previous = gzip.decompress(gz.read_bytes()) if gz.exists() else b""
            # A retry after publication but before removal must not append the same partition twice.
            if not gz.exists() or not previous.endswith(raw_bytes):
                content = previous + raw_bytes
                with tempfile.NamedTemporaryFile(dir=gz.parent, prefix=gz.name, suffix=".tmp", delete=False) as raw:
                    stage = Path(raw.name)
                    try:
                        with gzip.GzipFile(fileobj=raw, mode="wb", mtime=0, filename="") as fh:
                            fh.write(content)
                    except BaseException:
                        raw.close()
                        stage.unlink(missing_ok=True)
                        raise
                try:
                    if gzip.decompress(stage.read_bytes()) != content:
                        raise OSError("Compressed ledger bytes differ from the original archive and appended partition")
                    stage.replace(gz)
                finally:
                    stage.unlink(missing_ok=True)
            p.unlink()
            changed.extend([p, gz])
        return changed

    def nesine_identities(self) -> tuple[dict[str, str], dict[str, str]]:
        """Kod -> tekil tahmin ve mükerrer ID -> asıl ID. Ham defter değişmez."""
        predictions = first_by_id(self.read("tahminler"))
        by_code: dict[str, set[str]] = defaultdict(set)
        by_id: dict[str, set[str]] = defaultdict(set)
        for row in self.read("nesine") + self.read("secimler"):
            mid, code = row.get("id"), row.get("nesine_kod")
            if mid in predictions and code is not None:
                code = str(code)
                by_code[code].add(mid)
                by_id[mid].add(code)
        canonical, duplicates = {}, {}
        for code, ids in by_code.items():
            if any(len(by_id[mid]) != 1 for mid in ids):
                continue  # çelişkili kimliği otomatik birleştirme
            try:
                times = [utc(predictions[mid]["kickoff_utc"]) for mid in ids]
                if max(times) - min(times) > dt.timedelta(minutes=5):
                    continue  # saat değişikliği, ayrı inceleme gerektirir
                mid = min(ids, key=lambda x: (utc(predictions[x]["kayit_utc"]), x))
            except (KeyError, TypeError, ValueError):
                continue
            canonical[code] = mid
            duplicates.update({other: mid for other in ids - {mid}})
        # Identical fixture, different feed spellings. Never infer identity from a score alone.
        from quantfoot.data.fixture_identity import fixture_key

        from quantfoot.data.livescore_pairs import PAIRS

        events = defaultdict(set)
        for row in self.read("sonuclar"):
            for field in ("espn_event", "livescore_event"):
                if row.get(field):
                    events[row["id"]].add((field, str(row[field])))
        groups = defaultdict(list)
        for mid, row in predictions.items():
            if excluded(row):
                continue
            pair = fixture_key(row)
            if not pair or not row.get("kayit_utc") or not row.get("kickoff_utc"):
                continue
            try:
                groups[utc(row["kickoff_utc"]), PAIRS.get(pair, pair)].append((utc(row["kayit_utc"]), mid))
            except (TypeError, ValueError):
                continue
        for members in groups.values():
            if len(members) < 2:
                continue
            ids = {mid for _, mid in members}
            if any(mid in duplicates for mid in ids):
                continue
            codes = set().union(*(by_id[mid] for mid in ids))
            event_ids = set().union(*(events[mid] for mid in ids))
            leagues = {predictions[mid]["lig"] for mid in ids if predictions[mid].get("lig")}
            if len(codes) > 1 or len(event_ids) > 1 or len(leagues) > 1:
                continue
            spellings = {(predictions[mid]["home"], predictions[mid]["away"]) for mid in ids}
            if len(spellings) != len(ids):
                # Two raw IDs for identical input without a common provider code remain ambiguous.
                continue
            first = min(members)[1]
            duplicates.update({mid: first for mid in ids if mid != first})
        # Aynı dakika, farklı yazım ("SS Monopoli" / "S.S. Monopoli 1966"): ad + fiyat kanıtı; kaynaklar çelişirse birleşmez.
        from quantfoot.data.fixture_identity import ayni_an_ayni_fiyat, same_fixture_names

        slots = defaultdict(list)
        for mid, row in predictions.items():
            if mid in duplicates or excluded(row) or not all(row.get(k) for k in ("home", "away", "kayit_utc", "x12")):
                continue
            try:
                slots[utc(row["kickoff_utc"])].append((utc(row["kayit_utc"]), mid))
            except (KeyError, TypeError, ValueError):
                continue
        members_of = defaultdict(set)
        for mid, base in duplicates.items():
            members_of[base].add(mid)
        for members in slots.values():
            members.sort()
            for i, (_, base) in enumerate(members):
                if base in duplicates:
                    continue
                a = predictions[base]
                for _, mid in members[i + 1:]:
                    b = predictions[mid]
                    names = a["home"], a["away"], b["home"], b["away"], a["x12"], b["x12"]
                    if mid in duplicates or not (same_fixture_names(*names) or ayni_an_ayni_fiyat(*names)):
                        continue
                    ids = {base, mid} | members_of[base] | members_of[mid]
                    codes = set().union(*(by_id[x] for x in ids))
                    providers = [field for field, _ in set().union(*(events[x] for x in ids))]
                    leagues = {predictions[x]["lig"] for x in ids if predictions[x].get("lig")}
                    if len(codes) > 1 or len(providers) != len(set(providers)) or len(leagues) > 1:
                        continue
                    duplicates.update({x: base for x in ids - {base}})
                    members_of[base] = ids - {base}
        duplicates = {mid: duplicates.get(base, base) for mid, base in duplicates.items()}
        # Başlama saati değişen maç yeni kimlikle yeniden kaydedilir. İki takım (aynı ev sahibiyle) iki gün içinde iki
        # kez oynamaz: sonucu olan, yoksa son kaydedilen saat geçerlidir; öbürü listelerde ve sayımda kalmaz.
        resulted = {row["id"] for row in self.read("sonuclar")}
        ayni_cift = defaultdict(list)
        for mid, row in predictions.items():
            if mid in duplicates or excluded(row) or not (pair := fixture_key(row)):
                continue
            try:
                ayni_cift[PAIRS.get(pair, pair)].append((utc(row["kickoff_utc"]), utc(row["kayit_utc"]), mid))
            except (KeyError, TypeError, ValueError):
                continue
        moved: dict[str, str] = {}
        for rows in ayni_cift.values():
            rows.sort()
            for (ko, recorded, mid), (ko2, recorded2, other) in zip(rows, rows[1:]):
                if ko2 == ko or ko2 - ko > dt.timedelta(hours=48) or (mid in resulted and other in resulted):
                    continue  # ikisinin de sonucu varsa karar verilemez
                eski, yeni = ((mid, other) if other in resulted or (mid not in resulted and recorded2 >= recorded)
                              else (other, mid))
                moved[eski] = yeni
        for mid in moved:
            target, gorulen = mid, set()
            while target in moved and target not in gorulen:
                gorulen.add(target)
                target = moved[target]
            if target != mid and target not in moved:
                duplicates[mid] = target
        duplicates = {mid: duplicates.get(base, base) for mid, base in duplicates.items()}
        canonical = {code: duplicates.get(mid, mid) for code, mid in canonical.items()}
        return canonical, duplicates

    def read_canonical(self, *kinds: str) -> list[list[dict[str, Any]]]:
        """Raporlar aynı karşılaşmayı iki kere ölçmez; ham satırlar denetim için kalır."""
        _, duplicates = self.nesine_identities()
        raw_predictions = self.read("tahminler")
        predictions = first_by_id(raw_predictions)
        # Tek kural (kadın futbolu): kimliğin herhangi bir satırı kapsam dışıysa maç tamamen dışarıda kalır
        blocked = {row.get("id") for row in raw_predictions if excluded(row)}

        def canonical_rows(kind):
            for row in self.read(kind):
                mid = row.get("id")
                target = duplicates.get(mid, mid)
                if mid in blocked or target in blocked or excluded(row):
                    continue
                if kind == "secimler" and gecersiz_secim(row):
                    continue
                if mid != target:
                    if kind == "tahminler":
                        continue
                    # Never transplant prices or results to a different kickoff.
                    if utc(predictions[mid]["kickoff_utc"]) != utc(predictions[target]["kickoff_utc"]):
                        continue
                    row = {**row, "id": target}
                yield row

        return [list(verified_results(canonical_rows(kind), predictions).values())
                if kind == "sonuclar" else list(canonical_rows(kind)) for kind in kinds]


# ------------------------------------------------------------------------------------------------ yardımcılar
def gecersiz_secim(row: Mapping[str, Any]) -> bool:
    """Satır ``GECERSIZ_SECIMLER`` listesindeyse True."""
    return (row.get("id"), row.get("tur"), row.get("secim"), row.get("kayit_utc")) in GECERSIZ_SECIMLER


def first_by_id(rows: Iterable[Mapping[str, Any]], duplicates: list[str] | None = None) -> dict[str, dict[str, Any]]:
    """Yalnız ekleme defterinde bir kimliğin ilk satırı esastır; sonradan eklenen aynı kimlik onu ezemez.

    ``duplicates`` verilirse tekrar eden kimlikler oraya yazılır (rapor bunları hata olarak gösterir)."""
    out: dict[str, dict[str, Any]] = {}
    for row in rows:
        mid = row.get("id")
        if mid in out:
            if duplicates is not None:
                duplicates.append(mid)
            continue
        out[mid] = row  # type: ignore[assignment]
    return out


def ledger_health(ledger: Ledger, kinds: Sequence[str] = ("tahminler",)) -> list[str]:
    """Okunamayan satırlar ve tahmin defterindeki tekrar eden kimlikler için rapor satırları (sorun yoksa boş)."""
    lines = []
    for kind in kinds:
        dups: list[str] = []
        first_by_id(ledger.read(kind), dups)
        if dups:
            lines.append(f"- `{kind}`: {len(set(dups))} kimlik birden çok kez yazılmış; ilk satır esas alındı "
                         f"(ör. `{sorted(set(dups))[0]}`).")
    for kind, n in sorted(ledger.bad_lines.items()):
        if n:
            lines.append(f"- `{kind}`: {n} satır/dosya okunamadı ve ölçüme girmedi.")
    return lines


def fixed_clock_problem(simdi: str | None, targets: Iterable[Path | str], protected: Iterable[Path | str]) -> str | None:
    """``--simdi`` (sabit saat) yalnız testler içindir: gerçek deftere ya da rapora geçmiş/gelecek tarihli kayıt yazamaz.

    Sorun varsa açıklama, yoksa None döner."""
    if not simdi:
        return None
    guard = [Path(p).resolve() for p in protected]
    for target in targets:
        t = Path(target).resolve()
        if any(t == g or g in t.parents or t in g.parents for g in guard):
            return (f"--simdi yalnız test klasörüyle kullanılır; {target} gerçek ileri kayıt klasörü. "
                    "Kayıt saati beyana değil gerçek saate dayanmalı.")
    return None


def utc(text: Any) -> dt.datetime:
    d = dt.datetime.fromisoformat(str(text).replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


def month_key(kickoff_utc: Any) -> str:
    return f"{utc(kickoff_utc).astimezone(TSI):%Y-%m}"


def iso(d: dt.datetime) -> str:
    return d.astimezone(dt.timezone.utc).isoformat(timespec="seconds")


def slim(probs: Mapping[str, float], keys: Sequence[str]) -> dict[str, float]:
    return {k: round(float(probs[k]), 4) for k in keys if k in probs and math.isfinite(float(probs[k]))}


def devig_power(odds: Sequence[float]) -> list[float] | None:
    """Power devig (``nesine_deger`` ve Kapanış Motoru ile aynı yöntem)."""
    from quantfoot.markets.nesine_deger import devig_power as _dp

    return _dp(odds)


def nesine_adil(odds: Sequence[float]) -> list[float] | None:
    """Nesine oranının marjsız olasılıkları (orantılı; gerekçe ``nesine_deger.nesine_adil``)."""
    from quantfoot.markets.nesine_deger import nesine_adil as _na

    return _na(odds)


def norm_market(name: str) -> str:
    """Nesine yazımı "2,5 Üst" -> "2.5 Üst"."""
    return str(name).replace(",", ".").strip()


def _res(h: int, a: int) -> str:
    return "1" if h > a else "2" if h < a else "0"


def outcome(market: str, ft: Sequence[int] | None, ht: Sequence[int] | None) -> bool | None:
    """Seçim tuttu mu? Skor yoksa ya da pazar bilinmiyorsa None (ölçüme girmez)."""
    m = norm_market(market)
    if ft is None:
        return None
    if " + " in m or " & " in m:
        sep = " + " if " + " in m else " & "
        parts_and = [outcome(part.strip(), ft, ht) for part in m.split(sep)]
        if any(p is None for p in parts_and):
            return None
        return all(parts_and)
    h, a = int(ft[0]), int(ft[1])
    if m in ("MS 1", "MS X", "MS 2"):
        return _res(h, a) == {"1": "1", "X": "0", "2": "2"}[m[-1]]
    if m.startswith("Hnd(") and ") " in m:
        body, side = m[4:].split(") ", 1)
        if side in ("1", "X", "2"):
            try:
                hnd = int(body)
            except ValueError:
                return None
            return _res(h + hnd, a) == {"1": "1", "X": "0", "2": "2"}[side]
    if m.startswith("Skor "):
        cell = m[5:]
        if cell == "Diğer":
            return not (h <= 6 and a <= 6)
        try:
            cx, cy = (int(v) for v in cell.split("-"))
        except ValueError:
            return None
        return (h, a) == (cx, cy)
    if m in ("KG Var", "KG Yok"):
        return (h > 0 and a > 0) == (m == "KG Var")
    if m in ("0-1 Gol", "2-3 Gol", "4-5 Gol", "6+ Gol"):
        tot = h + a
        return (tot <= 1 if m == "0-1 Gol" else 2 <= tot <= 3 if m == "2-3 Gol" else 4 <= tot <= 5 if m == "4-5 Gol" else tot >= 6)
    parts = m.split()
    if len(parts) == 2 and parts[1] in ("Üst", "Alt"):
        try:
            line = float(parts[0])
        except ValueError:
            return None
        return (h + a > line) == (parts[1] == "Üst")
    if len(parts) == 3 and parts[0] in ("Ev", "Dep") and parts[2] in ("Üst", "Alt"):
        try:
            line = float(parts[1])
        except ValueError:
            return None
        goals = h if parts[0] == "Ev" else a
        return (goals > line) == (parts[2] == "Üst")
    if ht is None:
        return None
    h1, a1 = int(ht[0]), int(ht[1])
    h2, a2 = h - h1, a - a1
    if h2 < 0 or a2 < 0:
        return None
    if m in ("İY 1", "İY X", "İY 2"):
        return _res(h1, a1) == {"1": "1", "X": "0", "2": "2"}[m[-1]]
    if m in ("2Y 1", "2Y X", "2Y 2"):
        return _res(h2, a2) == {"1": "1", "X": "0", "2": "2"}[m[-1]]
    if m.startswith("İY/MS "):
        return m[6:] == f"{_res(h1, a1)}/{_res(h, a)}"
    if len(parts) == 3 and parts[0] in ("İY", "2Y") and parts[2] in ("Üst", "Alt"):
        try:
            line = float(parts[1])
        except ValueError:
            return None
        goals = (h1 + a1) if parts[0] == "İY" else (h2 + a2)
        return (goals > line) == (parts[2] == "Üst")
    if m in ("İY KG Var", "İY KG Yok"):
        return (h1 > 0 and a1 > 0) == m.endswith("Var")
    if m in ("2Y KG Var", "2Y KG Yok"):
        return (h2 > 0 and a2 > 0) == m.endswith("Var")
    if m in ("İki Yarıda KG Var", "İki Yarıda KG Yok"):
        both = h1 > 0 and a1 > 0 and h2 > 0 and a2 > 0
        return both == m.endswith("Var")
    if m in ("İki Yarıda 1.5 Üst", "İki Yarıda 1.5 Üst Değil"):
        return (h1 + a1 > 1 and h2 + a2 > 1) == (m == "İki Yarıda 1.5 Üst")
    if m in ("En Çok Gol 1Y", "En Çok Gol Eşit", "En Çok Gol 2Y"):
        g1, g2 = h1 + a1, h2 + a2
        return (g1 > g2 if m.endswith("1Y") else g1 == g2 if m.endswith("Eşit") else g2 > g1)
    if m.startswith(("İY Skor ", "2Y Skor ")):
        x, y = (h1, a1) if m.startswith("İY") else (h2, a2)
        cell = m[8:]
        if cell == "Diğer":
            return not (x <= 3 and y <= 3)
        try:
            cx, cy = (int(v) for v in cell.split("-"))
        except ValueError:
            return None
        return (x, y) == (cx, cy)
    return None


# ------------------------------------------------------------------------------------------------ kapanış fiyatı
# Yarı pazarlarının kapanışı borsa kaydının "markets" alanından gelir (Smarkets, Matchbook, Polymarket).
# (fiyat alanı, borsadaki pazar adı, sözleşme önekleri, seçim adları). Önek sırası seçim sırasıyla aynıdır;
# İY/MS sırası HTFT ile aynıdır (1 = ev, 0 = beraberlik, 2 = deplasman).
_HTFT_SIDE = {"1": "HOME", "0": "DRAW", "2": "AWAY"}
HALF_PRICE_MARKETS: tuple[tuple[str, str, tuple[str, ...], tuple[str, ...]], ...] = (
    ("iy", "half-time result", ("HOME", "DRAW", "AWAY"), ("İY 1", "İY X", "İY 2")),
    ("iyms", "half-time/full-time",
     tuple(f"{_HTFT_SIDE[x[0]]}_{_HTFT_SIDE[x[2]]}" for x in HTFT), tuple(f"İY/MS {x}" for x in HTFT)),
    ("iy05", "first half over/under 0.5", ("OVER", "UNDER"), ("İY 0.5 Üst", "İY 0.5 Alt")),
    ("iy15", "first half over/under 1.5", ("OVER", "UNDER"), ("İY 1.5 Üst", "İY 1.5 Alt")),
    ("iy25", "first half over/under 2.5", ("OVER", "UNDER"), ("İY 2.5 Üst", "İY 2.5 Alt")),
    ("iykg", "both teams to score in first half", ("YES", "NO"), ("İY KG Var", "İY KG Yok")),
)
# Borsa orta fiyatlarının toplamı 1'e yakın olmalı; uzak toplam eksik ya da bozuk sözleşme demektir.
HALF_MIN_TOTAL, HALF_MAX_TOTAL = 0.95, 1.05
HALF_PRICE_KEYS = tuple(k for f, *_ in HALF_PRICE_MARKETS
                        for k in (f, f + "_fetched_utc", f + "_source", f + "_kickoff_utc"))
# Seçim -> o pazarın fiyatının görüldüğü saat alanı (CLV yalnız seçimden sonra görülen fiyatla ölçülür).
PRICE_STAMP = {"MS 1": "fetched_utc", "MS X": "fetched_utc", "MS 2": "fetched_utc",
               "2.5 Üst": "ou25_fetched_utc", "2.5 Alt": "ou25_fetched_utc",
               **{label: f + "_fetched_utc" for f, _, _, labels in HALF_PRICE_MARKETS for label in labels}}


def half_market_odds(markets: Any) -> dict[str, list[float]]:
    """Borsa kaydının yarı pazarlarından marjsız oran vektörleri: {"iy": [1, X, 2], "iyms": [...9], ...}.

    Bir pazar yalnız tüm sözleşmeleri tam bir kez, 0 ile 1 arasında ve toplamı makulse kullanılır.
    Büyük/küçük harf dışında aynı adı taşıyan iki pazar varsa hangisinin doğru olduğu bilinmez; o pazar atlanır.
    """
    if not isinstance(markets, Mapping):
        return {}
    named: dict[str, Any] = {}
    for name, contracts in markets.items():
        key = str(name).strip().casefold()
        named[key] = None if key in named else contracts
    out: dict[str, list[float]] = {}
    for field, name, prefixes, _labels in HALF_PRICE_MARKETS:
        contracts = named.get(name)
        if not isinstance(contracts, Mapping):
            continue
        probs: dict[str, float] = {}
        for label, value in contracts.items():
            prefix = str(label).split("|", 1)[0].strip().upper()
            try:
                p = float(value)
            except (TypeError, ValueError, OverflowError):
                probs = {}
                break
            if prefix in probs or not math.isfinite(p) or not 0.0 < p < 1.0:
                probs = {}
                break
            probs[prefix] = p
        if set(probs) != set(prefixes):
            continue
        total = sum(probs.values())
        if not HALF_MIN_TOTAL <= total <= HALF_MAX_TOTAL:
            continue
        vec = [round(total / probs[k], 4) for k in prefixes]
        if valid_market_odds(vec, len(prefixes)):
            out[field] = vec
    return out


def closing_prices(prices: Iterable[Mapping[str, Any]], kickoffs: Mapping[str, str]) -> dict[str, dict[str, Any]]:
    """Keep each market's last unambiguous pre-match quote for this exact fixture."""
    from quantfoot.data.fixture_time import fixture_time

    markets = (("x12", "fetched_utc", "kaynak", "kayit_utc", 3),
               ("ou25", "ou25_fetched_utc", "ou25_source", "ou25_kayit_utc", 2),
               *((f, f + "_fetched_utc", f + "_source", f + "_kayit_utc", len(prefixes))
                 for f, _, prefixes, _ in HALF_PRICE_MARKETS))
    latest = {}
    for row in prices:
        mid = row.get("id")
        ko = fixture_time(kickoffs.get(mid))
        recorded = fixture_time(row.get("kayit_utc"))
        if ko is None or recorded is None or recorded >= ko:
            continue
        if "kickoff_utc" in row and fixture_time(row["kickoff_utc"]) != ko:
            continue
        for field, stamp_key, source_key, record_key, size in markets:
            vec = row.get(field)
            if (not isinstance(vec, (list, tuple)) or len(vec) != size
                    or not all(type(x) in (int, float) for x in vec) or not valid_market_odds(vec, size)):
                continue
            source_ko = field + "_kickoff_utc"
            if source_ko in row and fixture_time(row[source_ko]) != ko:
                continue
            seen = fixture_time(row.get(stamp_key))
            if seen is None or not dt.timedelta(0) <= recorded - seen <= dt.timedelta(hours=MAX_SHARP_AGE_H):
                continue
            key = (mid, field)
            sample = {field: list(vec), stamp_key: row[stamp_key], record_key: row["kayit_utc"],
                      source_key: row.get(source_key)}
            if source_ko in row:
                sample[source_ko] = ko.isoformat()
            priority = (recorded, source_ko not in row, str(row.get(source_key) or ""),
                        str(row["kayit_utc"]), str(row[stamp_key]))
            prev = latest.get(key)
            if prev is None or seen > prev[0]:
                latest[key] = seen, {tuple(vec)}, priority, sample
            elif seen == prev[0]:
                variants = prev[1] | {tuple(vec)}
                latest[key] = (seen, variants, priority, sample) if priority < prev[2] else (seen, variants, *prev[2:])
    best = {}
    for (mid, _), (_, variants, _, sample) in latest.items():
        if len(variants) == 1:
            best.setdefault(mid, {"id": mid}).update(sample)
    return best


def fair_from_prices(row: Mapping[str, Any] | None) -> dict[str, float]:
    """Fiyat satırından marjsız MS, 2.5 ve yarı pazarı (İY, İY/MS, İY alt/üst, İY KG) olasılıkları."""
    out: dict[str, float] = {}
    if not row:
        return out
    x12 = row.get("x12")
    if x12 and valid_market_odds(x12, 3) and (p := devig_power([float(o) for o in x12])):
        out.update({"MS 1": p[0], "MS X": p[1], "MS 2": p[2]})
    ou = row.get("ou25")
    if ou and valid_market_odds(ou, 2) and (p := devig_power([float(o) for o in ou])):
        out.update({"2.5 Üst": p[0], "2.5 Alt": p[1]})
    for field, _, prefixes, labels in HALF_PRICE_MARKETS:
        vec = row.get(field)
        if (isinstance(vec, (list, tuple)) and valid_market_odds(vec, len(prefixes))
                and (p := devig_power([float(o) for o in vec]))):
            out.update(zip(labels, p))
    return out


# ------------------------------------------------------------------------------------------------ metrikler
@dataclass
class Score:
    n: int = 0
    hits: int = 0
    brier: float = 0.0
    logloss: float = 0.0
    outcomes: dict[int, int] = dc_field(default_factory=dict)

    def add(self, probs: Sequence[float], k: int) -> None:
        self.n += 1
        self.hits += int(max(range(len(probs)), key=lambda i: probs[i]) == k)
        self.brier += sum((p - (i == k)) ** 2 for i, p in enumerate(probs))
        self.logloss += -math.log(max(probs[k], EPS))
        self.outcomes[k] = self.outcomes.get(k, 0) + 1

    def row(self) -> dict[str, Any]:
        if not self.n:
            return {"n": 0}
        acc = self.hits / self.n
        brier = self.brier / self.n
        freqs = [c / self.n for c in self.outcomes.values()]
        # Nadir pazarda isabet "hep en sık sonuç" tabanına eşit olabilir (5.5 Üst'te hep Alt): taban isabet ve
        # dönemin gerçek frekanslarını sabit tahmin eden ölçüye göre Brier beceri skoru yanında verilir.
        clim = sum(f * (1 - f) for f in freqs)
        return {"n": self.n, "isabet": acc, "isabet_ci": 1.96 * math.sqrt(acc * (1 - acc) / self.n),
                "brier": brier, "logloss": self.logloss / self.n, "taban_isabet": max(freqs),
                "brier_beceri": 1 - brier / clim if clim > 0 else None}


def _vector(probs: Mapping[str, float], keys: Sequence[str]) -> list[float] | None:
    if any(k not in probs for k in keys):
        return None
    if len(keys) == 1:
        p = min(max(float(probs[keys[0]]), 0.0), 1.0)
        return [p, 1.0 - p]
    v = [max(float(probs[k]), 0.0) for k in keys]
    s = sum(v)
    return [x / s for x in v] if s > 0 else None


def _index(keys: Sequence[str], ft, ht) -> int | None:
    if len(keys) == 1:
        o = outcome(keys[0], ft, ht)
        return None if o is None else (0 if o else 1)
    for i, k in enumerate(keys):
        o = outcome(k, ft, ht)
        if o is None:
            return None
        if o:
            return i
    return None


@dataclass
class Joined:
    tahmin: dict[str, Any]
    sonuc: dict[str, Any]
    kapanis_fiyat: dict[str, Any] | None

    @property
    def ft(self):
        return self.sonuc.get("ft")

    @property
    def ht(self):
        return self.sonuc.get("ht")


def prematch(rows):
    """Keep the earliest verifiable pre-kickoff forecast for each fixture."""
    first = {}
    for row in rows:
        if excluded(row):
            continue
        try:
            stamp = utc(row["kayit_utc"])
            if stamp >= utc(row["kickoff_utc"]) or (row.get("fetched_utc") and utc(row["fetched_utc"]) > stamp):
                continue
            mid = row["id"]
        except (KeyError, ValueError, TypeError):
            continue
        if mid not in first or stamp < utc(first[mid]["kayit_utc"]):
            first[mid] = row
    return first


def result_known_at(row, *, needs_half=False, kickoff=None):
    """Earliest proven availability for the score segment used by a causal learner."""
    try:
        ko = utc(row["kickoff_utc"]) if kickoff is None else kickoff
        ft_seen = utc(row.get("ft_seen_utc", row.get("kayit_utc")))
        if ft_seen <= ko:
            return None
        if not needs_half:
            return ft_seen
        if row.get("ht") is None:
            return None
        ht_seen = utc(row.get("ht_verified_utc", row.get("kayit_utc")))
        return ht_seen if ht_seen >= ft_seen else None
    except (KeyError, TypeError, ValueError):
        return None


def verified_results(rows, predictions=None, *, identity_warnings=None):
    """Exclude conflicting evidence regardless of input order. Keep the raw ledger intact."""
    from quantfoot.data.arsiv import espn_score_status
    from quantfoot.data.fixture_time import fixture_time
    from quantfoot.evaluation.espn_score_cache import safe_cached_espn_score

    valid, blocked = {}, set()
    ft_seen = {}
    events = defaultdict(set)
    rejected = set()

    def note_rejection(row, reason):
        if identity_warnings is not None:
            for provider in ("espn_event", "livescore_event", "nesine_event"):
                if row.get(provider):
                    rejected.add((provider, str(row[provider]), row["id"], reason))

    def score(v):
        return isinstance(v, (tuple, list)) and len(v) == 2 and all(type(g) is int and 0 <= g <= 30 for g in v)

    for row in rows:
        mid = row.get("id")
        if not isinstance(mid, str) or not mid or excluded(row):
            continue
        if row.get("result_conflict"):
            blocked.add(mid)
            continue
        phase = espn_score_status(row.get("durum", "FT"))
        if phase is None:
            continue
        ft, ht = row.get("ft"), row.get("ht")
        if row.get("espn_event"):
            proof = safe_cached_espn_score({"completed": True, "status": phase, "ft90": ft, "ht": ht,
                                            "ht_evidence": row.get("ht_evidence")})
            if proof.get("ht") is None and ht is not None:
                ht = None
                row = {**row, "ht": None, "ht_evidence": proof.get("ht_evidence")}
        if not score(ft) or (ht is not None and (not score(ht) or any(a > b for a, b in zip(ht, ft)))):
            continue
        try:
            ko = utc(row["kickoff_utc"])
            if "espn_kickoff_utc" in row and fixture_time(row["espn_kickoff_utc"]) != ko:
                note_rejection(row, "provider_kickoff_mismatch")
                continue
            predicted = (predictions or {}).get(mid)
            if predicted is not None and ko != utc(predicted["kickoff_utc"]):
                note_rejection(row, "prediction_kickoff_mismatch")
                continue
        except (ValueError, KeyError, TypeError):
            continue
        for provider in ("espn_event", "livescore_event", "nesine_event"):
            if row.get(provider):
                events[provider, str(row[provider])].add(mid)
        observed = result_known_at(row, kickoff=ko)
        if observed is not None and (mid not in ft_seen or observed < ft_seen[mid]):
            ft_seen[mid] = observed
        prev = valid.get(mid)
        if prev is not None:
            if (ko != utc(prev["kickoff_utc"]) or tuple(ft) != tuple(prev["ft"])
                    or (ht is not None and prev.get("ht") is not None and tuple(ht) != tuple(prev["ht"]))):
                blocked.add(mid)
            if prev.get("ht") is not None or ht is None:
                continue
        valid[mid] = row
    for ids in events.values():
        if len(ids) > 1:
            blocked.update(ids)
    clean = {}
    for mid, row in valid.items():
        if mid in blocked:
            continue
        first_ft = ft_seen.get(mid)
        if first_ft is not None and first_ft != result_known_at(row):
            row = {**row, "ft_seen_utc": first_ft.isoformat()}
        clean[mid] = row
    if identity_warnings is not None:
        for provider, event_id, rejected_id, reason in sorted(rejected):
            kept_ids = sorted((events[provider, event_id] & clean.keys()) - {rejected_id})
            if kept_ids:
                identity_warnings.append({"provider": provider, "event_id": event_id, "rejected_id": rejected_id,
                                          "reason": reason, "verified_ids": kept_ids})
    return clean


def join(tahminler: list[dict], sonuclar: list[dict], fiyatlar: list[dict]) -> list[Joined]:
    """Tahmin + çelişkisiz ve saati eşleşen sonuç + kapanış fiyatı. Aynı maç için birden çok tahmin satırı varsa ilki geçerlidir."""
    first = prematch(tahminler)
    res = verified_results(sonuclar, first)
    closing = closing_prices(fiyatlar, {k: v["kickoff_utc"] for k, v in first.items()})
    return [Joined(t, res[mid], closing.get(mid)) for mid, t in first.items() if mid in res]


def market_scores(rows: Sequence[Joined]) -> list[dict[str, Any]]:
    """Pazar grubu başına motor puanı; MS ve 2.5 için kapanış piyasası kıyası."""
    out = []
    for name, field, keys in GROUPS:
        motor, paired, market = Score(), Score(), Score()
        for j in rows:
            vec = _vector(j.tahmin.get(field) or {}, keys)
            k = _index(keys, j.ft, j.ht)
            if vec is None or k is None:
                continue
            motor.add(vec, k)
            if name in ("MS (1X2)", "2.5 Alt/Üst"):
                fair = fair_from_prices(j.kapanis_fiyat)
                mv = _vector(fair, keys)
                if mv is not None:
                    paired.add(vec, k)
                    market.add(mv, k)
        if motor.n:
            out.append({"pazar": name, "kaynak": field, "motor": motor.row(),
                        "eslesen_motor": paired.row() if paired.n else None,
                        "kapanis_piyasa": market.row() if market.n else None})
    return out


def calibration(rows: Sequence[Joined], keys: Sequence[str], field: str = "kapanis") -> list[dict[str, Any]]:
    """Her seçim ayrı olay: olasılık bandına göre ortalama tahmin ve gerçekleşen oran."""
    bands = [[0, 0.0, 0] for _ in range(len(CAL_BANDS) - 1)]
    for j in rows:
        probs = j.tahmin.get(field) or {}
        for k in keys:
            if k not in probs:
                continue
            o = outcome(k, j.ft, j.ht)
            if o is None:
                continue
            p = float(probs[k])
            i = min(int(p * 10), 9)
            bands[i][0] += 1
            bands[i][1] += p
            bands[i][2] += int(o)
    from quantfoot.evaluation.metrics import wilson_interval

    out = []
    for i, (n, s, w) in enumerate(bands):
        if not n:
            continue
        lo, hi = wilson_interval(w, n)
        out.append({"bant": f"%{int(CAL_BANDS[i] * 100)}-{int(CAL_BANDS[i + 1] * 100)}", "n": n,
                    "tahmin": s / n, "gercek": w / n, "gercek_alt": lo, "gercek_ust": hi,
                    "aralik_disi": not lo <= s / n <= hi})
    return out


def ece(cal: Sequence[Mapping[str, Any]]) -> float | None:
    total = sum(c["n"] for c in cal)
    if not total:
        return None
    return sum(c["n"] * abs(c["tahmin"] - c["gercek"]) for c in cal) / total


def _seen_after(row: Mapping[str, Any], pick_utc: Any, selection: str) -> bool:
    """Seçilen pazarın fiyatı seçim kaydından sonra mı alınmış?"""
    field = PRICE_STAMP.get(selection)
    if field is None:
        return False
    try:
        return utc(row.get(field)) > utc(pick_utc)
    except (KeyError, ValueError, TypeError):
        return False


def pick_matches_fixture(pick: Mapping[str, Any], kickoff: Any) -> bool:
    """Respect explicit source clocks; do not invent missing proof for historical rows."""
    from quantfoot.data.fixture_time import fixture_time

    ko = fixture_time(kickoff)
    stamp = fixture_time(pick.get("kayit_utc"))
    if ko is None or stamp is None or stamp >= ko:
        return False
    for key in ("kickoff_utc", "bulten_kickoff_utc", "model_kickoff_utc", "gol_kickoff_utc"):
        if key in pick and fixture_time(pick[key]) != ko:
            return False
    for key in ("referans_utc", "gol_referans_utc", "bulten_gozlem_utc"):
        if pick.get(key) is not None:
            observed = fixture_time(pick[key])
            if observed is None or observed > stamp:
                return False
    if "keskin_kanit" in pick:
        refs = pick["keskin_kanit"]
        if not isinstance(refs, list) or not refs:
            return False
        for ref in refs:
            if not isinstance(ref, Mapping) or fixture_time(ref.get("ko")) != ko:
                return False
            observed = fixture_time(ref.get("t"))
            if observed is None or observed > stamp:
                return False
    return True


def settle_picks(secimler: list[dict], tahminler: list[dict], sonuclar: list[dict],
                 fiyatlar: list[dict]) -> list[dict[str, Any]]:
    """Her seçim (aynı maç-tür-seçim için ilk kayıt) + sonuç + kapanışa göre CLV + 1 birim kâr/zarar."""
    first_t = prematch(tahminler)
    res = verified_results(sonuclar, first_t)
    closing = closing_prices(fiyatlar, {k: v["kickoff_utc"] for k, v in first_t.items()})
    seen: set[tuple] = set()
    out = []
    eligible = []
    for p in secimler:
        try:
            if pick_matches_fixture(p, first_t[p["id"]]["kickoff_utc"]):
                eligible.append((utc(p["kayit_utc"]), p))
        except (KeyError, TypeError, ValueError):
            continue
    for _, p in sorted(eligible, key=lambda item: item[0]):
        key = (p.get("id"), p.get("tur"), norm_market(p.get("secim", "")))
        if key in seen or p.get("id") not in first_t:
            continue
        seen.add(key)
        sel, odds = key[2], float(p["oran"])
        close_row = closing.get(p["id"])
        # Kapanış, seçimden SONRA görülmüş bir fiyat olmalı; yoksa CLV seçimi
        # kendinden eski bir fiyatla kıyaslar ve anlamsız olur.
        if close_row is not None and not _seen_after(close_row, p.get("kayit_utc"), sel):
            close_row = None
        fair_close = fair_from_prices(close_row).get(sel)
        r = res.get(p["id"])
        won = outcome(sel, r.get("ft"), r.get("ht")) if r else None
        out.append({**p, "secim": sel, "kickoff_utc": first_t[p["id"]]["kickoff_utc"],
                    "kapanis_adil": fair_close,
                    "clv": odds * fair_close - 1.0 if fair_close else None,
                    "tuttu": won, "kar": None if won is None else (odds - 1.0 if won else -1.0)})
    return out


def pick_summary(settled: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    groups: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for p in settled:
        groups[str(p.get("tur"))].append(p)
    out = []
    for tur, ps in sorted(groups.items()):
        done = [p for p in ps if p["kar"] is not None]
        clvs = [p["clv"] for p in ps if p["clv"] is not None]
        profits = [p["kar"] for p in done]
        row: dict[str, Any] = {"tur": tur, "secim": len(ps), "sonuclanan": len(done),
                               "tutan": sum(1 for p in done if p["tuttu"]), "kar": sum(profits),
                               "clv_n": len(clvs), "clv": sum(clvs) / len(clvs) if clvs else None,
                               "ort_oran": sum(float(p["oran"]) for p in done) / len(done) if done else None}
        if done:
            mean = row["kar"] / len(done)
            sd = math.sqrt(sum((x - mean) ** 2 for x in profits) / max(len(done) - 1, 1))
            row.update(roi=mean, roi_ci=1.96 * sd / math.sqrt(len(done)))
        if len(clvs) > 1:
            m = row["clv"]
            sd = math.sqrt(sum((x - m) ** 2 for x in clvs) / (len(clvs) - 1))
            row["clv_ci"] = 1.96 * sd / math.sqrt(len(clvs))
        out.append(row)
    return out


# ------------------------------------------------------------------------------------------------ rapor
def week_key(kickoff_utc: Any) -> str:
    y, w, _ = utc(kickoff_utc).astimezone(TSI).isocalendar()
    return f"{y}-H{w:02d}"


def _f(x: float | None, nd: int = 3) -> str:
    return "-" if x is None else f"{x:.{nd}f}"


def _pct(x: float | None, nd: int = 1) -> str:
    return "-" if x is None else f"%{100 * x:.{nd}f}"


def _signed_pct(x: float | None, nd: int = 1) -> str:
    return "-" if x is None else f"{'+' if x >= 0 else '−'}%{abs(100 * x):.{nd}f}"


def render(title: str, tahminler: list[dict], sonuclar: list[dict], fiyatlar: list[dict], secimler: list[dict],
           calisma: list[dict] | None = None, kadro: list[dict] | None = None) -> str:
    """Bir dönem (hafta ya da tüm zaman) için Markdown özet."""
    rows = join(tahminler, sonuclar, fiyatlar)
    ids = set(prematch(tahminler))
    picks = settle_picks(secimler, tahminler, sonuclar, fiyatlar)
    n = len(rows)
    lines = [f"# {title}", ""]
    lines.append(f"Kayıtlı maç: {len(ids)}, sonucu doğrulanan: {n}, sonuç bekleyen ya da doğrulanamayan: "
                 f"{len(ids) - n}. Seçim: {len(picks)}.")
    secondary = sum(j.sonuc.get("kaynak") == "LiveScore" for j in rows)
    if secondary:
        lines.append(f"LiveScore üzerinden doğrulanan sonuç: {secondary}.")
    nesine = sum(j.sonuc.get("kaynak") == "Nesine" for j in rows)
    if nesine:
        lines.append(f"Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: {nesine}.")
    fd = sum(j.sonuc.get("kaynak") == "football-data" for j in rows)
    if fd:
        lines.append(f"Depodaki football-data lig dosyalarından doğrulanan sonuç: {fd}.")
    manual = sum(j.sonuc.get("kaynak") == "Çift kaynak" for j in rows)
    if manual:
        lines.append(f"İki kaynak bağlantısıyla elle doğrulanan sonuç: {manual}.")
    if n:
        with_ht = sum(1 for j in rows if j.ht is not None)
        lines.append(f"İlk yarı skoru doğrulanan: {with_ht}/{n} (İY, İY/MS ve yarı seçimleri yalnız bunlarda "
                     "sonuçlanır).")
    if calisma:
        nes_fail = sum(1 for c in calisma if str(c.get("nesine") or "").startswith("hata"))
        espn_fail = sum(1 for c in calisma if c.get("espn_hata"))
        turlar = [c for c in calisma if "kaydet" in (c.get("adim") or ["kaydet"])]  # saatlik iş iki satır yazar
        lines.append(f"Çalışma: {len(turlar)}; Nesine erişilemeyen: {nes_fail}; ESPN günü okunamayan: {espn_fail}.")
        scans = [c for c in calisma if "sonuc_eslesmedi" in c]
        if scans:
            last = max(scans, key=lambda c: c.get("kayit_utc", ""))
            lines.append(f"Son sonuç turu ({last['kayit_utc']}): {last['aranan']} arandı, {last['sonuc']} eklendi; "
                         f"{last['sonuc_eslesmedi']} bitmiş ESPN maçına eşleşmedi, "
                         f"{last['sonuc_teyitsiz']} skor teyidi yok, {last['sonuc_istek_hata']} özet erişim hatası.")
            if last.get("nesine_hata"):
                lines.append(f"Nesine sonuç akışı okunamayan günler: {', '.join(last['nesine_hata'])}.")
            if last.get("ikincil_hata"):
                lines.append(f"LiveScore erişim hatası olan günler: {', '.join(last['ikincil_hata'])}.")
            from quantfoot.data.fixture_time import fixture_time

            if (as_of := fixture_time(last.get("kayit_utc"))) is not None:
                pending = pending_result_counts(tahminler, sonuclar, as_of)
                lines.append(f"Son tur saatine göre açık kayıtlar: {pending['baslamadi']} başlamamış, "
                             f"{pending['erken']} ilk {RESULT_WAIT_MINUTES} dakikada, "
                             f"{pending['dogrulanmadi']} arama penceresinde ama doğrulanmamış, "
                             f"{pending['pencere_disi']} arama penceresinden eski.")
    lines.append("")
    if n < SMALL_SAMPLE:
        lines += [f"> **Örneklem küçük ({n} maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; "
                  f"yorum için en az ~{SMALL_SAMPLE} sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.", ""]
    if not n:
        lines += ["Henüz sonuçlanmış maç yok; pazar isabeti ilk sonuçlarla birlikte burada görünür.", ""]
    else:
        lines += _market_section(rows)
    if n or picks:
        lines += _pick_section(picks)
    if kadro:
        lines += _kadro_section(kadro, sonuclar)
    return "\n".join(lines)


KADRO_JOINT = "2.5 Üst + KG Var"
KADRO_GROUPS = (("MS (1X2)", "kapanis", ("MS 1", "MS X", "MS 2")), ("2.5 Alt/Üst", "kapanis", ("2.5 Üst",)),
                ("KG", "kapanis", ("KG Var",)), (KADRO_JOINT, "kapanis", (KADRO_JOINT,)),
                ("İY (1X2)", "yari", ("İY 1", "İY X", "İY 2")))


def kadro_scores(kadro: list[dict], sonuclar: list[dict]) -> dict[str, Any]:
    """İlk 11 güncellemesi: düzeltme uygulanan maçlarda log-loss farkı (sonra − önce; negatif = iyileşme)."""
    from quantfoot.data.fixture_time import fixture_time

    first: dict[str, dict] = {}
    excluded = set()
    for k in kadro:
        recorded = fixture_time(k.get("kayit_utc"))
        kickoff = fixture_time(k.get("kickoff_utc"))
        price = fixture_time(k["fiyat_utc"]) if k.get("fiyat_utc") else recorded
        observed = fixture_time(k["ilk11_gozlem_utc"]) if "ilk11_gozlem_utc" in k else recorded
        if (recorded is None or kickoff is None or price is None or observed is None
                or not price <= observed <= recorded < kickoff or k.get("ilk11_mac_onu") is False
                or ("espn_kickoff_utc" in k and fixture_time(k.get("espn_kickoff_utc")) != kickoff)):
            excluded.add(k["id"])
            continue
        if k.get("uygulandi") and "ilk11_kabul_utc" in k:
            cutoff = fixture_time(k["ilk11_kabul_utc"])
            goal = fixture_time(k.get("ou25_fiyat_utc"))
            if (cutoff is None or not price < cutoff <= observed
                    or (k.get("ou25") and "ou25_fiyat_utc" in k and (goal is None or goal >= cutoff))):
                excluded.add(k["id"])
                continue
        if k["id"] not in first or recorded < utc(first[k["id"]]["kayit_utc"]):
            first[k["id"]] = k
    res = verified_results(sonuclar, first)
    applied = [k for k in first.values() if k.get("uygulandi")]
    reasons: dict[str, int] = defaultdict(int)
    for k in first.values():
        if not k.get("uygulandi"):
            why = str(k.get("neden") or "")
            if why.startswith("fiyat ilk 11'den sonra"):
                why = "kadro öncesi olduğu doğrulanmayan fiyat"
            reasons[why or "neden kaydı yok"] += 1
    out: dict[str, Any] = {"kayit": len(first), "haric": len(excluded.difference(first)), "uygulanan": len(applied),
                           "nedenler": dict(reasons), "gruplar": []}
    out["kaleci"] = []
    for name, field, keys in KADRO_GROUPS:
        diffs = []
        keeper = []
        for k in applied:
            s = res.get(k["id"])
            if s is None:
                continue
            if name == KADRO_JOINT:
                # The joint event must be frozen on both sides with its own timely goal quote.
                cutoff = fixture_time(k.get("ilk11_kabul_utc"))
                goal = fixture_time(k.get("ou25_fiyat_utc"))
                if not k.get("ou25") or not goal or not cutoff or goal >= cutoff or not k.get("fiyat_utc"):
                    continue
                pair = [(k.get(side) or {}).get(field, {}).get(name) for side in ("once", "sonra")]
                if any(type(v) not in (int, float) or not 0 <= v <= 1 for v in pair):
                    continue
            a = _vector((k.get("sonra") or {}).get(field) or {}, keys)
            b = _vector((k.get("once") or {}).get(field) or {}, keys)
            i = _index(keys, s.get("ft"), s.get("ht"))
            if a is None or b is None or i is None:
                continue
            diffs.append(math.log(max(b[i], EPS)) - math.log(max(a[i], EPS)))
            if len(keys) == 1:
                groups = k.get("eksik_grup") or {}
                gk = [(groups.get(side) or {}).get("GK") for side in ("ev", "dep")]
                if all(type(v) in (int, float) and math.isfinite(v) and v >= 0 for v in gk) and any(gk):
                    keeper.append(diffs[-1])
        if keeper:
            out["kaleci"].append({"pazar": name, "n": len(keeper), "fark": sum(keeper) / len(keeper)})
        if diffs:
            m = sum(diffs) / len(diffs)
            sd = math.sqrt(sum((d - m) ** 2 for d in diffs) / max(len(diffs) - 1, 1))
            out["gruplar"].append({"pazar": name, "n": len(diffs), "fark": m,
                                   "ci": 1.96 * sd / math.sqrt(len(diffs))})
    return out


def kadro_trial_valid(row: dict) -> bool:
    from quantfoot.data.fixture_time import fixture_time
    from quantfoot.markets.ilk11_guncelleme import lineup_time

    shadow = row.get("erken_fiyat_deneyi")
    ko = fixture_time(row.get("kickoff_utc"))
    recorded = fixture_time(row.get("kayit_utc"))
    seen = fixture_time(row.get("ilk11_gozlem_utc"))
    cutoff = fixture_time(row.get("ilk11_kabul_utc"))
    if (not isinstance(shadow, dict) or not all((ko, recorded, seen, cutoff))
            or not row.get("ilk11_mac_onu") or row.get("uygulandi")
            or fixture_time(row.get("espn_kickoff_utc")) != ko
            or cutoff != fixture_time(lineup_time(seen, ko))
            or not cutoff <= seen <= recorded < ko):
        return False
    markets = [("fiyat_utc", "fiyat_defter_utc", "kaynak")]
    if shadow.get("ou25"):
        markets.append(("ou25_fiyat_utc", "ou25_defter_utc", "ou25_kaynak"))
    for price_key, ledger_key, source in markets:
        quoted, filed = fixture_time(shadow.get(price_key)), fixture_time(shadow.get(ledger_key))
        if (not quoted or not filed or not shadow.get(source) or str(shadow[source]).casefold() == "nesine"
                or not recorded - dt.timedelta(hours=MAX_SHARP_AGE_H) <= quoted < cutoff
                or not quoted <= filed <= seen):
            return False
    return shadow.get("once") != shadow.get("sonra")


def kadro_trial_scores(kadro: list[dict], sonuclar: list[dict]) -> dict[str, Any]:
    trials = [{**row, "ou25": None, "ou25_fiyat_utc": None, **row["erken_fiyat_deneyi"], "uygulandi": True} for row in kadro if kadro_trial_valid(row)]
    known = [row for row in sonuclar if result_known_at(row) is not None]
    stats = kadro_scores(trials, known)
    stats["sonuclanan"] = next((g["n"] for g in stats["gruplar"] if g["pazar"] == "MS (1X2)"), 0)
    return stats


def _kadro_section(kadro: list[dict], sonuclar: list[dict]) -> list[str]:
    ks = kadro_scores(kadro, sonuclar)
    lines = ["## İlk 11 güncellemesi", "",
             f"Geç veya zamanı doğrulanamayan {ks['haric']} maç ölçüm dışında. "
             f"Maç öncesi ilk 11 kaydı olan maç: {ks['kayit']}; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli "
             f"oyuncu eksiği var): {ks['uygulanan']}. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = "
             "güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.", ""]
    for name, count in sorted(ks["nedenler"].items(), key=lambda pair: (-pair[1], pair[0])):
        lines.append(f"- {count}: {name}.")
    if ks["nedenler"]:
        lines += ["", "75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.", ""]
    if ks["gruplar"]:
        lines += ["| Pazar | Maç | Log-loss farkı |", "| --- | ---: | ---: |"]
        lines += [f"| {g['pazar']} | {g['n']} | {g['fark']:+.4f} ±{g['ci']:.4f} |" for g in ks["gruplar"]]
    else:
        lines.append("Güncellenen ve sonuçlanan maç henüz yok.")
    trial = kadro_trial_scores(kadro, sonuclar)
    lines += ["", "### Erken fiyatla kadro deneyi", "",
              f"{trial['kayit']} maç önü eşleştirme; {trial['sonuclanan']} doğrulanmış sonuç. "
              "Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. "
              "Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.", ""]
    if trial["gruplar"]:
        lines += ["| Pazar | Maç | Log-loss farkı |", "| --- | ---: | ---: |"]
        lines += [f"| {g['pazar']} | {g['n']} | {g['fark']:+.4f} ±{g['ci']:.4f} |" for g in trial["gruplar"]]
    lines += ["", "Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. "
              "Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz."]
    if ks["kaleci"] or trial["kaleci"]:
        lines += ["", "### Düzenli kalecisi eksik takımların maçları", "",
                  "Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. "
                  "Küçük örneklemlerden kaleci etkisi çıkarılamaz.", "",
                  "| Kayıt | Pazar | Maç | Log-loss farkı |", "|---|---|---:|---:|"]
        for source, stats in (("Ana", ks), ("Erken fiyat", trial)):
            lines.extend(f"| {source} | {g['pazar']} | {g['n']} | {g['fark']:+.4f} |" for g in stats["kaleci"])
    return lines + [""]


def pending_result_counts(tahminler, sonuclar, as_of):
    """Search-age buckets, not guesses about whether an unverified match finished."""
    from quantfoot.data.fixture_time import fixture_time

    missing = dict.fromkeys(("baslamadi", "erken", "dogrulanmadi", "pencere_disi"), 0)
    predictions = prematch(tahminler)
    verified = verified_results(sonuclar, predictions)
    for mid, rec in predictions.items():
        if mid in verified:
            continue
        ko = fixture_time(rec.get("kickoff_utc"))
        if ko > as_of:
            key = "baslamadi"
        elif ko > as_of - dt.timedelta(minutes=RESULT_WAIT_MINUTES):
            key = "erken"
        elif ko <= as_of - dt.timedelta(days=RESULT_LOOKBACK_DAYS):
            key = "pencere_disi"
        else:
            key = "dogrulanmadi"
        missing[key] += 1
    return missing


def _market_section(rows: Sequence[Joined]) -> list[str]:
    lines = ["## Pazar bazında isabet ve kalibrasyon", "",
              "İlk kayıtlar kullanılır. "
              "Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. "
              "Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. "
              "Brier ve log-loss için düşük değer daha iyidir. "
              "Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu "
              "tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri "
              "skoru (0 = tabandan iyi değil, pozitif = daha iyi).", "",
              "| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | "
              "Ortak log-loss (motor / piyasa) |",
              "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for s in market_scores(rows):
        m, k, paired = s["motor"], s["kapanis_piyasa"], s["eslesen_motor"]
        source = "Kapanış" if s["kaynak"] == "kapanis" else "Yarı"
        bench = f"{_f(paired['logloss'])} / {_f(k['logloss'])}" if k else "-"
        skill = m.get("brier_beceri")
        lines.append(f"| {source} | {s['pazar']} | {m['n']} | {_pct(m['isabet'])} ±{_pct(m['isabet_ci'])[1:]} | "
                     f"{_pct(m.get('taban_isabet'))} | {'-' if skill is None else f'{skill:+.3f}'} | "
                     f"{_f(m['brier'])} | {_f(m['logloss'])} | {k['n'] if k else '-'} | {bench} |")
    lines.append("")
    groups = (("kapanis", "MS (her seçim ayrı)", ("MS 1", "MS X", "MS 2")), ("kapanis", "2.5 Üst", ("2.5 Üst",)),
              ("kapanis", "KG Var", ("KG Var",)),
              ("yari", "İY/MS (her seçim ayrı)", tuple(f"İY/MS {x}" for x in HTFT)),
              ("yari", "İki Yarıda KG Var", ("İki Yarıda KG Var",)), ("yari", "5.5 Üst", ("5.5 Üst",)))
    lines += ["Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın "
              "dışındaysa bant \"dışında\" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı "
              "gizleyebilir).", ""]
    for source, label, keys in groups:
        cal = calibration(rows, keys, source)
        if not cal:
            continue
        lines += [f"### Kalibrasyon: {label} (ortalama sapma {_pct(ece(cal))})", "",
                  "| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |", "| --- | ---: | ---: | ---: | --- |"]
        lines += [f"| {c['bant']} | {c['n']} | {_pct(c['tahmin'])} | {_pct(c['gercek'])} "
                  f"({_pct(c['gercek_alt'])}-{_pct(c['gercek_ust'])[1:]}) | "
                  f"{'dışında' if c['aralik_disi'] else 'aralıkta'} |" for c in cal]
        lines.append("")
    return lines


def _pick_section(picks: Sequence[Mapping[str, Any]]) -> list[str]:
    lines = ["## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)", ""]
    if not picks:
        lines += ["Seçim yok (Nesine bülteni bu dönemde okunamadı ya da değerli seçim çıkmadı).", ""]
    else:
        lines += ["CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). "
                  "Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.", "",
                  "| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |",
                  "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
        for r in pick_summary(picks):
            roi = (f"{_signed_pct(r['roi'])} ±{_pct(r['roi_ci'])[1:]}" if r.get("roi") is not None else "-")
            clv = _signed_pct(r["clv"], 2) + (f" ±{_pct(r['clv_ci'], 2)[1:]}" if r.get("clv_ci") else "")
            lines.append(f"| {TUR_ADI.get(r['tur'], r['tur'])} | {r['secim']} | {r['sonuclanan']} | {r['tutan']} | "
                         f"{_f(r['ort_oran'], 2)} | {r['kar']:+.2f} | {roi} | {clv} (n {r['clv_n']}) |")
        lines.append("")
        band = pick_summary([p for p in picks if 1.80 <= float(p["oran"]) < 5.00])
        if band:
            lines += ["### 1,80 dahil, 5,00 hariç seçimler", "",
                      "Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. "
                      "İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. "
                      "Az sayıda seçimden kalıcı avantaj çıkarılamaz.", "",
                      "| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |",
                      "| --- | ---: | ---: | ---: | ---: | ---: |"]
            for r in band:
                n = r["sonuclanan"]
                acc = _pct(r["tutan"] / n) if n else "-"
                lines.append(f"| {TUR_ADI.get(r['tur'], r['tur'])} | {n} | {acc} | {_signed_pct(r.get('roi'))} | "
                             f"{r['clv_n']} | {_signed_pct(r['clv'], 2)} |")
            lines.append("")
        small = [r for r in pick_summary(picks) if r["sonuclanan"] < SMALL_BETS]
        if small:
            lines += [f"> Sonuçlanan seçim {SMALL_BETS}'den az olan türlerde ROI tamamen şansa açık; "
                      "± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.", ""]
    return lines


TUR_ADI = {"deger": "Değer listesi (Nesine > keskin adil)", "en_guvenli": "Maç başına en olası seçenek (bilgi, oynanmaz)",
           "motor_deger": "Motor değerli seçimi (kayıt anındaki eşik)",
           "yari_deger": "Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik)",
           "uyari": "Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4)",
           "dusuk_esik": "Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi)"}


def write_reports(ledger: Ledger, out_dir: Path | str) -> list[Path]:
    """Haftalık dosyalar (başlama haftası, TSİ) + GENEL.md. Yalnız içerik değiştiyse yazar."""
    from quantfoot.evaluation.ileri_piyasa import render as render_piyasa
    from quantfoot.evaluation.kor_pazar import render as render_kor
    from quantfoot.evaluation.gunluk_siralama import render as render_ranks
    from quantfoot.evaluation.yari_kapanis import render as render_yari_kapanis

    out_dir = Path(out_dir)
    t, s, f, p, c, kd, u, nes = ledger.read_canonical("tahminler", "sonuclar", "fiyatlar", "secimler", "calisma",
                                                "kadro", "uyari", "nesine")
    p = p + [r for r in u if r.get("id")]  # anlık uyarılar da seçim olarak ölçülür
    periods = defaultdict(list)
    for row in prematch(t).values():
        local = utc(row["kickoff_utc"]).astimezone(TSI)
        for folder, key in (("gunluk", local.date().isoformat()), ("haftalik", week_key(row["kickoff_utc"])),
                            ("aylik", local.strftime("%Y-%m"))):
            periods[folder, key].append(row)
    written = []

    def _write(path: Path, text: str) -> None:
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            written.append(path)

    for (folder, period), rows in sorted(periods.items()):
        ids = {r["id"] for r in rows}
        _write(out_dir / folder / f"{period}.md",
               render(f"İleriye dönük kayıt: {period}", rows, [x for x in s if x["id"] in ids],
                      [x for x in f if x["id"] in ids], [x for x in p if x["id"] in ids],
                      kadro=[x for x in kd if x["id"] in ids]))
    head = ("Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: "
            "`data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: "
            "`haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). "
            "[Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). "
            "Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).\n\n")
    obs, = ledger.read_canonical("mac_onu")
    if obs:
        from quantfoot.markets.ilk11_guncelleme import lineup_positions_usable

        counts: dict[str, set[str]] = defaultdict(set)
        for row in obs:
            try:
                if utc(row["gozlem_utc"]) >= utc(row["kickoff_utc"]):
                    continue
                kind = row["tur"]
                if kind == "ilk11":
                    event = str(row.get("espn_id") or "").strip()
                    if not event.isdigit():
                        continue
                    counts[kind].add(event)
                    xi = row.get("ilk11") or {}
                    if all(lineup_positions_usable(xi.get(side) or []) for side in ("ev", "dep")):
                        counts["ilk11_mevki"].add(event)
                else:
                    counts[kind].add(row["id"])
            except (KeyError, TypeError, ValueError):
                continue
        head += (f"**Maç önü veri kanıtı:** ESPN ilk 11 {len(counts['ilk11'])} maç "
                 f"(mevki bilgisi kullanılabilir {len(counts['ilk11_mevki'])} maç); "
                 f"Premier League FPL durum bilgisi {len(counts['fpl_durum'])} maç. "
                 "Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.\n\n")
    from quantfoot.evaluation.performans_paneli import (
        PAIR_MAX_GAP_MINUTES, PAIR_MIN_LEAD_MINUTES, comparison, goal_comparison, movements, pair_coverage,
        recent_movements,
    )

    forecasts = prematch(t)
    joined = join(t, s, [])
    pro = prematch(ledger.read_canonical("pro")[0])
    same_window = comparison(joined, pro)
    shared_goals = goal_comparison(joined, pro)
    pair_pro, pair_closing = same_window["Pro"], same_window["Kapanış"]
    head += (f"Pro Motoru maç öncesi 1X2 kaydı: {len(pro)}. "
             f"Aynı karar penceresinde sonuçlanan ortak maç: {pair_pro['n']}. ")
    if pair_pro["n"]:
        head += (f"Ortak maçlarda log-loss (Pro / Kapanış): {pair_pro['logloss']:.4f} / "
                 f"{pair_closing['logloss']:.4f}.")
        gap = pair_pro.get("kapanisa_gore") or {}
        if gap.get("karar"):
            head += f" Eşli fark: {gap['karar']}."
    head += "\n\n"
    shadow = prematch(ledger.read_canonical("pro_golge")[0])
    if shadow:
        leagues: dict[str, int] = defaultdict(int)
        for row in shadow.values():
            leagues[str(row.get("lig") or "belirsiz")] += 1
        names = ", ".join(f"{league}: {n}" for league, n in sorted(leagues.items()))
        head += (f"**Pro ek lig deneyi:** {len(shadow)} zaman damgalı kayıt ({names}). "
                 "Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. "
                 "Ham kayıt: `pro_golge.jsonl`.\n\n")
    latest = max((utc(r["kayit_utc"]) for r in c if r.get("kayit_utc")), default=None)
    panel = {"son_calisma": iso(latest) if latest else None, "kayit": len(forecasts), "sonuc": len(joined),
             "motorlar": same_window, "ortak_gol_pazarlari": shared_goals, "hareketler": recent_movements(movements(nes, forecasts)),
             "eslesme_kapsami": pair_coverage(forecasts, pro),
             "motor_karsilastirma": {"pazar": "1X2", "en_az_mac_onu_dk": PAIR_MIN_LEAD_MINUTES,
                                    "en_cok_kayit_farki_dk": PAIR_MAX_GAP_MINUTES}}
    _write(out_dir / "panel.json", json.dumps(panel, ensure_ascii=False, separators=(",", ":")) + "\n")
    head += ("[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · "
             "[Motor ve oran paneli](PANEL.md)\n\n")
    lines = ["# Motor ve oran paneli", "", "[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.", "", f"Son kayıt turu (UTC) {panel['son_calisma'] or 'bilinmiyor'}.",
             f"Maç öncesi tahmin {len(forecasts)}, doğrulanmış sonuç {len(joined)}.", "",
             "## Aynı karar penceresinde 1X2 kör testi", "",
             f"Her iki tahmin de maçtan en az {PAIR_MIN_LEAD_MINUTES} dakika önce ve en fazla "
             f"{PAIR_MAX_GAP_MINUTES} dakika arayla kaydedilmiş olmalı.",
             "Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından "
             "önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.", "",
             "| Motor | Maç | İsabet | Brier | Log-loss |", "|---|---:|---:|---:|---:|"]
    for name, v in panel["motorlar"].items():
        if v["n"]:
            lines.append(f"| {name} | {v['n']} | %{100*v['isabet']:.1f} | {v['brier']:.4f} | {v['logloss']:.4f} |")
    gap = (panel["motorlar"].get("Pro") or {}).get("kapanisa_gore") or {}
    if gap.get("karar"):
        lines += ["", f"Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): {gap['fark']:+.4f}, "
                  f"gün kümeli bootstrap 95% aralığı {gap['alt']:+.4f} / {gap['ust']:+.4f}, {gap['n']} maç. "
                  f"Sonuç: {gap['karar']}."]
    coverage = panel["eslesme_kapsami"]
    lines += ["", "Eşleşme kapsamı (sonuç bekleyenler dahil): "
              + "; ".join(f"{name} {count}" for name, count in coverage.items()) + ".",
              "Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan "
              "ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.", "",
              "## Aynı karar penceresinde ortak gol pazarları", "",
              "Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. "
              "İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. "
              "Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.", "",
              "| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |",
              "|---|---:|---:|---:|---:|"]
    for market, group in shared_goals.items():
        a, b = group["Pro"], group["Kapanış"]
        n = a["n"]
        if not n:
            lines.append(f"| {market} | 0 | — | — | — |")
            continue
        ah, bh = round(a["isabet"] * n), round(b["isabet"] * n)
        lines.append(f"| {market} | {n} | {ah}/{n-ah} | {bh}/{n-bh} | {a['logloss']:.4f} / {b['logloss']:.4f} |")
    changes = panel["hareketler"]
    lines += ["", "## Nesine oran hareketleri", "",
              "Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen "
              "10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati "
              "[panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.", "",
              "| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |", "|---|---|---|---:|---:|---:|"]
    if changes:
        day = max(x["gun"] for x in changes)
        for x in [r for r in changes if r["gun"] == day][:10]:
            lines.append(f"| {day} | {x['mac']} | {x['pazar']} | {x['ilk']:.2f} | {x['son']:.2f} | {x['yuzde']:+.2f}% |")
    _write(out_dir / "PANEL.md", "\n".join(lines) + "\n")
    body = render("İleriye dönük kayıt: tüm dönem", t, s, f, p, c, kadro=kd)
    health = ledger_health(ledger)
    if health:
        head += "**Defter sağlığı:**\n" + "\n".join(health) + "\n\n"
    _write(out_dir / "GENEL.md", body.replace("\n\n", "\n\n" + head, 1))
    _write(out_dir / "PIYASA.md", render_piyasa(nes, s))
    _write(out_dir / "YARI_KAPANIS.md", render_yari_kapanis(nes, t, f))
    broad, = ledger.read_canonical("kor_pazar")
    _write(out_dir / "KOR_PAZAR.md", render_kor(broad, s))
    _write(out_dir / "GUNLUK_SIRALAMA.md", render_ranks(broad, s))
    return written
