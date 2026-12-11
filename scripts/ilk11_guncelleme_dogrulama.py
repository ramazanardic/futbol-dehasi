#!/usr/bin/env python3
"""İlk 11 güncellemesinin geçmiş veride doğrulaması (``markets/ilk11_guncelleme.py``'nin üretim kodu ile).

Soru: kesin ilk 11'e göre güncellenen Kapanış + Yarı Motoru tahmini, güncellenmemiş tahminden daha mı iyi?

Yöntem
- ESPN ilk 11'leri (5 büyük lig) ``scripts/ilk11_piyasa_testi.py`` ile aynı önbellekten (``data/cache/espn_ilk11``).
- Eksik düzenli oyuncular üretimdeki ``missing_regulars`` ile, yalnız o maçtan önceki ilk 11'lerden.
- Etkiler yalnız ``--ayrim`` öncesi maçlarda öğrenilir (Poisson regresyonu, fiyatın ima ettiği gol oranına göre),
  üretimdeki gibi standart hataya göre küçültülür ve ayrım sonrası maçlarda üretim kod yoluyla
  (``update_forecast``) uygulanır. Böylece test dönemi etkilerin öğrenilmesine hiç girmez.
- Fiyat: Pinnacle açılış (``PS*``; ilk 11'den önce) ve kapanış (``PSC*``; ilk 11'den sonra). Kapanışta üretim kuralı
  düzeltme yapmaz; burada yine de "düzeltilseydi ne olurdu" ölçülür (kuralın doğru olduğunu göstermek için).
- Ölçü: maç başına log-loss farkı (güncel − güncellenmemiş; negatif = iyileşme), MS, 2.5 Üst, KG ve İY 1X2.
  %95 aralık: maç günü kümeli bootstrap.

Kullanım::

    python scripts/ilk11_guncelleme_dogrulama.py              # ESPN önbelleğini doldurur (uzun sürer) + ölçer
    python scripts/ilk11_guncelleme_dogrulama.py --no-fetch   # yalnız önbellek

Yazar: ``reports/research/ilk11_guncelleme.json``.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import datetime as dt
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.markets import ilk11_guncelleme as M  # noqa: E402

OUT = ROOT / "reports" / "research" / "ilk11_guncelleme.json"
SPLIT = "2022-07-01"
MARKETS = {"MS": ("MS 1", "MS X", "MS 2"), "2.5 Üst": ("2.5 Üst",), "KG Var": ("KG Var",)}
HALF = {"İY 1X2": ("İY 1", "İY X", "İY 2")}


def _research():
    spec = importlib.util.spec_from_file_location("_ilk11_testi", ROOT / "scripts" / "ilk11_piyasa_testi.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


def features(records: list[dict]) -> list[dict]:
    """Maç başına iki tarafın eksik düzenli oyuncuları (üretim fonksiyonu, yalnız önceki ilk 11'ler)."""
    history: dict[str, list] = defaultdict(list)
    out = []
    for rec in sorted(records, key=lambda r: r["date"]):
        row = dict(rec)
        ok = True
        for side, team in (("home", rec["hid"]), ("away", rec["aid"])):
            xi = [tuple(p) for p in rec[side + "_xi"]]
            miss = M.missing_regulars(history[team], xi)
            ok &= miss.usable
            for g in M.GROUPS:
                row[f"{side}_m{g}"] = miss.by_group[g]
            history[team].append(xi)
        if ok:
            out.append(row)
    return out


def fit_effects(df: pd.DataFrame, x12: list[str], ou: list[str]) -> tuple[dict[str, float], dict[str, list]]:
    """Ayrım öncesi maçlarda yüzde gol oranı etkisi (tahmin, se) ve üretimdeki gibi küçültülmüş hâli."""
    from scipy.optimize import minimize

    from quantfoot.markets import kadro_haber as kh

    p1 = np.array([kh.devig_power(r) for r in df[x12].to_numpy(float)])
    po = np.array([kh.devig_power(r) for r in df[ou].to_numpy(float)])
    from quantfoot.models.market_ratings import implied_goal_rates

    lh, la = implied_goal_rates(p1[:, 0], p1[:, 2], po[:, 0])
    own = lambda s: [df[f"{s}_m{g}"].to_numpy(float) for g in M.GROUPS]  # noqa: E731
    Xh, Xa = np.column_stack(own("home") + own("away")), np.column_stack(own("away") + own("home"))
    gh, ga = df.hg.to_numpy(float), df.ag.to_numpy(float)

    def nll(b):
        mh, ma = np.log(lh) + Xh @ b, np.log(la) + Xa @ b
        return (np.exp(mh) - gh * mh).sum() + (np.exp(ma) - ga * ma).sum() + (b ** 2).sum()

    b = minimize(nll, np.zeros(8), method="L-BFGS-B").x
    mu_h, mu_a = lh * np.exp(Xh @ b), la * np.exp(Xa @ b)
    hess = (Xh * mu_h[:, None]).T @ Xh + (Xa * mu_a[:, None]).T @ Xa + 2.0 * np.eye(8)  # cezalı amaçla tutarlı
    se = np.sqrt(np.diag(np.linalg.pinv(hess)))
    names = [f"own_{g}" for g in M.GROUPS] + [f"opp_{g}" for g in M.GROUPS]
    raw = {n: [round(100 * float(np.expm1(v)), 2), round(100 * float(s), 2)] for n, v, s in zip(names, b, se)}
    shrunk = {}
    for n, (est, s) in raw.items():
        k = est * est / (est * est + s * s) if s > 0 else 1.0
        shrunk[n] = est * k / 100.0
    return shrunk, raw


def _ll(probs: dict, keys: tuple, y: int) -> float | None:
    if any(k not in probs for k in keys):
        return None
    if len(keys) == 1:
        p = min(max(float(probs[keys[0]]), 1e-9), 1 - 1e-9)
        return -float(np.log(p if y == 0 else 1 - p))
    v = np.array([max(float(probs[k]), 1e-9) for k in keys])
    v /= v.sum()
    return -float(np.log(v[y]))


def _outcomes(r) -> dict[str, int | None]:
    hg, ag = int(r.hg), int(r.ag)
    out: dict[str, int | None] = {"MS": 0 if hg > ag else 1 if hg == ag else 2,
                                  "2.5 Üst": 0 if hg + ag > 2.5 else 1,
                                  "KG Var": 0 if hg > 0 and ag > 0 else 1, "İY 1X2": None}
    try:
        hh, ha = int(r.hth), int(r.hta)
        out["İY 1X2"] = 0 if hh > ha else 1 if hh == ha else 2
    except (TypeError, ValueError, AttributeError):
        pass
    return out


def _ci(d: np.ndarray, days: np.ndarray, rng, n_boot: int = 2000) -> list[float]:
    uniq, inv = np.unique(days, return_inverse=True)
    sums = np.bincount(inv, weights=d, minlength=len(uniq))
    cnts = np.bincount(inv, minlength=len(uniq)).astype(float)
    boot = []
    for _ in range(n_boot):
        pick = rng.integers(0, len(uniq), len(uniq))
        boot.append(sums[pick].sum() / cnts[pick].sum())
    return [round(float(x), 6) for x in np.percentile(boot, [2.5, 97.5])]


def evaluate(df: pd.DataFrame, x12: list[str], ou: list[str], effects: dict[str, float], rng) -> dict:
    diffs: dict[str, list] = defaultdict(list)
    days: dict[str, list] = defaultdict(list)
    changed = 0
    for r in df.itertuples(index=False):
        home = M.Missing(history=M.WINDOW, by_group={g: getattr(r, f"home_m{g}") for g in M.GROUPS})
        away = M.Missing(history=M.WINDOW, by_group={g: getattr(r, f"away_m{g}") for g in M.GROUPS})
        ys = _outcomes(r)
        if not any(home.by_group.values()) and not any(away.by_group.values()):
            for name in {**MARKETS, **HALF}:  # eksik yok: tahmin değişmez, fark 0 (hesap atlanır)
                if ys[name] is not None:
                    diffs[name].append(0.0)
                    days[name].append(str(r.date)[:10])
            continue
        try:
            u = M.update_forecast([getattr(r, c) for c in x12], [getattr(r, c) for c in ou], home, away,
                                  price_fetched="2000-01-01T00:00:00Z", lineup_seen="2000-01-01T01:00:00Z",
                                  league=r.div, effects=effects)
        except ValueError:
            continue
        changed += int(u.applied)
        for name, keys in {**MARKETS, **HALF}.items():
            y = ys[name]
            if y is None:
                continue
            src_b, src_a = (u.yari_before, u.yari_after) if name in HALF else (u.before, u.after)
            a, b = _ll(src_a, keys, y), _ll(src_b, keys, y)
            if a is None or b is None:
                continue
            diffs[name].append(a - b)
            days[name].append(str(r.date)[:10])
    out = {"n": int(len(df)), "guncellenen": changed}
    for name, d in diffs.items():
        arr = np.array(d)
        out[name] = {"n": int(len(arr)), "logloss_fark": round(float(arr.mean()), 6),
                     "ci95": _ci(arr, np.array(days[name]), rng)}
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--no-fetch", action="store_true")
    ap.add_argument("--start", default="2019-08-01")
    ap.add_argument("--end", default="2025-06-15")
    ap.add_argument("--ayrim", default=SPLIT)
    args = ap.parse_args(argv)
    R = _research()
    matches = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False)
    rows = []
    for league, division in R.LEAGUES.items():
        path = R.CACHE / f"{league}.jsonl"
        if not args.no_fetch:
            path = R.fetch(league, dt.date.fromisoformat(args.start), dt.date.fromisoformat(args.end))
        if not path.exists():
            continue
        feats = features([json.loads(line) for line in path.open()])
        joined = R.join_prices(feats, matches, division)
        md = matches[matches.Division == division].set_index(["MatchDate", "FTHome", "FTAway"])
        for j in joined:  # İY skoru (join_prices yalnız tam skoru taşır)
            try:
                hit = md.loc[(j["date"], j["hg"], j["ag"])]
                hit = hit.iloc[0] if isinstance(hit, pd.DataFrame) else hit
                j["hth"], j["hta"] = hit.HTHome, hit.HTAway
            except (KeyError, TypeError, ValueError):
                j["hth"] = j["hta"] = None
        rows += joined
    df = pd.DataFrame(rows)
    if df.empty:
        print("Önbellekte ilk 11 yok; --no-fetch olmadan çalıştır.", file=sys.stderr)
        return 2
    rng = np.random.default_rng(0)
    train = df[df.date < args.ayrim].dropna(subset=R.OPEN_1X2 + R.OPEN_OU)
    effects, raw = fit_effects(train, R.OPEN_1X2, R.OPEN_OU)
    test = df[df.date >= args.ayrim]
    result = {"maclar": int(len(df)), "egitim": int(len(train)), "ayrim": args.ayrim,
              "ligler": sorted(df["div"].unique().tolist()),
              "etki_egitim_yuzde": raw, "etki_kucultulmus": {k: round(v, 4) for k, v in effects.items()}}
    for label, x12, ou in (("acilis", R.OPEN_1X2, R.OPEN_OU), ("kapanis", R.CLOSE_1X2, R.CLOSE_OU)):
        result[label] = evaluate(test.dropna(subset=x12 + ou), x12, ou, effects, rng)
    OUT.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
