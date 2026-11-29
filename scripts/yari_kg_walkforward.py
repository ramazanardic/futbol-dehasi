#!/usr/bin/env python3
"""2Y KG ve iki yarıda KG için gün-bazlı sızıntısız walk-forward + kabul kapısı.

    python scripts/yari_kg_walkforward.py
    python scripts/yari_kg_walkforward.py --maclar data/matches.csv --damga 2026-11-29
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation.yari_kg_walkforward import (  # noqa: E402
    MARKETS,
    MODELS,
    evaluate,
    load_half_matches,
)

IST = ZoneInfo("Europe/Istanbul")
GFI_REF = {
    "kaynak": "GLOBAL FOOTBALL INTELLIGENCE, state/football_charts_full_benchmark.json",
    "as_of_tsi": "2026-11-29 09:53 TSİ",
    "not": "Farklı arşiv (Football Charts, 76.902 maç); birebir karşılaştırma değil, yalnız yöntem referansı.",
    "holdout_2026": {
        "n": 11426,
        "second_half_btts": {
            "league_empirical": {"brier": 0.197127, "logloss": 0.583283},
            "eb_poisson_blend": {"brier": 0.197063, "logloss": 0.583133},
        },
        "both_halves_btts": {
            "league_empirical": {"brier": 0.052380, "logloss": 0.214368},
            "poisson_split": {"brier": 0.052252, "logloss": 0.213218, "top_decile_lift": 1.6412},
            "eb_poisson_blend": {"brier": 0.052239, "logloss": 0.213007},
        },
    },
}


def _md_metrics(metrics: dict) -> list[str]:
    lines = []
    for cohort, markets in metrics.items():
        lines += [f"## {cohort}", ""]
        for mkt, models in markets.items():
            lines += [f"### {mkt}", "", "| Model | n | taban oran | Brier | log-loss |", "|---|---:|---:|---:|---:|"]
            for mdl, m in models.items():
                if not m or m.get("n") == 0:
                    lines.append(f"| {mdl} | 0 | — | — | — |")
                    continue
                lines.append(
                    f"| {mdl} | {m['n']} | {m['base_rate']:.4f} | {m['brier']:.6f} | {m['logloss']:.6f} |"
                )
            lines.append("")
    return lines


def _md_gates(gates: list[dict]) -> list[str]:
    lines = [
        "## Holdout kabul kapısı (baz = lig ampirik)",
        "",
        "Terfi kuralı: log-loss %95 GA tamamen 0'ın altında ve Brier güvenle kötüleşmiyor.",
        "",
        "| Aday | n | Terfi | Gerekçe |",
        "|---|---:|---|---|",
    ]
    for g in gates:
        mark = "EVET" if g.get("promote") else "HAYIR"
        lines.append(f"| `{g.get('source')}` | {g.get('n')} | {mark} | {g.get('reason')} |")
    lines.append("")
    return lines


def render(out: dict, damga: str) -> str:
    now = datetime.now(IST).strftime("%Y-%m-%d %H:%M TSİ")
    ev = out["evaluated"]
    lines = [
        f"# 2Y KG ve iki yarıda KG — gün-bazlı walk-forward ({damga})",
        "",
        f"Çalıştırma: {now}. Veri: `data/matches.csv` (İY+MS tutarlı maçlar). ",
        "Aynı gün sızıntısı yok; ısınma lig ≥20, takım ≥5 maç. Dev: 2016–2025, holdout: 2026-01-01 sonrası.",
        "Kupon kuralları değişmedi. Üretim bayrağı yalnız kapı EVET derse açılır.",
        "",
        f"- Toplam satır (İY tutarlı): {out['total_rows']}",
        f"- Isınma dışı (tahmin yok): {out['warmup_excluded']}",
        f"- Değerlendirilen dev 2016–2025: {ev.get('dev_2016_2025')}",
        f"- Değerlendirilen holdout 2026: {ev.get('holdout_2026')}",
        "",
        "## GFI referansı (okundu, kopyalanmadı)",
        "",
        f"- {GFI_REF['kaynak']} ({GFI_REF['as_of_tsi']}). {GFI_REF['not']}",
        f"- GFI holdout n={GFI_REF['holdout_2026']['n']}. "
        "2Y KG'de EB karışımı lig bazına göre çok küçük bir Brier/log-loss farkı; "
        "iki yarıda KG'de Poisson/EB ligin biraz önünde (log-loss 0,214368 → 0,213007; terfi etmemişler).",
        "",
    ]
    lines += _md_metrics(out["metrics"])
    lines += _md_gates(out.get("gate") or [])
    if out.get("any_promote"):
        lines += [
            "## Üretim kararı",
            "",
            "En az bir aday holdout kapısını geçti. Üretime alınması ayrı bir bayrak ve kupon kuralı değişikliği gerektirmez;",
            "yalnız ilgili pazarın fiyat hattına, kapı EVET ise, eklenir.",
            "",
        ]
    else:
        lines += [
            "## Üretim kararı",
            "",
            "**Üretime alınmadı.** Holdout'ta lig bazına göre güven aralığını geçen bir iyileşme yok "
            "(veya Brier/banko kuralı tutmadı). Mevcut 2Y KG hattı (`yuksek_oran_modeli` / araştırma modeli) olduğu gibi kalır;",
            "iki yarıda KG için yeni üretim katmanı açılmaz.",
            "",
        ]
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--maclar", type=Path, default=ROOT / "data" / "matches.csv")
    p.add_argument("--damga", default=datetime.now(IST).strftime("%Y-%m-%d"))
    p.add_argument("--cikti", type=Path, default=None)
    args = p.parse_args()
    df = load_half_matches(args.maclar)
    out = evaluate(df)
    out["gfi_reference"] = GFI_REF
    out["as_of_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    out["markets"] = list(MARKETS)
    out["models"] = list(MODELS)
    dest = args.cikti or (ROOT / "reports" / "research" / f"yari_kg_walkforward_{args.damga}.md")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(render(out, args.damga), encoding="utf-8")
    dest.with_suffix(".json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(dest.read_text(encoding="utf-8"))
    print(f"yazıldı: {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
