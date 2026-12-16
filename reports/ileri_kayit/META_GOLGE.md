# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 914 tekil maç-pazar kaydı · 395 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 13 | meta | 0.6910 | 0.4893 | 0.2432 | — |
| 1.5 | yetersiz_ornek | Hayır | 13 | motor | 0.6910 | 0.4893 | 0.2432 | — |
| 1.5 | yetersiz_ornek | Hayır | 13 | nesine | 0.7607 | 0.5273 | 0.1916 | — |
| 2.5 | deneysel | Hayır | 28 | meta | 0.6574 | 0.4668 | 0.0729 | — |
| 2.5 | deneysel | Hayır | 28 | motor | 0.6573 | 0.4667 | 0.0726 | — |
| 2.5 | deneysel | Hayır | 28 | nesine | 0.6544 | 0.4660 | 0.1338 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 21 | meta | 1.2044 | 0.6681 | 0.1214 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 21 | motor | 1.2044 | 0.6681 | 0.1214 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 21 | nesine | 1.2234 | 0.6763 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 29 | meta | 1.1152 | 0.6698 | 0.1059 | — |
| 2Y | yetersiz_ornek | Hayır | 29 | motor | 1.1152 | 0.6698 | 0.1059 | — |
| 2Y | yetersiz_ornek | Hayır | 29 | nesine | 1.1264 | 0.6743 | 0.1638 | — |
| 2Y KG | yetersiz_ornek | Hayır | 21 | meta | 0.4392 | 0.2585 | 0.1895 | — |
| 2Y KG | yetersiz_ornek | Hayır | 21 | motor | 0.4392 | 0.2585 | 0.1895 | — |
| 2Y KG | yetersiz_ornek | Hayır | 21 | nesine | 0.3913 | 0.2176 | 0.1529 | — |
| 3.5 | yetersiz_ornek | Hayır | 20 | meta | 0.5369 | 0.3513 | 0.1567 | — |
| 3.5 | yetersiz_ornek | Hayır | 20 | motor | 0.5369 | 0.3513 | 0.1567 | — |
| 3.5 | yetersiz_ornek | Hayır | 20 | nesine | 0.5007 | 0.3255 | 0.1550 | — |
| 4.5 | yetersiz_ornek | Hayır | 7 | meta | 0.8424 | 0.6331 | 0.3051 | — |
| 4.5 | yetersiz_ornek | Hayır | 7 | motor | 0.8424 | 0.6331 | 0.3051 | — |
| 4.5 | yetersiz_ornek | Hayır | 7 | nesine | 1.0552 | 0.7654 | 0.4105 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 13 | meta | 0.6363 | 0.4456 | 0.1309 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 13 | motor | 0.6363 | 0.4456 | 0.1309 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 13 | nesine | 0.6211 | 0.4325 | 0.1194 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 21 | meta | 1.0014 | 0.6031 | 0.1156 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 21 | motor | 1.0014 | 0.6031 | 0.1156 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 21 | nesine | 0.9903 | 0.5978 | 0.0601 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 23 | meta | 0.5486 | 0.3610 | 0.2007 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 23 | motor | 0.5486 | 0.3610 | 0.2007 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 23 | nesine | 0.5096 | 0.3282 | 0.1612 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 21 | meta | 1.1373 | 0.6469 | 0.0374 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 21 | motor | 1.1373 | 0.6469 | 0.0374 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 21 | nesine | 1.1340 | 0.6475 | 0.1534 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 15 | meta | 0.9446 | 0.5557 | 0.1889 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 15 | motor | 0.9446 | 0.5557 | 0.1889 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 15 | nesine | 0.9458 | 0.5494 | 0.2475 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 20 | meta | 1.0188 | 0.6218 | 0.1929 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 20 | motor | 1.0188 | 0.6218 | 0.1929 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 20 | nesine | 1.0797 | 0.6529 | 0.2410 | — |
| KG | yetersiz_ornek | Hayır | 29 | meta | 0.6779 | 0.4846 | 0.1748 | — |
| KG | yetersiz_ornek | Hayır | 29 | motor | 0.6779 | 0.4846 | 0.1748 | — |
| KG | yetersiz_ornek | Hayır | 29 | nesine | 0.6801 | 0.4859 | 0.0743 | — |
| MS | deneysel | Hayır | 21 | meta | 1.0921 | 0.6822 | 0.2222 | — |
| MS | deneysel | Hayır | 21 | motor | 1.0909 | 0.6814 | 0.2216 | — |
| MS | deneysel | Hayır | 21 | nesine | 1.1330 | 0.7148 | 0.3153 | — |
| MS | deneysel | Evet | 6 | meta | 1.0591 | 0.6375 | 0.2814 | — |
| MS | deneysel | Evet | 6 | motor | 1.0592 | 0.6370 | 0.4530 | — |
| MS | deneysel | Evet | 6 | nesine | 1.0465 | 0.6284 | 0.4512 | — |
| MS | deneysel | Evet | 6 | pro | 1.0686 | 0.6502 | 0.2415 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 15 | meta | 1.7080 | 0.7644 | 0.1144 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 15 | motor | 1.7080 | 0.7644 | 0.1144 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 15 | nesine | 1.7206 | 0.7611 | 0.1964 | — |
| MS & KG | yetersiz_ornek | Hayır | 21 | meta | 1.6355 | 0.7909 | 0.0907 | — |
| MS & KG | yetersiz_ornek | Hayır | 21 | motor | 1.6355 | 0.7909 | 0.0907 | — |
| MS & KG | yetersiz_ornek | Hayır | 21 | nesine | 2.0384 | 0.8695 | 0.1569 | — |
| İY | deneysel | Hayır | 8 | meta | 1.0701 | 0.6453 | 0.2162 | — |
| İY | deneysel | Hayır | 8 | motor | 1.0701 | 0.6453 | 0.2161 | — |
| İY | deneysel | Hayır | 8 | nesine | 1.0729 | 0.6471 | 0.2658 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 21 | meta | 0.6221 | 0.4305 | 0.1577 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 21 | motor | 0.6221 | 0.4305 | 0.1577 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 21 | nesine | 0.6254 | 0.4331 | 0.1995 | — |
| İY KG | yetersiz_ornek | Hayır | 14 | meta | 0.5006 | 0.3232 | 0.0177 | — |
| İY KG | yetersiz_ornek | Hayır | 14 | motor | 0.5006 | 0.3232 | 0.0177 | — |
| İY KG | yetersiz_ornek | Hayır | 14 | nesine | 0.5186 | 0.3381 | 0.1463 | — |
| İY/MS | deneysel | Hayır | 8 | meta | 2.1292 | 0.9102 | 0.2706 | — |
| İY/MS | deneysel | Hayır | 8 | motor | 2.1264 | 0.9089 | 0.2686 | — |
| İY/MS | deneysel | Hayır | 8 | nesine | 2.1276 | 0.9172 | 0.2918 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 7 | 0.6270 | 0.6167 | 0.4273 | 0.4187 |
| 2.5 | 13 | 0.6845 | 0.6763 | 0.4910 | 0.4830 |
| 2.5 & KG | 12 | 1.2714 | 1.2192 | 0.6760 | 0.6745 |
| 2Y | 14 | 1.1530 | 1.1939 | 0.7184 | 0.7381 |
| 2Y KG | 9 | 0.4933 | 0.4625 | 0.2958 | 0.2804 |
| 3.5 | 10 | 0.5808 | 0.5754 | 0.3637 | 0.3869 |
| 4.5 | 4 | 0.4360 | 0.5751 | 0.2825 | 0.3842 |
| KG | 14 | 0.6800 | 0.6535 | 0.4866 | 0.4604 |
| MS | 13 | 1.1374 | 1.1548 | 0.7128 | 0.7181 |
| MS & 2.5 | 8 | 1.6848 | 1.7280 | 0.8159 | 0.8108 |
| İY | 5 | 1.1465 | 1.1988 | 0.7241 | 0.7293 |
| İY 1.5 | 9 | 0.7744 | 0.7584 | 0.5652 | 0.5612 |
| İY KG | 6 | 0.4592 | 0.4459 | 0.2845 | 0.2735 |
| İY/MS | 5 | 1.8744 | 1.9625 | 0.8531 | 0.8702 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 7/13 | 5/7 | 5/7 | 5/7 | 0.6270 / 0.6167 / 0.6538 | 0.4273 / 0.4187 / 0.4325 |
| 2.5 | 13/28 | 7/13 | 8/13 | 8/13 | 0.6845 / 0.6763 / 0.6741 | 0.4910 / 0.4830 / 0.4808 |
| 2.5 & KG | 12/21 | 5/12 | 6/12 | 5/12 | 1.2714 / 1.2192 / 1.2320 | 0.6760 / 0.6745 / 0.6776 |
| 2Y | 14/29 | 3/14 | 4/14 | 3/14 | 1.1530 / 1.1939 / 1.2250 | 0.7184 / 0.7381 / 0.7572 |
| 2Y KG | 9/21 | 8/9 | 8/9 | 8/9 | 0.4933 / 0.4625 / 0.4142 | 0.2958 / 0.2804 / 0.2432 |
| 3.5 | 10/20 | 9/10 | 8/10 | 8/10 | 0.5808 / 0.5754 / 0.5441 | 0.3637 / 0.3869 / 0.3623 |
| 4.5 | 4/7 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/13 | — | — | — | — | — |
| En Çok Gol Yarı | 0/21 | — | — | — | — | — |
| Ev 1.5 | 0/23 | — | — | — | — | — |
| Gol Aralığı | 0/21 | — | — | — | — | — |
| Hnd(+1) | 0/15 | — | — | — | — | — |
| Hnd(-1) | 0/20 | — | — | — | — | — |
| KG | 14/29 | 8/14 | 10/14 | 10/14 | 0.6800 / 0.6535 / 0.6427 | 0.4866 / 0.4604 / 0.4500 |
| MS | 13/27 | 6/13 | 4/13 | 4/13 | 1.1374 / 1.1548 / 1.1886 | 0.7128 / 0.7181 / 0.7409 |
| MS & 2.5 | 8/15 | 2/8 | 2/8 | 2/8 | 1.6848 / 1.7280 / 1.7222 | 0.8159 / 0.8108 / 0.8088 |
| MS & KG | 0/21 | — | — | — | — | — |
| İY | 5/8 | 1/5 | 2/5 | 1/5 | 1.1465 / 1.1988 / 1.2287 | 0.7241 / 0.7293 / 0.7489 |
| İY 1.5 | 9/21 | 5/9 | 4/9 | 4/9 | 0.7744 / 0.7584 / 0.8156 | 0.5652 / 0.5612 / 0.6090 |
| İY KG | 6/14 | 5/6 | 5/6 | 5/6 | 0.4592 / 0.4459 / 0.4072 | 0.2845 / 0.2735 / 0.2565 |
| İY/MS | 5/8 | 1/5 | 0/5 | 0/5 | 1.8744 / 1.9625 / 1.9268 | 0.8531 / 0.8702 / 0.8699 |

### Üçünün de en olası seçimi ≥ 1.25 olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 2 | 1/2 | 1/2 | 1/2 |
| 2.5 | 12 | 6/12 | 7/12 | 7/12 |
| 2.5 & KG | 12 | 5/12 | 6/12 | 5/12 |
| 2Y | 13 | 3/13 | 4/13 | 3/13 |
| 2Y KG | 2 | 2/2 | 2/2 | 2/2 |
| 3.5 | 7 | 7/7 | 6/7 | 6/7 |
| 4.5 | 0 | — | — | — |
| KG | 13 | 7/13 | 9/13 | 9/13 |
| MS | 12 | 6/12 | 4/12 | 4/12 |
| MS & 2.5 | 8 | 2/8 | 2/8 | 2/8 |
| İY | 5 | 1/5 | 2/5 | 1/5 |
| İY 1.5 | 7 | 5/7 | 4/7 | 4/7 |
| İY KG | 0 | — | — | — |
| İY/MS | 5 | 1/5 | 0/5 | 0/5 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 9 | 66.7% | 0.2776 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3481 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 0.0% | 0.5939 |
| 2.5 | deneysel | Hayır | 1–1.25 | 4 | 100.0% | 0.2885 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 3 | 33.3% | 0.3129 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 17 | 52.9% | 0.0761 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0205 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0487 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 12 | 50.0% | 0.1479 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 6 | 33.3% | 0.1548 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 1 | 0.0% | 0.3617 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.4723 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 4 | 75.0% | 0.2381 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 16.7% | 0.3398 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 46.2% | 0.0726 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 4 | 25.0% | 0.1194 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 19 | 89.5% | 0.1727 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 83.3% | 0.0866 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 12 | 75.0% | 0.1596 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 50.0% | 0.2554 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6027 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2640 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.0961 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 4 | 50.0% | 0.2330 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 75.0% | 0.2224 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 8 | 62.5% | 0.1616 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 46.2% | 0.0873 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 83.3% | 0.1167 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3615 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 88.9% | 0.2837 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0211 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 53.8% | 0.0694 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 28.6% | 0.1483 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 1 | 100.0% | 0.6491 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 3 | 33.3% | 0.3430 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2666 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1177 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 0.0% | 0.3829 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3089 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 75.0% | 0.2317 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.4814 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 5 | 60.0% | 0.2089 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.1432 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 18 | 66.7% | 0.2469 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 55.6% | 0.0376 |
| MS | deneysel | Hayır | 1–1.25 | 5 | 80.0% | 0.0846 |
| MS | deneysel | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6651 |
| MS | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6144 |
| MS | deneysel | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0288 |
| MS | deneysel | Hayır | 1.8–2.2 | 7 | 14.3% | 0.2684 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2722 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4412 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 100.0% | 0.6221 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 8 | 12.5% | 0.2063 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 4 | 25.0% | 0.0063 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 66.7% | 0.5758 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 7 | 14.3% | 0.1043 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 7 | 28.6% | 0.2111 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 4 | 50.0% | 0.3864 |
| İY | deneysel | Hayır | 1.8–2.2 | 7 | 57.1% | 0.1570 |
| İY | deneysel | Hayır | 2.2–3 | 1 | 100.0% | 0.6308 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 4 | 50.0% | 0.4841 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3576 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 13 | 69.2% | 0.2545 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0420 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0177 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.3746 |
| İY/MS | deneysel | Hayır | 2.2–3 | 2 | 0.0% | 0.2825 |
| İY/MS | deneysel | Hayır | 3–5 | 5 | 0.0% | 0.2450 |

## Gerçek Nesine oranı ≥ 1.25: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 4 | 2 | 2 | 50.0% | 30.8% |
| 1.5 | Temel motor | 4 | 2 | 2 | 50.0% | 30.8% |
| 1.5 | Nesine | 4 | 2 | 2 | 50.0% | 30.8% |
| 1.5 | İlk Motor | 2 | 1 | 1 | 50.0% | 28.6% |
| 1.5 | Temel motor (aynı maçlar) | 2 | 1 | 1 | 50.0% | 28.6% |
| 2.5 | Meta | 24 | 12 | 12 | 50.0% | 85.7% |
| 2.5 | Temel motor | 24 | 12 | 12 | 50.0% | 85.7% |
| 2.5 | Nesine | 24 | 12 | 12 | 50.0% | 85.7% |
| 2.5 | İlk Motor | 12 | 6 | 6 | 50.0% | 92.3% |
| 2.5 | Temel motor (aynı maçlar) | 12 | 7 | 5 | 58.3% | 92.3% |
| 2.5 & KG | Meta | 21 | 9 | 12 | 42.9% | 100.0% |
| 2.5 & KG | Temel motor | 21 | 9 | 12 | 42.9% | 100.0% |
| 2.5 & KG | Nesine | 21 | 9 | 12 | 42.9% | 100.0% |
| 2.5 & KG | İlk Motor | 12 | 5 | 7 | 41.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 12 | 6 | 6 | 50.0% | 100.0% |
| 2Y | Meta | 27 | 11 | 16 | 40.7% | 93.1% |
| 2Y | Temel motor | 27 | 11 | 16 | 40.7% | 93.1% |
| 2Y | Nesine | 27 | 10 | 17 | 37.0% | 93.1% |
| 2Y | İlk Motor | 13 | 3 | 10 | 23.1% | 92.9% |
| 2Y | Temel motor (aynı maçlar) | 13 | 4 | 9 | 30.8% | 92.9% |
| 2Y KG | Meta | 2 | 2 | 0 | 100.0% | 9.5% |
| 2Y KG | Temel motor | 2 | 2 | 0 | 100.0% | 9.5% |
| 2Y KG | Nesine | 2 | 2 | 0 | 100.0% | 9.5% |
| 2Y KG | İlk Motor | 2 | 2 | 0 | 100.0% | 22.2% |
| 2Y KG | Temel motor (aynı maçlar) | 2 | 2 | 0 | 100.0% | 22.2% |
| 3.5 | Meta | 14 | 11 | 3 | 78.6% | 70.0% |
| 3.5 | Temel motor | 14 | 11 | 3 | 78.6% | 70.0% |
| 3.5 | Nesine | 14 | 11 | 3 | 78.6% | 70.0% |
| 3.5 | İlk Motor | 7 | 7 | 0 | 100.0% | 70.0% |
| 3.5 | Temel motor (aynı maçlar) | 7 | 6 | 1 | 85.7% | 70.0% |
| 4.5 | Meta | 1 | 0 | 1 | 0.0% | 14.3% |
| 4.5 | Temel motor | 1 | 0 | 1 | 0.0% | 14.3% |
| 4.5 | Nesine | 1 | 0 | 1 | 0.0% | 14.3% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 12 | 8 | 4 | 66.7% | 92.3% |
| Dep 1.5 | Temel motor | 12 | 8 | 4 | 66.7% | 92.3% |
| Dep 1.5 | Nesine | 12 | 8 | 4 | 66.7% | 92.3% |
| En Çok Gol Yarı | Meta | 21 | 11 | 10 | 52.4% | 100.0% |
| En Çok Gol Yarı | Temel motor | 21 | 11 | 10 | 52.4% | 100.0% |
| En Çok Gol Yarı | Nesine | 21 | 11 | 10 | 52.4% | 100.0% |
| Ev 1.5 | Meta | 17 | 14 | 3 | 82.4% | 73.9% |
| Ev 1.5 | Temel motor | 17 | 14 | 3 | 82.4% | 73.9% |
| Ev 1.5 | Nesine | 17 | 14 | 3 | 82.4% | 73.9% |
| Gol Aralığı | Meta | 21 | 10 | 11 | 47.6% | 100.0% |
| Gol Aralığı | Temel motor | 21 | 10 | 11 | 47.6% | 100.0% |
| Gol Aralığı | Nesine | 21 | 10 | 11 | 47.6% | 100.0% |
| Hnd(+1) | Meta | 12 | 8 | 4 | 66.7% | 80.0% |
| Hnd(+1) | Temel motor | 12 | 8 | 4 | 66.7% | 80.0% |
| Hnd(+1) | Nesine | 12 | 9 | 3 | 75.0% | 80.0% |
| Hnd(-1) | Meta | 15 | 9 | 6 | 60.0% | 75.0% |
| Hnd(-1) | Temel motor | 15 | 9 | 6 | 60.0% | 75.0% |
| Hnd(-1) | Nesine | 15 | 9 | 6 | 60.0% | 75.0% |
| KG | Meta | 27 | 17 | 10 | 63.0% | 93.1% |
| KG | Temel motor | 27 | 17 | 10 | 63.0% | 93.1% |
| KG | Nesine | 27 | 17 | 10 | 63.0% | 93.1% |
| KG | İlk Motor | 13 | 7 | 6 | 53.8% | 92.9% |
| KG | Temel motor (aynı maçlar) | 13 | 9 | 4 | 69.2% | 92.9% |
| MS | Meta | 22 | 5 | 17 | 22.7% | 81.5% |
| MS | Temel motor | 22 | 5 | 17 | 22.7% | 81.5% |
| MS | Nesine | 22 | 5 | 17 | 22.7% | 81.5% |
| MS | İlk Motor | 12 | 6 | 6 | 50.0% | 92.3% |
| MS | Temel motor (aynı maçlar) | 12 | 4 | 8 | 33.3% | 92.3% |
| MS | Pro | 6 | 3 | 3 | 50.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 6 | 2 | 4 | 33.3% | 100.0% |
| MS & 2.5 | Meta | 14 | 4 | 10 | 28.6% | 93.3% |
| MS & 2.5 | Temel motor | 14 | 4 | 10 | 28.6% | 93.3% |
| MS & 2.5 | Nesine | 14 | 4 | 10 | 28.6% | 93.3% |
| MS & 2.5 | İlk Motor | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Meta | 21 | 7 | 14 | 33.3% | 100.0% |
| MS & KG | Temel motor | 21 | 7 | 14 | 33.3% | 100.0% |
| MS & KG | Nesine | 21 | 6 | 15 | 28.6% | 100.0% |
| İY | Meta | 8 | 5 | 3 | 62.5% | 100.0% |
| İY | Temel motor | 8 | 5 | 3 | 62.5% | 100.0% |
| İY | Nesine | 8 | 4 | 4 | 50.0% | 100.0% |
| İY | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| İY 1.5 | Meta | 17 | 12 | 5 | 70.6% | 81.0% |
| İY 1.5 | Temel motor | 17 | 12 | 5 | 70.6% | 81.0% |
| İY 1.5 | Nesine | 17 | 12 | 5 | 70.6% | 81.0% |
| İY 1.5 | İlk Motor | 7 | 5 | 2 | 71.4% | 77.8% |
| İY 1.5 | Temel motor (aynı maçlar) | 7 | 4 | 3 | 57.1% | 77.8% |
| İY KG | Meta | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Nesine | 0 | 0 | 0 | — | 0.0% |
| İY KG | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| İY/MS | Meta | 8 | 0 | 8 | 0.0% | 100.0% |
| İY/MS | Temel motor | 8 | 0 | 8 | 0.0% | 100.0% |
| İY/MS | Nesine | 8 | 0 | 8 | 0.0% | 100.0% |
| İY/MS | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 5 | 0 | 5 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, 1,25+ ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
