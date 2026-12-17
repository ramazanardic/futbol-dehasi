"""Yarı Motoru'nun sızıntısız ileri-yürüyen ölçümü ve canlı parametre dosyası (reports/research/yari_motoru.md).

Her test sezonu S yalnız S'den önceki maçlarla kurulan parametrelerle tahmin edilir: İY|MS sayım tablosu, son 3
sezonun ve liglerin İY payı, İY/MS çarpanları ve (Pinnacle fiyatlı önceki sezonlardan) skor hücresi çarpanları.
Fiyat: PS* = football-data'nın topladığı anda Pinnacle (bahis anı fiyatı); Pinnacle 2.5 Alt/Üst 2019'dan beri var,
bu yüzden test sezonları 2020/21 ve sonrası.

Kıyas: (a) bağımsız yarılar (binom bölüşüm, aynı Pinnacle tablosu), (b) isteğe bağlı eski motor
(`markets/yuksek_oran_modeli`, kalibrasyon dosyası 28 Kas'ta test dönemini de görerek kurulmuş).

Arşivde İY/MS, İY skoru, 2Y skoru, iki yarıda KG ve 5.5 Üst oranı yok; getiri (ROI) ölçülemez.

    python scripts/yari_motoru_backtest.py                 # ölçüm -> reports/research/yari_motoru.json
    python scripts/yari_motoru_backtest.py --eski-motor    # eski motoru da ölç (yavaş)
    python scripts/yari_motoru_backtest.py --fit           # tüm veriyle data/calibration/yari_motoru.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.archive_quality import valid_half_score_rows  # noqa: E402
from quantfoot.models import yari_motoru as ym  # noqa: E402
from quantfoot.models.kapanis_motoru import (  # noqa: E402
    BTTS_CALIBRATION, MS_CALIBRATION, devig_power_batch, score_grid_from_market,
)

N = ym.N
_FH, _FA, _H1, _A1 = np.indices((N, N, N, N))
_H2, _A2 = _FH - _H1, _FA - _A1
_HALF = [(x, y) for x in range(3) for y in range(3)]


def _events() -> tuple[np.ndarray, dict[str, slice | int]]:
    ev = [(ym._HTFT == k) for k in range(9)]
    for h, a in ((_H1, _A1), (_H2, _A2)):
        ev += [(h == x) & (a == y) for x, y in _HALF]
        ev.append(~((h <= 2) & (a <= 2)))
    ev.append((_H1 > 0) & (_A1 > 0) & (_H2 > 0) & (_A2 > 0))
    ev.append((_FH + _FA) >= 6)
    return np.stack(ev) & ym._VALID, {"iyms": slice(0, 9), "iy_skor": slice(9, 19), "2y_skor": slice(19, 29),
                                      "iki_yari_kg": 29, "5.5_ust": 30}


EVENTS, SLICES = _events()
MARKET_NAMES = {"iyms": "İY/MS (9)", "iy_skor": "İY skoru (0-0..2-2 + diğer)", "2y_skor": "2. yarı skoru",
                "iki_yari_kg": "İki yarıda KG Var", "5.5_ust": "5.5 Üst"}


def load(path: Path | None = None) -> pd.DataFrame:
    cols = ["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "HTHome", "HTAway",
            "PSHome", "PSDraw", "PSAway", "PSOver25", "PSUnder25"]
    df = pd.read_csv(path or ROOT / "data" / "matches.csv", usecols=cols, low_memory=False)
    df["MatchDate"] = pd.to_datetime(df["MatchDate"], errors="coerce")
    ft, ht = ["FTHome", "FTAway"], ["HTHome", "HTAway"]
    df[ft + ht] = df[ft + ht].apply(pd.to_numeric, errors="coerce")
    valid = df.MatchDate.notna() & valid_half_score_rows(df[ft], df[ht])
    df = df.loc[valid].copy()
    for c in ft + ht:
        df[c] = df[c].astype(int)
    df["season"] = df.MatchDate.dt.year - (df.MatchDate.dt.month < 7)
    return df.sort_values("MatchDate").reset_index(drop=True)


def priced_grids(df: pd.DataFrame, *, use_live_calibration: bool = False) -> tuple[pd.DataFrame, np.ndarray]:
    """Geçmiş testte tüm sezonlarda öğrenilmiş KG ve MS kalibrasyonu kullanılmaz."""
    calibration = BTTS_CALIBRATION if use_live_calibration else None
    ms_calibration = MS_CALIBRATION if use_live_calibration else None
    t = df[df.PSHome.notna() & df.PSOver25.notna()]
    p = devig_power_batch(t[["PSHome", "PSDraw", "PSAway"]].to_numpy(float))
    o = devig_power_batch(t[["PSOver25", "PSUnder25"]].to_numpy(float))[:, 0]
    ok = np.isfinite(p).all(axis=1) & np.isfinite(o)
    t, p, o = t[ok], p[ok], o[ok]
    if t.empty:
        return t.reset_index(drop=True), np.empty((0, N, N))
    grids = np.concatenate([score_grid_from_market(p[i:i + 4000], o[i:i + 4000], btts_calibration=calibration,
                                                   ms_calibration=ms_calibration)
                            for i in range(0, len(t), 4000)])
    return t.reset_index(drop=True), grids


def outcomes(d: pd.DataFrame) -> dict[str, np.ndarray]:
    fh, fa, hh, ha = (d[c].to_numpy() for c in ("FTHome", "FTAway", "HTHome", "HTAway"))
    h2, a2 = fh - hh, fa - ha

    def cls(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        return np.where((x <= 2) & (y <= 2), x * 3 + y, 9)

    return {"iyms": (1 - np.sign(hh - ha)) * 3 + (1 - np.sign(fh - fa)), "iy_skor": cls(hh, ha),
            "2y_skor": cls(h2, a2), "iki_yari_kg": ((hh > 0) & (ha > 0) & (h2 > 0) & (a2 > 0)).astype(int),
            "5.5_ust": ((fh + fa) >= 6).astype(int)}


def losses(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    if p.ndim == 1:
        p = np.clip(p, 1e-12, 1 - 1e-12)
        return -(y * np.log(p) + (1 - y) * np.log(1 - p))
    p = p / p.sum(axis=1, keepdims=True)
    return -np.log(np.clip(p[np.arange(len(y)), y], 1e-12, None))


def predict_events(grids: np.ndarray, divisions: np.ndarray, table_for) -> np.ndarray:
    out = np.zeros((len(grids), EVENTS.shape[0]))
    for lg in np.unique(divisions):
        idx = np.where(divisions == lg)[0]
        cell = np.einsum("ehaxy,haxy->eha", EVENTS, table_for(lg))
        out[idx] = np.einsum("nha,eha->ne", grids[idx], cell)
    return out


def old_engine_events(grids: np.ndarray, divisions: np.ndarray) -> np.ndarray:
    """Eski motor (yuksek_oran_modeli.predict_markets ile aynı ortak dağılım) — yalnız kıyas için."""
    from quantfoot.markets import yuksek_oran_modeli as old

    prm = old.load_params()
    hp, shares = prm.get("hiperparametre", {}), prm.get("lig_iy_payi", {})
    gsm = prm["durum_carpani"]
    mh, ma = np.asarray(gsm["ev"], float), np.asarray(gsm["dep"], float)
    x1, y1, x2, y2 = np.indices((N,) * 4)
    st = np.where(x1 > y1, 0, np.where(x1 == y1, 1, 2))
    en = np.sign(x1 + x2 - y1 - y2)
    lab = (st * 3 + (1 - en)).astype(int)
    fh, fa = x1 + x2, y1 + y2
    ev = [lab == k for k in range(9)]
    for h, a in ((x1, y1), (x2, y2)):
        ev += [(h == x) & (a == y) for x, y in _HALF]
        ev.append(~((h <= 2) & (a <= 2)))
    ev += [(x1 > 0) & (y1 > 0) & (x2 > 0) & (y2 > 0), (fh + fa) >= 6]
    ev = np.stack(ev)
    lam, mu = (grids * ym._H).sum(axis=(1, 2)), (grids * ym._A).sum(axis=(1, 2))
    out = np.zeros((len(grids), ev.shape[0]))
    for i, (l_, m_, dv) in enumerate(zip(lam, mu, divisions)):
        s = shares.get(dv, shares.get("_genel", old.DEFAULT_FIRST_HALF_SHARE))
        m1 = old.dc_matrix([l_ * s], [m_ * s], hp.get("rho_iy", 0.0))[0]
        m2 = old.dc_matrix(l_ * (1 - s) * mh, m_ * (1 - s) * ma, hp.get("rho_2y", 0.0))
        j = m1[:, :, None, None] * m2[st, x2, y2]
        b = int(old.fav_bucket(np.array([j[en > 0].sum()]), np.array([j[en < 0].sum()]))[0])
        j = j * np.asarray(prm["kalibrasyon"]["htft"][str(b)], float)[lab]
        j /= j.sum()
        out[i] = (ev * j).reshape(ev.shape[0], -1).sum(axis=1)
    return out


def fit_upto(df: pd.DataFrame, priced: pd.DataFrame, grids: np.ndarray, season: int) -> ym.YariParams:
    h = df[df.season < season]
    pm = (priced.season < season).to_numpy()
    return ym.fit_params(h.FTHome.values, h.FTAway.values, h.HTHome.values, h.HTAway.values, h.season.values,
                         h.Division.values, grids=grids[pm] if pm.any() else None,
                         grid_ft_home=priced.FTHome.values[pm], grid_ft_away=priced.FTAway.values[pm])


def bootstrap_diff(a: np.ndarray, b: np.ndarray, reps: int = 1000, seed: int = 7) -> tuple[float, float, float]:
    d = a - b
    rng = np.random.default_rng(seed)
    means = np.array([d[rng.integers(0, len(d), len(d))].mean() for _ in range(reps)])
    return float(d.mean()), float(np.quantile(means, 0.025)), float(np.quantile(means, 0.975))


def run(first_test: int = 2020, eski: bool = False) -> dict:
    df = load()
    priced, grids = priced_grids(df)
    preds: dict[str, list[np.ndarray]] = {"bagimsiz": [], "yari_motoru": []}
    if eski:
        preds["eski_motor"] = []
    tests = []
    for season in sorted(s for s in priced.season.unique() if s >= first_test):
        prm = fit_upto(df, priced, grids, season)
        m = (priced.season == season).to_numpy()
        te = priced[m]
        g0 = grids[m]
        gc = ym.apply_score_factors(g0, prm.score_factors)
        indep = ym.binomial_table(prm.recent_share)
        div = te.Division.to_numpy().astype(str)
        preds["bagimsiz"].append(predict_events(g0, div, lambda lg: indep))
        tables: dict[str, np.ndarray] = {}
        preds["yari_motoru"].append(predict_events(gc, div, lambda lg: tables.setdefault(lg, prm.table(lg))))
        if eski:
            preds["eski_motor"].append(old_engine_events(g0, div))
        tests.append(te)
        print(f"{season}/{season + 1 - 2000:02d}: {len(te)} maç", flush=True)
    if not tests:
        return {"maç": 0, "sezonlar": [], "pazarlar": {}, "durum": "uygun_test_verisi_yok"}
    te = pd.concat(tests)
    y = outcomes(te)
    P = {k: np.concatenate(v) for k, v in preds.items()}
    report: dict = {"maç": int(len(te)), "sezonlar": sorted(int(s) for s in te.season.unique()),
                    "gol_tablosu_kalibrasyonu": "canli_kg_katsayisi_kullanilmadi", "pazarlar": {}}
    for key, sl in SLICES.items():
        L = {k: losses(p[:, sl], y[key]) for k, p in P.items()}
        row = {"ad": MARKET_NAMES[key], "log_loss": {k: round(float(v.mean()), 5) for k, v in L.items()}}
        row["yari_motoru_eksi_bagimsiz"] = [round(x, 5) for x in bootstrap_diff(L["yari_motoru"], L["bagimsiz"])]
        if eski:
            row["yari_motoru_eksi_eski"] = [round(x, 5) for x in bootstrap_diff(L["yari_motoru"], L["eski_motor"])]
        p = P["yari_motoru"][:, sl]
        if p.ndim == 1:
            row["ortalama"] = {"tahmin": round(float(p.mean()), 4), "gercek": round(float(y[key].mean()), 4)}
            bins = pd.qcut(p, 5, labels=False, duplicates="drop")
            row["kalibrasyon_5_dilim"] = [
                {"tahmin": round(float(p[bins == b].mean()), 4), "gercek": round(float(y[key][bins == b].mean()), 4),
                 "n": int((bins == b).sum())} for b in np.unique(bins)]
        else:
            labels = ([f"İY/MS {x}" for x in ym.HTFT_LABELS] if key == "iyms"
                      else [f"{x}-{z}" for x, z in _HALF] + ["Diğer"])
            row["hucreler"] = {lab: {"tahmin": round(float(p[:, i].mean()), 4),
                                     "gercek": round(float((y[key] == i).mean()), 4),
                                     **({"bagimsiz": round(float(P["bagimsiz"][:, sl][:, i].mean()), 4)}
                                        if key == "iyms" else {})}
                               for i, lab in enumerate(labels)}
        report["pazarlar"][key] = row
    # geri dönüşler favori bandına göre
    p1 = te.PSHome.to_numpy(float)
    pr = devig_power_batch(te[["PSHome", "PSDraw", "PSAway"]].to_numpy(float))
    d = pr[:, 0] - pr[:, 2]
    rev = []
    for name, col, sign in (("2/1 (ev favori)", 6, 1), ("1/2 (dep favori)", 2, -1)):
        for lo, hi in ((0.0, 0.2), (0.2, 0.4), (0.4, 1.0)):
            s = (sign * d >= lo) & (sign * d < hi)
            rev.append({"secim": name, "favori_farki": f"{lo:.1f}-{hi:.1f}", "n": int(s.sum()),
                        "yari_motoru": round(float(P["yari_motoru"][s, col].mean()), 4),
                        "bagimsiz": round(float(P["bagimsiz"][s, col].mean()), 4),
                        "gercek": round(float((y["iyms"][s] == col).mean()), 4)})
    report["geri_donus_bantlari"] = rev
    del p1
    return report


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fit", action="store_true", help="tüm veriyle canlı parametre dosyasını yaz")
    ap.add_argument("--eski-motor", action="store_true")
    ap.add_argument("--ilk-test", type=int, default=2020)
    args = ap.parse_args(argv)
    if args.fit:
        df = load()
        priced, grids = priced_grids(df, use_live_calibration=True)
        prm = fit_upto(df, priced, grids, int(df.season.max()) + 1)
        out = {"aciklama": "Yarı Motoru parametreleri; scripts/yari_motoru_backtest.py --fit ile tüm veriden.",
               "veri_son_tarih": str(df.MatchDate.max().date()), "mac": int(len(df)),
               "pinnacle_fiyatli_mac": int(len(priced)), **prm.to_json()}
        ym.PARAMS_PATH.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        print(f"yazıldı: {ym.PARAMS_PATH.relative_to(ROOT)}")
        return 0
    report = run(args.ilk_test, args.eski_motor)
    path = ROOT / "reports" / "research" / "yari_motoru.json"
    path.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for key, row in report["pazarlar"].items():
        print(row["ad"], row["log_loss"], "fark", row["yari_motoru_eksi_bagimsiz"], row.get("yari_motoru_eksi_eski", ""))
    print(f"yazıldı: {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
