#!/usr/bin/env python3
"""Kabul kapısını mevcut araştırma özetleri veya ham JSON üzerinde çalıştır.

    python scripts/kabul_kapisi.py --mevcut-olcumler
    python scripts/kabul_kapisi.py --from-json reports/research/yari_kg_walkforward_2026-11-29.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation.kabul_kapisi import (  # noqa: E402
    GateDecision,
    decide,
    evaluate_gfi_etki_report,
)

GFI_ETKI = ROOT / "reports" / "research" / "gfi_etki_2026-11-28.json"
DEFAULT_OUT = ROOT / "reports" / "research" / "kabul_kapisi_2026-11-29.md"


def _fmt_ci(block: dict | None, key: str) -> str:
    if not block or not block.get(key):
        return "—"
    m = block[key]
    return f"{m['diff']:+.6f} [{m['ci_low']:+.6f}, {m['ci_high']:+.6f}]"


def _decision_row(d: GateDecision) -> str:
    mark = "EVET" if d.promote else "HAYIR"
    return f"| `{d.source or '—'}` | {d.n} | {mark} | {d.reason} |"


def run_existing() -> list[GateDecision]:
    decisions: list[GateDecision] = []
    if GFI_ETKI.is_file():
        payload = json.loads(GFI_ETKI.read_text(encoding="utf-8"))
        decisions.extend(evaluate_gfi_etki_report(payload, source="gfi_etki_2026-11-28"))
    return decisions


def run_from_walkforward(path: Path) -> list[GateDecision]:
    """yari_kg_walkforward JSON'u: cohorts.markets.models altında p/y veya özet + isteğe bağlı arrays."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    decisions: list[GateDecision] = []
    pairs = payload.get("gate_pairs") or []
    for item in pairs:
        decisions.append(
            decide(
                item["p_base"],
                item["p_cand"],
                item["y"],
                fixtures=item.get("fixtures"),
                source=item.get("source", path.name),
            )
        )
    # If compact decisions already computed by the walk-forward script:
    if not decisions and payload.get("gate"):
        for g in payload["gate"]:
            extra = g.get("extra") or {}
            evidence = extra.get("inference_unit") == "fixture" and extra.get("n_fixtures") == g.get("n")
            decisions.append(
                GateDecision(
                    promote=bool(g["promote"]) and evidence,
                    reason=(g["reason"] if evidence or not g["promote"] else
                            "eski raporun maç kimliği kanıtı yetersiz; yeniden hesapla"),
                    n=int(g["n"]),
                    source=g.get("source", path.name),
                )
            )
    return decisions


def render(decisions: list[GateDecision], title: str) -> str:
    lines = [
        f"# {title}",
        "",
        "Kural: yeni katman ancak holdout'ta log-loss %95 GA ile düşerse ve Brier güvenle kötüleşmezse üretime alınır.",
        "Yalnız özet istatistik varsa güven aralığı kurulamaz; terfi yoktur.",
        "",
        "| Kaynak | n | Terfi | Gerekçe |",
        "|---|---:|---|---|",
    ]
    for d in decisions:
        lines.append(_decision_row(d))
    n_yes = sum(1 for d in decisions if d.promote)
    lines += ["", f"Terfi: {n_yes} / {len(decisions)}.", ""]
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser(description="Üretim kabul kapısını çalıştır")
    p.add_argument("--mevcut-olcumler", action="store_true", help="kayıtlı gfi_etki özetine uygula")
    p.add_argument("--from-json", type=Path, default=None, help="walk-forward veya gate JSON")
    p.add_argument("--cikti", type=Path, default=DEFAULT_OUT)
    args = p.parse_args()
    decisions: list[GateDecision] = []
    title = "Kabul kapısı"
    if args.mevcut_olcumler:
        decisions.extend(run_existing())
        title = "Kabul kapısı — mevcut ölçümler (29 Kas 2026)"
    if args.from_json:
        decisions.extend(run_from_walkforward(args.from_json))
        title = f"Kabul kapısı — {args.from_json.name}"
    if not decisions:
        print("Ölçüm bulunamadı. --mevcut-olcumler veya --from-json verin.", file=sys.stderr)
        return 2
    text = render(decisions, title)
    args.cikti.parent.mkdir(parents=True, exist_ok=True)
    args.cikti.write_text(text, encoding="utf-8")
    payload = {"title": title, "decisions": [d.to_dict() for d in decisions]}
    args.cikti.with_suffix(".json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(text)
    print(f"yazıldı: {args.cikti}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
