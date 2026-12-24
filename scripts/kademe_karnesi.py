#!/usr/bin/env python3
"""Kademe karnesi: motorun en emin olduğu maçlarda gerçek isabet ne?

Her pazarda maçlar motor olasılığına göre büyükten küçüğe sıralanır ve dilimlere ayrılır (ilk %40, %20, %10,
%5, %1). Her dilim için: ortalama tahmin, gerçekleşme oranı (Wilson %95 aralığıyla), dilime girmek için gereken
en düşük olasılık (eşik) ve oran varsa getiri. Örnek: "500 maçın 200'ü beraberlik adayı, en güçlü 100'ü, en
güçlü 50'si" = MS X için ilk %40, %20, %10.

İki bölüm (sonuç: reports/research/kademe_karnesi.md ve .json):

A. Arşiv, sızıntısız (``pazar_karnesi.py --tahmin-kaydet`` ile kaydedilen 2020/21 ve sonrası tahminler). Getiri
   yalnız Pinnacle fiyatlı maçlarda, Bet365 ve piyasanın en yüksek oranıyla (arşivde yalnız MS ve 2.5 oranı var).
   Karşılaştırma: aynı dilim Bet365'in kendi (marjsız) olasılığıyla sıralanırsa gerçekleşme oranı ne olurdu.
   MS ve 2.5'te motor olasılığı Pinnacle fiyatının kendisidir, yani motor sıralaması Pinnacle sıralamasıdır.
B. İleri kayıt, Nesine: arşivden öğrenilen dilim eşikleri maç öncesi kaydedilen motor olasılığına uygulanır;
   isabet ve Nesine oranıyla getiri.

``--esik-kaydet`` beraberlik kademesi eşiklerini ``data/calibration/beraberlik_kademesi.json`` dosyasına yazar;
günlük rapor (``gunun_maclari.py``) bu eşiklerle her maça beraberlik kademesi etiketi koyar. Kademe bir sıralama
etiketidir, olasılığı değiştirmez ve değer onayı değildir.

    python scripts/pazar_karnesi.py --tahmin-kaydet /tmp/karne.npz
    python scripts/kademe_karnesi.py --tahmin /tmp/karne.npz [--esik-kaydet]
"""

from __future__ import annotations

import argparse
import datetime as dt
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

OUT_JSON = ROOT / "reports" / "research" / "kademe_karnesi.json"
OUT_MD = ROOT / "reports" / "research" / "kademe_karnesi.md"
ESIK_JSON = ROOT / "data" / "calibration" / "beraberlik_kademesi.json"

DILIMLER = (0.40, 0.20, 0.10, 0.05, 0.01)
# Beraberlik kademeleri: günlük rapordaki etiketler (ilk %40 / %20 / %10)
BERABERLIK_KADEMELERI = (("aday", 0.40), ("güçlü aday", 0.20), ("en güçlü aday", 0.10))
# Arşiv pazarı -> (Bet365 sütunları, en yüksek oran sütunları, seçeneğin sırası)
ORANLI = {"MS 1": (("OddHome", "OddDraw", "OddAway"), ("MaxHome", "MaxDraw", "MaxAway"), 0),
          "MS X": (("OddHome", "OddDraw", "OddAway"), ("MaxHome", "MaxDraw", "MaxAway"), 1),
          "MS 2": (("OddHome", "OddDraw", "OddAway"), ("MaxHome", "MaxDraw", "MaxAway"), 2),
          "2.5 Üst": (("Over25", "Under25"), ("MaxOver25", "MaxUnder25"), 0),
          "2.5 Alt": (("Over25", "Under25"), ("MaxOver25", "MaxUnder25"), 1)}
# Raporlanan pazarlar; "1 - X" tümleyen pazar
PAZARLAR = ("MS 1", "MS X", "MS 2", "İY X", "2Y X", "İY/MS 0/0", "MS skoru 0-0", "MS skoru 1-1",
            "1.5 Üst", "2.5 Üst", "2.5 Alt", "3.5 Alt", "KG Var", "KG Yok")
TUMLEYEN = {"2.5 Alt": "2.5 Üst", "3.5 Alt": "3.5 Üst", "KG Yok": "KG Var", "1.5 Alt": "1.5 Üst"}


def wilson(k: float, n: int, z: float = 1.96) -> tuple[float, float]:
    if n <= 0:
        return (math.nan, math.nan)
    p = k / n
    c = p + z * z / (2 * n)
    r = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - r) / (1 + z * z / n), (c + r) / (1 + z * z / n))


def market_column(P: np.ndarray, Y: np.ndarray, names: list[str], market: str) -> tuple[np.ndarray, np.ndarray]:
    col = {n: i for i, n in enumerate(names)}
    if market in col:
        return P[:, col[market]], Y[:, col[market]]
    base = TUMLEYEN[market]
    return 1.0 - P[:, col[base]], 1.0 - Y[:, col[base]]


def tier_rows(p: np.ndarray, y: np.ndarray, *, odds: dict[str, np.ndarray] | None = None,
              rival: np.ndarray | None = None) -> list[dict]:
    """Dilim satırları. ``odds``: ad -> ondalık oran (NaN: oran yok, getiriye girmez). ``rival``: karşılaştırma
    sıralaması (aynı dilim büyüklüğünde gerçekleşme oranı)."""
    order = np.argsort(-p, kind="stable")
    rows = []
    for q in DILIMLER:
        k = max(1, int(round(len(p) * q)))
        s = order[:k]
        hit = float(y[s].sum())
        lo, hi = wilson(hit, k)
        row = {"dilim": q, "n": int(k), "esik": round(float(p[s].min()), 4), "tahmin": round(float(p[s].mean()), 4),
               "gercek": round(hit / k, 4), "aralik": [round(lo, 4), round(hi, 4)]}
        for ad, o in (odds or {}).items():
            oo = o[s]
            ok = np.isfinite(oo) & (oo > 1)
            if ok.sum() >= 30:
                ret = np.where(y[s][ok] == 1, oo[ok] - 1, -1.0)
                se = float(ret.std(ddof=1) / math.sqrt(ok.sum()))
                row[f"getiri_{ad}"] = {"n": int(ok.sum()), "roi": round(float(ret.mean()), 4), "sh": round(se, 4)}
        if rival is not None:
            r = np.argsort(-rival, kind="stable")[:k]
            row["rakip_gercek"] = round(float(y[r].mean()), 4)
        rows.append(row)
    return rows


def thresholds(p: np.ndarray) -> dict[float, float]:
    """Dilim eşikleri: ilk q diliminin en düşük olasılığı."""
    srt = np.sort(p)[::-1]
    return {q: float(srt[max(1, int(round(len(p) * q))) - 1]) for q in DILIMLER}


def load_npz(path: Path) -> dict:
    with np.load(path, allow_pickle=False) as z:
        return {"P": z["P"].astype(float), "Y": z["Y"].astype(float), "gun": z["gun"].astype(str),
                "mac": z["mac"].astype(str), "names": [str(n) for n in z["names"]]}


def archive_odds(mac: np.ndarray) -> pd.DataFrame:
    """Tahmin satırlarıyla aynı sırada arşiv oranları ve fiyat kaynağı (maç anahtarı: gün|ev|dep)."""
    import pazar_karnesi as pk

    df = pk.load_archive()
    key = (df.MatchDate.dt.strftime("%Y-%m-%d") + "|" + df.HomeTeam.astype(str) + "|" + df.AwayTeam.astype(str))
    cols = sorted({c for b, m, _ in ORANLI.values() for c in (*b, *m)}) + ["fiyat"]
    t = df[cols].copy()
    t.index = key.to_numpy()
    t = t[~t.index.duplicated()]
    return t.reindex(mac)


def run_archive(d: dict) -> tuple[dict, dict]:
    P, Y, names = d["P"], d["Y"], d["names"]
    od = archive_odds(d["mac"])
    pin = (od.fiyat == "Pinnacle").to_numpy()
    out, esik = {}, {}
    for market in PAZARLAR:
        p, y = market_column(P, Y, names, market)
        odds, rival = None, None
        if market in ORANLI:
            b365, mx, j = ORANLI[market]
            ob = od[list(b365)].apply(pd.to_numeric, errors="coerce").to_numpy(float)
            om = od[list(mx)].apply(pd.to_numeric, errors="coerce").to_numpy(float)
            odds = {"bet365": np.where(pin, ob[:, j], np.nan), "en_yuksek": np.where(pin, om[:, j], np.nan)}
            inv = 1.0 / ob
            rival = inv[:, j] / inv.sum(axis=1)
            rival = np.where(np.isfinite(rival), rival, p)  # Bet365 fiyatı yoksa motorun kendi sırası
        out[market] = {"n": int(len(p)), "taban": round(float(y.mean()), 4), "dilimler": tier_rows(p, y, odds=odds, rival=rival)}
        esik[market] = thresholds(p)
    meta = {"mac": int(len(P)), "donem": [str(min(d["gun"])), str(max(d["gun"]))],
            "pinnacle_fiyatli": int(pin.sum())}
    return {"meta": meta, "pazarlar": out}, esik


def run_forward(esik: dict) -> dict:
    """Arşiv eşiklerini ileri kayıttaki motor olasılığına uygular; Nesine oranıyla isabet ve getiri."""
    import pazar_karnesi as pk

    d, meta = pk.load_forward()
    out: dict = {"meta": {"sonuclu_mac": meta.get("sonuclu_mac", 0)}, "pazarlar": {}}
    if d.empty:
        return out
    for market in PAZARLAR:
        r = d[d.pazar == market.replace("MS skoru", "Skor")]  # defterdeki ad: "Skor 0-0"
        if r.empty or market not in esik:
            continue
        p, y, o = r.p.to_numpy(float), r.y.to_numpy(float), r.oran.to_numpy(float)
        rows = []
        for q in DILIMLER:
            s = p >= esik[market][q]
            k = int(s.sum())
            row = {"dilim": q, "esik": round(esik[market][q], 4), "n": k}
            if k:
                hit = float(y[s].sum())
                ret = np.where(y[s] == 1, o[s] - 1, -1.0)
                lo, hi = wilson(hit, k)
                row.update({"tahmin": round(float(p[s].mean()), 4), "gercek": round(hit / k, 4),
                            "aralik": [round(lo, 4), round(hi, 4)], "nesine_roi": round(float(ret.mean()), 4),
                            "nesine_ort_oran": round(float(o[s].mean()), 2)})
            rows.append(row)
        out["pazarlar"][market] = {"n": int(len(r)), "taban": round(float(y.mean()), 4), "dilimler": rows}
    return out


def _pct(x: float | None) -> str:
    return "—" if x is None or not np.isfinite(x) else f"%{100 * x:.1f}".replace(".", ",")


def write_md(arsiv: dict, ileri: dict) -> str:
    m = arsiv["meta"]
    lines = ["# Kademe karnesi", "",
             f"Arşiv: {m['mac']} maç ({m['donem'][0]} – {m['donem'][1]}), sızıntısız ileri yürüyen tahmin. "
             f"Getiri yalnız Pinnacle fiyatlı {m['pinnacle_fiyatli']} maçta. Dilim: motorun en emin olduğu ilk "
             "%40 / %20 / %10 / %5 / %1 maç. Aralık: gerçekleşme oranının %95 Wilson aralığı. \"Bet365 sırası\": "
             "aynı sayıda maç Bet365'in kendi olasılığıyla seçilseydi gerçekleşme oranı. MS ve 2.5'te motor "
             "olasılığı Pinnacle fiyatının kendisidir. Getirilerdeki ± değeri %95 aralıktır; bir dilimin getirisi onlarca "
             "satır içinden okunduğu için tek başına kanıt sayılmaz.", ""]
    for market, v in arsiv["pazarlar"].items():
        lines.append(f"## {market} (tüm maçlarda gerçekleşme {_pct(v['taban'])})")
        lines.append("")
        for r in v["dilimler"]:
            s = (f"- İlk %{int(r['dilim'] * 100)} ({r['n']} maç, olasılık ≥ {_pct(r['esik'])}): tahmin "
                 f"{_pct(r['tahmin'])}, gerçek {_pct(r['gercek'])} [{_pct(r['aralik'][0])}, {_pct(r['aralik'][1])}]")
            if "rakip_gercek" in r:
                s += f"; Bet365 sırası {_pct(r['rakip_gercek'])}"
            for ad, et in (("bet365", "Bet365"), ("en_yuksek", "en yüksek oran")):
                g = r.get(f"getiri_{ad}")
                if g:
                    s += f"; getiri {et} {100 * g['roi']:+.1f} ± {196 * g['sh']:.1f}".replace(".", ",")
            lines.append(s)
        lines.append("")
    lines += ["## İleri kayıt (Nesine oranı, maç öncesi kaydedilen motor olasılığı)", "",
              f"Sonuçlu maç: {ileri['meta'].get('sonuclu_mac', 0)}. Eşikler arşivden.", ""]
    for market, v in ileri.get("pazarlar", {}).items():
        lines.append(f"- {market} ({v['n']} maç, gerçekleşme {_pct(v['taban'])}): " + "; ".join(
            f"ilk %{int(r['dilim'] * 100)}: {r['n']} maç" + (
                f", gerçek {_pct(r['gercek'])}, Nesine getiri {100 * r['nesine_roi']:+.1f}".replace(".", ",")
                if r["n"] else "") for r in v["dilimler"]))
    lines.append("")
    return "\n".join(lines)


def esik_dosyasi(arsiv: dict, esik: dict) -> dict:
    mx = arsiv["pazarlar"]["MS X"]["dilimler"]
    gercek = {r["dilim"]: r["gercek"] for r in mx}
    return {"aciklama": "Beraberlik kademesi eşikleri (MS X olasılığı). Sıralama etiketidir, olasılığı değiştirmez ve "
                        "değer onayı değildir. scripts/kademe_karnesi.py --esik-kaydet üretir.",
            "uretim": dt.date.today().isoformat(), "donem": arsiv["meta"]["donem"], "mac": arsiv["meta"]["mac"],
            "taban": arsiv["pazarlar"]["MS X"]["taban"],
            "kademeler": [{"ad": ad, "dilim": q, "esik": round(esik["MS X"][q], 4), "gecmis_gercek": gercek[q]}
                          for ad, q in BERABERLIK_KADEMELERI]}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tahmin", type=Path, help="pazar_karnesi.py --tahmin-kaydet çıktısı (yoksa arşiv yeniden hesaplanır)")
    ap.add_argument("--esik-kaydet", action="store_true", help=f"beraberlik eşiklerini {ESIK_JSON.relative_to(ROOT)} dosyasına yaz")
    a = ap.parse_args()
    path = a.tahmin
    if path is None:
        import tempfile
        import pazar_karnesi as pk

        path = Path(tempfile.mkdtemp()) / "karne.npz"
        pk.run_archive(save=path)
    arsiv, esik = run_archive(load_npz(path))
    ileri = run_forward(esik)
    OUT_JSON.write_text(json.dumps({"arsiv": arsiv, "ileri_kayit": ileri}, ensure_ascii=False, indent=1), encoding="utf-8")
    OUT_MD.write_text(write_md(arsiv, ileri), encoding="utf-8")
    if a.esik_kaydet:
        ESIK_JSON.write_text(json.dumps(esik_dosyasi(arsiv, esik), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{OUT_MD.relative_to(ROOT)} yazıldı")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
