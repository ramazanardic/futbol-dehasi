#!/usr/bin/env python3
"""Hava ve hakem bilgisinin tahmine katkısı: sızıntısız, walk-forward ölçüm (araştırma; üretimi değiştirmez).

Hakem:
  * Kaynak: football-data.co.uk sezon dosyalarının ``Referee`` sütunu (İngiltere E0–E3, EC; İskoçya SC0–SC3).
  * Özellik: hakemin **o maçtan önceki** maçlarındaki toplam sarı kart ortalaması (lig ortalamasına büzülmüş) ve
    maç sayısı. Takımların önceki maçlardaki kart ortalamaları temel modelde de vardır.
  * Hedef: toplam sarı kart (adet). Poisson modeli, hakemli ve hakemsiz; 3,5 / 4,5 Üst log-loss'u.
Hava:
  * Kaynak: Open-Meteo arşivi (saatlik yağış ve 10 m rüzgâr); kulübün şehri Open-Meteo coğrafi kodlamasıyla.
    Kapsam: Premier League, Championship ve İskoçya Premiership. Başlama saatinde ve sonraki iki saatte toplam yağış,
    ortalama rüzgâr.
  * Hedef: 2,5 Üst ve toplam korner. Kıyas: (a) yalnız kapanış fiyatı (piyasa yeniden kalibrasyonu) ile + hava;
    (b) Faz 7 DC olasılığı ile + hava. Böylece havanın piyasaya ve istatistik modele ek bilgi getirip getirmediği
    ayrı görülür.

Her test sezonu yalnız önceki sezonlarla eğitilir. Fark satır log-loss farkıdır; t ≤ −2 anlamlı iyileşme sayılır.
İndirilen ham dosyalar ``.cache/`` altında kalır (commit edilmez).

    python scripts/hava_hakem_olcum.py        # -> reports/research/hava_hakem_olcum.{json,md}
"""

from __future__ import annotations

import argparse
import io
import json
import sys
import time
from collections import defaultdict, deque
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import poisson

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.models.kapanis_motoru import devig_power_batch  # noqa: E402

CACHE = ROOT / ".cache"
OUT = ROOT / "reports" / "research"
LIGLER = ("E0", "E1", "E2", "E3", "EC", "SC0", "SC1", "SC2", "SC3")
SEZONLAR = ("2021", "2122", "2223", "2324", "2425", "2526", "2627")
HAVA_LIGLERI = ("E0", "E1", "SC0")
UA = {"User-Agent": "quantfoot-research/1.0"}
# Kulüp -> coğrafi kodlamada aranacak şehir (stadyumun bulunduğu yerleşim).
SEHIR = {
    "Arsenal": "London", "Aston Villa": "Birmingham", "Bournemouth": "Bournemouth", "Brentford": "Brentford",
    "Brighton": "Brighton", "Burnley": "Burnley", "Chelsea": "London", "Coventry": "Coventry",
    "Crystal Palace": "Croydon", "Everton": "Liverpool", "Fulham": "London", "Hull": "Kingston upon Hull",
    "Ipswich": "Ipswich", "Leeds": "Leeds", "Leicester": "Leicester", "Liverpool": "Liverpool", "Luton": "Luton",
    "Man City": "Manchester", "Man United": "Manchester", "Newcastle": "Newcastle upon Tyne", "Norwich": "Norwich",
    "Nott'm Forest": "Nottingham", "Nottm Forest": "Nottingham", "Sheffield United": "Sheffield",
    "Southampton": "Southampton", "Sunderland": "Sunderland", "Tottenham": "London", "Watford": "Watford",
    "West Brom": "West Bromwich", "West Ham": "London", "Wolves": "Wolverhampton", "Barnsley": "Barnsley",
    "Birmingham": "Birmingham", "Blackburn": "Blackburn", "Blackpool": "Blackpool", "Bolton": "Bolton",
    "Bristol City": "Bristol", "Cardiff": "Cardiff", "Charlton": "London", "Derby": "Derby",
    "Huddersfield": "Huddersfield", "Lincoln": "Lincoln", "Middlesbrough": "Middlesbrough", "Millwall": "London",
    "Oxford": "Oxford", "Peterboro": "Peterborough", "Plymouth": "Plymouth", "Portsmouth": "Portsmouth",
    "Preston": "Preston", "QPR": "London", "Reading": "Reading", "Rotherham": "Rotherham",
    "Sheffield Weds": "Sheffield", "Stoke": "Stoke-on-Trent", "Swansea": "Swansea", "Wigan": "Wigan",
    "Wrexham": "Wrexham", "Wycombe": "High Wycombe", "Aberdeen": "Aberdeen", "Celtic": "Glasgow",
    "Dundee": "Dundee", "Dundee United": "Dundee", "Falkirk": "Falkirk", "Hamilton": "Hamilton, Scotland",
    "Hearts": "Edinburgh", "Hibernian": "Edinburgh", "Kilmarnock": "Kilmarnock", "Livingston": "Livingston",
    "Motherwell": "Motherwell", "Rangers": "Glasgow", "Ross County": "Dingwall", "St Johnstone": "Perth",
    "St Mirren": "Paisley",
}


# ------------------------------------------------------------------------------------------------ veri
def _indir(url: str, yol: Path) -> bytes | None:
    if yol.exists():
        return yol.read_bytes()
    for deneme in range(4):
        try:
            r = requests.get(url, headers=UA, timeout=60)
            if r.status_code == 200 and r.content:
                yol.parent.mkdir(parents=True, exist_ok=True)
                yol.write_bytes(r.content)
                return r.content
            if r.status_code == 404:
                return None
        except requests.RequestException:
            pass
        time.sleep(2 * (deneme + 1))
    return None


def hakemli_maclar() -> pd.DataFrame:
    parca = []
    for sz in SEZONLAR:
        for lig in LIGLER:
            yerel = ROOT / "data" / "global_odds" / "latest" / f"season_{sz}" / f"{lig}.csv"
            ham = yerel.read_bytes() if yerel.exists() else _indir(
                f"https://www.football-data.co.uk/mmz4281/{sz}/{lig}.csv", CACHE / "fd" / sz / f"{lig}.csv")
            if not ham:
                continue
            d = pd.read_csv(io.BytesIO(ham), encoding_errors="replace", low_memory=False)
            if not {"Referee", "HY", "AY", "FTHG", "FTAG"} <= set(d.columns):
                continue
            d = d.dropna(subset=["FTHG", "FTAG", "HY", "AY", "HomeTeam", "AwayTeam"])
            d["Division"] = lig
            d["t"] = pd.to_datetime(d["Date"], dayfirst=True, errors="coerce")
            parca.append(d)
    df = pd.concat(parca, ignore_index=True).dropna(subset=["t"])
    df = df[df.t >= "2020-01-01"].drop_duplicates(["Division", "t", "HomeTeam"])
    return df.sort_values(["t", "Division", "HomeTeam"], kind="stable").reset_index(drop=True)


def zaman_ici_ozellik(df: pd.DataFrame, k_hakem: float = 8.0, n_takim: int = 20) -> pd.DataFrame:
    """Her maç için yalnız önceki günlerin maçlarından takım ve hakem kart ortalamaları (gün kapanışlı)."""
    takim_al: dict[str, deque] = defaultdict(lambda: deque(maxlen=n_takim))   # takımın gördüğü sarı
    takim_ver: dict[str, deque] = defaultdict(lambda: deque(maxlen=n_takim))  # rakibine gösterilen sarı
    lig_top: dict[str, deque] = defaultdict(lambda: deque(maxlen=600))
    hakem: dict[str, list[float]] = defaultdict(list)
    rows, bekleyen, gun = [], [], None
    for r in df.itertuples(index=False):
        if gun is not None and r.t != gun:
            for b in bekleyen:
                takim_al[b[0]].append(b[2]); takim_al[b[1]].append(b[3])  # noqa: E702
                takim_ver[b[0]].append(b[3]); takim_ver[b[1]].append(b[2])  # noqa: E702
                lig_top[b[4]].append(b[2] + b[3])
                if isinstance(b[5], str) and b[5].strip():
                    hakem[b[5].strip()].append(b[2] + b[3])
            bekleyen = []
        gun = r.t
        lo = float(np.mean(lig_top[r.Division])) if len(lig_top[r.Division]) >= 50 else np.nan

        def ort(q: deque) -> float:
            return float(np.mean(q)) if len(q) >= 5 else np.nan

        ad = r.Referee.strip() if isinstance(r.Referee, str) else ""
        h = hakem.get(ad, [])
        ref = (sum(h) + k_hakem * lo) / (len(h) + k_hakem) if ad and np.isfinite(lo) else np.nan
        rows.append({"lig_ort": lo, "ev_al": ort(takim_al[r.HomeTeam]), "dep_al": ort(takim_al[r.AwayTeam]),
                     "ev_ver": ort(takim_ver[r.HomeTeam]), "dep_ver": ort(takim_ver[r.AwayTeam]),
                     "hakem_ort": ref, "hakem_n": len(h)})
        bekleyen.append((r.HomeTeam, r.AwayTeam, float(r.HY), float(r.AY), r.Division, r.Referee))
    return pd.DataFrame(rows, index=df.index)


# ------------------------------------------------------------------------------------------------ modeller
def _poisson_fit(X: np.ndarray, y: np.ndarray, l2: float = 1e-3) -> np.ndarray:
    Xb = np.column_stack([np.ones(len(X)), X])

    def f(w):
        eta = Xb @ w
        mu = np.exp(eta)
        return float((mu - y * eta).sum() / len(y) + l2 * (w[1:] ** 2).sum()), \
            (Xb.T @ (mu - y)) / len(y) + 2 * l2 * np.r_[0, w[1:]]

    return minimize(f, np.zeros(Xb.shape[1]), jac=True, method="L-BFGS-B").x


def _poisson_pred(w: np.ndarray, X: np.ndarray) -> np.ndarray:
    return np.exp(np.column_stack([np.ones(len(X)), X]) @ w)


def _logit_fit(X: np.ndarray, y: np.ndarray, l2: float = 1e-3) -> np.ndarray:
    Xb = np.column_stack([np.ones(len(X)), X])

    def f(w):
        p = np.clip(expit(Xb @ w), 1e-12, 1 - 1e-12)
        return float(-(y * np.log(p) + (1 - y) * np.log(1 - p)).mean() + l2 * (w[1:] ** 2).sum()), \
            (Xb.T @ (p - y)) / len(y) + 2 * l2 * np.r_[0, w[1:]]

    return minimize(f, np.zeros(Xb.shape[1]), jac=True, method="L-BFGS-B").x


def _logit_pred(w: np.ndarray, X: np.ndarray) -> np.ndarray:
    return expit(np.column_stack([np.ones(len(X)), X]) @ w)


def _sezon(t: pd.Series) -> np.ndarray:
    return np.where(t.dt.month >= 7, t.dt.year, t.dt.year - 1)


def walk_forward(sezon: np.ndarray, X: np.ndarray, y: np.ndarray, fit, pred, ilk: int) -> np.ndarray:
    out = np.full(len(y), np.nan)
    for s in sorted(set(sezon[sezon >= ilk])):
        egit, test = sezon < s, sezon == s
        if egit.sum() < 500:
            continue
        out[test] = pred(fit(X[egit], y[egit]), X[test])
    return out


def ikili_ll(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    p = np.clip(p, 1e-12, 1 - 1e-12)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))


def kiyas(ll_a: np.ndarray, ll_b: np.ndarray) -> dict[str, float]:
    d = ll_b - ll_a
    return {"n": int(len(d)), "ref": float(ll_a.mean()), "yeni": float(ll_b.mean()), "fark": float(d.mean()),
            "t": float(d.mean() / (d.std(ddof=1) / np.sqrt(len(d))))}


# ------------------------------------------------------------------------------------------------ hakem
def hakem_olc(ilk: int) -> dict:
    df = hakemli_maclar()
    oz = zaman_ici_ozellik(df)
    y = (df.HY + df.AY).to_numpy(float)
    ok = oz[["lig_ort", "ev_al", "dep_al", "ev_ver", "dep_ver", "hakem_ort"]].notna().all(1).to_numpy()
    d, oz, y = df[ok].reset_index(drop=True), oz[ok].reset_index(drop=True), y[ok]
    s = _sezon(d.t)
    temel = np.log(oz[["lig_ort", "ev_al", "dep_al", "ev_ver", "dep_ver"]].clip(lower=0.1).to_numpy())
    hk = np.log(oz[["hakem_ort"]].clip(lower=0.1).to_numpy()) - np.log(oz[["lig_ort"]].to_numpy())
    deneyim = (oz["hakem_n"].to_numpy() >= 10)[:, None].astype(float)
    sonuc = {"mac": int(len(y)), "hakem_sayisi": int(d.Referee.nunique()), "ilk_test_sezonu": ilk}
    tahmin = {}
    for ad, X in (("takim", temel), ("takim+hakem", np.column_stack([temel, hk, hk * deneyim]))):
        tahmin[ad] = walk_forward(s, X, y, _poisson_fit, _poisson_pred, ilk)
    m = np.isfinite(tahmin["takim"]) & np.isfinite(tahmin["takim+hakem"])
    ll = {ad: -poisson.logpmf(y[m], mu[m]) for ad, mu in tahmin.items()}
    sonuc["poisson_logpmf"] = kiyas(ll["takim"], ll["takim+hakem"])
    for cizgi in (3.5, 4.5, 5.5):
        yy = (y[m] > cizgi).astype(float)
        p = {ad: poisson.sf(np.floor(cizgi), mu[m]) for ad, mu in tahmin.items()}
        sonuc[f"ust_{cizgi}"] = kiyas(ikili_ll(p["takim"], yy), ikili_ll(p["takim+hakem"], yy))
        sonuc[f"ust_{cizgi}"]["oran"] = float(yy.mean())
    deneyimli = m & (oz["hakem_n"].to_numpy() >= 30)
    if deneyimli.sum() > 200:
        sonuc["poisson_logpmf_deneyimli_hakem"] = kiyas(-poisson.logpmf(y[deneyimli], tahmin["takim"][deneyimli]),
                                                        -poisson.logpmf(y[deneyimli], tahmin["takim+hakem"][deneyimli]))
    w = _poisson_fit(np.column_stack([temel, hk, hk * deneyim]), y)
    sonuc["katsayi_hakem_log"] = float(w[-2] + w[-1])
    return sonuc


def hakem_uretim_olc() -> dict:
    """Hakem, üretimdeki piyasa bilgili kart modeline (korner_kart_piyasa) ek bilgi getiriyor mu?

    Üretim modeli her sezon başında yalnız geçmişle eğitilir (korner_kart_olcum düzeni). Hakem oranı aynı maçlara
    bağlanır; ``logit(p_üretim)`` ile ``logit(p_üretim) + hakem`` sezon bazlı walk-forward lojistikle karşılaştırılır.
    """
    from quantfoot.markets import korner_kart_piyasa as kk

    tum = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"])
    d = kk.prepare(tum.dropna(subset=["FTHome"]))
    bas = ["2023-07-01", "2024-07-01", "2025-07-01", "2099-01-01"]
    parca = []
    for a, b in zip(bas, bas[1:]):
        model = kk.train(d, a, str((pd.Timestamp(a) - pd.DateOffset(years=1)).date()))
        p = d[(d.MatchDate >= a) & (d.MatchDate < b)]
        if len(p):
            parca.append(model.line_probs(p)[["Kart 3.5 Üst", "Kart 4.5 Üst"]])
    pr = pd.concat(parca)
    te = d.loc[pr.index, ["Division", "MatchDate", "HomeTeam", "hk", "ak"]].join(pr)
    hk = hakemli_maclar()
    oz = zaman_ici_ozellik(hk)
    hk = hk.assign(hakem_log=np.log(oz.hakem_ort.clip(lower=0.1)) - np.log(oz.lig_ort.clip(lower=0.1)),
                   hakem_n=oz.hakem_n)
    te = te.merge(hk[["Division", "t", "HomeTeam", "hakem_log", "hakem_n"]].rename(columns={"t": "MatchDate"}),
                  on=["Division", "MatchDate", "HomeTeam"], how="inner").dropna(subset=["hakem_log"])
    s = _sezon(te.MatchDate)
    sonuc = {"mac": int(len(te))}
    for cizgi in ("3.5", "4.5"):
        p = te[f"Kart {cizgi} Üst"].clip(1e-4, 1 - 1e-4).to_numpy()
        y = ((te.hk + te.ak) > float(cizgi)).astype(float).to_numpy()
        lg = np.log(p / (1 - p))[:, None]
        hkx = np.column_stack([lg, te.hakem_log, te.hakem_log * (te.hakem_n >= 10)])
        a = walk_forward(s, lg, y, _logit_fit, _logit_pred, 2024)
        b = walk_forward(s, hkx, y, _logit_fit, _logit_pred, 2024)
        g = np.isfinite(a) & np.isfinite(b)
        sonuc[f"kart_{cizgi}"] = {**kiyas(ikili_ll(a[g], y[g]), ikili_ll(b[g], y[g])),
                                  "uretim_ham": float(ikili_ll(p[g], y[g]).mean())}
    return sonuc


# ------------------------------------------------------------------------------------------------ hava
def koordinatlar() -> dict[str, tuple[float, float]]:
    yol = CACHE / "hava" / "koordinat.json"
    eski = json.loads(yol.read_text()) if yol.exists() else {}
    for sehir in sorted(set(SEHIR.values()) - set(eski)):
        ad, _, bolge = sehir.partition(", ")
        r = requests.get("https://geocoding-api.open-meteo.com/v1/search", headers=UA, timeout=30,
                         params={"name": ad, "count": 10, "country": "GB"}).json().get("results", [])
        r = [x for x in r if not bolge or x.get("admin1") == bolge] or r
        if r:
            eski[sehir] = [r[0]["latitude"], r[0]["longitude"]]
        time.sleep(0.3)
    yol.parent.mkdir(parents=True, exist_ok=True)
    yol.write_text(json.dumps(eski, ensure_ascii=False, indent=1))
    return {k: tuple(v) for k, v in eski.items()}


def saatlik_hava(sehir: str, lat: float, lon: float, bas: str, son: str) -> pd.DataFrame:
    yol = CACHE / "hava" / f"{sehir.replace(' ', '_').replace(',', '')}_{bas}_{son}.json"
    ham = _indir("https://archive-api.open-meteo.com/v1/archive?" + "&".join(
        f"{k}={v}" for k, v in {"latitude": lat, "longitude": lon, "start_date": bas, "end_date": son,
                                "hourly": "precipitation,wind_speed_10m", "timezone": "Europe/London"}.items()), yol)
    j = json.loads(ham)["hourly"]
    return pd.DataFrame({"saat": pd.to_datetime(j["time"]), "yagis": j["precipitation"], "ruzgar": j["wind_speed_10m"]})


def hava_olc(ilk: int) -> dict:
    m = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False)
    m = m[m.Division.isin(HAVA_LIGLERI) & m.MatchTime.notna() & m.HomeTeam.isin(SEHIR)].copy()
    m["t"] = pd.to_datetime(m.MatchDate)
    m["saat"] = pd.to_datetime(m.MatchDate + " " + m.MatchTime.str.slice(0, 5)).dt.floor("h")
    k = koordinatlar()
    bas, son = str(m.t.min().date()), str(min(m.t.max(), pd.Timestamp.today() - pd.Timedelta(days=7)).date())
    hava = {}
    for sehir in sorted({SEHIR[x] for x in m.HomeTeam}):
        if sehir in k:
            h = saatlik_hava(sehir, *k[sehir], bas, son).set_index("saat")
            hava[sehir] = (h.yagis.rolling(3).sum().shift(-2), h.ruzgar.rolling(3).mean().shift(-2))
    yag, ruz = [], []
    for r in m.itertuples(index=False):
        hv = hava.get(SEHIR[r.HomeTeam])
        yag.append(hv[0].get(r.saat, np.nan) if hv else np.nan)
        ruz.append(hv[1].get(r.saat, np.nan) if hv else np.nan)
    m["yagis3s"], m["ruzgar3s"] = yag, ruz
    kp = devig_power_batch(m[["PSCOver25", "PSCUnder25"]].to_numpy(float))[:, 0]
    m["p_ust"] = kp
    tb = pd.read_pickle(ROOT / "reports" / "research" / "ozellik_cache" / "faz7_tabanlar.pkl")
    oz = pd.read_pickle(ROOT / "reports" / "research" / "ozellik_cache" / "ozellikler.pkl")
    oz = oz.sort_values("MatchDate", kind="stable").reset_index(drop=True)
    oz["dc_ust"] = tb["dc_ou"][:, 1]
    oz["t"] = pd.to_datetime(oz.MatchDate)
    m = m.merge(oz[["Division", "t", "HomeTeam", "dc_ust"]], on=["Division", "t", "HomeTeam"], how="left")
    m = m[np.isfinite(m.yagis3s) & np.isfinite(m.ruzgar3s)].reset_index(drop=True)
    y = ((m.FTHome + m.FTAway) > 2.5).astype(float).to_numpy()
    s = _sezon(m.t)
    hv = np.column_stack([np.log1p(m.yagis3s), (m.yagis3s >= 3).astype(float), m.ruzgar3s / 10,
                          (m.ruzgar3s >= 35).astype(float)])
    sonuc = {"mac": int(len(m)), "yagisli_mac_payi_3mm": float((m.yagis3s >= 3).mean()),
             "ruzgarli_mac_payi_35kmh": float((m.ruzgar3s >= 35).mean()), "sehir": len(hava)}
    for ad, p0 in (("kapanis", m.p_ust.to_numpy()), ("dc", m.dc_ust.to_numpy())):
        ok = np.isfinite(p0) & (p0 > 0) & (p0 < 1)
        lg = np.log(p0[ok] / (1 - p0[ok]))[:, None]
        a = walk_forward(s[ok], lg, y[ok], _logit_fit, _logit_pred, ilk)
        b = walk_forward(s[ok], np.column_stack([lg, hv[ok]]), y[ok], _logit_fit, _logit_pred, ilk)
        g = np.isfinite(a) & np.isfinite(b)
        sonuc[f"ust25_{ad}"] = kiyas(ikili_ll(a[g], y[ok][g]), ikili_ll(b[g], y[ok][g]))
    # korner: toplam korner Poisson, takım korner ortalamaları yerine lig sabiti + hava (yalnız hava etkisi)
    kor = (m.HomeCorners + m.AwayCorners).to_numpy(float)
    ok = np.isfinite(kor)
    lig = pd.get_dummies(m.Division).to_numpy(float)
    a = walk_forward(s[ok], lig[ok], kor[ok], _poisson_fit, _poisson_pred, ilk)
    b = walk_forward(s[ok], np.column_stack([lig[ok], hv[ok]]), kor[ok], _poisson_fit, _poisson_pred, ilk)
    g = np.isfinite(a) & np.isfinite(b)
    sonuc["korner_toplam"] = kiyas(-poisson.logpmf(kor[ok][g], a[g]), -poisson.logpmf(kor[ok][g], b[g]))
    gol = (m.FTHome + m.FTAway).to_numpy(float)
    w = _poisson_fit(np.column_stack([np.log(np.clip(m.p_ust.fillna(0.5), 0.05, 0.95)), hv]), gol)
    sonuc["gol_katsayi"] = {"log1p_yagis": float(w[2]), "yagis>=3mm": float(w[3]), "ruzgar_10kmh": float(w[4]),
                            "ruzgar>=35": float(w[5])}
    return sonuc


def rapor(s: dict) -> str:
    def satir(ad: str, k: dict) -> str:
        return f"| {ad} | {k['n']} | {k['ref']:.5f} | {k['yeni']:.5f} | {k['fark']:+.5f} | {k['t']:.2f} |"

    h, w = s["hakem"], s["hava"]
    L = ["# Hava ve hakem: modele katkı ölçümü", "",
         "Sızıntısız: her test sezonu yalnız önceki sezonlarla eğitilir; hakem ve takım ortalamaları yalnız önceki "
         "günlerin maçlarından. Fark = yeni − referans satır log-loss'u (negatif iyi); t ≤ −2 anlamlı.", "",
         f"## Hakem → toplam sarı kart ({h['mac']} maç, {h['hakem_sayisi']} hakem, test {h['ilk_test_sezonu']}+ sezonları)",
         "", "| Ölçüt | Maç | Takım modeli | + hakem | Fark | t |", "|---|---:|---:|---:|---:|---:|",
         satir("Kart adedi (Poisson)", h["poisson_logpmf"])]
    for c in (3.5, 4.5, 5.5):
        L.append(satir(f"Sarı kart {c} Üst (gerçekleşme %{h[f'ust_{c}']['oran'] * 100:.0f})", h[f"ust_{c}"]))
    if "poisson_logpmf_deneyimli_hakem" in h:
        L.append(satir("Kart adedi, ≥30 önceki maçlı hakem", h["poisson_logpmf_deneyimli_hakem"]))
    L += ["", f"Hakem katsayısı (log ölçek, tam veri): {h['katsayi_hakem_log']:+.3f} "
          "(1 = hakemin lig ortalamasına göre farkı birebir yansır).", ""]
    u = s.get("hakem_uretim")
    if u:
        L += [f"### Üretimdeki kart modeline ek ({u['mac']} maç; 2024/25+ test, referans = üretim olasılığının "
              "sezonluk yeniden kalibrasyonu)", "", "| Ölçüt | Maç | Üretim (kalibre) | + hakem | Fark | t |",
              "|---|---:|---:|---:|---:|---:|"]
        for c in ("3.5", "4.5"):
            L.append(satir(f"Kart {c} Üst (ham üretim {u[f'kart_{c}']['uretim_ham']:.5f})", u[f"kart_{c}"]))
        L.append("")
    L += [
          f"## Hava → gol ve korner ({w['mac']} maç, {w['sehir']} şehir; yağışlı ≥3 mm/3 saat "
          f"%{w['yagisli_mac_payi_3mm'] * 100:.1f}, rüzgârlı ≥35 km/s %{w['ruzgarli_mac_payi_35kmh'] * 100:.1f})", "",
          "| Ölçüt | Maç | Referans | + hava | Fark | t |", "|---|---:|---:|---:|---:|---:|",
          satir("2,5 Üst: kapanış fiyatına ek", w["ust25_kapanis"]),
          satir("2,5 Üst: DC modeline ek", w["ust25_dc"]),
          satir("Toplam korner (lig sabiti + hava)", w["korner_toplam"]), "",
          f"Gol katsayıları (Poisson, kapanış fiyatı sabitken): {w['gol_katsayi']}", ""]
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ilk-test", type=int, default=2022, help="ilk test sezonu (başlangıç yılı)")
    args = ap.parse_args(argv)
    s = {"hakem": hakem_olc(args.ilk_test), "hakem_uretim": hakem_uretim_olc(), "hava": hava_olc(args.ilk_test)}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "hava_hakem_olcum.json").write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
    md = rapor(s)
    (OUT / "hava_hakem_olcum.md").write_text(md + "\n", encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
