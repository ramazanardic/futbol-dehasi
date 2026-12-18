#!/usr/bin/env python3
"""Pazar karnesi: motorun her pazardaki isabeti, kalibrasyonu, ayırt ediciliği ve (oran varsa) getirisi.

Üç bölüm (sonuç: reports/research/pazar_karnesi.json ve .md):

A. Arşiv, sızıntısız ileri-yürüyen (2020/21 ve sonrası, Pinnacle 1X2 + 2.5 fiyatı olan maçlar). Her test sezonu
   yalnız önceki sezonlarla kurulan Yarı Motoru parametreleriyle tahmin edilir (`yari_motoru_backtest` ile aynı
   kurulum). Canlı motordaki KG düzeltmesi de her sezon yalnız önceki sezonlardan uydurulur. Kapanış Motoru'nun
   skor tablosu × İY|MS tablosu ile tüm tam maç ve yarı pazarları. Her pazarda:
   log-loss, Brier, saf tahmine (o ligin son 3 sezon frekansı) göre beceri, AUC (ayırt edicilik), ECE, en olası
   seçimin isabeti; geri dönüş hücrelerinde tahmin dilimlerine göre gerçek oran.
   Fiyat: football-data'nın PS* sütunu (toplandığı anda Pinnacle; kapanış değil). football-data Ekim 2025'ten
   sonra Pinnacle toplamıyor; Pinnacle'ı eksik maçlarda arşivin genel oranı (Bet365, 2026 yazından sonra eklenen
   satırlarda piyasa ortalaması) kullanılır ve kaynağa göre ayrıca raporlanır.
B. Arşivde getiri (yalnız Pinnacle fiyatlı maçlar): aynı maçlarda Bet365 ve piyasanın en yüksek oranı ile MS ve 2.5 Alt/Üst (arşivde başka pazar
   oranı yok). Motor olasılığı × oran − 1 eşiği geçen en iyi seçim; kapanış değeri (Pinnacle kapanışına göre).
C. İleri kayıt, Nesine oranları: maç başlamadan önce kaydedilen son Nesine oranı ve aynı kayıttaki motor
   olasılığı (`data/ileri_kayit/*/nesine.jsonl`) ile doğrulanmış sonuçlar (`sonuclar.jsonl`). Her Nesine pazarı
   için log-loss (motor / Nesine marjsız), değer seçimlerinin getirisi.

    python scripts/pazar_karnesi.py              # A + B + C
    python scripts/pazar_karnesi.py --hizli      # yalnız C (arşivsiz, saniyeler)
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import yari_motoru_backtest as yb  # noqa: E402
from quantfoot.data.archive_quality import valid_half_score_rows  # noqa: E402
from quantfoot.models import yari_motoru as ym  # noqa: E402
from quantfoot.evaluation.ileri_kayit import Ledger, outcome  # noqa: E402
from quantfoot.evaluation.metrics import bootstrap_means  # noqa: E402
from quantfoot.markets.nesine_deger import MS_KG_SIRASI, _eski_okuma, _ms_kg_hatasi  # noqa: E402
from quantfoot.markets import xg_formu as xf  # noqa: E402
from quantfoot.features import sezon_sonu as ss  # noqa: E402
from quantfoot.models.kapanis_motoru import (  # noqa: E402
    calibrate_btts, devig_power_batch, market_probabilities, raise_btts, score_grid_from_market,
)

N = ym.N
_FH, _FA, _H1, _A1 = np.indices((N, N, N, N))
_H2, _A2 = _FH - _H1, _FA - _A1
_T, _T1, _T2 = _FH + _FA, _H1 + _A1, _H2 + _A2
OUT_JSON = ROOT / "reports" / "research" / "pazar_karnesi.json"
OUT_MD = ROOT / "reports" / "research" / "pazar_karnesi.md"
SEZON_SONU_YOLU = ROOT / "data" / "calibration" / "sezon_sonu.json"
SEASON_WATCH = ("İY/MS 1/0", "İY/MS 2/0", "İY/MS 2/1", "İY/MS 1/2", "İki yarıda KG Var", "5.5 Üst", "KG Var",
                "İY 0.5 Üst", "İY KG Var", "MS X", "En çok gol 2Y")
REVERSALS = ("2/1", "1/2", "1/0", "0/1", "2/0", "0/2")


def _res(h, a):
    return (np.sign(h - a) == 1), (h == a), (np.sign(h - a) == -1)


# ------------------------------------------------------------------------------------------
# Pazar tanımları: (FH, FA, H1, A1) ortak tablosunda maskeler
# ------------------------------------------------------------------------------------------
def build_markets() -> tuple[list[str], np.ndarray, dict[str, list[str]]]:
    names: list[str] = []
    masks: list[np.ndarray] = []
    groups: dict[str, list[str]] = {}

    def add(name: str, m: np.ndarray, group: str | None = None) -> None:
        names.append(name)
        masks.append(m)
        if group:
            groups.setdefault(group, []).append(name)

    for grp, (h, a) in (("MS", (_FH, _FA)), ("İY", (_H1, _A1)), ("2Y", (_H2, _A2))):
        for lab, m in zip("1X2", _res(h, a)):
            add(f"{grp} {lab}", m, grp)
    iy, ms = _res(_H1, _A1), _res(_FH, _FA)
    code = {"1": 0, "0": 1, "2": 2}
    for lab in ym.HTFT_LABELS:
        a, b = lab.split("/")
        add(f"İY/MS {lab}", iy[code[a]] & ms[code[b]], "İY/MS")
    for grp, (h, a) in (("İY skoru", (_H1, _A1)), ("2Y skoru", (_H2, _A2))):
        for x in range(3):
            for y in range(3):
                add(f"{grp} {x}-{y}", (h == x) & (a == y), grp)
        add(f"{grp} diğer", ~((h <= 2) & (a <= 2)), grp)
    for x in range(5):
        for y in range(5):
            add(f"MS skoru {x}-{y}", (_FH == x) & (_FA == y), "MS skoru")
    add("MS skoru diğer", ~((_FH <= 4) & (_FA <= 4)), "MS skoru")
    for lab, m in (("0-1", _T <= 1), ("2-3", (_T >= 2) & (_T <= 3)), ("4-5", (_T >= 4) & (_T <= 5)), ("6+", _T >= 6)):
        add(f"Gol aralığı {lab}", m, "Gol aralığı")
    for lab, m in (("1Y", _T1 > _T2), ("Eşit", _T1 == _T2), ("2Y", _T1 < _T2)):
        add(f"En çok gol {lab}", m, "En çok gol yarı")
    for lab, m in zip("1X2", ms):
        add(f"MS {lab} + KG Var", m & (_FH > 0) & (_FA > 0), "MS + KG")
        add(f"MS {lab} + KG Yok", m & ~((_FH > 0) & (_FA > 0)), "MS + KG")
    # Kombine maç sonu pazarları (Nesine adlarıyla): MS + alt/üst ve alt/üst + KG birer bölüntü; ÇŞ + ... ikili.
    btts = (_FH > 0) & (_FA > 0)
    for line in (1.5, 2.5, 3.5, 4.5):
        for lab, m in zip("1X2", ms):
            add(f"MS {lab} + {line} Üst", m & (_T > line), f"MS + {line}")
            add(f"MS {lab} + {line} Alt", m & (_T < line), f"MS + {line}")
    for line in (1.5, 2.5, 3.5):
        for side, t in (("Üst", _T > line), ("Alt", _T < line)):
            add(f"{line} {side} + KG Var", t & btts, f"{line} + KG")
            add(f"{line} {side} + KG Yok", t & ~btts, f"{line} + KG")
    for lab, (a, b) in (("1X", (0, 1)), ("12", (0, 2)), ("X2", (1, 2))):
        cs = ms[a] | ms[b]
        for line in (1.5, 2.5, 3.5):
            add(f"ÇŞ {lab} + {line} Üst", cs & (_T > line))
            add(f"ÇŞ {lab} + {line} Alt", cs & (_T < line))
        add(f"ÇŞ {lab} + KG Var", cs & btts)
        add(f"ÇŞ {lab} + KG Yok", cs & ~btts)
    for line in (1.5, 2.5, 3.5, 4.5, 5.5, 6.5):
        add(f"{line} Üst", _T > line)
    add("KG Var", (_FH > 0) & (_FA > 0))
    for line in (0.5, 1.5, 2.5):
        add(f"İY {line} Üst", _T1 > line)
        add(f"2Y {line} Üst", _T2 > line)
    add("İY KG Var", (_H1 > 0) & (_A1 > 0))
    add("2Y KG Var", (_H2 > 0) & (_A2 > 0))
    add("İki yarıda KG Var", (_H1 > 0) & (_A1 > 0) & (_H2 > 0) & (_A2 > 0))
    add("İki yarıda 1.5 Üst", (_T1 > 1.5) & (_T2 > 1.5))
    add("Her iki yarıda gol", (_T1 > 0) & (_T2 > 0))
    for side, g in (("Ev", _FH), ("Dep", _FA)):
        for line in (0.5, 1.5, 2.5):
            add(f"{side} {line} Üst", g > line)
    ev = np.stack(masks) & ym._VALID
    return names, ev, groups


# ------------------------------------------------------------------------------------------
# Ölçüler
# ------------------------------------------------------------------------------------------
def _auc(p: np.ndarray, y: np.ndarray) -> float | None:
    pos = int(y.sum())
    neg = len(y) - pos
    if pos == 0 or neg == 0:
        return None
    r = pd.Series(p).rank().to_numpy()
    return float((r[y == 1].sum() - pos * (pos + 1) / 2) / (pos * neg))


def _ece(p: np.ndarray, y: np.ndarray, bins: int = 10) -> float:
    q = np.nan_to_num(pd.qcut(p, bins, labels=False, duplicates="drop"), nan=0.0)  # sabit p → tek dilim
    tot = 0.0
    for b in np.unique(q):
        s = q == b
        tot += s.sum() * abs(p[s].mean() - y[s].mean())
    return float(tot / len(p))


def _boot_mean(d: np.ndarray, kume: np.ndarray | None = None, reps: int = 2000, seed: int = 11) -> tuple[float, float]:
    """%95 bootstrap aralığı. ``kume`` (gün ya da maç kimliği) verilirse bağımlı satırlar birlikte çekilir."""
    means = bootstrap_means(np.asarray(d, dtype=float), groups=kume, n_boot=reps, seed=seed)
    return float(np.quantile(means, 0.025)), float(np.quantile(means, 0.975))


def _ll(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))


def binary_metrics(p: np.ndarray, y: np.ndarray, q: np.ndarray, kume: np.ndarray | None = None) -> dict:
    lm, ln = _ll(p, y), _ll(q, y)
    bm, bn = ((p - y) ** 2).mean(), ((q - y) ** 2).mean()
    lo, hi = _boot_mean(lm - ln, kume)
    top = p >= np.quantile(p, 0.9)
    pick = p >= 0.5
    blo, bhi = _boot_mean(p - y, kume)
    return {"n": int(len(y)), "gercek": round(float(y.mean()), 4), "tahmin": round(float(p.mean()), 4),
            "sapma": [round(float((p - y).mean()), 4), round(blo, 4), round(bhi, 4)],
            "log_loss": round(float(lm.mean()), 5), "log_loss_saf": round(float(ln.mean()), 5),
            "fark_saf": [round(float((lm - ln).mean()), 5), round(lo, 5), round(hi, 5)],
            "brier": round(float(bm), 5), "brier_beceri": round(float(1 - bm / bn), 4) if bn > 0 else None,
            "auc": None if (a := _auc(p, y)) is None else round(a, 4), "ece": round(_ece(p, y), 4),
            "isabet": round(float((pick == (y == 1)).mean()), 4),
            "isabet_saf": round(float(((q >= 0.5) == (y == 1)).mean()), 4),
            "ust_dilim_10": {"tahmin": round(float(p[top].mean()), 4), "gercek": round(float(y[top].mean()), 4),
                             "kaldirac": round(float(y[top].mean() / y.mean()), 3) if y.mean() > 0 else None}}


def group_metrics(P: np.ndarray, Y: np.ndarray, Q: np.ndarray, kume: np.ndarray | None = None) -> dict:
    P = P / P.sum(axis=1, keepdims=True)
    Q = Q / Q.sum(axis=1, keepdims=True)
    yi = Y.argmax(axis=1)
    rows = np.arange(len(yi))
    lm = -np.log(np.clip(P[rows, yi], 1e-9, None))
    ln = -np.log(np.clip(Q[rows, yi], 1e-9, None))
    lo, hi = _boot_mean(lm - ln, kume)
    bm, bn = ((P - Y) ** 2).sum(axis=1).mean(), ((Q - Y) ** 2).sum(axis=1).mean()
    return {"n": int(len(yi)), "log_loss": round(float(lm.mean()), 5), "log_loss_saf": round(float(ln.mean()), 5),
            "fark_saf": [round(float((lm - ln).mean()), 5), round(lo, 5), round(hi, 5)],
            "brier": round(float(bm), 5), "brier_beceri": round(float(1 - bm / bn), 4),
            "en_olasi_isabet": round(float((P.argmax(axis=1) == yi).mean()), 4),
            "en_olasi_isabet_saf": round(float((Q.argmax(axis=1) == yi).mean()), 4),
            "ilk3_isabet": (round(float((np.argsort(-P, axis=1)[:, :3] == yi[:, None]).any(axis=1).mean()), 4)
                            if P.shape[1] > 3 else None)}


def band_table(p: np.ndarray, y: np.ndarray, bins: int = 5) -> list[dict]:
    q = pd.qcut(p, bins, labels=False, duplicates="drop")
    out = []
    for b in np.unique(q):
        s = q == b
        g = float(y[s].mean())
        out.append({"aralik": [round(float(p[s].min()), 4), round(float(p[s].max()), 4)], "n": int(s.sum()),
                    "tahmin": round(float(p[s].mean()), 4), "gercek": round(g, 4),
                    "adil_oran_gercek": round(1 / g, 1) if g > 0 else None})
    return out


# ------------------------------------------------------------------------------------------
# A + B: arşiv
# ------------------------------------------------------------------------------------------
EXTRA = ["OddHome", "OddDraw", "OddAway", "MaxHome", "MaxDraw", "MaxAway", "Over25", "Under25", "MaxOver25",
         "MaxUnder25", "PSCHome", "PSCDraw", "PSCAway", "PSCOver25", "PSCUnder25"]


def load_archive() -> pd.DataFrame:
    cols = ["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "HTHome", "HTAway",
            "PSHome", "PSDraw", "PSAway", "PSOver25", "PSUnder25"] + EXTRA
    df = pd.read_csv(ROOT / "data" / "matches.csv", usecols=cols, low_memory=False)
    df["MatchDate"] = pd.to_datetime(df["MatchDate"], errors="coerce")
    ft, ht = ["FTHome", "FTAway"], ["HTHome", "HTAway"]
    df[ft + ht + EXTRA] = df[ft + ht + EXTRA].apply(pd.to_numeric, errors="coerce")
    df = df.loc[df.MatchDate.notna() & valid_half_score_rows(df[ft], df[ht])].copy()
    for c in ft + ht:
        df[c] = df[c].astype(int)
    df["season"] = df.MatchDate.dt.year - (df.MatchDate.dt.month < 7)
    df = fill_missing_prices(df)
    return df.sort_values("MatchDate").reset_index(drop=True)


PS_COLS = ["PSHome", "PSDraw", "PSAway", "PSOver25", "PSUnder25"]
YEDEK_COLS = ["OddHome", "OddDraw", "OddAway", "Over25", "Under25"]


def fill_missing_prices(df: pd.DataFrame) -> pd.DataFrame:
    """Pinnacle fiyatı eksik maçlara arşivin genel oranını (Bet365, 2026 yazından sonra eklenen satırlarda piyasa
    ortalaması) koyar; ``fiyat`` sütunu kaynağı söyler. football-data Ekim 2025'ten sonra Pinnacle toplamıyor,
    bu yüzden ölçüm Ocak 2026'da kesiliyordu. İki fiyat 2025/26'da aynı maçlarda neredeyse aynı isabette (MS
    log-loss 1,0100 / 1,0103, 2.5 0,6820 / 0,6822). Satırda beş Pinnacle fiyatı tam değilse beşi birden yedekten
    gelir, kaynaklar tek satırda karışmaz. Geçersiz (≤ 1) oran yok sayılır."""
    df = df.copy()
    ps = df[PS_COLS].apply(pd.to_numeric, errors="coerce")
    yedek = df[YEDEK_COLS].apply(pd.to_numeric, errors="coerce")
    ps_tam = (ps > 1).all(axis=1)
    yedek_tam = (yedek > 1).all(axis=1)
    doldur = ~ps_tam & yedek_tam
    df[PS_COLS] = ps.where(ps_tam, np.nan)
    df.loc[doldur, PS_COLS] = yedek.loc[doldur].to_numpy()
    df["fiyat"] = np.where(ps_tam, "Pinnacle", np.where(doldur, "Yedek", "Yok"))
    return df


def outcome_matrix(d: pd.DataFrame, ev: np.ndarray) -> np.ndarray:
    idx = [np.clip(d[c].to_numpy(), 0, N - 1) for c in ("FTHome", "FTAway", "HTHome", "HTAway")]
    return ev[:, idx[0], idx[1], idx[2], idx[3]].T.astype(float)  # (n, E)


def naive_rates(hist_y: np.ndarray, hist_div: np.ndarray, test_div: np.ndarray, k: float = 50.0) -> np.ndarray:
    glob_rate = hist_y.mean(axis=0)
    out = np.tile(glob_rate, (len(test_div), 1))
    frame = pd.DataFrame(hist_y)
    frame["d"] = hist_div
    sums, cnt = frame.groupby("d").sum(), frame.groupby("d").size()
    for lg in np.unique(test_div):
        if lg in sums.index:
            out[test_div == lg] = (sums.loc[lg].to_numpy() + k * glob_rate) / (cnt.loc[lg] + k)
    return np.clip(out, 1e-6, 1 - 1e-6)


KG_EGIM_EN_AZ = 5000  # bundan az geçmişte eğim oynak: 2019'un 2.388 maçıyla uydurulan eğim (0,49) 2020/21'i bozuyor


def fit_btts_calibration(p_grid: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    """logit(KG) = a·logit(KG_tablo) + b; Kapanış Motoru'nun canlı ``BTTS_CALIBRATION``'ı ile aynı biçim.
    Geçmiş ``KG_EGIM_EN_AZ`` maçtan azsa yalnız kayma (a = 1) uydurulur."""
    from scipy.optimize import minimize

    z = np.log(np.clip(p_grid, 1e-6, 1 - 1e-6) / (1 - np.clip(p_grid, 1e-6, 1 - 1e-6)))

    def loss(w: np.ndarray) -> float:
        q = np.clip(1 / (1 + np.exp(-(w[0] * z + w[1]))), 1e-9, 1 - 1e-9)
        return float(-(y * np.log(q) + (1 - y) * np.log(1 - q)).mean())

    if len(y) < KG_EGIM_EN_AZ:
        b = minimize(lambda v: loss(np.array([1.0, v[0]])), np.array([0.0]), method="L-BFGS-B").x
        return 1.0, float(b[0])
    w = minimize(loss, np.array([1.0, 0.0]), method="L-BFGS-B").x
    return float(w[0]), float(w[1])


def btts_calibrated_grids(priced: pd.DataFrame, raw: np.ndarray, season: int,
                          p1x2_all: np.ndarray | None = None) -> tuple[np.ndarray, tuple[float, ...]]:
    """Canlı motordaki KG düzeltmesinin sızıntısız hali (denetim K3): katsayı yalnız ``season`` öncesi maçlardan,
    o sezona kadarki tüm tablolar bu katsayıyla KG'ye çekilir (Yarı Motoru da canlıdaki gibi düzeltilmiş tabloyla
    kurulur). Canlı ``BTTS_CALIBRATION`` tüm sezonlardan uydurulduğu için geçmiş ölçümde kullanılamaz.
    ``p1x2_all``: tabloların oturtulduğu 1X2 (xG formuyla kaydırılmışsa o); verilmezse Pinnacle fiyatı."""
    s = priced.season.to_numpy()
    hist = s < season
    y = ((priced.FTHome.to_numpy() > 0) & (priced.FTAway.to_numpy() > 0)).astype(float)
    kg = market_probabilities(raw)["KG Var"]
    w = fit_btts_calibration(kg[hist], y[hist])
    use = s <= season
    if p1x2_all is None:
        p1x2_all = devig_power_batch(priced[["PSHome", "PSDraw", "PSAway"]].to_numpy(float))
    p1x2 = p1x2_all[use]
    over = devig_power_batch(priced[["PSOver25", "PSUnder25"]].to_numpy(float)[use])[:, 0]
    target = calibrate_btts(kg, w)
    out = raw.copy()
    idx = np.flatnonzero(use)
    for a in range(0, len(idx), 4000):
        part = idx[a:a + 4000]
        out[part] = raise_btts(raw[part], p1x2[a:a + 4000], over[a:a + 4000], target[part])
    return out, w


def xg_shifted_grids(priced: pd.DataFrame, grids: np.ndarray) -> tuple[np.ndarray, np.ndarray, dict]:
    """Canlı motordaki xG formu kaydırması (``quantfoot.markets.xg_formu``), sızıntısız: her sezonun katsayısı
    yalnız önceki sezonlardan öğrenilir, form yalnız maç gününden önceki xG maçlarından. Formu olmayan maçın tablosu
    değişmez."""
    p = devig_power_batch(priced[["PSHome", "PSDraw", "PSAway"]].to_numpy(float))
    over = devig_power_batch(priced[["PSOver25", "PSUnder25"]].to_numpy(float))[:, 0]
    fark = xf.form_farklari(priced.Division.to_numpy(), priced.HomeTeam.to_numpy(), priced.AwayTeam.to_numpy(),
                            priced.MatchDate.dt.strftime("%Y-%m-%d").to_numpy())
    y = np.sign(priced.FTAway.to_numpy() - priced.FTHome.to_numpy()) + 1  # 0 ev, 1 beraberlik, 2 deplasman
    has = np.isfinite(fark)
    season = priced.season.to_numpy()
    q, info = p.copy(), {}
    for z in np.unique(season[has]):
        tr, te = has & (season < z), has & (season == z)
        k = xf.katsayi_ogren(p[tr], fark[tr], y[tr]) if tr.any() else 0.0
        q[te] = xf.kaydir(p[te], fark[te], k)
        info[f"{int(z)}/{int(z) + 1 - 2000:02d}"] = {"mac": int(te.sum()), "katsayi": round(k, 4)}
    out = grids.copy()
    ch = np.where(np.abs(q - p).max(axis=1) > 1e-12)[0]
    for i in range(0, len(ch), 4000):
        j = ch[i:i + 4000]
        out[j] = score_grid_from_market(q[j], over[j], btts_calibration=None)
    return out, q, info


def season_end_mask(df: pd.DataFrame, priced: pd.DataFrame) -> np.ndarray:
    """Fiyatlı satırlardan hangileri ligin son üç haftasında (``quantfoot.features.sezon_sonu``)."""
    gun_all = df.MatchDate.dt.strftime("%Y-%m-%d").to_numpy()
    kal = ss.kalan_mac(df.Division.to_numpy(), gun_all, df.HomeTeam.to_numpy(), df.AwayTeam.to_numpy())
    key = pd.Series(kal, index=gun_all + "|" + df.HomeTeam.astype(str).to_numpy() + "|" + df.AwayTeam.astype(str).to_numpy())
    key = key[~key.index.duplicated()]
    pkey = (priced.MatchDate.dt.strftime("%Y-%m-%d") + "|" + priced.HomeTeam.astype(str) + "|"
            + priced.AwayTeam.astype(str)).to_numpy()
    return ss.sezon_sonu_mu(key.reindex(pkey).to_numpy())


def season_end_shift(P: np.ndarray, Y: np.ndarray, names: list[str], son: np.ndarray,
                     season: np.ndarray) -> tuple[np.ndarray, dict]:
    """Canlı motordaki sezon sonu kaydırmasının sızıntısız hali: ligin son üç haftasında yalnız tek gol pazarları
    (``sezon_sonu.PAZARLAR``) logit ölçeğinde kaydırılır; her sezonun miktarı yalnız önceki sezonların sezon sonu
    maçlarından öğrenilir. Skor ve kombine pazarlar değişmez (tabloyu kaydırmak onları bozuyordu)."""
    out, info = P.copy(), {}
    col = {n: i for i, n in enumerate(names)}
    for n in ss.PAZARLAR:
        j = col[n]
        for z in np.unique(season):
            h, t = son & (season < z), son & (season == z)
            a = ss.ogren(P[h, j], Y[h, j]) if h.any() else 0.0
            out[t, j] = ss.kaydir(P[t, j], a)
            info.setdefault(n, {})[f"{int(z)}/{int(z) + 1 - 2000:02d}"] = round(a, 4)
    return out, info


def full_time_only(ev: np.ndarray) -> np.ndarray:
    """Yalnız maç skoruna bağlı pazarlar (her MS hücresinde tüm geçerli İY skorları aynı sonucu verir)."""
    v = ym._VALID
    hit = np.where(v, ev, False)
    any_hit = hit.any(axis=(-2, -1))
    all_hit = (hit | ~v).all(axis=(-2, -1))
    return ((~any_hit) | all_hit).all(axis=(1, 2))


def run_archive(first_test: int = 2020, btts_wf: bool = True, xg_form: bool = False,
                save: Path | None = None, season_end: bool = False,
                save_season_end: Path | None = None) -> tuple[dict, dict]:
    names, ev, groups = build_markets()
    evf = ev.astype(float)
    ft = full_time_only(ev)
    df = load_archive()
    y_all = outcome_matrix(df, ev)
    priced, grids = yb.priced_grids(df)
    xg_info: dict = {}
    p1x2_all = None
    if xg_form:
        grids, p1x2_all, xg_info = xg_shifted_grids(priced, grids)
    P, Y, Q, tests, kg_cal = [], [], [], [], {}
    for season in sorted(s for s in priced.season.unique() if s >= first_test):
        g_season = grids
        if btts_wf:
            g_season, kg_cal[int(season)] = btts_calibrated_grids(priced, grids, season, p1x2_all)
        prm = yb.fit_upto(df, priced, g_season, season)
        m = (priced.season == season).to_numpy()
        te = priced[m]
        gc = ym.apply_score_factors(g_season[m], prm.score_factors)
        gm = ym.apply_score_factors(g_season[m], prm.full_score_factors)  # maç sonu pazarlarının tablosu
        div = te.Division.to_numpy().astype(str)
        pred = np.zeros((len(te), len(names)))
        for lg in np.unique(div):
            i = np.where(div == lg)[0]
            cell = np.einsum("ehaxy,haxy->eha", evf, prm.table(lg))
            pred[i] = np.einsum("nha,eha->ne", gc[i], cell)
            pred[np.ix_(i, ft)] = np.einsum("nha,eha->ne", gm[i], cell[ft])
        hist = ((df.season < season) & (df.season >= season - 3)).to_numpy()
        Q.append(naive_rates(y_all[hist], df.Division.to_numpy().astype(str)[hist], div))
        P.append(pred)
        Y.append(outcome_matrix(te, ev))
        tests.append(te)
        print(f"{season}/{season + 1 - 2000:02d}: {len(te)} maç", flush=True)
    P, Y, Q, te = np.concatenate(P), np.concatenate(Y), np.concatenate(Q), pd.concat(tests).reset_index(drop=True)
    col = {n: i for i, n in enumerate(names)}
    gun = te.MatchDate.dt.strftime("%Y-%m-%d").to_numpy()  # aynı günün maçları birlikte yeniden örneklenir
    ss_info: dict = {}
    if season_end:
        son = season_end_mask(df, te)
        ham = P
        P, ss_info = season_end_shift(ham, Y, names, son, te.season.to_numpy())
        ss_info = {"mac": int(son.sum()), "kaydirma": ss_info}
        if save_season_end is not None:  # canlı motorun kaydırması: tüm sezonların sezon sonu maçlarından
            tum = {n: round(ss.ogren(ham[son, col[n]], Y[son, col[n]]), 4) for n in ss.PAZARLAR}
            save_season_end.write_text(json.dumps({
                "aciklama": "Ligin son üç haftasında tek gol pazarlarının logit kaydırması (quantfoot.features."
                            "sezon_sonu); pazar_karnesi.py --sezon-sonu-kaydet üretir.",
                "kalan_esik": ss.KALAN_ESIK, "mac": int(son.sum()), "donem": [str(te.MatchDate.min().date()),
                                                                            str(te.MatchDate.max().date())],
                "kaydirma": tum}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if save is not None:  # maç maç tahminler: iki sürümü karne_kiyas.py eşli karşılaştırır
        mac = (gun + "|" + te.HomeTeam.astype(str).to_numpy() + "|" + te.AwayTeam.astype(str).to_numpy()).astype(str)
        np.savez_compressed(save, P=P, Y=Y.astype(np.int8), gun=gun.astype(str), mac=mac, names=np.array(names),
                            gruplar=json.dumps(groups, ensure_ascii=False))
    rep: dict = {"mac": int(len(te)), "lig": int(te.Division.nunique()),
                 "sezonlar": sorted(int(s) for s in te.season.unique()),
                 "donem": [str(te.MatchDate.min().date()), str(te.MatchDate.max().date())],
                 "gruplar": {}, "pazarlar": {}, "bantlar": {},
                 "xg_formu": xg_info, "sezon_sonu": ss_info,
                 "kg_kalibrasyonu": {f"{z}/{z + 1 - 2000:02d}": [round(v, 4) for v in w] for z, w in kg_cal.items()}}
    for g, members in groups.items():
        ix = [col[n] for n in members]
        rep["gruplar"][g] = group_metrics(P[:, ix], Y[:, ix], Q[:, ix], gun)
    for n in names:
        i = col[n]
        rep["pazarlar"][n] = binary_metrics(np.clip(P[:, i], 1e-9, 1 - 1e-9), Y[:, i], Q[:, i], gun)
    for n in [f"İY/MS {r}" for r in REVERSALS] + ["İki yarıda KG Var", "5.5 Üst", "6.5 Üst", "İY skoru diğer",
                                                  "2Y skoru diğer"]:
        rep["bantlar"][n] = band_table(P[:, col[n]], Y[:, col[n]])
    seas = te.season.to_numpy()
    rep["sezon_sapma"] = {n: {f"{int(z)}/{int(z) + 1 - 2000:02d}": round(float((P[seas == z, col[n]] - Y[seas == z, col[n]]).mean()), 4)
                              for z in np.unique(seas)} for n in SEASON_WATCH}
    src = te.fiyat.to_numpy()
    rep["fiyat_kaynagi"] = {f"{int(z)}/{int(z) + 1 - 2000:02d}": {k: int(((seas == z) & (src == k)).sum())
                                                                  for k in ("Pinnacle", "Yedek")} for z in np.unique(seas)}
    rep["kaynaga_gore"] = {}
    for k in ("Pinnacle", "Yedek"):
        m = src == k
        if m.any():
            rep["kaynaga_gore"][k] = {g: group_metrics(P[m][:, ix], Y[m][:, ix], Q[m][:, ix], gun[m])
                                      for g in ("MS", "İY", "İY/MS", "MS skoru")
                                      for ix in [[col[n] for n in groups[g]]]}
    # Getiri yalnız Pinnacle fiyatlı maçlarda: yedek fiyatlı maçta motor zaten bahis oranının kendisine oturuyor
    pin = src == "Pinnacle"
    roi = archive_roi(te[pin].reset_index(drop=True), P[pin][:, [col["MS 1"], col["MS X"], col["MS 2"]]],
                      P[pin, col["2.5 Üst"]])
    return rep, roi


def _bets(p: np.ndarray, odds: np.ndarray, y: np.ndarray, close_p: np.ndarray, th: float,
          kume: np.ndarray | None = None) -> dict:
    ok = np.isfinite(odds).all(axis=1) & (odds > 1).all(axis=1)
    evv = np.where(ok[:, None], p * odds - 1, -np.inf)
    best = evv.argmax(axis=1)
    rows = np.arange(len(p))
    sel = evv[rows, best] >= th
    if not sel.any():
        return {"bahis": 0}
    o, hit = odds[rows, best][sel], y[rows, best][sel]
    ret = np.where(hit == 1, o - 1, -1.0)
    lo, hi = _boot_mean(ret, None if kume is None else kume[sel])
    cp = close_p[rows, best][sel]
    clv = o * cp - 1
    clv = clv[np.isfinite(clv)]
    return {"bahis": int(sel.sum()), "isabet": round(float(hit.mean()), 4), "ort_oran": round(float(o.mean()), 2),
            "roi": round(float(ret.mean()), 4), "roi_aralik": [round(lo, 4), round(hi, 4)],
            "clv": round(float(clv.mean()), 4) if len(clv) else None}


def archive_roi(te: pd.DataFrame, p1x2: np.ndarray, p_o25: np.ndarray) -> dict:
    fh, fa = te.FTHome.to_numpy(), te.FTAway.to_numpy()
    y1x2 = np.stack([fh > fa, fh == fa, fh < fa], axis=1).astype(float)
    you = np.stack([(fh + fa) > 2.5, (fh + fa) < 2.5], axis=1).astype(float)
    pou = np.stack([p_o25, 1 - p_o25], axis=1)
    c1 = devig_power_batch(te[["PSCHome", "PSCDraw", "PSCAway"]].to_numpy(float))
    co = devig_power_batch(te[["PSCOver25", "PSCUnder25"]].to_numpy(float))
    gun = te.MatchDate.dt.strftime("%Y-%m-%d").to_numpy()
    out: dict = {}
    for book, c_ms, c_ou in (("Bet365", ["OddHome", "OddDraw", "OddAway"], ["Over25", "Under25"]),
                             ("En yüksek", ["MaxHome", "MaxDraw", "MaxAway"], ["MaxOver25", "MaxUnder25"])):
        for th in (0.0, 0.03, 0.05, 0.10):
            out[f"{book} | MS | EV≥{th:.2f}"] = _bets(p1x2, te[c_ms].to_numpy(float), y1x2, c1, th, gun)
            out[f"{book} | 2.5 A/Ü | EV≥{th:.2f}"] = _bets(pou, te[c_ou].to_numpy(float), you, co, th, gun)
    return out


# ------------------------------------------------------------------------------------------
# C: ileri kayıt + Nesine
# ------------------------------------------------------------------------------------------
def family(name: str) -> str:
    rules = [(r"Skor \d+-\d+|Skor Diğer", lambda m: "Kesin skor"), (r"(İY|2Y) Skor .*", lambda m: f"{m[1]} skoru"),
             (r"(MS|İY|2Y) [1X2]", lambda m: m[1]), (r"İY/MS .*", lambda m: "İY/MS"),
             (r"Hnd\((.+)\) [1X2]", lambda m: f"Hnd({m[1]})"), (r"(\d+-\d+|\d+\+) Gol", lambda m: "Gol aralığı"),
             (r"En Çok Gol .*", lambda m: "En çok gol yarı"), (r"MS [1X2] \+ KG (Var|Yok)", lambda m: "MS + KG"),
             (r"MS [1X2] \+ (\d\.5) (Alt|Üst)", lambda m: f"MS + {m[1]}"),
             (r"(\d\.5) (Alt|Üst) \+ KG (Var|Yok)", lambda m: f"{m[1]} + KG"),
             (r"([^+]*?) ?(Alt|Üst)", lambda m: f"{m[1]} Alt/Üst"), (r"([^+]*?) ?KG (Var|Yok)", lambda m: f"{m[1]} KG".strip())]
    for pat, f in rules:
        if m := re.fullmatch(pat, name):
            return f(m)
    return name


def _ts(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def ms_kg_audit(rows) -> dict:
    """Okuma anında düzeltilmiş MS + KG oranları satırın MS 1/X/2 oranıyla tutarlı mı.

    ``tutarsiz``: diğer okuma MS ile açıkça (sapma farkı ≥ 0,1) daha uyumlu, yani etiket hâlâ yanlış.
    ``zamanla_karar``: MS oranı yok ya da ayrışma belirsiz; adlandırmaya kayıt zamanı karar verdi.
    """
    n = tutarsiz = zamanla = 0
    for r in rows:
        o = r.get("oranlar") or {}
        if not all(k in o for k in MS_KG_SIRASI):
            continue
        n += 1
        if not all(k in o for k in ("MS 1", "MS X", "MS 2")):
            zamanla += 1
            continue
        ms = {k: o[k] for k in ("MS 1", "MS X", "MS 2")}
        simdi = _ms_kg_hatasi(o, MS_KG_SIRASI)
        diger = _ms_kg_hatasi({**_eski_okuma(o), **ms}, MS_KG_SIRASI)
        if simdi is None or diger is None or abs(simdi - diger) < 0.1:
            zamanla += 1
        elif diger < simdi:
            tutarsiz += 1
    return {"mac": n, "zamanla_karar": zamanla, "tutarsiz": tutarsiz}


def load_forward() -> tuple[pd.DataFrame, dict]:
    """Ledger'ın kanonik okuması: kopya kimlikler birleşik, çelişen sonuçlar dışarıda, eski MS + KG adları düzeltilmiş."""
    nesine, results = Ledger(ROOT / "data" / "ileri_kayit").read_canonical("nesine", "sonuclar")
    res = {r["id"]: r for r in results}
    last: dict[str, dict] = {}
    for r in nesine:
        if not r.get("motor_p") or not r.get("oranlar") or not r.get("kickoff_utc"):
            continue
        if _ts(r["kayit_utc"]) >= _ts(r["kickoff_utc"]):
            continue
        if r["id"] not in last or _ts(r["kayit_utc"]) > _ts(last[r["id"]]["kayit_utc"]):
            last[r["id"]] = r
    rows, skipped = [], set()
    for mid, r in last.items():
        rr = res.get(mid)
        if rr is None:
            continue
        for k, o in r["oranlar"].items():
            p = r["motor_p"].get(k)
            try:
                o = float(o)
            except (TypeError, ValueError):
                continue
            if p is None or not o > 1:
                continue
            y = outcome(k, rr.get("ft"), rr.get("ht"))
            if y is None:
                skipped.add(k)
                continue
            rows.append({"id": mid, "pazar": k, "aile": family(k), "p": float(p), "oran": o, "y": int(y)})
    meta = {"ms_kg_tutarsiz": ms_kg_audit(last.values()), "nesine_kayitli_mac": len(last), "sonuclu_mac": len({x["id"] for x in rows}),
            "cozulemeyen_pazarlar": sorted(skipped)}
    return pd.DataFrame(rows), meta


def run_forward() -> dict:
    d, meta = load_forward()
    if d.empty:
        return {**meta, "aileler": {}, "secimler": {}}
    out: dict = {**meta, "aileler": {}, "secimler": {}, "oran_bantlari": {}}
    for fam, g in d.groupby("aile"):
        g = g.copy()
        g["imp"] = 1 / g.oran
        sums = g.groupby("id").agg(n=("pazar", "size"), imp=("imp", "sum"), p=("p", "sum"), y=("y", "sum"))
        full = sums[(sums.y == 1) & (sums.imp > 0.98)].index  # tüm sonuçları listelenmiş aile
        row: dict = {"mac": int(g.id.nunique())}
        gf = g[g.id.isin(full)]
        if len(full) >= 20:
            gf = gf.merge(sums[["imp", "p"]], left_on="id", right_index=True, suffixes=("", "_top"))
            win = gf[gf.y == 1]
            lm = -np.log(np.clip(win.p / win.p_top, 1e-9, None))
            ln = -np.log(np.clip(win.imp / win.imp_top, 1e-9, None))
            lo, hi = _boot_mean((lm - ln).to_numpy(), win.id.to_numpy())
            row.update({"ortak_mac": int(len(win)), "log_loss_motor": round(float(lm.mean()), 4),
                        "log_loss_nesine": round(float(ln.mean()), 4),
                        "fark": [round(float((lm - ln).mean()), 4), round(lo, 4), round(hi, 4)],
                        "nesine_marji": round(float(sums.loc[full, "imp"].mean() - 1), 4)})
        evv = g.p * g.oran - 1
        for lab, s in (("deger", evv > 0), ("deger_5", evv >= 0.05)):
            b = g[s]
            if len(b):
                ret = np.where(b.y == 1, b.oran - 1, -1.0)
                lo, hi = _boot_mean(ret, b.id.to_numpy()) if len(ret) > 5 else (float("nan"), float("nan"))
                row[lab] = {"bahis": int(len(b)), "tutan": int(b.y.sum()), "ort_oran": round(float(b.oran.mean()), 2),
                            "roi": round(float(ret.mean()), 4), "roi_aralik": [round(lo, 4), round(hi, 4)]}
        top = g.loc[g.groupby("id").p.idxmax()]
        ret = np.where(top.y == 1, top.oran - 1, -1.0)
        row["motorun_en_olasisi"] = {"bahis": int(len(top)), "isabet": round(float(top.y.mean()), 4),
                                     "roi": round(float(ret.mean()), 4)}
        out["aileler"][fam] = row
    for k, g in d.groupby("pazar"):
        evv = g.p * g.oran - 1
        b = g[evv > 0]
        ret_all = np.where(g.y == 1, g.oran - 1, -1.0)
        row = {"n": int(len(g)), "gercek": round(float(g.y.mean()), 4), "motor": round(float(g.p.mean()), 4),
               "nesine_ham": round(float((1 / g.oran).mean()), 4), "hepsine_roi": round(float(ret_all.mean()), 4),
               "deger_bahis": int(len(b))}
        if len(b):
            r = np.where(b.y == 1, b.oran - 1, -1.0)
            row.update({"deger_tutan": int(b.y.sum()), "deger_roi": round(float(r.mean()), 4)})
        out["secimler"][k] = row
    evv = d.p * d.oran - 1
    b = d[evv > 0]
    for lab, lo_, hi_ in (("<2", 1, 2), ("2-5", 2, 5), ("5-15", 5, 15), ("15+", 15, 1e9)):
        s = b[(b.oran >= lo_) & (b.oran < hi_)]
        if len(s):
            r = np.where(s.y == 1, s.oran - 1, -1.0)
            lo, hi = _boot_mean(r, s.id.to_numpy()) if len(r) > 5 else (float("nan"), float("nan"))
            out["oran_bantlari"][lab] = {"bahis": int(len(s)), "tutan": int(s.y.sum()), "roi": round(float(r.mean()), 4),
                                         "roi_aralik": [round(lo, 4), round(hi, 4)]}
    r = np.where(b.y == 1, b.oran - 1, -1.0)
    out["tum_deger"] = {"bahis": int(len(b)), "tutan": int(b.y.sum()), "roi": round(float(r.mean()), 4),
                        "roi_aralik": [round(x, 4) for x in _boot_mean(r, b.id.to_numpy())]}
    return out


# ------------------------------------------------------------------------------------------
# Rapor
# ------------------------------------------------------------------------------------------
def _pct(x: float | None, d: int = 1) -> str:
    return "—" if x is None else f"%{100 * x:.{d}f}"


def _ci(v: list) -> str:
    return f"{v[0]:+.4f} [{v[1]:+.4f}, {v[2]:+.4f}]"


def render(arch: dict | None, roi: dict | None, fwd: dict) -> str:
    L = ["# Pazar karnesi: motor hangi pazarda güçlü, hangisinde zayıf", "",
         f"Üretim: `python scripts/pazar_karnesi.py` → `pazar_karnesi.json` ({dt.date.today()}).", ""]
    if arch:
        L += ["## A. Arşiv: sızıntısız ileri-yürüyen test", "",
              f"{arch['mac']:,} maç, {arch['lig']} lig, {arch['donem'][0]} – {arch['donem'][1]}. Her sezon yalnız önceki "
              "sezonlarla kurulan Yarı Motoru parametreleri; maç skoru tablosu Kapanış Motoru (Pinnacle 1X2 + 2.5, "
              "football-data'nın topladığı anda). Saf tahmin: aynı ligin son 3 sezondaki frekansı (50 maçlık "
              "genel ortalama öncülü). Beceri = 1 − Brier / saf Brier (0: saf tahmin kadar, pozitif: daha iyi). "
              "AUC: olan maçı olmayan maçtan ayırma (0.5 yazı-tura, 1 kusursuz). ECE: ortalama kalibrasyon sapması. "
              "Kaldıraç: motorun en yüksek %10 dilimindeki gerçek oran / genel oran.", "",
              "### Çok seçenekli pazarlar", "",
              "| Pazar | Maç | Log-loss | Saf | Fark (motor − saf) | Beceri | En olası tuttu | Saf en olası | İlk 3 |",
              "|---|---:|---:|---:|---|---:|---:|---:|---:|"]
        for g, r in arch["gruplar"].items():
            L.append(f"| {g} | {r['n']:,} | {r['log_loss']:.4f} | {r['log_loss_saf']:.4f} | {_ci(r['fark_saf'])} | "
                     f"{r['brier_beceri']:+.3f} | {_pct(r['en_olasi_isabet'])} | {_pct(r['en_olasi_isabet_saf'])} | "
                     f"{_pct(r['ilk3_isabet'])} |")
        if fk := arch.get("fiyat_kaynagi"):
            L += ["", "### Fiyat kaynağı", "",
                  "football-data Ekim 2025'ten sonra Pinnacle toplamıyor. Pinnacle'ı eksik maçlarda arşivin genel "
                  "oranı (Bet365; 2026 yazından sonra eklenen satırlarda piyasa ortalaması) kullanıldı.", "",
                  "| Sezon | Pinnacle | Yedek fiyat |", "|---|---:|---:|"]
            L += [f"| {z} | {v['Pinnacle']:,} | {v['Yedek']:,} |" for z, v in fk.items()]
            L += ["", "| Kaynak | " + " | ".join(f"{g} log-loss (saf)" for g in next(iter(arch["kaynaga_gore"].values())))
                  + " |", "|---|" + "---:|" * len(next(iter(arch["kaynaga_gore"].values())))]
            for k, gs in arch["kaynaga_gore"].items():
                L.append(f"| {k} ({next(iter(gs.values()))['n']:,} maç) | "
                         + " | ".join(f"{r['log_loss']:.4f} ({r['log_loss_saf']:.4f})" for r in gs.values()) + " |")
        L += ["", "### Tek tek pazarlar (evet/hayır)", "",
              "| Pazar | Gerçek | Tahmin | Sapma (puan) [%95] | Beceri | AUC | ECE | İsabet (≥%50 tarafı) | Saf isabet | Üst %10 gerçek | Kaldıraç |",
              "|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|"]
        for n, r in arch["pazarlar"].items():
            if n.startswith("MS skoru") or n.startswith("İY skoru") or n.startswith("2Y skoru"):
                continue
            t = r["ust_dilim_10"]
            sp = r["sapma"]
            L.append(f"| {n} | {_pct(r['gercek'])} | {_pct(r['tahmin'])} | "
                     f"{100 * sp[0]:+.2f} [{100 * sp[1]:+.2f}, {100 * sp[2]:+.2f}] | {r['brier_beceri']:+.3f} | "
                     f"{r['auc'] if r['auc'] is not None else '—'} | {_pct(r['ece'], 2)} | {_pct(r['isabet'])} | "
                     f"{_pct(r['isabet_saf'])} | {_pct(t['gercek'])} | {t['kaldirac']} |")
        L += ["", "### Yüksek oranlı pazarlar: motorun tahmin dilimine göre gerçek oran", "",
              "Her pazarda maçlar motorun olasılığına göre 5 eşit gruba bölündü.", ""]
        for n, bands in arch["bantlar"].items():
            L.append(f"**{n}:** " + " · ".join(
                f"{_pct(b['tahmin'])} tahmin → {_pct(b['gercek'])} gerçek (n={b['n']:,})" for b in bands))
            L.append("")
        L += ["### Sezona göre sapma (tahmin − gerçek, puan)", ""]
        seasons = list(next(iter(arch["sezon_sapma"].values())).keys())
        L += ["| Pazar | " + " | ".join(seasons) + " |", "|---|" + "---:|" * len(seasons)]
        for n, v in arch["sezon_sapma"].items():
            L.append(f"| {n} | " + " | ".join(f"{100 * v[z]:+.2f}" for z in seasons) + " |")
        L.append("")
    if roi:
        L += ["## B. Arşivde getiri (MS ve 2.5 Alt/Üst)", "",
              "Arşivde yalnız bu iki pazarın oranı var ve yalnız Pinnacle fiyatlı maçlar sayılır (yedek fiyatlı maçta "
              "motor bahis oranının kendisine oturur). Motor olasılığı (Pinnacle'a oturtulmuş) × oran − 1 eşiği geçen "
              "maç başına en iyi seçim, 1 birim. Kapanış değeri (CLV): alınan oran × marjsız Pinnacle kapanış "
              "olasılığı − 1. \"En yüksek\" piyasadaki en iyi oran; gerçekte her seferinde alınamaz.", "",
              "| Büro / pazar / eşik | Bahis | İsabet | Ort. oran | ROI | ROI %95 aralık | CLV |",
              "|---|---:|---:|---:|---:|---|---:|"]
        for k, r in roi.items():
            if not r.get("bahis"):
                L.append(f"| {k} | 0 | — | — | — | — | — |")
                continue
            L.append(f"| {k} | {r['bahis']:,} | {_pct(r['isabet'])} | {r['ort_oran']} | {_pct(r['roi'])} | "
                     f"[{_pct(r['roi_aralik'][0])}, {_pct(r['roi_aralik'][1])}] | {_pct(r['clv'])} |")
        L.append("")
    L += ["## C. İleri kayıt: Nesine oranlarıyla gerçek maç öncesi tahminler", "",
          f"Nesine kaydı olan {fwd['nesine_kayitli_mac']} maçın {fwd['sonuclu_mac']}'inde sonuç ve ilk yarı skoru "
          "doğrulanmış. Her maçta başlamadan önceki son Nesine oranı ve aynı kayıttaki motor olasılığı. Az maç var: "
          "aralıklar geniş, sonuçlar yön gösterir, kanıt değildir.", ""]
    if (mk := fwd.get("ms_kg_tutarsiz")) and mk.get("mac"):
        L += [f"MS + KG etiket denetimi: {mk['mac']} maç; {mk.get('zamanla_karar', 0)} maçta adlandırmaya kayıt zamanı "
              f"karar verdi (MS oranı yok ya da ayrışma belirsiz), {mk.get('tutarsiz', 0)} maçta etiket hâlâ MS ile "
              "çelişiyor.", ""]
    if fwd.get("aileler"):
        L += ["| Pazar ailesi | Maç | Log-loss motor / Nesine | Fark [%95] | Nesine marjı | Değer bahsi | Tutan | ROI | En olası isabet |",
              "|---|---:|---|---|---:|---:|---:|---:|---:|"]
        for fam, r in sorted(fwd["aileler"].items(), key=lambda kv: -kv[1]["mac"]):
            ll = (f"{r['log_loss_motor']:.4f} / {r['log_loss_nesine']:.4f}" if "log_loss_motor" in r else "—")
            fk = _ci(r["fark"]) if "fark" in r else "—"
            dv = r.get("deger", {})
            L.append(f"| {fam} | {r['mac']} | {ll} | {fk} | {_pct(r.get('nesine_marji'))} | {dv.get('bahis', 0)} | "
                     f"{dv.get('tutan', 0)} | {_pct(dv.get('roi'))} | {_pct(r['motorun_en_olasisi']['isabet'])} |")
        L += ["", "Değer bahsi = motor olasılığı × Nesine oranı > 1. Oran bandına göre tüm değer bahisleri:", ""]
        for lab, r in fwd["oran_bantlari"].items():
            L.append(f"- **{lab}:** {r['bahis']} bahis, {r['tutan']} tuttu, ROI {_pct(r['roi'])} "
                     f"[{_pct(r['roi_aralik'][0])}, {_pct(r['roi_aralik'][1])}]")
        t = fwd["tum_deger"]
        L += [f"- **Toplam:** {t['bahis']} bahis, {t['tutan']} tuttu, ROI {_pct(t['roi'])} "
              f"[{_pct(t['roi_aralik'][0])}, {_pct(t['roi_aralik'][1])}]", "",
              "### İY/MS hücreleri (Nesine)", "", "| Hücre | Maç | Gerçek | Motor | Nesine ham | Hepsine oynansa ROI | Değer bahsi | Tutan | Değer ROI |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for lab in ym.HTFT_LABELS:
            r = fwd["secimler"].get(f"İY/MS {lab}")
            if r:
                L.append(f"| {lab} | {r['n']} | {_pct(r['gercek'])} | {_pct(r['motor'])} | {_pct(r['nesine_ham'])} | "
                         f"{_pct(r['hepsine_roi'])} | {r['deger_bahis']} | {r.get('deger_tutan', 0)} | "
                         f"{_pct(r.get('deger_roi'))} |")
        if fwd.get("cozulemeyen_pazarlar"):
            L += ["", "Sonuçlandırılamayan Nesine pazarları (ölçüme girmedi): " + ", ".join(fwd["cozulemeyen_pazarlar"])]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    # Konsol kodlamasında olmayan harf ("−", "İ") çökme yerine "?" olur; boruya UTF-8 yazılır.
    for akis in (sys.stdout, sys.stderr):
        if akis is not None and hasattr(akis, "reconfigure"):
            try:
                akis.reconfigure(errors="replace") if akis.isatty() else akis.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hizli", action="store_true", help="yalnız ileri kayıt (C)")
    ap.add_argument("--ilk-test", type=int, default=2020)
    ap.add_argument("--xg-formu", action="store_true",
                    help="arşiv tablolarına sızıntısız xG formu kaydırması uygula; sonuç *_xg dosyalarına yazılır")
    ap.add_argument("--sezon-sonu", action="store_true",
                    help="ligin son üç haftasında tek gol pazarlarını sızıntısız kaydır (canlı motorda kapalı; "
                         "reports/research/sezon_sonu.md)")
    ap.add_argument("--sezon-sonu-kaydet", action="store_true",
                    help="--sezon-sonu ile: canlı adımın kaydırmasını data/calibration/sezon_sonu.json'a yaz "
                         "(dosya varsa günlük rapor ve ileri kayıt kaydırmayı uygular)")
    ap.add_argument("--tahmin-kaydet", type=Path, default=None,
                    help="arşivin maç maç tahminlerini .npz'ye yaz (scripts/karne_kiyas.py ile eşli karşılaştırma için)")
    args = ap.parse_args(argv)
    arch = roi = None
    if not args.hizli:
        arch, roi = run_archive(args.ilk_test, xg_form=args.xg_formu, save=args.tahmin_kaydet,
                                season_end=args.sezon_sonu,
                                save_season_end=SEZON_SONU_YOLU if args.sezon_sonu_kaydet else None)
    fwd = run_forward()
    out_json, out_md = OUT_JSON, OUT_MD
    if args.xg_formu:
        out_json, out_md = (p.with_name(p.stem + "_xg" + p.suffix) for p in (OUT_JSON, OUT_MD))
    out_json.write_text(json.dumps({"arsiv": arch, "arsiv_getiri": roi, "ileri_kayit": fwd}, ensure_ascii=False,
                                   indent=1) + "\n", encoding="utf-8")
    out_md.write_text(render(arch, roi, fwd), encoding="utf-8")
    print(f"yazıldı: {out_json.relative_to(ROOT)}, {out_md.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
