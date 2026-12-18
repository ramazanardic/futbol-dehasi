#!/usr/bin/env python3
"""Lig/segment düzeyinde piyasa verimsizliği: motor Pinnacle kapanışından ölçülebilir biçimde daha iyi mi?

Araştırma betiği; canlı motoru değiştirmez. Girdi ``pazar_karnesi.py --tahmin-kaydet`` çıktısıdır (A bölümünün
sızıntısız ileri-yürüyen tahminleri, 2020/21'den bugüne), bu yüzden kurulum pazar karnesiyle bire bir aynıdır.

Yalnız motor girdisi Pinnacle olan (``fiyat == "Pinnacle"``) ve Pinnacle kapanışı (``PSC*``) bulunan maçlar.
Ölçüt maç başına marjsız log-loss farkı ``d = LL(motor) − LL(kapanış)``; negatifse motor daha iyi.
Pazarlar: MS (üç seçenek) ve 2.5 Alt/Üst. Kapanış power yöntemiyle marjından arındırılır (motorla aynı yöntem).

Segmentler: her lig; lig grupları (büyük beş, diğer birinci ligler, ikinci ligler, alt ligler); düşük likidite
vekili olarak Pinnacle kapanış marjının beşte birlik dilimleri (sınırlar yalnız keşif sezonlarından).

Seçim yanlılığına karşı: keşif sezonları (varsayılan 2020/21–2022/23) segment seçer, doğrulama sezonları
(2023/24 ve sonrası) seçilenleri sınar. Keşifte seçilme ölçütü önceden konmuştur: keşif ortalaması sıfırın altında.
Doğrulamada tek yönlü sınama (H1: d < 0), seçilen segmentler arasında Holm düzeltmesi. Ek olarak tüm dönem ve tüm
segmentler için Benjamini-Hochberg. %95 aralıklar maç kümeli bootstrap (her satır bir maç, maç birlikte örneklenir).

İkinci soru (CLV kaynağı): motor açılış fiyatından (``PS*``) hangi yöne ayrılıyorsa kapanış da o yöne mi gidiyor?
``x = motor − açılış``, ``y = kapanış − açılış`` (ev sahibi ve 2.5 Üst olasılığı); korelasyon, eğim ve yön isabeti.

    python scripts/pazar_karnesi.py --tahmin-kaydet <dosya.npz>   # önce (uzun sürer)
    python scripts/piyasa_verimsizligi.py --tahmin <dosya.npz>

Yazar: ``reports/research/piyasa_verimsizligi.md`` ve ``.json``.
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

from quantfoot.data.fixture_scope import kadin_disi  # noqa: E402
from quantfoot.models.kapanis_motoru import devig_power_batch  # noqa: E402

OUT_JSON = ROOT / "reports" / "research" / "piyasa_verimsizligi.json"
OUT_MD = ROOT / "reports" / "research" / "piyasa_verimsizligi.md"
GRUPLAR = {
    "Büyük beş": ("E0", "D1", "I1", "SP1", "F1"),
    "Diğer 1. ligler": ("N1", "B1", "P1", "T1", "G1", "SC0"),
    "2. ligler": ("E1", "D2", "I2", "SP2", "F2", "SC1"),
    "Alt ligler": ("E2", "E3", "EC", "SC2", "SC3"),
}
EPS = 1e-12


# ------------------------------------------------------------------------------------------------ istatistik
def boot(d: np.ndarray, reps: int = 2000, seed: int = 7) -> tuple[float, float, float]:
    """Ortalama ve maç kümeli bootstrap %95 aralığı (her satır bir maç)."""
    d = np.asarray(d, float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(d), size=(reps, len(d)))
    m = d[idx].mean(axis=1)
    return float(d.mean()), float(np.quantile(m, 0.025)), float(np.quantile(m, 0.975))


def p_tek(d: np.ndarray) -> float:
    """H1: ortalama < 0 için tek yönlü p (normal yaklaşım; maçlar bağımsız)."""
    d = np.asarray(d, float)
    se = d.std(ddof=1) / math.sqrt(len(d))
    if se == 0:
        return 0.5
    return float(0.5 * math.erfc(-(d.mean() / se) / math.sqrt(2)))


def holm(p: list[float]) -> list[float]:
    order = np.argsort(p)
    m, out, run = len(p), [0.0] * len(p), 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (m - r) * p[i]))
        out[i] = run
    return out


def bh(p: list[float]) -> list[float]:
    order = np.argsort(p)[::-1]
    m, out, run = len(p), [0.0] * len(p), 1.0
    for r, i in enumerate(order):
        run = min(run, p[i] * m / (m - r))
        out[i] = run
    return out


# ------------------------------------------------------------------------------------------------ veri
def load(npz_path: Path) -> pd.DataFrame:
    """Tahmin dosyası + arşiv: maç başına motor, açılış ve kapanış olasılıkları ve sonuç."""
    import pazar_karnesi as pk

    z = np.load(npz_path, allow_pickle=False)
    names = [str(n) for n in z["names"]]
    col = {n: i for i, n in enumerate(names)}
    P, mac = z["P"], z["mac"].astype(str)
    tah = pd.DataFrame({"mac": mac, "m1": P[:, col["MS 1"]], "mx": P[:, col["MS X"]], "m2": P[:, col["MS 2"]],
                        "mo": P[:, col["2.5 Üst"]]})
    tah = tah.drop_duplicates("mac", keep=False)
    df = pk.load_archive()
    df = kadin_disi(df)
    df["mac"] = (df.MatchDate.dt.strftime("%Y-%m-%d") + "|" + df.HomeTeam.astype(str) + "|"
                 + df.AwayTeam.astype(str))
    df = df.drop_duplicates("mac", keep=False)
    elo = pd.read_csv(ROOT / "data" / "matches.csv", usecols=["MatchDate", "HomeTeam", "AwayTeam", "HomeElo",
                                                               "AwayElo"], low_memory=False)
    elo["mac"] = (pd.to_datetime(elo.MatchDate, errors="coerce").dt.strftime("%Y-%m-%d") + "|"
                  + elo.HomeTeam.astype(str) + "|" + elo.AwayTeam.astype(str))
    elo = elo.drop_duplicates("mac", keep=False)[["mac", "HomeElo", "AwayElo"]]
    df = df[df.fiyat == "Pinnacle"].merge(tah, on="mac", how="inner").merge(elo, on="mac", how="left")
    close = ["PSCHome", "PSCDraw", "PSCAway"]
    for c in close + ["PSCOver25", "PSCUnder25"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df[(df[close] > 1).all(axis=1)].reset_index(drop=True)
    c3 = devig_power_batch(df[close].to_numpy())
    o3 = devig_power_batch(df[["PSHome", "PSDraw", "PSAway"]].to_numpy())
    c2 = devig_power_batch(df[["PSCOver25", "PSCUnder25"]].to_numpy())
    o2 = devig_power_batch(df[["PSOver25", "PSUnder25"]].to_numpy())
    df[["c1", "cx", "c2"]] = c3
    df[["o1", "ox", "o2"]] = o3
    df["co"], df["oo"] = c2[:, 0], o2[:, 0]
    df["marj"] = (1.0 / df[close]).sum(axis=1) - 1.0
    ms = df[["m1", "mx", "m2"]].to_numpy()
    df[["m1", "mx", "m2"]] = ms / ms.sum(axis=1, keepdims=True)
    sonuc = np.where(df.FTHome > df.FTAway, 0, np.where(df.FTHome == df.FTAway, 1, 2))
    i = np.arange(len(df))
    df["ll_m_ms"] = -np.log(np.clip(df[["m1", "mx", "m2"]].to_numpy()[i, sonuc], EPS, 1))
    df["ll_c_ms"] = -np.log(np.clip(df[["c1", "cx", "c2"]].to_numpy()[i, sonuc], EPS, 1))
    ust = (df.FTHome + df.FTAway) > 2.5
    df["ll_m_25"] = -np.log(np.clip(np.where(ust, df.mo, 1 - df.mo), EPS, 1))
    df["ll_c_25"] = -np.log(np.clip(np.where(ust, df.co, 1 - df.co), EPS, 1))
    df["d_ms"] = df.ll_m_ms - df.ll_c_ms
    df["d_25"] = df.ll_m_25 - df.ll_c_25
    return df


def segments(df: pd.DataFrame, kesif: np.ndarray) -> dict[str, np.ndarray]:
    seg: dict[str, np.ndarray] = {}
    div = df.Division.to_numpy().astype(str)
    for lg in sorted(np.unique(div)):
        seg[f"lig {lg}"] = div == lg
    for g, ligler in GRUPLAR.items():
        seg[f"grup {g}"] = np.isin(div, ligler)
    sinir = np.quantile(df.marj.to_numpy()[kesif], [0.2, 0.4, 0.6, 0.8])
    dilim = np.searchsorted(sinir, df.marj.to_numpy())
    for k in range(5):
        seg[f"marj dilimi {k + 1}/5"] = dilim == k
    return seg


# ------------------------------------------------------------------------------------------------ ölçüm
def satir(d: np.ndarray) -> dict:
    if len(d) < 30:
        return {"n": int(len(d))}
    m, lo, hi = boot(d)
    return {"n": int(len(d)), "fark": m, "lo": lo, "hi": hi, "p": p_tek(d)}


def verimsizlik(df: pd.DataFrame, kesif_son: int) -> dict:
    seas = df.season.to_numpy()
    kesif, dogrulama = seas <= kesif_son, seas > kesif_son
    seg = segments(df, kesif)
    out: dict = {"kesif_sezonlari": sorted(int(s) for s in np.unique(seas[kesif])),
                 "dogrulama_sezonlari": sorted(int(s) for s in np.unique(seas[dogrulama])),
                 "n": {"kesif": int(kesif.sum()), "dogrulama": int(dogrulama.sum())}, "pazarlar": {}}
    for paz in ("ms", "25"):
        d = df[f"d_{paz}"].to_numpy()
        ok = np.isfinite(d)
        rows = []
        for name, m in seg.items():
            rows.append({"segment": name, "tum": satir(d[m & ok]), "kesif": satir(d[m & ok & kesif]),
                         "dogrulama": satir(d[m & ok & dogrulama])})
        # tüm dönem, tüm segmentler: BH
        tp = [r for r in rows if "p" in r["tum"]]
        for r, q in zip(tp, bh([r["tum"]["p"] for r in tp])):
            r["tum"]["q_bh"] = q
        # keşif → doğrulama: seçilen segmentlerde Holm
        sec = [r for r in rows if r["kesif"].get("fark", 1) < 0 and "p" in r["dogrulama"]]
        for r, q in zip(sec, holm([r["dogrulama"]["p"] for r in sec])):
            r["secildi"] = True
            r["dogrulama"]["p_holm"] = q
        for r in sec:
            r["gecti"] = bool(r["dogrulama"]["p_holm"] < 0.05 and r["dogrulama"]["hi"] < 0)
        out["pazarlar"][paz] = {"genel": {"tum": satir(d[ok]), "kesif": satir(d[ok & kesif]),
                                          "dogrulama": satir(d[ok & dogrulama])},
                                "segmentler": rows, "secilen": len(sec),
                                "gecen": [r["segment"] for r in sec if r["gecti"]]}
    return out


def yon(df: pd.DataFrame, kesif_son: int) -> dict:
    """Motorun açılıştan ayrıldığı yön kapanışın gittiği yönle uyuşuyor mu?"""
    out = {}
    seas = df.season.to_numpy()
    for ad, mcol, ocol, ccol in (("MS 1", "m1", "o1", "c1"), ("2.5 Üst", "mo", "oo", "co")):
        x = (df[mcol] - df[ocol]).to_numpy()
        y = (df[ccol] - df[ocol]).to_numpy()
        ok = np.isfinite(x) & np.isfinite(y)
        res = {}
        for donem, m in (("tum", ok), ("kesif", ok & (seas <= kesif_son)), ("dogrulama", ok & (seas > kesif_son))):
            xs, ys = x[m], y[m]
            rng = np.random.default_rng(3)
            idx = rng.integers(0, len(xs), size=(1000, len(xs)))
            def kor(a, b):
                return float(np.corrcoef(a, b)[0, 1])
            def egim(a, b):
                a = a - a.mean()
                return float((a * (b - b.mean())).sum() / max((a * a).sum(), EPS))
            ks = np.array([kor(xs[i], ys[i]) for i in idx])
            es = np.array([egim(xs[i], ys[i]) for i in idx])
            buyuk = np.abs(xs) >= 0.005
            isabet = float((np.sign(xs[buyuk]) == np.sign(ys[buyuk])).mean()) if buyuk.any() else float("nan")
            res[donem] = {"n": int(m.sum()), "ort_abs_sapma": float(np.abs(xs).mean()),
                          "ort_abs_hareket": float(np.abs(ys).mean()),
                          "kor": kor(xs, ys), "kor_lo": float(np.quantile(ks, 0.025)),
                          "kor_hi": float(np.quantile(ks, 0.975)),
                          "egim": egim(xs, ys), "egim_lo": float(np.quantile(es, 0.025)),
                          "egim_hi": float(np.quantile(es, 0.975)),
                          "n_buyuk": int(buyuk.sum()), "yon_isabeti": isabet}
        out[ad] = res
    return out


def elo_yon(df: pd.DataFrame, kesif_son: int) -> dict:
    """Bağımsız sinyal (ClubElo farkı): açılışın içermediği ve kapanışın sonradan aldığı bilgi var mı?

    Elo farkından ev sahibi galibiyet olasılığı lojistik modelle yalnız keşif sezonlarında uydurulur; doğrulama
    sezonlarında x = Elo olasılığı − açılış, y = kapanış − açılış. Motor arşivde açılış fiyatının kendisi olduğu için
    (yukarıdaki tablo) bu, fiyat dışı bir girdinin CLV kaynağı olup olamayacağına bakar."""
    he = pd.to_numeric(df.HomeElo, errors="coerce").to_numpy()
    ae = pd.to_numeric(df.AwayElo, errors="coerce").to_numpy()
    seas = df.season.to_numpy()
    ok = np.isfinite(he) & np.isfinite(ae) & np.isfinite(df.o1.to_numpy()) & np.isfinite(df.c1.to_numpy())
    z = (he - ae) / 400.0
    ev = (df.FTHome > df.FTAway).to_numpy().astype(float)
    fit = ok & (seas <= kesif_son)
    w = np.zeros(2)
    X = np.column_stack([np.ones(fit.sum()), z[fit]])
    for _ in range(25):  # Newton, iki parametreli lojistik
        pr = 1 / (1 + np.exp(-X @ w))
        g = X.T @ (ev[fit] - pr)
        H = (X * (pr * (1 - pr))[:, None]).T @ X
        w += np.linalg.solve(H, g)
    pe = 1 / (1 + np.exp(-(w[0] + w[1] * z)))
    m = ok & (seas > kesif_son)
    x = pe[m] - df.o1.to_numpy()[m]
    y = df.c1.to_numpy()[m] - df.o1.to_numpy()[m]
    rng = np.random.default_rng(4)
    idx = rng.integers(0, len(x), size=(1000, len(x)))
    eg = np.array([np.polyfit(x[i], y[i], 1)[0] for i in idx])
    kr = np.array([np.corrcoef(x[i], y[i])[0, 1] for i in idx])
    buyuk = np.abs(x) >= 0.05
    return {"n": int(m.sum()), "katsayi": [float(w[0]), float(w[1])], "kor": float(np.corrcoef(x, y)[0, 1]),
            "kor_lo": float(np.quantile(kr, 0.025)), "kor_hi": float(np.quantile(kr, 0.975)),
            "egim": float(np.polyfit(x, y, 1)[0]), "egim_lo": float(np.quantile(eg, 0.025)),
            "egim_hi": float(np.quantile(eg, 0.975)), "n_buyuk": int(buyuk.sum()),
            "yon_isabeti_buyuk": float((np.sign(x[buyuk]) == np.sign(y[buyuk])).mean()) if buyuk.any() else None,
            "ort_hareket_buyuk": float((np.sign(x[buyuk]) * y[buyuk]).mean()) if buyuk.any() else None}


# ------------------------------------------------------------------------------------------------ rapor
def _f(r: dict, k: float = 1.0) -> str:
    if "fark" not in r:
        return f"n={r['n']}"
    return f"{r['fark'] * k:+.4f} [{r['lo'] * k:+.4f}, {r['hi'] * k:+.4f}]"


def render(v: dict, y: dict, e: dict, kesif_son: int) -> str:
    L = ["# Piyasa verimsizliği: motor Pinnacle kapanışından daha iyi olduğu bir segment var mı?", "",
         "Üreten: `scripts/piyasa_verimsizligi.py` (girdi `pazar_karnesi.py --tahmin-kaydet`, aynı sızıntısız kurulum). "
         "Ölçüt: maç başına marjsız log-loss farkı motor − Pinnacle kapanışı (negatif = motor iyi). Aralıklar %95, "
         "maç kümeli bootstrap. Yalnız motor girdisi Pinnacle olan maçlar; kadın futbolu filtrelenir.", "",
         f"Keşif sezonları {v['kesif_sezonlari']} ({v['n']['kesif']} maç), doğrulama sezonları "
         f"{v['dogrulama_sezonlari']} ({v['n']['dogrulama']} maç). Keşifte ortalaması sıfırın altında kalan segment "
         "seçilir; doğrulamada tek yönlü sınama ve seçilenler arasında Holm. Başarı: Holm p < 0,05 ve %95 aralık "
         "sıfırın altında.", ""]
    for paz, ad in (("ms", "MS (1X2)"), ("25", "2.5 Alt/Üst")):
        pv = v["pazarlar"][paz]
        g = pv["genel"]
        L += [f"## {ad}", "",
              f"Genel: tüm dönem {_f(g['tum'])} (n={g['tum']['n']}), keşif {_f(g['kesif'])}, "
              f"doğrulama {_f(g['dogrulama'])}.", "",
              f"Keşifte seçilen segment: {pv['secilen']}; doğrulamada geçen: "
              f"{', '.join(pv['gecen']) if pv['gecen'] else 'yok'}.", "",
              "| Segment | keşif n | keşif fark %95 | doğrulama n | doğrulama fark %95 | p (tek y.) | Holm p | "
              "tüm dönem fark %95 | BH q |",
              "|---|---:|---|---:|---|---:|---:|---|---:|"]
        for r in pv["segmentler"]:
            dg = r["dogrulama"]
            holm_p = f"{dg['p_holm']:.3f}" if "p_holm" in dg else "seçilmedi"
            q = f"{r['tum']['q_bh']:.3f}" if "q_bh" in r["tum"] else ""
            pp = f"{dg['p']:.3f}" if "p" in dg else ""
            L.append(f"| {r['segment']} | {r['kesif']['n']} | {_f(r['kesif'])} | {dg['n']} | {_f(dg)} | {pp} | "
                     f"{holm_p} | {_f(r['tum'])} | {q} |")
        L.append("")
    L += ["## Motor kapanışın yönünü önceden biliyor mu? (CLV kaynağı)", "",
          "x = motor − Pinnacle açılış (marjsız), y = kapanış − açılış. Eğim > 0 ve aralığı sıfırı dışlıyorsa motorun "
          "açılıştan ayrıldığı yön kapanışta gerçekleşiyor demektir. Yön isabeti yalnız |x| ≥ 0,005 olan maçlarda.", "",
          "| Seçenek | Dönem | n | ort. abs(x) | ort. abs(y) | korelasyon %95 | eğim %95 | yön isabeti (n) |",
          "|---|---|---:|---:|---:|---|---|---|"]
    for ad, res in y.items():
        for donem, r in res.items():
            L.append(f"| {ad} | {donem} | {r['n']} | {r['ort_abs_sapma']:.1e} | {r['ort_abs_hareket']:.4f} | "
                     f"{r['kor']:+.3f} [{r['kor_lo']:+.3f}, {r['kor_hi']:+.3f}] | "
                     f"{r['egim']:+.3f} [{r['egim_lo']:+.3f}, {r['egim_hi']:+.3f}] | "
                     f"{r['yon_isabeti']:.3f} ({r['n_buyuk']}) |")
    L += ["", "Arşivde motorun MS ve 2.5 olasılığı Pinnacle açılış fiyatının (football-data `PS*`, toplandığı an) "
          "kendisidir; ortalama mutlak sapma 1e-11'in altında (kayan nokta gürültüsü), bu yüzden tablodaki korelasyon ve eğim gürültünün ölçümüdür, anlamı yoktur. Yani arşivde \"motor − kapanış\" farkı açılış ile "
          "kapanış arasındaki farktır ve motorun açılıştan ayrılan bir yönü yoktur.", "",
          "### Bağımsız sinyal: ClubElo farkı (fiyat dışı girdi)", "",
          f"Elo farkından ev sahibi olasılığı yalnız keşif sezonlarında uyduruldu (katsayılar {e['katsayi'][0]:+.3f}, "
          f"{e['katsayi'][1]:+.3f}); doğrulamada x = Elo olasılığı − açılış, y = kapanış − açılış (MS 1), "
          f"n = {e['n']}.", "",
          f"- Korelasyon {e['kor']:+.3f} [{e['kor_lo']:+.3f}, {e['kor_hi']:+.3f}], eğim {e['egim']:+.4f} "
          f"[{e['egim_lo']:+.4f}, {e['egim_hi']:+.4f}].",
          f"- abs(x) ≥ 0,05 olan {e['n_buyuk']} maçta yön isabeti "
          + (f"{e['yon_isabeti_buyuk']:.3f}, Elo yönünde ortalama kapanış hareketi {e['ort_hareket_buyuk']:+.4f}."
             if e["yon_isabeti_buyuk"] is not None else "yok."), ""]
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    for akis in (sys.stdout, sys.stderr):
        if akis is not None and hasattr(akis, "reconfigure"):
            try:
                akis.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tahmin", type=Path, required=True, help="pazar_karnesi.py --tahmin-kaydet çıktısı (.npz)")
    ap.add_argument("--kesif-son", type=int, default=2022, help="keşif döneminin son sezonu (başlangıç yılı)")
    args = ap.parse_args(argv)
    df = load(args.tahmin)
    v = verimsizlik(df, args.kesif_son)
    y = yon(df, args.kesif_son)
    e = elo_yon(df, args.kesif_son)
    OUT_JSON.write_text(json.dumps({"verimsizlik": v, "yon": y, "elo": e}, ensure_ascii=False, indent=1) + "\n",
                        encoding="utf-8")
    OUT_MD.write_text(render(v, y, e, args.kesif_son), encoding="utf-8")
    print("elo", e)
    for paz in ("ms", "25"):
        print(paz, "genel", v["pazarlar"][paz]["genel"], "geçen:", v["pazarlar"][paz]["gecen"])
    print(f"yazıldı: {OUT_MD.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
