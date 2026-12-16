"""Açık kaynak kıyas: penaltyblog modelleri ↔ QuantFoot İlk motor modelleri ↔ Pinnacle kapanışı (Faz 4).

    pip install penaltyblog            # yalnız bu betik için; üretim bağımlılığı değildir
    python scripts/kiyas_acik_kaynak.py --ligler E0 SP1 D1 I1 F1 T1 --bas 2023-07-01

Kurallar: zamana göre ileri yürüyen test (rastgele bölme yok). Her hafta başında, yalnız o günden önceki son
``--pencere`` günün maçlarıyla her model yeniden eğitilir ve o haftanın maçları tahmin edilir (zaman kapısı
``egitim_kesimi_dogrula`` her eğitimde çağrılır). Bütün modeller aynı maç kümesinde ölçülür: 1X2 ve 2,5 Üst için
log-loss, Brier, RPS ve ECE; piyasa referansı Pinnacle kapanışı (power devig). Çıktı:
``reports/research/kiyas_acik_kaynak.json`` ve ``.md``.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import sys
import time

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.evaluation.zaman_kapisi import egitim_kesimi_dogrula  # noqa: E402
from quantfoot.models.bivariate_poisson import BivariatePoissonModel  # noqa: E402
from quantfoot.models.kapanis_motoru import devig_power_batch  # noqa: E402
from quantfoot.models.pi_ratings import PiRatingsModel  # noqa: E402
from quantfoot.models.xg_dixon_coles import HybridXGDixonColes, MatchObservation  # noqa: E402

OUT = ROOT / "reports" / "research" / "kiyas_acik_kaynak"
EPS = 1e-12


def _pb_modelleri():
    import penaltyblog as pb

    return pb, {
        "pb_dixon_coles": pb.models.DixonColesGoalModel,
        "pb_poisson": pb.models.PoissonGoalsModel,
        "pb_negatif_binom": pb.models.NegativeBinomialGoalModel,
        "pb_bivariate": pb.models.BivariatePoissonGoalModel,
    }


def _qf_tahmin(train: pd.DataFrame, test: pd.DataFrame, kesim: dt.date) -> dict[str, list[tuple[list[float], float]]]:
    obs = [MatchObservation(r.HomeTeam, r.AwayTeam, float(r.FTHome), float(r.FTAway), r.MatchDate.date())
           for r in train.itertuples(index=False)]
    as_of = max(o.date for o in obs)
    out: dict[str, list] = {"qf_dixon_coles": [], "qf_bivariate": [], "qf_pi": []}
    dc = HybridXGDixonColes().fit(obs, as_of=as_of)
    bp = BivariatePoissonModel().fit(obs, as_of=as_of, iterations=25)
    pi = PiRatingsModel().fit(obs, as_of=as_of)
    for r in test.itertuples(index=False):
        for ad, tahmin in (("qf_dixon_coles", lambda h, a: dc.predict(h, a)),
                           ("qf_bivariate", lambda h, a: bp.predict_match(h, a)),
                           ("qf_pi", lambda h, a: pi.predict_match(h, a))):
            try:
                p = tahmin(r.HomeTeam, r.AwayTeam)
                x = p["1x2"]
                ou = p["over_under"]["2.5"]["over"]
                out[ad].append(([x["home"], x["draw"], x["away"]], ou))
            except (KeyError, ValueError, ZeroDivisionError):
                out[ad].append((None, None))
    return out


def _pb_tahmin(pb, siniflar, train: pd.DataFrame, test: pd.DataFrame, kesim: dt.date, xi: float):
    w = pb.models.dixon_coles_weights(train.MatchDate, xi=xi, base_date=pd.Timestamp(kesim))
    out: dict[str, list] = {}
    for ad, sinif in siniflar.items():
        preds = []
        try:
            m = sinif(train.FTHome.astype(int).to_numpy(), train.FTAway.astype(int).to_numpy(),
                      train.HomeTeam.to_numpy(), train.AwayTeam.to_numpy(), weights=w)
            m.fit()
        except Exception:  # noqa: BLE001  model yakınsamazsa o hafta tahminsiz
            out[ad] = [(None, None)] * len(test)
            continue
        for r in test.itertuples(index=False):
            try:
                g = m.predict(r.HomeTeam, r.AwayTeam)
                preds.append((list(g.home_draw_away), float(g.total_goals("over", 2.5))))
            except Exception:  # noqa: BLE001  eğitimde görülmeyen takım
                preds.append((None, None))
        out[ad] = preds
    return out


def _metrikler(p: np.ndarray, y: np.ndarray) -> dict[str, float]:
    """p: (n, k) olasılık, y: (n,) sonuç indisi."""
    n, k = p.shape
    onehot = np.eye(k)[y]
    ll = float(-np.mean(np.log(np.clip(p[np.arange(n), y], EPS, 1))))
    brier = float(np.mean(np.sum((p - onehot) ** 2, axis=1)))
    out = {"n": int(n), "log_loss": round(ll, 5), "brier": round(brier, 5)}
    if k == 3:
        cp, co = np.cumsum(p, 1)[:, :2], np.cumsum(onehot, 1)[:, :2]
        out["rps"] = round(float(np.mean(np.sum((cp - co) ** 2, 1) / 2)), 5)
    top = p.max(1)
    hit = (p.argmax(1) == y).astype(float)
    bins = np.clip((top * 10).astype(int), 0, 9)
    ece = sum(abs(top[bins == b].mean() - hit[bins == b].mean()) * (bins == b).mean() for b in range(10) if (bins == b).any())
    out["ece"] = round(float(ece), 5)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ligler", nargs="+", default=["E0", "SP1", "D1", "I1", "F1", "T1"])
    ap.add_argument("--bas", default="2023-07-01")
    ap.add_argument("--bit", default=None)
    ap.add_argument("--pencere", type=int, default=730, help="eğitim penceresi (gün)")
    ap.add_argument("--xi", type=float, default=0.0018, help="penaltyblog zaman sönümü")
    args = ap.parse_args(argv)
    pb, siniflar = _pb_modelleri()

    df = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"])
    df = df[df.Division.isin(args.ligler)].dropna(subset=["FTHome", "FTAway"]).sort_values("MatchDate")
    bas = pd.Timestamp(args.bas)
    bit = pd.Timestamp(args.bit) if args.bit else df.MatchDate.max() + pd.Timedelta(days=1)
    kayit: list[dict] = []
    t0 = time.time()
    for lig in args.ligler:
        d = df[df.Division == lig]
        test_all = d[(d.MatchDate >= bas) & (d.MatchDate < bit)]
        haftalar = sorted(set((test_all.MatchDate - pd.to_timedelta(test_all.MatchDate.dt.day_of_week, "D")).dt.normalize()))
        for h in haftalar:
            test = test_all[(test_all.MatchDate >= h) & (test_all.MatchDate < h + pd.Timedelta(days=7))]
            train = d[(d.MatchDate < h) & (d.MatchDate >= h - pd.Timedelta(days=args.pencere))]
            if len(train) < 150 or test.empty:
                continue
            egitim_kesimi_dogrula(train.MatchDate, h, etiket=f"kıyas {lig}")
            preds = {**_pb_tahmin(pb, siniflar, train, test, h.date(), args.xi), **_qf_tahmin(train, test, h.date())}
            ps = test[["PSCHome", "PSCDraw", "PSCAway"]].to_numpy(float)
            pou = test[["PSCOver25", "PSCUnder25"]].to_numpy(float)
            for i, r in enumerate(test.itertuples(index=False)):
                row = {"lig": lig, "tarih": r.MatchDate.date().isoformat(), "ev": r.HomeTeam, "dep": r.AwayTeam,
                       "y": 0 if r.FTHome > r.FTAway else 1 if r.FTHome == r.FTAway else 2,
                       "ust": int(r.FTHome + r.FTAway > 2.5)}
                if np.all(np.isfinite(ps[i])) and np.all(ps[i] > 1):
                    row["piyasa_pinnacle_kapanis"] = (devig_power_batch(ps[i:i + 1])[0].tolist(),
                                                      float(devig_power_batch(pou[i:i + 1])[0][0])
                                                      if np.all(np.isfinite(pou[i])) and np.all(pou[i] > 1) else None)
                for ad, lst in preds.items():
                    row[ad] = lst[i]
                kayit.append(row)
        print(f"{lig}: {sum(1 for k in kayit if k['lig'] == lig)} maç ({time.time() - t0:.0f} sn)", flush=True)

    modeller = [k for k in kayit[0] if k.startswith(("pb_", "qf_", "piyasa_"))]
    # Ortak küme: her modelin 1X2 tahmini olan maçlar (2,5 için ayrıca 2,5 tahmini olanlar)
    ortak = [k for k in kayit if all(isinstance(k.get(m), (list, tuple)) and k[m][0] is not None for m in modeller)]
    ortak_ou = [k for k in ortak if all(k[m][1] is not None for m in modeller)]
    sonuc: dict = {"ligler": args.ligler, "bas": args.bas, "pencere_gun": args.pencere, "xi": args.xi,
                   "tum_mac": len(kayit), "ortak_mac": len(ortak), "ortak_mac_ou25": len(ortak_ou),
                   "1x2": {}, "ou25": {}, "lig_1x2_logloss": {}}
    y = np.array([k["y"] for k in ortak])
    yo = np.array([0 if k["ust"] else 1 for k in ortak_ou])
    for m in modeller:
        p = np.array([k[m][0] for k in ortak], float)
        p = p / p.sum(1, keepdims=True)
        sonuc["1x2"][m] = _metrikler(p, y)
        po = np.array([[k[m][1], 1 - k[m][1]] for k in ortak_ou], float)
        sonuc["ou25"][m] = _metrikler(np.clip(po, EPS, 1), yo)
        for lig in args.ligler:
            idx = [i for i, k in enumerate(ortak) if k["lig"] == lig]
            if idx:
                sonuc["lig_1x2_logloss"].setdefault(lig, {})[m] = _metrikler(p[idx], y[idx])["log_loss"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.with_suffix(".json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    def tablo(bolum: str, cols: tuple[str, ...]) -> list[str]:
        sat = sorted(sonuc[bolum].items(), key=lambda kv: kv[1]["log_loss"])
        lines = ["| Model | " + " | ".join(cols) + " |", "|---|" + "---:|" * len(cols)]
        lines += [f"| `{m}` | " + " | ".join(f"{v[c]:.5f}" for c in cols) + " |" for m, v in sat]
        return lines

    md = [f"# Açık kaynak kıyas ({dt.date.today().isoformat()})", "",
          f"Ligler: {', '.join(args.ligler)}. Test: {args.bas} sonrası, haftalık yeniden eğitim, {args.pencere} günlük "
          f"pencere. Ortak maç: {len(ortak)} (1X2), {len(ortak_ou)} (2,5). Düşük değer daha iyi.", "",
          "## 1X2", "", *tablo("1x2", ("log_loss", "brier", "rps", "ece")), "",
          "## 2,5 Üst/Alt", "", *tablo("ou25", ("log_loss", "brier", "ece")), "",
          "## Lig bazında 1X2 log-loss", "",
          "| Lig | " + " | ".join(f"`{m}`" for m in modeller) + " |", "|---|" + "---:|" * len(modeller)]
    for lig, v in sonuc["lig_1x2_logloss"].items():
        md.append(f"| {lig} | " + " | ".join(f"{v[m]:.4f}" for m in modeller) + " |")
    OUT.with_suffix(".md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
