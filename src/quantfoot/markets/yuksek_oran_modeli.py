"""Yüksek oranlı pazarlar için yarı-bazlı skor modeli (analiz katmanı, banko kupona GİRMEZ).

Aralık 2026'dan beri İY/MS fiyatlamasında kullanılmıyor (İlk Motor dahil her yol Yarı Motoru'ndan okur); yalnız
araştırma betikleri ve eski-motor kıyası için duruyor.

Pazarlar: kesin skor, İY skoru, İY/MS (9 hücre), 2. yarı KG.

Model (28 Kas 2026, `scripts/yuksek_oran_pazarlar.py backtest` ile seçildi ve ölçüldü):

1. **Gol beklentisi.** Takım hücum/savunma oranları zaman ağırlıklı Maher (1982) çarpımsal Poisson'la
   (`fit_maher`) bulunur ve 1X2 + 2.5 Alt/Üst oranlarından ters çevrilmiş piyasa beklentisiyle
   (`MarketInverter`) log-uzayda harmanlanır.
2. **Yarılara bölme.** Lig İY gol payı eğitim verisinden ölçülür, `data/gfi/lig_yari_dakika_gfi.csv` önceline
   sözde-golle büzülür (sabit %44.4 yerine). Takımın kendi İY eğilimi (`gamma_team`) doğrulamada zarar verdiği için 0.
3. **Düşük skor düzeltmesi.** Yarı matrislerine Dixon-Coles tau (rho) uygulanabilir; doğrulamada rho=0 seçildi
   (beraberlik/düşük skor şişmesini hücre kalibrasyonu daha iyi yakalıyor).
4. **İY/MS.** 2. yarı gol beklentisi devre-arası skoruna bağlı (`game_state_model`: geride kapatan daha çok, önde
   kapatan daha az atar); MS = İY + 2Y konvolüsyonu. Geri dönüşler (1/2, 2/1) ve tüm hücreler, geçmiş örneklem-dışı
   tahminlerin gerçek frekansına hücre çarpanıyla kalibre edilir (`apply_cell_factors`; favori kovası başına).
5. **Kesin skor / İY skoru.** Yarı modelinden gelen maç skoru matrisi + skor hücresi çarpanları (beraberlik şişmesi).
6. **2Y KG.** 2. yarı DC matrisinden; logit kalibrasyonu.

Piyasa payı nedeniyle bu pazarlarda pozitif beklenen değer garanti değildir; arşivde bu pazarların oranı yok,
o yüzden ROI ölçülemez. Çıktılar yalnız olasılıktır.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
from scipy.special import gammaln

ROOT = Path(__file__).resolve().parents[3]
PARAMS_PATH = ROOT / "data" / "calibration" / "yuksek_oran_kalibrasyon.json"

MAXG = 10  # yarı ve maç matrisi 0..MAXG
HTFT_LABELS = ("1/1", "1/0", "1/2", "0/1", "0/0", "0/2", "2/1", "2/0", "2/2")
FT_SCORES = tuple((h, a) for h in range(5) for a in range(5))  # + "diğer"
HT_SCORES = tuple((h, a) for h in range(3) for a in range(3))  # + "diğer"
DEFAULT_FIRST_HALF_SHARE = 0.445

# football-data bölüm kodu -> data/gfi/lig_yari_dakika_gfi.csv lig kodu (yalnız eşleşenler)
DIV_TO_GFI = {
    "E0": "en.1", "D1": "de.1", "SP1": "es.1", "I1": "it.1", "F1": "fr.1", "N1": "nl.1",
    "P1": "pt.1", "B1": "be.1", "AUT": "at.1", "SUI": "ch.1", "DEN": "wr:denmark", "POL": "wr:poland",
}


# ----------------------------------------------------------------------------------------------
# Temel olasılık yapıları (vektörel: ilk eksen maç)
# ----------------------------------------------------------------------------------------------
def poisson_pmf(lam: np.ndarray, n: int = MAXG) -> np.ndarray:
    lam = np.clip(np.asarray(lam, float), 1e-6, None)[..., None]
    k = np.arange(n + 1)
    return np.exp(k * np.log(lam) - lam - gammaln(k + 1))


def dc_matrix(lh: np.ndarray, la: np.ndarray, rho: float = 0.0, n: int = MAXG) -> np.ndarray:
    """(N, n+1, n+1) Dixon-Coles düzeltmeli bağımsız Poisson skor matrisi, satır=ev golü."""
    lh = np.atleast_1d(np.asarray(lh, float))
    la = np.atleast_1d(np.asarray(la, float))
    m = poisson_pmf(lh, n)[:, :, None] * poisson_pmf(la, n)[:, None, :]
    if rho:
        lhc, lac = np.clip(lh, 1e-6, None), np.clip(la, 1e-6, None)
        t00 = np.clip(1.0 - lhc * lac * rho, 1e-6, None)
        t01 = np.clip(1.0 + lhc * rho, 1e-6, None)
        t10 = np.clip(1.0 + lac * rho, 1e-6, None)
        t11 = np.clip(1.0 - rho, 1e-6, None)
        m[:, 0, 0] *= t00
        m[:, 0, 1] *= t01
        m[:, 1, 0] *= t10
        m[:, 1, 1] *= t11
    m /= m.sum(axis=(1, 2), keepdims=True)
    return m


def diff_dist(mat: np.ndarray) -> np.ndarray:
    """Skor matrisinden ev-dep farkı dağılımı; indeks d+n (d = -n..n)."""
    n = mat.shape[1] - 1
    out = np.zeros((mat.shape[0], 2 * n + 1))
    for i in range(n + 1):
        for j in range(n + 1):
            out[:, i - j + n] += mat[:, i, j]
    return out


def htft_from_halves(m1: np.ndarray, m2: np.ndarray) -> np.ndarray:
    """(N, 9) İY/MS olasılıkları, sıra HTFT_LABELS. İki yarı koşullu bağımsız."""
    d1, d2 = diff_dist(m1), diff_dist(m2)
    n = m1.shape[1] - 1
    vals = np.arange(-n, n + 1)
    c2 = np.cumsum(d2, axis=1)  # P(D2 <= v)

    def p_le(v: np.ndarray) -> np.ndarray:  # P(D2 <= v), v tamsayı dizisi (k,)
        idx = np.clip(v + n, -1, 2 * n)
        res = np.where(idx[None, :] < 0, 0.0, c2[:, np.clip(idx, 0, 2 * n)])
        return res

    out = np.zeros((m1.shape[0], 9))
    ht_codes = {1: vals > 0, 0: vals == 0, 2: vals < 0}
    for hi, hc in enumerate((1, 0, 2)):
        sel = ht_codes[hc]
        dv = vals[sel]
        w = d1[:, sel]  # (N, k)
        p_away = p_le(-dv - 1)  # D1+D2 < 0
        p_le0 = p_le(-dv)  # D1+D2 <= 0
        p_draw = p_le0 - p_away
        p_home = 1.0 - p_le0
        for fi, arr in enumerate((p_home, p_draw, p_away)):
            out[:, hi * 3 + fi] = (w * arr).sum(axis=1)
    out /= out.sum(axis=1, keepdims=True)
    return out


def half_state_masks(n: int = MAXG) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """İY skor hücreleri için durum maskeleri: (ev önde, eşit, ev geride)."""
    i, j = np.indices((n + 1, n + 1))
    return i > j, i == j, i < j


def game_state_model(m1: np.ndarray, lam2: np.ndarray, mu2: np.ndarray, mult_h: np.ndarray, mult_a: np.ndarray,
                     rho2: float = 0.0) -> dict[str, np.ndarray]:
    """Devre arası skoruna bağlı 2. yarı: durum s (0 ev önde, 1 eşit, 2 ev geride) için
    λ2·mult_h[:, s], μ2·mult_a[:, s]. İY/MS, maç sonu matrisi ve 2Y KG döner.

    Gerekçe (data/matches.csv, piyasa beklentisine göre): geride kapatan takım 2. yarıda ~%8-11 daha çok,
    önde kapatan ~%4-6 daha az gol atıyor; üç dönemde de tutarlı.
    """
    n = m1.shape[1] - 1
    masks = half_state_masks(n)
    m2s = [dc_matrix(lam2 * mult_h[:, s], mu2 * mult_a[:, s], rho2, n) for s in range(3)]
    d1 = diff_dist(m1)
    vals = np.arange(-n, n + 1)
    out = np.zeros((m1.shape[0], 9))
    for hi, (sel, s) in enumerate(((vals > 0, 0), (vals == 0, 1), (vals < 0, 2))):
        c2 = np.cumsum(diff_dist(m2s[s]), axis=1)
        dv = vals[sel]
        w = d1[:, sel]

        def p_le(v: np.ndarray, c2: np.ndarray = c2) -> np.ndarray:
            idx = v + n
            return np.where(idx[None, :] < 0, 0.0, c2[:, np.clip(idx, 0, 2 * n)])

        p_away = p_le(-dv - 1)
        p_le0 = p_le(-dv)
        for fi, arr in enumerate((1.0 - p_le0, p_le0 - p_away, p_away)):
            out[:, hi * 3 + fi] = (w * arr).sum(axis=1)
    out /= out.sum(axis=1, keepdims=True)
    ft = np.zeros_like(m1)
    kg2 = np.zeros(m1.shape[0])
    for s in range(3):
        ft += convolve_halves(m1 * masks[s][None], m2s[s], n, normalize=False)
        kg2 += (m1 * masks[s][None]).sum(axis=(1, 2)) * btts_from_matrix(m2s[s])
    ft /= ft.sum(axis=(1, 2), keepdims=True)
    return {"htft": out, "ft_matrix": ft, "kg2": kg2, "m2s": m2s}


def convolve_halves(m1: np.ndarray, m2: np.ndarray, n: int = MAXG, normalize: bool = True) -> np.ndarray:
    """İki yarı matrisinin toplamı (maç sonu skoru), 0..n'de kesilip normalize."""
    N, k, _ = m1.shape
    out = np.zeros((N, n + 1, n + 1))
    for i in range(k):
        for j in range(k):
            w = m1[:, i, j]
            if not np.any(w > 1e-12):
                continue
            hi, hj = min(n + 1 - i, k), min(n + 1 - j, k)
            if hi <= 0 or hj <= 0:
                continue
            out[:, i:i + hi, j:j + hj] += w[:, None, None] * m2[:, :hi, :hj]
    if normalize:
        out /= np.clip(out.sum(axis=(1, 2), keepdims=True), 1e-300, None)
    return out


def score_classes(mat: np.ndarray, scores: tuple[tuple[int, int], ...]) -> np.ndarray:
    """(N, len(scores)+1) skor sınıfları + 'diğer'."""
    cols = [mat[:, h, a] for h, a in scores]
    p = np.stack(cols, axis=1)
    other = np.clip(1.0 - p.sum(axis=1, keepdims=True), 1e-9, None)
    out = np.concatenate([p, other], axis=1)
    return out / out.sum(axis=1, keepdims=True)


def btts_from_matrix(mat: np.ndarray) -> np.ndarray:
    return 1.0 - mat[:, 0, :].sum(axis=1) - mat[:, :, 0].sum(axis=1) + mat[:, 0, 0]



# ----------------------------------------------------------------------------------------------
# Ek pazarlar (yarı/toplam gol temelli): aynı yarı modelinden türetilir
# ----------------------------------------------------------------------------------------------
GOAL_RANGE_LABELS = ("0-1", "2-3", "4-5", "6+")
HALF_COUNT_LABELS = ("0", "1", "2+")
BEST_HALF_LABELS = ("1Y", "Eşit", "2Y")
RESULT_LABELS = ("1", "X", "2")
KG_HALVES_LABELS = ("Evet/Evet", "Evet/Hayır", "Hayır/Evet", "Hayır/Hayır")
HT_FT_SCORE_HT = tuple((h, a) for h in range(3) for a in range(3))
HT_FT_SCORE_FT = tuple((h, a) for h in range(5) for a in range(5))


def total_dist(mat: np.ndarray) -> np.ndarray:
    """(N, 2n+1): skor matrisinin toplam gol dağılımı."""
    n = mat.shape[1] - 1
    out = np.zeros((mat.shape[0], 2 * n + 1))
    for i in range(n + 1):
        for j in range(n + 1):
            out[:, i + j] += mat[:, i, j]
    return out


def extra_markets(m1: np.ndarray, gs: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    """İY matrisi ``m1`` ve ``game_state_model`` çıktısından ek pazar olasılıkları (hepsi satır başına toplam 1).

    gol_araligi (0-1/2-3/4-5/6+) · iy_gol (0/1/2+) · 2y_gol (0/1/2+) · en_cok_gol_yari (1Y/Eşit/2Y) ·
    iki_yari_15_ust (ikili) · 2y_sonucu (1/X/2) · iy_2y_kg (Evet/Evet…) · iy_ms_skor (İY skoru × maç skoru).
    """
    n = m1.shape[1] - 1
    masks = half_state_masks(n)
    m2s = gs["m2s"]
    mf = gs["ft_matrix"]
    tf = total_dist(mf)
    gol_araligi = np.stack([tf[:, :2].sum(1), tf[:, 2:4].sum(1), tf[:, 4:6].sum(1), tf[:, 6:].sum(1)], axis=1)
    N = m1.shape[0]
    t1_by_s = [total_dist(m1 * masks[s][None]) for s in range(3)]   # P(T1=a, durum=s)
    t2_by_s = [total_dist(m2s[s]) for s in range(3)]                # P(T2=b | durum=s)
    t1 = sum(t1_by_s)
    t2 = sum(t1_by_s[s].sum(1, keepdims=True) * t2_by_s[s] for s in range(3))
    iy = np.stack([t1[:, 0], t1[:, 1], t1[:, 2:].sum(1)], axis=1)
    y2 = np.stack([t2[:, 0], t2[:, 1], t2[:, 2:].sum(1)], axis=1)
    both15 = np.zeros(N)
    res2 = np.zeros((N, 3))
    kg = np.zeros((N, 4))
    ii, jj = np.indices((n + 1, n + 1))
    for s in range(3):
        w = t1_by_s[s]
        both15 += w[:, 2:].sum(1) * t2_by_s[s][:, 2:].sum(1)
        ps = w.sum(1)
        m2 = m2s[s]
        res2[:, 0] += ps * (m2 * (ii > jj)).sum(axis=(1, 2))
        res2[:, 1] += ps * (m2 * (ii == jj)).sum(axis=(1, 2))
        res2[:, 2] += ps * (m2 * (ii < jj)).sum(axis=(1, 2))
        b1 = (m1 * masks[s][None] * ((ii > 0) & (jj > 0))[None]).sum(axis=(1, 2))
        b2 = btts_from_matrix(m2)
        kg[:, 0] += b1 * b2
        kg[:, 1] += b1 * (1 - b2)
        kg[:, 2] += (ps - b1) * b2
        kg[:, 3] += (ps - b1) * (1 - b2)
    # En çok gol olacak yarı: 1Y = T1 > T2, 2Y = T2 > T1; eşit = kalan
    t1_gt_t2 = np.zeros(N)
    t2_gt_t1 = np.zeros(N)
    for s in range(3):
        c2 = np.cumsum(t2_by_s[s], axis=1)
        w = t1_by_s[s]
        for a in range(w.shape[1]):
            t1_gt_t2 += w[:, a] * (c2[:, a - 1] if a >= 1 else 0.0)
            t2_gt_t1 += w[:, a] * (1.0 - c2[:, a])
    best = np.stack([t1_gt_t2, 1.0 - t1_gt_t2 - t2_gt_t1, t2_gt_t1], axis=1)
    out = {"gol_araligi": gol_araligi, "iy_gol": iy, "2y_gol": y2, "en_cok_gol_yari": best,
           "iki_yari_15_ust": both15, "2y_sonucu": res2, "iy_2y_kg": kg}
    # İY skoru × maç skoru: P(İY=(a,b), MS=(c,d)) = m1[a,b] · m2[durum(a,b)][c-a, d-b]
    cols = []
    for (a, b) in HT_FT_SCORE_HT:
        s = 0 if a > b else (1 if a == b else 2)
        for (c, d) in HT_FT_SCORE_FT:
            if c < a or d < b:
                cols.append(np.zeros(N))
            else:
                cols.append(m1[:, a, b] * m2s[s][:, c - a, d - b])
    cell = np.stack(cols, axis=1)
    other = np.clip(1.0 - cell.sum(axis=1, keepdims=True), 1e-9, None)
    cell = np.concatenate([cell, other], axis=1)
    out["iy_ms_skor"] = cell / cell.sum(axis=1, keepdims=True)
    for k, v in out.items():
        if v.ndim == 2:
            out[k] = v / v.sum(axis=1, keepdims=True)
    return out

# ----------------------------------------------------------------------------------------------
# Zaman ağırlıklı Maher (çarpımsal Poisson) takım oranları
# ----------------------------------------------------------------------------------------------
@dataclass
class MaherFit:
    att: dict[str, float]
    dfn: dict[str, float]
    base_h: float
    base_a: float

    def expect(self, home: str, away: str) -> tuple[float, float]:
        ah, dh = self.att.get(home, 1.0), self.dfn.get(home, 1.0)
        aa, da = self.att.get(away, 1.0), self.dfn.get(away, 1.0)
        return self.base_h * ah * da, self.base_a * aa * dh


def fit_maher(home: np.ndarray, away: np.ndarray, gh: np.ndarray, ga: np.ndarray, w: np.ndarray,
              k: float = 4.0, iters: int = 25) -> MaherFit:
    """Ağırlıklı Maher; k = takım başına sözde-gol (1.0'a büzme)."""
    teams, inv = np.unique(np.concatenate([home, away]), return_inverse=True)
    T = len(teams)
    hi, ai = inv[: len(home)], inv[len(home):]
    sw = w.sum()
    base_h = float((w * gh).sum() / max(sw, 1e-9))
    base_a = float((w * ga).sum() / max(sw, 1e-9))
    att = np.ones(T)
    dfn = np.ones(T)
    scored = np.bincount(hi, w * gh, T) + np.bincount(ai, w * ga, T)
    conceded = np.bincount(hi, w * ga, T) + np.bincount(ai, w * gh, T)
    for _ in range(iters):
        exp_att = np.bincount(hi, w * base_h * dfn[ai], T) + np.bincount(ai, w * base_a * dfn[hi], T)
        att = (scored + k) / (exp_att + k)
        att /= np.average(att, weights=np.bincount(hi, w, T) + np.bincount(ai, w, T) + 1e-9)
        exp_def = np.bincount(hi, w * base_a * att[ai], T) + np.bincount(ai, w * base_h * att[hi], T)
        dfn = (conceded + k) / (exp_def + k)
        dfn /= np.average(dfn, weights=np.bincount(hi, w, T) + np.bincount(ai, w, T) + 1e-9)
    return MaherFit(dict(zip(teams.tolist(), att.tolist())), dict(zip(teams.tolist(), dfn.tolist())), base_h, base_a)


# ----------------------------------------------------------------------------------------------
# Piyasa (1X2 + 2.5 Alt/Üst) -> gol beklentisi
# ----------------------------------------------------------------------------------------------
def devig(odds: np.ndarray) -> np.ndarray:
    """Oran dizisi (N, k) -> orantısal marjsız olasılık; geçersizler NaN."""
    o = np.asarray(odds, float)
    with np.errstate(divide="ignore", invalid="ignore"):
        inv = np.where(o > 1.0, 1.0 / np.where(o > 1.0, o, 2.0), np.nan)
    return inv / inv.sum(axis=1, keepdims=True)


class MarketInverter:
    """λ, μ ızgarası üzerinde (P1, P2[, PÜst2.5]) en yakın komşu ters çevirme (DC rho ile)."""

    def __init__(self, rho: float = -0.05, step: float = 0.02, lo: float = 0.10, hi: float = 4.5) -> None:
        from scipy.spatial import cKDTree

        g = np.arange(lo, hi + 1e-9, step)
        L, M = np.meshgrid(g, g, indexing="ij")
        self.lam, self.mu = L.ravel(), M.ravel()
        mat = dc_matrix(self.lam, self.mu, rho, n=12)
        i, j = np.indices(mat.shape[1:])
        p1 = (mat * (i > j)).sum(axis=(1, 2))
        p2 = (mat * (i < j)).sum(axis=(1, 2))
        po = (mat * (i + j > 2.5)).sum(axis=(1, 2))
        self.tree3 = cKDTree(np.c_[p1, p2, po])
        self.tree2 = cKDTree(np.c_[p1, p2])

    def invert(self, p1: np.ndarray, p2: np.ndarray, po: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray]:
        p1, p2 = np.asarray(p1, float), np.asarray(p2, float)
        lam = np.full(len(p1), np.nan)
        mu = np.full(len(p1), np.nan)
        ok2 = np.isfinite(p1) & np.isfinite(p2)
        has_o = ok2 & (np.isfinite(po) if po is not None else np.zeros(len(p1), bool))
        if has_o.any():
            _, idx = self.tree3.query(np.c_[p1[has_o], p2[has_o], np.asarray(po)[has_o]])
            lam[has_o], mu[has_o] = self.lam[idx], self.mu[idx]
        only2 = ok2 & ~has_o
        if only2.any():
            _, idx = self.tree2.query(np.c_[p1[only2], p2[only2]])
            lam[only2], mu[only2] = self.lam[idx], self.mu[idx]
        return lam, mu


# ----------------------------------------------------------------------------------------------
# Kalibrasyon
# ----------------------------------------------------------------------------------------------
def fav_bucket(p_home: np.ndarray, p_away: np.ndarray) -> np.ndarray:
    """0: deplasman favori, 1: dengeli, 2: ev favori (MS olasılık farkına göre)."""
    d = np.asarray(p_home) - np.asarray(p_away)
    return np.where(d < -0.15, 0, np.where(d > 0.15, 2, 1))


def cell_factors(pred: np.ndarray, outcome: np.ndarray, prior: float = 60.0) -> np.ndarray:
    """Hücre çarpanı f_c = (gözlenen + a) / (beklenen + a); a = prior * ortalama hücre payı."""
    k = pred.shape[1]
    obs = np.bincount(outcome, minlength=k).astype(float)
    exp = pred.sum(axis=0)
    a = prior * np.clip(exp / max(exp.sum(), 1e-9), 1e-3, None)
    return (obs + a) / (exp + a)


def apply_cell_factors(pred: np.ndarray, factors: np.ndarray) -> np.ndarray:
    p = pred * factors
    return p / p.sum(axis=1, keepdims=True)


def fit_logit_calibration(p: np.ndarray, y: np.ndarray, l2: float = 1.0) -> tuple[float, float]:
    """y ~ sigmoid(a + b·logit(p)); küçük L2 ile (a=0, b=1 kimliğine büzülür). Newton."""
    p = np.clip(p, 1e-4, 1 - 1e-4)
    x = np.log(p / (1 - p))
    a, b = 0.0, 1.0
    for _ in range(30):
        z = a + b * x
        q = 1 / (1 + np.exp(-z))
        g = np.array([(q - y).sum() + l2 * a, ((q - y) * x).sum() + l2 * (b - 1)])
        wv = q * (1 - q)
        H = np.array([[wv.sum() + l2, (wv * x).sum()], [(wv * x).sum(), (wv * x * x).sum() + l2]])
        step = np.linalg.solve(H, g)
        a, b = a - step[0], b - step[1]
        if np.abs(step).max() < 1e-8:
            break
    return float(a), float(b)


def apply_logit(p: np.ndarray, ab: tuple[float, float]) -> np.ndarray:
    p = np.clip(np.asarray(p, float), 1e-4, 1 - 1e-4)
    z = ab[0] + ab[1] * np.log(p / (1 - p))
    return 1 / (1 + np.exp(-z))


# ----------------------------------------------------------------------------------------------
# Canlı kullanım (açık komutla; günlük akışta yok)
# ----------------------------------------------------------------------------------------------
def load_params(path: Path | None = None) -> dict[str, Any]:
    p = path or PARAMS_PATH
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def predict_markets(lam: float, mu: float, *, division: str | None = None, team_share_h: float | None = None,
                    team_share_a: float | None = None,
                    params: dict[str, Any] | None = None) -> dict[str, Any]:
    """Tek maç için kalibre edilmiş yüksek oran pazar olasılıkları (analiz; banko kupona girmez).

    lam, mu: maç sonu gol beklentisi (piyasa/model harmanı). team_share_*: takımın İY gol payı (yoksa lig payı).
    İY/MS hücre kalibrasyonu ortak dağılım üzerinde uygulanır. Eski ayrı pazar
    çarpanları analiz arşivinde kalır; birbiriyle çelişen marjinler olarak yayımlanmaz.
    """
    if not np.isfinite((lam, mu)).all() or min(lam, mu) <= 0:
        raise ValueError("Goal rates must be finite and positive.")
    P = params if params is not None else load_params()
    hp = P.get("hiperparametre", {})
    rho1, rho2 = hp.get("rho_iy", 0.0), hp.get("rho_2y", 0.0)
    shares = P.get("lig_iy_payi", {})
    share = shares.get(division or "", shares.get("_genel", DEFAULT_FIRST_HALF_SHARE))
    g = float(hp.get("gamma_team", 0.0))
    sh = share + g * ((team_share_h if team_share_h is not None else share) - share)
    sa = share + g * ((team_share_a if team_share_a is not None else share) - share)
    gsm = P.get("durum_carpani", {"ev": [1, 1, 1], "dep": [1, 1, 1]})
    mh, ma = np.asarray(gsm["ev"], float), np.asarray(gsm["dep"], float)
    if not (0 < sh < 1 and 0 < sa < 1 and mh.shape == (3,) and ma.shape == (3,)
            and all(np.isfinite(x).all() and np.all(x > 0) for x in (mh, ma))
            and np.isfinite((rho1, rho2)).all()):
        raise ValueError("Invalid half shares, game-state multipliers or correlations.")
    m1 = dc_matrix([lam * sh], [mu * sa], rho1)[0]
    h1, a1, h2, a2 = np.indices((MAXG + 1,) * 4)
    dh, df = h1 - a1, h1 + h2 - a1 - a2
    state = np.where(dh > 0, 0, np.where(dh == 0, 1, 2))
    end = np.where(df > 0, 0, np.where(df == 0, 1, 2))
    labels = (state * 3 + end).ravel()
    m2 = dc_matrix(lam * (1 - sh) * mh, mu * (1 - sa) * ma, rho2)
    joint = m1[:, :, None, None] * m2[state, h2, a2]
    if not np.isfinite(joint).all() or joint.sum() <= 0:
        raise ValueError("Goal rates produced an invalid joint distribution.")
    p_home, p_away = joint[df > 0].sum(), joint[df < 0].sum()
    b = int(fav_bucket(np.array([p_home]), np.array([p_away]))[0])
    cal = P.get("kalibrasyon", {})
    if "htft" in cal:
        factors = np.asarray(cal["htft"][str(b)], float)
        if factors.shape != (9,) or not np.isfinite(factors).all() or np.any(factors <= 0):
            raise ValueError("Invalid HT/FT calibration weights.")
        joint *= factors[state * 3 + end]
    joint /= joint.sum()
    htft = np.bincount(labels, weights=joint.ravel(), minlength=9)[None]
    n_ft = 2 * MAXG + 1
    ft_labels = ((h1 + h2) * n_ft + a1 + a2).ravel()
    mf = np.bincount(ft_labels, weights=joint.ravel(), minlength=n_ft**2).reshape(1, n_ft, n_ft)
    ft = score_classes(mf, FT_SCORES)
    ht = score_classes(joint.sum(axis=(2, 3))[None], HT_SCORES)
    kg2 = [float(joint[:, :, 1:, 1:].sum())]
    out: dict[str, Any] = {
        "İY/MS": {f"İY/MS {lab}": float(v) for lab, v in zip(HTFT_LABELS, htft[0])},
        "Skor": {**{f"Skor {h}-{a}": float(v) for (h, a), v in zip(FT_SCORES, ft[0])}, "Skor Diğer": float(ft[0, -1])},
        "İY Skor": {**{f"İY Skor {h}-{a}": float(v) for (h, a), v in zip(HT_SCORES, ht[0])},
                    "İY Skor Diğer": float(ht[0, -1])},
        "2Y KG": {"2Y KG Var": float(kg2[0]), "2Y KG Yok": float(1 - kg2[0])},
    }
    for grp in out.values():
        for kname, v in list(grp.items()):
            grp[kname] = round(v, 5)
    return out
