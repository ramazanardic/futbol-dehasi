"""Faz 5 özellik tablosunu üretir ve kapsama raporu yazar.

    python scripts/ozellik_uret.py            # tablo + rapor
    python scripts/ozellik_uret.py --kisa     # yalnız 2023 sonrası (hızlı deneme)

Tablo ``reports/research/ozellik_cache/ozellikler.pkl`` (depoya girmez, yeniden üretilir); rapor
``reports/research/ozellik_katmani.md``. Özellikler gün kapanışlıdır: bir maçın satırı yalnız önceki günlerin
sonuçlarını görür (``quantfoot.features.ozellik_katmani``).
"""

from __future__ import annotations

import argparse
import datetime as dt
from pathlib import Path
import sys
import time

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.fixture_scope import kadin_disi  # noqa: E402
from quantfoot.features.ozellik_katmani import KATMANLAR, katman_sutunlari, ozellik_tablosu, t60_sutunlari  # noqa: E402

CACHE = ROOT / "reports" / "research" / "ozellik_cache" / "ozellikler.pkl"
RAPOR = ROOT / "reports" / "research" / "ozellik_katmani.md"
KIMLIK = ["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "HTHome", "HTAway",
          "HomeCorners", "AwayCorners", "PSCHome", "PSCDraw", "PSCAway", "PSCOver25", "PSCUnder25",
          "PSHome", "PSDraw", "PSAway", "MaxHome", "MaxDraw", "MaxAway", "OddHome", "OddDraw", "OddAway"]


def yukle(kisa: bool = False) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    maclar = kadin_disi(pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False))
    maclar = maclar.dropna(subset=["FTHome", "FTAway"]).reset_index(drop=True)
    arsiv = pd.read_csv(ROOT / "data" / "arsiv" / "maclar.csv.gz", low_memory=False,
                        usecols=["tarih", "yarisma", "ev", "dep", "hg", "ag"])
    arsiv = kadin_disi(arsiv)
    gol = pd.read_csv(ROOT / "data" / "arsiv" / "gol_dakikalari.csv.gz", low_memory=False)
    if kisa:
        maclar = maclar[maclar.MatchDate >= "2023-01-01"].reset_index(drop=True)
    return maclar, arsiv, gol


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--kisa", action="store_true")
    args = ap.parse_args(argv)
    t0 = time.time()
    maclar, arsiv, gol = yukle(args.kisa)
    oz = ozellik_tablosu(maclar, arsiv=arsiv, gol=gol)
    tablo = pd.concat([maclar[[c for c in KIMLIK if c in maclar]], oz], axis=1)
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    tablo.to_pickle(CACHE)
    sure = time.time() - t0
    t60 = t60_sutunlari(oz.columns)
    md = [f"# Faz 5 özellik katmanı ({dt.date.today().isoformat()})", "",
          f"{len(tablo)} maç, {oz.shape[1]} özellik ({len(t60)} tanesi T-60 uyumlu), üretim {sure:.0f} sn.", "",
          "Kapsama: maçların yüzde kaçında değer var (bir takımın ilk maçlarında form boş kalır; gol dakikası yalnız "
          "eşleşen liglerde; kadro/hakem/hava yalnız canlı tahminde).", "",
          "| Katman | Özellik | Ort. kapsama | En düşük kapsama |", "|---|---:|---:|---:|"]
    for ad in KATMANLAR:
        cs = katman_sutunlari(oz.columns, ad)
        kap = oz[cs].notna().mean()
        md.append(f"| {ad} | {len(cs)} | {kap.mean():.1%} | {kap.min():.1%} (`{kap.idxmin()}`) |")
    md += ["", "Seçili özelliklerin kapsaması:", "", "| Özellik | Kapsama |", "|---|---:|"]
    for c in ["gc_elo_fark", "gc_glicko_belirsizlik", "gc_hucum_ev", "fm_xgf_10_ev", "fm_cf_10_ev",
              "fm_guclu_rakip_ga_dep", "yr_h2_gf_ev", "yr_erken_gf_ev", "lg_sira_oran_ev", "lg_hedefsiz_ev",
              "lg_mac_7g_ev", "lg_dinlenme_ev", "pz_ac_1", "pz_ac_ust25", "pz_kp_1"]:
        md.append(f"| `{c}` | {oz[c].notna().mean():.1%} |")
    RAPOR.write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
