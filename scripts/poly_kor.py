"""Collect and grade Polymarket shadow forecasts; no reference or selection updates."""
import datetime as dt
import json
from pathlib import Path

from quantfoot.data.polymarket import fetch_polymarket_references
from quantfoot.evaluation import ileri_kayit as ik, poly_kor as trial

ROOT = Path(__file__).resolve().parents[1]
REFS = ROOT / "data/global_odds/latest/references.json"
OUT = ROOT / "data/poly_radar"


def main():
    ledger = ik.Ledger(ROOT / "data/ileri_kayit")
    predictions, results = ledger.read_canonical("tahminler", "sonuclar")
    baseline = json.loads(REFS.read_text(encoding="utf-8"))["references"]
    refs, meta = fetch_polymarket_references(window_hours=24, include_history=True, include_whales=True, allow_totals_only=True,
                                            max_history_events=16, time_budget_s=85)
    stamp = dt.datetime.now(dt.timezone.utc)
    OUT.mkdir(parents=True, exist_ok=True)
    current = OUT / "kor_tahmin.jsonl"
    previous = [json.loads(line) for line in current.read_text(encoding="utf-8").splitlines()] if current.exists() else []
    records = {r["id"]: r for r in previous}
    fresh = [row for row in trial.freeze(predictions, baseline, refs, stamp) if row["id"] not in records]
    if fresh:
        with current.open("a", encoding="utf-8") as f:
            f.writelines(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in fresh)
    records.update((row["id"], row) for row in fresh)
    scored = trial.summary(records, predictions, results)
    (OUT / "kor_durum.json").write_text(json.dumps({
        "checked_utc": ik.iso(stamp), "poly_references": len(refs), "new_matches": len(fresh),
        "frozen_matches": len(records), "provider": meta,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# Polymarket maç önü deneyi", "", f"Maç önü kayıt: {len(records)}.",
             f"Son taramada Polymarket referansı: {len(refs)}. Yeni birebir eşleşme: {len(fresh)}.", "",
             "Çizgi, takım sırası ve başlama saati eşit. İki kaynak en fazla 30 dakika aralıklı, "
             "45 dakikadan taze. Kayıt maçtan en az 30 dakika önce. Canlı kararları değiştirmez.",
             "İlk iki kol: mevcut fiyat modeli ve %20 Polymarket fiyatı içeren karışım. "
             "Akış grubunda üç kol aynı maçlarda kıyaslanır. İşaret yalnız aynı 1X2 tarafındaki "
             "büyük YES işlemleri ve aynı yönlü taze fiyat hareketinden gelir; tüm para akışı değildir.",
             "2,5 golde yönlü işlem kanıtı kullanılmadığı için sadece fiyat kıyaslanır. "
             "Likidite kolu (v2): Polymarket ağırlığı spread, derinlik ve hacimden gelen likidite ağırlığıyla "
             "ölçeklenir (en çok %40, sığ piyasada 0); yalnız v2 kayıtlarında vardır.",
             "Düşük log-loss daha iyi; küçük örneklemle üstünlük veya kâr çıkarılmaz.", "",
             "| Pazar | Maç | Mevcut | + Poly fiyatı | + Akış | + Likidite |",
             "|---|---:|---:|---:|---:|---:|"]
    for market, item in scored.items():
        cells = [f"{item[col]['logloss']:.5f}" if item.get(col, {}).get("n") else "-"
                 for col in ("base", "price", "flow", "liquidity")]
        lines.append(f"| {market} | {item['base']['n']} | {' | '.join(cells)} |")
    (OUT / "kor_rapor.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    print(f"Polymarket karşılaştırması: {len(refs)} referans, {len(fresh)} yeni eşleşme.")


if __name__ == "__main__":
    main()
