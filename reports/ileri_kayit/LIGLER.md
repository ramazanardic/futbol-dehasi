# Lig karnesi: Nesine değer seçimleri lig lig

Değer listesi ve anlık uyarı seçimlerinin (Nesine oranı > keskin adil oran) lig bazında ölçümü. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py --adim ozet`, kural: `src/quantfoot/evaluation/lig_karnesi.py`.

Kural: kapanış fiyatı bilinen en az 50 seçimi olan ve ortalama CLV'sinin %95 aralığının üst sınırı sıfırın altında kalan lig değer listesinden ve uyarılardan çıkar. Daha az örnekte hiçbir lig çıkmaz; çıkan ligin seçimleri ölçülmeye devam eder, düzelirse geri döner. Kâr/zarar kurala girmez.

Dışlanan lig: yok.

| Lig | Seçim | Kapanışlı | Ort. CLV (±%95) | Sonuçlanan | Tutan | Kâr (birim) | ROI | Durum |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| bilinmiyor | 3 | 3 | −%3.30 ±%25.95 | 0 | 0 | +0.00 | - | örnek az (3/50) |
