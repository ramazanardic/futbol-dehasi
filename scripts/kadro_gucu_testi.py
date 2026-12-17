"""Araştırma: açıklanan ilk 11'in oyuncu düzeyi gücü Betfair kapanış fiyatına bir şey ekliyor mu?

Bahisçi raporunun 4. adımı ("oyuncu düzeyinde kadro modeli"). Yalnız depodaki veriyle:
``data/arsiv/oyuncu_mac_2527.csv.gz`` (ESPN maç kadroları ve oyuncu istatistikleri, Temmuz–Aralık 2026) ve
``data/arsiv/keskin_borsa_2527.csv.gz`` (Betfair borsa açılış ve kapanış 1X2).

Kadro gücü: her oyuncunun o maçtan ÖNCEKİ ilk 11 maçlarındaki maç başı (gol + asist + 0,3 × isabetli şut)
katkısı, oyuncu başına en az 3 ilk 11 maçı ile. Maçın ilk 11'inin toplamı, takımın son ilk 11 toplamlarının
üstel ortalamasından çıkarılır: ``sapma`` > 0 her zamankinden güçlü, < 0 eksik kadro. Ev − deplasman farkı
iki biçimde ölçülür:

1. Kapanış (ve açılış) 1X2'nin üstüne ikinci aşama logit: ``logit_k = a·log p_k + b_k + c_k·Δsapma``;
   zamana göre ilk %60 eğitim, son %40 test, log-loss farkı ve güne göre kümelenmiş bootstrap aralığı.
2. Gol farkı kalıntısı ile Δsapma arasındaki ilişki (kapanışın beklediği gol farkına göre).

Kadın ligleri arşivde yok (ESPN süzgeci). Tahminleri değiştirmez.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.arsiv import team_key  # noqa: E402

OUT_JSON = ROOT / "reports" / "research" / "kadro_gucu.json"
OUT_MD = ROOT / "reports" / "research" / "kadro_gucu.md"
MIN_START = 3
HALF_LIFE = 6.0


def kadro_sapmasi(oy: pd.DataFrame) -> pd.DataFrame:
    """Takım-maç başına ilk 11 gücü ve takımın olağan ilk 11 gücüne göre sapması (yalnız geçmiş maçlarla)."""
    oy = oy.copy()
    oy["katki"] = oy.gol.fillna(0) + oy.asist.fillna(0) + 0.3 * oy.isabetli_sut.fillna(0)
    oy = oy.sort_values(["tarih", "yarisma", "takim"])
    pstat: dict[str, list[float]] = {}  # oyuncu (takım+ad) → [toplam katkı, ilk 11 sayısı]
    team_ewm: dict[str, list[float]] = {}  # takım → [üstel toplam, ağırlık]
    lam = 0.5 ** (1 / HALF_LIFE)
    rows = []
    for (tarih, yar, takim), g in oy.groupby(["tarih", "yarisma", "takim"], sort=False):
        xi = g[g.ilk11 == 1]
        if len(xi) < 10:
            continue
        keys = [f"{takim}|{o}" for o in xi.oyuncu]
        vals = [pstat[k][0] / pstat[k][1] if k in pstat and pstat[k][1] >= MIN_START else np.nan for k in keys]
        bilinen = int(np.isfinite(vals).sum())
        guc = float(np.nansum(vals)) if bilinen >= 8 else np.nan
        te = team_ewm.get(takim)
        olagan = te[0] / te[1] if te and te[1] > 1.5 else np.nan
        rows.append(
            {
                "tarih": tarih,
                "yarisma": yar,
                "takim": takim,
                "rakip": g.rakip.iloc[0],
                "ev_dep": g.ev_dep.iloc[0],
                "guc": guc,
                "sapma": guc - olagan if np.isfinite(guc) and np.isfinite(olagan) else np.nan,
            }
        )
        # maçtan sonra güncelle
        for k, v in zip(keys, xi.katki):
            s = pstat.setdefault(k, [0.0, 0])
            s[0] += float(v)
            s[1] += 1
        if np.isfinite(guc):
            t = team_ewm.setdefault(takim, [0.0, 0.0])
            t[0], t[1] = lam * t[0] + guc, lam * t[1] + 1
    return pd.DataFrame(rows)


def eslestir(sap: pd.DataFrame, kb: pd.DataFrame) -> pd.DataFrame:
    ev = sap[sap.ev_dep == "E"].rename(columns={"takim": "ev", "rakip": "dep", "sapma": "sap_e", "guc": "guc_e"})
    dep = sap[sap.ev_dep == "D"].rename(columns={"takim": "dep", "rakip": "ev", "sapma": "sap_d", "guc": "guc_d"})
    m = ev.merge(dep[["tarih", "ev", "dep", "sap_d", "guc_d"]], on=["tarih", "ev", "dep"])
    for df in (m, kb):
        df["k_e"], df["k_d"] = df.ev.map(team_key), df.dep.map(team_key)
    kb = kb.drop_duplicates(["tarih", "k_e", "k_d"])
    out = m.merge(kb.drop(columns=["ev", "dep"]), on=["tarih", "k_e", "k_d"])
    return out[np.isfinite(out.sap_e) & np.isfinite(out.sap_d)].sort_values("tarih").reset_index(drop=True)


def devig(o: np.ndarray) -> np.ndarray:
    q = 1.0 / o
    return q / q.sum(axis=1, keepdims=True)


def fit_stage2(lp: np.ndarray, y: np.ndarray, x: np.ndarray | None) -> np.ndarray:
    k = lp.shape[1]
    nx = 0 if x is None else 1

    def f(w):
        z = w[0] * lp
        z[:, 1:] += w[1:k]
        if nx:
            z[:, 1:] += np.outer(x, w[k:])
        z -= z.max(axis=1, keepdims=True)
        ll = z[np.arange(len(y)), y] - np.log(np.exp(z).sum(axis=1))
        return -ll.mean()

    w0 = np.r_[1.0, np.zeros(k - 1 + nx * (k - 1))]
    return minimize(f, w0, method="L-BFGS-B").x


def predict(w: np.ndarray, lp: np.ndarray, x: np.ndarray | None) -> np.ndarray:
    k = lp.shape[1]
    z = w[0] * lp
    z[:, 1:] += w[1:k]
    if x is not None:
        z[:, 1:] += np.outer(x, w[k:])
    z -= z.max(axis=1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(axis=1, keepdims=True)


def boot(diff: np.ndarray, days: np.ndarray, n: int = 2000, seed: int = 7) -> list[float]:
    rng = np.random.default_rng(seed)
    u, inv = np.unique(days, return_inverse=True)
    s = np.bincount(inv, diff)
    c = np.bincount(inv)
    draws = [s[i].sum() / c[i].sum() for i in (rng.integers(0, len(u), len(u)) for _ in range(n))]
    return [round(float(np.quantile(draws, 0.025)), 5), round(float(np.quantile(draws, 0.975)), 5)]


def test_fiyat(m: pd.DataFrame, cols: tuple[str, str, str], ad: str) -> dict:
    d = m.dropna(subset=list(cols)).reset_index(drop=True)
    p = devig(d[list(cols)].to_numpy(float))
    y = np.where(d.hg > d.ag, 0, np.where(d.hg == d.ag, 1, 2))
    x = (d.sap_e - d.sap_d).to_numpy(float)
    x = (x - x.mean()) / x.std()
    cut = int(len(d) * 0.6)
    tr, te = slice(0, cut), slice(cut, None)
    lp = np.log(p)
    w0 = fit_stage2(lp[tr], y[tr], None)
    w1 = fit_stage2(lp[tr], y[tr], x[tr])
    ll = lambda q: -np.log(q[np.arange(len(q)), y[te]])  # noqa: E731
    l_p, l_0, l_1 = ll(p[te]), ll(predict(w0, lp[te], None)), ll(predict(w1, lp[te], x[te]))
    days = d.tarih.to_numpy()[te]
    # tüm örnekte katsayı (bilgi amaçlı): beraberlik ve deplasman logitine Δsapma etkisi
    wall = fit_stage2(lp, y, x)
    return {
        "fiyat": ad,
        "mac": int(len(d)),
        "test_mac": int(len(d) - cut),
        "piyasa": round(float(l_p.mean()), 5),
        "sicaklik": round(float(l_0.mean()), 5),
        "kadro": round(float(l_1.mean()), 5),
        "fark_kadro_sicaklik": round(float((l_1 - l_0).mean()), 5),
        "fark_kadro_sicaklik_ci": boot(l_1 - l_0, days),
        "katsayi_tum_ornek": {"X": round(float(wall[3]), 4), "2": round(float(wall[4]), 4)},
    }


def gol_iliskisi(m: pd.DataFrame) -> dict:
    d = m.dropna(subset=["bfech", "bfecd", "bfeca"])
    p = devig(d[["bfech", "bfecd", "bfeca"]].to_numpy(float))
    gd = (d.hg - d.ag).to_numpy(float)
    X = np.c_[np.ones(len(d)), p[:, 0] - p[:, 2], (d.sap_e - d.sap_d).to_numpy(float)]
    beta, *_ = np.linalg.lstsq(X, gd, rcond=None)
    r = gd - X @ beta
    XtX = np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(XtX @ (X.T * r**2) @ X @ XtX))
    return {
        "mac": int(len(d)),
        "katsayi": round(float(beta[2]), 4),
        "se": round(float(se[2]), 4),
        "t": round(float(beta[2] / se[2]), 2),
        "sapma_sd": round(float(X[:, 2].std()), 4),
    }


def render(rep: dict) -> str:
    L = [
        "# Kadro gücü: oyuncu düzeyinde ilk 11 kapanış fiyatına bir şey ekliyor mu",
        "",
        "Üretim: `python scripts/kadro_gucu_testi.py`. Yalnız araştırma, tahminleri değiştirmez.",
        "",
        "## Veri",
        "",
        f"- ESPN oyuncu-maç kayıtları {rep['oyuncu_tarih'][0]} – {rep['oyuncu_tarih'][1]}; kadro gücü bilinen "
        f"takım-maç: {rep['takim_mac']:,}.",
        f"- Betfair borsa kapanışıyla eşleşen ve iki takımın da kadro sapması bilinen maç: {rep['eslesen']:,}.",
        "- Oyuncu katkısı: maç başı gol + asist + 0,3 × isabetli şut, en az 3 ilk 11; sapma = ilk 11 toplamı − "
        "takımın son ilk 11'lerinin üstel ortalaması.",
        "",
        "## Sonuç",
        "",
    ]
    for r in rep["fiyat_testleri"]:
        ci = r["fark_kadro_sicaklik_ci"]
        L.append(
            f"- {r['fiyat']}: {r['mac']:,} maç, son {r['test_mac']:,} maç test. Log-loss piyasa {r['piyasa']:.5f}, "
            f"yeniden kalibre {r['sicaklik']:.5f}, kadro eklenmiş {r['kadro']:.5f}. Kadro − kalibre farkı "
            f"{r['fark_kadro_sicaklik']:+.5f} [{ci[0]:+.5f}, {ci[1]:+.5f}] (eksi daha iyi)."
        )
    g = rep["gol"]
    L += [
        f"- Gol farkı kalıntısı: Δsapma katsayısı {g['katsayi']:+.4f} gol (SE {g['se']:.4f}, t = {g['t']:+.2f}), "
        f"{g['mac']:,} maç.",
        "",
        "## Karar",
        "",
        rep["karar"],
        "",
    ]
    return "\n".join(L)


def run() -> dict:
    oy = pd.read_csv(ROOT / "data" / "arsiv" / "oyuncu_mac_2527.csv.gz", low_memory=False)
    kb = pd.read_csv(ROOT / "data" / "arsiv" / "keskin_borsa_2527.csv.gz", low_memory=False)
    sap = kadro_sapmasi(oy)
    m = eslestir(sap, kb)
    tests = [test_fiyat(m, ("bfech", "bfecd", "bfeca"), "Betfair kapanış")]
    if m[["bfeh", "bfed", "bfea"]].notna().all(axis=1).sum() >= 300:
        tests.append(test_fiyat(m, ("bfeh", "bfed", "bfea"), "Betfair açılış"))
    rep = {
        "oyuncu_tarih": [str(oy.tarih.min()), str(oy.tarih.max())],
        "takim_mac": int(sap.sapma.notna().sum()),
        "eslesen": int(len(m)),
        "fiyat_testleri": tests,
        "gol": gol_iliskisi(m),
    }
    better = [t for t in tests if t["fark_kadro_sicaklik_ci"][1] < 0]
    rep["karar"] = (
        "Kadro gücü en az bir fiyatı anlamlı biçimde iyileştiriyor; üretime bağlamadan önce daha uzun veriyle doğrulanmalı."
        if better
        else "Kadro gücü fiyata ölçülebilir bir şey eklemiyor; üretime bağlanmadı. Oyuncu verisi yalnız 5 aylık, "
        "daha uzun geçmiş olmadan güçlü bir sonuç çıkmaz."
    )
    return rep


def main(argv: list[str] | None = None) -> int:
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args(argv)
    rep = run()
    OUT_JSON.write_text(json.dumps(rep, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    OUT_MD.write_text(render(rep), encoding="utf-8")
    print(json.dumps(rep, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
