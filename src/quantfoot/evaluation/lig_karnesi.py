"""Lig karnesi: ileriye dönük kayıttaki Nesine değer seçimlerinin lig lig ölçümü ve kaybettiren ligi dışlama kuralı.

Kaynak: ``data/ileri_kayit`` (``secimler.jsonl``'daki ``deger`` seçimleri + ``uyari.jsonl``'daki anlık uyarılar).
Her seçim kapanış fiyatına göre ölçülür (CLV = alınan oran × kapanış adil olasılığı − 1); kâr sabit 1 birimdir.

Dışlama kuralı (değer listesi ve anlık uyarılar için)
- Ligin kapanış fiyatı bilinen en az ``MIN_N`` değer seçimi olmalı. Geçmiş vekil ölçümde (football-data, 2023+)
  seçim başına CLV'nin standart sapması ~%11; 50 seçimde ortalamanın standart hatası ~%1,5 olur. Daha az örnekte
  hiçbir lig dışlanmaz.
- Ortalama CLV'nin %95 güven aralığının üst sınırı sıfırın altında olmalı (ortalama + 1,96 × SE < 0). Yani yalnız
  kapanış fiyatını düzenli ve belirgin biçimde kaybettiren lig çıkar; şans eseri kötü giden lig çıkmaz.
- Kâr/zarar kurala girmez: 50 seçimde sabit bahis getirisinin aralığı ±%40 civarındadır, kanıt değildir.
- Kural her özet çalışmasında baştan hesaplanır. Dışlanan ligin seçimleri defterde ölçülmeye devam eder
  (``lig_disi`` alanıyla); ortalama düzelirse lig kendiliğinden geri döner.

Lig adı Nesine bülteninin lig adıdır (``lig_adi``); eski satırlarda yoksa tahmin satırının ``lig`` alanı, o da yoksa
"bilinmiyor" (bu grup hiçbir zaman dışlanmaz).
"""

from __future__ import annotations

import json
import math
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[3]
KARNE_PATH = ROOT / "reports" / "ileri_kayit" / "lig_karnesi.json"
MIN_N = 50             # dışlama için gereken en az kapanışlı değer seçimi
Z = 1.96               # %95 aralık
DEGER_TURLERI = ("deger", "uyari")
BILINMIYOR = "bilinmiyor"


def lig_adi(pick: Mapping[str, Any], tahmin: Mapping[str, Any] | None = None) -> str:
    name = str(pick.get("lig_adi") or (tahmin or {}).get("lig") or "").strip()
    return name or BILINMIYOR


def _ci(xs: Sequence[float]) -> float | None:
    if len(xs) < 2:
        return None
    m = sum(xs) / len(xs)
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))
    return Z * sd / math.sqrt(len(xs))


def ozet(settled: Iterable[Mapping[str, Any]], tahminler: Iterable[Mapping[str, Any]] = (), *,
         min_n: int = MIN_N) -> list[dict[str, Any]]:
    """Lig başına değer seçimi ölçümü (``settle_picks`` çıktısı üstünden) ve dışlama kararı. CLV'ye göre azalan.

    Aynı maç ve seçim hem değer listesinde hem uyarıda varsa bir kez sayılır (önce kaydedilen)."""
    first_t = {}
    for t in tahminler:
        first_t.setdefault(t["id"], t)
    groups: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    seen: set[tuple] = set()
    for p in sorted(settled, key=lambda r: str(r.get("kayit_utc") or "")):
        if p.get("tur") not in DEGER_TURLERI:
            continue
        key = (p.get("id"), p.get("secim"))
        if key in seen:
            continue
        seen.add(key)
        groups[lig_adi(p, first_t.get(p.get("id")))].append(p)
    out = []
    for lig, ps in groups.items():
        clvs = [float(p["clv"]) for p in ps if p.get("clv") is not None]
        done = [p for p in ps if p.get("kar") is not None]
        profits = [float(p["kar"]) for p in done]
        clv = sum(clvs) / len(clvs) if clvs else None
        ci = _ci(clvs)
        dislandi = (lig != BILINMIYOR and len(clvs) >= min_n and clv is not None and ci is not None
                    and clv + ci < 0)
        out.append({"lig": lig, "secim": len(ps), "clv_n": len(clvs),
                    "clv": round(clv, 5) if clv is not None else None,
                    "clv_ci": round(ci, 5) if ci is not None else None,
                    "sonuclanan": len(done), "tutan": sum(1 for p in done if p.get("tuttu")),
                    "kar": round(sum(profits), 4),
                    "roi": round(sum(profits) / len(done), 5) if done else None,
                    "dislandi": dislandi})
    out.sort(key=lambda r: (r["clv"] is None, -(r["clv"] or 0.0), r["lig"]))
    return out


def karne_json(rows: Sequence[Mapping[str, Any]], min_n: int = MIN_N) -> str:
    body = {"kural": f"kapanışlı değer seçimi ≥ {min_n} ve ortalama CLV'nin %95 üst sınırı < 0 ise lig dışlanır",
            "dislanan": sorted(r["lig"] for r in rows if r["dislandi"]), "ligler": list(rows)}
    return json.dumps(body, ensure_ascii=False, indent=1, sort_keys=True) + "\n"


def _pct(x: float | None, nd: int = 1, signed: bool = True) -> str:
    if x is None:
        return "-"
    sign = ("+" if x >= 0 else "−") if signed else ""
    return f"{sign}%{abs(100 * x):.{nd}f}"


def render(rows: Sequence[Mapping[str, Any]], min_n: int = MIN_N) -> str:
    lines = ["# Lig karnesi: Nesine değer seçimleri lig lig", "",
             "Değer listesi ve anlık uyarı seçimlerinin (Nesine oranı > keskin adil oran) lig bazında ölçümü. Kaynak: "
             "`data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py --adim ozet`, kural: "
             "`src/quantfoot/evaluation/lig_karnesi.py`.", "",
             f"Kural: kapanış fiyatı bilinen en az {min_n} seçimi olan ve ortalama CLV'sinin %95 aralığının üst sınırı "
             "sıfırın altında kalan lig değer listesinden ve uyarılardan çıkar. Daha az örnekte hiçbir lig çıkmaz; "
             "çıkan ligin seçimleri ölçülmeye devam eder, düzelirse geri döner. Kâr/zarar kurala girmez.", ""]
    if not rows:
        return "\n".join(lines + ["Henüz değer seçimi yok.", ""])
    out = [r for r in rows if r["dislandi"]]
    lines.append("Dışlanan lig: " + (", ".join(r["lig"] for r in out) if out else "yok") + ".")
    lines += ["", "| Lig | Seçim | Kapanışlı | Ort. CLV (±%95) | Sonuçlanan | Tutan | Kâr (birim) | ROI | Durum |",
              "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |"]
    for r in rows:
        clv = _pct(r["clv"], 2) + (f" ±{_pct(r['clv_ci'], 2, signed=False)}" if r.get("clv_ci") is not None else "")
        if r["dislandi"]:
            durum = "dışlandı"
        elif r["clv_n"] < min_n:
            durum = f"örnek az ({r['clv_n']}/{min_n})"
        else:
            durum = "listede"
        lines.append(f"| {r['lig']} | {r['secim']} | {r['clv_n']} | {clv} | {r['sonuclanan']} | {r['tutan']} | "
                     f"{r['kar']:+.2f} | {_pct(r['roi'])} | {durum} |")
    lines.append("")
    return "\n".join(lines)


def dislanan_ligler(path: Path | str = KARNE_PATH) -> set[str]:
    """Son karnedeki dışlanan ligler; ``selection_policy.LIG_DISLAMA`` kapalıysa (şu an) boş küme.

    Dosya yoksa ya da bozuksa da boş küme (hiçbir lig dışlanmaz)."""
    from quantfoot.markets.selection_policy import LIG_DISLAMA

    if not LIG_DISLAMA:
        return set()
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        return {str(x) for x in data.get("dislanan") or []}
    except (OSError, ValueError, AttributeError):
        return set()


def yaz(ledger, out_dir: Path | str, min_n: int = MIN_N) -> list[Path]:
    """``LIGLER.md`` ve ``lig_karnesi.json``'u defterden yeniden üretir; yalnız içerik değiştiyse yazar."""
    from quantfoot.evaluation import ileri_kayit as IK

    t, s, f, sec, alerts = ledger.read_canonical("tahminler", "sonuclar", "fiyatlar", "secimler", "uyari")
    picks = [p for p in sec if p.get("tur") == "deger"]
    picks += [u for u in alerts if u.get("id")]
    rows = ozet(IK.settle_picks(picks, t, s, f), t, min_n=min_n)
    out_dir = Path(out_dir)
    written = []
    for name, text in (("LIGLER.md", render(rows, min_n)), ("lig_karnesi.json", karne_json(rows, min_n))):
        path = out_dir / name
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            written.append(path)
    return written
