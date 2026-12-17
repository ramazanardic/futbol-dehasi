"""Faz 6 fiyatsız maç motoru (Dixon-Coles + LightGBM stacking) için canlı gölge kaydı.

Deney motoru üretime kendiliğinden alınmaz (AGENTS.md); önce canlıda, aynı maçlarda İlk Motor (``pro``) ve
Kapanış ile karşılaştırılarak ölçülür. İş ikiye bölünür:

* ``hazirla`` (günde bir, ağır): oynanmış bütün maçlardan gün kapanışlı özellik durumu, son LightGBM modelleri
  ve walk-forward taban tahminleri üzerinde eğitilen stacking meta modelleri. Paket pickle ile önbelleğe yazılır.
* ``record`` (saatlik, hafif): ``pro.jsonl``'de kaydı olan ve başlamamış maçlar için DC ve DC+GBM olasılıklarını
  ``faz6_golge.jsonl``'ye ekler. Paketin eğitim sınırından sonra başlamayan maç kaydedilmez (sızıntı yok).

``report`` yalnız doğrulanmış sonuçlu maçlarda, üç motorun da kaydı olan ortak kümede log-loss ve Brier verir.
Bu kayıt seçim, onay ya da olasılık düzeltmesi üretmez.
"""

from __future__ import annotations

import datetime as dt
import pickle
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from quantfoot.evaluation import ileri_kayit as ik

__all__ = ["KIND", "SURUM", "guncel_maclar", "hazirla", "paket_yaz", "paket_oku", "tahmin", "record", "report"]

KIND = "faz6_golge"
SURUM = "faz6-dcgbm-v1"
ISTAT_KATMANLARI = ("guc", "form", "yari", "lig")
DC_PENCERE_GUN = 730
MS = ("MS 1", "MS X", "MS 2")
UST = "2.5 Üst"
_SEZON_SUTUN = {"Div": "Division", "HomeTeam": "HomeTeam", "AwayTeam": "AwayTeam", "FTHG": "FTHome",
                "FTAG": "FTAway", "HTHG": "HTHome", "HTAG": "HTAway", "HS": "HomeShots", "AS": "AwayShots",
                "HST": "HomeTarget", "AST": "AwayTarget", "HF": "HomeFouls", "AF": "AwayFouls",
                "HC": "HomeCorners", "AC": "AwayCorners", "HY": "HomeYellow", "AY": "AwayYellow",
                "HR": "HomeRed", "AR": "AwayRed"}


# ------------------------------------------------------------------------------------------------ veri
def _sezon_satirlari(kok: Path) -> pd.DataFrame:
    """En yeni ``season_XXXX`` klasöründeki football-data dosyaları, ``matches.csv`` şemasında (yalnız bitenler)."""
    klasorler = sorted(p for p in Path(kok).glob("season_*") if p.is_dir())
    if not klasorler:
        return pd.DataFrame()
    parcalar = []
    for yol in sorted(klasorler[-1].glob("*.csv")):
        try:
            d = pd.read_csv(yol, encoding_errors="replace", low_memory=False)
        except (OSError, ValueError, pd.errors.ParserError):
            continue
        if not {"Div", "Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG"} <= set(d.columns):
            continue
        d = d.dropna(subset=["FTHG", "FTAG", "HomeTeam", "AwayTeam"])
        out = d[[c for c in _SEZON_SUTUN if c in d.columns]].rename(columns=_SEZON_SUTUN)
        out["MatchDate"] = pd.to_datetime(d["Date"], dayfirst=True, errors="coerce")
        parcalar.append(out.dropna(subset=["MatchDate"]))
    return pd.concat(parcalar, ignore_index=True) if parcalar else pd.DataFrame()


def guncel_maclar(maclar: pd.DataFrame, kok: Path | None = None) -> pd.DataFrame:
    """``matches.csv`` + sezon dosyalarındaki daha yeni maçlar; aynı lig/gün/ev sahibi tekrarında ilk kaynak kalır."""
    m = maclar.copy()
    m["MatchDate"] = pd.to_datetime(m["MatchDate"], errors="coerce")
    ek = _sezon_satirlari(kok) if kok is not None else pd.DataFrame()
    if len(ek):
        m = pd.concat([m, ek], ignore_index=True)
    m = m.dropna(subset=["MatchDate", "FTHome", "FTAway", "HomeTeam", "AwayTeam"])
    m = m.drop_duplicates(["Division", "MatchDate", "HomeTeam"], keep="first")
    return m.sort_values(["MatchDate", "Division", "HomeTeam"], kind="stable").reset_index(drop=True)


# ------------------------------------------------------------------------------------------------ eğitim
def _hedefler(t: pd.DataFrame) -> tuple[np.ndarray, np.ndarray]:
    y1 = np.where(t.FTHome > t.FTAway, 0, np.where(t.FTHome == t.FTAway, 1, 2))
    y2 = ((t.FTHome + t.FTAway) > 2.5).astype(int).to_numpy()
    return y1, y2


def _logloss(p: np.ndarray, y: np.ndarray) -> float:
    return float(-np.mean(np.log(np.clip(p[np.arange(len(y)), y], 1e-12, 1.0))))


def hazirla(maclar: pd.DataFrame, *, meta_bas: str = "2024-07-01", isci: int = 3,
            ayar: Any = None) -> dict[str, Any]:
    """Saatlik kayıt için model paketi. ``maclar`` oynanmış maçlar (``guncel_maclar`` çıktısı)."""
    from quantfoot.features.ozellik_katmani import katman_sutunlari, ozellik_tablosu
    from quantfoot.models.dc_walk_forward import dc_oof
    from quantfoot.models.ozellik_gbm import GbmAyar, gbm_egit, walk_forward_gbm
    from quantfoot.models.stacking import StackMeta

    ayar = ayar or GbmAyar()
    m = maclar.sort_values(["MatchDate", "Division", "HomeTeam"], kind="stable").reset_index(drop=True)
    oz, durum = ozellik_tablosu(m, durum_dondur=True)
    istat = [c for k in ISTAT_KATMANLARI for c in katman_sutunlari(oz.columns, k)]
    t = pd.concat([m[["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway"]], oz[istat]], axis=1)
    y1, y2 = _hedefler(t)
    dc = dc_oof(t, meta_bas, pencere_gun=DC_PENCERE_GUN, isci=isci)
    dc1 = dc[["dc_1", "dc_x", "dc_2"]].to_numpy(float)
    dc2 = np.column_stack([1 - dc.dc_ust25, dc.dc_ust25]).astype(float)
    g1 = walk_forward_gbm(t.MatchDate, t[istat], y1, bas=meta_bas, adim_ay=6, ayar=ayar)
    g2 = walk_forward_gbm(t.MatchDate, t[istat], y2, bas=meta_bas, adim_ay=6, ayar=ayar)
    maske = ((t.MatchDate >= pd.Timestamp(meta_bas)).to_numpy() & np.isfinite(dc1).all(1) & np.isfinite(g1).all(1)
             & np.isfinite(g2).all(1))
    if maske.sum() < 1000:
        raise ValueError(f"stacking için yetersiz walk-forward satırı: {int(maske.sum())}")
    meta1 = StackMeta().fit([dc1[maske], g1[maske]], y1[maske])
    meta2 = StackMeta().fit([dc2[maske], g2[maske]], y2[maske])
    son = pd.Timestamp(t.MatchDate.max())
    return {
        "surum": SURUM, "egitim_siniri": son.date().isoformat(), "istat": istat, "durum": durum,
        "gbm_1x2": gbm_egit(t[istat], y1, ayar), "gbm_ou": gbm_egit(t[istat], y2, ayar),
        "meta_1x2": meta1, "meta_ou": meta2,
        "dc_gecmis": t.loc[t.MatchDate > son - pd.Timedelta(days=DC_PENCERE_GUN),
                           ["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway"]].reset_index(drop=True),
        "olcum": {"meta_bas": meta_bas, "meta_n": int(maske.sum()), "mac_n": int(len(t)),
                  "oof_logloss_dc_1x2": _logloss(dc1[maske], y1[maske]),
                  "oof_logloss_gbm_1x2": _logloss(g1[maske], y1[maske])},
    }


def paket_yaz(paket: Mapping[str, Any], yol: Path) -> None:
    yol = Path(yol)
    yol.parent.mkdir(parents=True, exist_ok=True)
    gecici = yol.with_suffix(yol.suffix + ".tmp")
    with gecici.open("wb") as fh:
        pickle.dump({k: v for k, v in paket.items() if not k.startswith("_")}, fh, protocol=pickle.HIGHEST_PROTOCOL)
    gecici.replace(yol)


def paket_oku(yol: Path) -> dict[str, Any]:
    """Yalnız bu deponun iş akışının ürettiği önbellek dosyası okunur (pickle güvenilmeyen girdi için değildir)."""
    with Path(yol).open("rb") as fh:
        paket = pickle.load(fh)  # noqa: S301 - kendi ürettiğimiz önbellek
    if paket.get("surum") != SURUM:
        raise ValueError(f"paket sürümü uyumsuz: {paket.get('surum')}")
    return paket


# ------------------------------------------------------------------------------------------------ tahmin
def _dc_model(paket: dict[str, Any], lig: str):
    onbellek = paket.setdefault("_dc", {})
    if lig in onbellek:
        return onbellek[lig]
    from quantfoot.models.xg_dixon_coles import HybridXGDixonColes, MatchObservation

    g = paket["dc_gecmis"]
    g = g[g.Division == lig]
    model = None
    if len(g) >= 150:
        obs = [MatchObservation(str(r.HomeTeam), str(r.AwayTeam), float(r.FTHome), float(r.FTAway),
                                pd.Timestamp(r.MatchDate).date()) for r in g.itertuples(index=False)]
        try:
            model = HybridXGDixonColes().fit(obs, as_of=dt.date.fromisoformat(paket["egitim_siniri"]))
        except (ValueError, ZeroDivisionError, np.linalg.LinAlgError):
            model = None
    onbellek[lig] = model
    return model


def lig_takimlari(paket: Mapping[str, Any], lig: str, gun: int = 400) -> set[str]:
    g = paket["dc_gecmis"]
    son = pd.Timestamp(paket["egitim_siniri"])
    g = g[(g.Division == lig) & (g.MatchDate > son - pd.Timedelta(days=gun))]
    return set(g.HomeTeam) | set(g.AwayTeam)


def tahmin(paket: dict[str, Any], lig: str, ev: str, dep: str, tarih: Any) -> dict[str, dict[str, float]] | None:
    """Eşlenmiş takım adlarıyla DC ve DC+GBM olasılıkları; tahmin üretilemezse ``None`` (sayı uydurulmaz)."""
    gun = pd.Timestamp(tarih).normalize()
    if gun <= pd.Timestamp(paket["egitim_siniri"]):
        return None  # özellik durumu bu günün sonuçlarını görmüş olabilir
    bilinen = paket.setdefault("_bilinen", {})
    if lig not in bilinen:
        bilinen[lig] = lig_takimlari(paket, lig, DC_PENCERE_GUN)
    if ev not in bilinen[lig] or dep not in bilinen[lig]:
        return None  # yeni çıkan / başka ligden takım: DC önseli tahmin sayılmaz
    model = _dc_model(paket, lig)
    if model is None:
        return None
    try:
        p = model.predict(ev, dep)
    except (KeyError, ValueError, ZeroDivisionError):
        return None
    dc1 = np.array([[p["1x2"]["home"], p["1x2"]["draw"], p["1x2"]["away"]]], float)
    u = float(p["over_under"]["2.5"]["over"])
    dc2 = np.array([[1 - u, u]], float)
    if not (np.isfinite(dc1).all() and np.isfinite(dc2).all()):
        return None
    oz = paket["durum"].ozellik({"Division": lig, "MatchDate": gun, "HomeTeam": ev, "AwayTeam": dep})
    X = pd.DataFrame([oz]).reindex(columns=paket["istat"]).astype(float)
    g1 = paket["gbm_1x2"].predict_proba(X)
    g2 = paket["gbm_ou"].predict_proba(X)
    s1 = paket["meta_1x2"].predict_proba([dc1, g1])[0]
    s2 = paket["meta_ou"].predict_proba([dc2, g2])[0]

    def paz(p1: np.ndarray, ust: float) -> dict[str, float]:
        return {**{k: round(float(v), 4) for k, v in zip(MS, p1, strict=True)}, UST: round(float(ust), 4)}

    return {"dc": paz(dc1[0], u), "dc_gbm": paz(s1, s2[1])}


# ------------------------------------------------------------------------------------------------ kayıt
def record(ledger: ik.Ledger, paket: dict[str, Any], now: dt.datetime, clock: Callable[[], dt.datetime],
           version: str | None, *, diagnostics: dict[str, int] | None = None) -> int:
    """``pro`` kaydı olan, başlamamış ve henüz gölge kaydı olmayan maçları ekler; eklenen satır sayısı döner."""
    from quantfoot.evaluation.pro_forward import team_name

    sayac = diagnostics if diagnostics is not None else {}
    sayac.update(dict.fromkeys(("aday", "onceden_kayitli", "tahmin_satiri_yok", "takim_eslesmedi",
                                "egitim_siniri_sonrasi_degil", "motor_tahmin_uretmedi", "yeni"), 0))
    mevcut = {r.get("id") for r in ledger.read(KIND)}
    tahminler = ik.prematch(ledger.read_canonical("tahminler")[0])
    takimlar: dict[str, set[str]] = {}
    satirlar = []
    gorulen = set()
    for pro in ledger.read("pro"):
        mid, lig = pro.get("id"), pro.get("lig")
        try:
            ko = ik.utc(pro["kickoff_utc"])
        except (KeyError, TypeError, ValueError):
            continue
        if not isinstance(mid, str) or mid in gorulen or ko <= now or not isinstance(lig, str):
            continue
        gorulen.add(mid)
        sayac["aday"] += 1
        if mid in mevcut:
            sayac["onceden_kayitli"] += 1
            continue
        t = tahminler.get(mid)
        if t is None:
            sayac["tahmin_satiri_yok"] += 1
            continue
        if lig not in takimlar:
            takimlar[lig] = lig_takimlari(paket, lig)
        ev, dep = (team_name(t.get(k, ""), takimlar[lig]) for k in ("home", "away"))
        if not ev or not dep or ev == dep:
            sayac["takim_eslesmedi"] += 1
            continue
        gun = ko.astimezone(ik.TSI).date()
        if pd.Timestamp(gun) <= pd.Timestamp(paket["egitim_siniri"]):
            sayac["egitim_siniri_sonrasi_degil"] += 1
            continue
        p = tahmin(paket, lig, ev, dep, gun)
        if p is None:
            sayac["motor_tahmin_uretmedi"] += 1
            continue
        stamp = clock()
        if stamp >= ko:
            continue
        satirlar.append({"id": mid, "kickoff_utc": pro["kickoff_utc"], "lig": lig, "ev": ev, "dep": dep,
                         "kayit_utc": ik.iso(stamp), "egitim_siniri": paket["egitim_siniri"], "model": SURUM,
                         "surum": version, **p})
    sayac["yeni"] = ledger.append(KIND, satirlar) if satirlar else 0
    return sayac["yeni"]


# ------------------------------------------------------------------------------------------------ rapor
def _vektor(d: Mapping[str, Any] | None, anahtarlar: tuple[str, ...]) -> np.ndarray | None:
    if not isinstance(d, Mapping):
        return None
    try:
        v = np.array([float(d[k]) for k in anahtarlar], float)
    except (KeyError, TypeError, ValueError):
        return None
    if not np.isfinite(v).all() or (v < 0).any() or v.sum() <= 0:
        return None
    return v / v.sum()


def ortak_ornek(ledger: ik.Ledger) -> list[dict[str, Any]]:
    """Aynı maçta dört kaydın (DC, DC+GBM, pro, Kapanış) ve doğrulanmış skorun bulunduğu satırlar."""
    golge = {}
    for r in ledger.read(KIND):
        try:
            if ik.utc(r["kayit_utc"]) < ik.utc(r["kickoff_utc"]) and r["id"] not in golge:
                golge[r["id"]] = r
        except (KeyError, TypeError, ValueError):
            continue
    pro = {}
    for r in ledger.read("pro"):
        try:
            if ik.utc(r["kayit_utc"]) < ik.utc(r["kickoff_utc"]) and r["id"] not in pro:
                pro[r["id"]] = r
        except (KeyError, TypeError, ValueError):
            continue
    tahmin_satir, sonuc_satir = ledger.read_canonical("tahminler", "sonuclar")
    out = []
    for j in ik.join(tahmin_satir, sonuc_satir, []):
        mid = j.tahmin["id"]
        g, p = golge.get(mid), pro.get(mid)
        if g is None or p is None or j.ft is None:
            continue
        h, a = j.ft
        kay = {"id": mid, "lig": g.get("lig"), "y1": 0 if h > a else (1 if h == a else 2), "y2": int(h + a > 2)}
        for ad, kaynak in (("dc", g.get("dc")), ("dc_gbm", g.get("dc_gbm")), ("pro", p.get("pro")),
                           ("kapanis", j.tahmin.get("kapanis"))):
            kay[f"{ad}_1x2"] = _vektor(kaynak, MS)
            u = (kaynak or {}).get(UST) if isinstance(kaynak, Mapping) else None
            kay[f"{ad}_ust"] = float(u) if isinstance(u, (int, float)) and 0 < u < 1 else None
        out.append(kay)
    return out


def _metrik(p: list[np.ndarray], y: list[int]) -> tuple[float, float]:
    P, Y = np.array(p), np.array(y)
    oh = np.eye(P.shape[1])[Y]
    return (float(-np.mean(np.log(np.clip(P[np.arange(len(Y)), Y], 1e-12, 1)))),
            float(np.mean(np.sum((P - oh) ** 2, axis=1))))


def report(ledger: ik.Ledger) -> str:
    ornek = ortak_ornek(ledger)
    kayit = len({r.get("id") for r in ledger.read(KIND)})
    satir = ["# Faz 6 fiyatsız maç motoru · canlı gölge kaydı", "",
             f"{SURUM} · {kayit} maç kaydı · {len(ornek)} maç doğrulanmış sonuçla eşleşti.", "",
             "Deney motorudur: seçim, onay ya da olasılık düzeltmesi üretmez. Yalnız maç öncesinde dondurulan ilk kayıt "
             "ölçülür. Karşılaştırma, ilgili bütün motorların kaydı olan ortak maçlarda yapılır. Log-loss ve Brier'de "
             "küçük değer daha iyidir. Üretime alma kararı en az 300 ortak maçtan sonra ve yalnız insan onayıyla "
             "verilir.", ""]
    for baslik, alan, y_alan in (("MS 1X2", "1x2", "y1"), ("2,5 Üst", "ust", "y2")):
        adlar = ("dc", "dc_gbm", "pro", "kapanis") if alan == "1x2" else ("dc", "dc_gbm", "kapanis")
        satir += [f"## {baslik}", "", "| Kıyas kümesi | Maç | Motor | Log-loss | Brier |", "|---|---:|---|---:|---:|"]
        for kume in (("dc", "dc_gbm"), adlar):
            sec = [r for r in ornek if all(r[f"{a}_{alan}"] is not None for a in kume)]
            if not sec:
                satir.append(f"| {' + '.join(kume)} | 0 | — | — | — |")
                continue
            for a in kume:
                if alan == "1x2":
                    p = [r[f"{a}_1x2"] for r in sec]
                else:
                    p = [np.array([1 - r[f"{a}_ust"], r[f"{a}_ust"]]) for r in sec]
                ll, br = _metrik(p, [r[y_alan] for r in sec])
                satir.append(f"| {' + '.join(kume)} | {len(sec)} | {a} | {ll:.4f} | {br:.4f} |")
        satir.append("")
    if not ornek:
        satir.append("Henüz sonuçlanan ortak maç yok.")
    return "\n".join(satir).rstrip() + "\n"

