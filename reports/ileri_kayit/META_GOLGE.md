# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 932 tekil maç-pazar kaydı · 603 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 18 | meta | 0.8120 | 0.6009 | 0.2438 | — |
| 1.5 | yetersiz_ornek | Hayır | 18 | motor | 0.8120 | 0.6009 | 0.2438 | — |
| 1.5 | yetersiz_ornek | Hayır | 18 | nesine | 0.9615 | 0.6889 | 0.2960 | — |
| 2.5 | deneysel | Hayır | 43 | meta | 0.6571 | 0.4652 | 0.0581 | — |
| 2.5 | deneysel | Hayır | 43 | motor | 0.6571 | 0.4652 | 0.0581 | — |
| 2.5 | deneysel | Hayır | 43 | nesine | 0.6637 | 0.4711 | 0.0585 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 32 | meta | 1.1422 | 0.6365 | 0.0518 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 32 | motor | 1.1422 | 0.6365 | 0.0518 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 32 | nesine | 1.1497 | 0.6428 | 0.1203 | — |
| 2Y | yetersiz_ornek | Hayır | 45 | meta | 1.0218 | 0.6098 | 0.0699 | — |
| 2Y | yetersiz_ornek | Hayır | 45 | motor | 1.0218 | 0.6098 | 0.0699 | — |
| 2Y | yetersiz_ornek | Hayır | 45 | nesine | 1.0232 | 0.6096 | 0.0959 | — |
| 2Y KG | yetersiz_ornek | Hayır | 34 | meta | 0.4711 | 0.2902 | 0.1335 | — |
| 2Y KG | yetersiz_ornek | Hayır | 34 | motor | 0.4711 | 0.2902 | 0.1335 | — |
| 2Y KG | yetersiz_ornek | Hayır | 34 | nesine | 0.4415 | 0.2666 | 0.0971 | — |
| 3.5 | yetersiz_ornek | Hayır | 30 | meta | 0.5452 | 0.3595 | 0.1287 | — |
| 3.5 | yetersiz_ornek | Hayır | 30 | motor | 0.5452 | 0.3595 | 0.1287 | — |
| 3.5 | yetersiz_ornek | Hayır | 30 | nesine | 0.5164 | 0.3392 | 0.1437 | — |
| 4.5 | yetersiz_ornek | Hayır | 10 | meta | 0.8065 | 0.5988 | 0.2363 | — |
| 4.5 | yetersiz_ornek | Hayır | 10 | motor | 0.8065 | 0.5988 | 0.2363 | — |
| 4.5 | yetersiz_ornek | Hayır | 10 | nesine | 0.9897 | 0.7104 | 0.3685 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 23 | meta | 0.6608 | 0.4668 | 0.0864 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 23 | motor | 0.6608 | 0.4668 | 0.0864 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 23 | nesine | 0.6805 | 0.4744 | 0.1508 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 32 | meta | 1.0213 | 0.6138 | 0.0849 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 32 | motor | 1.0213 | 0.6138 | 0.0849 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 32 | nesine | 1.0159 | 0.6106 | 0.0667 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 33 | meta | 0.5842 | 0.3923 | 0.1537 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 33 | motor | 0.5842 | 0.3923 | 0.1537 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 33 | nesine | 0.5746 | 0.3759 | 0.1484 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 32 | meta | 1.2286 | 0.6890 | 0.0992 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 32 | motor | 1.2286 | 0.6890 | 0.0992 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 32 | nesine | 1.2516 | 0.6987 | 0.1501 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 22 | meta | 0.9358 | 0.5506 | 0.1999 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 22 | motor | 0.9358 | 0.5506 | 0.1999 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 22 | nesine | 0.9370 | 0.5490 | 0.1304 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 29 | meta | 0.9950 | 0.6019 | 0.0740 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 29 | motor | 0.9950 | 0.6019 | 0.0740 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 29 | nesine | 1.0418 | 0.6276 | 0.2362 | — |
| KG | yetersiz_ornek | Hayır | 45 | meta | 0.6740 | 0.4808 | 0.1027 | — |
| KG | yetersiz_ornek | Hayır | 45 | motor | 0.6740 | 0.4808 | 0.1027 | — |
| KG | yetersiz_ornek | Hayır | 45 | nesine | 0.6779 | 0.4842 | 0.0527 | — |
| MS | deneysel | Hayır | 34 | meta | 1.0024 | 0.6140 | 0.0969 | — |
| MS | deneysel | Hayır | 34 | motor | 1.0017 | 0.6135 | 0.0968 | — |
| MS | deneysel | Hayır | 34 | nesine | 1.0187 | 0.6296 | 0.1741 | — |
| MS | deneysel | Evet | 7 | meta | 0.9714 | 0.5746 | 0.2926 | — |
| MS | deneysel | Evet | 7 | motor | 0.9673 | 0.5712 | 0.4369 | — |
| MS | deneysel | Evet | 7 | nesine | 0.9418 | 0.5545 | 0.4253 | — |
| MS | deneysel | Evet | 7 | pro | 0.9970 | 0.5981 | 0.2388 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 23 | meta | 1.6041 | 0.7486 | 0.2040 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 23 | motor | 1.6041 | 0.7486 | 0.2040 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 23 | nesine | 1.6204 | 0.7523 | 0.2787 | — |
| MS & KG | yetersiz_ornek | Hayır | 32 | meta | 1.5707 | 0.7617 | 0.1431 | — |
| MS & KG | yetersiz_ornek | Hayır | 32 | motor | 1.5707 | 0.7617 | 0.1431 | — |
| MS & KG | yetersiz_ornek | Hayır | 32 | nesine | 2.0912 | 0.8975 | 0.1290 | — |
| İY | deneysel | Hayır | 11 | meta | 1.0497 | 0.6392 | 0.1552 | — |
| İY | deneysel | Hayır | 11 | motor | 1.0495 | 0.6391 | 0.1553 | — |
| İY | deneysel | Hayır | 11 | nesine | 1.0549 | 0.6467 | 0.1633 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 35 | meta | 0.6304 | 0.4389 | 0.1425 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 35 | motor | 0.6304 | 0.4389 | 0.1425 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 35 | nesine | 0.6374 | 0.4448 | 0.1927 | — |
| İY KG | yetersiz_ornek | Hayır | 22 | meta | 0.5232 | 0.3423 | 0.0137 | — |
| İY KG | yetersiz_ornek | Hayır | 22 | motor | 0.5232 | 0.3423 | 0.0137 | — |
| İY KG | yetersiz_ornek | Hayır | 22 | nesine | 0.5639 | 0.3661 | 0.1103 | — |
| İY/MS | deneysel | Hayır | 11 | meta | 1.9183 | 0.8451 | 0.1052 | — |
| İY/MS | deneysel | Hayır | 11 | motor | 1.9170 | 0.8445 | 0.1031 | — |
| İY/MS | deneysel | Hayır | 11 | nesine | 1.9143 | 0.8535 | 0.1950 | — |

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
| 1.5 | 9/18 | 6/9 | 5/9 | 5/9 | 0.8508 / 0.7356 / 0.8200 | 0.5686 / 0.5317 / 0.5825 |
| 2.5 | 15/43 | 8/15 | 10/15 | 10/15 | 0.7170 / 0.6574 / 0.6489 | 0.5173 / 0.4648 / 0.4571 |
| 2.5 & KG | 14/32 | 6/14 | 8/14 | 7/14 | 1.2417 / 1.1569 / 1.1518 | 0.6643 / 0.6381 / 0.6306 |
| 2Y | 16/45 | 3/16 | 4/16 | 3/16 | 1.2138 / 1.1964 / 1.2261 | 0.7708 / 0.7449 / 0.7636 |
| 2Y KG | 9/34 | 8/9 | 8/9 | 8/9 | 0.4933 / 0.4625 / 0.4142 | 0.2958 / 0.2804 / 0.2432 |
| 3.5 | 11/30 | 9/11 | 9/11 | 9/11 | 0.6186 / 0.5511 / 0.5110 | 0.4029 / 0.3646 / 0.3343 |
| 4.5 | 4/10 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/23 | — | — | — | — | — |
| En Çok Gol Yarı | 0/32 | — | — | — | — | — |
| Ev 1.5 | 0/33 | — | — | — | — | — |
| Gol Aralığı | 0/32 | — | — | — | — | — |
| Hnd(+1) | 0/22 | — | — | — | — | — |
| Hnd(-1) | 0/29 | — | — | — | — | — |
| KG | 16/45 | 10/16 | 12/16 | 12/16 | 0.6351 / 0.6435 / 0.6240 | 0.4446 / 0.4505 / 0.4317 |
| MS | 15/41 | 7/15 | 4/15 | 4/15 | 1.2641 / 1.1835 / 1.2308 | 0.7774 / 0.7443 / 0.7765 |
| MS & 2.5 | 8/23 | 2/8 | 2/8 | 2/8 | 1.6848 / 1.7280 / 1.7222 | 0.8159 / 0.8108 / 0.8088 |
| MS & KG | 0/32 | — | — | — | — | — |
| İY | 5/11 | 1/5 | 2/5 | 1/5 | 1.1465 / 1.1988 / 1.2287 | 0.7241 / 0.7293 / 0.7489 |
| İY 1.5 | 10/35 | 5/10 | 5/10 | 5/10 | 0.7828 / 0.7204 / 0.7650 | 0.5751 / 0.5249 / 0.5623 |
| İY KG | 6/22 | 5/6 | 5/6 | 5/6 | 0.4592 / 0.4459 / 0.4072 | 0.2845 / 0.2735 / 0.2565 |
| İY/MS | 5/11 | 1/5 | 0/5 | 0/5 | 1.8744 / 1.9625 / 1.9268 | 0.8531 / 0.8702 / 0.8699 |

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
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 50.0% | 0.3954 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3481 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 4 | 25.0% | 0.3500 |
| 2.5 | deneysel | Hayır | 1–1.25 | 9 | 77.8% | 0.0698 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 3 | 33.3% | 0.3129 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 22 | 59.1% | 0.0071 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 9 | 77.8% | 0.2553 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 18 | 61.1% | 0.1187 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 9 | 33.3% | 0.0785 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 2 | 50.0% | 0.1207 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 4 | 75.0% | 0.3686 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2801 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 33.3% | 0.1827 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 19 | 42.1% | 0.0423 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 7 | 42.9% | 0.0655 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 32 | 84.4% | 0.1201 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 10 | 80.0% | 0.1360 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3478 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 16 | 75.0% | 0.1644 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5276 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 7 | 42.9% | 0.3227 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3537 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6027 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 4 | 75.0% | 0.0066 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 37.5% | 0.2106 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.0736 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 61.5% | 0.1530 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 19 | 47.4% | 0.0384 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 8 | 75.0% | 0.0865 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 100.0% | 0.3598 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 12 | 91.7% | 0.3148 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 8 | 37.5% | 0.1497 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.0678 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 9 | 33.3% | 0.1007 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 3 | 66.7% | 0.3039 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 5 | 60.0% | 0.3108 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3569 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.2553 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1177 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 33.3% | 0.1902 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 7 | 57.1% | 0.1304 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3668 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 60.0% | 0.0748 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 0.0% | 0.4964 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 6 | 50.0% | 0.1458 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.1432 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 26 | 65.4% | 0.1239 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.0657 |
| MS | deneysel | Hayır | 1–1.25 | 8 | 75.0% | 0.1171 |
| MS | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1466 |
| MS | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6144 |
| MS | deneysel | Hayır | 1.5–1.8 | 6 | 66.7% | 0.1868 |
| MS | deneysel | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0698 |
| MS | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3633 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.4840 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4365 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 2 | 100.0% | 0.5967 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 13 | 23.1% | 0.2214 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 4 | 25.0% | 0.0063 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4436 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 33.3% | 0.2255 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 66.7% | 0.5758 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 10 | 30.0% | 0.0581 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 9 | 22.2% | 0.1597 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 6 | 66.7% | 0.3849 |
| İY | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4666 |
| İY | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.0678 |
| İY | deneysel | Hayır | 2.2–3 | 1 | 100.0% | 0.6308 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 8 | 50.0% | 0.3272 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3418 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.2162 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 25.0% | 0.2789 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 22 | 77.3% | 0.0137 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 2 | 0.0% | 0.3959 |
| İY/MS | deneysel | Hayır | 2.2–3 | 4 | 50.0% | 0.2150 |
| İY/MS | deneysel | Hayır | 3–5 | 5 | 0.0% | 0.2450 |

## Gerçek Nesine oranı ≥ 1.25: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 6 | 3 | 3 | 50.0% | 33.3% |
| 1.5 | Temel motor | 6 | 3 | 3 | 50.0% | 33.3% |
| 1.5 | Nesine | 6 | 3 | 3 | 50.0% | 33.3% |
| 1.5 | İlk Motor | 3 | 2 | 1 | 66.7% | 33.3% |
| 1.5 | Temel motor (aynı maçlar) | 3 | 1 | 2 | 33.3% | 33.3% |
| 2.5 | Meta | 34 | 21 | 13 | 61.8% | 79.1% |
| 2.5 | Temel motor | 34 | 21 | 13 | 61.8% | 79.1% |
| 2.5 | Nesine | 34 | 19 | 15 | 55.9% | 79.1% |
| 2.5 | İlk Motor | 13 | 6 | 7 | 46.2% | 86.7% |
| 2.5 | Temel motor (aynı maçlar) | 13 | 8 | 5 | 61.5% | 86.7% |
| 2.5 & KG | Meta | 32 | 16 | 16 | 50.0% | 100.0% |
| 2.5 & KG | Temel motor | 32 | 16 | 16 | 50.0% | 100.0% |
| 2.5 & KG | Nesine | 32 | 15 | 17 | 46.9% | 100.0% |
| 2.5 & KG | İlk Motor | 14 | 6 | 8 | 42.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 14 | 8 | 6 | 57.1% | 100.0% |
| 2Y | Meta | 41 | 19 | 22 | 46.3% | 91.1% |
| 2Y | Temel motor | 41 | 19 | 22 | 46.3% | 91.1% |
| 2Y | Nesine | 41 | 18 | 23 | 43.9% | 91.1% |
| 2Y | İlk Motor | 15 | 3 | 12 | 20.0% | 93.8% |
| 2Y | Temel motor (aynı maçlar) | 15 | 4 | 11 | 26.7% | 93.8% |
| 2Y KG | Meta | 2 | 2 | 0 | 100.0% | 5.9% |
| 2Y KG | Temel motor | 2 | 2 | 0 | 100.0% | 5.9% |
| 2Y KG | Nesine | 2 | 2 | 0 | 100.0% | 5.9% |
| 2Y KG | İlk Motor | 2 | 2 | 0 | 100.0% | 22.2% |
| 2Y KG | Temel motor (aynı maçlar) | 2 | 2 | 0 | 100.0% | 22.2% |
| 3.5 | Meta | 20 | 15 | 5 | 75.0% | 66.7% |
| 3.5 | Temel motor | 20 | 15 | 5 | 75.0% | 66.7% |
| 3.5 | Nesine | 20 | 15 | 5 | 75.0% | 66.7% |
| 3.5 | İlk Motor | 7 | 7 | 0 | 100.0% | 63.6% |
| 3.5 | Temel motor (aynı maçlar) | 7 | 6 | 1 | 85.7% | 63.6% |
| 4.5 | Meta | 3 | 2 | 1 | 66.7% | 30.0% |
| 4.5 | Temel motor | 3 | 2 | 1 | 66.7% | 30.0% |
| 4.5 | Nesine | 3 | 2 | 1 | 66.7% | 30.0% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 19 | 11 | 8 | 57.9% | 82.6% |
| Dep 1.5 | Temel motor | 19 | 11 | 8 | 57.9% | 82.6% |
| Dep 1.5 | Nesine | 19 | 11 | 8 | 57.9% | 82.6% |
| En Çok Gol Yarı | Meta | 32 | 17 | 15 | 53.1% | 100.0% |
| En Çok Gol Yarı | Temel motor | 32 | 17 | 15 | 53.1% | 100.0% |
| En Çok Gol Yarı | Nesine | 32 | 17 | 15 | 53.1% | 100.0% |
| Ev 1.5 | Meta | 25 | 19 | 6 | 76.0% | 75.8% |
| Ev 1.5 | Temel motor | 25 | 19 | 6 | 76.0% | 75.8% |
| Ev 1.5 | Nesine | 25 | 19 | 6 | 76.0% | 75.8% |
| Gol Aralığı | Meta | 32 | 13 | 19 | 40.6% | 100.0% |
| Gol Aralığı | Temel motor | 32 | 13 | 19 | 40.6% | 100.0% |
| Gol Aralığı | Nesine | 32 | 13 | 19 | 40.6% | 100.0% |
| Hnd(+1) | Meta | 17 | 10 | 7 | 58.8% | 77.3% |
| Hnd(+1) | Temel motor | 17 | 10 | 7 | 58.8% | 77.3% |
| Hnd(+1) | Nesine | 17 | 11 | 6 | 64.7% | 77.3% |
| Hnd(-1) | Meta | 22 | 11 | 11 | 50.0% | 75.9% |
| Hnd(-1) | Temel motor | 22 | 11 | 11 | 50.0% | 75.9% |
| Hnd(-1) | Nesine | 22 | 12 | 10 | 54.5% | 75.9% |
| KG | Meta | 43 | 27 | 16 | 62.8% | 95.6% |
| KG | Temel motor | 43 | 27 | 16 | 62.8% | 95.6% |
| KG | Nesine | 43 | 27 | 16 | 62.8% | 95.6% |
| KG | İlk Motor | 15 | 9 | 6 | 60.0% | 93.8% |
| KG | Temel motor (aynı maçlar) | 15 | 11 | 4 | 73.3% | 93.8% |
| MS | Meta | 33 | 13 | 20 | 39.4% | 80.5% |
| MS | Temel motor | 33 | 13 | 20 | 39.4% | 80.5% |
| MS | Nesine | 33 | 13 | 20 | 39.4% | 80.5% |
| MS | İlk Motor | 13 | 7 | 6 | 53.8% | 86.7% |
| MS | Temel motor (aynı maçlar) | 13 | 4 | 9 | 30.8% | 86.7% |
| MS | Pro | 7 | 4 | 3 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 7 | 3 | 4 | 42.9% | 100.0% |
| MS & 2.5 | Meta | 21 | 8 | 13 | 38.1% | 91.3% |
| MS & 2.5 | Temel motor | 21 | 8 | 13 | 38.1% | 91.3% |
| MS & 2.5 | Nesine | 21 | 8 | 13 | 38.1% | 91.3% |
| MS & 2.5 | İlk Motor | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Meta | 32 | 12 | 20 | 37.5% | 100.0% |
| MS & KG | Temel motor | 32 | 12 | 20 | 37.5% | 100.0% |
| MS & KG | Nesine | 32 | 8 | 24 | 25.0% | 100.0% |
| İY | Meta | 11 | 5 | 6 | 45.5% | 100.0% |
| İY | Temel motor | 11 | 5 | 6 | 45.5% | 100.0% |
| İY | Nesine | 11 | 4 | 7 | 36.4% | 100.0% |
| İY | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| İY 1.5 | Meta | 27 | 18 | 9 | 66.7% | 77.1% |
| İY 1.5 | Temel motor | 27 | 18 | 9 | 66.7% | 77.1% |
| İY 1.5 | Nesine | 27 | 18 | 9 | 66.7% | 77.1% |
| İY 1.5 | İlk Motor | 7 | 5 | 2 | 71.4% | 70.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 7 | 4 | 3 | 57.1% | 70.0% |
| İY KG | Meta | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Nesine | 0 | 0 | 0 | — | 0.0% |
| İY KG | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| İY/MS | Meta | 11 | 2 | 9 | 18.2% | 100.0% |
| İY/MS | Temel motor | 11 | 2 | 9 | 18.2% | 100.0% |
| İY/MS | Nesine | 11 | 2 | 9 | 18.2% | 100.0% |
| İY/MS | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 5 | 0 | 5 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, 1,25+ ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
