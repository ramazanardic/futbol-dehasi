"""İzlenen veri dosyalarından ``VERI_BASLANGIC`` (2020-01-01) öncesi maç/sezon satırlarını siler.

    python scripts/veri_kesimi.py --kontrol   # yalnız say; eski satır varsa çıkış kodu 1
    python scripts/veri_kesimi.py --yaz       # sil, arşiv kataloglarını yenile ve data/veri_kesimi.json özetini yaz

Kalan satırlar csv modülüyle aynen yazılır (pandas'a girmez; sayı biçimi değişmez). Yazmadan önce her dosya
için "filtresiz yeniden yazım = özgün bayt" sınaması yapılır; tutmazsa dosyaya dokunulmaz. Silinen satırlar
git geçmişinde durur: özet, kesimden önceki commit'i ``kaynak_commit`` alanına yazar.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.sema import ANAHTARLAR, ArsivMaci, MacSatiri, satir_hatasi  # noqa: E402
from quantfoot.data.veri_kesimi import VERI_BASLANGIC, satir_tutulur  # noqa: E402

# (dosya, tarih sütunu, sezon sütunu, takım sütunları)
DOSYALAR: tuple[tuple[str, str | None, str | None, tuple[str, ...]], ...] = (
    ("data/matches.csv", "MatchDate", None, ("HomeTeam", "AwayTeam")),
    ("data/arsiv/maclar.csv.gz", "tarih", "sezon", ("ev", "dep")),
    ("data/international_results.csv", "date", None, ("home_team", "away_team")),
    ("data/xg/understat_maclar.csv.gz", "tarih", "sezon", ("ev", "dep")),
    ("data/arsiv/oyuncular.csv.gz", None, "sezon", ()),
)
# Takımı belli olmayan maç kullanılamaz: boş ya da bir aracın NaN'ı metne çevirdiği "nan" adı.
GECERSIZ_AD = {"", "nan", "none", "null", "<na>"}
# Sıfır gürültü: şemadan geçmeyen satır silinir; aynı maç birden çok kez varsa skorlar uyuşuyorsa en eksiksiz kayıt
# (İY skoru olan, sonra kaynak sırası) kalır, uyuşmuyorsa çelişkili grubun tamamı silinir.
SEMALAR = {"data/matches.csv": MacSatiri, "data/arsiv/maclar.csv.gz": ArsivMaci}
KAYNAK_SIRASI = {"football-data": 0, "openfootball": 1, "footballcsv": 2, "openligadb": 3, "jfjelstul/worldcup": 4,
                 "martj42": 5, "espn": 6, "football_charts": 7, "schochastics": 8, "wikipedia": 9}
SKOR = {MacSatiri: ("FTHome", "FTAway"), ArsivMaci: ("hg", "ag")}
IY = {MacSatiri: ("HTHome", "HTAway"), ArsivMaci: ("iy_ev", "iy_dep")}


def _tekillestir(header: list[str], rows: list[list[str]], model) -> tuple[list[list[str]], int, int]:
    """(kalan, silinen_kopya, silinen_celiskili): satır sırası korunur."""
    idx = {c: header.index(c) for c in header}
    anahtar = ANAHTARLAR[model]
    gruplar: dict[tuple, list[int]] = {}
    for i, r in enumerate(rows):
        k = tuple(r[idx[a]].strip().casefold() for a in anahtar)
        if k[0]:
            gruplar.setdefault(k, []).append(i)
    sil: set[int] = set()
    kopya = celiski = 0
    for uyeler in gruplar.values():
        if len(uyeler) < 2:
            continue
        skorlar = {tuple(rows[i][idx[c]].strip() for c in SKOR[model]) for i in uyeler}
        if len(skorlar) > 1:
            sil.update(uyeler)
            celiski += len(uyeler)
            continue

        def oncelik(i: int) -> tuple:
            r = rows[i]
            iy_var = all(r[idx[c]].strip() for c in IY[model] if c in idx)
            kaynak = r[idx["kaynak"]] if "kaynak" in idx else ""
            return (not iy_var, KAYNAK_SIRASI.get(kaynak, 99), i)

        tut = min(uyeler, key=oncelik)
        sil.update(i for i in uyeler if i != tut)
        kopya += len(uyeler) - 1
    return [r for i, r in enumerate(rows) if i not in sil], kopya, celiski
OZET = ROOT / "data" / "veri_kesimi.json"


def _oku(path: Path) -> bytes:
    raw = path.read_bytes()
    return gzip.decompress(raw) if path.suffix == ".gz" else raw


def _yaz_metin(header: list[str], rows: list[list[str]], terminator: str, bom: bool) -> bytes:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator=terminator)
    w.writerow(header)
    w.writerows(rows)
    return (("\ufeff" if bom else "") + buf.getvalue()).encode("utf-8")


def isle(rel: str, tarih_col: str | None, sezon_col: str | None, takim_cols: tuple[str, ...] = ()) -> dict:
    path = ROOT / rel
    data = _oku(path)
    text = data.decode("utf-8")
    bom = text.startswith("\ufeff")
    body = text[1:] if bom else text
    terminator = "\r\n" if "\r\n" in body[:10000] else "\n"
    reader = csv.reader(io.StringIO(body, newline=""))
    header = next(reader)
    rows = list(reader)
    if _yaz_metin(header, rows, terminator, bom) != data:
        raise SystemExit(f"{rel}: filtresiz yeniden yazım özgün baytı vermiyor; dosyaya dokunulmadı.")
    ti = header.index(tarih_col) if tarih_col else None
    si = header.index(sezon_col) if sezon_col else None
    ki = [header.index(c) for c in takim_cols]
    kalan, ad_gecersiz = [], 0
    for r in rows:
        if not satir_tutulur(r[ti] if ti is not None and ti < len(r) else None,
                             r[si] if si is not None and si < len(r) else None):
            continue
        if any(i >= len(r) or r[i].strip().casefold() in GECERSIZ_AD for i in ki):
            ad_gecersiz += 1
            continue
        kalan.append(r)
    sema_bozuk = kopya = celiski = 0
    if (model := SEMALAR.get(rel)) is not None:
        gecerli = []
        for r in kalan:
            if satir_hatasi(model, dict(zip(header, r))) is None:
                gecerli.append(r)
            else:
                sema_bozuk += 1
        kalan, kopya, celiski = _tekillestir(header, gecerli, model)
    return {"dosya": rel, "once": len(rows), "sonra": len(kalan), "silinen": len(rows) - len(kalan),
            "takim_adi_gecersiz": ad_gecersiz, "sema_bozuk": sema_bozuk, "mukerrer_kopya": kopya,
            "mukerrer_celiskili": celiski,
            "_icerik": _yaz_metin(header, kalan, terminator, bom), "_yol": path}


def kataloglari_yenile() -> tuple[int, int]:
    """``yarismalar.csv`` ve ``takimlar.csv.gz``'yi kesilmiş ``maclar.csv.gz``'den ``arsiv_kur`` ile aynı kuralla kurar."""
    import collections

    from quantfoot.data.arsiv import team_key

    arsiv = ROOT / "data" / "arsiv"
    with gzip.open(arsiv / "maclar.csv.gz", "rt", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    cat: dict[str, dict] = {}
    teams: dict[str, dict] = {}
    for r in rows:
        c = cat.setdefault(r["yarisma"], {"yarisma": r["yarisma"], "tur": r["tur"], "kaynak": r["kaynak"],
                                          "sezonlar": set(), "mac": 0, "takimlar": set()})
        c["sezonlar"].add(r["sezon"])
        c["mac"] += 1
        c["takimlar"].update((team_key(r["ev"]), team_key(r["dep"])))
        for side in ("ev", "dep"):
            k = team_key(r[side])
            t = teams.setdefault(k, {"adlar": collections.Counter(), "yarismalar": set(), "ilk": "9999", "son": "", "mac": 0})
            t["adlar"][r[side]] += 1
            t["yarismalar"].add(r["yarisma"])
            d = r["tarih"] or r["sezon"]
            t["ilk"], t["son"] = min(t["ilk"], d), max(t["son"], d)
            t["mac"] += 1
    cat_rows = sorted(({"yarisma": c["yarisma"], "tur": c["tur"], "kaynak": c["kaynak"], "ilk_sezon": min(c["sezonlar"]),
                        "son_sezon": max(c["sezonlar"]), "sezon_sayisi": len(c["sezonlar"]), "mac": c["mac"],
                        "takim_sayisi": len(c["takimlar"])} for c in cat.values()), key=lambda r: (r["tur"], r["yarisma"]))
    with (arsiv / "yarismalar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cat_rows[0]))
        w.writeheader()
        w.writerows(cat_rows)
    team_rows = sorted(({"takim": t["adlar"].most_common(1)[0][0], "anahtar": k, "yarisma_sayisi": len(t["yarismalar"]),
                         "ilk": t["ilk"], "son": t["son"], "mac": t["mac"]} for k, t in teams.items()),
                       key=lambda r: (-r["mac"], r["anahtar"]))
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=["takim", "anahtar", "yarisma_sayisi", "ilk", "son", "mac"], lineterminator="\r\n")
    w.writeheader()
    w.writerows(team_rows)
    (arsiv / "takimlar.csv.gz").write_bytes(gzip.compress(buf.getvalue().encode("utf-8"), mtime=0))
    return len(cat_rows), len(team_rows)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mod = ap.add_mutually_exclusive_group(required=True)
    mod.add_argument("--kontrol", action="store_true")
    mod.add_argument("--yaz", action="store_true")
    ap.add_argument("--katalog", action="store_true", help="--yaz ile: silinen olmasa da arşiv kataloglarını yeniden kur")
    args = ap.parse_args(argv)

    sonuclar = [isle(*d) for d in DOSYALAR if (ROOT / d[0]).exists()]
    for s in sonuclar:
        print(f"{s['dosya']}: {s['once']} -> {s['sonra']} (silinecek {s['silinen']}; "
              f"geçersiz takım adı {s['takim_adi_gecersiz']}; şema dışı {s['sema_bozuk']}; "
              f"kopya {s['mukerrer_kopya']}; çelişkili mükerrer {s['mukerrer_celiskili']})")
    toplam = sum(s["silinen"] for s in sonuclar)
    if args.kontrol:
        return 1 if toplam else 0
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    for s in sonuclar:
        if not s["silinen"]:
            continue
        icerik = s["_icerik"]
        out = gzip.compress(icerik, mtime=0) if s["_yol"].suffix == ".gz" else icerik
        s["_yol"].write_bytes(out)
        s["sha256"] = hashlib.sha256(icerik).hexdigest()
    ozet = {"veri_baslangic": VERI_BASLANGIC, "kaynak_commit": commit or None,
            "kural": "Tarihli satır tarihine göre; tarihsiz satır sezon başlangıç yılına göre tutulur.",
            "dosyalar": [{k: v for k, v in s.items() if not k.startswith("_")} for s in sonuclar]}
    if OZET.exists():  # önceki kesimlerin kaynak commit'ini koru (geri yükleme için)
        eski = json.loads(OZET.read_text(encoding="utf-8"))
        ozet["onceki"] = [*eski.get("onceki", []), {k: eski[k] for k in ("kaynak_commit", "dosyalar") if k in eski}]
    if any(s["silinen"] for s in sonuclar if s["dosya"] == "data/arsiv/maclar.csv.gz") or args.katalog:
        n_yar, n_tak = kataloglari_yenile()
        print(f"Kataloglar yenilendi: {n_yar} yarışma, {n_tak} takım")
    OZET.write_text(json.dumps(ozet, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Toplam silinen: {toplam}; özet: {OZET.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
