# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 1007 tekil maç-pazar kaydı · 763 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 22 | meta | 0.7570 | 0.5514 | 0.2491 | — |
| 1.5 | yetersiz_ornek | Hayır | 22 | motor | 0.7570 | 0.5514 | 0.2491 | — |
| 1.5 | yetersiz_ornek | Hayır | 22 | nesine | 0.8728 | 0.6193 | 0.2326 | — |
| 2.5 | deneysel | Hayır | 53 | meta | 0.6535 | 0.4622 | 0.0604 | — |
| 2.5 | deneysel | Hayır | 53 | motor | 0.6535 | 0.4622 | 0.0604 | — |
| 2.5 | deneysel | Hayır | 53 | nesine | 0.6554 | 0.4649 | 0.0599 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 35 | meta | 1.1815 | 0.6540 | 0.0891 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 35 | motor | 1.1815 | 0.6540 | 0.0891 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 35 | nesine | 1.1990 | 0.6632 | 0.0916 | — |
| 2Y | deneysel | Hayır | 1 | meta | 0.9294 | 0.5520 | 0.6052 | — |
| 2Y | deneysel | Hayır | 1 | motor | 0.9289 | 0.5516 | 0.6050 | — |
| 2Y | deneysel | Hayır | 1 | nesine | 0.9483 | 0.5671 | 0.6126 | — |
| 2Y | yetersiz_ornek | Hayır | 56 | meta | 1.0108 | 0.6041 | 0.0769 | — |
| 2Y | yetersiz_ornek | Hayır | 56 | motor | 1.0108 | 0.6041 | 0.0769 | — |
| 2Y | yetersiz_ornek | Hayır | 56 | nesine | 1.0097 | 0.6033 | 0.0670 | — |
| 2Y KG | deneysel | Hayır | 1 | meta | 1.4452 | 1.1683 | 0.7643 | — |
| 2Y KG | deneysel | Hayır | 1 | motor | 1.4439 | 1.1674 | 0.7640 | — |
| 2Y KG | deneysel | Hayır | 1 | nesine | 2.2577 | 1.6035 | 0.8954 | — |
| 2Y KG | yetersiz_ornek | Hayır | 44 | meta | 0.5200 | 0.3366 | 0.0859 | — |
| 2Y KG | yetersiz_ornek | Hayır | 44 | motor | 0.5200 | 0.3366 | 0.0859 | — |
| 2Y KG | yetersiz_ornek | Hayır | 44 | nesine | 0.5046 | 0.3251 | 0.0675 | — |
| 3.5 | yetersiz_ornek | Hayır | 37 | meta | 0.5733 | 0.3860 | 0.1025 | — |
| 3.5 | yetersiz_ornek | Hayır | 37 | motor | 0.5733 | 0.3860 | 0.1025 | — |
| 3.5 | yetersiz_ornek | Hayır | 37 | nesine | 0.5474 | 0.3671 | 0.0942 | — |
| 4.5 | yetersiz_ornek | Hayır | 16 | meta | 0.7616 | 0.5551 | 0.2229 | — |
| 4.5 | yetersiz_ornek | Hayır | 16 | motor | 0.7616 | 0.5551 | 0.2229 | — |
| 4.5 | yetersiz_ornek | Hayır | 16 | nesine | 0.8999 | 0.6365 | 0.3417 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 33 | meta | 0.6396 | 0.4474 | 0.1077 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 33 | motor | 0.6396 | 0.4474 | 0.1077 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 33 | nesine | 0.6470 | 0.4483 | 0.1050 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 35 | meta | 1.0178 | 0.6107 | 0.0950 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 35 | motor | 1.0178 | 0.6107 | 0.0950 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 35 | nesine | 1.0124 | 0.6072 | 0.0765 | — |
| Ev 1.5 | deneysel | Hayır | 1 | meta | 0.4527 | 0.2652 | 0.3641 | — |
| Ev 1.5 | deneysel | Hayır | 1 | motor | 0.4533 | 0.2657 | 0.3645 | — |
| Ev 1.5 | deneysel | Hayır | 1 | nesine | 0.3544 | 0.1781 | 0.2984 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 43 | meta | 0.5954 | 0.4037 | 0.1178 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 43 | motor | 0.5954 | 0.4037 | 0.1178 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 43 | nesine | 0.5884 | 0.3920 | 0.1042 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 36 | meta | 1.2319 | 0.6853 | 0.0607 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 36 | motor | 1.2319 | 0.6853 | 0.0607 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 36 | nesine | 1.2510 | 0.6934 | 0.1069 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 32 | meta | 0.9101 | 0.5345 | 0.1310 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 32 | motor | 0.9101 | 0.5345 | 0.1310 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 32 | nesine | 0.9059 | 0.5317 | 0.1222 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 38 | meta | 0.9761 | 0.5866 | 0.1119 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 38 | motor | 0.9761 | 0.5866 | 0.1119 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 38 | nesine | 0.9995 | 0.6004 | 0.2649 | — |
| KG | deneysel | Hayır | 1 | meta | 0.6678 | 0.4746 | 0.4871 | — |
| KG | deneysel | Hayır | 1 | motor | 0.6677 | 0.4746 | 0.4871 | — |
| KG | deneysel | Hayır | 1 | nesine | 0.7162 | 0.5231 | 0.5114 | — |
| KG | yetersiz_ornek | Hayır | 61 | meta | 0.6595 | 0.4669 | 0.0958 | — |
| KG | yetersiz_ornek | Hayır | 61 | motor | 0.6595 | 0.4669 | 0.0958 | — |
| KG | yetersiz_ornek | Hayır | 61 | nesine | 0.6680 | 0.4721 | 0.0876 | — |
| MS | deneysel | Hayır | 51 | meta | 1.0197 | 0.6240 | 0.1169 | — |
| MS | deneysel | Hayır | 51 | motor | 1.0193 | 0.6237 | 0.1169 | — |
| MS | deneysel | Hayır | 51 | nesine | 1.0387 | 0.6389 | 0.1502 | — |
| MS | deneysel | Evet | 7 | meta | 0.9714 | 0.5746 | 0.2926 | — |
| MS | deneysel | Evet | 7 | motor | 0.9673 | 0.5712 | 0.4369 | — |
| MS | deneysel | Evet | 7 | nesine | 0.9418 | 0.5545 | 0.4253 | — |
| MS | deneysel | Evet | 7 | pro | 0.9970 | 0.5981 | 0.2388 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 26 | meta | 1.5813 | 0.7427 | 0.1675 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 26 | motor | 1.5813 | 0.7427 | 0.1675 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 26 | nesine | 1.5946 | 0.7458 | 0.2331 | — |
| MS & KG | yetersiz_ornek | Hayır | 35 | meta | 1.5674 | 0.7617 | 0.1369 | — |
| MS & KG | yetersiz_ornek | Hayır | 35 | motor | 1.5674 | 0.7617 | 0.1369 | — |
| MS & KG | yetersiz_ornek | Hayır | 35 | nesine | 2.0244 | 0.8775 | 0.0670 | — |
| İY | deneysel | Hayır | 13 | meta | 1.0847 | 0.6588 | 0.2119 | — |
| İY | deneysel | Hayır | 13 | motor | 1.0847 | 0.6588 | 0.2120 | — |
| İY | deneysel | Hayır | 13 | nesine | 1.0998 | 0.6703 | 0.0566 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 45 | meta | 0.6202 | 0.4289 | 0.1293 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 45 | motor | 0.6202 | 0.4289 | 0.1293 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 45 | nesine | 0.6200 | 0.4284 | 0.1622 | — |
| İY KG | yetersiz_ornek | Hayır | 28 | meta | 0.5320 | 0.3515 | 0.0615 | — |
| İY KG | yetersiz_ornek | Hayır | 28 | motor | 0.5320 | 0.3515 | 0.0615 | — |
| İY KG | yetersiz_ornek | Hayır | 28 | nesine | 0.5614 | 0.3717 | 0.1351 | — |
| İY/MS | deneysel | Hayır | 13 | meta | 1.9434 | 0.8426 | 0.0639 | — |
| İY/MS | deneysel | Hayır | 13 | motor | 1.9425 | 0.8422 | 0.0618 | — |
| İY/MS | deneysel | Hayır | 13 | nesine | 1.9525 | 0.8513 | 0.2478 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 9 | 0.8508 | 0.7356 | 0.5686 | 0.5317 |
| 2.5 | 15 | 0.7170 | 0.6574 | 0.5173 | 0.4648 |
| 2.5 & KG | 14 | 1.2417 | 1.1569 | 0.6643 | 0.6381 |
| 2Y | 16 | 1.2138 | 1.1964 | 0.7708 | 0.7449 |
| 2Y KG | 9 | 0.4933 | 0.4625 | 0.2958 | 0.2804 |
| 3.5 | 11 | 0.6186 | 0.5511 | 0.4029 | 0.3646 |
| 4.5 | 4 | 0.4360 | 0.5751 | 0.2825 | 0.3842 |
| KG | 16 | 0.6351 | 0.6435 | 0.4446 | 0.4505 |
| MS | 15 | 1.2641 | 1.1835 | 0.7774 | 0.7443 |
| MS & 2.5 | 8 | 1.6848 | 1.7280 | 0.8159 | 0.8108 |
| İY | 5 | 1.1465 | 1.1988 | 0.7241 | 0.7293 |
| İY 1.5 | 10 | 0.7828 | 0.7204 | 0.5751 | 0.5249 |
| İY KG | 6 | 0.4592 | 0.4459 | 0.2845 | 0.2735 |
| İY/MS | 5 | 1.8744 | 1.9625 | 0.8531 | 0.8702 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 9/22 | 6/9 | 5/9 | 5/9 | 0.8508 / 0.7356 / 0.8200 | 0.5686 / 0.5317 / 0.5825 |
| 2.5 | 15/53 | 8/15 | 10/15 | 10/15 | 0.7170 / 0.6574 / 0.6489 | 0.5173 / 0.4648 / 0.4571 |
| 2.5 & KG | 14/35 | 6/14 | 8/14 | 7/14 | 1.2417 / 1.1569 / 1.1518 | 0.6643 / 0.6381 / 0.6306 |
| 2Y | 16/57 | 3/16 | 4/16 | 3/16 | 1.2138 / 1.1964 / 1.2261 | 0.7708 / 0.7449 / 0.7636 |
| 2Y KG | 9/45 | 8/9 | 8/9 | 8/9 | 0.4933 / 0.4625 / 0.4142 | 0.2958 / 0.2804 / 0.2432 |
| 3.5 | 11/37 | 9/11 | 9/11 | 9/11 | 0.6186 / 0.5511 / 0.5110 | 0.4029 / 0.3646 / 0.3343 |
| 4.5 | 4/16 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/33 | — | — | — | — | — |
| En Çok Gol Yarı | 0/35 | — | — | — | — | — |
| Ev 1.5 | 0/44 | — | — | — | — | — |
| Gol Aralığı | 0/36 | — | — | — | — | — |
| Hnd(+1) | 0/32 | — | — | — | — | — |
| Hnd(-1) | 0/38 | — | — | — | — | — |
| KG | 16/62 | 10/16 | 12/16 | 12/16 | 0.6351 / 0.6435 / 0.6240 | 0.4446 / 0.4505 / 0.4317 |
| MS | 15/58 | 7/15 | 4/15 | 4/15 | 1.2641 / 1.1835 / 1.2308 | 0.7774 / 0.7443 / 0.7765 |
| MS & 2.5 | 8/26 | 2/8 | 2/8 | 2/8 | 1.6848 / 1.7280 / 1.7222 | 0.8159 / 0.8108 / 0.8088 |
| MS & KG | 0/35 | — | — | — | — | — |
| İY | 5/13 | 1/5 | 2/5 | 1/5 | 1.1465 / 1.1988 / 1.2287 | 0.7241 / 0.7293 / 0.7489 |
| İY 1.5 | 10/45 | 5/10 | 5/10 | 5/10 | 0.7828 / 0.7204 / 0.7650 | 0.5751 / 0.5249 / 0.5623 |
| İY KG | 6/28 | 5/6 | 5/6 | 5/6 | 0.4592 / 0.4459 / 0.4072 | 0.2845 / 0.2735 / 0.2565 |
| İY/MS | 5/13 | 1/5 | 0/5 | 0/5 | 1.8744 / 1.9625 / 1.9268 | 0.8531 / 0.8702 / 0.8699 |

### Üçünün de en olası seçimi ≥ 1.25 olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 3 | 2/3 | 1/3 | 1/3 |
| 2.5 | 13 | 6/13 | 8/13 | 8/13 |
| 2.5 & KG | 14 | 6/14 | 8/14 | 7/14 |
| 2Y | 15 | 3/15 | 4/15 | 3/15 |
| 2Y KG | 2 | 2/2 | 2/2 | 2/2 |
| 3.5 | 7 | 7/7 | 6/7 | 6/7 |
| 4.5 | 0 | — | — | — |
| KG | 15 | 9/15 | 11/15 | 11/15 |
| MS | 13 | 7/13 | 4/13 | 4/13 |
| MS & 2.5 | 8 | 2/8 | 2/8 | 2/8 |
| İY | 5 | 1/5 | 2/5 | 1/5 |
| İY 1.5 | 7 | 5/7 | 4/7 | 4/7 |
| İY KG | 0 | — | — | — |
| İY/MS | 5 | 1/5 | 0/5 | 0/5 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 13 | 53.8% | 0.3477 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3490 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 33.3% | 0.2630 |
| 2.5 | deneysel | Hayır | 1–1.25 | 10 | 80.0% | 0.0840 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1422 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 29 | 58.6% | 0.0074 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 10 | 80.0% | 0.2787 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 21 | 57.1% | 0.1492 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 9 | 33.3% | 0.0785 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 2 | 50.0% | 0.1207 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 1 | 100.0% | 0.6052 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 71.4% | 0.3230 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 26 | 42.3% | 0.0604 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 8 | 37.5% | 0.0112 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.7643 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 38 | 81.6% | 0.0904 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 10 | 80.0% | 0.1360 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3478 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 22 | 72.7% | 0.1411 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.5358 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 9 | 44.4% | 0.3152 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3537 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 7 | 85.7% | 0.1323 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 12 | 41.7% | 0.1917 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 8 | 62.5% | 0.1007 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 14 | 64.3% | 0.1791 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 21 | 47.6% | 0.0390 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3641 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 10 | 80.0% | 0.1327 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3606 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 17 | 76.5% | 0.1662 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1251 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 21 | 42.9% | 0.0393 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 11 | 36.4% | 0.0726 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 4 | 50.0% | 0.1402 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 7 | 71.4% | 0.2946 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3569 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 60.0% | 0.1091 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 50.0% | 0.0692 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.2908 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.1499 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3705 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 12 | 58.3% | 0.0519 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 7 | 0.0% | 0.4910 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 57.1% | 0.2069 |
| KG | deneysel | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4871 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3937 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 65.6% | 0.0943 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 65.0% | 0.1280 |
| MS | deneysel | Hayır | 1–1.25 | 9 | 66.7% | 0.0565 |
| MS | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1466 |
| MS | deneysel | Hayır | 1.3–1.5 | 7 | 14.3% | 0.4560 |
| MS | deneysel | Hayır | 1.5–1.8 | 13 | 69.2% | 0.2022 |
| MS | deneysel | Hayır | 1.8–2.2 | 18 | 33.3% | 0.0730 |
| MS | deneysel | Hayır | 2.2–3 | 2 | 0.0% | 0.3585 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.4840 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4365 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 66.7% | 0.2623 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 15 | 33.3% | 0.1964 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 4 | 25.0% | 0.0063 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4436 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 33.3% | 0.2255 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 4 | 50.0% | 0.3575 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 11 | 36.4% | 0.1194 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 10 | 20.0% | 0.1660 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 6 | 66.7% | 0.3849 |
| İY | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4666 |
| İY | deneysel | Hayır | 1.8–2.2 | 10 | 40.0% | 0.1045 |
| İY | deneysel | Hayır | 2.2–3 | 2 | 100.0% | 0.6214 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 9 | 55.6% | 0.2536 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3444 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 26 | 69.2% | 0.2077 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 26 | 76.9% | 0.0551 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 3 | 0.0% | 0.3860 |
| İY/MS | deneysel | Hayır | 2.2–3 | 5 | 60.0% | 0.3105 |
| İY/MS | deneysel | Hayır | 3–5 | 5 | 0.0% | 0.2450 |

## Gerçek Nesine oranı ≥ 1.25: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 9 | 5 | 4 | 55.6% | 40.9% |
| 1.5 | Temel motor | 9 | 5 | 4 | 55.6% | 40.9% |
| 1.5 | Nesine | 9 | 5 | 4 | 55.6% | 40.9% |
| 1.5 | İlk Motor | 3 | 2 | 1 | 66.7% | 33.3% |
| 1.5 | Temel motor (aynı maçlar) | 3 | 1 | 2 | 33.3% | 33.3% |
| 2.5 | Meta | 43 | 27 | 16 | 62.8% | 81.1% |
| 2.5 | Temel motor | 43 | 27 | 16 | 62.8% | 81.1% |
| 2.5 | Nesine | 43 | 25 | 18 | 58.1% | 81.1% |
| 2.5 | İlk Motor | 13 | 6 | 7 | 46.2% | 86.7% |
| 2.5 | Temel motor (aynı maçlar) | 13 | 8 | 5 | 61.5% | 86.7% |
| 2.5 & KG | Meta | 35 | 17 | 18 | 48.6% | 100.0% |
| 2.5 & KG | Temel motor | 35 | 17 | 18 | 48.6% | 100.0% |
| 2.5 & KG | Nesine | 35 | 16 | 19 | 45.7% | 100.0% |
| 2.5 & KG | İlk Motor | 14 | 6 | 8 | 42.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 14 | 8 | 6 | 57.1% | 100.0% |
| 2Y | Meta | 52 | 24 | 28 | 46.2% | 91.2% |
| 2Y | Temel motor | 52 | 24 | 28 | 46.2% | 91.2% |
| 2Y | Nesine | 52 | 23 | 29 | 44.2% | 91.2% |
| 2Y | İlk Motor | 15 | 3 | 12 | 20.0% | 93.8% |
| 2Y | Temel motor (aynı maçlar) | 15 | 4 | 11 | 26.7% | 93.8% |
| 2Y KG | Meta | 6 | 4 | 2 | 66.7% | 13.3% |
| 2Y KG | Temel motor | 6 | 4 | 2 | 66.7% | 13.3% |
| 2Y KG | Nesine | 6 | 4 | 2 | 66.7% | 13.3% |
| 2Y KG | İlk Motor | 2 | 2 | 0 | 100.0% | 22.2% |
| 2Y KG | Temel motor (aynı maçlar) | 2 | 2 | 0 | 100.0% | 22.2% |
| 3.5 | Meta | 27 | 19 | 8 | 70.4% | 73.0% |
| 3.5 | Temel motor | 27 | 19 | 8 | 70.4% | 73.0% |
| 3.5 | Nesine | 27 | 19 | 8 | 70.4% | 73.0% |
| 3.5 | İlk Motor | 7 | 7 | 0 | 100.0% | 63.6% |
| 3.5 | Temel motor (aynı maçlar) | 7 | 6 | 1 | 85.7% | 63.6% |
| 4.5 | Meta | 7 | 5 | 2 | 71.4% | 43.8% |
| 4.5 | Temel motor | 7 | 5 | 2 | 71.4% | 43.8% |
| 4.5 | Nesine | 7 | 5 | 2 | 71.4% | 43.8% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 26 | 15 | 11 | 57.7% | 78.8% |
| Dep 1.5 | Temel motor | 26 | 15 | 11 | 57.7% | 78.8% |
| Dep 1.5 | Nesine | 26 | 15 | 11 | 57.7% | 78.8% |
| En Çok Gol Yarı | Meta | 35 | 19 | 16 | 54.3% | 100.0% |
| En Çok Gol Yarı | Temel motor | 35 | 19 | 16 | 54.3% | 100.0% |
| En Çok Gol Yarı | Nesine | 35 | 19 | 16 | 54.3% | 100.0% |
| Ev 1.5 | Meta | 34 | 24 | 10 | 70.6% | 77.3% |
| Ev 1.5 | Temel motor | 34 | 24 | 10 | 70.6% | 77.3% |
| Ev 1.5 | Nesine | 34 | 24 | 10 | 70.6% | 77.3% |
| Gol Aralığı | Meta | 36 | 15 | 21 | 41.7% | 100.0% |
| Gol Aralığı | Temel motor | 36 | 15 | 21 | 41.7% | 100.0% |
| Gol Aralığı | Nesine | 36 | 15 | 21 | 41.7% | 100.0% |
| Hnd(+1) | Meta | 25 | 14 | 11 | 56.0% | 78.1% |
| Hnd(+1) | Temel motor | 25 | 14 | 11 | 56.0% | 78.1% |
| Hnd(+1) | Nesine | 25 | 15 | 10 | 60.0% | 78.1% |
| Hnd(-1) | Meta | 30 | 15 | 15 | 50.0% | 78.9% |
| Hnd(-1) | Temel motor | 30 | 15 | 15 | 50.0% | 78.9% |
| Hnd(-1) | Nesine | 30 | 16 | 14 | 53.3% | 78.9% |
| KG | Meta | 54 | 36 | 18 | 66.7% | 87.1% |
| KG | Temel motor | 54 | 36 | 18 | 66.7% | 87.1% |
| KG | Nesine | 54 | 35 | 19 | 64.8% | 87.1% |
| KG | İlk Motor | 15 | 9 | 6 | 60.0% | 93.8% |
| KG | Temel motor (aynı maçlar) | 15 | 11 | 4 | 73.3% | 93.8% |
| MS | Meta | 49 | 20 | 29 | 40.8% | 84.5% |
| MS | Temel motor | 49 | 20 | 29 | 40.8% | 84.5% |
| MS | Nesine | 49 | 20 | 29 | 40.8% | 84.5% |
| MS | İlk Motor | 13 | 7 | 6 | 53.8% | 86.7% |
| MS | Temel motor (aynı maçlar) | 13 | 4 | 9 | 30.8% | 86.7% |
| MS | Pro | 7 | 4 | 3 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 7 | 3 | 4 | 42.9% | 100.0% |
| MS & 2.5 | Meta | 24 | 10 | 14 | 41.7% | 92.3% |
| MS & 2.5 | Temel motor | 24 | 10 | 14 | 41.7% | 92.3% |
| MS & 2.5 | Nesine | 24 | 10 | 14 | 41.7% | 92.3% |
| MS & 2.5 | İlk Motor | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Meta | 35 | 13 | 22 | 37.1% | 100.0% |
| MS & KG | Temel motor | 35 | 13 | 22 | 37.1% | 100.0% |
| MS & KG | Nesine | 35 | 10 | 25 | 28.6% | 100.0% |
| İY | Meta | 13 | 6 | 7 | 46.2% | 100.0% |
| İY | Temel motor | 13 | 6 | 7 | 46.2% | 100.0% |
| İY | Nesine | 13 | 5 | 8 | 38.5% | 100.0% |
| İY | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| İY 1.5 | Meta | 36 | 25 | 11 | 69.4% | 80.0% |
| İY 1.5 | Temel motor | 36 | 25 | 11 | 69.4% | 80.0% |
| İY 1.5 | Nesine | 36 | 25 | 11 | 69.4% | 80.0% |
| İY 1.5 | İlk Motor | 7 | 5 | 2 | 71.4% | 70.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 7 | 4 | 3 | 57.1% | 70.0% |
| İY KG | Meta | 2 | 1 | 1 | 50.0% | 7.1% |
| İY KG | Temel motor | 2 | 1 | 1 | 50.0% | 7.1% |
| İY KG | Nesine | 2 | 1 | 1 | 50.0% | 7.1% |
| İY KG | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| İY/MS | Meta | 13 | 3 | 10 | 23.1% | 100.0% |
| İY/MS | Temel motor | 13 | 3 | 10 | 23.1% | 100.0% |
| İY/MS | Nesine | 13 | 3 | 10 | 23.1% | 100.0% |
| İY/MS | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 5 | 0 | 5 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, 1,25+ ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
