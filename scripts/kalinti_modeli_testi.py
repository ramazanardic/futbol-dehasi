#!/usr/bin/env python3
"""Piyasadan ayrışan ikinci aşama (Benter) kalıntı modeli: yarı pazarlarına fiyatın dışında bilgi ekliyor mu?

Bahisçi karşılaştırma raporunun 5. adımı. Motorun (Kapanış + Yarı) olasılığı birinci aşama, fiyatta olmayan
takım düzeyi göstergeler ikinci aşama olur (Benter 1994):

    logit_k = a · log p_motor,k + b_k · x        (çok sınıflı, sınıf başına katsayı, L2 cezalı)

x yalnız maçtan önceki maçlardan hesaplanır (sızıntı yok): takımların üstel ağırlıklı ilk ve ikinci yarı atılan ve
yenen golleri, isabetli şut ve şut sayıları (Smartodds tarzı "altta yatan performans"), Elo farkı ve dinlenme günü.
Her test sezonu yalnız önceki sezonların motor tahminleri ve sonuçlarıyla kurulan ikinci aşamayla tahmin edilir.

Hedefler: İY 1X2, İY/MS (9), 2Y 1X2 ve karşılaştırma için MS 1X2. Fark = kalıntı − motor, log-loss, güne göre
kümelenmiş bootstrap %95 aralık; eksi daha iyi. Ayrıca "yalnız sıcaklık" (a, sabitler; x yok) ayrı ölçülür ki
kazancın bilgiden mi yoksa yeniden kalibrasyondan mı geldiği görülsün.

    python scripts/kalinti_modeli_testi.py      → reports/research/kalinti_modeli.{json,md}

Yalnız araştırma; tahminleri değiştirmez.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import pazar_karnesi as pk  # noqa: E402
import yari_motoru_backtest as yb  # noqa: E402
from quantfoot.models import yari_motoru as ym  # noqa: E402

OUT_JSON = ROOT / "reports" / "research" / "kalinti_modeli.json"
OUT_MD = ROOT / "reports" / "research" / "kalinti_modeli.md"
HALF_LIFE = 8.0  # maç
TARGETS = {
    "İY 1X2": [f"İY {x}" for x in "1X2"],
    "İY/MS": [f"İY/MS {lab}" for lab in ym.HTFT_LABELS],
    "2Y 1X2": [f"2Y {x}" for x in "1X2"],
    "MS 1X2": [f"MS {x}" for x in "1X2"],
}
FEATURES = [
    "h_iy_hucum",
    "a_iy_hucum",
    "h_2y_hucum",
    "a_2y_hucum",
    "h_isabetli",
    "a_isabetli",
    "h_sut",
    "a_sut",
    "elo_fark",
    "dinlenme_fark",
    "h_iy_pay",
    "a_iy_pay",
]


# ------------------------------------------------------------------------------------------
# Takım göstergeleri (sızıntısız, maç öncesi durum)
# ------------------------------------------------------------------------------------------
def team_features(df: pd.DataFrame) -> pd.DataFrame:
    """Her maç için iki takımın maçtan ÖNCEKİ üstel ortalamalarından göstergeler (lig ortalamasına göre)."""
    lam = 0.5 ** (1.0 / HALF_LIFE)
    stats = ("gf1", "ga1", "gf2", "ga2", "sotf", "sota", "shf", "sha")
    state: dict[str, dict[str, float]] = {}
    weight: dict[str, float] = defaultdict(float)
    last: dict[str, pd.Timestamp] = {}
    lg_state: dict[str, dict[str, float]] = {}
    rows = []
    cols = [
        "Division",
        "MatchDate",
        "HomeTeam",
        "AwayTeam",
        "FTHome",
        "FTAway",
        "HTHome",
        "HTAway",
        "HomeTarget",
        "AwayTarget",
        "HomeShots",
        "AwayShots",
        "HomeElo",
        "AwayElo",
    ]
    for r in df[cols].itertuples(index=False):
        dv, date, ht, at = str(r.Division), r.MatchDate, f"{r.Division}|{r.HomeTeam}", f"{r.Division}|{r.AwayTeam}"
        lg = lg_state.setdefault(dv, {s: np.nan for s in ("g1", "g2", "sot", "sh")})

        def get(t: str, s: str) -> float:
            st = state.get(t)
            return np.nan if st is None or weight[t] < 3.0 else st[s] / (1 - lam ** weight[t])

        def rel(v: float, base: float) -> float:
            return np.log((v + 0.25) / (base + 0.25)) if np.isfinite(v) and np.isfinite(base) and base > 0 else np.nan

        hg1, ha1 = get(ht, "gf1"), get(ht, "ga1")
        ag1, aa1 = get(at, "gf1"), get(at, "ga1")
        hg2, ha2 = get(ht, "gf2"), get(ht, "ga2")
        ag2, aa2 = get(at, "gf2"), get(at, "ga2")
        hsf, hsa, asf, asa = get(ht, "sotf"), get(ht, "sota"), get(at, "sotf"), get(at, "sota")
        hshf, hsha, ashf, asha = get(ht, "shf"), get(ht, "sha"), get(at, "shf"), get(at, "sha")
        g1, g2, sot, sh = lg["g1"], lg["g2"], lg["sot"], lg["sh"]
        lg_pay = g1 / (g1 + g2) if np.isfinite(g1 + g2) and g1 + g2 > 0 else np.nan
        rest_h = (date - last[ht]).days if ht in last else np.nan
        rest_a = (date - last[at]).days if at in last else np.nan
        rows.append(
            {
                "h_iy_hucum": rel((hg1 + aa1) / 2, g1),
                "a_iy_hucum": rel((ag1 + ha1) / 2, g1),
                "h_2y_hucum": rel((hg2 + aa2) / 2, g2),
                "a_2y_hucum": rel((ag2 + ha2) / 2, g2),
                "h_isabetli": rel((hsf + asa) / 2, sot),
                "a_isabetli": rel((asf + hsa) / 2, sot),
                "h_sut": rel((hshf + asha) / 2, sh),
                "a_sut": rel((ashf + hsha) / 2, sh),
                "elo_fark": (r.HomeElo - r.AwayElo) / 400.0
                if np.isfinite(r.HomeElo) and np.isfinite(r.AwayElo)
                else np.nan,
                "dinlenme_fark": np.clip(rest_h, 2, 14) - np.clip(rest_a, 2, 14),
                "h_iy_pay": rel(hg1 / max(hg1 + hg2, 1e-9), lg_pay) if np.isfinite(hg1 + hg2) else np.nan,
                "a_iy_pay": rel(ag1 / max(ag1 + ag2, 1e-9), lg_pay) if np.isfinite(ag1 + ag2) else np.nan,
            }
        )
        # güncelle (maçtan sonra)
        fh, fa, h1, a1 = r.FTHome, r.FTAway, r.HTHome, r.HTAway
        obs = {
            ht: (h1, a1, fh - h1, fa - a1, r.HomeTarget, r.AwayTarget, r.HomeShots, r.AwayShots),
            at: (a1, h1, fa - a1, fh - h1, r.AwayTarget, r.HomeTarget, r.AwayShots, r.HomeShots),
        }
        for t, vals in obs.items():
            st = state.setdefault(t, {s: 0.0 for s in stats})
            prev_w = weight[t]
            for s, v in zip(stats, vals):
                if s in ("sotf", "sota", "shf", "sha") and not np.isfinite(v):
                    # şut verisi olmayan maçta şut ortalamasını taşı (eksik değer ortalamayı bozmasın)
                    v = st[s] / (1 - lam**prev_w) if prev_w > 0 else np.nan
                    if not np.isfinite(v):
                        continue
                st[s] = lam * st[s] + (1 - lam) * float(v)
            weight[t] = prev_w + 1
            last[t] = date
        a = 0.02
        for key, v in (
            ("g1", (h1 + a1) / 2),
            ("g2", (fh - h1 + fa - a1) / 2),
            ("sot", (r.HomeTarget + r.AwayTarget) / 2),
            ("sh", (r.HomeShots + r.AwayShots) / 2),
        ):
            if np.isfinite(v):
                lg[key] = v if not np.isfinite(lg[key]) else (1 - a) * lg[key] + a * v
    return pd.DataFrame(rows, index=df.index)


# ------------------------------------------------------------------------------------------
# İkinci aşama: ofsetli çok sınıflı logit
# ------------------------------------------------------------------------------------------
class Stage2:
    def __init__(self, k: int, use_x: bool, l2: float = 2.0):
        self.k, self.use_x, self.l2 = k, use_x, l2

    def _unpack(self, w: np.ndarray, d: int):
        a = w[0]
        b0 = np.concatenate([[0.0], w[1 : self.k]])
        B = np.zeros((self.k, d))
        if self.use_x:
            B[1:] = w[self.k :].reshape(self.k - 1, d)
        return a, b0, B

    def _logits(self, w, lp, X):
        a, b0, B = self._unpack(w, X.shape[1])
        return a * lp + b0 + X @ B.T

    def fit(self, p: np.ndarray, y: np.ndarray, X: np.ndarray) -> "Stage2":
        lp = np.log(np.clip(p, 1e-9, 1))
        self.mu, self.sd = X.mean(axis=0), X.std(axis=0) + 1e-9
        Xs = (X - self.mu) / self.sd
        d = Xs.shape[1]
        n_par = self.k + ((self.k - 1) * d if self.use_x else 0)
        Y = np.eye(self.k)[y]
        n = len(y)

        def f(w):
            z = self._logits(w, lp, Xs)
            z -= z.max(axis=1, keepdims=True)
            ez = np.exp(z)
            s = ez.sum(axis=1, keepdims=True)
            pr = ez / s
            nll = -(Y * (z - np.log(s))).sum() / n
            g_z = (pr - Y) / n
            a, b0, B = self._unpack(w, d)
            g = np.zeros_like(w)
            g[0] = (g_z * lp).sum()
            g[1 : self.k] = g_z.sum(axis=0)[1:]
            reg = 0.0
            if self.use_x:
                gB = g_z.T @ Xs
                Bf = w[self.k :]
                reg = self.l2 / n * (Bf**2).sum() / 2
                g[self.k :] = gB[1:].ravel() + self.l2 / n * Bf
            return nll + reg, g

        w0 = np.zeros(n_par)
        w0[0] = 1.0
        self.w = minimize(f, w0, jac=True, method="L-BFGS-B").x
        return self

    def predict(self, p: np.ndarray, X: np.ndarray) -> np.ndarray:
        lp = np.log(np.clip(p, 1e-9, 1))
        z = self._logits(self.w, lp, (X - self.mu) / self.sd)
        z -= z.max(axis=1, keepdims=True)
        e = np.exp(z)
        return e / e.sum(axis=1, keepdims=True)


def cluster_boot(d: np.ndarray, days: np.ndarray, reps: int = 1000, seed: int = 5) -> tuple[float, float]:
    u, inv = np.unique(days, return_inverse=True)
    sums, cnt = np.bincount(inv, d), np.bincount(inv)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(u), size=(reps, len(u)))
    m = sums[idx].sum(axis=1) / cnt[idx].sum(axis=1)
    return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


# ------------------------------------------------------------------------------------------
def engine_predictions(first_test: int = 2020):
    names, ev, _ = pk.build_markets()
    evf = ev.astype(float)
    df = pk.load_archive()
    for c in ("HomeTarget", "AwayTarget", "HomeShots", "AwayShots", "HomeElo", "AwayElo"):
        if c not in df:
            extra = pd.read_csv(
                ROOT / "data" / "matches.csv",
                usecols=["Division", "MatchDate", "HomeTeam", "AwayTeam", c],
                low_memory=False,
            )
            extra["MatchDate"] = pd.to_datetime(extra.MatchDate, errors="coerce")
            extra[c] = pd.to_numeric(extra[c], errors="coerce")
            extra = extra.drop_duplicates(["Division", "MatchDate", "HomeTeam", "AwayTeam"])
            df = df.merge(extra, on=["Division", "MatchDate", "HomeTeam", "AwayTeam"], how="left")
    df = df.sort_values("MatchDate", kind="mergesort").reset_index(drop=True)
    feats = team_features(df)
    df = pd.concat([df, feats], axis=1)
    priced, grids = yb.priced_grids(df)
    out_p, out_te = [], []
    for season in sorted(s for s in priced.season.unique() if s >= first_test):
        prm = yb.fit_upto(df, priced, grids, season)
        m = (priced.season == season).to_numpy()
        te = priced[m]
        gc = ym.apply_score_factors(grids[m], prm.score_factors)
        div = te.Division.to_numpy().astype(str)
        pred = np.zeros((len(te), len(names)))
        for lg in np.unique(div):
            i = np.where(div == lg)[0]
            cell = np.einsum("ehaxy,haxy->eha", evf, prm.table(lg))
            pred[i] = np.einsum("nha,eha->ne", gc[i], cell)
        out_p.append(pred)
        out_te.append(te)
        print(f"{season}/{season + 1 - 2000:02d}: {len(te)} maç", flush=True)
    P = np.concatenate(out_p)
    te = pd.concat(out_te).reset_index(drop=True)
    Y = pk.outcome_matrix(te, ev)
    return names, P, Y, te


def run(first_eval: int = 2021, cache: Path | None = None, l2: float = 2.0) -> dict:
    if cache is not None and cache.exists():
        names, P, Y, te = pd.read_pickle(cache)
    else:
        names, P, Y, te = engine_predictions()
        if cache is not None:
            pd.to_pickle((names, P, Y, te), cache)
    col = {n: i for i, n in enumerate(names)}
    X = te[FEATURES].to_numpy(float)
    X = np.where(np.isfinite(X), X, 0.0)  # eksik gösterge = lig ortalaması (0)
    seasons = te.season.to_numpy()
    days = te.MatchDate.dt.strftime("%Y-%m-%d").to_numpy()
    rep: dict = {
        "mac": int((seasons >= first_eval).sum()),
        "gostergeler": FEATURES,
        "yarilanma_maci": HALF_LIFE,
        "hedefler": {},
    }
    for tname, members in TARGETS.items():
        ix = [col[n] for n in members]
        p = P[:, ix]
        p = p / p.sum(axis=1, keepdims=True)
        y = Y[:, ix].argmax(axis=1)
        res = {"sezon": {}}
        ll = {"motor": [], "sicaklik": [], "kalinti": []}
        dd = []
        coefs = None
        for s in sorted(np.unique(seasons)):
            if s < first_eval:
                continue
            tr, ts = seasons < s, seasons == s
            m_t = Stage2(len(ix), use_x=False).fit(p[tr], y[tr], X[tr])
            m_x = Stage2(len(ix), use_x=True, l2=l2).fit(p[tr], y[tr], X[tr])
            pe, pt, px = p[ts], m_t.predict(p[ts], X[ts]), m_x.predict(p[ts], X[ts])
            yy = y[ts]
            l_e = -np.log(np.clip(pe[np.arange(len(yy)), yy], 1e-12, None))
            l_t = -np.log(np.clip(pt[np.arange(len(yy)), yy], 1e-12, None))
            l_x = -np.log(np.clip(px[np.arange(len(yy)), yy], 1e-12, None))
            ll["motor"].append(l_e)
            ll["sicaklik"].append(l_t)
            ll["kalinti"].append(l_x)
            dd.append(days[ts])
            res["sezon"][f"{s}/{s + 1 - 2000:02d}"] = {
                "n": int(ts.sum()),
                "motor": round(float(l_e.mean()), 5),
                "kalinti": round(float(l_x.mean()), 5),
                "fark": round(float((l_x - l_e).mean()), 5),
            }
            coefs = m_x
        le, lt, lx = (np.concatenate(ll[k]) for k in ("motor", "sicaklik", "kalinti"))
        dd = np.concatenate(dd)
        res["n"] = int(len(le))
        res["motor"] = round(float(le.mean()), 5)
        res["sicaklik"] = round(float(lt.mean()), 5)
        res["kalinti"] = round(float(lx.mean()), 5)
        res["fark_kalinti"] = round(float((lx - le).mean()), 5)
        res["fark_kalinti_ci"] = [round(v, 5) for v in cluster_boot(lx - le, dd)]
        res["fark_sicaklik"] = round(float((lt - le).mean()), 5)
        res["fark_sicaklik_ci"] = [round(v, 5) for v in cluster_boot(lt - le, dd)]
        res["fark_bilgi"] = round(float((lx - lt).mean()), 5)
        res["fark_bilgi_ci"] = [round(v, 5) for v in cluster_boot(lx - lt, dd)]
        if coefs is not None:
            a, _, B = coefs._unpack(coefs.w, len(FEATURES))
            res["son_model"] = {
                "a": round(float(a), 4),
                "katsayi": {
                    members[k]: {f: round(float(B[k, j]), 4) for j, f in enumerate(FEATURES)}
                    for k in range(1, len(members))
                },
            }
        rep["hedefler"][tname] = res
        print(tname, res["motor"], res["kalinti"], res["fark_kalinti"], res["fark_kalinti_ci"], flush=True)
    return rep


def render(rep: dict) -> str:
    L = [
        "# Kalıntı modeli: yarı pazarlarına fiyat dışı bilgi eklemek (Benter ikinci aşama)",
        "",
        "Üretim: `python scripts/kalinti_modeli_testi.py` → `kalinti_modeli.json`. Yalnız araştırma, tahminleri "
        "değiştirmez.",
        "",
        "## Yöntem",
        "",
        "- Birinci aşama: Kapanış + Yarı Motoru olasılığı (Pinnacle 1X2 + 2.5, sızıntısız ileri-yürüyen; "
        "`pazar_karnesi.py` A bölümüyle aynı kurulum).",
        "- İkinci aşama: `logit_k = a·log p_motor,k + b_k + c_k·x`, L2 cezalı, her test sezonu yalnız önceki "
        "sezonlarla kurulur (ilk test 2021/22).",
        f"- x (maçtan önceki maçlardan, {rep['yarilanma_maci']:.0f} maç yarılanmalı üstel ortalama, lig ortalamasına "
        "göre log oran): iki takımın ilk ve ikinci yarı gol beklentisi (atılan + rakibin yediği), isabetli şut ve "
        "şut, Elo farkı, dinlenme günü farkı, takımın gollerindeki ilk yarı payı.",
        '- "Sıcaklık": yalnız a ve sabitler (x yok). Kazancın bilgiden mi yeniden kalibrasyondan mı geldiğini '
        'ayırır. "Bilgi" = kalıntı − sıcaklık.',
        "- Fark: log-loss, eksi daha iyi; %95 aralık güne göre kümelenmiş bootstrap.",
        "",
        "## Sonuç",
        "",
        "| Hedef | Maç | Motor | Kalıntı | Fark (kalıntı − motor) | Yalnız sıcaklık | Bilgi payı (kalıntı − sıcaklık) |",
        "|---|---:|---:|---:|---|---|---|",
    ]
    for t, r in rep["hedefler"].items():
        ci = lambda k: f"{r[k]:+.5f} [{r[k + '_ci'][0]:+.5f}, {r[k + '_ci'][1]:+.5f}]"  # noqa: E731
        L.append(
            f"| {t} | {r['n']:,} | {r['motor']:.5f} | {r['kalinti']:.5f} | {ci('fark_kalinti')} | "
            f"{ci('fark_sicaklik')} | {ci('fark_bilgi')} |"
        )
    L += [
        "",
        "### Sezona göre fark (kalıntı − motor)",
        "",
        "| Hedef | " + " | ".join(next(iter(rep["hedefler"].values()))["sezon"].keys()) + " |",
        "|---|" + "---:|" * len(next(iter(rep["hedefler"].values()))["sezon"]),
    ]
    for t, r in rep["hedefler"].items():
        L.append(f"| {t} | " + " | ".join(f"{v['fark']:+.5f}" for v in r["sezon"].values()) + " |")
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ilk-test", type=int, default=2021)
    ap.add_argument("--l2", type=float, default=5000.0, help="ikinci aşama gösterge katsayılarının L2 cezası")
    ap.add_argument("--onbellek", type=Path, help="motor tahminlerini bu dosyaya yaz / buradan oku (geliştirme)")
    args = ap.parse_args(argv)
    rep = run(args.ilk_test, args.onbellek, args.l2)
    rep["l2"] = args.l2
    OUT_JSON.write_text(json.dumps(rep, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    OUT_MD.write_text(render(rep), encoding="utf-8")
    print(f"yazıldı: {OUT_JSON.relative_to(ROOT)}, {OUT_MD.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
