"""Nesine değer eşiği eğrisi: eşik düşerse ya da pazar genişlerse öneri sayısı ve kâr nasıl değişir.

İleri kayıttaki her maç öncesi Nesine satırında (``nesine.jsonl``: ``oranlar`` x ``motor_p``) her (maç, pazar) için
EV'nin eşiği ilk geçtiği an öneri sayılır. Her öneri iki ölçüyle değerlendirilir:

- ``CLV``: Nesine oranı x kapanıştaki keskin fiyattan (``fiyatlar.jsonl``, başlamadan önceki son fiyat) hesaplanan
  motor olasılığı - 1. Sonuçtan bağımsızdır, az örnekte de anlamlıdır; uzun vadeli kârın en iyi göstergesi.
- ``ROI``: sonuçlanan önerilerde birim bahis getirisi (gürültülü; yalnız destek için).

Hata payı maç kümeli (aynı maçtaki öneriler birlikte oynar). İki kapsam: ``bugun`` (MS, 2.5, İY, İY/MS: bugünkü
değer seçimlerinin baktığı pazarlar) ve ``tum`` (kayıttaki bütün pazarlar, kombine dahil). Zaman ayrımı için dönem
ikiye bölünür.

    python scripts/esik_egrisi.py                 # data/ileri_kayit, tüm aylar
    python scripts/esik_egrisi.py --json out.json
"""

from __future__ import annotations

import argparse
import collections
import json
import math
from pathlib import Path
import sys
from typing import Any, Callable, Iterable, Mapping

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402

ESIKLER = (-0.10, -0.05, -0.02, 0.0, 0.02, 0.04, 0.06, 0.10)
MAX_EV = 0.50
BUGUNKU = ("MS", "2.5", "İY", "İY/MS")


def aile(m: str) -> str:
    if m in ("MS 1", "MS X", "MS 2"):
        return "MS"
    if m in ("2.5 Üst", "2.5 Alt"):
        return "2.5"
    if m.startswith("İY/MS"):
        return "İY/MS"
    if m in ("İY 1", "İY X", "İY 2"):
        return "İY"
    if " + " in m or "&" in m:
        return "kombine"
    return "diğer"


def adaylar(nesine: Iterable[Mapping[str, Any]]) -> list[tuple[str, str, str, float, float]]:
    """(maç, pazar, kayıt saati, Nesine oranı, kayıt anındaki motor olasılığı); yalnız başlamadan önceki satırlar."""
    out = []
    for r in nesine:
        try:
            if IK.utc(r["kayit_utc"]) >= IK.utc(r["kickoff_utc"]):
                continue
        except (KeyError, TypeError, ValueError):
            continue
        mp = r.get("motor_p") or {}
        for k, o in (r.get("oranlar") or {}).items():
            p = mp.get(k)
            if isinstance(p, (int, float)) and isinstance(o, (int, float)) and o > 1.0 and 0 < p < 1:
                out.append((r["id"], k, r["kayit_utc"], float(o), float(p)))
    out.sort(key=lambda c: c[2])
    return out


def _kumeli(degerler: list[tuple[str, float]]) -> tuple[float, float]:
    """Ortalama ve maç kümeli standart hata."""
    if not degerler:
        return math.nan, math.nan
    n = len(degerler)
    m = sum(v for _, v in degerler) / n
    toplam: dict[str, float] = collections.defaultdict(float)
    for mac, v in degerler:
        toplam[mac] += v - m
    g = len(toplam)
    if g < 2:
        return m, math.nan
    var = g / (g - 1) * sum(s * s for s in toplam.values()) / (n * n)
    return m, math.sqrt(var)


def secimler(cands: list[tuple[str, str, str, float, float]], esik: float,
             kapsam: Callable[[str], bool] = lambda _k: True) -> list[tuple[str, str, str, float, float]]:
    """Her (maç, pazar) için EV'nin [esik, MAX_EV) aralığına ilk girdiği satır."""
    ilk: dict[tuple[str, str], tuple] = {}
    for c in cands:
        mac, k, _ts, o, p = c
        if (mac, k) in ilk or not kapsam(k):
            continue
        if esik <= o * p - 1.0 < MAX_EV:
            ilk[(mac, k)] = c
    return list(ilk.values())


def ozet(secilen: list[tuple[str, str, str, float, float]], kapanis_p: Mapping[str, Mapping[str, float]],
         sonuc: Mapping[str, tuple[Any, Any]], gun: float) -> dict[str, Any]:
    clv, roi = [], []
    for mac, k, _ts, o, _p in secilen:
        pc = (kapanis_p.get(mac) or {}).get(k)
        if pc is not None:
            clv.append((mac, o * pc - 1.0))
        r = sonuc.get(mac)
        if r is not None:
            w = IK.outcome(k, r[0], r[1])
            if w is not None:
                roi.append((mac, (o - 1.0) if w else -1.0))
    c, cse = _kumeli(clv)
    g, gse = _kumeli(roi)
    return {"oneri": len(secilen), "gunde": round(len(secilen) / gun, 2) if gun else None,
            "mac": len({s[0] for s in secilen}), "clv_n": len(clv), "clv": c, "clv_se": cse,
            "roi_n": len(roi), "roi": g, "roi_se": gse}


def kapanis_olasiliklari(fiyatlar: list[Mapping[str, Any]], kickoffs: Mapping[str, str],
                         lig: Mapping[str, str | None]) -> dict[str, dict[str, float]]:
    import ileri_kayit as IKS

    out: dict[str, dict[str, float]] = {}
    for mac, c in IK.closing_prices(fiyatlar, kickoffs).items():
        if not c.get("x12"):
            continue
        try:
            _k, yari, full = IKS._probs(c["x12"], c.get("ou25"), lig.get(mac))
        except (ValueError, KeyError, TypeError):
            continue
        out[mac] = {**full, **yari}
    return out


def main(argv: list[str] | None = None) -> dict[str, Any]:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--kok", type=Path, default=ROOT / "data" / "ileri_kayit")
    ap.add_argument("--json", type=Path)
    args = ap.parse_args(argv)
    L = IK.Ledger(args.kok)
    nesine = L.read("nesine")
    ko = {r["id"]: r["kickoff_utc"] for r in L.read("tahminler")}
    for r in nesine:
        ko.setdefault(r["id"], r["kickoff_utc"])
    lig = {r["id"]: r.get("lig_adi") for r in nesine}
    kp = kapanis_olasiliklari(L.read("fiyatlar"), ko, lig)
    sonuc = {r["id"]: (r["ft"], r.get("ht")) for r in L.read("sonuclar") if r.get("ft") is not None}
    cands = adaylar(nesine)
    if not cands:
        print("Kayıtta Nesine satırı yok.")
        return {}
    gunler = sorted({IK.utc(ko[c[0]]).date() for c in cands})
    gun = (gunler[-1] - gunler[0]).days + 1
    orta = gunler[0] + (gunler[-1] - gunler[0]) / 2
    rapor: dict[str, Any] = {"gun": gun, "mac": len({c[0] for c in cands}), "satirlar": []}
    print(f"{gunler[0]}..{gunler[-1]} ({gun} gün), {rapor['mac']} maç. CLV: kapanış keskin fiyatına göre EV.")
    kapsamlar = {"bugun": lambda k: aile(k) in BUGUNKU, "tum": lambda _k: True}
    for ad, f in kapsamlar.items():
        for esik in ESIKLER:
            sec = secimler(cands, esik, f)
            o = ozet(sec, kp, sonuc, gun)
            erken = ozet([s for s in sec if IK.utc(ko[s[0]]).date() <= orta], kp, sonuc, gun / 2)
            gec = ozet([s for s in sec if IK.utc(ko[s[0]]).date() > orta], kp, sonuc, gun / 2)
            rapor["satirlar"].append({"kapsam": ad, "esik": esik, **o, "clv_erken": erken["clv"], "clv_gec": gec["clv"]})
            print(f"{ad:5} eşik {esik:+.2f}: günde {o['gunde']:5} öneri ({o['oneri']:4}, {o['mac']:3} maç)  "
                  f"CLV {o['clv']:+.3f} ±{o['clv_se']:.3f} (ilk yarı {erken['clv']:+.3f}, ikinci {gec['clv']:+.3f})  "
                  f"ROI {o['roi']:+.3f} ±{o['roi_se']:.3f} (n={o['roi_n']})")
    aileler = collections.defaultdict(list)
    for s in secimler(cands, 0.0):
        aileler[aile(s[1])].append(s)
    for a, sec in sorted(aileler.items()):
        o = ozet(sec, kp, sonuc, gun)
        rapor.setdefault("aile_esik0", {})[a] = o
        print(f"aile {a:8} eşik +0.00: {o['oneri']:3} öneri  CLV {o['clv']:+.3f} ±{o['clv_se']:.3f}")
    if args.json:
        args.json.write_text(json.dumps(rapor, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return rapor


if __name__ == "__main__":
    main()
