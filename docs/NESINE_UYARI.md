# Lig karnesi (ve kaldırılan Nesine gecikme taraması)

## Gecikme taraması kaldırıldı (Aralık 2026)

`nesine-uyari` iş akışı ve `scripts/nesine_uyari.py` sadeleştirmede kaldırıldı: ölçümler motorun piyasa kadar iyi
olduğunu ama piyasadan iyi olmadığını gösterdi. Eski uyarı satırları `data/ileri_kayit/<YYYY-AA>/uyari.jsonl`
defterinde kalır; ileri kayıt özeti, haftalık karne ve lig karnesi onları `uyari` türüyle okumaya devam eder.
`src/quantfoot/markets/nesine_uyari.py` modülü kalır, çünkü günün maçları komutu değer listesinde kaynak kalitesini
(`taze`, `_all_fair`, `_kaynak_kalitesi`) ve borsa fiyatı okuyucusunu (`direct_fair`) ondan alır.

## Lig karnesi (`src/quantfoot/evaluation/lig_karnesi.py`)

İleri kayıt özeti (`scripts/ileri_kayit.py --adim ozet`) her çalıştığında `reports/ileri_kayit/LIGLER.md` ve
`lig_karnesi.json` yazılır: lig başına seçim sayısı, kapanışa göre CLV (%95 aralığıyla), sonuçlanan, tutan, kâr,
ROI. Lig adı Nesine'nin lig adıdır.

**Dışlama kuralı:** bir ligde kapanış fiyatı olan en az **50** seçim varsa ve CLV'nin %95 aralığının üst sınırı
sıfırın altındaysa (lig kapanışa düzenli kaybediyor) o lig değer listesinden (`nesine_deger.py`, günlük rapor)
çıkar; `LIGLER.md`'nin başında "Dışlanan lig" satırı görünür. 50'nin altındaki ligler
dışlanmaz. Dışlanan ligin seçimleri ölçüm için kayda yazılmaya devam eder (`lig_disi: true`); CLV düzelirse lig
kendiliğinden listeye döner.
