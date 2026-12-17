"""Model vs keskin piyasa kıyası: kronolojik walk-forward 1X2 tahminleri Pinnacle kapanışına karşı.

Her lig için temel modeller (Dixon-Coles, Bivariate Poisson, GAS-Poisson, Pi-Ratings) ve iki topluluk
(sabit öncül ağırlıklı log-havuzu, yalnız geçmiş OOS artıklarından öğrenilen log-havuzu) değerlendirme
döneminin her maçını, o maçtan önceki verilerle tahmin eder (sıfır sızıntı). Kıyas ölçütü, marjı Power
yöntemiyle arındırılmış Pinnacle kapanış olasılığıdır: kamuya açık en keskin fiyat.

Çıktılar:
  * RPS / log-loss / Brier / isabet, lig ve toplam bazında
  * model - piyasa RPS farkı, maç düzeyinde eşleştirilmiş bootstrap %95 aralığı
  * havuzlama testi (quantfoot.evaluation.market_benchmark.pooling_test): p ~ piyasa^(1-w) * model^w;
    w > 0 ve aralığı 0'ı dışlıyorsa model, kapanış fiyatının içermediği bilgi taşıyor demektir.

Kullanım:
  PYTHONPATH=src python3 scripts/model_piyasa_karsilastirma.py                 # varsayılan: 22 lig, 2023/24-2024/25
  PYTHONPATH=src python3 scripts/model_piyasa_karsilastirma.py --leagues E0 SP1 --eval-start 2024-07-01
"""

from __future__ import annotations

import argparse
import dataclasses
from concurrent.futures import ProcessPoolExecutor
import multiprocessing
import datetime as dt
import json
import math
import os
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation.market_benchmark import bh_adjust, log_pool, pooling_test  # noqa: E402
from quantfoot.evaluation.walk_forward import (  # noqa: E402
    _collect_oos_predictions,
    _shrink_weights,
    prior_weights,
)
from quantfoot.markets.devig import devig_batch  # noqa: E402
from quantfoot.config import DEFAULT_CONFIG  # noqa: E402
from quantfoot.models.market_ratings import attach_market_rates, implied_goal_rates  # noqa: E402
from quantfoot.models.probability_fusion import fit_log_pool_weights, log_opinion_pool  # noqa: E402
from quantfoot.models.xg_dixon_coles import MatchObservation  # noqa: E402

DEFAULT_LEAGUES = ("E0", "E1", "E2", "E3", "EC", "SC0", "SC1", "D1", "D2", "SP1", "SP2", "I1", "I2", "F1", "F2",
                   "N1", "B1", "P1", "T1", "G1", "SC2", "SC3")
LEAGUE_NAMES = {
    "E0": "Premier League", "E1": "Championship", "E2": "League One", "E3": "League Two", "EC": "National League",
    "SC0": "Scottish Prem.", "SC1": "Scottish Champ.", "SC2": "Scottish L1", "SC3": "Scottish L2",
    "D1": "Bundesliga", "D2": "2. Bundesliga", "SP1": "La Liga", "SP2": "Segunda", "I1": "Serie A", "I2": "Serie B",
    "F1": "Ligue 1", "F2": "Ligue 2", "N1": "Eredivisie", "B1": "Pro League", "P1": "Primeira Liga",
    "T1": "Süper Lig", "G1": "Super League GR",
}
MODEL_LABELS = {
    "dixon_coles": "Dixon-Coles (hibrit)", "bivariate_poisson": "Bivariate Poisson", "gas_poisson": "GAS-Poisson",
    "pi_ratings": "Pi-Ratings", "market_ratings": "Piyasa-türevli reyting", "ensemble_prior": "Topluluk (öncül ağırlık)",
    "ensemble_learned": "Topluluk (öğrenilen ağırlık)", "market": "Pinnacle kapanış",
}
OUT_DIR = ROOT / "reports" / "research"
CAL = DEFAULT_CONFIG.calibration


# ---------------------------------------------------------------- scoring (vectorised, per match)
def rps_rows(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    onehot = np.eye(3)[y]
    cum = np.cumsum(p, axis=1)[:, :2] - np.cumsum(onehot, axis=1)[:, :2]
    return (cum ** 2).sum(axis=1) / 2.0


def logloss_rows(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    return -np.log(np.clip(p[np.arange(len(y)), y], 1e-12, 1.0))


def brier_rows(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    return ((p - np.eye(3)[y]) ** 2).sum(axis=1)


def paired_ci(diff: np.ndarray, n_boot: int = 2000, seed: int = 3) -> tuple[float, float, float]:
    rng = np.random.default_rng(seed)
    boots = diff[rng.integers(0, len(diff), (n_boot, len(diff)))].mean(axis=1)
    return float(diff.mean()), float(np.quantile(boots, 0.025)), float(np.quantile(boots, 0.975))


def summarize(p: np.ndarray, y: np.ndarray) -> dict[str, float]:
    return {"rps": float(rps_rows(p, y).mean()), "log_loss": float(logloss_rows(p, y).mean()),
            "brier": float(brier_rows(p, y).mean()), "accuracy": float((p.argmax(axis=1) == y).mean())}


# ---------------------------------------------------------------- data
def load_league(df: pd.DataFrame, league: str, history_start: str, eval_start: str, eval_end: str,
                use_market: bool = True):
    d = df[(df.Division == league) & (df.MatchDate >= history_start) & (df.MatchDate < eval_end)]
    d = d.dropna(subset=["FTHome", "FTAway", "HomeTeam", "AwayTeam"])
    d = d.sort_values(["MatchDate", "MatchTime"], na_position="first", kind="stable").reset_index(drop=True)
    obs = [MatchObservation(str(r.HomeTeam), str(r.AwayTeam), float(r.FTHome), float(r.FTAway),
                            dt.date.fromisoformat(str(r.MatchDate)[:10])) for r in d.itertuples()]
    if use_market:
        obs = attach_market_rates(obs, past_market_rates(d))
    n_train = int((d.MatchDate < eval_start).sum())
    return d, obs, n_train


def _odds(d: pd.DataFrame, primary: list[str], fallback: list[str]) -> np.ndarray:
    o = d[primary].to_numpy(dtype=float)
    alt = d[fallback].to_numpy(dtype=float)
    bad = ~(np.isfinite(o).all(axis=1) & (o > 1).all(axis=1))
    o[bad] = alt[bad]
    return o


def past_market_rates(d: pd.DataFrame) -> list[tuple[float, float] | None]:
    """Each match's closing-implied goal rates (Pinnacle, else market average). The walk-forward only lets a
    model train on a match after that match has been predicted, so no forecast sees its own price."""
    x12 = _odds(d, ["PSCHome", "PSCDraw", "PSCAway"], ["OddHome", "OddDraw", "OddAway"])
    ou = _odds(d, ["PSCOver25", "PSCUnder25"], ["Over25", "Under25"])
    ok = (np.isfinite(x12).all(axis=1) & (x12 > 1).all(axis=1) & np.isfinite(ou).all(axis=1) & (ou > 1).all(axis=1))
    out: list[tuple[float, float] | None] = [None] * len(d)
    idx = np.flatnonzero(ok)
    if len(idx):
        p = devig_batch(x12[idx], method="power")
        q = devig_batch(ou[idx], method="power")
        lh, la = implied_goal_rates(p[:, 0], p[:, 2], q[:, 0])
        for j, i in enumerate(idx):
            out[i] = (float(lh[j]), float(la[j]))
    return out


def learned_pool(preds: dict[str, list[list[float]]], models: tuple[str, ...], y: list[int],
                 refit_every: int = 50, warmup: int = 60):
    """Causal: weights at match i are fitted only on OOS predictions of matches < i."""
    pw = prior_weights(models)
    weights = [pw[k] for k in models]
    out = []
    for i in range(len(y)):
        if i >= warmup and (i - warmup) % refit_every == 0:
            raw = fit_log_pool_weights([preds[k][:i] for k in models], y[:i], metric="rps",
                                       l2=CAL.log_pool_l2, prior=[pw[k] for k in models])
            weights = _shrink_weights(raw, i, models)
        out.append(log_opinion_pool([preds[k][i] for k in models], weights))
    return out, weights


_DF: pd.DataFrame | None = None


def _run_by_code(job):
    league, args = job
    return run_league(_DF, league, args)


def run_league(df, league, args) -> dict | None:
    d, obs, n_train = load_league(df, league, args.history_start, args.eval_start, args.eval_end,
                                  use_market=not args.no_market)
    if n_train < 200 or len(obs) - n_train < 100:
        return None
    preds, y = _collect_oos_predictions(obs, min_train=n_train, refit_every=args.refit_every)
    models = tuple(preds)
    pw = prior_weights(models)
    prior = [pw[k] for k in models]
    preds["ensemble_prior"] = [log_opinion_pool([preds[k][i] for k in models], prior) for i in range(len(y))]
    preds["ensemble_learned"], final_w = learned_pool(preds, models, y)

    ev = d.iloc[n_train:].reset_index(drop=True)
    odds = ev[["PSCHome", "PSCDraw", "PSCAway"]].to_numpy(dtype=float)
    ok = np.isfinite(odds).all(axis=1) & (odds > 1.0).all(axis=1)
    yy = np.asarray(y)[ok]
    market = devig_batch(odds[ok], method="power")
    probs = {k: np.asarray(v, dtype=float)[ok] for k, v in preds.items()}
    probs["market"] = market
    opening = np.full((int(ok.sum()), 3), np.nan)
    op = ev[["PSHome", "PSDraw", "PSAway"]].to_numpy(dtype=float)[ok]
    has_open = np.isfinite(op).all(axis=1) & (op > 1.0).all(axis=1)
    if has_open.any():
        opening[has_open] = devig_batch(op[has_open], method="power")
    return {"opening": opening,"league": league, "n_eval": int(ok.sum()), "n_eval_total": len(y), "n_train": n_train,
            "final_learned_weights": {k: round(w, 3) for k, w in zip(models, final_w)},
            "y": yy, "probs": probs, "dates": ev.MatchDate[ok].tolist()}


# ---------------------------------------------------------------- report
def build(results: list[dict], args) -> dict:
    models = list(results[0]["probs"].keys())
    y_all = np.concatenate([r["y"] for r in results])
    p_all = {m: np.concatenate([r["probs"][m] for r in results]) for m in models}
    mkt_rps = rps_rows(p_all["market"], y_all)
    overall = {}
    for m in models:
        s = summarize(p_all[m], y_all)
        if m != "market":
            s["delta_rps_vs_market"] = paired_ci(rps_rows(p_all[m], y_all) - mkt_rps)
            s["delta_ll_vs_market"] = paired_ci(logloss_rows(p_all[m], y_all) - logloss_rows(p_all["market"], y_all))
        overall[m] = s
    best = min((m for m in models if m != "market"), key=lambda m: overall[m]["rps"])
    pool = pooling_test(p_all["market"], p_all[best], y_all, n_boot=500)
    pooled_probs = None
    if pool.weight > 0:
        pooled_probs = log_pool(p_all["market"], p_all[best], pool.weight)

    # Fusion weight: how much model weight should a forecast made at the opening price carry?
    open_all = np.concatenate([r["opening"] for r in results])
    has_open = np.isfinite(open_all).all(axis=1)
    fusion = None
    if has_open.sum() >= 500:
        yo, po = y_all[has_open], open_all[has_open]
        grid = [0.0, 0.05, 0.10, 0.15, 0.25, 0.40, 0.55]
        fusion = {"n": int(has_open.sum()), "rps_opening": float(rps_rows(po, yo).mean()),
                  "rps_closing": float(rps_rows(p_all["market"][has_open], yo).mean()),
                  "grid": {m: {f"{w:.2f}": float(rps_rows(log_pool(po, p_all[m][has_open], w), yo).mean())
                               for w in grid}
                           for m in dict.fromkeys((best, "ensemble_prior")) if m in p_all},
                  "opening_pool_test": dataclasses.asdict(pooling_test(po, p_all[best][has_open], yo, n_boot=300))}

    leagues = []
    for r in results:
        y = r["y"]
        mk = rps_rows(r["probs"]["market"], y)
        bp = rps_rows(r["probs"][best], y)
        pt = pooling_test(r["probs"]["market"], r["probs"][best], y, n_boot=300)
        leagues.append({
            "league": r["league"], "name": LEAGUE_NAMES.get(r["league"], r["league"]), "n": r["n_eval"],
            "market_rps": float(mk.mean()), "best_model_rps": float(bp.mean()),
            "delta_rps": paired_ci(bp - mk, n_boot=1000),
            "per_model_rps": {m: float(rps_rows(r["probs"][m], y).mean()) for m in models},
            "pool_weight": pt.weight, "pool_ci": [pt.ci_low, pt.ci_high], "pool_p": pt.p_value,
            "final_learned_weights": r["final_learned_weights"],
        })
    # 22 leagues are 22 tests: a single league with an interval above 0 is expected by chance alone.
    for lg, q in zip(leagues, bh_adjust([lg["pool_p"] for lg in leagues])):
        lg["pool_p_bh"] = float(q)
    leagues.sort(key=lambda x: x["delta_rps"][0])

    # Calibration of the best model and market: 10 equal-count bins over all three outcomes.
    def calib(p: np.ndarray) -> list[dict]:
        flat_p = p.ravel()
        flat_y = np.eye(3)[y_all].ravel()
        order = np.argsort(flat_p)
        bins = np.array_split(order, 10)
        return [{"p_mean": float(flat_p[b].mean()), "freq": float(flat_y[b].mean()), "n": int(len(b))} for b in bins]

    return {
        "generated_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "config": {"leagues": [r["league"] for r in results], "history_start": args.history_start,
                   "eval_start": args.eval_start, "eval_end": args.eval_end, "refit_every": args.refit_every,
                   "benchmark": "Pinnacle closing 1X2 (PSCH/PSCD/PSCA), power devig"},
        "n_matches": int(len(y_all)),
        "outcome_rates": {k: float((y_all == i).mean()) for i, k in enumerate(("home", "draw", "away"))},
        "best_model": best,
        "overall": overall,
        "pooling_test": {"model": best, "weight": pool.weight, "ci": [pool.ci_low, pool.ci_high],
                         "logloss_market": pool.logloss_market, "logloss_model": pool.logloss_model,
                         "logloss_pool": pool.logloss_pool, "logloss_pool_oos": pool.logloss_pool_oos,
                         "p_value": pool.p_value,
                         "rps_pool": float(rps_rows(pooled_probs, y_all).mean()) if pooled_probs is not None else None},
        "calibration": {"market": calib(p_all["market"]), best: calib(p_all[best])},
        "fusion_vs_opening": fusion,
        "leagues": leagues,
    }


def _fmt_ci(t, scale=1.0, digits=4) -> str:
    m, lo, hi = (x * scale for x in t)
    return f"{m:+.{digits}f} [{lo:+.{digits}f}, {hi:+.{digits}f}]"


def to_markdown(rep: dict) -> str:
    c = rep["config"]
    ov = rep["overall"]
    best = rep["best_model"]
    pt = rep["pooling_test"]
    lines = [
        "# Model vs Keskin Piyasa — Walk-Forward Kıyas Raporu", "",
        f"Üretildi: {rep['generated_utc']} · Değerlendirme: {c['eval_start']} – {c['eval_end']} · "
        f"{rep['n_matches']:,} maç · {len(c['leagues'])} lig · Kıyas: {c['benchmark']}", "",
        "Her maç, yalnızca o maçtan önce oynanmış maçlarla eğitilmiş modellerle tahmin edildi (genişleyen pencere, "
        f"{c['refit_every']} maçta bir yeniden fit, geçmiş {c['history_start']}'den başlar). Düşük RPS/log-loss daha iyidir.", "",
        "## Genel sonuç", "",
        "| Model | RPS | Log-loss | Brier | İsabet | ΔRPS vs piyasa [%95 GA] |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for m, s in sorted(ov.items(), key=lambda kv: kv[1]["rps"]):
        delta = _fmt_ci(s["delta_rps_vs_market"]) if "delta_rps_vs_market" in s else "—"
        lines.append(f"| {MODEL_LABELS.get(m, m)} | {s['rps']:.4f} | {s['log_loss']:.4f} | {s['brier']:.4f} | "
                     f"{100 * s['accuracy']:.1f}% | {delta} |")
    b = ov[best]
    gap = b["delta_rps_vs_market"][0] / ov["market"]["rps"] * 100
    lines += [
        "", "## Havuzlama testi: model piyasaya bilgi ekliyor mu?", "",
        f"`p ∝ piyasa^(1-w) · model^w`, w log-loss'u en aza indirecek şekilde seçildi (model: {MODEL_LABELS[best]}).", "",
        f"- **w = {pt['weight']:.2f}**, bootstrap %95 aralığı [{pt['ci'][0]:.2f}, {pt['ci'][1]:.2f}]",
        f"- Log-loss: piyasa {pt['logloss_market']:.4f} · model {pt['logloss_model']:.4f} · havuz {pt['logloss_pool']:.4f}",
    ]
    if pt.get("logloss_pool_oos") is not None:
        lines.append(f"- Havuz örnek dışı (w başka bloklarda seçildi): {pt['logloss_pool_oos']:.4f} · "
                     f"w > 0 için tek yönlü p = {pt['p_value']:.3f}")
    if pt["rps_pool"] is not None:
        lines.append(f"- Havuz RPS: {pt['rps_pool']:.4f} (piyasa {ov['market']['rps']:.4f})")
    if pt["ci"][0] > 0:
        verdict = "Aralık 0'ı dışlıyor: model, kapanış fiyatında olmayan küçük ama ölçülebilir bir bilgi taşıyor."
    elif pt["weight"] == 0:
        verdict = ("En iyi ağırlık 0: modeli piyasaya eklemek log-loss'u düşürmüyor; Pinnacle kapanışı modelin "
                   "bildiği her şeyi zaten içeriyor.")
    else:
        verdict = "Aralık 0'ı içeriyor: modelin piyasaya bilgi eklediği istatistiksel olarak kanıtlanamıyor."
    lines += [f"- **Yorum:** {verdict}", ""]
    fu = rep.get("fusion_vs_opening")
    if fu:
        cols = list(next(iter(fu["grid"].values())).keys())
        lines += ["## Füzyon ağırlığı: açılış fiyatı varken modele ne kadar ağırlık verilmeli?", "",
                  f"Pinnacle açılış fiyatı olan {fu['n']:,} maçta `açılış^(1-w) · model^w` havuzunun RPS'i "
                  f"(açılış tek başına {fu['rps_opening']:.4f}, kapanış {fu['rps_closing']:.4f}). Canlı motor, fiyat "
                  "varken modele `1 - market_weight` ağırlık verir.", "",
                  "| Model \\ w | " + " | ".join(cols) + " |", "|---|" + "---:|" * len(cols)]
        for m, g in fu["grid"].items():
            lo = min(g.values())
            lines.append(f"| {MODEL_LABELS.get(m, m)} | "
                         + " | ".join(f"**{v:.4f}**" if v == lo else f"{v:.4f}" for v in g.values()) + " |")
        ot = fu["opening_pool_test"]
        lines += ["", f"Havuzlama testi (açılışa karşı, {MODEL_LABELS[best]}): w = {ot['weight']:.2f} "
                      f"[{ot['ci_low']:.2f}, {ot['ci_high']:.2f}].", ""]
    lines += ["## Lig bazında (en iyi model vs piyasa)", "",
              f"{len(rep['leagues'])} ayrı test: tek bir ligin aralığının 0'ı dışlaması şansla beklenir. Son sütun "
              "w > 0 için Benjamini-Hochberg düzeltilmiş p; yalnız 0,05'in altı bilgi işaretidir.", "",
              "| Lig | Maç | Piyasa RPS | Model RPS | ΔRPS [%95 GA] | Havuz w [GA] | BH p |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    for lg in rep["leagues"]:
        bh = f"{lg['pool_p_bh']:.2f}" if lg.get("pool_p_bh") is not None else "—"
        lines.append(f"| {lg['name']} ({lg['league']}) | {lg['n']} | {lg['market_rps']:.4f} | {lg['best_model_rps']:.4f} | "
                     f"{_fmt_ci(lg['delta_rps'])} | {lg['pool_weight']:.2f} [{lg['pool_ci'][0]:.2f}, {lg['pool_ci'][1]:.2f}] "
                     f"| {bh} |")
    lines += [
        "", "## Değerlendirme", "",
        f"- En iyi model **{MODEL_LABELS[best]}**; piyasadan RPS olarak %{gap:.1f} geride "
        f"(ΔRPS {_fmt_ci(b['delta_rps_vs_market'])}).",
        "- Pinnacle kapanışı, kamuya açık en verimli futbol fiyatıdır; yalnız skordan eğitilen modellerin onu "
        "geçmesi beklenmez. Bu raporun amacı aradaki farkı ölçüp zamanla izlemektir: yeni bir katman (xG, kadro, "
        "sakatlık) ancak bu farkı daraltıyor ya da havuz ağırlığı w'yi 0'ın üstüne taşıyorsa gerçek katkıdır.",
        "- Modeller gol skorlarını ve (piyasa-türevli reyting için) yalnızca daha önce oynanmış maçların kapanış "
        "fiyatlarını kullanır; tahmin edilen maçın kendi fiyatı asla görülmez. Bu dönemde maç başı xG, kadro ve "
        "sakatlık verisi arşivde yok; canlı motorun o katmanlarının katkısı burada ölçülmüyor.", "",
        "## Yöntem notları", "",
        "- Kıyas fiyatı Pinnacle kapanışıdır (football-data `PSCH/PSCD/PSCA`), Power yöntemiyle marjdan arındırıldı. "
        "Kapanış oranı olmayan maçlar değerlendirmeden çıkarıldı.",
        "- 'Öğrenilen ağırlık' topluluğu, ağırlıklarını her 50 maçta yalnız geçmiş OOS tahminlerinden yeniden öğrenir "
        "ve örneklem küçükken öncüle büzer; sızıntı yoktur.",
        "- GA: maç düzeyinde eşleştirilmiş bootstrap %95 güven aralığı. ΔRPS < 0 modelin daha iyi olduğu anlamına gelir.",
        "- Yeniden üretmek için: `PYTHONPATH=src python3 scripts/model_piyasa_karsilastirma.py`.",
    ]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--leagues", nargs="+", default=list(DEFAULT_LEAGUES))
    ap.add_argument("--history-start", default="2020-07-01")
    ap.add_argument("--eval-start", default="2023-07-01")
    ap.add_argument("--eval-end", default="2025-07-01")
    ap.add_argument("--refit-every", type=int, default=10)
    ap.add_argument("--matches", type=Path, default=ROOT / "data" / "matches.csv")
    ap.add_argument("--out", type=Path, default=OUT_DIR)
    ap.add_argument("--workers", type=int, default=min(4, os.cpu_count() or 1))
    ap.add_argument("--no-market", action="store_true",
                    help="Train without past prices (no market-implied ratings model)")
    args = ap.parse_args(argv)

    global _DF
    _DF = pd.read_csv(args.matches, low_memory=False)
    results = []
    ctx = multiprocessing.get_context("fork") if "fork" in multiprocessing.get_all_start_methods() else None
    with ProcessPoolExecutor(max_workers=args.workers, mp_context=ctx) as ex:
        for lg, r in zip(args.leagues, ex.map(_run_by_code, [(lg, args) for lg in args.leagues])):
            if r is None:
                print(f"{lg}: yetersiz veri, atlandı", file=sys.stderr)
                continue
            print(f"{lg}: {r['n_eval']} maç", file=sys.stderr)
            results.append(r)
    if not results:
        print("Değerlendirilecek lig yok.", file=sys.stderr)
        return 1
    rep = build(results, args)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "model_vs_piyasa.json").write_text(
        json.dumps(rep, ensure_ascii=False, indent=1, allow_nan=False, default=lambda o: None
                   if isinstance(o, float) and not math.isfinite(o) else str(o)) + "\n", encoding="utf-8")
    (args.out / "model_vs_piyasa.md").write_text(to_markdown(rep), encoding="utf-8")
    print(to_markdown(rep))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
