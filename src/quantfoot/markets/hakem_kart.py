"""Hakemin kart eğilimi: geçmiş tablo, maç hakemi ve üretim kart modeline çarpan.

Ölçüm (``reports/research/hava_hakem_olcum.md``): hakemin önceki maçlardaki sarı kart ortalaması, üretimdeki piyasa
bilgili kart modeline (``korner_kart_piyasa``) örneklem dışında anlamlı ek bilgi getirir (Kart 3,5 Üst t ≈ −6,8).

* Tablo (``data/calibration/hakem_kart.json``): lig + hakem başına önceki maç sayısı ve toplam kart (sarı + kırmızı);
  lig ortalaması. ``scripts/hakem_kart_tablo.py`` 2020+ football-data sezon dosyalarından kurar ve çarpanın gücünü
  (``beta``) üretim modelinin örneklem dışı tahminleri üzerinde öğrenir.
* Canlı: tablo kesiminden sonra biten maçlar en yeni sezon dosyasından eklenir; maçın hakemi football-data
  ``fixtures.csv`` dosyasından gelir (yalnız atanmış ve yayımlanmış hakem; tahmin edilmez).
* Çarpan: ``exp(beta · (log h − log l))``; ``h`` hakemin lig ortalamasına ``K_ONSEL`` maçlık önselle büzülmüş
  ortalaması. Hakemi bilinmeyen maçta çarpan 1'dir (model aynen kalır).
"""

from __future__ import annotations

import io
import json
import math
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable, Mapping

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
TABLO_YOLU = ROOT / "data" / "calibration" / "hakem_kart.json"
ODDS_ROOT = ROOT / "data" / "global_odds" / "latest"
K_ONSEL = 8.0
MIN_LIG = 50
CARPAN_SINIRI = (0.75, 1.33)

__all__ = ["HakemTablosu", "sezon_satirlari", "tablo_kur", "carpan", "fikstur_hakemi", "yukle"]


def hakem_adi(x: Any) -> str:
    return " ".join(str(x).split()) if isinstance(x, str) and x.strip() else ""


def sezon_satirlari(kaynaklar: Iterable[tuple[str, bytes]]) -> pd.DataFrame:
    """football-data sezon CSV'leri (ad, bayt) → Division, t, HomeTeam, AwayTeam, Referee, kart (sarı + kırmızı)."""
    parca = []
    for _, ham in kaynaklar:
        try:
            d = pd.read_csv(io.BytesIO(ham), encoding_errors="replace", low_memory=False)
        except (ValueError, pd.errors.ParserError):
            continue
        if not {"Div", "Date", "HomeTeam", "AwayTeam", "Referee", "HY", "AY"} <= set(d.columns):
            continue
        d = d.dropna(subset=["HY", "AY", "HomeTeam", "AwayTeam"])
        kart = d.HY + d.AY + d.get("HR", 0).fillna(0) + d.get("AR", 0).fillna(0)
        parca.append(pd.DataFrame({"Division": d.Div, "t": pd.to_datetime(d.Date, dayfirst=True, errors="coerce"),
                                   "HomeTeam": d.HomeTeam, "AwayTeam": d.AwayTeam,
                                   "Referee": d.Referee.map(hakem_adi), "kart": kart.astype(float)}))
    if not parca:
        return pd.DataFrame(columns=["Division", "t", "HomeTeam", "AwayTeam", "Referee", "kart"])
    df = pd.concat(parca, ignore_index=True).dropna(subset=["t"])
    df = df[df.t >= "2020-01-01"].drop_duplicates(["Division", "t", "HomeTeam"])
    return df.sort_values(["t", "Division", "HomeTeam"], kind="stable").reset_index(drop=True)


class HakemTablosu:
    """Lig ve hakem başına toplam kart ve maç sayısı; ``ekle`` yalnız biten maçlarla çağrılır."""

    def __init__(self, hakem: Mapping[str, Mapping[str, list[float]]] | None = None,
                 lig: Mapping[str, list[float]] | None = None, kesim: str = "", beta: float = 0.0) -> None:
        self.hakem: dict[str, dict[str, list[float]]] = defaultdict(dict)
        for lg, d in (hakem or {}).items():
            self.hakem[lg] = {k: list(v) for k, v in d.items()}
        self.lig: dict[str, list[float]] = {k: list(v) for k, v in (lig or {}).items()}
        self.kesim = kesim
        self.beta = float(beta)

    def ekle(self, df: pd.DataFrame) -> None:
        for r in df.itertuples(index=False):
            lg = str(r.Division)
            top = self.lig.setdefault(lg, [0.0, 0.0])
            top[0] += float(r.kart)
            top[1] += 1
            if r.Referee:
                h = self.hakem[lg].setdefault(r.Referee, [0.0, 0.0])
                h[0] += float(r.kart)
                h[1] += 1

    def log_oran(self, lig: str, hakem: str) -> tuple[float, int] | None:
        """(log büzülmüş hakem ortalaması − log lig ortalaması, hakemin maç sayısı); bilinmiyorsa None."""
        top = self.lig.get(lig)
        if not hakem or not top or top[1] < MIN_LIG:
            return None
        lo = top[0] / top[1]
        s, n = self.hakem.get(lig, {}).get(hakem, [0.0, 0.0])
        h = (s + K_ONSEL * lo) / (n + K_ONSEL)
        return math.log(h) - math.log(lo), int(n)

    def to_json(self) -> dict[str, Any]:
        return {"kesim": self.kesim, "beta": self.beta, "k_onsel": K_ONSEL,
                "lig": self.lig, "hakem": {k: v for k, v in self.hakem.items() if v}}


def tablo_kur(df: pd.DataFrame, kesim: str, beta: float = 0.0) -> HakemTablosu:
    t = HakemTablosu(kesim=kesim, beta=beta)
    t.ekle(df[df.t < pd.Timestamp(kesim)])
    return t


def carpan(tablo: HakemTablosu, lig: str, hakem: str) -> float:
    oran = tablo.log_oran(lig, hakem_adi(hakem))
    if oran is None or not tablo.beta:
        return 1.0
    lo, hi = CARPAN_SINIRI
    return float(min(max(math.exp(tablo.beta * oran[0]), lo), hi))


def fikstur_hakemi(lig: str | None, ev: str, tarih: Any, yol: Path = ODDS_ROOT / "fixtures.csv") -> str:
    """football-data ``fixtures.csv``: aynı lig, aynı gün ve aynı ev sahibi satırının hakemi; yoksa boş."""
    if not lig or not yol.is_file():
        return ""
    try:
        f = _fikstur(str(yol), yol.stat().st_mtime)
    except (OSError, ValueError):
        return ""
    gun = pd.Timestamp(tarih).normalize()
    adaylar = f[(f.Div == lig) & (f.gun == gun) & (f.HomeTeam == ev)]
    hakemler = {hakem_adi(x) for x in adaylar.Referee} - {""}
    return hakemler.pop() if len(hakemler) == 1 else ""


_FIKSTUR_ONBELLEK: dict[tuple[str, float], pd.DataFrame] = {}


def _fikstur(yol: str, mtime: float) -> pd.DataFrame:
    anahtar = (yol, mtime)
    if anahtar not in _FIKSTUR_ONBELLEK:
        f = pd.read_csv(yol, encoding_errors="replace", low_memory=False, usecols=lambda c: c in {
            "Div", "Date", "HomeTeam", "Referee"})
        if "Referee" not in f:
            f["Referee"] = ""
        f["gun"] = pd.to_datetime(f.Date, dayfirst=True, errors="coerce").dt.normalize()
        _FIKSTUR_ONBELLEK.clear()
        _FIKSTUR_ONBELLEK[anahtar] = f
    return _FIKSTUR_ONBELLEK[anahtar]


def yukle(yol: Path = TABLO_YOLU, odds_root: Path = ODDS_ROOT, once: Any = None) -> HakemTablosu | None:
    """Kayıtlı tablo + kesimden sonra ve ``once`` gününden önce biten sezon dosyası maçları; dosya yoksa None."""
    if not yol.is_file():
        return None
    j = json.loads(yol.read_text(encoding="utf-8"))
    t = HakemTablosu(j.get("hakem"), j.get("lig"), j.get("kesim", ""), j.get("beta", 0.0))
    if once is not None and t.kesim and pd.Timestamp(once).normalize() < pd.Timestamp(t.kesim):
        return None  # tablo istenen günden sonraki maçları içerir: sızıntı olmasın diye kullanılmaz
    klasorler = sorted(p for p in odds_root.glob("season_*") if p.is_dir())
    if klasorler and t.kesim:
        yeni = sezon_satirlari((p.name, p.read_bytes()) for p in sorted(klasorler[-1].glob("*.csv")))
        yeni = yeni[yeni.t >= pd.Timestamp(t.kesim)]
        if once is not None:
            yeni = yeni[yeni.t < pd.Timestamp(once).normalize()]
        t.ekle(yeni)
    return t
