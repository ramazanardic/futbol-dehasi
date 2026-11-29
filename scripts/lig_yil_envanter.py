#!/usr/bin/env python3
"""matches.csv ve arşiv kataloglarından lig/yıl boşluk envanteri.

    python scripts/lig_yil_envanter.py --damga 2026-11-29
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
IST = ZoneInfo("Europe/Istanbul")
# Modele bilinçli eklenmeyen ligler (data/arsiv/BENIOKU.md, Faz 6).
MODELE_ALINMAYAN = ("HK", "IDN", "KOR", "TPE", "J2")


def inventory(matches_path: Path) -> dict:
    df = pd.read_csv(matches_path, usecols=["Division", "MatchDate", "HTHome", "HTAway", "FTHome", "FTAway"])
    df["MatchDate"] = pd.to_datetime(df["MatchDate"])
    df["year"] = df["MatchDate"].dt.year
    ht = df["HTHome"].notna() & df["HTAway"].notna() & df["FTHome"].notna() & df["FTAway"].notna()
    df["ht_ok"] = ht
    rows = []
    for div, g in df.groupby("Division"):
        years = sorted(int(y) for y in g["year"].unique())
        lo, hi = years[0], years[-1]
        missing = [y for y in range(lo, hi + 1) if y not in set(years)]
        rows.append({
            "division": str(div),
            "n": int(len(g)),
            "ht": int(g["ht_ok"].sum()),
            "ht_pay": round(float(g["ht_ok"].mean()), 4),
            "ilk": g["MatchDate"].min().strftime("%Y-%m-%d"),
            "son": g["MatchDate"].max().strftime("%Y-%m-%d"),
            "ilk_yil": lo,
            "son_yil": hi,
            "eksik_yillar": missing,
            "n_2026": int((g["year"] == 2026).sum()),
            "ht_2026": int(((g["year"] == 2026) & g["ht_ok"]).sum()),
        })
    rows.sort(key=lambda r: r["division"])
    arsiv_ozet = None
    ozet_path = ROOT / "data" / "arsiv" / "ozet.json"
    if ozet_path.is_file():
        arsiv_ozet = json.loads(ozet_path.read_text(encoding="utf-8"))
    eksik_model = []
    eksik_path = ROOT / "data" / "arsiv" / "eksik_ligler_son_2_sezon.csv.gz"
    if eksik_path.is_file():
        e = pd.read_csv(eksik_path)
        if "yarisma" in e.columns:
            for yarisma, gg in e.groupby("yarisma"):
                eksik_model.append({
                    "yarisma": str(yarisma),
                    "n": int(len(gg)),
                    "ilk": str(gg["tarih"].min()) if "tarih" in gg.columns else None,
                    "son": str(gg["tarih"].max()) if "tarih" in gg.columns else None,
                    "iy_olan": int(gg["iy_ev"].notna().sum()) if "iy_ev" in gg.columns else None,
                })
    return {
        "n_mac": int(len(df)),
        "n_lig": int(df["Division"].nunique()),
        "tarih_araligi": [df["MatchDate"].min().strftime("%Y-%m-%d"), df["MatchDate"].max().strftime("%Y-%m-%d")],
        "ht_olan": int(ht.sum()),
        "ligler": rows,
        "arsiv_ozet": {
            "mac": (arsiv_ozet or {}).get("mac"),
            "yarisma": (arsiv_ozet or {}).get("yarisma"),
            "yil_araligi": (arsiv_ozet or {}).get("yil_araligi"),
            "iy_skoru_olan_mac": (arsiv_ozet or {}).get("iy_skoru_olan_mac"),
        } if arsiv_ozet else None,
        "modele_alinmayan_son_2_sezon": eksik_model,
        "modele_alinmayan_kodlar": list(MODELE_ALINMAYAN),
    }


def render(inv: dict, damga: str) -> str:
    now = datetime.now(IST).strftime("%Y-%m-%d %H:%M TSİ")
    lines = [
        f"# Lig/yıl boşluk envanteri ({damga})",
        "",
        f"Üretildi: {now}. Kaynak: `data/matches.csv` (modele giren arşiv) ve `data/arsiv/` katalogları.",
        "Eksik yıl = o ligin ilk ile son yılı arasında maç kaydı olmayan takvim yılı. "
        "Bu, kaynakta maç olmadığı anlamına gelebilir (tatil, pandemi, henüz toplanmamış sezon).",
        "",
        f"- Modele giren maç: {inv['n_mac']} ({inv['tarih_araligi'][0]} – {inv['tarih_araligi'][1]})",
        f"- Lig sayısı: {inv['n_lig']}",
        f"- İY+MS'si olan: {inv['ht_olan']}",
        "",
    ]
    if inv.get("arsiv_ozet"):
        a = inv["arsiv_ozet"]
        lines += [
            "## Geniş arşiv (`data/arsiv/ozet.json`)",
            "",
            f"- {a.get('mac')} maç, {a.get('yarisma')} yarışma, yıl aralığı {a.get('yil_araligi')}, "
            f"İY skoru olan {a.get('iy_skoru_olan_mac')}.",
            "- Bu havuzun tamamı modele girmez; `matches.csv` süzülmüş eğitim setidir.",
            "",
        ]
    lines += [
        "## Ligler (`matches.csv`)",
        "",
        "| Lig | n | İY payı | ilk | son | eksik yıllar | 2026 n (İY) |",
        "|---|---:|---:|---|---|---|---:|",
    ]
    eksik_say = 0
    for r in inv["ligler"]:
        eksik = ", ".join(str(y) for y in r["eksik_yillar"]) if r["eksik_yillar"] else "—"
        if r["eksik_yillar"]:
            eksik_say += 1
        lines.append(
            f"| {r['division']} | {r['n']} | {r['ht_pay']:.1%} | {r['ilk']} | {r['son']} | {eksik} | "
            f"{r['n_2026']} ({r['ht_2026']}) |"
        )
    lines += ["", f"İlk–son aralığında en az bir yılı boş olan lig sayısı: {eksik_say}.", ""]
    lines += [
        "## Modele bilinçli alınmayan (son 2 sezon, toplanmış)",
        "",
        "Faz 6 kararı: HK / IDN / KOR / TPE / J2 eğitim setine girmez; walk-forward olmadan eklenmez.",
        "",
    ]
    if inv["modele_alinmayan_son_2_sezon"]:
        lines += ["| Kod | n | ilk | son | İY olan |", "|---|---:|---|---|---:|"]
        for e in inv["modele_alinmayan_son_2_sezon"]:
            lines.append(f"| {e['yarisma']} | {e['n']} | {e['ilk']} | {e['son']} | {e['iy_olan']} |")
        lines.append("")
    else:
        lines += ["Katalogda satır yok.", ""]
    lines += [
        "## Not",
        "",
        "Bu rapor bir model değişikliği değildir. Boşluklar doldurulursa yeni lig ancak kabul kapısından geçerek üretime girer.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--maclar", type=Path, default=ROOT / "data" / "matches.csv")
    p.add_argument("--damga", default=datetime.now(IST).strftime("%Y-%m-%d"))
    p.add_argument("--cikti", type=Path, default=None)
    args = p.parse_args()
    inv = inventory(args.maclar)
    dest = args.cikti or (ROOT / "reports" / "research" / f"lig_yil_envanter_{args.damga}.md")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(render(inv, args.damga), encoding="utf-8")
    slim = dict(inv)
    dest.with_suffix(".json").write_text(json.dumps(slim, ensure_ascii=False, indent=2), encoding="utf-8")
    print(dest.read_text(encoding="utf-8"))
    print(f"yazıldı: {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
