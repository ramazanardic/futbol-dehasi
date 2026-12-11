#!/usr/bin/env python3
"""Alt liglerde ücretsiz geçmiş veri (football-data.co.uk sonuç arşivi) fiyata bir şey katıyor mu?

`data/matches.csv` alt ligleri (D2, E2, E3, EC, F2, I2, SC1-3, SP2) ve ek ligleri (ARG, AUT, BRA, ... USA) zaten
içerir. Soru: sonuçlardan kurulan özellikler (kendi Elo'muz + son 6 maç gol farkı) piyasa fiyatına eklenince 1X2
olasılığı daha iyi mi oluyor? 2019-22 eğitim, 2023+ test. Grup başına:

- yalnız fiyat (açılış fiyatı log-oranları) ile fiyat + geçmiş özellikleri lojistik modellerinin log-loss farkı
  (eksi = geçmiş veri iyileştiriyor) ve %95 aralığı;
- iki modelin piyasa en yüksek oranına karşı ≥ %4 değer seçimlerinin kapanışa göre kazancı (CLV, Pinnacle kapanışı).

Açılış fiyatı: alt liglerde Pinnacle erken (PS*), ek liglerde piyasa ortalaması (Odd*; PS* yok).
Sonuç: reports/research/alt_lig_gecmis.json ve .md. Karar: log-loss farkının üst sınırı sıfırın altında değilse
geçmiş veri modele eklenmez.
"""

from __future__ import annotations

from collections import defaultdict, deque
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.models.kapanis_motoru import devig_power_batch  # noqa: E402

GRUPLAR = {
    "alt": {"D2", "E2", "E3", "EC", "F2", "I2", "SC1", "SC2", "SC3", "SP2"},
    "ek": {"ARG", "AUT", "BRA", "CHN", "DEN", "FIN", "IRL", "JAP", "MEX", "NOR", "POL", "ROM", "RUS", "SUI",
           "SWE", "USA"},
}
ACILIS = {"alt": ["PSHome", "PSDraw", "PSAway"], "ek": ["OddHome", "OddDraw", "OddAway"]}
KAPANIS = ["PSCHome", "PSCDraw", "PSCAway"]
EN_YUKSEK = ["MaxHome", "MaxDraw", "MaxAway"]
ESIK = 0.04
K, EV_AVANTAJ, FORM_N = 20.0, 60.0, 6


def gecmis_ozellikleri(d: pd.DataFrame) -> pd.DataFrame:
    """Maç öncesi Elo farkı ve son 6 maç ortalama gol farkı (yalnız geçmiş sonuçlardan, sızıntısız)."""
    elo: dict[tuple[str, str], float] = defaultdict(lambda: 1500.0)
    form: dict[tuple[str, str], deque] = defaultdict(lambda: deque(maxlen=FORM_N))
    elo_fark, form_fark, sayi = [], [], []
    for div, h, a, gh, ga in zip(d.Division, d.HomeTeam, d.AwayTeam, d.FTHome, d.FTAway):
        kh, ka = (div, h), (div, a)
        eh, ea = elo[kh], elo[ka]
        fh, fa = form[kh], form[ka]
        elo_fark.append((eh + EV_AVANTAJ - ea) / 400)
        form_fark.append((np.mean(fh) if fh else 0.0) - (np.mean(fa) if fa else 0.0))
        sayi.append(min(len(fh), len(fa)))
        if np.isnan(gh) or np.isnan(ga):
            continue
        beklenen = 1 / (1 + 10 ** (-(eh + EV_AVANTAJ - ea) / 400))
        sonuc = 1.0 if gh > ga else 0.5 if gh == ga else 0.0
        carpan = np.log1p(abs(gh - ga)) + 1
        deg = K * carpan * (sonuc - beklenen)
        elo[kh], elo[ka] = eh + deg, ea - deg
        fh.append(gh - ga)
        fa.append(ga - gh)
    return pd.DataFrame({"elo_fark": elo_fark, "form_fark": form_fark, "gecmis_n": sayi}, index=d.index)


def _ci(x: np.ndarray) -> list[float]:
    return [round(float(x.mean()), 5), round(float(1.96 * x.std() / np.sqrt(max(len(x), 1))), 5)]


def _deger(p: np.ndarray, mx: np.ndarray, pc: np.ndarray, y: np.ndarray) -> dict:
    ev = mx * p - 1
    idx = np.argwhere((ev >= ESIK) & (ev < 0.5) & (mx >= 1.3))
    if not len(idx):
        return {"n": 0}
    oo = mx[idx[:, 0], idx[:, 1]]
    clv = oo * pc[idx[:, 0], idx[:, 1]] - 1
    kar = np.where(y[idx[:, 0]] == idx[:, 1], oo - 1, -1.0)
    return {"n": int(len(idx)), "clv": _ci(clv), "getiri": _ci(kar)}


def olc(d: pd.DataFrame, grup: str) -> dict:
    ac = ACILIS[grup]
    m = d.Division.isin(GRUPLAR[grup]) & (d.MatchDate >= "2019-07-01") & (d.gecmis_n >= 3)
    m &= d[ac + KAPANIS + EN_YUKSEK + ["FTHome", "FTAway"]].notna().all(axis=1)
    g = d[m]
    y = np.select([g.FTHome > g.FTAway, g.FTHome == g.FTAway], [0, 1], 2)
    po = devig_power_batch(g[ac].to_numpy(float))
    pc = devig_power_batch(g[KAPANIS].to_numpy(float))
    mx = g[EN_YUKSEK].to_numpy(float)
    fiyat = np.column_stack([np.log(po[:, 0] / po[:, 1]), np.log(po[:, 2] / po[:, 1])])
    tam = np.column_stack([fiyat, g.elo_fark, g.form_fark])
    tr = (g.MatchDate < "2023-01-01").to_numpy()
    te = ~tr
    r = np.arange(int(te.sum()))
    yt = y[te]
    p_f = LogisticRegression(max_iter=2000).fit(fiyat[tr], y[tr]).predict_proba(fiyat[te])
    p_t = LogisticRegression(max_iter=2000).fit(tam[tr], y[tr]).predict_proba(tam[te])
    p_g = LogisticRegression(max_iter=2000).fit(tam[tr][:, 2:], y[tr]).predict_proba(tam[te][:, 2:])
    ll = {k: -np.log(p[r, yt]) for k, p in (("fiyat", p_f), ("fiyat_gecmis", p_t), ("yalniz_gecmis", p_g))}
    return {
        "ligler": sorted(set(g.Division)),
        "n_egitim": int(tr.sum()), "n_test": int(te.sum()),
        "logloss": {k: round(float(v.mean()), 5) for k, v in ll.items()},
        "logloss_kapanis": round(float(-np.log(pc[te][r, yt]).mean()), 5),
        "gecmis_katkisi": _ci(ll["fiyat_gecmis"] - ll["fiyat"]),
        "deger_fiyat": _deger(p_f, mx[te], pc[te], yt),
        "deger_fiyat_gecmis": _deger(p_t, mx[te], pc[te], yt),
    }


def render(out: dict) -> str:
    satir = ["# Alt liglerde ücretsiz geçmiş veri katkısı", "",
             "`scripts/alt_lig_gecmis_katki.py`. 2019-22 eğitim, 2023+ test. Geçmiş özellikleri: sonuçlardan kendi "
             "Elo farkımız ve son 6 maç gol farkı. Log-loss farkı eksiyse geçmiş veri fiyata bir şey katıyor.", "",
             "| Grup | Test maçı | Log-loss fiyat | fiyat + geçmiş | yalnız geçmiş | Fark (±%95) | Değer CLV fiyat | "
             "Değer CLV fiyat+geçmiş |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for k, v in out["gruplar"].items():
        f, t = v["deger_fiyat"], v["deger_fiyat_gecmis"]

        def c(x: dict) -> str:
            return f"{x['clv'][0]:+.2%} ±{x['clv'][1]:.2%} (n={x['n']})" if x.get("n") else "-"
        satir.append(f"| {k} | {v['n_test']} | {v['logloss']['fiyat']:.4f} | {v['logloss']['fiyat_gecmis']:.4f} | "
                     f"{v['logloss']['yalniz_gecmis']:.4f} | {v['gecmis_katkisi'][0]:+.5f} ±{v['gecmis_katkisi'][1]:.5f}"
                     f" | {c(f)} | {c(t)} |")
    satir += ["", f"**Karar:** {out['karar']}", ""]
    return "\n".join(satir)


def main() -> int:
    d = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"])
    d = d.sort_values(["MatchDate", "Division"], kind="stable").reset_index(drop=True)
    d = d.join(gecmis_ozellikleri(d))
    out = {"gruplar": {g: olc(d, g) for g in GRUPLAR}}
    iyi = [g for g, v in out["gruplar"].items() if v["gecmis_katkisi"][0] + v["gecmis_katkisi"][1] < 0]
    out["karar"] = (f"Geçmiş veri {', '.join(iyi)} grubunda fiyatı anlamlı iyileştiriyor." if iyi else
                    "Geçmiş veri hiçbir grupta fiyatı anlamlı iyileştirmiyor; modele eklenmedi.")
    for g, v in out["gruplar"].items():
        print(g, v)
    print(out["karar"])
    rr = ROOT / "reports" / "research"
    (rr / "alt_lig_gecmis.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (rr / "alt_lig_gecmis.md").write_text(render(out), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
