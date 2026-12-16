# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 898 tekil maç-pazar kaydı · 377 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 13 | meta | 0.6910 | 0.4893 | 0.2432 | — |
| 1.5 | yetersiz_ornek | Hayır | 13 | motor | 0.6910 | 0.4893 | 0.2432 | — |
| 1.5 | yetersiz_ornek | Hayır | 13 | nesine | 0.7607 | 0.5273 | 0.1916 | — |
| 2.5 | deneysel | Hayır | 26 | meta | 0.6349 | 0.4449 | 0.0642 | — |
| 2.5 | deneysel | Hayır | 26 | motor | 0.6349 | 0.4449 | 0.0643 | — |
| 2.5 | deneysel | Hayır | 26 | nesine | 0.6290 | 0.4419 | 0.0962 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 20 | meta | 1.2033 | 0.6657 | 0.1303 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 20 | motor | 1.2033 | 0.6657 | 0.1303 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 20 | nesine | 1.2282 | 0.6769 | 0.0728 | — |
| 2Y | yetersiz_ornek | Hayır | 27 | meta | 1.1011 | 0.6507 | 0.1189 | — |
| 2Y | yetersiz_ornek | Hayır | 27 | motor | 1.1011 | 0.6507 | 0.1189 | — |
| 2Y | yetersiz_ornek | Hayır | 27 | nesine | 1.1097 | 0.6509 | 0.1275 | — |
| 2Y KG | yetersiz_ornek | Hayır | 20 | meta | 0.4465 | 0.2650 | 0.1863 | — |
| 2Y KG | yetersiz_ornek | Hayır | 20 | motor | 0.4465 | 0.2650 | 0.1863 | — |
| 2Y KG | yetersiz_ornek | Hayır | 20 | nesine | 0.4039 | 0.2268 | 0.1670 | — |
| 3.5 | yetersiz_ornek | Hayır | 19 | meta | 0.5356 | 0.3504 | 0.1423 | — |
| 3.5 | yetersiz_ornek | Hayır | 19 | motor | 0.5356 | 0.3504 | 0.1423 | — |
| 3.5 | yetersiz_ornek | Hayır | 19 | nesine | 0.5029 | 0.3283 | 0.1438 | — |
| 4.5 | yetersiz_ornek | Hayır | 6 | meta | 0.9357 | 0.7184 | 0.3969 | — |
| 4.5 | yetersiz_ornek | Hayır | 6 | motor | 0.9357 | 0.7184 | 0.3969 | — |
| 4.5 | yetersiz_ornek | Hayır | 6 | nesine | 1.2125 | 0.8893 | 0.4964 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 13 | meta | 0.6363 | 0.4456 | 0.1309 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 13 | motor | 0.6363 | 0.4456 | 0.1309 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 13 | nesine | 0.6211 | 0.4325 | 0.1194 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 20 | meta | 0.9927 | 0.5962 | 0.1444 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 20 | motor | 0.9927 | 0.5962 | 0.1444 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 20 | nesine | 0.9830 | 0.5916 | 0.0863 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 22 | meta | 0.5278 | 0.3409 | 0.2386 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 22 | motor | 0.5278 | 0.3409 | 0.2386 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 22 | nesine | 0.4848 | 0.3045 | 0.1982 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 20 | meta | 1.1520 | 0.6567 | 0.0677 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 20 | motor | 1.1520 | 0.6567 | 0.0677 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 20 | nesine | 1.1519 | 0.6593 | 0.1880 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 15 | meta | 0.9446 | 0.5557 | 0.1889 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 15 | motor | 0.9446 | 0.5557 | 0.1889 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 15 | nesine | 0.9458 | 0.5494 | 0.2475 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 19 | meta | 1.0014 | 0.6109 | 0.2052 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 19 | motor | 1.0014 | 0.6109 | 0.2052 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 19 | nesine | 1.0557 | 0.6384 | 0.2771 | — |
| KG | yetersiz_ornek | Hayır | 27 | meta | 0.6817 | 0.4883 | 0.1911 | — |
| KG | yetersiz_ornek | Hayır | 27 | motor | 0.6817 | 0.4883 | 0.1911 | — |
| KG | yetersiz_ornek | Hayır | 27 | nesine | 0.6901 | 0.4955 | 0.0748 | — |
| MS | deneysel | Hayır | 20 | meta | 1.1273 | 0.7084 | 0.2494 | — |
| MS | deneysel | Hayır | 20 | motor | 1.1260 | 0.7076 | 0.2488 | — |
| MS | deneysel | Hayır | 20 | nesine | 1.1749 | 0.7454 | 0.3438 | — |
| MS | deneysel | Evet | 6 | meta | 1.0591 | 0.6375 | 0.2814 | — |
| MS | deneysel | Evet | 6 | motor | 1.0592 | 0.6370 | 0.4530 | — |
| MS | deneysel | Evet | 6 | nesine | 1.0465 | 0.6284 | 0.4512 | — |
| MS | deneysel | Evet | 6 | pro | 1.0686 | 0.6502 | 0.2415 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 15 | meta | 1.7080 | 0.7644 | 0.1144 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 15 | motor | 1.7080 | 0.7644 | 0.1144 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 15 | nesine | 1.7206 | 0.7611 | 0.1964 | — |
| MS & KG | yetersiz_ornek | Hayır | 20 | meta | 1.6853 | 0.8140 | 0.0715 | — |
| MS & KG | yetersiz_ornek | Hayır | 20 | motor | 1.6853 | 0.8140 | 0.0715 | — |
| MS & KG | yetersiz_ornek | Hayır | 20 | nesine | 1.9535 | 0.8427 | 0.1344 | — |
| İY | deneysel | Hayır | 8 | meta | 1.0701 | 0.6453 | 0.2162 | — |
| İY | deneysel | Hayır | 8 | motor | 1.0701 | 0.6453 | 0.2161 | — |
| İY | deneysel | Hayır | 8 | nesine | 1.0729 | 0.6471 | 0.2658 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 19 | meta | 0.6190 | 0.4274 | 0.1247 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 19 | motor | 0.6190 | 0.4274 | 0.1247 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 19 | nesine | 0.6234 | 0.4307 | 0.1722 | — |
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
| 2.5 | 12 | 0.6700 | 0.6453 | 0.4766 | 0.4529 |
| 2.5 & KG | 11 | 1.2877 | 1.2185 | 0.6798 | 0.6706 |
| 2Y | 13 | 1.1477 | 1.1754 | 0.7083 | 0.7134 |
| 2Y KG | 9 | 0.4933 | 0.4625 | 0.2958 | 0.2804 |
| 3.5 | 9 | 0.5971 | 0.5770 | 0.3766 | 0.3890 |
| 4.5 | 3 | 0.5135 | 0.6727 | 0.3541 | 0.4720 |
| KG | 13 | 0.6829 | 0.6620 | 0.4895 | 0.4688 |
| MS | 13 | 1.1374 | 1.1548 | 0.7128 | 0.7181 |
| MS & 2.5 | 8 | 1.6848 | 1.7280 | 0.8159 | 0.8108 |
| İY | 5 | 1.1465 | 1.1988 | 0.7241 | 0.7293 |
| İY 1.5 | 8 | 0.7531 | 0.7501 | 0.5425 | 0.5525 |
| İY KG | 6 | 0.4592 | 0.4459 | 0.2845 | 0.2735 |
| İY/MS | 5 | 1.8744 | 1.9625 | 0.8531 | 0.8702 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 7/13 | 5/7 | 5/7 | 5/7 | 0.6270 / 0.6167 / 0.6538 | 0.4273 / 0.4187 / 0.4325 |
| 2.5 | 12/26 | 7/12 | 8/12 | 8/12 | 0.6700 / 0.6453 / 0.6359 | 0.4766 / 0.4529 / 0.4443 |
| 2.5 & KG | 11/20 | 5/11 | 6/11 | 5/11 | 1.2877 / 1.2185 / 1.2414 | 0.6798 / 0.6706 / 0.6788 |
| 2Y | 13/27 | 3/13 | 4/13 | 3/13 | 1.1477 / 1.1754 / 1.1999 | 0.7083 / 0.7134 / 0.7247 |
| 2Y KG | 9/20 | 8/9 | 8/9 | 8/9 | 0.4933 / 0.4625 / 0.4142 | 0.2958 / 0.2804 / 0.2432 |
| 3.5 | 9/19 | 8/9 | 7/9 | 7/9 | 0.5971 / 0.5770 / 0.5535 | 0.3766 / 0.3890 / 0.3724 |
| 4.5 | 3/6 | 2/3 | 2/3 | 2/3 | 0.5135 / 0.6727 / 0.8843 | 0.3541 / 0.4720 / 0.5704 |
| Dep 1.5 | 0/13 | — | — | — | — | — |
| En Çok Gol Yarı | 0/20 | — | — | — | — | — |
| Ev 1.5 | 0/22 | — | — | — | — | — |
| Gol Aralığı | 0/20 | — | — | — | — | — |
| Hnd(+1) | 0/15 | — | — | — | — | — |
| Hnd(-1) | 0/19 | — | — | — | — | — |
| KG | 13/27 | 7/13 | 9/13 | 9/13 | 0.6829 / 0.6620 / 0.6591 | 0.4895 / 0.4688 / 0.4659 |
| MS | 13/26 | 6/13 | 4/13 | 4/13 | 1.1374 / 1.1548 / 1.1886 | 0.7128 / 0.7181 / 0.7409 |
| MS & 2.5 | 8/15 | 2/8 | 2/8 | 2/8 | 1.6848 / 1.7280 / 1.7222 | 0.8159 / 0.8108 / 0.8088 |
| MS & KG | 0/20 | — | — | — | — | — |
| İY | 5/8 | 1/5 | 2/5 | 1/5 | 1.1465 / 1.1988 / 1.2287 | 0.7241 / 0.7293 / 0.7489 |
| İY 1.5 | 8/19 | 5/8 | 4/8 | 4/8 | 0.7531 / 0.7501 / 0.8061 | 0.5425 / 0.5525 / 0.5981 |
| İY KG | 6/14 | 5/6 | 5/6 | 5/6 | 0.4592 / 0.4459 / 0.4072 | 0.2845 / 0.2735 / 0.2565 |
| İY/MS | 5/8 | 1/5 | 0/5 | 0/5 | 1.8744 / 1.9625 / 1.9268 | 0.8531 / 0.8702 / 0.8699 |

### Üçünün de en olası seçimi ≥ 1.25 olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 2 | 1/2 | 1/2 | 1/2 |
| 2.5 | 11 | 6/11 | 7/11 | 7/11 |
| 2.5 & KG | 11 | 5/11 | 6/11 | 5/11 |
| 2Y | 13 | 3/13 | 4/13 | 3/13 |
| 2Y KG | 2 | 2/2 | 2/2 | 2/2 |
| 3.5 | 6 | 6/6 | 5/6 | 5/6 |
| 4.5 | 0 | — | — | — |
| KG | 12 | 6/12 | 8/12 | 8/12 |
| MS | 12 | 6/12 | 4/12 | 4/12 |
| MS & 2.5 | 8 | 2/8 | 2/8 | 2/8 |
| İY | 5 | 1/5 | 2/5 | 1/5 |
| İY 1.5 | 6 | 5/6 | 4/6 | 4/6 |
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
| 2.5 | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1442 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 16 | 56.2% | 0.0451 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0205 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0487 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 12 | 50.0% | 0.1479 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 6 | 33.3% | 0.1548 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2562 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 4 | 75.0% | 0.2381 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 20.0% | 0.2984 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 46.2% | 0.0726 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 4 | 25.0% | 0.1194 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 18 | 88.9% | 0.1682 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 83.3% | 0.0866 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 11 | 72.7% | 0.1351 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3557 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6027 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2640 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.0961 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 4 | 50.0% | 0.2330 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 75.0% | 0.2224 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 8 | 62.5% | 0.1616 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 12 | 50.0% | 0.1329 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 83.3% | 0.1167 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3615 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 100.0% | 0.3984 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0211 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 53.8% | 0.0694 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 6 | 16.7% | 0.2680 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 1 | 100.0% | 0.6491 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 3 | 33.3% | 0.3430 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2666 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1177 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 0.0% | 0.3829 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3089 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 75.0% | 0.2317 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.4814 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 75.0% | 0.3659 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.1432 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 17 | 64.7% | 0.2368 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 8 | 62.5% | 0.1060 |
| MS | deneysel | Hayır | 1–1.25 | 4 | 75.0% | 0.0252 |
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
| MS & KG | yetersiz_ornek | Hayır | 10+ | 3 | 33.3% | 0.3576 |
| İY | deneysel | Hayır | 1.8–2.2 | 7 | 57.1% | 0.1570 |
| İY | deneysel | Hayır | 2.2–3 | 1 | 100.0% | 0.6308 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 4 | 50.0% | 0.4841 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3576 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 11 | 72.7% | 0.2151 |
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
| 2.5 | Meta | 22 | 12 | 10 | 54.5% | 84.6% |
| 2.5 | Temel motor | 22 | 12 | 10 | 54.5% | 84.6% |
| 2.5 | Nesine | 22 | 12 | 10 | 54.5% | 84.6% |
| 2.5 | İlk Motor | 11 | 6 | 5 | 54.5% | 91.7% |
| 2.5 | Temel motor (aynı maçlar) | 11 | 7 | 4 | 63.6% | 91.7% |
| 2.5 & KG | Meta | 20 | 9 | 11 | 45.0% | 100.0% |
| 2.5 & KG | Temel motor | 20 | 9 | 11 | 45.0% | 100.0% |
| 2.5 & KG | Nesine | 20 | 9 | 11 | 45.0% | 100.0% |
| 2.5 & KG | İlk Motor | 11 | 5 | 6 | 45.5% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 11 | 6 | 5 | 54.5% | 100.0% |
| 2Y | Meta | 26 | 11 | 15 | 42.3% | 96.3% |
| 2Y | Temel motor | 26 | 11 | 15 | 42.3% | 96.3% |
| 2Y | Nesine | 26 | 10 | 16 | 38.5% | 96.3% |
| 2Y | İlk Motor | 13 | 3 | 10 | 23.1% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 13 | 4 | 9 | 30.8% | 100.0% |
| 2Y KG | Meta | 2 | 2 | 0 | 100.0% | 10.0% |
| 2Y KG | Temel motor | 2 | 2 | 0 | 100.0% | 10.0% |
| 2Y KG | Nesine | 2 | 2 | 0 | 100.0% | 10.0% |
| 2Y KG | İlk Motor | 2 | 2 | 0 | 100.0% | 22.2% |
| 2Y KG | Temel motor (aynı maçlar) | 2 | 2 | 0 | 100.0% | 22.2% |
| 3.5 | Meta | 13 | 10 | 3 | 76.9% | 68.4% |
| 3.5 | Temel motor | 13 | 10 | 3 | 76.9% | 68.4% |
| 3.5 | Nesine | 13 | 10 | 3 | 76.9% | 68.4% |
| 3.5 | İlk Motor | 6 | 6 | 0 | 100.0% | 66.7% |
| 3.5 | Temel motor (aynı maçlar) | 6 | 5 | 1 | 83.3% | 66.7% |
| 4.5 | Meta | 1 | 0 | 1 | 0.0% | 16.7% |
| 4.5 | Temel motor | 1 | 0 | 1 | 0.0% | 16.7% |
| 4.5 | Nesine | 1 | 0 | 1 | 0.0% | 16.7% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 12 | 8 | 4 | 66.7% | 92.3% |
| Dep 1.5 | Temel motor | 12 | 8 | 4 | 66.7% | 92.3% |
| Dep 1.5 | Nesine | 12 | 8 | 4 | 66.7% | 92.3% |
| En Çok Gol Yarı | Meta | 20 | 11 | 9 | 55.0% | 100.0% |
| En Çok Gol Yarı | Temel motor | 20 | 11 | 9 | 55.0% | 100.0% |
| En Çok Gol Yarı | Nesine | 20 | 11 | 9 | 55.0% | 100.0% |
| Ev 1.5 | Meta | 16 | 14 | 2 | 87.5% | 72.7% |
| Ev 1.5 | Temel motor | 16 | 14 | 2 | 87.5% | 72.7% |
| Ev 1.5 | Nesine | 16 | 14 | 2 | 87.5% | 72.7% |
| Gol Aralığı | Meta | 20 | 9 | 11 | 45.0% | 100.0% |
| Gol Aralığı | Temel motor | 20 | 9 | 11 | 45.0% | 100.0% |
| Gol Aralığı | Nesine | 20 | 9 | 11 | 45.0% | 100.0% |
| Hnd(+1) | Meta | 12 | 8 | 4 | 66.7% | 80.0% |
| Hnd(+1) | Temel motor | 12 | 8 | 4 | 66.7% | 80.0% |
| Hnd(+1) | Nesine | 12 | 9 | 3 | 75.0% | 80.0% |
| Hnd(-1) | Meta | 14 | 9 | 5 | 64.3% | 73.7% |
| Hnd(-1) | Temel motor | 14 | 9 | 5 | 64.3% | 73.7% |
| Hnd(-1) | Nesine | 14 | 9 | 5 | 64.3% | 73.7% |
| KG | Meta | 25 | 16 | 9 | 64.0% | 92.6% |
| KG | Temel motor | 25 | 16 | 9 | 64.0% | 92.6% |
| KG | Nesine | 25 | 15 | 10 | 60.0% | 92.6% |
| KG | İlk Motor | 12 | 6 | 6 | 50.0% | 92.3% |
| KG | Temel motor (aynı maçlar) | 12 | 8 | 4 | 66.7% | 92.3% |
| MS | Meta | 22 | 5 | 17 | 22.7% | 84.6% |
| MS | Temel motor | 22 | 5 | 17 | 22.7% | 84.6% |
| MS | Nesine | 22 | 5 | 17 | 22.7% | 84.6% |
| MS | İlk Motor | 12 | 6 | 6 | 50.0% | 92.3% |
| MS | Temel motor (aynı maçlar) | 12 | 4 | 8 | 33.3% | 92.3% |
| MS | Pro | 6 | 3 | 3 | 50.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 6 | 2 | 4 | 33.3% | 100.0% |
| MS & 2.5 | Meta | 14 | 4 | 10 | 28.6% | 93.3% |
| MS & 2.5 | Temel motor | 14 | 4 | 10 | 28.6% | 93.3% |
| MS & 2.5 | Nesine | 14 | 4 | 10 | 28.6% | 93.3% |
| MS & 2.5 | İlk Motor | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Meta | 20 | 6 | 14 | 30.0% | 100.0% |
| MS & KG | Temel motor | 20 | 6 | 14 | 30.0% | 100.0% |
| MS & KG | Nesine | 20 | 6 | 14 | 30.0% | 100.0% |
| İY | Meta | 8 | 5 | 3 | 62.5% | 100.0% |
| İY | Temel motor | 8 | 5 | 3 | 62.5% | 100.0% |
| İY | Nesine | 8 | 4 | 4 | 50.0% | 100.0% |
| İY | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| İY 1.5 | Meta | 15 | 11 | 4 | 73.3% | 78.9% |
| İY 1.5 | Temel motor | 15 | 11 | 4 | 73.3% | 78.9% |
| İY 1.5 | Nesine | 15 | 11 | 4 | 73.3% | 78.9% |
| İY 1.5 | İlk Motor | 6 | 5 | 1 | 83.3% | 75.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 6 | 4 | 2 | 66.7% | 75.0% |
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
