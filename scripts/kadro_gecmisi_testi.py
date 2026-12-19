"""Araştırma: uzun kadro geçmişi (ESPN 2020–2026, 31 lig) ve xG fiyata bir şey ekliyor mu?

Veri: ``data/arsiv/kadro/oyuncu_mac_*.csv.gz`` (kaldırılan ``scripts/espn_kadro_gecmisi.py``, 2020-01 → 2026-07-02) ve
``data/arsiv/oyuncu_mac_2527.csv.gz`` (2026-07-03 →), ``data/matches.csv`` Pinnacle açılış (``PS*``) ve kapanış
(``PSC*``) fiyatları, ``data/xg`` maç xG'si (Understat arşivi 2019/20–Eyl 2025, football-data 2026/27).

Her özellik yalnız maçtan ÖNCEKİ maçlardan hesaplanır (sızıntı yok):

1. Rotasyon (``ilk11_piyasa_testi`` ile aynı tanım): son 10 lig maçının ilk 11'inden ağırlıklı payı ≥ 0,5 olan
   "düzenli oyuncu"lardan bugün ilk 11'de olmayanlar, mevki grubuna göre (GK/DEF/MID/FWD); ilk 11 düzenliliği;
   yeni kaleci.
2. Oyuncu kalitesi: oyuncunun (takım değişse de ESPN kimliğiyle) önceki ilk 11 maçlarındaki maç başı
   gol + asist + 0,3 × isabetli şut katkısı, 5 maçlık önsel payla küçültülür; ilk 11 toplamının takımın
   olağan (üstel ortalama) ilk 11 toplamından sapması.
3. xG formu: takımın önceki maçlarındaki xG − yenilen xG üstel ortalaması (yarı ömür 8 maç).

Değerlendirme: 2023-07-01 öncesi öğrenilir, sonrası test. 1X2 için fiyat logitinin kaydırılması (RPS ve
log-loss farkı), goller için fiyatın ima ettiği gol oranlarına çarpan (Poisson log-olabilirlik farkı); güne göre
bootstrap %95 aralığı. Ayrıca üretimdeki ilk 11 güncellemesinin etkileri (``ilk11_piyasa.json``, 5 lig) ile bu
geniş veriden öğrenilen etkiler aynı test maçlarında karşılaştırılır.

Yalnız araştırma; üretim dosyalarını değiştirmez.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import glob
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import poisson

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from ilk11_piyasa_testi import (  # noqa: E402
    CLOSE_1X2, CLOSE_OU, GROUPS, OPEN_1X2, OPEN_OU, fair, join_prices, rotation_features, rps,
)
from quantfoot.data.ad_anahtari import sikisik_anahtar  # noqa: E402
from quantfoot.data.fixture_scope import is_women_match  # noqa: E402
from quantfoot.markets import kadro_haber as kh  # noqa: E402
from quantfoot.models.market_ratings import implied_goal_rates  # noqa: E402

KADRO = ROOT / "data" / "arsiv" / "kadro"
OYUNCU_2527 = ROOT / "data" / "arsiv" / "oyuncu_mac_2527.csv.gz"
XG_FILES = (ROOT / "data" / "xg" / "understat_maclar.csv.gz", ROOT / "data" / "xg" / "fd_xg_maclar.csv.gz")
OUT_JSON = ROOT / "reports" / "research" / "kadro_gecmisi.json"
SPLIT = "2023-07-01"
PRIOR_N = 5.0
HALF_LIFE = 8.0

SLUG_DIV = {
    "eng.1": "E0", "eng.2": "E1", "eng.3": "E2", "eng.4": "E3", "eng.5": "EC", "esp.1": "SP1", "esp.2": "SP2",
    "ger.1": "D1", "ger.2": "D2", "ita.1": "I1", "ita.2": "I2", "fra.1": "F1", "fra.2": "F2", "ned.1": "N1",
    "bel.1": "B1", "por.1": "P1", "tur.1": "T1", "gre.1": "G1", "sco.1": "SC0", "sco.2": "SC1", "aut.1": "AUT",
    "den.1": "DEN", "nor.1": "NOR", "swe.1": "SWE", "rus.1": "RUS", "arg.1": "ARG", "bra.1": "BRA",
    "chn.1": "CHN", "mex.1": "MEX", "usa.1": "USA", "jpn.1": "JAP",
}


# --------------------------------------------------------------------------- veri
def oyuncu_satirlari() -> pd.DataFrame:
    parts = [pd.read_csv(p, dtype=str, keep_default_na=False) for p in sorted(glob.glob(str(KADRO / "oyuncu_mac_*.csv.gz")))]
    if OYUNCU_2527.is_file():
        son = pd.read_csv(OYUNCU_2527, dtype=str, keep_default_na=False)
        if parts:
            son = son[son.tarih > max(p.tarih.max() for p in parts)]
        parts.append(son)
    oy = pd.concat(parts, ignore_index=True)
    for c in ("olay", "oyuncu_id", "takim_id"):
        if c not in oy:
            oy[c] = ""
        oy[c] = oy[c].fillna("")
    oy = oy[~oy.apply(lambda r: is_women_match(r.yarisma, r.takim, r.rakip), axis=1)]
    # 2026/27 dosyasında kimlik yok: aynı takım + ad ile önceki kimliğe bağla, yoksa adı kimlik say
    known = oy[oy.oyuncu_id != ""].drop_duplicates(["takim", "oyuncu"], keep="last")
    kmap = {(t, o): i for t, o, i in zip(known.takim, known.oyuncu, known.oyuncu_id)}
    eksik = oy.oyuncu_id == ""
    oy.loc[eksik, "oyuncu_id"] = [kmap.get((t, o), f"ad:{sikisik_anahtar(t)}:{o}")
                                  for t, o in zip(oy.takim[eksik], oy.oyuncu[eksik])]
    eksik = oy.olay == ""
    oy.loc[eksik, "olay"] = ("k:" + oy.tarih + oy.yarisma + oy.takim.where(oy.ev_dep == "E", oy.rakip)
                             + oy.rakip.where(oy.ev_dep == "E", oy.takim))[eksik]
    for c in ("gol", "asist", "isabetli_sut", "ilk11"):
        oy[c] = pd.to_numeric(oy[c], errors="coerce").fillna(0.0)
    return oy


def mac_kayitlari(oy: pd.DataFrame) -> list[dict]:
    """``ilk11_piyasa_testi.rotation_features`` biçiminde maç kayıtları (+ oyuncu katkıları)."""
    oy = oy.assign(katki=oy.gol + oy.asist + 0.3 * oy.isabetli_sut)
    xi = oy[oy.ilk11 == 1]
    recs = []
    for olay, g in xi.groupby("olay", sort=False):
        h, a = g[g.ev_dep == "E"], g[g.ev_dep == "D"]
        if len(h) != 11 or len(a) != 11:
            continue
        recs.append({
            "id": olay, "date": h.tarih.iloc[0], "slug": h.yarisma.iloc[0].split("/", 1)[-1],
            "home": h.takim.iloc[0], "away": a.takim.iloc[0], "hid": h.takim.iloc[0], "aid": a.takim.iloc[0],
            "home_xi": [[p, m] for p, m in zip(h.oyuncu_id, h.mevki)],
            "away_xi": [[p, m] for p, m in zip(a.oyuncu_id, a.mevki)],
            "home_katki": list(zip(h.oyuncu_id, h.katki)), "away_katki": list(zip(a.oyuncu_id, a.katki)),
        })
    # skor dizilim dosyasından (oyuncu golleri kendi kalesine golü içermez); skoru olmayan maç fiyatla eşlenemez
    skor = {}
    for p in glob.glob(str(KADRO / "dizilim.csv.gz")):
        d = pd.read_csv(p, dtype=str, keep_default_na=False)
        skor.update({o: (hg, ag) for o, hg, ag in zip(d.olay, d.hg, d.ag) if hg != "" and ag != ""})
    out = []
    for r in recs:
        if r["id"] in skor:
            r["hg"], r["ag"] = skor[r["id"]]
            out.append(r)
    return sorted(out, key=lambda r: r["date"])


def kalite_ozellikleri(recs: list[dict]) -> dict[str, dict[str, float]]:
    """Maç başına ``{home,away}_q_sapma``: ilk 11 kalite toplamının takımın olağanından sapması."""
    pstat: dict[str, list[float]] = defaultdict(lambda: [0.0, 0.0])
    team_ewm: dict[str, list[float]] = {}
    lam = 0.5 ** (1 / HALF_LIFE)
    tot, cnt = 0.0, 0.0
    out: dict[str, dict[str, float]] = {}
    for r in recs:
        prior = tot / cnt if cnt else 0.15
        feats = {}
        for side in ("home", "away"):
            q = sum((pstat[p][0] + PRIOR_N * prior) / (pstat[p][1] + PRIOR_N) for p, _ in r[f"{side}_katki"])
            te = team_ewm.get(r[side])
            feats[f"{side}_q_sapma"] = q - te[0] / te[1] if te and te[1] > 2 else np.nan
            t = team_ewm.setdefault(r[side], [0.0, 0.0])
            t[0], t[1] = lam * t[0] + q, lam * t[1] + 1
        out[r["id"]] = feats
        for side in ("home", "away"):
            for p, k in r[f"{side}_katki"]:
                pstat[p][0] += float(k)
                pstat[p][1] += 1
                tot += float(k)
                cnt += 1
    return out


def xg_formu(matches: pd.DataFrame) -> pd.Series:
    """matches.csv satırı başına önceki maçların xG farkı üstel ortalaması (ev − dep), yoksa NaN."""
    xs = []
    for p in XG_FILES:
        if p.is_file():
            x = pd.read_csv(p)
            div = x["div"] if "div" in x else x.get("Division")
            ev = x["ev_fd"] if "ev_fd" in x else x["ev"]
            dep = x["dep_fd"] if "dep_fd" in x else x["dep"]
            xs.append(pd.DataFrame({"div": div, "tarih": x.tarih, "ev": ev, "dep": dep, "exg": x.ev_xg, "dxg": x.dep_xg}))
    xg = pd.concat(xs).dropna().drop_duplicates(["div", "tarih", "ev", "dep"]).sort_values("tarih")
    lam = 0.5 ** (1 / HALF_LIFE)
    state: dict[tuple[str, str], list[float]] = {}
    timeline: dict[tuple[str, str], list[tuple[str, float]]] = defaultdict(list)
    for d, t, e, a, ex, dx in xg.itertuples(index=False):
        for team, diff in ((e, ex - dx), (a, dx - ex)):
            s = state.setdefault((d, team), [0.0, 0.0])
            s[0], s[1] = lam * s[0] + diff, lam * s[1] + 1
            timeline[(d, team)].append((t, s[0] / s[1] if s[1] >= 4 else np.nan))

    def before(d, team, day):
        tl = timeline.get((d, team))
        if not tl:
            return np.nan
        i = np.searchsorted([x[0] for x in tl], day) - 1  # yalnız bu günden önceki maçlar
        return tl[i][1] if i >= 0 else np.nan

    return pd.Series([before(d, h, t) - before(d, a, t)
                      for d, t, h, a in zip(matches.Division, matches.MatchDate, matches.HomeTeam, matches.AwayTeam)],
                     index=matches.index)


# --------------------------------------------------------------------------- testler
def _day_ci(v: np.ndarray, days: np.ndarray, rng) -> list[float]:
    u, inv = np.unique(days, return_inverse=True)
    s, n = np.bincount(inv, v), np.bincount(inv)
    boot = []
    for _ in range(2000):
        k = rng.integers(0, len(u), len(u))
        boot.append(s[k].sum() / n[k].sum())
    return [round(float(x), 5) for x in np.percentile(boot, [2.5, 97.5])]


def shift_test(df: pd.DataFrame, cols: list[str], X: np.ndarray, rng) -> dict:
    y = df.res.map({"H": 0, "D": 1, "A": 2}).to_numpy()
    tr = (df.date < SPLIT).to_numpy()
    base = fair(df[cols].to_numpy(float))
    lb = np.log(base)

    def probs(m, b):
        s = X[m] @ b[:-1]
        z = lb[m] + np.stack([s, np.zeros_like(s) + b[-1], -s], 1)
        p = np.exp(z - z.max(1, keepdims=True))
        return p / p.sum(1, keepdims=True)

    def nll(b):
        p = probs(tr, b)
        return -np.log(p[np.arange(tr.sum()), y[tr]]).mean() + 1e-4 * (b ** 2).sum()

    b0 = minimize(lambda c: nll(np.r_[np.zeros(X.shape[1]), c]), [0.0], method="L-BFGS-B").x
    b = minimize(nll, np.r_[np.zeros(X.shape[1]), b0], method="L-BFGS-B").x
    te = ~tr
    p_cal, p_new = probs(te, np.r_[np.zeros(X.shape[1]), b0]), probs(te, b)
    yt = y[te]
    ll = lambda p: -np.log(p[np.arange(len(yt)), yt])  # noqa: E731
    d_rps, d_ll = rps(p_new, yt) - rps(p_cal, yt), ll(p_new) - ll(p_cal)
    days = df.date.to_numpy()[te]
    return {"n_egitim": int(tr.sum()), "n_test": int(te.sum()), "rps_fiyat": round(float(rps(p_cal, yt).mean()), 5),
            "rps_fark": round(float(d_rps.mean()), 5), "rps_ci95": _day_ci(d_rps, days, rng),
            "logloss_fark": round(float(d_ll.mean()), 5), "logloss_ci95": _day_ci(d_ll, days, rng),
            "katsayi": np.round(b[:-1], 4).tolist()}


def gol_test(df: pd.DataFrame, x12, ou, Xh, Xa, rng, names) -> dict:
    p1, po = fair(df[x12].to_numpy(float)), fair(df[ou].to_numpy(float))
    lh, la = implied_goal_rates(p1[:, 0], p1[:, 2], po[:, 0])
    gh, ga = df.hg.to_numpy(float), df.ag.to_numpy(float)
    tr = (df.date < SPLIT).to_numpy()

    def nll(b, m):
        mh, ma = np.log(lh[m]) + b[0] + Xh[m] @ b[1:], np.log(la[m]) + b[0] + Xa[m] @ b[1:]
        return (np.exp(mh) - gh[m] * mh).sum() + (np.exp(ma) - ga[m] * ma).sum() + (b[1:] ** 2).sum()

    k = Xh.shape[1] + 1
    b = minimize(nll, np.zeros(k), args=(tr,), method="L-BFGS-B").x
    c = minimize(lambda v: nll(np.r_[v, np.zeros(k - 1)], tr), [0.0], method="L-BFGS-B").x[0]
    te = ~tr
    ll = lambda a, bb: poisson.logpmf(gh[te], a) + poisson.logpmf(ga[te], bb)  # noqa: E731
    d = ll(lh[te] * np.exp(b[0] + Xh[te] @ b[1:]), la[te] * np.exp(b[0] + Xa[te] @ b[1:])) \
        - ll(lh[te] * np.exp(c), la[te] * np.exp(c))
    mu_h, mu_a = lh[tr] * np.exp(b[0] + Xh[tr] @ b[1:]), la[tr] * np.exp(b[0] + Xa[tr] @ b[1:])
    Xt_h, Xt_a = Xh[tr], Xa[tr]
    se = np.sqrt(np.diag(np.linalg.pinv((Xt_h * mu_h[:, None]).T @ Xt_h + (Xt_a * mu_a[:, None]).T @ Xt_a)))
    return {"n_test": int(te.sum()), "gol_loglik_fark": round(float(d.mean()), 5),
            "ci95": _day_ci(d, df.date.to_numpy()[te], rng),
            "yuzde_etki": {n: [round(100 * float(np.expm1(v)), 2), round(100 * float(s), 2)]
                           for n, v, s in zip(names, b[1:], se)}}


def etki_kiyasi(df: pd.DataFrame, rng) -> dict:
    """Üretim ilk 11 etkileri (5 lig) ↔ bu veriden öğrenilen etkiler; açılış fiyatına, test maçlarında."""
    sub = df.dropna(subset=OPEN_1X2 + OPEN_OU)
    p1, po = fair(sub[OPEN_1X2].to_numpy(float)), fair(sub[OPEN_OU].to_numpy(float))
    lh, la = implied_goal_rates(p1[:, 0], p1[:, 2], po[:, 0])
    gh, ga = sub.hg.to_numpy(float), sub.ag.to_numpy(float)
    tr = (sub.date < SPLIT).to_numpy()
    Mh = np.column_stack([sub[f"home_miss_{g}"] for g in GROUPS])
    Ma = np.column_stack([sub[f"away_miss_{g}"] for g in GROUPS])

    def mult(eff, own, opp):
        e_own = np.array([eff.get(f"own_{g}", 0.0) for g in GROUPS])
        e_opp = np.array([eff.get(f"opp_{g}", 0.0) for g in GROUPS])
        return np.maximum(1 + own @ e_own + opp @ e_opp, 0.5)

    # yeni etkiler: eğitimde doğrusal çarpan, üretimle aynı küçültme
    def nll(e, m):
        eff = {f"own_{g}": e[i] for i, g in enumerate(GROUPS)} | {f"opp_{g}": e[4 + i] for i, g in enumerate(GROUPS)}
        mh, ma = lh[m] * mult(eff, Mh[m], Ma[m]), la[m] * mult(eff, Ma[m], Mh[m])
        return (mh - gh[m] * np.log(mh)).sum() + (ma - ga[m] * np.log(ma)).sum()

    est = minimize(nll, np.zeros(8), args=(tr,), method="L-BFGS-B").x
    h = 1e-4
    se = []
    for i in range(8):
        ei = np.zeros(8)
        ei[i] = h
        se.append(1 / np.sqrt(max((nll(est + ei, tr) - 2 * nll(est, tr) + nll(est - ei, tr)) / h ** 2, 1e-12)))
    se = np.array(se)
    shrink = est ** 2 / (est ** 2 + se ** 2)
    yeni = {f"own_{g}": float(est[i] * shrink[i]) for i, g in enumerate(GROUPS)}
    yeni |= {f"opp_{g}": float(est[4 + i] * shrink[4 + i]) for i, g in enumerate(GROUPS)}
    eski = kh.load_effects()
    te = ~tr
    ll = lambda eff: poisson.logpmf(gh[te], lh[te] * mult(eff, Mh[te], Ma[te])) \
        + poisson.logpmf(ga[te], la[te] * mult(eff, Ma[te], Mh[te]))  # noqa: E731
    base = ll({})
    days = sub.date.to_numpy()[te]
    d_eski, d_yeni = ll(eski) - base, ll(yeni) - base
    return {"n_egitim": int(tr.sum()), "n_test": int(te.sum()),
            "eski_etki": {k: round(v, 4) for k, v in eski.items()},
            "yeni_etki_kucultulmus": {k: round(v, 4) for k, v in yeni.items()},
            "yeni_ham_yuzde_se": {k: [round(100 * float(est[i]), 2), round(100 * float(se[i]), 2)]
                                  for i, k in enumerate([f"own_{g}" for g in GROUPS] + [f"opp_{g}" for g in GROUPS])},
            "gol_loglik_eski_fark": round(float(d_eski.mean()), 5), "eski_ci95": _day_ci(d_eski, days, rng),
            "gol_loglik_yeni_fark": round(float(d_yeni.mean()), 5), "yeni_ci95": _day_ci(d_yeni, days, rng),
            "yeni_eksi_eski": round(float((d_yeni - d_eski).mean()), 5),
            "yeni_eksi_eski_ci95": _day_ci(d_yeni - d_eski, days, rng)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.parse_args(argv)
    rng = np.random.default_rng(0)
    oy = oyuncu_satirlari()
    recs = mac_kayitlari(oy)
    kal = kalite_ozellikleri(recs)
    feats = rotation_features(recs)
    for f in feats:
        f.update(kal.get(f["id"], {}))
    matches = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False)
    matches = matches[matches.MatchDate >= "2020-01-01"]
    matches = matches.assign(xg_form=xg_formu(matches))
    rows = []
    by_slug = defaultdict(list)
    for f in feats:
        by_slug[f["slug"]].append(f)
    for slug, fs in by_slug.items():
        div = SLUG_DIV.get(slug)
        if not div:
            continue
        rows += join_prices(fs, matches, div)
    df = pd.DataFrame(rows)
    # kalite sütunları join_prices'in taşıdığı home_/away_ alanlarında. xG formu maça lig + tarih + skor + altı
    # Pinnacle fiyatıyla bağlanır: aynı gün aynı skorla biten başka maçlar yalnız skorla ayırt edilemez,
    # o yüzden anahtar tek maçı göstermiyorsa özellik boş bırakılır.
    kcols = ["FTHome", "FTAway"] + OPEN_1X2 + CLOSE_1X2
    mk = matches[["Division", "MatchDate"] + kcols].copy()
    mk[kcols] = mk[kcols].fillna(-1.0).astype(float)
    key = pd.Series(matches.xg_form.to_numpy(), index=pd.MultiIndex.from_frame(mk))
    key = key[~key.index.duplicated(keep=False)]
    dk = df[["div", "date", "hg", "ag"] + OPEN_1X2 + CLOSE_1X2].copy()
    dk[kcols] = dk[["hg", "ag"] + OPEN_1X2 + CLOSE_1X2].fillna(-1.0).astype(float).to_numpy()
    df["xg_form"] = [key.get(tuple(r), np.nan) for r in dk[["div", "date"] + kcols].itertuples(index=False)]
    df = df.sort_values("date").reset_index(drop=True)
    out: dict = {"oyuncu_satiri": int(len(oy)), "mac_kaydi": len(recs), "fiyatla_eslesen": int(len(df)),
                 "lig": int(df["div"].nunique()), "ilk_tarih": str(df.date.min()), "son_tarih": str(df.date.max()),
                 "ayrim": SPLIT}
    dq = (df.home_q_sapma - df.away_q_sapma).to_numpy(float)
    rot = np.column_stack([df.away_missing - df.home_missing, df.home_xi_reg - df.away_xi_reg,
                           df.away_gk_change - df.home_gk_change])
    for label, x12, ou in (("acilis", OPEN_1X2, OPEN_OU), ("kapanis", CLOSE_1X2, CLOSE_OU)):
        m = df[x12 + ou].notna().all(axis=1).to_numpy() & np.isfinite(dq)
        sub = df[m].reset_index(drop=True)
        res = {"rotasyon": shift_test(sub, x12, rot[m], rng),
               "kalite": shift_test(sub, x12, dq[m][:, None], rng),
               "rotasyon+kalite": shift_test(sub, x12, np.column_stack([rot[m], dq[m]]), rng)}
        mx = m & df.xg_form.notna().to_numpy()
        if mx.sum() > 2000:
            subx = df[mx].reset_index(drop=True)
            res["xg_formu"] = shift_test(subx, x12, subx.xg_form.to_numpy(float)[:, None], rng)
        own = lambda s: [sub[f"{s}_miss_{g}"] for g in GROUPS] + [sub[f"{s}_q_sapma"]]  # noqa: E731
        Xh = np.column_stack(own("home") + own("away"))
        Xa = np.column_stack(own("away") + own("home"))
        names = [f"own_{g}" for g in GROUPS] + ["own_kalite"] + [f"opp_{g}" for g in GROUPS] + ["opp_kalite"]
        res["goller"] = gol_test(sub, x12, ou, Xh, Xa, rng, names)
        out[label] = res
    out["ilk11_etki_kiyasi"] = etki_kiyasi(df, rng)
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
