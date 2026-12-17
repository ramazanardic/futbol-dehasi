#!/usr/bin/env python3
"""20 bahis ailesi için sistem geneli Nesine pazar ve seçenek kapsamı denetimi.

Veri kaynağı: ``data/nesine_kayit/`` içindeki tüm doğrulanmış erkek futbol maçları.
Çıktılar: ``reports/research/pazar_kapsami_20_aile.csv`` ve ``docs/PAZAR_KAPSAMI_20_AILE.md``.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from quantfoot.data.fixture_scope import excluded  # noqa: E402
from quantfoot.evaluation import nesine_kayit as NK  # noqa: E402
from quantfoot.markets.market_book import build_market_book, flatten_nesine_goals  # noqa: E402
from quantfoot.markets.nesine_deger import extended_markets, half_markets  # noqa: E402


FAMILIES = (
    (1, "Maç Sonucu"),
    (2, "Çifte Şans"),
    (3, "Beraberlikte İade"),
    (4, "Alt/Üst"),
    (5, "Toplam Gol Aralığı"),
    (6, "Tek/Çift"),
    (7, "Karşılıklı Gol"),
    (8, "Avrupa Handikabı"),
    (9, "Asya Handikabı / Asya Alt-Üst"),
    (10, "Doğru Skor"),
    (11, "İlk Yarı"),
    (12, "İkinci Yarı"),
    (13, "İY/MS"),
    (14, "Takım Golleri"),
    (15, "Gol Zamanı"),
    (16, "Golcü"),
    (17, "Oyuncu Özel"),
    (18, "Korner"),
    (19, "Kart"),
    (20, "Kombine Bahisler"),
)

# Doğrulanmış MTID ve pazar adı anahtarlarıyla 20 aile sınıflandırması
def classify_market(mtid: str, title: str) -> tuple[int, str]:
    t = title.casefold()
    if mtid in ("701", "702", "703", "704", "705", "738", "739", "750", "755") or (
        "oyuncu" in t and ("gol" in t or "hat-trick" in t)
    ):
        return (16, "Golcü")
    if "korner" in t or mtid in ("216", "218", "220", "222", "224", "338", "340", "601", "602", "798", "799"):
        return (18, "Korner")
    if mtid in ("749", "752", "775", "776", "777", "778", "781") or "maç skoru" in t:
        return (10, "Doğru Skor")
    if mtid in ("753", "779", "780", "751", "782") or "1. yarı skoru" in t or "1. yarı gol sayısı" in t:
        return (11, "İlk Yarı")
    if (len(mtid) >= 3 and mtid.startswith("7")) or "oyuncu" in t:
        return (17, "Oyuncu Özel")
    if "kart" in t or mtid in ("301",):
        return (19, "Kart")
    if mtid in ("5", "143") or "ilk yarı/maç sonucu" in t or "ilk yarı / maç skoru" in t:
        return (13, "İY/MS")
    if mtid in ("1", "53") or t == "maç sonucu":
        return (1, "Maç Sonucu")
    if mtid in ("3", "8", "10", "55", "62", "65") or "çifte şans" in t:
        return (2, "Çifte Şans")
    if "beraberlikte iade" in t:
        return (3, "Beraberlikte İade")
    if mtid in ("49", "109", "450") or "tek/çift" in t:
        return (6, "Tek/Çift")
    if "handikap" in t or mtid in ("6", "60", "144", "148", "268"):
        return (8, "Avrupa Handikabı")
    if mtid in ("414", "342", "343", "272", "446", "410", "416", "459") or (
        " ve " in t and any(w in t for w in ("alt/üst", "karşılıklı gol", "kazanır", "gol"))
    ):
        return (20, "Kombine Bahisler")
    if mtid in ("48", "108", "95", "291") or any(w in t for w in ("sıradaki gol", "ilk golü", "en çok gol olacak yarı", "hangi yarıda daha çok")):
        return (15, "Gol Zamanı")
    if any(w in t for w in ("ev sahibi", "deplasman")):
        return (14, "Takım Golleri")
    if mtid in ("38", "287", "359", "368", "452", "599", "801") or "karşılıklı gol" in t:
        return (7, "Karşılıklı Gol")
    if mtid in ("43", "44", "45") or "gol aralığı" in t or "gol sayısı" in t:
        return (5, "Toplam Gol Aralığı")
    if mtid in ("7", "14", "15", "61", "69", "70", "71", "209", "455", "457") or "1. yarı" in t or "1.y" in t:
        return (11, "İlk Yarı")
    if mtid in ("9", "64", "281") or "2. yarı" in t or "her iki yarı" in t:
        return (12, "İkinci Yarı")
    if "alt/üst" in t or mtid in ("11", "12", "13", "155", "156", "207", "581"):
        return (4, "Alt/Üst")
    return (20, "Kombine Bahisler")


FAMILY_POLICY = {
    1: ("Pinnacle/Borsa + Kapanış + İlk Motor", "Yüksek (Tam veri)", "Keskin fiyata göre değer (eşikler selection_policy dosyasından)"),
    2: ("MarketBook (sadece iç tutarlılık)", "Var", "Kapanış/Yarı motoru + Nesine MTID 3/8"),
    3: ("MarketBook / Asian Outcome", "Nesine standart bültende sınırlı", "Bilgi / model desteği"),
    4: ("Kapanış + Yarı + MarketBook + İlk Motor", "Yüksek (Tam veri)", "Resmî kasa onayı (2.5) / Model tahmini"),
    5: ("MarketBook (0-1, 2-3, 4-5, 6+)", "Tam skor verisi", "Günlük MarketBook + İleri ölçüm aktif"),
    6: ("MarketBook (sadece iç tutarlılık)", "Var", "Kapanış/Yarı motoru + Nesine MTID 450"),
    7: ("Kapanış + Yarı + MarketBook + İlk Motor", "Tam skor verisi", "Günlük + İleri piyasa ölçümü aktif"),
    8: ("MarketBook (Hnd(-3..+3))", "Nesine MTID 268 açık, keskin oran yok", "Model tahmini (kasa onayı yok)"),
    9: ("MarketBook (Asya Handikabı & Alt/Üst)", "Nesine standart bültende yok", "Model desteği var, Nesine'de kapalı"),
    10: ("Kapanış + Yarı + MarketBook (0-0..6-6)", "Tam skor verisi", "Günlük rapor Top-3/Top-2 + İleri izleme"),
    11: ("Yarı Motoru + MarketBook + İlk Motor", "İY skorlu arşiv", "Resmî kasa onayı (≥%5 EV) / Model tahmini"),
    12: ("Yarı Motoru + MarketBook + İlk Motor", "İY/MS arşiv", "Günlük + İleri piyasa (MTID 9) aktif"),
    13: ("Yarı Motoru + MarketBook", "İY/MS arşiv", "Resmî kasa onayı (≥%5 EV)"),
    14: ("Kapanış + Yarı + MarketBook", "Tam skor verisi", "Günlük MarketBook + İleri piyasa aktif"),
    15: ("MarketBook (Gol Zamanı + En Çok Gol Yarı)", "Dakika verisi sonuclar.jsonl'da yok", "Yalnız En Çok Gol Yarı ileri ölçümde"),
    16: ("PlayerMarkets (yalnız PlayerProfile ile)", "Ücretsiz ilk11+şut/dakika/keskin oran yok", "VERİ EKSİK — otomatik uydurma yapılmaz"),
    17: ("PlayerMarkets (yalnız PlayerProfile ile)", "Ücretsiz oyuncu istatistik/oran yok", "VERİ EKSİK — otomatik uydurma yapılmaz"),
    18: ("Korner/Kart LightGBM v2 + MarketBook", "Korner arşivi var, keskin oran yok", "Yalnız Model tahmini (resmî kasa onayı yok)"),
    19: ("Korner/Kart LightGBM v2 + CardDistribution", "Arşiv kart adedi; Nesine kart puanı", "Yalnız Model tahmini (birim farkı uyarısı)"),
    20: ("MarketBook + Kapanış/Yarı ortak dağılımı", "Ortak skor/yarı verisi", "Günlük Model tahmini + İleri piyasa aktif"),
}


def run_audit(out_csv: Path, out_md: Path) -> pd.DataFrame:
    defs = NK.pazar_tanimlari()
    ogr = NK.ogrenilen_adlar()

    # Örnek MarketBook seçenek sayısı (standart maç + kadrosuz)
    sample_book = build_market_book(1.55, 1.15, league="eng.1", division="E0")
    nes_goals = flatten_nesine_goals(sample_book)
    family_keys_map = {
        1: "1. Maç Sonucu",
        2: "2. Çifte Şans",
        3: "3. Beraberlikte İade",
        4: "4. Alt/Üst",
        5: "5. Toplam Gol Aralığı",
        6: "6. Tek/Çift",
        7: "7. Karşılıklı Gol",
        8: "8. Avrupa Handikabı",
        9: "9. Asya Handikabı",
        10: "10. Doğru Skor",
        11: "11. İlk Yarı",
        12: "12. İkinci Yarı",
        13: "13. İY/MS",
        14: "14. Takım Golleri",
        15: "15. Gol Zamanı",
        18: "18. Korner",
        19: "19. Kart",
        20: "20. Kombine",
    }

    rows = NK.oku()
    by_code: dict[str, dict] = {}
    for r in rows:
        code = str(r.get("kod") or r.get("id") or "")
        if not code or excluded(r):
            continue
        m = by_code.setdefault(code, {"p": {}, "ad": {}})
        for k, v in (r.get("p") or {}).items():
            if v is None:
                m["p"].pop(k, None)
            else:
                m["p"][k] = v
        for k, v in (r.get("ad") or {}).items():
            m["ad"][k] = v

    # Sistem geneli Nesine pazar ve seçenek sayıları + aile dökümü
    total_matches = 0
    total_p_keys = set()
    total_mtids = set()
    total_options = 0
    covered_options = 0

    fam_matches: dict[int, set[str]] = defaultdict(set)
    fam_mtids: dict[int, set[str]] = defaultdict(set)
    fam_options: dict[int, int] = defaultdict(int)
    fam_covered_options: dict[int, int] = defaultdict(int)

    for code, m in by_code.items():
        if not m["p"]:
            continue
        total_matches += 1
        # Yeniden sentetik MA listesi kurup extended_markets & half_markets kapsamasını test et
        ma = []
        for pkey, odds_list in m["p"].items():
            mtid, _, sov = pkey.partition("|")
            mtid_val = int(mtid) if mtid.isdigit() else mtid
            labels = (m["ad"].get(pkey) or m["ad"].get(mtid) or {}).get("s") or []
            oca = []
            for i, o in enumerate(odds_list):
                if o is None:
                    continue
                entry = {"N": i + 1, "O": o}
                if i < len(labels) and labels[i]:
                    entry["ON"] = labels[i]
                oca.append(entry)
            if not oca:
                continue
            item = {"MTID": mtid_val, "MS": 1, "OCA": oca}
            if sov:
                item["SOV"] = sov
            ma.append(item)

        ek = extended_markets(ma)
        any_ms = {}
        for item in ma:
            if item["MTID"] == 1:
                oc = {x["N"]: x["O"] for x in item["OCA"]}
                if all(oc.get(n) for n in (1, 2, 3)):
                    any_ms = {"MS 1": oc[1], "MS X": oc[2], "MS 2": oc[3]}
                    break
        half_o, _ = half_markets([(x["MTID"], {o["N"]: o["O"] for o in x["OCA"]}) for x in ma], any_ms)
        open_ms_ou = {}
        for item in ma:
            oc = {x["N"]: x["O"] for x in item["OCA"]}
            if item["MTID"] == 1 and all(oc.get(n) for n in (1, 2, 3)):
                open_ms_ou.update({"MS 1": oc[1], "MS X": oc[2], "MS 2": oc[3]})
            elif item["MTID"] == 12 and oc.get(1) and oc.get(2):
                open_ms_ou.update({"2.5 Alt": oc[1], "2.5 Üst": oc[2]})
        all_supported = set(open_ms_ou) | set(half_o) | set(ek)

        for pkey, odds_list in m["p"].items():
            mtid, _, _ = pkey.partition("|")
            title = (defs.get(mtid) or {}).get("title") or (m["ad"].get(pkey) or {}).get("b") or ogr.get(mtid) or ""
            fid, _ = classify_market(mtid, title)
            n_opts = sum(1 for o in odds_list if o is not None)
            total_options += n_opts
            total_p_keys.add(pkey)
            total_mtids.add(mtid)
            fam_matches[fid].add(code)
            fam_mtids[fid].add(mtid)
            fam_options[fid] += n_opts

        # Gerçek eşleşen seçenek sayısı (classify_market ile aynı aile eşlemesi)
        for sel in all_supported:
            if sel.startswith("MS ") and "+" not in sel:
                fid = 1
            elif sel.startswith("Hnd("):
                fid = 8
            elif sel.startswith("Skor "):
                fid = 10
            elif sel.startswith("Korner"):
                fid = 18
            elif sel.startswith(("0.5", "1.5", "2.5", "3.5", "4.5")) and "+" not in sel:
                fid = 4
            elif sel.endswith("Gol"):
                fid = 5
            elif "KG" in sel and "+" not in sel:
                fid = 7
            elif sel.startswith(("Ev ", "Dep ")):
                fid = 14
            elif sel.startswith("İY/MS"):
                fid = 13
            elif sel.startswith("İY"):
                fid = 11
            elif sel.startswith("2Y"):
                fid = 12
            elif sel.startswith("En Çok Gol"):
                fid = 15
            else:
                fid = 20
            if sel in nes_goals or sel in sample_book.get("18. Korner", {}) or sel in ("2.5 Alt", "2.5 Üst"):
                fam_covered_options[fid] += 1
                covered_options += 1

    records = []
    for fid, fname in FAMILIES:
        model_opts = len(sample_book.get(family_keys_map.get(fid, ""), {}))
        if fid == 9:
            model_opts += len(sample_book.get("9b. Asya Alt/Üst", {}))
        model_src, data_avail, policy = FAMILY_POLICY[fid]
        records.append({
            "aile_no": fid,
            "bahis_ailesi": fname,
            "nesine_mac_sayisi": len(fam_matches[fid]),
            "nesine_mtid_sayisi": len(fam_mtids[fid]),
            "nesine_toplam_secenek": fam_options[fid],
            "otomatik_eslesen_secenek": fam_covered_options[fid],
            "market_book_model_secenek": model_opts,
            "model_destegi": model_src,
            "veri_durumu": data_avail,
            "politika": policy,
        })
    df = pd.DataFrame(records)
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_csv, index=False)

    cov_pct = (100.0 * covered_options / total_options) if total_options else 0.0
    md_lines = [
        "# 20 Bahis Ailesi – Sistem Geneli Pazar ve Seçenek Kapsamı",
        "",
        f"- Taranan benzersiz erkek Nesine karşılaşması: **{total_matches}**",
        f"- Açık görülen benzersiz Nesine pazar anahtarı: **{len(total_p_keys)}** (**{len(total_mtids)}** farklı `MTID`)",
        f"- Toplam Nesine seçenek gözlemi (maç × açık seçenek): **{total_options:,}**",
        f"- Günlük + MarketBook + Korner motorlarıyla doğrudan hesaplanan seçenek gözlemi: **{covered_options:,}** (**%{cov_pct:.1f}**)",
        "",
        "| No | Bahis Ailesi | Nesine Maç | MTID | Nesine Seçenek | Hesaplanan Seçenek | MarketBook Kapasitesi | Politika |",
        "|---:|---|---:|---:|---:|---:|---:|---|",
    ]
    for _, r in df.iterrows():
        md_lines.append(
            f"| {r['aile_no']} | {r['bahis_ailesi']} | {r['nesine_mac_sayisi']} | {r['nesine_mtid_sayisi']} | "
            f"{r['nesine_toplam_secenek']:,} | {r['otomatik_eslesen_secenek']:,} | {r['market_book_model_secenek']} | {r['politika']} |"
        )
    md_lines += [
        "",
        "## Kök Neden Notları (Neden Bazı Aileler Kasa Onayında Değil?)",
        "",
        "- **16. Golcü ve 17. Oyuncu Özel:** Nesine bu pazarları maça özel dinamik oyuncu adlarıyla (`ad` alanı) ve çoğunlukla uzatma dahil (`Uzt. Dahil`) olarak açar. Ücretsiz kaynaklarda maç önü kesinleşmiş ilk 11 + şut/dakika payı, oyuncu bazlı keskin piyasa referansı ve `sonuclar.jsonl` içinde oyuncu gol/kart/pas sonuçlandırması yoktur; veri yokken tahmin uydurulmaz (`MarketBook` yalnız açık `PlayerProfile` verildiğinde hesaplar).",
        "- **19. Kart:** Nesine ana kart pazarını `MTID 301` (`Kart Puanı Alt/Üst`, İddaa'nın 1/2 kart puanı ölçeği: sarı=1, kırmızı=2, çizgiler 3.5/4.5/5.5) ile açarken arşiv `matches.csv` ham kart adedini (`HY+HR`), `CardDistribution` ise İngiliz `10/25` kart puanı ölçeğini (`15.5–75.5`) kullanır ve keskin kart referansı yoktur; bu nedenle günlük sistemde yalnız açık `Model tahmini` etiketiyle sunulur.",
        "- **2. Çifte Şans & 6. Tek/Çift:** Yasak kaldırıldı; Kapanış ve Yarı motorları skor tablosundan hesaplar, Nesine MTID 3/8 (ÇŞ) ve 450 (Tek/Çift) okunur. Keskin borsa fiyatı olmadığından değer kıyası model fiyatına dayanır.",
        "- **15. Gol Zamanı:** Dakika bazlı gol sonuçlandırması `sonuclar.jsonl`'da yoktur; yalnız İY/MS skorundan kesin sonuçlanan `En Çok Gol Olacak Yarı` (`MTID 48`) ölçülür.",
    ]
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    return df


def main():
    parser = argparse.ArgumentParser(description="20 bahis ailesi sistem geneli kapsam denetimi")
    parser.add_argument("--csv", type=Path, default=ROOT / "reports" / "research" / "pazar_kapsami_20_aile.csv")
    parser.add_argument("--md", type=Path, default=ROOT / "docs" / "PAZAR_KAPSAMI_20_AILE.md")
    args = parser.parse_args()
    df = run_audit(args.csv, args.md)
    print(df[["aile_no", "bahis_ailesi", "nesine_mac_sayisi", "nesine_toplam_secenek", "otomatik_eslesen_secenek"]].to_string(index=False))


if __name__ == "__main__":
    main()
