#!/usr/bin/env python3
"""Global en iyi oranla hem isabet hem kâr: hangi seçimler gerçekten para kazandırdı.

Nesine dışarıda. Arşivdeki her MS ve 2,5 Alt/Üst seçiminde:
- adil olasılık: Pinnacle'ın maç öncesi fiyatından marjı çıkarılmış olasılık (power yöntemi); Pinnacle fiyatı
  olmayan maç ölçüme girmez (arşivin yedek fiyatı kuralın parçası değildir),
- oynanan oran: aynı anda piyasadaki en yüksek oran (football-data ``Max``),
- kapanış farkı: oynanan oran × Pinnacle kapanışının adil olasılığı − 1 (artıysa fiyat kapanıştan iyiydi).

Kural: oran ≥ ``--taban`` (1,30) ve en yüksek oran adil fiyatın üstündeyse (oran × adil olasılık > 1 + eşik) oyna.
Hata payı aynı günün seçimlerini tek küme sayar.
Eşik ve olasılık sınırı 2020-07 – 2023-06 arasında bakılır, 2023-07 sonrası dokunulmamış test.
Çıktı: reports/research/global_fiyat_karnesi.md ve .json. Olasılık ya da tahmin değiştirmez.

    python scripts/global_fiyat_karnesi.py
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

OUT_JSON = ROOT / "reports" / "research" / "global_fiyat_karnesi.json"
OUT_MD = ROOT / "reports" / "research" / "global_fiyat_karnesi.md"
TEST_BASI = "2023-07-01"
ESIKLER = (0.0, 0.01, 0.02, 0.03)
OLASILIK_DILIMLERI = ((0.0, 0.30), (0.30, 0.45), (0.45, 0.55), (0.55, 0.65), (0.65, 0.80))


def power_devig(odds) -> np.ndarray | None:
    """Marjı power yöntemiyle çıkar: Σ (1/oran)^k = 1."""
    o = np.asarray(odds, float)
    if o.size < 2 or not np.all(np.isfinite(o)) or np.any(o <= 1):
        return None
    q = 1.0 / o
    lo, hi = 0.3, 4.0
    for _ in range(80):
        k = (lo + hi) / 2
        if (q ** k).sum() > 1:
            lo = k
        else:
            hi = k
    return q ** ((lo + hi) / 2)


def secimler(a: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for r in a.itertuples():
        if pd.isna(r.FTHome) or pd.isna(r.FTAway):
            continue
        h, w = r.FTHome, r.FTAway
        pazarlar = (
            ("MS", (r.PSHome, r.PSDraw, r.PSAway), (r.PSCHome, r.PSCDraw, r.PSCAway), (r.MaxHome, r.MaxDraw, r.MaxAway),
             (h > w, h == w, h < w)),
            ("2.5", (r.PSOver25, r.PSUnder25), (r.PSCOver25, r.PSCUnder25), (r.MaxOver25, r.MaxUnder25),
             (h + w > 2.5, h + w < 2.5)),
        )
        for ad, ps, psc, mx, y in pazarlar:
            p = power_devig(ps)
            if p is None:
                continue
            pc = power_devig(psc)
            for i, pi in enumerate(p):
                if not np.isfinite(mx[i]) or mx[i] <= 1:
                    continue
                rows.append((r.MatchDate, r.Division, ad, float(pi), float(mx[i]),
                             np.nan if pc is None else float(pc[i]), int(bool(y[i]))))
    d = pd.DataFrame(rows, columns=["tarih", "lig", "pazar", "p", "oran", "pc", "y"])
    d["fark"] = d.p * d.oran - 1
    d["getiri"] = np.where(d.y == 1, d.oran - 1, -1.0)
    d["kapanis"] = d.pc * d.oran - 1
    return d


def gun_kumeli_se(x: pd.DataFrame) -> float:
    """Ortalama getirinin standart hatası; aynı günün seçimleri (aynı maçın iki pazarı dahil) bağımsız sayılmaz."""
    k = (x.getiri - x.getiri.mean()).groupby(x.tarih).sum()
    return float(math.sqrt((k ** 2).sum() * len(k) / (len(k) - 1)) / len(x)) if len(k) > 1 else 0.0


def ozet(x: pd.DataFrame) -> dict:
    if len(x) == 0:
        return {"secim": 0}
    se = gun_kumeli_se(x)
    k = x.kapanis.dropna()
    return {"secim": int(len(x)), "isabet": round(float(x.y.mean()), 4), "oran": round(float(x.oran.mean()), 3),
            "getiri": round(float(x.getiri.mean()), 4), "getiri_aralik": round(1.96 * se, 4),
            "kapanis": round(float(k.mean()), 4) if len(k) else None, "kapanis_n": int(len(k))}


def gunluk_ilk(x: pd.DataFrame, k: int = 5) -> dict:
    s = x.sort_values(["tarih", "p"], ascending=[True, False])
    s = s[s.groupby("tarih").cumcount() < k]
    return ozet(s)


def run(d: pd.DataFrame, taban: float) -> dict:
    d = d[(d.oran >= taban) & (d.fark < 0.5)]  # +%50 üstü fark çoğunlukla yanlış ya da eski fiyat
    tr, te = d[d.tarih < TEST_BASI], d[d.tarih >= TEST_BASI]
    out: dict = {"taban": taban, "donem": [str(d.tarih.min().date()), str(d.tarih.max().date())], "test_basi": TEST_BASI,
                 "hepsi": {"egitim": ozet(tr), "test": ozet(te)}, "esikler": {}, "isabetli": {}, "dilimler": [],
                 "ilk5": {}, "yillar": {}, "ligler": {}}
    for t in ESIKLER:
        out["esikler"][f"{t:.2f}"] = {"egitim": ozet(tr[tr.fark > t]), "test": ozet(te[te.fark > t])}
        out["isabetli"][f"{t:.2f}"] = {"egitim": ozet(tr[(tr.fark > t) & (tr.p >= 0.55)]),
                                       "test": ozet(te[(te.fark > t) & (te.p >= 0.55)])}
        out["ilk5"][f"{t:.2f}"] = gunluk_ilk(te[te.fark > t])
    x = te[te.fark > 0]
    for lo, hi in OLASILIK_DILIMLERI:
        out["dilimler"].append({"alt": lo, "ust": hi, **ozet(x[(x.p >= lo) & (x.p < hi)])})
    y = te[(te.fark > 0) & (te.p >= 0.55)]
    for yil, g in y.groupby(y.tarih.dt.year):
        out["yillar"][str(yil)] = ozet(g)
    for lig, g in y.groupby("lig"):
        if len(g) >= 100:
            out["ligler"][lig] = ozet(g)
    return out


def _p(x) -> str:
    return "—" if x is None else f"%{100 * x:.1f}".replace(".", ",")


def _s(x, n=2) -> str:
    return f"{x:.{n}f}".replace(".", ",")


def _g(x) -> str:
    return f"{100 * x:+.1f}%".replace(".", ",")


def _satir(et: str, r: dict) -> str:
    if not r.get("secim"):
        return f"- {et}: seçim yok"
    s = (f"- {et}: {r['secim']} seçim, isabet {_p(r['isabet'])}, ortalama oran {_s(r['oran'])}, getiri "
         f"{_g(r['getiri'])} (± {100 * r['getiri_aralik']:.1f})".replace(".", ","))
    if r.get("kapanis") is not None:
        s += f", kapanışa göre fiyat farkı {_g(r['kapanis'])}"
    return s


def write_md(o: dict) -> str:
    i0 = o["isabetli"]["0.00"]
    L = ["# Global en iyi oranla isabet ve kâr", "",
         "Üretim: `python scripts/global_fiyat_karnesi.py`. Nesine dışarıda. Adil olasılık Pinnacle'ın maç öncesi "
         "fiyatından, oynanan oran aynı anda piyasadaki en yüksek oran (football-data). Kapanışa göre fiyat farkı artıysa "
         f"alınan fiyat maç başlamadan önceki son adil fiyattan iyiydi. Oran ≥ {_s(o['taban'])}. Eğitim "
         f"{o['donem'][0]} – {o['test_basi']}, sonrası test ({o['donem'][1]}'e kadar). Pinnacle fiyatı olmayan maçlar "
         "dışarıda. ± değerleri %95 aralık; aynı günün seçimleri tek küme sayılır.", "", "## Sonuç", "",
         f"- En iyi denge: olasılığı en az %55 olan ve en yüksek oranın Pinnacle'ın adil fiyatının üstünde olduğu seçimler. "
         f"Testte {i0['test']['secim']} seçim, isabet {_p(i0['test']['isabet'])}, ortalama oran {_s(i0['test']['oran'])}, "
         f"getiri {_g(i0['test']['getiri'])} (± {_s(100 * i0['test']['getiri_aralik'], 1)}); eğitimde "
         f"{_g(i0['egitim']['getiri'])}.",
         "- " + ("Aralık sıfırın üstünde kalıyor." if i0["test"]["getiri"] > i0["test"]["getiri_aralik"] else
                 "Aralık sıfırı içeriyor: kazanç kanıtlı değil, yalnız olası.") + " Aynı kural Nesine'de işlemez: Nesine her seçimde adil "
         "fiyatın yaklaşık %80'ini ödüyor (`guvenli_kupon.md`).",
         "- Bu fiyatlar onlarca bürodaki en yüksek oran; tek bir büroda her zaman bulunmaz ve kazanan hesaplar sınırlanabilir.",
         "", "## Bütün seçimler (en yüksek oranla, kural yok)", "",
         _satir("Eğitim", o["hepsi"]["egitim"]), _satir("Test", o["hepsi"]["test"]), "",
         "## En yüksek oran adil fiyatın üstündeyse", ""]
    for t, v in o["esikler"].items():
        L.append(_satir(f"Fark > %{100 * float(t):.0f}, eğitim", v["egitim"]))
        L.append(_satir(f"Fark > %{100 * float(t):.0f}, test", v["test"]))
    L += ["", "## Aynı kural, olasılık ≥ %55 (isabetli seçimler)", ""]
    for t, v in o["isabetli"].items():
        L.append(_satir(f"Fark > %{100 * float(t):.0f}, eğitim", v["egitim"]))
        L.append(_satir(f"Fark > %{100 * float(t):.0f}, test", v["test"]))
    L += ["", "## Test, fark > 0, olasılık dilimleri", ""]
    for r in o["dilimler"]:
        L.append(_satir(f"%{int(100 * r['alt'])}–%{int(100 * r['ust'])}", r))
    L += ["", "## Test, günün en olası ilk 5 seçimi", ""]
    for t, v in o["ilk5"].items():
        L.append(_satir(f"Fark > %{100 * float(t):.0f}", v))
    L += ["", "## Test, olasılık ≥ %55 ve fark > 0, yıllara göre", ""]
    for y, v in o["yillar"].items():
        L.append(_satir(y, v))
    L += ["", "## Test, olasılık ≥ %55 ve fark > 0, liglere göre (en az 100 seçim; örnek küçük, kural yazılmadı)", ""]
    for lg, v in o["ligler"].items():
        L.append(_satir(lg, v))
    L.append("")
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    import pazar_karnesi as pk

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--taban", type=float, default=1.30)
    a = ap.parse_args(argv)
    arsiv = pk.load_archive()
    o = run(secimler(arsiv[arsiv.fiyat == "Pinnacle"]), a.taban)
    OUT_JSON.write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    OUT_MD.write_text(write_md(o), encoding="utf-8")
    print(f"{OUT_MD.relative_to(ROOT)} yazıldı")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
