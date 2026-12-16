# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 898 tekil maç-pazar kaydı · 338 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 11 | meta | 0.5568 | 0.3686 | 0.1495 | — |
| 1.5 | yetersiz_ornek | Hayır | 11 | motor | 0.5568 | 0.3686 | 0.1495 | — |
| 1.5 | yetersiz_ornek | Hayır | 11 | nesine | 0.5620 | 0.3676 | 0.2185 | — |
| 2.5 | deneysel | Hayır | 24 | meta | 0.6248 | 0.4351 | 0.0647 | — |
| 2.5 | deneysel | Hayır | 24 | motor | 0.6248 | 0.4352 | 0.0648 | — |
| 2.5 | deneysel | Hayır | 24 | nesine | 0.6177 | 0.4311 | 0.0978 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 18 | meta | 1.2185 | 0.6676 | 0.1398 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 18 | motor | 1.2185 | 0.6676 | 0.1398 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 18 | nesine | 1.2511 | 0.6808 | 0.1374 | — |
| 2Y | yetersiz_ornek | Hayır | 25 | meta | 1.0887 | 0.6413 | 0.1312 | — |
| 2Y | yetersiz_ornek | Hayır | 25 | motor | 1.0887 | 0.6413 | 0.1312 | — |
| 2Y | yetersiz_ornek | Hayır | 25 | nesine | 1.0973 | 0.6412 | 0.1395 | — |
| 2Y KG | yetersiz_ornek | Hayır | 18 | meta | 0.4570 | 0.2748 | 0.1741 | — |
| 2Y KG | yetersiz_ornek | Hayır | 18 | motor | 0.4570 | 0.2748 | 0.1741 | — |
| 2Y KG | yetersiz_ornek | Hayır | 18 | nesine | 0.4232 | 0.2423 | 0.1808 | — |
| 3.5 | yetersiz_ornek | Hayır | 17 | meta | 0.5551 | 0.3688 | 0.1229 | — |
| 3.5 | yetersiz_ornek | Hayır | 17 | motor | 0.5551 | 0.3688 | 0.1229 | — |
| 3.5 | yetersiz_ornek | Hayır | 17 | nesine | 0.5293 | 0.3521 | 0.1325 | — |
| 4.5 | yetersiz_ornek | Hayır | 6 | meta | 0.9357 | 0.7184 | 0.3969 | — |
| 4.5 | yetersiz_ornek | Hayır | 6 | motor | 0.9357 | 0.7184 | 0.3969 | — |
| 4.5 | yetersiz_ornek | Hayır | 6 | nesine | 1.2125 | 0.8893 | 0.4964 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 11 | meta | 0.6432 | 0.4523 | 0.2350 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 11 | motor | 0.6432 | 0.4523 | 0.2350 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 11 | nesine | 0.6318 | 0.4423 | 0.1637 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 18 | meta | 1.0201 | 0.6163 | 0.1020 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 18 | motor | 1.0201 | 0.6163 | 0.1020 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 18 | nesine | 1.0079 | 0.6100 | 0.0367 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 20 | meta | 0.5349 | 0.3481 | 0.2258 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 20 | motor | 0.5349 | 0.3481 | 0.2258 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 20 | nesine | 0.4945 | 0.3143 | 0.1859 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 18 | meta | 1.1157 | 0.6327 | 0.0487 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 18 | motor | 1.1157 | 0.6327 | 0.0487 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 18 | nesine | 1.1127 | 0.6325 | 0.2105 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 13 | meta | 1.0055 | 0.5993 | 0.2053 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 13 | motor | 1.0055 | 0.5993 | 0.2053 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 13 | nesine | 1.0239 | 0.6035 | 0.3388 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 17 | meta | 0.9208 | 0.5480 | 0.1516 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 17 | motor | 0.9208 | 0.5480 | 0.1516 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 17 | nesine | 0.9356 | 0.5521 | 0.3003 | — |
| KG | yetersiz_ornek | Hayır | 25 | meta | 0.6690 | 0.4757 | 0.2037 | — |
| KG | yetersiz_ornek | Hayır | 25 | motor | 0.6690 | 0.4757 | 0.2037 | — |
| KG | yetersiz_ornek | Hayır | 25 | nesine | 0.6753 | 0.4809 | 0.0778 | — |
| MS | deneysel | Hayır | 18 | meta | 1.1235 | 0.7075 | 0.2835 | — |
| MS | deneysel | Hayır | 18 | motor | 1.1221 | 0.7066 | 0.2829 | — |
| MS | deneysel | Hayır | 18 | nesine | 1.1747 | 0.7473 | 0.3191 | — |
| MS | deneysel | Evet | 6 | meta | 1.0591 | 0.6375 | 0.2814 | — |
| MS | deneysel | Evet | 6 | motor | 1.0592 | 0.6370 | 0.4530 | — |
| MS | deneysel | Evet | 6 | nesine | 1.0465 | 0.6284 | 0.4512 | — |
| MS | deneysel | Evet | 6 | pro | 1.0686 | 0.6502 | 0.2415 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 13 | meta | 1.6460 | 0.7368 | 0.0888 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 13 | motor | 1.6460 | 0.7368 | 0.0888 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 13 | nesine | 1.6578 | 0.7319 | 0.2165 | — |
| MS & KG | yetersiz_ornek | Hayır | 18 | meta | 1.6640 | 0.8081 | 0.0501 | — |
| MS & KG | yetersiz_ornek | Hayır | 18 | motor | 1.6640 | 0.8081 | 0.0501 | — |
| MS & KG | yetersiz_ornek | Hayır | 18 | nesine | 1.8574 | 0.8178 | 0.1225 | — |
| İY | deneysel | Hayır | 6 | meta | 1.1376 | 0.6906 | 0.1914 | — |
| İY | deneysel | Hayır | 6 | motor | 1.1377 | 0.6907 | 0.1915 | — |
| İY | deneysel | Hayır | 6 | nesine | 1.1509 | 0.6990 | 0.1655 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 17 | meta | 0.6450 | 0.4521 | 0.1009 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 17 | motor | 0.6450 | 0.4521 | 0.1009 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 17 | nesine | 0.6543 | 0.4594 | 0.1863 | — |
| İY KG | yetersiz_ornek | Hayır | 13 | meta | 0.5201 | 0.3407 | 0.0023 | — |
| İY KG | yetersiz_ornek | Hayır | 13 | motor | 0.5201 | 0.3407 | 0.0023 | — |
| İY KG | yetersiz_ornek | Hayır | 13 | nesine | 0.5469 | 0.3611 | 0.1683 | — |
| İY/MS | deneysel | Hayır | 6 | meta | 2.1187 | 0.9056 | 0.2762 | — |
| İY/MS | deneysel | Hayır | 6 | motor | 2.1161 | 0.9044 | 0.2740 | — |
| İY/MS | deneysel | Hayır | 6 | nesine | 2.1110 | 0.9088 | 0.2958 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 6 | 0.4662 | 0.4611 | 0.2870 | 0.2817 |
| 2.5 | 11 | 0.6562 | 0.6239 | 0.4628 | 0.4318 |
| 2.5 & KG | 10 | 1.3037 | 1.2200 | 0.6788 | 0.6628 |
| 2Y | 12 | 1.1202 | 1.1563 | 0.6922 | 0.7012 |
| 2Y KG | 8 | 0.5098 | 0.4715 | 0.3098 | 0.2892 |
| 3.5 | 8 | 0.6205 | 0.5929 | 0.3953 | 0.4048 |
| 4.5 | 3 | 0.5135 | 0.6727 | 0.3541 | 0.4720 |
| KG | 12 | 0.6689 | 0.6407 | 0.4756 | 0.4479 |
| MS | 12 | 1.1116 | 1.1370 | 0.6959 | 0.7059 |
| MS & 2.5 | 7 | 1.5801 | 1.6289 | 0.7844 | 0.7789 |
| İY | 4 | 1.2065 | 1.2677 | 0.7688 | 0.7732 |
| İY 1.5 | 7 | 0.7990 | 0.7925 | 0.5848 | 0.5935 |
| İY KG | 5 | 0.5054 | 0.4858 | 0.3248 | 0.3092 |
| İY/MS | 4 | 1.7313 | 1.8589 | 0.8158 | 0.8423 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 6/11 | 5/6 | 5/6 | 5/6 | 0.4662 / 0.4611 / 0.4078 | 0.2870 / 0.2817 / 0.2458 |
| 2.5 | 11/24 | 7/11 | 8/11 | 8/11 | 0.6562 / 0.6239 / 0.6091 | 0.4628 / 0.4318 / 0.4180 |
| 2.5 & KG | 10/18 | 5/10 | 6/10 | 5/10 | 1.3037 / 1.2200 / 1.2471 | 0.6788 / 0.6628 / 0.6696 |
| 2Y | 12/25 | 3/12 | 4/12 | 3/12 | 1.1202 / 1.1563 / 1.1816 | 0.6922 / 0.7012 / 0.7129 |
| 2Y KG | 8/18 | 7/8 | 7/8 | 7/8 | 0.5098 / 0.4715 / 0.4304 | 0.3098 / 0.2892 / 0.2582 |
| 3.5 | 8/17 | 7/8 | 6/8 | 6/8 | 0.6205 / 0.5929 / 0.5752 | 0.3953 / 0.4048 / 0.3940 |
| 4.5 | 3/6 | 2/3 | 2/3 | 2/3 | 0.5135 / 0.6727 / 0.8843 | 0.3541 / 0.4720 / 0.5704 |
| Dep 1.5 | 0/11 | — | — | — | — | — |
| En Çok Gol Yarı | 0/18 | — | — | — | — | — |
| Ev 1.5 | 0/20 | — | — | — | — | — |
| Gol Aralığı | 0/18 | — | — | — | — | — |
| Hnd(+1) | 0/13 | — | — | — | — | — |
| Hnd(-1) | 0/17 | — | — | — | — | — |
| KG | 12/25 | 7/12 | 9/12 | 9/12 | 0.6689 / 0.6407 / 0.6312 | 0.4756 / 0.4479 / 0.4386 |
| MS | 12/24 | 6/12 | 4/12 | 4/12 | 1.1116 / 1.1370 / 1.1702 | 0.6959 / 0.7059 / 0.7278 |
| MS & 2.5 | 7/13 | 2/7 | 2/7 | 2/7 | 1.5801 / 1.6289 / 1.6161 | 0.7844 / 0.7789 / 0.7746 |
| MS & KG | 0/18 | — | — | — | — | — |
| İY | 4/6 | 0/4 | 1/4 | 0/4 | 1.2065 / 1.2677 / 1.3082 | 0.7688 / 0.7732 / 0.7983 |
| İY 1.5 | 7/17 | 4/7 | 3/7 | 3/7 | 0.7990 / 0.7925 / 0.8590 | 0.5848 / 0.5935 / 0.6479 |
| İY KG | 5/13 | 4/5 | 4/5 | 4/5 | 0.5054 / 0.4858 / 0.4585 | 0.3248 / 0.3092 / 0.3000 |
| İY/MS | 4/6 | 1/4 | 0/4 | 0/4 | 1.7313 / 1.8589 / 1.8082 | 0.8158 / 0.8423 / 0.8357 |

### Üçünün de en olası seçimi ≥ 1.25 olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 2 | 1/2 | 1/2 | 1/2 |
| 2.5 | 10 | 6/10 | 7/10 | 7/10 |
| 2.5 & KG | 10 | 5/10 | 6/10 | 5/10 |
| 2Y | 12 | 3/12 | 4/12 | 3/12 |
| 2Y KG | 2 | 2/2 | 2/2 | 2/2 |
| 3.5 | 5 | 5/5 | 4/5 | 4/5 |
| 4.5 | 0 | — | — | — |
| KG | 11 | 6/11 | 8/11 | 8/11 |
| MS | 11 | 6/11 | 4/11 | 4/11 |
| MS & 2.5 | 7 | 2/7 | 2/7 | 2/7 |
| İY | 4 | 0/4 | 1/4 | 0/4 |
| İY 1.5 | 5 | 4/5 | 3/5 | 3/5 |
| İY KG | 0 | — | — | — |
| İY/MS | 4 | 1/4 | 0/4 | 0/4 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 7 | 85.7% | 0.1402 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3481 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 0.0% | 0.5939 |
| 2.5 | deneysel | Hayır | 1–1.25 | 4 | 100.0% | 0.2885 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1442 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 15 | 60.0% | 0.0091 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 3 | 33.3% | 0.1835 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0487 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 11 | 54.5% | 0.1172 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 5 | 40.0% | 0.2650 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2562 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 4 | 75.0% | 0.2381 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 20.0% | 0.2984 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 12 | 50.0% | 0.1149 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0375 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1522 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.0534 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 70.0% | 0.1124 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3557 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6027 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2640 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0135 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 4 | 50.0% | 0.2330 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 3 | 100.0% | 0.4763 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 8 | 62.5% | 0.1616 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 10 | 40.0% | 0.0543 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 83.3% | 0.1167 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3649 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 100.0% | 0.4009 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0211 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 12 | 58.3% | 0.1150 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 5 | 20.0% | 0.2305 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 1 | 100.0% | 0.6491 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 2 | 0.0% | 0.6815 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2666 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0224 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 0.0% | 0.3829 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 4 | 50.0% | 0.1998 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 85.7% | 0.2894 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.4814 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 75.0% | 0.3659 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.1432 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 16 | 68.8% | 0.2141 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 7 | 71.4% | 0.1973 |
| MS | deneysel | Hayır | 1–1.25 | 4 | 75.0% | 0.0252 |
| MS | deneysel | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6651 |
| MS | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6144 |
| MS | deneysel | Hayır | 1.5–1.8 | 3 | 66.7% | 0.2048 |
| MS | deneysel | Hayır | 1.8–2.2 | 6 | 0.0% | 0.4156 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2722 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4412 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 100.0% | 0.6221 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 7 | 14.3% | 0.1869 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 3 | 33.3% | 0.0818 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 66.7% | 0.5758 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 6 | 16.7% | 0.0782 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 6 | 16.7% | 0.2913 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 3 | 33.3% | 0.3576 |
| İY | deneysel | Hayır | 1.8–2.2 | 5 | 40.0% | 0.1035 |
| İY | deneysel | Hayır | 2.2–3 | 1 | 100.0% | 0.6308 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 3 | 33.3% | 0.5488 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3576 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 70.0% | 0.2002 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0420 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 13 | 76.9% | 0.0023 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.3746 |
| İY/MS | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.2735 |
| İY/MS | deneysel | Hayır | 3–5 | 4 | 0.0% | 0.2522 |

## Gerçek Nesine oranı ≥ 1.25: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 4 | 2 | 2 | 50.0% | 36.4% |
| 1.5 | Temel motor | 4 | 2 | 2 | 50.0% | 36.4% |
| 1.5 | Nesine | 4 | 2 | 2 | 50.0% | 36.4% |
| 1.5 | İlk Motor | 2 | 1 | 1 | 50.0% | 33.3% |
| 1.5 | Temel motor (aynı maçlar) | 2 | 1 | 1 | 50.0% | 33.3% |
| 2.5 | Meta | 20 | 11 | 9 | 55.0% | 83.3% |
| 2.5 | Temel motor | 20 | 11 | 9 | 55.0% | 83.3% |
| 2.5 | Nesine | 20 | 11 | 9 | 55.0% | 83.3% |
| 2.5 | İlk Motor | 10 | 6 | 4 | 60.0% | 90.9% |
| 2.5 | Temel motor (aynı maçlar) | 10 | 7 | 3 | 70.0% | 90.9% |
| 2.5 & KG | Meta | 18 | 9 | 9 | 50.0% | 100.0% |
| 2.5 & KG | Temel motor | 18 | 9 | 9 | 50.0% | 100.0% |
| 2.5 & KG | Nesine | 18 | 8 | 10 | 44.4% | 100.0% |
| 2.5 & KG | İlk Motor | 10 | 5 | 5 | 50.0% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 10 | 6 | 4 | 60.0% | 100.0% |
| 2Y | Meta | 24 | 11 | 13 | 45.8% | 96.0% |
| 2Y | Temel motor | 24 | 11 | 13 | 45.8% | 96.0% |
| 2Y | Nesine | 24 | 10 | 14 | 41.7% | 96.0% |
| 2Y | İlk Motor | 12 | 3 | 9 | 25.0% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 12 | 4 | 8 | 33.3% | 100.0% |
| 2Y KG | Meta | 2 | 2 | 0 | 100.0% | 11.1% |
| 2Y KG | Temel motor | 2 | 2 | 0 | 100.0% | 11.1% |
| 2Y KG | Nesine | 2 | 2 | 0 | 100.0% | 11.1% |
| 2Y KG | İlk Motor | 2 | 2 | 0 | 100.0% | 25.0% |
| 2Y KG | Temel motor (aynı maçlar) | 2 | 2 | 0 | 100.0% | 25.0% |
| 3.5 | Meta | 12 | 9 | 3 | 75.0% | 70.6% |
| 3.5 | Temel motor | 12 | 9 | 3 | 75.0% | 70.6% |
| 3.5 | Nesine | 12 | 9 | 3 | 75.0% | 70.6% |
| 3.5 | İlk Motor | 5 | 5 | 0 | 100.0% | 62.5% |
| 3.5 | Temel motor (aynı maçlar) | 5 | 4 | 1 | 80.0% | 62.5% |
| 4.5 | Meta | 1 | 0 | 1 | 0.0% | 16.7% |
| 4.5 | Temel motor | 1 | 0 | 1 | 0.0% | 16.7% |
| 4.5 | Nesine | 1 | 0 | 1 | 0.0% | 16.7% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 10 | 7 | 3 | 70.0% | 90.9% |
| Dep 1.5 | Temel motor | 10 | 7 | 3 | 70.0% | 90.9% |
| Dep 1.5 | Nesine | 10 | 7 | 3 | 70.0% | 90.9% |
| En Çok Gol Yarı | Meta | 18 | 9 | 9 | 50.0% | 100.0% |
| En Çok Gol Yarı | Temel motor | 18 | 9 | 9 | 50.0% | 100.0% |
| En Çok Gol Yarı | Nesine | 18 | 9 | 9 | 50.0% | 100.0% |
| Ev 1.5 | Meta | 14 | 12 | 2 | 85.7% | 70.0% |
| Ev 1.5 | Temel motor | 14 | 12 | 2 | 85.7% | 70.0% |
| Ev 1.5 | Nesine | 14 | 12 | 2 | 85.7% | 70.0% |
| Gol Aralığı | Meta | 18 | 9 | 9 | 50.0% | 100.0% |
| Gol Aralığı | Temel motor | 18 | 9 | 9 | 50.0% | 100.0% |
| Gol Aralığı | Nesine | 18 | 9 | 9 | 50.0% | 100.0% |
| Hnd(+1) | Meta | 11 | 7 | 4 | 63.6% | 84.6% |
| Hnd(+1) | Temel motor | 11 | 7 | 4 | 63.6% | 84.6% |
| Hnd(+1) | Nesine | 11 | 8 | 3 | 72.7% | 84.6% |
| Hnd(-1) | Meta | 13 | 9 | 4 | 69.2% | 76.5% |
| Hnd(-1) | Temel motor | 13 | 9 | 4 | 69.2% | 76.5% |
| Hnd(-1) | Nesine | 13 | 9 | 4 | 69.2% | 76.5% |
| KG | Meta | 23 | 16 | 7 | 69.6% | 92.0% |
| KG | Temel motor | 23 | 16 | 7 | 69.6% | 92.0% |
| KG | Nesine | 23 | 15 | 8 | 65.2% | 92.0% |
| KG | İlk Motor | 11 | 6 | 5 | 54.5% | 91.7% |
| KG | Temel motor (aynı maçlar) | 11 | 8 | 3 | 72.7% | 91.7% |
| MS | Meta | 20 | 4 | 16 | 20.0% | 83.3% |
| MS | Temel motor | 20 | 4 | 16 | 20.0% | 83.3% |
| MS | Nesine | 20 | 4 | 16 | 20.0% | 83.3% |
| MS | İlk Motor | 11 | 6 | 5 | 54.5% | 91.7% |
| MS | Temel motor (aynı maçlar) | 11 | 4 | 7 | 36.4% | 91.7% |
| MS | Pro | 6 | 3 | 3 | 50.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 6 | 2 | 4 | 33.3% | 100.0% |
| MS & 2.5 | Meta | 12 | 4 | 8 | 33.3% | 92.3% |
| MS & 2.5 | Temel motor | 12 | 4 | 8 | 33.3% | 92.3% |
| MS & 2.5 | Nesine | 12 | 4 | 8 | 33.3% | 92.3% |
| MS & 2.5 | İlk Motor | 7 | 2 | 5 | 28.6% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 7 | 2 | 5 | 28.6% | 100.0% |
| MS & KG | Meta | 18 | 5 | 13 | 27.8% | 100.0% |
| MS & KG | Temel motor | 18 | 5 | 13 | 27.8% | 100.0% |
| MS & KG | Nesine | 18 | 6 | 12 | 33.3% | 100.0% |
| İY | Meta | 6 | 3 | 3 | 50.0% | 100.0% |
| İY | Temel motor | 6 | 3 | 3 | 50.0% | 100.0% |
| İY | Nesine | 6 | 2 | 4 | 33.3% | 100.0% |
| İY | İlk Motor | 4 | 0 | 4 | 0.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 4 | 1 | 3 | 25.0% | 100.0% |
| İY 1.5 | Meta | 14 | 10 | 4 | 71.4% | 82.4% |
| İY 1.5 | Temel motor | 14 | 10 | 4 | 71.4% | 82.4% |
| İY 1.5 | Nesine | 14 | 10 | 4 | 71.4% | 82.4% |
| İY 1.5 | İlk Motor | 5 | 4 | 1 | 80.0% | 71.4% |
| İY 1.5 | Temel motor (aynı maçlar) | 5 | 3 | 2 | 60.0% | 71.4% |
| İY KG | Meta | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Nesine | 0 | 0 | 0 | — | 0.0% |
| İY KG | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| İY/MS | Meta | 6 | 0 | 6 | 0.0% | 100.0% |
| İY/MS | Temel motor | 6 | 0 | 6 | 0.0% | 100.0% |
| İY/MS | Nesine | 6 | 0 | 6 | 0.0% | 100.0% |
| İY/MS | İlk Motor | 4 | 1 | 3 | 25.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 4 | 0 | 4 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, 1,25+ ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
