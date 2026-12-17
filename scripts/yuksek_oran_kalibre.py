#!/usr/bin/env python3
"""İlk Motor İY/MS tohumunun parametre dosyasını (``data/calibration/yuksek_oran_kalibrasyon.json``) yeniden kurar.

Aralık 2026'dan beri İlk Motor İY/MS'i Yarı Motoru'ndan okur (``predictor._half_markets_from_grid``); bu betik ve
tohum yalnız araştırma/kıyas için duruyor. Aşağıdaki açıklama eski yolu anlatır.

Eski İlk Motor (``predictor._ht_ft_from_matrix``) İY/MS hücrelerini ``markets/yuksek_oran_modeli`` tohumundan başlatıp
yayımlanan İY ve MS marjinallerine oturtur. Tohumun parametreleri: lig İY gol payı, devre arası durum çarpanları
(öndeki/eşit/geride takımın 2Y gol hızı), yarı ömür, piyasa ağırlığı ve İY/MS hücre kalibrasyonu.

Sızıntısız: takım oranları her hafta yalnız önceki maçlarla, kalibrasyon her ay yalnız önceki ayların örneklem dışı
tahminleriyle kurulur. Hiperparametre doğrulama döneminde seçilir; test döneminde ölçülür. Parametre dosyası yalnız
``--yayimla`` verilirse ve testte yeni model piyasa türevini İY/MS log-loss'ta geçerse yazılır.

    python scripts/yuksek_oran_kalibre.py                 # ölç -> reports/research/yuksek_oran_kalibre.{json,md}
    python scripts/yuksek_oran_kalibre.py --yayimla       # ölç; koşul sağlanırsa parametre dosyasını yaz
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation import yuksek_oran_backtest as bt  # noqa: E402
from quantfoot.markets import yuksek_oran_modeli as ym  # noqa: E402

FT_LABELS = [f"{h}-{a}" for h, a in ym.FT_SCORES] + ["diğer"]
HT_LABELS = [f"{h}-{a}" for h, a in ym.HT_SCORES] + ["diğer"]


def _aralik(df: pd.DataFrame, a: str, b: str | None = None) -> np.ndarray:
    m = (df.MatchDate >= a).to_numpy().copy()
    if b:
        m &= (df.MatchDate < b).to_numpy()
    return m


def _amac(f: pd.DataFrame, y: dict, maske: np.ndarray, cfg: bt.ProbConfig) -> tuple[float, dict]:
    mh, ma, _ = bt.game_state_multipliers(f, cfg)
    v = f[maske].reset_index(drop=True)
    yy = {k: a[maske] for k, a in y.items()}
    ht = yy["ht_ok"]
    r = bt.raw_probs(v, cfg, "sonra", (mh[maske], ma[maske]), ft_from_halves=True)
    parca = {"skor": bt.multi_metrics(r["ft"], yy["ft"])["logloss"],
             "iyms": bt.multi_metrics(r["htft"][ht], yy["htft"][ht])["logloss"],
             "iy_skor": bt.multi_metrics(r["ht"][ht], yy["ht"][ht])["logloss"],
             "kg2": bt.binary_metrics(r["kg2"][ht], yy["kg2"][ht])["logloss"]}
    return sum(parca.values()), parca


def _blok(tahmin: dict[str, np.ndarray], y: np.ndarray) -> dict:
    out = {}
    for k, p in tahmin.items():
        met = bt.multi_metrics(p, y) if p.ndim == 2 else bt.binary_metrics(p, y)
        met["ece"] = bt.ece(p, y)
        out[k] = {m: round(float(v), 5) for m, v in met.items() if isinstance(v, (int, float))}
    if "sonra" in tahmin and "piyasa" in tahmin:
        out["sonra_eksi_piyasa"] = bt.paired_delta(bt.per_row_ll(tahmin["piyasa"], y), bt.per_row_ll(tahmin["sonra"], y))
    return out


def olc(args: argparse.Namespace) -> tuple[dict, dict]:
    df = bt.load_matches()
    feats = {}
    for hl in (float(x) for x in args.yari_omurler.split(",")):
        print(f"özellikler: yarı ömür {hl:.0f} gün", flush=True)
        feats[hl] = bt.add_market_lambdas(bt.build_features(df, bt.FeatureConfig(half_life=hl)))
    hl_skor = {}
    for hl, f in feats.items():
        m = _aralik(f, args.dogrulama, args.test) & f.lam_m.notna().to_numpy()
        v = f[m].reset_index(drop=True)
        hl_skor[hl] = bt.multi_metrics(bt.raw_probs(v, bt.ProbConfig(), "once")["ft"], bt.outcomes(v)["ft"])["logloss"]
    en_hl = min(hl_skor, key=hl_skor.get)
    f = feats[en_hl]
    f = f[f.lam_p.notna() | f.lam_m.notna()].reset_index(drop=True)
    y = bt.outcomes(f)
    vm = _aralik(f, args.dogrulama, args.test) & f.lam_m.notna().to_numpy() & f.lam_p.notna().to_numpy()
    en_cfg, en_amac, izgara = None, 1e9, []
    for w, g, r1, r2 in itertools.product((0.8, 0.9, 1.0), (0.0, 0.25), (0.0, -0.05), (0.0, -0.05)):
        cfg = bt.ProbConfig(w_market=w, gamma_team=g, rho_iy=r1, rho_2y=r2, rho_ms=0.0)
        amac, parca = _amac(f, y, vm, cfg)
        izgara.append({"w_market": w, "gamma_team": g, "rho_iy": r1, "rho_2y": r2, **parca, "toplam": round(amac, 5)})
        if amac < en_amac:
            en_cfg, en_amac = cfg, amac
    mh, ma, gs_son = bt.game_state_multipliers(f, en_cfg)
    ham = bt.raw_probs(f, en_cfg, "sonra", (mh, ma), ft_from_halves=True)
    kal, kal_son = bt.walk_forward_calibrate(f, ham, y, args.kalibrasyon)
    test = _aralik(f, args.test) & f.lam_m.notna().to_numpy() & f.lam_p.notna().to_numpy()
    tf = f[test].reset_index(drop=True)
    yt = {k: a[test] for k, a in y.items()}
    ht = yt["ht_ok"]
    varyant = {"once": bt.raw_probs(tf, en_cfg, "once"), "piyasa": bt.raw_probs(tf, en_cfg, "piyasa"),
               "sonra": {k: v[test] for k, v in kal.items()}}
    pazar = {"İY/MS": _blok({k: d["htft"][ht] for k, d in varyant.items()}, yt["htft"][ht]),
             "Kesin skor": _blok({k: d["ft"] for k, d in varyant.items()}, yt["ft"]),
             "İY skoru": _blok({k: d["ht"][ht] for k, d in varyant.items()}, yt["ht"][ht]),
             "2Y KG Var": _blok({k: d["kg2"][ht] for k, d in varyant.items()}, yt["kg2"][ht])}
    son = f.sort_values("MatchDate").groupby("Division").tail(1)
    paylar = {r.Division: round(float(r.s_lig), 4) for r in son.itertuples() if np.isfinite(r.s_lig)}
    paylar["_genel"] = round(float(np.nanmedian(list(paylar.values()))), 4) if paylar else ym.DEFAULT_FIRST_HALF_SHARE
    parametre = {
        "olusturma": str(date.today()), "kaynak": "scripts/yuksek_oran_kalibre.py",
        "veri": f"{df.MatchDate.min().date()} – {df.MatchDate.max().date()} (2020+ veri kesimi sonrası)",
        "not": "İlk Motor İY/MS tohumu; marjinaller yayımlanan İY ve MS olasılıklarına oturtulur.",
        "hiperparametre": {"half_life": en_hl, "w_market": en_cfg.w_market, "gamma_team": en_cfg.gamma_team,
                           "rho_iy": en_cfg.rho_iy, "rho_2y": en_cfg.rho_2y},
        "durum_carpani": {"ev": gs_son.get("ev", [1, 1, 1]), "dep": gs_son.get("dep", [1, 1, 1])},
        "kalibrasyon": kal_son, "lig_iy_payi": paylar,
    }
    sonuc = {"tarih": str(date.today()), "dogrulama": [args.dogrulama, args.test], "test_baslangic": args.test,
             "test_n": int(test.sum()), "yari_omur_secimi": {str(k): round(v, 5) for k, v in hl_skor.items()},
             "izgara": izgara, "secilen": parametre["hiperparametre"], "durum_carpani": parametre["durum_carpani"],
             "pazarlar": pazar}
    return sonuc, parametre


def rapor(s: dict, yazildi: bool) -> str:
    L = [f"# İlk Motor İY/MS tohumu: yeniden kalibrasyon ({s['tarih']})", "",
         f"- Doğrulama {s['dogrulama'][0]} – {s['dogrulama'][1]}, test {s['test_baslangic']} sonrası ({s['test_n']} maç).",
         f"- Seçilen: {s['secilen']}",
         f"- Durum çarpanları (2Y gol; ev önde / eşit / geride): ev {s['durum_carpani']['ev']}, dep {s['durum_carpani']['dep']}",
         "- once = takım oranı, sabit İY payı; piyasa = 1X2 + 2,5 fiyatından λ ile aynı taban; sonra = yeni model "
         "(aylık sızıntısız kalibrasyonlu).",
         f"- Parametre dosyası {'yazıldı' if yazildi else 'yazılmadı'}.", "",
         "| Pazar | n | log-loss önce | piyasa | sonra | ECE piyasa → sonra | sonra − piyasa (t) |",
         "|---|---:|---:|---:|---:|---|---|"]
    for ad, m in s["pazarlar"].items():
        d = m.get("sonra_eksi_piyasa", {})
        L.append(f"| {ad} | {m['sonra']['n']:.0f} | {m['once']['logloss']:.4f} | {m['piyasa']['logloss']:.4f} | "
                 f"{m['sonra']['logloss']:.4f} | {m['piyasa']['ece']:.4f} → {m['sonra']['ece']:.4f} | "
                 f"{d.get('fark', float('nan')):+.4f} ({d.get('t', '—')}) |")
    L += ["", "ROI ölçülemez: arşivde İY/MS, skor ve 2Y KG fiyatı yok."]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--yari-omurler", default="120,240,400")
    ap.add_argument("--dogrulama", default="2022-07-01")
    ap.add_argument("--test", default="2024-07-01")
    ap.add_argument("--kalibrasyon", default="2021-07-01", help="aylık kalibrasyonun başlangıcı")
    ap.add_argument("--yayimla", action="store_true")
    args = ap.parse_args(argv)
    s, prm = olc(args)
    iyms = s["pazarlar"]["İY/MS"]
    yaz = args.yayimla and iyms["sonra"]["logloss"] < iyms["piyasa"]["logloss"]
    if yaz:
        ym.PARAMS_PATH.write_text(json.dumps(prm, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    out = ROOT / "reports" / "research"
    out.mkdir(parents=True, exist_ok=True)
    (out / "yuksek_oran_kalibre.json").write_text(json.dumps({**s, "parametre_yazildi": bool(yaz)}, ensure_ascii=False,
                                                             indent=1), encoding="utf-8")
    md = rapor(s, bool(yaz))
    (out / "yuksek_oran_kalibre.md").write_text(md, encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
