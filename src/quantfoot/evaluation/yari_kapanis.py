"""Nesine'nin yarı pazarı oranları keskin kapanışa göre ne kadar değerliydi (CLV)?

Her maç ve seçim için kapanıştan önce görülen son Nesine oranı alınır ve aynı maçın borsa kapanış adil
olasılığıyla çarpılır: CLV = oran × kapanış adil olasılığı − 1. Pozitif CLV, kapanıştan iyi fiyat demektir.
Satırlar, motorun o Nesine kaydında verdiği beklenen değere (EV) göre ayrılır. Motorun EV'si kapanışı
öngörebiliyorsa yüksek EV bandının CLV'si düşük bandınkinden belirgin biçimde yüksek olur.

Tahmin veya seçim üretmez; yalnız defterdeki kayıtları ölçer.
"""

from __future__ import annotations

import math
from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
from typing import Any

from quantfoot.evaluation import ileri_kayit as IK
from quantfoot.markets.selection_policy import HALF_MIN_EDGE

# Pazar grubu adı -> seçim adları (fiyat alanlarıyla aynı sıra).
GROUPS: dict[str, tuple[str, ...]] = {
    "İY": ("İY 1", "İY X", "İY 2"),
    "İY/MS": tuple(f"İY/MS {x}" for x in IK.HTFT),
    "İY 0.5": ("İY 0.5 Üst", "İY 0.5 Alt"),
    "İY 1.5": ("İY 1.5 Üst", "İY 1.5 Alt"),
    "İY 2.5": ("İY 2.5 Üst", "İY 2.5 Alt"),
    "İY KG": ("İY KG Var", "İY KG Yok"),
}
_GROUP_OF = {label: group for group, labels in GROUPS.items() for label in labels}
# Nesine'nin pazar durumu etiketi (yalnız bunlar için yazılıyor); "açık" dışındaki pazar ölçülmez.
_STATUS = {"İY": "İY", "İY/MS": "İY/MS"}
BANDS = (("yuksek", f"EV ≥ %{HALF_MIN_EDGE * 100:g} (seçim eşiği)"), ("pozitif", f"0 < EV < %{HALF_MIN_EDGE * 100:g}"),
         ("negatif", "EV ≤ 0"), ("yok", "Motor EV'si yok"))


def _band(ev: Any) -> str:
    try:
        v = float(ev)
    except (TypeError, ValueError, OverflowError):
        return "yok"
    if not math.isfinite(v):
        return "yok"
    return "yuksek" if v >= HALF_MIN_EDGE else "pozitif" if v > 0 else "negatif"


def _odds(row: Mapping[str, Any], label: str) -> float | None:
    raw = (row.get("oranlar") or {}).get(label)
    try:
        v = float(raw)
    except (TypeError, ValueError, OverflowError):
        return None
    return v if math.isfinite(v) and v > 1.0 else None


def quotes(nesine: Iterable[Mapping[str, Any]], tahminler: Sequence[Mapping[str, Any]],
           fiyatlar: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Her (maç, seçim) için kapanış görülmeden önceki son Nesine oranı ve o oranın CLV'si."""
    first = IK.prematch(tahminler)
    kickoffs = {mid: row["kickoff_utc"] for mid, row in first.items()}
    closing = IK.closing_prices(fiyatlar, kickoffs)
    fair = {mid: IK.fair_from_prices(row) for mid, row in closing.items()}
    last: dict[tuple[str, str], tuple[Any, dict[str, Any]]] = {}
    for row in nesine:
        mid = row.get("id")
        if mid not in kickoffs or mid not in closing or row.get("fiyat_eski"):
            continue
        if row.get("kickoff_utc") is not None and IK.utc(row["kickoff_utc"]) != IK.utc(kickoffs[mid]):
            continue
        if not IK.pick_matches_fixture(row, kickoffs[mid]):
            continue
        seen = IK.utc(row["kayit_utc"])
        status = row.get("pazar_durum") if isinstance(row.get("pazar_durum"), Mapping) else {}
        for label, group in _GROUP_OF.items():
            if (key := _STATUS.get(group)) and key in status and status[key] != "açık":
                continue
            odds = _odds(row, label)
            p_close = fair[mid].get(label)
            if odds is None or p_close is None:
                continue
            # Kapanış, bu Nesine kaydından SONRA görülmüş olmalı; yoksa kıyas geriye bakar.
            if not IK._seen_after(closing[mid], row["kayit_utc"], label):
                continue
            prev = last.get((mid, label))
            if prev is None or seen > prev[0]:
                last[(mid, label)] = seen, {
                    "id": mid, "pazar": group, "secim": label, "oran": odds, "kayit_utc": row["kayit_utc"],
                    "kapanis_adil": p_close, "clv": odds * p_close - 1.0,
                    "ev": (row.get("ev") or {}).get(label), "bant": _band((row.get("ev") or {}).get(label)),
                }
    return [q for _, q in sorted(last.values(), key=lambda item: (item[1]["id"], item[1]["secim"]))]


def summarize(rows: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Pazar ve EV bandı başına ortalama CLV. Güven aralığı maç ortalamaları üzerinden (aynı maçın
    seçimleri birbirine bağlıdır, tek tek sayılırsa aralık olduğundan dar çıkar)."""
    cells: dict[tuple[str, str], dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    for r in rows:
        cells[(r["pazar"], r["bant"])][r["id"]].append(float(r["clv"]))
    out = []
    for group in GROUPS:
        for band, _ in BANDS:
            by_match = cells.get((group, band))
            if not by_match:
                continue
            values = [v for vs in by_match.values() for v in vs]
            means = [sum(vs) / len(vs) for vs in by_match.values()]
            m = len(means)
            mean = sum(means) / m
            ci = (1.96 * math.sqrt(sum((x - mean) ** 2 for x in means) / (m - 1) / m)) if m > 1 else None
            out.append({"pazar": group, "bant": band, "secim": len(values), "mac": m, "clv": mean, "clv_ci": ci,
                        "pozitif": sum(v > 0 for v in values) / len(values)})
    return out


def render(nesine: Iterable[Mapping[str, Any]], tahminler: Sequence[Mapping[str, Any]],
           fiyatlar: Iterable[Mapping[str, Any]]) -> str:
    rows = quotes(nesine, tahminler, fiyatlar)
    lines = ["# Yarı pazarları: Nesine oranı kapanışa göre (CLV)", "",
             "Her maç ve seçim için kapanış görülmeden önceki son Nesine oranı alınır. CLV = oran × borsa kapanış "
             "adil olasılığı − 1; pozitif değer kapanıştan iyi fiyat demektir. Kapanış, maç başlamadan önce görülen "
             "son keskin borsa fiyatıdır (Smarkets, Matchbook, Polymarket; marjı arındırılmış). ", "",
             "Satırlar motorun o Nesine kaydındaki beklenen değerine (EV) göre ayrılır. Motor kapanışı "
             "öngörebiliyorsa yüksek EV bandının CLV'si düşük bandınkinden belirgin biçimde yüksek olmalıdır. "
             "Ortalama ve ± aralığı maç ortalamalarından hesaplanır. Yarı Motoru'nun kayıtlı seçimlerinin CLV'si "
             "[GENEL.md](GENEL.md) dosyasının seçim bölümündedir.", ""]
    summary = summarize(rows)
    if not summary:
        lines += ["Henüz ölçülebilir kayıt yok: yarı pazarlarının kapanış fiyatı kaydedilmeye yeni başlandı.", ""]
        return "\n".join(lines)
    names = dict(BANDS)
    lines += ["| Pazar | Motor EV | Seçim | Maç | Ort. CLV | CLV > 0 payı |", "|---|---|---:|---:|---:|---:|"]
    for s in summary:
        clv = IK._signed_pct(s["clv"], 2) + (f" ±{IK._pct(s['clv_ci'], 2)[1:]}" if s["clv_ci"] else "")
        lines.append(f"| {s['pazar']} | {names[s['bant']]} | {s['secim']} | {s['mac']} | {clv} | "
                     f"{IK._pct(s['pozitif'])} |")
    lines += ["", "> Az maçlı satırlarda ortalama çok oynaktır; ± aralığı sıfırı içeriyorsa fark kanıt değildir.", ""]
    return "\n".join(lines)
