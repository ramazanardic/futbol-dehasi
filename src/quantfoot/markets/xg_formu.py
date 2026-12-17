"""xG formu: takımların önceki maçlarındaki xG farkıyla keskin 1X2 fiyatına küçük bir kaydırma.

Neden (reports/research/kadro_gecmisi.md, reports/research/xg_formu.md): 2023+ maçlarda takımın önceki
maçlarındaki xG farkının üstel ortalaması (ev − deplasman) Pinnacle açılış ve kapanış fiyatına küçük ama anlamlı
bilgi ekliyor (kapanış RPS −0,0003, log-loss −0,0014). Kadro, rotasyon ve oyuncu kalitesi eklemiyor.

Kaydırma yalnız ev ve deplasman logitine uygulanır, beraberlik payı yeniden normalleşmeyle değişir:

    log p1 += k · fark,   log p2 −= k · fark,   p ← p / Σp

``fark`` yalnız maç gününden önceki maçlardan kurulur. xG'si olmayan lig, eşleşmeyen takım, yetersiz geçmiş ya da
eskimiş form (son xG maçı ``MAX_GUN`` günden eski) için kaydırma yapılmaz ve fiyat olduğu gibi kalır.

xG kaynakları: ``data/xg/understat_maclar.csv.gz`` (6 lig, 2019/20–Eylül 2025, football-data takım adlarıyla) ve
``data/xg/fd_xg_maclar.csv.gz`` (football-data ``HxG/AxG``, 2026/27, 18 lig). Kadın maçları okuma katmanında elenir.
"""

from __future__ import annotations

from bisect import bisect_left
from collections import defaultdict
import datetime as dt
import math
from pathlib import Path
from typing import Iterable, Sequence

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
YARI_OMUR = 8.0  # maç
MIN_AGIRLIK = 4.0  # üstel ağırlık toplamı; yaklaşık 4-5 maçlık geçmiş
MAX_GUN = 120  # son xG maçı bundan eskiyse form kullanılmaz (yaz arası sığar, kaynağı biten sezon sığmaz)
# Pinnacle bet-time (PS*) 1X2 fiyatına göre öğrenilen katsayı (scripts/xg_formu_olcum.py --fit). Karne her test
# sezonunu yalnız önceki sezonlardan öğrenilen katsayıyla ölçer; bu değer canlı tahmin içindir.
KATSAYI = 0.046  # 2020/21–2026/27, 9.680 maç (Aralık 2026)
ESLESME_ESIGI = 0.84
ESLESME_FARKI = 0.04

Timeline = dict[tuple[str, str], tuple[list[str], list[float]]]
_CACHE: dict[tuple, Timeline] = {}


def _dosyalar() -> tuple[Path, Path]:
    from quantfoot.data.xg_arsiv import FD_XG_FILE, XG_FILE

    return XG_FILE, FD_XG_FILE


def _satirlar(xg_file: Path, fd_file: Path) -> list[tuple[str, str, str, str, float, float]]:
    from quantfoot.data.xg_arsiv import read_fd_xg, read_xg

    out = []
    for r in read_xg(xg_file):
        if r.get("div") and r.get("ev_fd") and r.get("dep_fd"):
            out.append((str(r["tarih"])[:10], r["div"], r["ev_fd"], r["dep_fd"], r["ev_xg"], r["dep_xg"]))
    for r in read_fd_xg(fd_file):
        out.append((r["tarih"][:10], r["div"], r["ev"], r["dep"], r["ev_xg"], r["dep_xg"]))
    seen, uniq = set(), []
    for row in sorted(out):
        key = row[:4]
        if key not in seen:
            seen.add(key)
            uniq.append(row)
    return uniq


def zaman_cizelgesi(rows: Iterable[Sequence] | None = None, *, yari_omur: float = YARI_OMUR) -> Timeline:
    """(lig, takım) → (maç tarihleri, o maç dahil üstel xG farkı ortalaması; geçmiş yetersizse NaN).

    ``rows``: (tarih, lig, ev, dep, ev_xg, dep_xg). Verilmezse depodaki iki xG dosyası okunur (dosya değişmedikçe
    önbellekten).
    """
    if rows is None:
        files = _dosyalar()
        key = tuple((str(p), p.stat().st_mtime if p.exists() else 0.0) for p in files) + (yari_omur,)
        hit = _CACHE.get(key)
        if hit is not None:
            return hit
        rows = _satirlar(*files)
    else:
        key = None
    lam = 0.5 ** (1.0 / yari_omur)
    state: dict[tuple[str, str], list[float]] = {}
    tl: dict[tuple[str, str], tuple[list[str], list[float]]] = defaultdict(lambda: ([], []))
    for t, div, ev, dep, exg, dxg in sorted(rows, key=lambda r: str(r[0])):
        for team, diff in ((ev, exg - dxg), (dep, dxg - exg)):
            s = state.setdefault((div, team), [0.0, 0.0])
            s[0], s[1] = lam * s[0] + diff, lam * s[1] + 1.0
            dates, vals = tl[(div, team)]
            dates.append(str(t)[:10])
            vals.append(s[0] / s[1] if s[1] >= MIN_AGIRLIK else math.nan)
    out = dict(tl)
    if key is not None:
        _CACHE.clear()
        _CACHE[key] = out
    return out


def _takim_formu(tl: Timeline, div: str, team: str, gun: str, max_gun: int) -> float:
    hit = tl.get((div, team))
    if not hit:
        return math.nan
    dates, vals = hit
    i = bisect_left(dates, gun) - 1  # yalnız maç gününden önceki maçlar
    if i < 0:
        return math.nan
    if (dt.date.fromisoformat(gun) - dt.date.fromisoformat(dates[i])).days > max_gun:
        return math.nan
    return vals[i]


def form_farki(div: str, home: str, away: str, gun: str, *, tl: Timeline | None = None,
               max_gun: int = MAX_GUN) -> float | None:
    """Ev − deplasman xG formu farkı; takım adları xG dosyasındaki (football-data) adlarla aynı olmalı."""
    tl = zaman_cizelgesi() if tl is None else tl
    gun = str(gun)[:10]
    d = _takim_formu(tl, div, home, gun, max_gun) - _takim_formu(tl, div, away, gun, max_gun)
    return None if math.isnan(d) else float(d)


def form_farklari(divs: Sequence[str], homes: Sequence[str], aways: Sequence[str], gunler: Sequence[str], *,
                  tl: Timeline | None = None, max_gun: int = MAX_GUN) -> np.ndarray:
    """Toplu ``form_farki``; olmayan yerde NaN."""
    tl = zaman_cizelgesi() if tl is None else tl
    out = np.full(len(divs), np.nan)
    for i, (d, h, a, g) in enumerate(zip(divs, homes, aways, gunler)):
        f = form_farki(str(d), str(h), str(a), str(g), tl=tl, max_gun=max_gun)
        if f is not None:
            out[i] = f
    return out


def kaydir(p1x2: np.ndarray, fark: np.ndarray | float | None, katsayi: float = KATSAYI) -> np.ndarray:
    """1X2 olasılıklarına xG formu kaydırması; ``fark`` NaN/None olan satır değişmez."""
    p = np.atleast_2d(np.asarray(p1x2, dtype=float)).copy()
    if fark is None:
        return p
    f = np.broadcast_to(np.asarray(fark, dtype=float), (len(p),))
    ok = np.isfinite(f) & np.isfinite(p).all(axis=1) & (p > 0).all(axis=1)
    if not ok.any():
        return p
    s = katsayi * f[ok]
    z = np.log(p[ok]) + np.stack([s, np.zeros_like(s), -s], axis=1)
    q = np.exp(z - z.max(axis=1, keepdims=True))
    p[ok] = q / q.sum(axis=1, keepdims=True)
    return p


def katsayi_ogren(p1x2: np.ndarray, fark: np.ndarray, sonuc: np.ndarray) -> float:
    """Kaydırma katsayısı: beraberlik payı ayrı serbest bırakılarak 1X2 log-olabilirliği en çoklanır.

    ``sonuc``: 0 ev, 1 beraberlik, 2 deplasman. Yalnız ``fark``ı olan satırlar kullanılır. Beraberlik terimi
    yalnız katsayının fiyatın beraberlik yanlılığını taşımaması içindir; canlı tahmine eklenmez.
    """
    from scipy.optimize import minimize

    p = np.asarray(p1x2, dtype=float)
    f = np.asarray(fark, dtype=float)
    y = np.asarray(sonuc, dtype=int)
    m = np.isfinite(f) & np.isfinite(p).all(axis=1)
    if m.sum() < 500:
        return 0.0
    lp, f, y = np.log(p[m]), f[m], y[m]

    def nll(b: np.ndarray) -> float:
        s = b[0] * f
        z = lp + np.stack([s, np.full_like(s, b[1]), -s], axis=1)
        z -= z.max(axis=1, keepdims=True)
        lz = z - np.log(np.exp(z).sum(axis=1, keepdims=True))
        return float(-lz[np.arange(len(y)), y].mean() + 1e-4 * (b ** 2).sum())

    return float(minimize(nll, np.zeros(2), method="L-BFGS-B").x[0])


# ------------------------------------------------------------------------------------------ canlı bağlantı
def lig_kodu(league: str | None) -> str | None:
    """Herhangi bir lig gösterimini (E0, eng.1, Open-Matchday kodu, ad) xG dosyasındaki lig koduna çevirir."""
    if not league:
        return None
    from quantfoot.data.xg_arsiv import OPEN_MATCHDAY_DIV

    tl = zaman_cizelgesi()
    known = {d for d, _ in tl}
    key = str(league).strip()
    cands = [key, key.upper(), OPEN_MATCHDAY_DIV.get(key)]
    for mod, fn in (("quantfoot.data.soccerdata_bridge", "to_quantfoot_division"),
                    ("quantfoot.data.engine_archive", "primary_division")):
        try:
            cands.append(getattr(__import__(mod, fromlist=[fn]), fn)(key))
        except Exception:  # eşleme isteğe bağlı
            pass
    for c in cands:
        if c and c in known:
            return c
    return None


def takim_adi(div: str, name: str, *, tl: Timeline | None = None) -> str | None:
    """Canlı takım adını o ligin xG dosyasındaki ada eşler; tek ve güvenli eşleşme yoksa ``None``."""
    from quantfoot.data.fixture_identity import fixture_similarity

    tl = zaman_cizelgesi() if tl is None else tl
    teams = [t for d, t in tl if d == div]
    if name in teams:
        return name
    ranked = sorted(((fixture_similarity(name, t), t) for t in teams), reverse=True)
    if not ranked or ranked[0][0] < ESLESME_ESIGI or (len(ranked) > 1 and ranked[0][0] - ranked[1][0] < ESLESME_FARKI):
        return None
    return ranked[0][1]


def canli_fark(league: str | None, home: str, away: str, gun: str | dt.date | None) -> float | None:
    """Canlı maç için xG formu farkı; lig, takım ya da form yoksa ``None`` (fiyat değişmez)."""
    if gun is None:
        return None
    div = lig_kodu(league)
    if div is None:
        return None
    tl = zaman_cizelgesi()
    h, a = takim_adi(div, home, tl=tl), takim_adi(div, away, tl=tl)
    if h is None or a is None or h == a:
        return None
    return form_farki(div, h, a, str(gun)[:10], tl=tl)


def canli_kaydir(p1x2: np.ndarray, league: str | None, home: str | None, away: str | None,
                 gun: str | dt.date | None) -> tuple[np.ndarray, float | None]:
    """Canlı 1X2 olasılığına xG formu kaydırması ve kullanılan fark (yoksa fiyat aynen, ``None``)."""
    if not home or not away:
        return np.atleast_2d(np.asarray(p1x2, dtype=float)), None
    try:
        f = canli_fark(league, home, away, gun)
    except Exception:  # xG katmanı tahmini asla düşürmez
        f = None
    return kaydir(p1x2, f), f
