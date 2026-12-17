#!/usr/bin/env python3
"""Arşiv hata taraması: motor yanlış bildiğinde neden yanlış bildi?

``hata_analizi.py`` ileri kayıt defterindeki tutmayan seçimlere bakar; bu betik 2020/21 sonrası sızıntısız arşiv
tahminlerinin (``pazar_karnesi.py --tahmin-kaydet``) tamamını tarar. İki soru:

1. Yanlışların ne kadarı açıklanabilir? Brier skoru Murphy ayrışımıyla üçe bölünür: kalibrasyon hatası
   (motorun düzeltilebilir payı), ayırma gücü ve belirsizlik (futbolun kendi şansı). Ayrıca "en olası sonucu
   seç" isabeti, motorun kendi beklediği isabetle karşılaştırılır: ikisi eşitse yanlışlar olasılıkların söylediği
   kadardır, sistematik değildir.
2. Sistematik hata var mı? Her pazar için maçlar gruplara ayrılır (lig, sezon, olasılık ondalığı, gol beklentisi,
   favori farkı, ay, fiyat kaynağı, ligde kalan maç). Her grupta sapma = ortalama tahmin - gerçekleşme, gün kümeli standart hata
   ve z. Çok sayıda test yapıldığı için Benjamini-Hochberg (%5 yanlış keşif) uygulanır; ayrıca sapmanın kaç
   sezonda aynı yönde olduğu yazılır. Tek sezonluk ya da yön değiştiren sapma rastlantıdır, düzeltilmez.

Bulunan bir grup kendiliğinden düzeltme değildir: düzeltme ancak ``pazar_karnesi.py`` + ``karne_kiyas.py`` kuralını
geçerse birleşir.

    python scripts/pazar_karnesi.py --tahmin-kaydet /tmp/karne.npz
    python scripts/arsiv_hata_taramasi.py --tahmin /tmp/karne.npz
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

OUT_JSON = ROOT / "reports" / "research" / "arsiv_hata_taramasi.json"
OUT_MD = ROOT / "reports" / "research" / "arsiv_hata_taramasi.md"

PAZARLAR = ("MS 1", "MS X", "MS 2", "2.5 Üst", "KG Var", "İY X", "2Y X")
EN_AZ = 500  # grup en az bu kadar maç
FDR = 0.05


def cluster_se(d: np.ndarray, g: np.ndarray) -> float:
    """Gün kümeli standart hata (ortalama için)."""
    if len(d) < 2:
        return math.nan
    _, i = np.unique(g, return_inverse=True)
    s = np.bincount(i, weights=d - d.mean())
    k = len(s)
    if k < 2:
        return math.nan
    return float(math.sqrt((s ** 2).sum() * k / (k - 1)) / len(d))


def murphy(p: np.ndarray, y: np.ndarray, bins: int = 20) -> dict:
    """Brier = güvenilirlik - ayırma + belirsizlik (eşit sayılı kutular)."""
    o = np.argsort(p, kind="stable")
    parts = np.array_split(o, bins)
    ybar = y.mean()
    rel = sum(len(ix) * (p[ix].mean() - y[ix].mean()) ** 2 for ix in parts) / len(p)
    res = sum(len(ix) * (y[ix].mean() - ybar) ** 2 for ix in parts) / len(p)
    unc = ybar * (1 - ybar)
    return {"brier": float(np.mean((p - y) ** 2)), "kalibrasyon": float(rel), "ayirma": float(res),
            "belirsizlik": float(unc)}


def bh(pvals: list[float], q: float = FDR) -> list[bool]:
    """Benjamini-Hochberg: hangi testler yanlış keşif sınırının altında."""
    m = len(pvals)
    order = np.argsort(pvals)
    ok = np.zeros(m, dtype=bool)
    kmax = 0
    for r, i in enumerate(order, 1):
        if pvals[i] <= q * r / m:
            kmax = r
    ok[order[:kmax]] = True
    return ok.tolist()


def deciles(x: np.ndarray, n: int = 10) -> np.ndarray:
    r = pd.Series(x).rank(method="first").to_numpy()
    return np.minimum((r - 1) * n // len(x), n - 1).astype(int)


def season_of(gun: np.ndarray) -> np.ndarray:
    d = pd.to_datetime(pd.Series(gun))
    return np.where(d.dt.month >= 7, d.dt.year, d.dt.year - 1)


def load(path: Path) -> dict:
    with np.load(path, allow_pickle=False) as z:
        return {"P": z["P"].astype(float), "Y": z["Y"].astype(float), "gun": z["gun"].astype(str),
                "mac": z["mac"].astype(str), "names": [str(n) for n in z["names"]]}


def archive_meta(mac: np.ndarray) -> pd.DataFrame:
    import pazar_karnesi as pk

    df = pk.load_archive()
    key = (df.MatchDate.dt.strftime("%Y-%m-%d") + "|" + df.HomeTeam.astype(str) + "|" + df.AwayTeam.astype(str))
    from quantfoot.features import sezon_sonu as ss

    t = df[["Division", "fiyat"]].copy()
    kal = ss.kalan_mac(df.Division.to_numpy(), df.MatchDate.dt.strftime("%Y-%m-%d").to_numpy(),
                       df.HomeTeam.to_numpy(), df.AwayTeam.to_numpy())
    t["kalan"] = np.where(np.isnan(kal) | (kal < 1), "?", np.where(kal <= 3, "1-3", np.where(kal <= 8, "4-8", "9+")))
    t.index = key.to_numpy()
    t = t[~t.index.duplicated()]
    return t.reindex(mac)


def groupings(d: dict, meta: pd.DataFrame) -> dict[str, np.ndarray]:
    col = {n: i for i, n in enumerate(d["names"])}
    P = d["P"]
    p1, p2, o25 = P[:, col["MS 1"]], P[:, col["MS 2"]], P[:, col["2.5 Üst"]]
    ay = pd.to_datetime(pd.Series(d["gun"])).dt.month.to_numpy()
    return {"lig": meta.Division.fillna("?").astype(str).to_numpy(),
            "sezon": season_of(d["gun"]).astype(str),
            "gol beklentisi ondalığı": deciles(o25).astype(str),
            "favori farkı ondalığı": deciles(np.abs(p1 - p2)).astype(str),
            "ay": ay.astype(str),
            "fiyat kaynağı": meta.fiyat.fillna("?").astype(str).to_numpy(),
            "kalan lig maçı": meta.kalan.fillna("?").astype(str).to_numpy()}


def scan(d: dict, meta: pd.DataFrame) -> list[dict]:
    col = {n: i for i, n in enumerate(d["names"])}
    gun, sezon = d["gun"], season_of(d["gun"])
    grp = groupings(d, meta)
    rows = []
    for market in PAZARLAR:
        p, y = d["P"][:, col[market]], d["Y"][:, col[market]]
        gruplar = dict(grp)
        gruplar["olasılık ondalığı"] = deciles(p).astype(str)
        for gname, g in gruplar.items():
            for val in np.unique(g):
                m = g == val
                n = int(m.sum())
                if n < EN_AZ:
                    continue
                e = p[m] - y[m]
                se = cluster_se(e, gun[m])
                if not np.isfinite(se) or se <= 0:
                    continue
                z = float(e.mean() / se)
                ss = [float((p[m & (sezon == s)] - y[m & (sezon == s)]).mean())
                      for s in np.unique(sezon[m]) if (m & (sezon == s)).sum() >= 50]
                ayni = sum(1 for v in ss if np.sign(v) == np.sign(e.mean()))
                rows.append({"pazar": market, "grup": gname, "deger": str(val), "n": n,
                             "tahmin": round(float(p[m].mean()), 4), "gercek": round(float(y[m].mean()), 4),
                             "sapma": round(float(e.mean()), 4), "se": round(se, 4), "z": round(z, 2),
                             "p": float(math.erfc(abs(z) / math.sqrt(2))), "ayni_yon_sezon": ayni,
                             "sezon_sayisi": len(ss)})
    keep = bh([r["p"] for r in rows])
    for r, k in zip(rows, keep):
        r["anlamli"] = bool(k)
    return rows


def explain(d: dict) -> dict:
    col = {n: i for i, n in enumerate(d["names"])}
    P, Y = d["P"], d["Y"]
    ms = P[:, [col["MS 1"], col["MS X"], col["MS 2"]]]
    yms = Y[:, [col["MS 1"], col["MS X"], col["MS 2"]]]
    pick = ms.argmax(axis=1)
    rows = np.arange(len(ms))
    out = {"ms_en_olasi": {"isabet": round(float(yms[rows, pick].mean()), 4),
                           "beklenen": round(float(ms[rows, pick].mean()), 4),
                           "beraberlik_secilen": int((pick == 1).sum())}}
    # Yanlış bilinen maçlarda gerçekleşen sonuç
    wrong = yms[rows, pick] == 0
    real = yms.argmax(axis=1)
    out["ms_yanlislar"] = {"mac": int(wrong.sum()),
                           "beraberlik_bitti": round(float((real[wrong] == 1).mean()), 4),
                           "surpriz_galibiyet": round(float((real[wrong] != 1).mean()), 4)}
    out["murphy"] = {m: {k: round(v, 5) for k, v in murphy(P[:, col[m]], Y[:, col[m]]).items()}
                     for m in PAZARLAR}
    return out


def _pct(x: float) -> str:
    return f"%{100 * x:.1f}".replace(".", ",")


def write_md(meta: dict, ex: dict, rows: list[dict]) -> str:
    e = ex["ms_en_olasi"]
    w = ex["ms_yanlislar"]
    L = ["# Arşiv hata taraması", "",
         f"Arşiv: {meta['mac']} maç ({meta['donem'][0]} – {meta['donem'][1]}), sızıntısız ileri yürüyen tahmin.", "",
         "## Yanlışların kaynağı", "",
         f"- MS'te en olası sonucu seçmek: isabet {_pct(e['isabet'])}, motorun kendi beklediği {_pct(e['beklenen'])}. "
         "İkisi neredeyse eşitse yanlışlar olasılığın söylediği kadardır.",
         f"- Yanlış bilinen {w['mac']} maçın {_pct(w['beraberlik_bitti'])}'i beraberlik, "
         f"{_pct(w['surpriz_galibiyet'])}'i diğer takımın galibiyeti. Beraberlik en olası sonuç olarak "
         f"{e['beraberlik_secilen']} maçta seçildi.",
         "- Brier ayrışımı (kalibrasyon hatası = düzeltilebilir pay, belirsizlik = futbolun şansı):", ""]
    for m, v in ex["murphy"].items():
        oran = v["kalibrasyon"] / v["brier"] if v["brier"] else 0.0
        L.append(f"  - {m}: Brier {v['brier']:.4f}; kalibrasyon hatası {v['kalibrasyon']:.5f} "
                 f"(Brier'in {_pct(oran)}'i), ayırma {v['ayirma']:.4f}, belirsizlik {v['belirsizlik']:.4f}")
    sig = sorted((r for r in rows if r["anlamli"]), key=lambda r: -abs(r["z"]))
    L += ["", "## Sistematik sapmalar", "",
          f"{len(rows)} grup testi (en az {EN_AZ} maç), Benjamini-Hochberg %{int(FDR * 100)} sonrası anlamlı: {len(sig)}. "
          "Sapma eksi ise motor az tahmin etmiş (gerçekleşme tahminden yüksek).", ""]
    if not sig:
        L.append("- Yok.")
    for r in sig:
        L.append(f"- {r['pazar']}, {r['grup']} = {r['deger']} ({r['n']} maç): tahmin {_pct(r['tahmin'])}, "
                 f"gerçek {_pct(r['gercek'])}, sapma {100 * r['sapma']:+.2f} puan (z {r['z']:+.2f}); "
                 f"{r['sezon_sayisi']} sezonun {r['ayni_yon_sezon']}'inde aynı yön")
    yakin = sorted((r for r in rows if not r["anlamli"] and abs(r["z"]) >= 2.5), key=lambda r: -abs(r["z"]))[:10]
    if yakin:
        L += ["", "Sınırda kalanlar (|z| ≥ 2,5, düzeltme sonrası anlamlı değil):", ""]
        L += [f"- {r['pazar']}, {r['grup']} = {r['deger']} ({r['n']} maç): sapma {100 * r['sapma']:+.2f} puan "
              f"(z {r['z']:+.2f}); {r['sezon_sayisi']} sezonun {r['ayni_yon_sezon']}'inde aynı yön" for r in yakin]
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--tahmin", required=True, help="pazar_karnesi.py --tahmin-kaydet çıktısı (.npz)")
    a = ap.parse_args()
    d = load(Path(a.tahmin))
    meta_df = archive_meta(d["mac"])
    rows = scan(d, meta_df)
    ex = explain(d)
    meta = {"mac": int(len(d["P"])), "donem": [str(min(d["gun"])), str(max(d["gun"]))]}
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps({"meta": meta, "aciklama": ex, "gruplar": rows}, ensure_ascii=False, indent=1),
                        encoding="utf-8")
    OUT_MD.write_text(write_md(meta, ex, rows), encoding="utf-8")
    print(f"{OUT_MD.relative_to(ROOT)} yazıldı")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
