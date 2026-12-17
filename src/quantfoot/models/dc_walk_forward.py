"""Bütün liglerde aylık yeniden eğitilen Dixon-Coles walk-forward tahminleri (Faz 6 istatistiksel çekirdek).

Her lig ve her ay için model yalnız o ayın başından önceki ``pencere_gun`` günlük lig maçlarıyla eğitilir
(``egitim_kesimi_dogrula``); ayın maçları tahmin edilir. Çıktı 1X2 ve 2,5 Üst olasılığı ile beklenen goller.
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import warnings

import numpy as np
import pandas as pd

from quantfoot.evaluation.zaman_kapisi import egitim_kesimi_dogrula

__all__ = ["ATLAMA_NEDENLERI", "dc_lig_oof", "dc_oof"]

SUTUNLAR = ("dc_1", "dc_x", "dc_2", "dc_ust25", "dc_lh", "dc_la")
# Tahmin edilmeyen ay ve maçların nedenleri; sayımlar çıktının ``attrs["atlanan"]`` sözlüğünde durur.
ATLAMA_NEDENLERI = ("az_egitim_ayi", "kurulamayan_ay", "yeni_takim_maci", "tahmin_hatasi_maci")


def dc_lig_oof(lig_df: pd.DataFrame, bas: str, pencere_gun: int = 730, min_egitim: int = 150) -> pd.DataFrame:
    """Tek lig: indeksi ``lig_df`` ile aynı, ``SUTUNLAR`` sütunlu tahmin tablosu (tahmin edilmeyen NaN).

    Atlanan aylar ve maçlar sessizce kaybolmaz: nedene göre sayıları ``out.attrs["atlanan"]`` içinde döner,
    model kurulamayan aylar için ayrıca uyarı verilir.
    """
    from quantfoot.models.xg_dixon_coles import HybridXGDixonColes, MatchObservation

    d = lig_df.copy()
    d["MatchDate"] = pd.to_datetime(d["MatchDate"])
    out = pd.DataFrame(np.nan, index=d.index, columns=list(SUTUNLAR))
    atlanan = dict.fromkeys(ATLAMA_NEDENLERI, 0)
    lig = str(d["Division"].iloc[0]) if "Division" in d.columns and len(d) else "?"
    aylar = pd.date_range(pd.Timestamp(bas), d["MatchDate"].max() + pd.offsets.MonthBegin(1), freq="MS")
    for b0, b1 in zip(aylar[:-1], aylar[1:], strict=True):
        test = d[(d.MatchDate >= b0) & (d.MatchDate < b1)]
        egit = d[(d.MatchDate < b0) & (d.MatchDate >= b0 - pd.Timedelta(days=pencere_gun))]
        if test.empty:
            continue
        if len(egit) < min_egitim:
            atlanan["az_egitim_ayi"] += 1
            continue
        egitim_kesimi_dogrula(egit.MatchDate, b0, etiket="DC walk-forward")
        obs = [MatchObservation(str(r.HomeTeam), str(r.AwayTeam), float(r.FTHome), float(r.FTAway), r.MatchDate.date())
               for r in egit.itertuples(index=False)]
        try:
            model = HybridXGDixonColes().fit(obs, as_of=(b0 - pd.Timedelta(days=1)).date())
        except (ValueError, ZeroDivisionError, np.linalg.LinAlgError) as exc:
            atlanan["kurulamayan_ay"] += 1
            warnings.warn(
                f"DC walk-forward: {lig} {b0.date()} ayı için model kurulamadı ({type(exc).__name__}: {exc}); "
                f"{len(test)} maç tahminsiz kaldı.",
                RuntimeWarning,
                stacklevel=2,
            )
            continue
        bilinen = {o.home for o in obs} | {o.away for o in obs}
        for i, r in zip(test.index, test.itertuples(index=False), strict=True):
            if r.HomeTeam not in bilinen or r.AwayTeam not in bilinen:
                atlanan["yeni_takim_maci"] += 1
                continue  # yeni çıkan takım: tahmin uydurulmaz
            try:
                p = model.predict(str(r.HomeTeam), str(r.AwayTeam))
                lh, la = model.expected_goals(str(r.HomeTeam), str(r.AwayTeam))
            except (KeyError, ValueError, ZeroDivisionError):
                atlanan["tahmin_hatasi_maci"] += 1
                continue
            x = p["1x2"]
            out.loc[i] = [x["home"], x["draw"], x["away"], p["over_under"]["2.5"]["over"], lh, la]
    out.attrs["atlanan"] = atlanan
    return out


def _is(arg: tuple[pd.DataFrame, str, int]) -> pd.DataFrame:
    return dc_lig_oof(*arg)


def dc_oof(maclar: pd.DataFrame, bas: str, *, pencere_gun: int = 730, isci: int = 3) -> pd.DataFrame:
    """Bütün ligler için ``dc_lig_oof``; indeks ``maclar`` ile aynı."""
    gerekli = ["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway"]
    baslangic = pd.Timestamp(bas) - pd.Timedelta(days=pencere_gun + 1)
    d = maclar[gerekli][pd.to_datetime(maclar["MatchDate"]) >= baslangic]
    isler = [(g, bas, pencere_gun) for _, g in d.groupby("Division")]
    with ProcessPoolExecutor(max_workers=isci) as ex:
        parcalar = list(ex.map(_is, isler))
    atlanan = dict.fromkeys(ATLAMA_NEDENLERI, 0)
    for parca in parcalar:
        for k, v in parca.attrs.get("atlanan", {}).items():
            atlanan[k] = atlanan.get(k, 0) + int(v)
    out = pd.concat(parcalar) if parcalar else pd.DataFrame(columns=list(SUTUNLAR))
    out = out.reindex(maclar.index)
    out.attrs = {"atlanan": atlanan}
    if atlanan["kurulamayan_ay"]:
        # İşçi süreçlerindeki uyarılar ana sürece ulaşmaz; toplamı burada bir kez daha söyle.
        warnings.warn(
            f"DC walk-forward: {atlanan['kurulamayan_ay']} lig-ayında model kurulamadı, o maçlar tahminsiz.",
            RuntimeWarning,
            stacklevel=2,
        )
    return out

