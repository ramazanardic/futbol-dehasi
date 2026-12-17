#!/usr/bin/env python3
"""data/arsiv/maclar.csv.gz içindeki aynı maçın tekrarlarını ve çelişen skorlarını ayıklar (denetim Y24).

Arşiv birden çok kaynaktan ve sonradan ek betiklerle büyüdüğü için aynı maç iki kez kalabiliyor: eski tekilleştirme
anahtarı skoru içerdiği için aynı maçın farklı skorlu iki kopyası ikisi de kalıyordu. Burada ``arsiv.dedupe``'un
skor içermeyen anahtarı (±1 gün, normalize ev, normalize dep) tüm arşive uygulanır:

* aynı skorlu kopyalardan öncelikli kaynak kalır;
* skor çelişirse 0-0 yer tutucusu gerçek skora yenilir, yoksa öncelikli kaynak kalır; her çelişki
  ``data/quarantine/arsiv_skor_celiski.csv``'ye yazılır (kalan ve atılan satır yan yana);
* aynı yarışmada art arda iki günde farklı skorlu iki kayıt (hazırlık maçı çiftleri) iki ayrı maç sayılır.

Tekilleştirmeden önce her (kaynak, yarışma, ay) bloğu football-data sonuçlarıyla (``data/matches.csv``)
karşılaştırılır. En az ``BLOK_EN_AZ`` maçı football-data'da bulunan ve bunların yarısından azında skoru tutan blok
bozuk sayılır. Bloğun her satırı aynı gün oynanan tek bir football-data maçıyla (iki takımın adında da ortak kelime)
eşleşirse skoru ve ilk yarı skoru oradan düzeltilir ve kaynağı ``football-data`` olur; eşleşmezse satır atılır.
Hepsi önceki ve yeni haliyle ``data/quarantine/arsiv_bozuk_blok.csv``'ye yazılır. (Örnek: openfootball'un İngiltere
3-5. lig dosyalarında Kasım-Aralık 2025'te skorların ve bazı tarihlerin football-data, ESPN, football_charts ve
kulüp sitelerinden farklı olduğu görüldü.)

Satır sırası ve biçimi korunur, yalnız atılan satırlar çıkar.

    python scripts/arsiv_tekrar_temizle.py            # yaz
    python scripts/arsiv_tekrar_temizle.py --kontrol  # yalnız say; tekrar varsa çıkış kodu 1
"""

from __future__ import annotations

import argparse
import csv
import gzip
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data import arsiv as A  # noqa: E402
from quantfoot.data.ad_anahtari import ascii_katla  # noqa: E402
from quantfoot.data.elo_context import _canonical_club_key  # noqa: E402

ARSIV = ROOT / "data" / "arsiv" / "maclar.csv.gz"
CELISKI = ROOT / "data" / "quarantine" / "arsiv_skor_celiski.csv"
BOZUK = ROOT / "data" / "quarantine" / "arsiv_bozuk_blok.csv"
REFERANS = ROOT / "data" / "matches.csv"
BLOK_EN_AZ = 3


def _int(v: str) -> int | None:
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return None


def referans_skorlar(yol: Path) -> dict[tuple[str, str, str], tuple[int, int]]:
    """football-data sonuçları: (tarih, ev anahtarı, dep anahtarı) -> (ev golü, dep golü)."""
    out: dict[tuple[str, str, str], tuple[int, int]] = {}
    if not yol.exists():
        return out
    with yol.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            hg, ag = _int(r.get("FTHome", "")), _int(r.get("FTAway", ""))
            tarih = (r.get("MatchDate") or "")[:10]
            if hg is None or ag is None or len(tarih) != 10:
                continue
            out[(tarih, _canonical_club_key(r["HomeTeam"]), _canonical_club_key(r["AwayTeam"]))] = (hg, ag)
    return out


_GENEL = {"town", "city", "united", "utd", "athletic", "rovers", "rvs", "county", "wanderers", "borough", "afc", "club"}


def _kelimeler(ad: str) -> set[str]:
    k = set(re.findall(r"[a-z]+", ascii_katla(ad).lower()))
    return {t for t in k if len(t) >= 3 and t not in _GENEL} or k


def _ortak(a: set[str], b: set[str]) -> bool:
    return any(x == y or (min(len(x), len(y)) >= 5 and (x.startswith(y) or y.startswith(x))) for x in a for y in b)


def referans_gunluk(yol: Path) -> dict[str, list[dict]]:
    """football-data satırları tarihe göre: ev, dep, hg, ag, iy_ev, iy_dep."""
    out: dict[str, list[dict]] = {}
    if not yol.exists():
        return out
    with yol.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            hg, ag = _int(r.get("FTHome", "")), _int(r.get("FTAway", ""))
            tarih = (r.get("MatchDate") or "")[:10]
            if hg is None or ag is None or len(tarih) != 10:
                continue
            out.setdefault(tarih, []).append({"ev": _kelimeler(r["HomeTeam"]), "dep": _kelimeler(r["AwayTeam"]),
                                              "hg": hg, "ag": ag, "iy_ev": _int(r.get("HTHome", "")),
                                              "iy_dep": _int(r.get("HTAway", ""))})
    return out


def onar(r: dict, gunluk: dict[str, list[dict]]) -> dict | None:
    """Satırı aynı gün tek eşleşen football-data maçının skoruyla düzeltir; eşleşme yoksa ya da birden çoksa None."""
    ev, dep = _kelimeler(r["ev"]), _kelimeler(r["dep"])
    aday = [f for f in gunluk.get(r.get("tarih") or "", []) if _ortak(f["ev"], ev) and _ortak(f["dep"], dep)]
    if len(aday) != 1:
        return None
    f = aday[0]
    yeni = {**r, "hg": str(f["hg"]), "ag": str(f["ag"]), "kaynak": "football-data", "ham_skor": ""}
    yeni["iy_ev"] = "" if f["iy_ev"] is None else str(f["iy_ev"])
    yeni["iy_dep"] = "" if f["iy_dep"] is None else str(f["iy_dep"])
    return yeni


def _blok(r: dict) -> tuple[str, str, str]:
    return (r.get("kaynak", ""), r.get("yarisma", ""), (r.get("tarih") or "")[:7])


def bozuk_bloklar(satirlar: list[dict], referans: dict) -> dict[tuple[str, str, str], tuple[int, int]]:
    """Referansla karşılaştırılabilen maçlarının yarısından azında skoru tutan blokları (tutan, tutmayan) ile döndürür."""
    say: dict[tuple[str, str, str], list[int]] = {}
    for r in satirlar:
        hg, ag = _int(r.get("hg", "")), _int(r.get("ag", ""))
        if not r.get("tarih") or hg is None or ag is None:
            continue
        ref = referans.get((r["tarih"], _canonical_club_key(r["ev"]), _canonical_club_key(r["dep"])))
        if ref is None:
            continue
        say.setdefault(_blok(r), [0, 0])[0 if ref == (hg, ag) else 1] += 1
    return {k: (t, f) for k, (t, f) in say.items() if t + f >= BLOK_EN_AZ and t < f}


def temizle(satirlar: list[dict]) -> tuple[list[dict], dict, list[tuple[dict, dict]]]:
    vekil = []
    for i, r in enumerate(satirlar):
        vekil.append({**r, "hg": _int(r["hg"]), "ag": _int(r["ag"]), "ham_skor": r.get("ham_skor") or None,
                      "tarih": r["tarih"] or "", "_i": i})
    celiski: list = []
    kalan, ist = A.dedupe(vekil, A.KAYNAK_ONCELIGI, celiskiler=celiski)
    tut = {r["_i"] for r in kalan}
    return [r for i, r in enumerate(satirlar) if i in tut], ist, [(satirlar[a["_i"]], satirlar[b["_i"]]) for a, b in celiski]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arsiv", type=Path, default=ARSIV)
    ap.add_argument("--celiski", type=Path, default=CELISKI)
    ap.add_argument("--bozuk", type=Path, default=BOZUK)
    ap.add_argument("--referans", type=Path, default=REFERANS)
    ap.add_argument("--kontrol", action="store_true")
    a = ap.parse_args(argv)
    with gzip.open(a.arsiv, "rt", encoding="utf-8", newline="") as f:
        oku = csv.DictReader(f)
        alanlar = list(oku.fieldnames or [])
        satirlar = list(oku)
    bloklar = bozuk_bloklar(satirlar, referans_skorlar(a.referans))
    for k, (t, f) in sorted(bloklar.items()):
        print(f"bozuk blok {k}: football-data ile {t} tutan, {f} tutmayan")
    gunluk = referans_gunluk(a.referans) if bloklar else {}
    duzeltilmis: list[dict] = []
    bozuk: list[tuple[dict, dict | None]] = []
    for r in satirlar:
        if _blok(r) not in bloklar:
            duzeltilmis.append(r)
            continue
        yeni = onar(r, gunluk)
        bozuk.append((r, yeni))
        if yeni is not None:
            duzeltilmis.append(yeni)
    onarilan = sum(y is not None for _, y in bozuk)
    kalan, ist, celiski = temizle(duzeltilmis)
    atilan = len(satirlar) - len(kalan)
    print(f"{len(satirlar):,} satır: {len(bozuk):,} bozuk blok satırı ({onarilan:,} football-data ile düzeltildi), "
          f"{ist['tekrar']:,} aynı skorlu tekrar, {ist['celiski']:,} çelişen skor, {atilan:,} satır atılacak.")
    if a.kontrol:
        return 1 if atilan or bozuk else 0
    if not atilan and not bozuk:
        return 0
    with gzip.open(a.arsiv, "wt", encoding="utf-8", newline="", compresslevel=9) as g:
        w = csv.DictWriter(g, fieldnames=alanlar)
        w.writeheader()
        w.writerows(kalan)
    if bozuk:
        a.bozuk.parent.mkdir(parents=True, exist_ok=True)
        yeni_alan = ["hg", "ag", "iy_ev", "iy_dep"]
        with a.bozuk.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(alanlar + ["islem"] + [f"yeni_{k}" for k in yeni_alan])
            for eski, yeni in bozuk:
                w.writerow([eski.get(k, "") for k in alanlar] + ["duzeltildi" if yeni else "atildi"]
                           + [(yeni or {}).get(k, "") for k in yeni_alan])
    if celiski:
        a.celiski.parent.mkdir(parents=True, exist_ok=True)
        anahtar = ["tarih", "yarisma", "ev", "dep", "hg", "ag", "durum", "kaynak"]
        with a.celiski.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow([f"kalan_{k}" for k in anahtar] + [f"atilan_{k}" for k in anahtar])
            for k_r, a_r in celiski:
                w.writerow([k_r.get(k, "") for k in anahtar] + [a_r.get(k, "") for k in anahtar])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
