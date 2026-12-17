"""Milli maç GAS ve Kalman için 2020-01-01 başlangıç durumu (data/milli_baslangic_2020.json) ve ölçümü.

Depo 2020 öncesi maç tutmaz (data/veri_kesimi.json). Bu betik veri kesiminden önceki milli maç dosyasını
(``kaynak_commit``teki data/international_results.csv) yalnız geçici olarak okur, CLI'deki ayarlarla kurulan GAS ve
Kalman'ı 2019-12-31'e kadar oynatır ve sadece modellerin durumunu yazar (quantfoot.models.baslangic_durumu). Kadın
futbolu ve gençlik maçları ``espn_fixture_excluded`` ile dışarıda kalır. Eski maç satırları depoya girmez.

    python scripts/milli_baslangic_2020.py kur     # git geçmişinden eski dosyayı okuyup durumu yazar
    python scripts/milli_baslangic_2020.py olc     # 2024+ ileriye dönük 1X2 log-loss: başlangıç durumlu / sıfırdan
"""
from __future__ import annotations

import argparse
import io
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.fixture_scope import espn_fixture_excluded  # noqa: E402
from quantfoot.models.baslangic_durumu import VARSAYILAN, durum, milli_baslangic_yukle  # noqa: E402
from quantfoot.models.bivariate_poisson import DiagonalBivariatePoisson  # noqa: E402
from quantfoot.models.dixon_coles import TimeDecayedDixonColes  # noqa: E402
from quantfoot.models.gas_poisson import GASPoissonModel  # noqa: E402
from quantfoot.models.kalman import KalmanPoissonModel  # noqa: E402
from quantfoot.models.weibull_copula import frank_copula_score_matrix, weibull_alpha_table, weibull_count_pmf  # noqa: E402

KESIM = pd.Timestamp("2020-01-01")
TEST = pd.Timestamp("2024-01-01")
AGIRLIK = (0.30, 0.25, 0.25, 0.10, 0.10)  # cli._run_intl_slate: DC, Kalman, GAS, çift değişkenli Poisson, Weibull


def modeller() -> tuple[GASPoissonModel, KalmanPoissonModel]:
    """cli._run_intl_slate ile aynı ayarlar."""
    gas = GASPoissonModel(mu0=0.10, home_adv=0.22, persist=0.985, k_att=0.06, k_def=0.06, offseason_days=60,
                          offseason_reversion=0.82)
    kalman = KalmanPoissonModel(mu0=0.10, home_adv=0.22, offseason_days=60, reversion=0.85)
    return gas, kalman


def oku(kaynak: str | Path | io.StringIO) -> pd.DataFrame:
    df = pd.read_csv(kaynak)
    df["date"] = pd.to_datetime(df["date"])
    df = df.dropna(subset=["date", "home_team", "away_team", "home_score", "away_score"]).copy()
    keep = [not espn_fixture_excluded({}, r.home_team, r.away_team, getattr(r, "tournament", None), senior_only=True)
            for r in df.itertuples(index=False)]
    df = df.loc[keep].sort_values("date", kind="stable").reset_index(drop=True)
    df["is_neutral"] = df["neutral"].astype(str).str.upper().eq("TRUE") if "neutral" in df.columns else False
    return df


def oynat(gas: GASPoissonModel, kalman: KalmanPoissonModel, df: pd.DataFrame) -> None:
    for r in df.itertuples(index=False):
        hg, ag = min(float(r.home_score), 5.0), min(float(r.away_score), 5.0)
        gas.update(r.home_team, r.away_team, hg, ag, neutral=bool(r.is_neutral), match_date=r.date)
        kalman.update(r.home_team, r.away_team, hg, ag, match_date=r.date, neutral=bool(r.is_neutral))


def kur(eski: Path | None) -> None:
    commit = json.loads((ROOT / "data" / "veri_kesimi.json").read_text(encoding="utf-8"))["kaynak_commit"]
    if eski is None:
        metin = subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:data/international_results.csv"],
                               check=True, capture_output=True, text=True).stdout
        df = oku(io.StringIO(metin))
    else:
        df = oku(eski)
    df = df[df["date"] < KESIM]
    gas, kalman = modeller()
    oynat(gas, kalman, df)
    VARSAYILAN.write_text(json.dumps({
        "aciklama": "Milli maç GAS ve Kalman'ın 2020-01-01 başlangıç durumu; maç satırı değil, yalnız model durumu.",
        "kaynak_commit": commit,
        "hesap_bitis": "2019-12-31",
        "islenen_mac": len(df),
        "gas": durum(gas),
        "kalman": durum(kalman),
    }, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"{len(df):,} eski maç, {len(gas.att)} takım -> {VARSAYILAN.relative_to(ROOT)}")


def _ll(mat: np.ndarray, sonuc: int) -> float:
    p = np.array([np.tril(mat, -1).sum(), np.trace(mat), np.triu(mat, 1).sum()])
    return float(-np.log(max(p[sonuc] / p.sum(), 1e-12)))


def _kes(mat: np.ndarray, n: int = 11) -> np.ndarray:
    out = np.zeros((n, n))
    k = min(n, mat.shape[0]), min(n, mat.shape[1])
    out[: k[0], : k[1]] = mat[: k[0], : k[1]]
    return out


def olc() -> None:
    df = oku(ROOT / "data" / "international_results.csv")
    df = df[df["date"] >= KESIM].reset_index(drop=True)
    alpha = weibull_alpha_table(1.06, max_n=8)
    sonuc: dict[str, dict[str, list[float]]] = {}
    for ad, tohum in (("sıfırdan", False), ("başlangıç durumlu", True)):
        gas, kalman = modeller()
        if tohum and not milli_baslangic_yukle(gas, kalman):
            raise SystemExit(f"{VARSAYILAN} yok; önce: python scripts/milli_baslangic_2020.py kur")
        ll: dict[str, list[float]] = {"GAS": [], "Kalman": [], "topluluk": []}
        ay = None
        dc = dibp = None
        for r in df.itertuples(index=False):
            if r.date >= TEST:
                m0 = r.date.to_period("M").to_timestamp()
                if m0 != ay:
                    ay = m0
                    tr = df[df["date"] < m0]
                    gun = (tr["date"].max() - tr["date"]).dt.days.to_numpy(float)
                    dc = TimeDecayedDixonColes(xi=0.0012, l2_reg=0.15).fit(
                        tr["home_team"], tr["away_team"], tr["home_score"], tr["away_score"], gun,
                        neutral_venue=tr["is_neutral"], goal_cap=5.0)
                    dibp = DiagonalBivariatePoisson(xi=0.0012, l2_reg=0.18).fit(
                        tr["home_team"], tr["away_team"], np.minimum(tr["home_score"], 5.0),
                        np.minimum(tr["away_score"], 5.0), gun)
                s = 0 if r.home_score > r.away_score else (1 if r.home_score == r.away_score else 2)
                try:
                    m_dc = dc.score_matrix(r.home_team, r.away_team)
                    lam, mu = dc.expected_goals(r.home_team, r.away_team)
                    m_dibp = dibp.score_matrix(r.home_team, r.away_team)
                except (KeyError, ValueError):
                    m_dc = None
                m_kal = kalman.score_matrix(r.home_team, r.away_team, match_date=r.date)
                m_gas = gas.score_matrix(r.home_team, r.away_team, match_date=r.date)
                ll["GAS"].append(_ll(m_gas, s))
                ll["Kalman"].append(_ll(m_kal, s))
                if m_dc is None:
                    ll["topluluk"].append(np.nan)
                else:
                    m_wc = frank_copula_score_matrix(weibull_count_pmf(lam, 1.06, max_n=8, alpha_table=alpha),
                                                     weibull_count_pmf(mu, 1.06, max_n=8, alpha_table=alpha), theta=-0.15)
                    mats = [_kes(m) for m in (m_dc, m_kal, m_gas, m_dibp, m_wc)]
                    ll["topluluk"].append(_ll(sum(w * m for w, m in zip(AGIRLIK, mats, strict=True)), s))
            oynat(gas, kalman, pd.DataFrame([r._asdict()]))
        sonuc[ad] = ll
    rng = np.random.default_rng(0)
    for model in ("GAS", "Kalman", "topluluk"):
        a = np.array(sonuc["sıfırdan"][model])
        b = np.array(sonuc["başlangıç durumlu"][model])
        ok = np.isfinite(a) & np.isfinite(b)
        d = b[ok] - a[ok]
        boot = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(2000)]
        lo, hi = np.percentile(boot, [2.5, 97.5])
        print(f"{model:9s} sıfırdan={a[ok].mean():.5f} başlangıç durumlu={b[ok].mean():.5f} "
              f"fark={d.mean():+.5f} [{lo:+.5f}, {hi:+.5f}] n={ok.sum():,}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("komut", choices=["kur", "olc"])
    ap.add_argument("--eski", type=Path, default=None, help="kur için: eski international_results.csv (yoksa git)")
    args = ap.parse_args()
    if args.komut == "kur":
        kur(args.eski)
    else:
        olc()


if __name__ == "__main__":
    main()
