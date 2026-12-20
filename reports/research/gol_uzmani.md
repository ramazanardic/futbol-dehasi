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

## Günlük sıralama ve ek veri deneyi

Aynı 24868 maçın 5735 tanesinde iki takımın xG geçmişi, 23040 tanesinde isabetli şut geçmişi var. Eksikler işaretlenir. Her takımın 240 gün içindeki son 10 maçından en az beşi gerekir. Son gözlem en çok 90 günlük olabilir. Maç günü ve bir önceki gün dışarıda kalır.

Şut ve xG modeli V1'e lig, toplam şut, isabetli şut ve beklenen gol bilgilerini ekler. LightGBM aynı girdilerle dört sonuç grubunun tahmin hatasını öğrenir. Her iki aday yalnızca geçmiş sezonlarda eğitilir. Gün içi fiyat saati ve yayın gecikmesi bilinmiyor. Bu araştırma canlı öneri üretmez.

Farklar Kapanış'a göredir. Brier için eksi, isabet için artı daha iyidir. Aralıklar günlere göre eşli %95 bootstrap aralıklarıdır. Çoklu karşılaştırma düzeltmesi yoktur.

| Pazar | Model | Brier | Δ Brier ve aralık |
|---|---|---:|---|
| 2.5 Üst | Kapanış | 0.24168 | — |
| 2.5 Üst | V1 | 0.24168 | +0.00000 [-0.00010, +0.00012] |
| 2.5 Üst | Şut ve xG | 0.24171 | +0.00003 [-0.00016, +0.00023] |
| 2.5 Üst | LightGBM | 0.24171 | +0.00003 [-0.00008, +0.00013] |
| KG Var | Kapanış | 0.24530 | — |
| KG Var | V1 | 0.24525 | -0.00005 [-0.00014, +0.00005] |
| KG Var | Şut ve xG | 0.24530 | +0.00001 [-0.00022, +0.00023] |
| KG Var | LightGBM | 0.24514 | -0.00016 [-0.00027, -0.00004] |
| 2.5 Üst & KG Var | Kapanış | 0.23991 | — |
| 2.5 Üst & KG Var | V1 | 0.23990 | -0.00001 [-0.00012, +0.00010] |
| 2.5 Üst & KG Var | Şut ve xG | 0.23995 | +0.00003 [-0.00017, +0.00024] |
| 2.5 Üst & KG Var | LightGBM | 0.23984 | -0.00007 [-0.00017, +0.00002] |

Her gün en az K aday olduğunda her motor kendi ilk K maçını seçer. Eşitlikte arşiv sırası korunur.

| K | Pazar | Model | Gün | İsabet | Oran | Δ isabet ve aralık |
|---:|---|---|---:|---:|---:|---|
| 3 | 2.5 Üst | Kapanış | 760 | 1444/2280 | 63.33% | — |
| 3 | 2.5 Üst | V1 | 760 | 1455/2280 | 63.82% | +0.00482 [-0.00219, +0.01184] |
| 3 | 2.5 Üst | Şut ve xG | 760 | 1462/2280 | 64.12% | +0.00789 [-0.00088, +0.01623] |
| 3 | 2.5 Üst | LightGBM | 760 | 1454/2280 | 63.77% | +0.00439 [-0.00219, +0.01096] |
| 3 | KG Var | Kapanış | 760 | 1399/2280 | 61.36% | — |
| 3 | KG Var | V1 | 760 | 1392/2280 | 61.05% | -0.00307 [-0.01010, +0.00439] |
| 3 | KG Var | Şut ve xG | 760 | 1392/2280 | 61.05% | -0.00307 [-0.01404, +0.00833] |
| 3 | KG Var | LightGBM | 760 | 1410/2280 | 61.84% | +0.00482 [-0.00307, +0.01316] |
| 3 | 2.5 Üst & KG Var | Kapanış | 760 | 1174/2280 | 51.49% | — |
| 3 | 2.5 Üst & KG Var | V1 | 760 | 1169/2280 | 51.27% | -0.00219 [-0.01140, +0.00746] |
| 3 | 2.5 Üst & KG Var | Şut ve xG | 760 | 1152/2280 | 50.53% | -0.00965 [-0.02149, +0.00175] |
| 3 | 2.5 Üst & KG Var | LightGBM | 760 | 1168/2280 | 51.23% | -0.00263 [-0.01140, +0.00570] |
| 5 | 2.5 Üst | Kapanış | 700 | 2183/3500 | 62.37% | — |
| 5 | 2.5 Üst | V1 | 700 | 2184/3500 | 62.40% | +0.00029 [-0.00514, +0.00571] |
| 5 | 2.5 Üst | Şut ve xG | 700 | 2186/3500 | 62.46% | +0.00086 [-0.00571, +0.00714] |
| 5 | 2.5 Üst | LightGBM | 700 | 2173/3500 | 62.09% | -0.00286 [-0.00772, +0.00229] |
| 5 | KG Var | Kapanış | 700 | 2111/3500 | 60.31% | — |
| 5 | KG Var | V1 | 700 | 2107/3500 | 60.20% | -0.00114 [-0.00686, +0.00457] |
| 5 | KG Var | Şut ve xG | 700 | 2109/3500 | 60.26% | -0.00057 [-0.00886, +0.00771] |
| 5 | KG Var | LightGBM | 700 | 2104/3500 | 60.11% | -0.00200 [-0.00829, +0.00429] |
| 5 | 2.5 Üst & KG Var | Kapanış | 700 | 1711/3500 | 48.89% | — |
| 5 | 2.5 Üst & KG Var | V1 | 700 | 1716/3500 | 49.03% | +0.00143 [-0.00543, +0.00857] |
| 5 | 2.5 Üst & KG Var | Şut ve xG | 700 | 1722/3500 | 49.20% | +0.00314 [-0.00515, +0.01200] |
| 5 | 2.5 Üst & KG Var | LightGBM | 700 | 1696/3500 | 48.46% | -0.00429 [-0.01000, +0.00143] |

## Seçim yapmama deneyi

Kapanış'ın günlük ilk beşinden yalnız önceki sezonlardaki olasılıkların en yüksek %10 sınırına ulaşanlar tutulur. Alt sıralardan tamamlama yoktur. Daha az maç seçildiği için isabet tek başına üstünlük göstermez.

| Pazar | Uygun gün | Pas günü | Seçim | İsabet | Oran |
|---|---:|---:|---:|---:|---:|
| 2.5 Üst | 700 | 134 | 1984 | 1366 | 68.85% |
| KG Var | 700 | 114 | 2079 | 1338 | 64.36% |
| 2.5 Üst & KG Var | 700 | 120 | 2089 | 1128 | 54.00% |

## Birleşik pazarda eşit sayıda seçim

Her maçta üç ayrı kayıp türü için Kapanış ve V1 tahminlerinden büyük olan alınır. Toplamı en düşük maçlar önce gelir. Bu sıralama puanı bir olasılık değildir. İki model aynı fiyatları kullanır.

Eleme satırında günlük kontenjan Kapanış'ın ilk beşinde sezon eşiğini geçen maç sayısıdır. Her iki sıralama bu kontenjanı aynı günün tüm adaylarından doldurur. Kontenjanı sıfır olan günler sayılmaz. Fark aynı günlere göre eşli %95 aralıkla gösterilir. Değişen sütunu her gün yeni listeye giren maçları sayar.

| Liste | Yöntem | Gün | Seçim | Değişen | İsabet | Oran | Yalnız üst | 1-1 | Hiçbiri | Δ isabet ve aralık |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| İlk 3 | Kapanış | 760 | 2280 | 0 | 1174 | 51.49% | 238 | 253 | 615 | — |
| İlk 3 | Kayıp riski | 760 | 2280 | 140 | 1172 | 51.40% | 242 | 251 | 615 | -0.00088 [-0.00833, +0.00658] |
| İlk 5 | Kapanış | 700 | 3500 | 0 | 1711 | 48.89% | 388 | 397 | 1004 | — |
| İlk 5 | Kayıp riski | 700 | 3500 | 164 | 1711 | 48.89% | 397 | 393 | 999 | +0.00000 [-0.00514, +0.00514] |
| Eleme | Kapanış | 580 | 2089 | 0 | 1128 | 54.00% | 222 | 214 | 525 | — |
| Eleme | Kayıp riski | 580 | 2089 | 112 | 1123 | 53.76% | 232 | 213 | 521 | -0.00239 [-0.00866, +0.00387] |
