# Lig karnesi: Nesine değer seçimleri lig lig

Değer listesi ve anlık uyarı seçimlerinin (Nesine oranı > keskin adil oran) lig bazında ölçümü. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py --adim ozet`, kural: `src/quantfoot/evaluation/lig_karnesi.py`.

Kural: kapanış fiyatı bilinen en az 50 seçimi olan ve ortalama CLV'sinin %95 aralığının üst sınırı sıfırın altında kalan lig değer listesinden ve uyarılardan çıkar. Daha az örnekte hiçbir lig çıkmaz; çıkan ligin seçimleri ölçülmeye devam eder, düzelirse geri döner. Kâr/zarar kurala girmez.

Dışlanan lig: yok.

| Lig | Seçim | Kapanışlı | Ort. CLV (±%95) | Sonuçlanan | Tutan | Kâr (birim) | ROI | Durum |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Avustralya A-Ligi | 1 | 1 | −%19.69 | 1 | 0 | -1.00 | −%100.0 | örnek az (1/50) |
| UEFA Konferans Ligi | 1 | 1 | −%24.11 | 1 | 0 | -1.00 | −%100.0 | örnek az (1/50) |
| bilinmiyor | 3 | 1 | −%29.50 | 3 | 1 | -0.95 | −%31.7 | örnek az (1/50) |
| Uganda Premier Ligi | 1 | 0 | - | 1 | 0 | -1.00 | −%100.0 | örnek az (0/50) |
