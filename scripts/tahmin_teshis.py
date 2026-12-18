#!/usr/bin/env python3
"""Tahmin kalitesi teşhisi ve sızıntısız yeniden kalibrasyon denemesi (pazar × olasılık bandı).

Ölçüt yalnız olasılık kalitesi (log-loss); getiri ölçülmez.

A. Arşiv (``pazar_karnesi.py --tahmin-kaydet`` çıktısı, 2020/21+ sızıntısız ileri-yürüyen tahminler):
   1. MS 1/X/2 ve 2.5 Alt/Üst'te motor ile Pinnacle kapanışı (PSC*, power devig) arasındaki log-loss farkı, motor
      olasılığının bandına göre. Arşivde başka pazarın kapanış fiyatı yok.
   2. Tüm pazarlarda bant bazında kalibrasyon sapması (tahmin − gerçek) ve %95 aralığı; en belirgin sapmalar.
   3. Deneme: her pazarda logit(q) = a·logit(p) + b; test sezonunun katsayısı yalnız önceki sezonların arşiv
      tahminlerinden uydurulur (test sezonu uydurmaya girmez). Gruplarda (MS, İY, İY/MS, skorlar) her seçim ayrı
      düzeltilip satır yeniden normalleştirilir. Fark %95 aralığıyla (gün kümeli bootstrap).
C. İleri kayıt (``data/ileri_kayit``):
   1. Motor ile Nesine marjsız olasılığı (pazar ailesi içinde orantılı) arasındaki log-loss farkı, aile × bant.
   2. MS ve 2.5'te motorun ilk kaydı ile maç öncesi son keskin fiyat (kapanış) arasındaki fark, bant bazında.
   3. Deneme: motor ile Nesine marjsız olasılığının log-doğrusal karışımı; ağırlık her gün yalnız önceki günlerin
      maçlarından uydurulur (ilk 150 maç yalnız uydurma).

    python scripts/pazar_karnesi.py --tahmin-kaydet arsiv.npz   # A için (~8 dk)
    python scripts/tahmin_teshis.py --arsiv arsiv.npz
    python scripts/tahmin_teshis.py                             # yalnız C

Sonuç: reports/research/tahmin_teshis.{json,md}.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import pazar_karnesi as pk  # noqa: E402
from quantfoot.evaluation.ileri_kayit import Ledger, outcome  # noqa: E402
from quantfoot.models.kapanis_motoru import devig_power_batch  # noqa: E402

BANTLAR = (0.0, 0.10, 0.25, 0.50, 0.75, 1.0000001)
OUT_JSON = ROOT / "reports" / "research" / "tahmin_teshis.json"
OUT_MD = ROOT / "reports" / "research" / "tahmin_teshis.md"
ANA_PAZARLAR = ("MS 1", "MS X", "MS 2", "2.5 Üst", "1.5 Üst", "3.5 Üst", "KG Var", "Ev 1.5 Üst", "Dep 1.5 Üst",
                "İY 1", "İY X", "İY 2")
ILK_UYDURMA = 150  # ileri kayıtta karışım ağırlığı en az bu kadar maçla uydurulur


def _bant(p: np.ndarray) -> np.ndarray:
    return np.digitize(p, BANTLAR[1:-1])


def _bant_adi(b: int) -> str:
    return f"%{100 * BANTLAR[b]:.0f}-{100 * min(BANTLAR[b + 1], 1):.0f}"


def _fark(d: np.ndarray, kume: np.ndarray) -> list[float]:
    lo, hi = pk._boot_mean(d, kume, reps=1000)
    return [round(float(d.mean()), 5), round(lo, 5), round(hi, 5)]


def _anlamli(f: list[float]) -> str:
    return "motor kötü" if f[1] > 0 else ("motor iyi" if f[2] < 0 else "fark yok")


def bant_kiyasi(p: np.ndarray, q: np.ndarray, y: np.ndarray, kume: np.ndarray) -> list[dict]:
    """Motor (p) ile referans (q) binary log-loss farkı, motor bandına göre."""
    d = pk._ll(p, y) - pk._ll(q, y)
    b = _bant(p)
    out = []
    for k in range(len(BANTLAR) - 1):
        s = b == k
        if s.sum() < 30:
            continue
        out.append({"bant": _bant_adi(k), "n": int(s.sum()), "motor": round(float(p[s].mean()), 4),
                    "referans": round(float(q[s].mean()), 4), "gercek": round(float(y[s].mean()), 4),
                    "fark": _fark(d[s], kume[s])})
    out.append({"bant": "hepsi", "n": int(len(p)), "motor": round(float(p.mean()), 4),
                "referans": round(float(q.mean()), 4), "gercek": round(float(y.mean()), 4), "fark": _fark(d, kume)})
    return out


# ------------------------------------------------------------------------------------------
# A: arşiv
# ------------------------------------------------------------------------------------------
def _platt_fit(p: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    """logit(q) = a·logit(p) + b, en çok olabilirlik (Newton)."""
    z = np.log(np.clip(p, 1e-6, 1 - 1e-6) / (1 - np.clip(p, 1e-6, 1 - 1e-6)))
    w = np.array([1.0, 0.0])
    X = np.column_stack([z, np.ones_like(z)])
    for _ in range(30):
        q = 1 / (1 + np.exp(-(X @ w)))
        g = X.T @ (q - y)
        H = (X * (q * (1 - q))[:, None]).T @ X + 1e-6 * np.eye(2)
        step = np.linalg.solve(H, g)
        w -= step
        if np.abs(step).max() < 1e-8:
            break
    return float(w[0]), float(w[1])


def _platt(p: np.ndarray, ab: tuple[float, float]) -> np.ndarray:
    z = np.log(np.clip(p, 1e-6, 1 - 1e-6) / (1 - np.clip(p, 1e-6, 1 - 1e-6)))
    return 1 / (1 + np.exp(-(ab[0] * z + ab[1])))


def recalibrated(P: np.ndarray, Y: np.ndarray, season: np.ndarray) -> tuple[np.ndarray, np.ndarray, dict]:
    """Her test sezonu yalnız önceki sezonlarla uydurulan Platt düzeltmesi; ilk sezon yalnız uydurmadır."""
    Q = P.copy()
    test = season > season.min()
    coef: dict = {}
    for z in np.unique(season[test]):
        tr, te = season < z, season == z
        for j in range(P.shape[1]):
            yt = Y[tr, j]
            if yt.min() == yt.max():
                continue
            ab = _platt_fit(P[tr, j], yt)
            Q[te, j] = _platt(P[te, j], ab)
            coef.setdefault(j, {})[int(z)] = [round(ab[0], 3), round(ab[1], 3)]
    return Q, test, coef


def _grup_ll(P: np.ndarray, Y: np.ndarray) -> np.ndarray:
    P = P / P.sum(axis=1, keepdims=True)
    return -np.log(np.clip(P[np.arange(len(P)), Y.argmax(axis=1)], 1e-9, None))


def run_archive(npz: Path) -> dict:
    with np.load(npz, allow_pickle=False) as z:
        P, Y = np.clip(z["P"].astype(float), 1e-9, 1 - 1e-9), z["Y"].astype(float)
        gun, mac, names = z["gun"].astype(str), z["mac"].astype(str), [str(n) for n in z["names"]]
        gruplar = json.loads(str(z["gruplar"]))
    col = {n: i for i, n in enumerate(names)}
    tarih = pd.to_datetime(pd.Series(gun))
    season = (tarih.dt.year - (tarih.dt.month < 7)).to_numpy()
    rep: dict = {"mac": int(len(P)), "donem": [str(min(gun)), str(max(gun))]}

    # 1. Pinnacle kapanışına göre (MS, 2.5)
    df = pk.load_archive()
    key = (df.MatchDate.dt.strftime("%Y-%m-%d") + "|" + df.HomeTeam.astype(str) + "|" + df.AwayTeam.astype(str))
    df = df.assign(_k=key.to_numpy()).drop_duplicates("_k").set_index("_k")
    kap = df.reindex(mac)
    c1x2 = devig_power_batch(kap[["PSCHome", "PSCDraw", "PSCAway"]].to_numpy(float))
    cou = devig_power_batch(kap[["PSCOver25", "PSCUnder25"]].to_numpy(float))
    ref = {"MS 1": c1x2[:, 0], "MS X": c1x2[:, 1], "MS 2": c1x2[:, 2], "2.5 Üst": cou[:, 0]}
    rep["kapanisa_gore"] = {}
    for n, q in ref.items():
        ok = np.isfinite(q)
        j = col[n]
        rep["kapanisa_gore"][n] = bant_kiyasi(P[ok, j], q[ok], Y[ok, j], gun[ok])

    # 2. Bant kalibrasyonu (tüm pazarlar)
    kal = []
    for n in names:
        j = col[n]
        b = _bant(P[:, j])
        for k in np.unique(b):
            s = b == k
            if s.sum() < 300:
                continue
            d = P[s, j] - Y[s, j]
            lo, hi = pk._boot_mean(d, gun[s], reps=400)
            m = float(d.mean())
            se = max((hi - lo) / 3.92, 1e-9)
            kal.append({"pazar": n, "bant": _bant_adi(int(k)), "n": int(s.sum()), "tahmin": round(float(P[s, j].mean()), 4),
                        "gercek": round(float(Y[s, j].mean()), 4), "sapma": [round(m, 4), round(lo, 4), round(hi, 4)],
                        "z": round(m / se, 2)})
    kal.sort(key=lambda r: -abs(r["z"]))
    rep["kalibrasyon_en_belirgin"] = kal[:25]
    rep["kalibrasyon_ana"] = [r for r in kal if r["pazar"] in ANA_PAZARLAR]

    # 3. Deneme: sızıntısız Platt
    Q, test, coef = recalibrated(P, Y, season)
    g = gun[test]
    deneme: dict = {"test_mac": int(test.sum()), "test_sezonlar": sorted(int(s) for s in np.unique(season[test])),
                    "pazarlar": {}, "gruplar": {}}
    for n in names:
        j = col[n]
        d = pk._ll(Q[test, j], Y[test, j]) - pk._ll(P[test, j], Y[test, j])
        deneme["pazarlar"][n] = {"once": round(float(pk._ll(P[test, j], Y[test, j]).mean()), 5),
                                 "sonra": round(float(pk._ll(Q[test, j], Y[test, j]).mean()), 5),
                                 "fark": _fark(d, g), "katsayi": coef.get(j, {})}
    for gname, members in gruplar.items():
        ix = [col[m] for m in members]
        a = _grup_ll(P[test][:, ix], Y[test][:, ix])
        b = _grup_ll(Q[test][:, ix], Y[test][:, ix])
        deneme["gruplar"][gname] = {"once": round(float(a.mean()), 5), "sonra": round(float(b.mean()), 5),
                                    "fark": _fark(b - a, g)}
    rep["platt_deneme"] = deneme
    return rep


# ------------------------------------------------------------------------------------------
# C: ileri kayıt
# ------------------------------------------------------------------------------------------
def _ts(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def nesine_frame() -> pd.DataFrame:
    """Tüm sonuçları listelenmiş pazar aileleri: motor p, Nesine marjsız q (orantılı), sonuç."""
    d, _ = pk.load_forward()
    if d.empty:
        return d
    d = d.copy()
    d["imp"] = 1 / d.oran
    key = ["id", "aile"]
    agg = d.groupby(key).agg(imp_top=("imp", "sum"), p_top=("p", "sum"), y_top=("y", "sum")).reset_index()
    d = d.merge(agg, on=key)
    d = d[(d.y_top == 1) & (d.imp_top > 0.98)].copy()
    d["q"] = d.imp / d.imp_top
    d["pn"] = d.p / d.p_top
    return d


def kapanis_frame() -> pd.DataFrame:
    """MS ve 2.5: motorun ilk kaydı ile maç öncesi son keskin fiyat (power devig)."""
    tah, fiy, son = Ledger(ROOT / "data" / "ileri_kayit").read_canonical("tahminler", "fiyatlar", "sonuclar")
    res = {r["id"]: r for r in son if r.get("ft")}
    last: dict[str, dict] = {}
    for r in fiy:
        if not r.get("kickoff_utc") or _ts(r["kayit_utc"]) >= _ts(r["kickoff_utc"]):
            continue
        if r["id"] not in last or _ts(r["kayit_utc"]) > _ts(last[r["id"]]["kayit_utc"]):
            last[r["id"]] = r
    rows = []
    for t in tah:
        mid = t.get("id")
        rr, f = res.get(mid), last.get(mid)
        k = t.get("kapanis") or {}
        if rr is None or f is None:
            continue
        for fld, sel in (("x12", ("MS 1", "MS X", "MS 2")), ("ou25", ("2.5 Üst", "2.5 Alt"))):
            o = f.get(fld)
            if not o or not all(x and x > 1 for x in o):
                continue
            q = devig_power_batch(np.array([o], float))[0]
            for i, s in enumerate(sel):
                p = k.get(s) if s != "2.5 Alt" else (1 - k["2.5 Üst"] if "2.5 Üst" in k else None)
                y = outcome(s, rr.get("ft"), rr.get("ht"))
                if p is None or y is None or not np.isfinite(q[i]):
                    continue
                rows.append({"id": mid, "pazar": s, "p": float(p), "q": float(q[i]), "y": int(y)})
    return pd.DataFrame(rows)


def _pool(p: np.ndarray, q: np.ndarray, w: float) -> np.ndarray:
    return np.exp(w * np.log(np.clip(p, 1e-9, None)) + (1 - w) * np.log(np.clip(q, 1e-9, None)))


def karisim_deneme(d: pd.DataFrame) -> dict:
    """Aile içinde log-doğrusal karışım; ağırlık maçın gününden önceki maçlarla (ızgara araması) uydurulur."""
    gun = d.groupby("id").kickoff.min()
    out: dict = {}
    grid = np.linspace(0, 1, 21)
    for fam, g in d.groupby("aile"):
        g = g.copy()
        g["gun"] = g.id.map(gun).str[:10]
        days = sorted(g.gun.unique())
        win = g[g.y == 1]
        # aile normalleştirmesi için her w'de satır toplamı gerekir
        def ll(sub: pd.DataFrame, w: float) -> np.ndarray:
            m = _pool(sub.pn.to_numpy(), sub.q.to_numpy(), w)
            tot = pd.Series(m, index=sub.index).groupby(sub.id).transform("sum").to_numpy()
            yy = sub.y.to_numpy() == 1
            return -np.log(np.clip(m[yy] / tot[yy], 1e-9, None))
        rows_m, rows_b, kume, ws = [], [], [], []
        for day in days:
            hist = g[g.gun < day]
            if hist.id.nunique() < ILK_UYDURMA:
                continue
            w = float(grid[np.argmin([ll(hist, x).mean() for x in grid])])
            cur = g[g.gun == day]
            rows_m.append(ll(cur, w))
            rows_b.append(ll(cur, 1.0))
            kume.append(cur[cur.y == 1].id.to_numpy())
            ws.append(w)
        if not rows_m:
            continue
        a, b, k = np.concatenate(rows_b), np.concatenate(rows_m), np.concatenate(kume)
        out[fam] = {"test_mac": int(len(a)), "once": round(float(a.mean()), 4), "sonra": round(float(b.mean()), 4),
                    "fark": _fark(b - a, k), "son_agirlik_motor": ws[-1], "ort_agirlik_motor": round(float(np.mean(ws)), 3),
                    "uydurma_mac": int(win.id.nunique() - len(a))}
    return out


def run_forward() -> dict:
    out: dict = {}
    d = nesine_frame()
    if not d.empty:
        tah = Ledger(ROOT / "data" / "ileri_kayit").read_canonical("tahminler")[0]
        ko = {t["id"]: t.get("kickoff_utc") or "" for t in tah}
        d["kickoff"] = d.id.map(ko).fillna("")
        d.loc[d.kickoff == "", "kickoff"] = "9999"
        out["nesine_mac"] = int(d.id.nunique())
        out["nesine"] = {fam: bant_kiyasi(g.pn.to_numpy(), g.q.to_numpy(), g.y.to_numpy().astype(float),
                                          g.id.to_numpy())
                         for fam, g in d.groupby("aile") if g.id.nunique() >= 50}
        out["karisim_deneme"] = karisim_deneme(d[d.kickoff != "9999"])
    k = kapanis_frame()
    if not k.empty:
        out["kapanis_mac"] = int(k.id.nunique())
        out["kapanisa_gore"] = {s: bant_kiyasi(g.p.to_numpy(), g.q.to_numpy(), g.y.to_numpy().astype(float),
                                               g.id.to_numpy()) for s, g in k.groupby("pazar")}
    return out


# ------------------------------------------------------------------------------------------
# Rapor
# ------------------------------------------------------------------------------------------
def _f(f: list[float]) -> str:
    return f"{f[0]:+.4f} [{f[1]:+.4f}, {f[2]:+.4f}]"


def _bant_tablo(title: str, d: dict, ref: str) -> list[str]:
    lines = [f"### {title}", "", f"| Pazar | Bant | n | motor | {ref} | gerçek | fark (motor − {ref}) %95 | |",
             "|---|---|---:|---:|---:|---:|---|---|"]
    for n, rows in d.items():
        for r in rows:
            lines.append(f"| {n} | {r['bant']} | {r['n']} | {r['motor']:.3f} | {r['referans']:.3f} | {r['gercek']:.3f} | "
                         f"{_f(r['fark'])} | {_anlamli(r['fark'])} |")
    return lines + [""]


def render(arch: dict | None, fwd: dict) -> str:
    L = ["# Tahmin kalitesi teşhisi", "",
         "Üreten: `scripts/tahmin_teshis.py`. Ölçüt log-loss (düşük iyi); fark negatifse motor daha iyi. Aralıklar %95, "
         "aynı gün (arşiv) ya da aynı maç (ileri kayıt) birlikte yeniden örneklenir. Aile tablolarında her seçenek ayrı "
         "satırdır (iki seçenekli ailede bir maç iki kez sayılır).", "",
         "Canlıya alma kuralı: denemenin fark aralığı sıfırın altında kalmalı ve hiçbir ana pazar anlamlı "
         "kötüleşmemeli. Bu kuralı geçmeyen deneme canlı motora eklenmez.", ""]
    if arch:
        L += [f"## A. Arşiv ({arch['mac']} maç, {arch['donem'][0]} – {arch['donem'][1]})", "",
              "Arşivde motorun MS ve 2.5 olasılığı Pinnacle'ın toplandığı andaki fiyatından gelir; kapanışa göre fark "
              "büyük ölçüde fiyatın sonradan hareketidir (motor hatası değil, zamanlama).", ""]
        L += _bant_tablo("Pinnacle kapanışına göre", arch["kapanisa_gore"], "kapanış")
        L += ["### Kalibrasyon: en belirgin sapmalar (tahmin − gerçek)", "",
              "| Pazar | Bant | n | tahmin | gerçek | sapma %95 | z |", "|---|---|---:|---:|---:|---|---:|"]
        for r in arch["kalibrasyon_en_belirgin"]:
            s = r["sapma"]
            L.append(f"| {r['pazar']} | {r['bant']} | {r['n']} | {r['tahmin']:.3f} | {r['gercek']:.3f} | "
                     f"{s[0]:+.4f} [{s[1]:+.4f}, {s[2]:+.4f}] | {r['z']:+.1f} |")
        pd_ = arch["platt_deneme"]
        L += ["", f"### Deneme: sızıntısız Platt yeniden kalibrasyonu (test {pd_['test_mac']} maç, sezonlar "
                  f"{pd_['test_sezonlar']})", "",
              "Her test sezonunun katsayısı yalnız önceki sezonlardan. Gruplarda seçimler ayrı düzeltilip normalleştirilir.",
              "", "| Grup / pazar | önce | sonra | fark %95 | |", "|---|---:|---:|---|---|"]
        for gname, r in pd_["gruplar"].items():
            L.append(f"| {gname} (grup) | {r['once']:.5f} | {r['sonra']:.5f} | {_f(r['fark'])} | {_anlamli(r['fark'])} |")
        for n in ANA_PAZARLAR:
            r = pd_["pazarlar"].get(n)
            if r:
                L.append(f"| {n} | {r['once']:.5f} | {r['sonra']:.5f} | {_f(r['fark'])} | {_anlamli(r['fark'])} |")
        iyi = [n for n, r in pd_["pazarlar"].items() if r["fark"][2] < 0]
        kotu = [n for n, r in pd_["pazarlar"].items() if r["fark"][1] > 0]
        L += ["", f"Aralığı sıfırın altında kalan pazar: {len(iyi)} / {len(pd_['pazarlar'])}"
                  + (f" ({', '.join(iyi[:20])}{' …' if len(iyi) > 20 else ''})" if iyi else "")
              + f"; anlamlı kötüleşen: {len(kotu)}" + (f" ({', '.join(kotu[:20])})" if kotu else "") + ".", ""]
    if fwd.get("nesine"):
        L += [f"## C. İleri kayıt: Nesine marjsız olasılığına göre ({fwd['nesine_mac']} maç)", ""]
        L += _bant_tablo("Aile × bant", fwd["nesine"], "Nesine")
    if fwd.get("kapanisa_gore"):
        L += [f"## C. İleri kayıt: maç öncesi son keskin fiyata göre ({fwd['kapanis_mac']} maç)", "",
              "Motorun MS ve 2.5'i kayıt anındaki keskin fiyattır; fark kayıttan kapanışa kadar gelen bilgidir.", ""]
        L += _bant_tablo("MS ve 2.5", fwd["kapanisa_gore"], "kapanış")
    if fwd.get("karisim_deneme"):
        L += ["## C. Deneme: motor × Nesine marjsız log-doğrusal karışımı", "",
              f"Ağırlık her gün yalnız önceki günlerle uydurulur (ilk {ILK_UYDURMA} maç yalnız uydurma).", "",
              "| Aile | test maç | önce (motor) | sonra | fark %95 | motor ağırlığı (ort.) | |",
              "|---|---:|---:|---:|---|---:|---|"]
        for fam, r in fwd["karisim_deneme"].items():
            L.append(f"| {fam} | {r['test_mac']} | {r['once']:.4f} | {r['sonra']:.4f} | {_f(r['fark'])} | "
                     f"{r['ort_agirlik_motor']:.2f} | {_anlamli(r['fark'])} |")
        L.append("")
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arsiv", type=Path, default=None, help="pazar_karnesi.py --tahmin-kaydet çıktısı (.npz)")
    args = ap.parse_args(argv)
    arch = run_archive(args.arsiv) if args.arsiv else None
    fwd = run_forward()
    OUT_JSON.write_text(json.dumps({"arsiv": arch, "ileri_kayit": fwd}, ensure_ascii=False, indent=1) + "\n",
                        encoding="utf-8")
    OUT_MD.write_text(render(arch, fwd), encoding="utf-8")
    print(f"yazıldı: {OUT_JSON.relative_to(ROOT)}, {OUT_MD.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
