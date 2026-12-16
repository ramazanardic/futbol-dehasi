# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 922 tekil maç-pazar kaydı · 408 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 14 | meta | 0.7377 | 0.5325 | 0.2787 | — |
| 1.5 | yetersiz_ornek | Hayır | 14 | motor | 0.7377 | 0.5325 | 0.2787 | — |
| 1.5 | yetersiz_ornek | Hayır | 14 | nesine | 0.8313 | 0.5871 | 0.2369 | — |
| 2.5 | deneysel | Hayır | 29 | meta | 0.6575 | 0.4668 | 0.0537 | — |
| 2.5 | deneysel | Hayır | 29 | motor | 0.6574 | 0.4667 | 0.0534 | — |
| 2.5 | deneysel | Hayır | 29 | nesine | 0.6542 | 0.4656 | 0.1127 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 22 | meta | 1.1898 | 0.6598 | 0.0892 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 22 | motor | 1.1898 | 0.6598 | 0.0892 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 22 | nesine | 1.2037 | 0.6652 | 0.0571 | — |
| 2Y | yetersiz_ornek | Hayır | 30 | meta | 1.1153 | 0.6734 | 0.1209 | — |
| 2Y | yetersiz_ornek | Hayır | 30 | motor | 1.1153 | 0.6734 | 0.1209 | — |
| 2Y | yetersiz_ornek | Hayır | 30 | nesine | 1.1258 | 0.6778 | 0.1772 | — |
| 2Y KG | yetersiz_ornek | Hayır | 21 | meta | 0.4392 | 0.2585 | 0.1895 | — |
| 2Y KG | yetersiz_ornek | Hayır | 21 | motor | 0.4392 | 0.2585 | 0.1895 | — |
| 2Y KG | yetersiz_ornek | Hayır | 21 | nesine | 0.3913 | 0.2176 | 0.1529 | — |
| 3.5 | yetersiz_ornek | Hayır | 21 | meta | 0.5260 | 0.3413 | 0.1619 | — |
| 3.5 | yetersiz_ornek | Hayır | 21 | motor | 0.5260 | 0.3413 | 0.1619 | — |
| 3.5 | yetersiz_ornek | Hayır | 21 | nesine | 0.4855 | 0.3126 | 0.1554 | — |
| 4.5 | yetersiz_ornek | Hayır | 7 | meta | 0.8424 | 0.6331 | 0.3051 | — |
| 4.5 | yetersiz_ornek | Hayır | 7 | motor | 0.8424 | 0.6331 | 0.3051 | — |
| 4.5 | yetersiz_ornek | Hayır | 7 | nesine | 1.0552 | 0.7654 | 0.4105 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 14 | meta | 0.6531 | 0.4622 | 0.0799 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 14 | motor | 0.6531 | 0.4622 | 0.0799 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 14 | nesine | 0.6424 | 0.4532 | 0.1538 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 22 | meta | 1.0163 | 0.6131 | 0.0901 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 22 | motor | 1.0163 | 0.6131 | 0.0901 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 22 | nesine | 1.0079 | 0.6092 | 0.0371 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 23 | meta | 0.5486 | 0.3610 | 0.2007 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 23 | motor | 0.5486 | 0.3610 | 0.2007 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 23 | nesine | 0.5096 | 0.3282 | 0.1612 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 22 | meta | 1.1462 | 0.6548 | 0.0575 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 22 | motor | 1.1462 | 0.6548 | 0.0575 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 22 | nesine | 1.1437 | 0.6566 | 0.1233 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 16 | meta | 0.9580 | 0.5657 | 0.1916 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 16 | motor | 0.9580 | 0.5657 | 0.1916 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 16 | nesine | 0.9571 | 0.5591 | 0.2046 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 20 | meta | 1.0188 | 0.6218 | 0.1929 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 20 | motor | 1.0188 | 0.6218 | 0.1929 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 20 | nesine | 1.0797 | 0.6529 | 0.2410 | — |
| KG | yetersiz_ornek | Hayır | 30 | meta | 0.6740 | 0.4807 | 0.1833 | — |
| KG | yetersiz_ornek | Hayır | 30 | motor | 0.6740 | 0.4807 | 0.1833 | — |
| KG | yetersiz_ornek | Hayır | 30 | nesine | 0.6737 | 0.4797 | 0.0668 | — |
| MS | deneysel | Hayır | 22 | meta | 1.1130 | 0.7014 | 0.2433 | — |
| MS | deneysel | Hayır | 22 | motor | 1.1118 | 0.7006 | 0.2427 | — |
| MS | deneysel | Hayır | 22 | nesine | 1.1639 | 0.7406 | 0.3355 | — |
| MS | deneysel | Evet | 6 | meta | 1.0591 | 0.6375 | 0.2814 | — |
| MS | deneysel | Evet | 6 | motor | 1.0592 | 0.6370 | 0.4530 | — |
| MS | deneysel | Evet | 6 | nesine | 1.0465 | 0.6284 | 0.4512 | — |
| MS | deneysel | Evet | 6 | pro | 1.0686 | 0.6502 | 0.2415 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 15 | meta | 1.7080 | 0.7644 | 0.1144 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 15 | motor | 1.7080 | 0.7644 | 0.1144 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 15 | nesine | 1.7206 | 0.7611 | 0.1964 | — |
| MS & KG | yetersiz_ornek | Hayır | 22 | meta | 1.6808 | 0.8069 | 0.1066 | — |
| MS & KG | yetersiz_ornek | Hayır | 22 | motor | 1.6808 | 0.8069 | 0.1066 | — |
| MS & KG | yetersiz_ornek | Hayır | 22 | nesine | 2.0109 | 0.8682 | 0.1276 | — |
| İY | deneysel | Hayır | 8 | meta | 1.0701 | 0.6453 | 0.2162 | — |
| İY | deneysel | Hayır | 8 | motor | 1.0701 | 0.6453 | 0.2161 | — |
| İY | deneysel | Hayır | 8 | nesine | 1.0729 | 0.6471 | 0.2658 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 22 | meta | 0.6110 | 0.4200 | 0.1648 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 22 | motor | 0.6110 | 0.4200 | 0.1648 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 22 | nesine | 0.6111 | 0.4199 | 0.1784 | — |
| İY KG | yetersiz_ornek | Hayır | 14 | meta | 0.5006 | 0.3232 | 0.0177 | — |
| İY KG | yetersiz_ornek | Hayır | 14 | motor | 0.5006 | 0.3232 | 0.0177 | — |
| İY KG | yetersiz_ornek | Hayır | 14 | nesine | 0.5186 | 0.3381 | 0.1463 | — |
| İY/MS | deneysel | Hayır | 8 | meta | 2.1292 | 0.9102 | 0.2706 | — |
| İY/MS | deneysel | Hayır | 8 | motor | 2.1264 | 0.9089 | 0.2686 | — |
| İY/MS | deneysel | Hayır | 8 | nesine | 2.1276 | 0.9172 | 0.2918 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 8 | 0.8843 | 0.7078 | 0.5909 | 0.5031 |
| 2.5 | 14 | 0.7536 | 0.6752 | 0.5493 | 0.4819 |
| 2.5 & KG | 13 | 1.3084 | 1.1934 | 0.7049 | 0.6599 |
| 2Y | 15 | 1.2162 | 1.1889 | 0.7708 | 0.7407 |
| 2Y KG | 9 | 0.4933 | 0.4625 | 0.2958 | 0.2804 |
| 3.5 | 11 | 0.6186 | 0.5511 | 0.4029 | 0.3646 |
| 4.5 | 4 | 0.4360 | 0.5751 | 0.2825 | 0.3842 |
| KG | 15 | 0.6564 | 0.6473 | 0.4645 | 0.4543 |
| MS | 14 | 1.2878 | 1.1831 | 0.7927 | 0.7456 |
| MS & 2.5 | 8 | 1.6848 | 1.7280 | 0.8159 | 0.8108 |
| İY | 5 | 1.1465 | 1.1988 | 0.7241 | 0.7293 |
| İY 1.5 | 10 | 0.7828 | 0.7204 | 0.5751 | 0.5249 |
| İY KG | 6 | 0.4592 | 0.4459 | 0.2845 | 0.2735 |
| İY/MS | 5 | 1.8744 | 1.9625 | 0.8531 | 0.8702 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 8/14 | 5/8 | 5/8 | 5/8 | 0.8843 / 0.7078 / 0.7906 | 0.5909 / 0.5031 / 0.5490 |
| 2.5 | 14/29 | 7/14 | 9/14 | 9/14 | 0.7536 / 0.6752 / 0.6723 | 0.5493 / 0.4819 / 0.4790 |
| 2.5 & KG | 13/22 | 5/13 | 7/13 | 6/13 | 1.3084 / 1.1934 / 1.1980 | 0.7049 / 0.6599 / 0.6587 |
| 2Y | 15/30 | 3/15 | 4/15 | 3/15 | 1.2162 / 1.1889 / 1.2171 | 0.7708 / 0.7407 / 0.7586 |
| 2Y KG | 9/21 | 8/9 | 8/9 | 8/9 | 0.4933 / 0.4625 / 0.4142 | 0.2958 / 0.2804 / 0.2432 |
| 3.5 | 11/21 | 9/11 | 9/11 | 9/11 | 0.6186 / 0.5511 / 0.5110 | 0.4029 / 0.3646 / 0.3343 |
| 4.5 | 4/7 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/14 | — | — | — | — | — |
| En Çok Gol Yarı | 0/22 | — | — | — | — | — |
| Ev 1.5 | 0/23 | — | — | — | — | — |
| Gol Aralığı | 0/22 | — | — | — | — | — |
| Hnd(+1) | 0/16 | — | — | — | — | — |
| Hnd(-1) | 0/20 | — | — | — | — | — |
| KG | 15/30 | 9/15 | 11/15 | 11/15 | 0.6564 / 0.6473 / 0.6324 | 0.4645 / 0.4543 / 0.4399 |
| MS | 14/28 | 6/14 | 4/14 | 4/14 | 1.2878 / 1.1831 / 1.2332 | 0.7927 / 0.7456 / 0.7797 |
| MS & 2.5 | 8/15 | 2/8 | 2/8 | 2/8 | 1.6848 / 1.7280 / 1.7222 | 0.8159 / 0.8108 / 0.8088 |
| MS & KG | 0/22 | — | — | — | — | — |
| İY | 5/8 | 1/5 | 2/5 | 1/5 | 1.1465 / 1.1988 / 1.2287 | 0.7241 / 0.7293 / 0.7489 |
| İY 1.5 | 10/22 | 5/10 | 5/10 | 5/10 | 0.7828 / 0.7204 / 0.7650 | 0.5751 / 0.5249 / 0.5623 |
| İY KG | 6/14 | 5/6 | 5/6 | 5/6 | 0.4592 / 0.4459 / 0.4072 | 0.2845 / 0.2735 / 0.2565 |
| İY/MS | 5/8 | 1/5 | 0/5 | 0/5 | 1.8744 / 1.9625 / 1.9268 | 0.8531 / 0.8702 / 0.8699 |

### Üçünün de en olası seçimi ≥ 1.25 olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 2 | 1/2 | 1/2 | 1/2 |
| 2.5 | 13 | 6/13 | 8/13 | 8/13 |
| 2.5 & KG | 13 | 5/13 | 7/13 | 6/13 |
| 2Y | 14 | 3/14 | 4/14 | 3/14 |
| 2Y KG | 2 | 2/2 | 2/2 | 2/2 |
| 3.5 | 7 | 7/7 | 6/7 | 6/7 |
| 4.5 | 0 | — | — | — |
| KG | 14 | 8/14 | 10/14 | 10/14 |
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
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 10 | 60.0% | 0.3238 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3481 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 0.0% | 0.5939 |
| 2.5 | deneysel | Hayır | 1–1.25 | 4 | 100.0% | 0.2885 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 3 | 33.3% | 0.3129 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 17 | 52.9% | 0.0761 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.0802 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0487 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 12 | 50.0% | 0.1479 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.0489 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 1 | 0.0% | 0.3617 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.4723 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 4 | 75.0% | 0.2381 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 7 | 14.3% | 0.3707 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 46.2% | 0.0726 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 4 | 25.0% | 0.1194 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 19 | 89.5% | 0.1727 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 7 | 85.7% | 0.1122 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 12 | 75.0% | 0.1596 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 50.0% | 0.2554 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6027 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2640 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.0961 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 40.0% | 0.1840 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 75.0% | 0.2224 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 8 | 62.5% | 0.1616 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 14 | 42.9% | 0.0493 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 83.3% | 0.1167 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3615 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 88.9% | 0.2837 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0211 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 14 | 50.0% | 0.0302 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 28.6% | 0.1483 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 1 | 100.0% | 0.6491 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 3 | 33.3% | 0.3430 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2666 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1177 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 2 | 0.0% | 0.3974 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3089 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 75.0% | 0.2317 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.4814 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 5 | 60.0% | 0.2089 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.1432 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 68.4% | 0.2565 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 55.6% | 0.0376 |
| MS | deneysel | Hayır | 1–1.25 | 6 | 66.7% | 0.0775 |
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
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4419 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 66.7% | 0.5758 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 7 | 14.3% | 0.1043 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 7 | 28.6% | 0.2111 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 4 | 50.0% | 0.3864 |
| İY | deneysel | Hayır | 1.8–2.2 | 7 | 57.1% | 0.1570 |
| İY | deneysel | Hayır | 2.2–3 | 1 | 100.0% | 0.6308 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 60.0% | 0.3242 |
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
| 1.5 | Meta | 4 | 2 | 2 | 50.0% | 28.6% |
| 1.5 | Temel motor | 4 | 2 | 2 | 50.0% | 28.6% |
| 1.5 | Nesine | 4 | 2 | 2 | 50.0% | 28.6% |
| 1.5 | İlk Motor | 2 | 1 | 1 | 50.0% | 25.0% |
| 1.5 | Temel motor (aynı maçlar) | 2 | 1 | 1 | 50.0% | 25.0% |
| 2.5 | Meta | 25 | 13 | 12 | 52.0% | 86.2% |
| 2.5 | Temel motor | 25 | 13 | 12 | 52.0% | 86.2% |
| 2.5 | Nesine | 25 | 13 | 12 | 52.0% | 86.2% |
| 2.5 | İlk Motor | 13 | 6 | 7 | 46.2% | 92.9% |
| 2.5 | Temel motor (aynı maçlar) | 13 | 8 | 5 | 61.5% | 92.9% |
| 2.5 & KG | Meta | 22 | 10 | 12 | 45.5% | 100.0% |
| 2.5 & KG | Temel motor | 22 | 10 | 12 | 45.5% | 100.0% |
| 2.5 & KG | Nesine | 22 | 10 | 12 | 45.5% | 100.0% |
| 2.5 & KG | İlk Motor | 13 | 5 | 8 | 38.5% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 13 | 7 | 6 | 53.8% | 100.0% |
| 2Y | Meta | 28 | 11 | 17 | 39.3% | 93.3% |
| 2Y | Temel motor | 28 | 11 | 17 | 39.3% | 93.3% |
| 2Y | Nesine | 28 | 10 | 18 | 35.7% | 93.3% |
| 2Y | İlk Motor | 14 | 3 | 11 | 21.4% | 93.3% |
| 2Y | Temel motor (aynı maçlar) | 14 | 4 | 10 | 28.6% | 93.3% |
| 2Y KG | Meta | 2 | 2 | 0 | 100.0% | 9.5% |
| 2Y KG | Temel motor | 2 | 2 | 0 | 100.0% | 9.5% |
| 2Y KG | Nesine | 2 | 2 | 0 | 100.0% | 9.5% |
| 2Y KG | İlk Motor | 2 | 2 | 0 | 100.0% | 22.2% |
| 2Y KG | Temel motor (aynı maçlar) | 2 | 2 | 0 | 100.0% | 22.2% |
| 3.5 | Meta | 14 | 11 | 3 | 78.6% | 66.7% |
| 3.5 | Temel motor | 14 | 11 | 3 | 78.6% | 66.7% |
| 3.5 | Nesine | 14 | 11 | 3 | 78.6% | 66.7% |
| 3.5 | İlk Motor | 7 | 7 | 0 | 100.0% | 63.6% |
| 3.5 | Temel motor (aynı maçlar) | 7 | 6 | 1 | 85.7% | 63.6% |
| 4.5 | Meta | 1 | 0 | 1 | 0.0% | 14.3% |
| 4.5 | Temel motor | 1 | 0 | 1 | 0.0% | 14.3% |
| 4.5 | Nesine | 1 | 0 | 1 | 0.0% | 14.3% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 13 | 8 | 5 | 61.5% | 92.9% |
| Dep 1.5 | Temel motor | 13 | 8 | 5 | 61.5% | 92.9% |
| Dep 1.5 | Nesine | 13 | 8 | 5 | 61.5% | 92.9% |
| En Çok Gol Yarı | Meta | 22 | 11 | 11 | 50.0% | 100.0% |
| En Çok Gol Yarı | Temel motor | 22 | 11 | 11 | 50.0% | 100.0% |
| En Çok Gol Yarı | Nesine | 22 | 11 | 11 | 50.0% | 100.0% |
| Ev 1.5 | Meta | 17 | 14 | 3 | 82.4% | 73.9% |
| Ev 1.5 | Temel motor | 17 | 14 | 3 | 82.4% | 73.9% |
| Ev 1.5 | Nesine | 17 | 14 | 3 | 82.4% | 73.9% |
| Gol Aralığı | Meta | 22 | 10 | 12 | 45.5% | 100.0% |
| Gol Aralığı | Temel motor | 22 | 10 | 12 | 45.5% | 100.0% |
| Gol Aralığı | Nesine | 22 | 10 | 12 | 45.5% | 100.0% |
| Hnd(+1) | Meta | 13 | 8 | 5 | 61.5% | 81.2% |
| Hnd(+1) | Temel motor | 13 | 8 | 5 | 61.5% | 81.2% |
| Hnd(+1) | Nesine | 13 | 9 | 4 | 69.2% | 81.2% |
| Hnd(-1) | Meta | 15 | 9 | 6 | 60.0% | 75.0% |
| Hnd(-1) | Temel motor | 15 | 9 | 6 | 60.0% | 75.0% |
| Hnd(-1) | Nesine | 15 | 9 | 6 | 60.0% | 75.0% |
| KG | Meta | 28 | 18 | 10 | 64.3% | 93.3% |
| KG | Temel motor | 28 | 18 | 10 | 64.3% | 93.3% |
| KG | Nesine | 28 | 18 | 10 | 64.3% | 93.3% |
| KG | İlk Motor | 14 | 8 | 6 | 57.1% | 93.3% |
| KG | Temel motor (aynı maçlar) | 14 | 10 | 4 | 71.4% | 93.3% |
| MS | Meta | 22 | 5 | 17 | 22.7% | 78.6% |
| MS | Temel motor | 22 | 5 | 17 | 22.7% | 78.6% |
| MS | Nesine | 22 | 5 | 17 | 22.7% | 78.6% |
| MS | İlk Motor | 12 | 6 | 6 | 50.0% | 85.7% |
| MS | Temel motor (aynı maçlar) | 12 | 4 | 8 | 33.3% | 85.7% |
| MS | Pro | 6 | 3 | 3 | 50.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 6 | 2 | 4 | 33.3% | 100.0% |
| MS & 2.5 | Meta | 14 | 4 | 10 | 28.6% | 93.3% |
| MS & 2.5 | Temel motor | 14 | 4 | 10 | 28.6% | 93.3% |
| MS & 2.5 | Nesine | 14 | 4 | 10 | 28.6% | 93.3% |
| MS & 2.5 | İlk Motor | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Meta | 22 | 7 | 15 | 31.8% | 100.0% |
| MS & KG | Temel motor | 22 | 7 | 15 | 31.8% | 100.0% |
| MS & KG | Nesine | 22 | 6 | 16 | 27.3% | 100.0% |
| İY | Meta | 8 | 5 | 3 | 62.5% | 100.0% |
| İY | Temel motor | 8 | 5 | 3 | 62.5% | 100.0% |
| İY | Nesine | 8 | 4 | 4 | 50.0% | 100.0% |
| İY | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| İY 1.5 | Meta | 17 | 12 | 5 | 70.6% | 77.3% |
| İY 1.5 | Temel motor | 17 | 12 | 5 | 70.6% | 77.3% |
| İY 1.5 | Nesine | 17 | 12 | 5 | 70.6% | 77.3% |
| İY 1.5 | İlk Motor | 7 | 5 | 2 | 71.4% | 70.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 7 | 4 | 3 | 57.1% | 70.0% |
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
