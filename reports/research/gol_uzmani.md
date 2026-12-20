# Gol uzmanı v1 · geçmiş sezon deneyi

Son maç günümüz 16.12.2026. 2023/24 sezonundan itibaren 24868 maç karşılaştırıldı. Fiyatı uygun 26392 maç arasından iki taraf için en az beş geçmiş karşılaşması olanlar alındı.

Her temmuzda hem referansın KG ve skor düzeltmesi hem uzman katsayıları önceki sezonlardan öğrenilir. Fiyatlar arşivdeki Pinnacle, eksikse aynı satırdaki genel oranlardır. Canlı saatleri taklit etmez. Maçlar tarihe göre ayrıldı. Gün bazında eşli bootstrap için 2.000 tekrar kullanıldı.

Her çiftte ilk değer Kapanış, ikinci değer adaydır. Brier ve log kaybında küçük değer daha iyi. Fark aday eksi Kapanış. İlk %10 her modelin aynı sezon içindeki kendi sıralamasıdır. Getiri ölçülmedi. Otomatik terfi yok.

| Dönem | Pazar | Maç | Brier | Δ Brier ve %95 aralık | Log kaybı | İlk %10 isabet |
|---|---|---:|---|---|---|---|
| Tümü | 2.5 Üst | 24868 | 0.24168 / 0.24168 | +0.00000 [-0.00010, +0.00012] | 0.67612 / 0.67613 | 69.8% / 69.3% |
| Tümü | KG Var | 24868 | 0.24530 / 0.24525 | -0.00005 [-0.00014, +0.00005] | 0.68366 / 0.68357 | 63.9% / 64.1% |
| Tümü | 2.5 Üst + KG Var | 24868 | 0.23991 / 0.23990 | -0.00001 [-0.00012, +0.00010] | 0.67271 / 0.67269 | 53.6% / 53.3% |
| 2023 | 2.5 Üst | 7417 | 0.24018 / 0.24028 | +0.00010 [-0.00013, +0.00033] | 0.67310 / 0.67329 | 72.2% / 71.8% |
| 2023 | KG Var | 7417 | 0.24464 / 0.24461 | -0.00003 [-0.00016, +0.00011] | 0.68232 / 0.68227 | 65.5% / 66.4% |
| 2023 | 2.5 Üst + KG Var | 7417 | 0.23992 / 0.23999 | +0.00007 [-0.00013, +0.00028] | 0.67263 / 0.67281 | 55.1% / 55.5% |
| 2024 | 2.5 Üst | 7283 | 0.24259 / 0.24243 | -0.00016 [-0.00033, +0.00001] | 0.67800 / 0.67767 | 69.0% / 68.8% |
| 2024 | KG Var | 7283 | 0.24632 / 0.24626 | -0.00005 [-0.00022, +0.00012] | 0.68572 / 0.68561 | 63.7% / 63.3% |
| 2024 | 2.5 Üst + KG Var | 7283 | 0.23763 / 0.23747 | -0.00016 [-0.00033, +0.00002] | 0.66812 / 0.66777 | 53.4% / 53.6% |
| 2025 | 2.5 Üst | 7261 | 0.24391 / 0.24389 | -0.00002 [-0.00022, +0.00019] | 0.68067 / 0.68065 | 66.1% / 65.4% |
| 2025 | KG Var | 7261 | 0.24573 / 0.24562 | -0.00011 [-0.00031, +0.00009] | 0.68457 / 0.68435 | 61.4% / 61.7% |
| 2025 | 2.5 Üst + KG Var | 7261 | 0.24070 / 0.24068 | -0.00002 [-0.00023, +0.00019] | 0.67437 / 0.67432 | 50.1% / 48.8% |
| 2026 | 2.5 Üst | 2907 | 0.23765 / 0.23787 | +0.00022 [-0.00014, +0.00056] | 0.66771 / 0.66820 | 74.8% / 73.4% |
| 2026 | KG Var | 2907 | 0.24334 / 0.24344 | +0.00009 [-0.00025, +0.00043] | 0.67964 / 0.67985 | 66.6% / 66.6% |
| 2026 | 2.5 Üst + KG Var | 2907 | 0.24363 / 0.24382 | +0.00019 [-0.00016, +0.00052] | 0.68023 / 0.68062 | 59.0% / 58.3% |

## Birleşik pazarın hata dağılımı

Aynı örneklemde tahmini en az %50 olan maçlar. 1-1 yalnız KG, 3-0 gibi skorlar yalnız üst kazandırır.

| Motor | Seçim | Tuttu | Sadece üst | 1-1 | İkisi de olmadı |
|---|---:|---:|---:|---:|---:|
| Kapanış | 2680 | 1429 | 312 | 278 | 661 |
| Aday | 2754 | 1452 | 336 | 288 | 678 |
