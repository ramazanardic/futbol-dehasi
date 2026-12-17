#!/usr/bin/env python3
"""İY/MS ve yarı pazarlarında eski yolların Yarı Motoru'na karşı sızıntısız ileri-yürüyen kıyası.

Aralık 2026'ya kadar aynı maçın İY/MS'i ve yarı pazarları beş ayrı yoldan hesaplanıyordu (denetim K2, Y5-Y8):

* ``predictor_eski``: İlk Motor / panel. İY 1X2 sabit 0.44 paylı bağımsız Poisson (xg_dixon_coles first_half),
  İY/MS ``yuksek_oran_modeli`` tohumu + bu satırlara ve MS 1X2'ye IPF.
* ``omni_eski``: market_book / CLI. Elle konmuş oyun durumu çarpanları (GAME_STATE_MULTS) + COM-Poisson yarılar.
* ``halves_btts_eski``: value.py iki yarı KG taraması (Gamma-Poisson kareleme).
* ``kapanis_site_eski``: panel Kapanış köprüsü; tam maç 3.5 / 4.5 / 5.5 Üst skor çarpanı uygulanmamış tablodan.

Hepsi aynı Pinnacle fiyatlı skor tablosuyla (Kapanış Motoru, PS* fiyatı) ve aynı maçlarda ölçülür; böylece fark
yalnız yarı motorundan gelir. Yarı Motoru her test sezonu için yalnız önceki sezonlarla kurulur
(``yari_motoru_backtest.fit_upto``). Eski yolların sabitleri tüm veriden ayarlanmıştı (test dönemini görmüş), yani
kıyas eski yolların lehine.

Eski kod ``--eski-ref`` commit'inden okunur (varsayılan: birleştirmeden önceki main, 77a41e9).

    python scripts/iyms_motor_kiyasi.py     # -> reports/research/iyms_tek_motor.json
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import yari_motoru_backtest as yb  # noqa: E402
from quantfoot.markets import yuksek_oran_modeli as yom  # noqa: E402
from quantfoot.markets.halves_btts import compute_halves_btts, half_model_params  # noqa: E402
from quantfoot.models import yari_motoru as ym  # noqa: E402
from quantfoot.models.xg_dixon_coles import derive_markets_from_matrix  # noqa: E402

OUT = ROOT / "reports" / "research" / "iyms_tek_motor.json"
N = ym.N
_HALF = [(x, y) for x in range(3) for y in range(3)]


def _old_module(ref: str, path: str, name: str):
    src = subprocess.run(["git", "-C", str(ROOT), "show", f"{ref}:{path}"], check=True, capture_output=True,
                         text=True).stdout
    tmp = Path(tempfile.mkdtemp()) / f"{name}.py"
    tmp.write_text(src, encoding="utf-8")
    spec = importlib.util.spec_from_file_location(name, tmp)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def _quarter_events(j: np.ndarray) -> dict[str, np.ndarray]:
    """J[h1, a1, h2, a2] -> İY/MS (9), İY 1X2 (3), İY skoru (10), İY 0.5 Üst, iki yarıda KG."""
    j = j / j.sum()
    h1, a1, h2, a2 = np.indices(j.shape)
    ht, ft = np.sign(h1 - a1), np.sign(h1 + h2 - a1 - a2)
    lab = (1 - ht) * 3 + (1 - ft)
    ht_cls = np.where((h1 <= 2) & (a1 <= 2), h1 * 3 + a1, 9)
    return {
        "iyms": np.bincount(lab.ravel(), j.ravel(), minlength=9),
        "iy_1x2": np.bincount((1 - ht).ravel(), j.ravel(), minlength=3),
        "iy_skor": np.bincount(ht_cls.ravel(), j.ravel(), minlength=10),
        "iy_05_ust": float(j[(h1 + a1) > 0].sum()),
        "iki_yari_kg": float(j[(h1 > 0) & (a1 > 0) & (h2 > 0) & (a2 > 0)].sum()),
    }


def _qj(grid: np.ndarray, table: np.ndarray) -> np.ndarray:
    j = ym.joint(grid, table) * ym._VALID
    out = np.zeros((N, N, N, N))
    v = ym._VALID
    np.add.at(out, (ym._H1[v], ym._A1[v], ym._H2[v], ym._A2[v]), j[v])
    return out


def _predictor_old(grid: np.ndarray, division: str) -> dict[str, np.ndarray | float]:
    """Eski predictor yolu (predictor._ht_ft_from_matrix + xg_dixon_coles first_half), 77a41e9 ile aynı."""
    lam, mu = float((grid * ym._H).sum()), float((grid * ym._A).sum())
    fh = derive_markets_from_matrix(grid.tolist(), lam, mu)["first_half"]
    rows = np.array([fh["1x2"][k] for k in ("home", "draw", "away")])
    cols = np.array([grid[ym._PART[k]].sum() for k in range(3)])
    seed = yom.predict_markets(lam, mu, division=division or None)["İY/MS"]
    cells = np.array([seed[f"İY/MS {lab}"] for lab in yom.HTFT_LABELS]).reshape(3, 3)
    for _ in range(500):
        cells *= (rows / cells.sum(axis=1))[:, None]
        cells *= cols / cells.sum(axis=0)
        if np.abs(cells.sum(axis=1) - rows).max() < 1e-10:
            break
    return {"iyms": cells.ravel(), "iy_1x2": rows, "iy_05_ust": float(fh["over_0_5"])}


def _losses(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    return yb.losses(np.asarray(p, float), y)


def run(ref: str) -> dict:
    omni_old = _old_module(ref, "src/quantfoot/markets/omni_markets.py", "omni_eski")
    df = yb.load()
    priced, grids = yb.priced_grids(df)
    rows: dict[str, dict[str, list]] = {}
    tests = []

    def put(path: str, key: str, val) -> None:
        rows.setdefault(path, {}).setdefault(key, []).append(val)

    for season in sorted(s for s in priced.season.unique() if s >= 2020):
        prm = yb.fit_upto(df, priced, grids, season)
        m = (priced.season == season).to_numpy()
        te, g0 = priced[m], grids[m]
        gc = ym.apply_score_factors(g0, prm.score_factors)
        tables: dict[str, np.ndarray] = {}
        for i, (dv, raw, fac) in enumerate(zip(te.Division.astype(str), g0, gc)):
            tab = tables.setdefault(dv, prm.table(dv))
            for k, v in _quarter_events(_qj(fac, tab)).items():
                put("yari_motoru", k, v)
            for line in (3.5, 4.5, 5.5):
                put("yari_motoru", f"{line}_ust", float(fac[ym._TOT > line].sum()))
                put("kapanis_site_eski", f"{line}_ust", float(raw[ym._TOT > line].sum()))
            for k, v in _predictor_old(raw, dv).items():
                put("predictor_eski", k, v)
            ob = omni_old.compute_omni_markets(float((raw * ym._H).sum()), float((raw * ym._A).sum()),
                                               league=dv.lower(), ft_matrix=raw)
            for k, v in _quarter_events(ob.joint).items():
                put("omni_eski", k, v)
            lam, mu = float((raw * ym._H).sum()), float((raw * ym._A).sum())
            a1, kappa, h_alpha, f1, f2 = half_model_params(dv.lower())
            hb = compute_halves_btts(lam, mu, first_half_share=a1, match_kappa=kappa, half_alpha=h_alpha,
                                     fgm_1h=f1, fgm_2h=f2)
            put("halves_btts_eski", "iki_yari_kg", hb.p_both_halves_kg)
        tests.append(te)
        print(f"{season}/{season + 1 - 2000:02d}: {len(te)} maç", flush=True)

    import pandas as pd

    te = pd.concat(tests)
    fh, fa, hh, ha = (te[c].to_numpy() for c in ("FTHome", "FTAway", "HTHome", "HTAway"))
    h2, a2 = fh - hh, fa - ha
    y = {"iyms": (1 - np.sign(hh - ha)) * 3 + (1 - np.sign(fh - fa)), "iy_1x2": 1 - np.sign(hh - ha),
         "iy_skor": np.where((hh <= 2) & (ha <= 2), hh * 3 + ha, 9), "iy_05_ust": ((hh + ha) > 0).astype(int),
         "iki_yari_kg": ((hh > 0) & (ha > 0) & (h2 > 0) & (a2 > 0)).astype(int)}
    for line in (3.5, 4.5, 5.5):
        y[f"{line}_ust"] = ((fh + fa) > line).astype(int)
    P = {path: {k: np.asarray(v, float) for k, v in d.items()} for path, d in rows.items()}
    report: dict = {"mac": int(len(te)), "sezonlar": sorted(int(s) for s in te.season.unique()), "eski_ref": ref,
                    "pazarlar": {}}
    for key, yy in y.items():
        L = {path: _losses(d[key], yy) for path, d in P.items() if key in d}
        row: dict = {"log_loss": {k: round(float(v.mean()), 5) for k, v in L.items()}}
        for path in L:
            if path != "yari_motoru":
                row[f"yari_eksi_{path}"] = [round(x, 5) for x in yb.bootstrap_diff(L["yari_motoru"], L[path])]
        if key == "iyms":
            row["hucreler"] = {lab: {"gercek": round(float((yy == i).mean()), 4),
                                     **{path: round(float(P[path][key][:, i].mean()), 4) for path in L}}
                               for i, lab in enumerate(ym.HTFT_LABELS)}
        report["pazarlar"][key] = row
    # aynı tabloda 2/1 ve 1/2: yolların göreli farkı (maç başına ortalama mutlak, Yarı Motoru'na göre)
    rel = {}
    for path in ("predictor_eski", "omni_eski"):
        for lab, i in (("2/1", 6), ("1/2", 2)):
            a, b = P[path]["iyms"][:, i], P["yari_motoru"]["iyms"][:, i]
            rel[f"{path} {lab}"] = round(float(np.mean(np.abs(a / b - 1.0))), 4)
    report["goreli_fark_ortalama"] = rel
    return report


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--eski-ref", default="77a41e9")
    args = ap.parse_args(argv)
    report = run(args.eski_ref)
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for key, row in report["pazarlar"].items():
        print(key, row["log_loss"], {k: v for k, v in row.items() if k.startswith("yari_eksi")})
    print(report["goreli_fark_ortalama"])
    print(f"yazıldı: {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
