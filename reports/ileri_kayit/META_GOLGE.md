# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 930 tekil maç-pazar kaydı · 552 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 16 | meta | 0.7378 | 0.5339 | 0.1800 | — |
| 1.5 | yetersiz_ornek | Hayır | 16 | motor | 0.7378 | 0.5339 | 0.1800 | — |
| 1.5 | yetersiz_ornek | Hayır | 16 | nesine | 0.8235 | 0.5852 | 0.2241 | — |
| 2.5 | deneysel | Hayır | 40 | meta | 0.6628 | 0.4702 | 0.0697 | — |
| 2.5 | deneysel | Hayır | 40 | motor | 0.6628 | 0.4702 | 0.0697 | — |
| 2.5 | deneysel | Hayır | 40 | nesine | 0.6690 | 0.4745 | 0.0528 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 29 | meta | 1.1628 | 0.6452 | 0.0750 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 29 | motor | 1.1628 | 0.6452 | 0.0750 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 29 | nesine | 1.1704 | 0.6491 | 0.1183 | — |
| 2Y | yetersiz_ornek | Hayır | 42 | meta | 1.0379 | 0.6205 | 0.0868 | — |
| 2Y | yetersiz_ornek | Hayır | 42 | motor | 1.0379 | 0.6205 | 0.0868 | — |
| 2Y | yetersiz_ornek | Hayır | 42 | nesine | 1.0407 | 0.6207 | 0.0885 | — |
| 2Y KG | yetersiz_ornek | Hayır | 31 | meta | 0.4558 | 0.2758 | 0.1521 | — |
| 2Y KG | yetersiz_ornek | Hayır | 31 | motor | 0.4558 | 0.2758 | 0.1521 | — |
| 2Y KG | yetersiz_ornek | Hayır | 31 | nesine | 0.4145 | 0.2437 | 0.0788 | — |
| 3.5 | yetersiz_ornek | Hayır | 27 | meta | 0.5584 | 0.3720 | 0.1049 | — |
| 3.5 | yetersiz_ornek | Hayır | 27 | motor | 0.5584 | 0.3720 | 0.1049 | — |
| 3.5 | yetersiz_ornek | Hayır | 27 | nesine | 0.5303 | 0.3527 | 0.1725 | — |
| 4.5 | yetersiz_ornek | Hayır | 9 | meta | 0.8442 | 0.6343 | 0.2808 | — |
| 4.5 | yetersiz_ornek | Hayır | 9 | motor | 0.8442 | 0.6343 | 0.2808 | — |
| 4.5 | yetersiz_ornek | Hayır | 9 | nesine | 1.0591 | 0.7686 | 0.4434 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 22 | meta | 0.6756 | 0.4807 | 0.1009 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 22 | motor | 0.6756 | 0.4807 | 0.1009 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 22 | nesine | 0.6979 | 0.4900 | 0.1460 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 29 | meta | 1.0205 | 0.6128 | 0.1059 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 29 | motor | 1.0205 | 0.6128 | 0.1059 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 29 | nesine | 1.0108 | 0.6060 | 0.0887 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 31 | meta | 0.5801 | 0.3882 | 0.1661 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 31 | motor | 0.5801 | 0.3882 | 0.1661 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 31 | nesine | 0.5688 | 0.3697 | 0.1598 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 29 | meta | 1.2202 | 0.6805 | 0.0894 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 29 | motor | 1.2202 | 0.6805 | 0.0894 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 29 | nesine | 1.2376 | 0.6867 | 0.1442 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 20 | meta | 0.9989 | 0.5951 | 0.1937 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 20 | motor | 0.9989 | 0.5951 | 0.1937 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 20 | nesine | 1.0143 | 0.6004 | 0.1283 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 27 | meta | 0.9627 | 0.5789 | 0.1179 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 27 | motor | 0.9627 | 0.5789 | 0.1179 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 27 | nesine | 0.9959 | 0.5961 | 0.2099 | — |
| KG | yetersiz_ornek | Hayır | 42 | meta | 0.6676 | 0.4744 | 0.1253 | — |
| KG | yetersiz_ornek | Hayır | 42 | motor | 0.6676 | 0.4744 | 0.1253 | — |
| KG | yetersiz_ornek | Hayır | 42 | nesine | 0.6660 | 0.4725 | 0.0733 | — |
| MS | deneysel | Hayır | 32 | meta | 1.0182 | 0.6262 | 0.1334 | — |
| MS | deneysel | Hayır | 32 | motor | 1.0173 | 0.6257 | 0.1329 | — |
| MS | deneysel | Hayır | 32 | nesine | 1.0380 | 0.6448 | 0.1532 | — |
| MS | deneysel | Evet | 7 | meta | 0.9714 | 0.5746 | 0.2926 | — |
| MS | deneysel | Evet | 7 | motor | 0.9673 | 0.5712 | 0.4369 | — |
| MS | deneysel | Evet | 7 | nesine | 0.9418 | 0.5545 | 0.4253 | — |
| MS | deneysel | Evet | 7 | pro | 0.9970 | 0.5981 | 0.2388 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 21 | meta | 1.5912 | 0.7393 | 0.2210 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 21 | motor | 1.5912 | 0.7393 | 0.2210 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 21 | nesine | 1.6017 | 0.7402 | 0.3034 | — |
| MS & KG | yetersiz_ornek | Hayır | 29 | meta | 1.6055 | 0.7732 | 0.1256 | — |
| MS & KG | yetersiz_ornek | Hayır | 29 | motor | 1.6055 | 0.7732 | 0.1256 | — |
| MS & KG | yetersiz_ornek | Hayır | 29 | nesine | 2.0063 | 0.8704 | 0.1225 | — |
| İY | deneysel | Hayır | 9 | meta | 1.0584 | 0.6429 | 0.1846 | — |
| İY | deneysel | Hayır | 9 | motor | 1.0583 | 0.6429 | 0.1847 | — |
| İY | deneysel | Hayır | 9 | nesine | 1.0637 | 0.6500 | 0.2935 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 32 | meta | 0.6392 | 0.4472 | 0.1175 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 32 | motor | 0.6392 | 0.4472 | 0.1175 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 32 | nesine | 0.6486 | 0.4552 | 0.1919 | — |
| İY KG | yetersiz_ornek | Hayır | 19 | meta | 0.5662 | 0.3806 | 0.0313 | — |
| İY KG | yetersiz_ornek | Hayır | 19 | motor | 0.5662 | 0.3806 | 0.0313 | — |
| İY KG | yetersiz_ornek | Hayır | 19 | nesine | 0.6345 | 0.4199 | 0.1451 | — |
| İY/MS | deneysel | Hayır | 9 | meta | 2.0675 | 0.9012 | 0.2869 | — |
| İY/MS | deneysel | Hayır | 9 | motor | 2.0645 | 0.8998 | 0.2848 | — |
| İY/MS | deneysel | Hayır | 9 | nesine | 2.0756 | 0.9168 | 0.3133 | — |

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
| 1.5 | 9/16 | 6/9 | 5/9 | 5/9 | 0.8508 / 0.7356 / 0.8200 | 0.5686 / 0.5317 / 0.5825 |
| 2.5 | 15/40 | 8/15 | 10/15 | 10/15 | 0.7170 / 0.6574 / 0.6489 | 0.5173 / 0.4648 / 0.4571 |
| 2.5 & KG | 14/29 | 6/14 | 8/14 | 7/14 | 1.2417 / 1.1569 / 1.1518 | 0.6643 / 0.6381 / 0.6306 |
| 2Y | 16/42 | 3/16 | 4/16 | 3/16 | 1.2138 / 1.1964 / 1.2261 | 0.7708 / 0.7449 / 0.7636 |
| 2Y KG | 9/31 | 8/9 | 8/9 | 8/9 | 0.4933 / 0.4625 / 0.4142 | 0.2958 / 0.2804 / 0.2432 |
| 3.5 | 11/27 | 9/11 | 9/11 | 9/11 | 0.6186 / 0.5511 / 0.5110 | 0.4029 / 0.3646 / 0.3343 |
| 4.5 | 4/9 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/22 | — | — | — | — | — |
| En Çok Gol Yarı | 0/29 | — | — | — | — | — |
| Ev 1.5 | 0/31 | — | — | — | — | — |
| Gol Aralığı | 0/29 | — | — | — | — | — |
| Hnd(+1) | 0/20 | — | — | — | — | — |
| Hnd(-1) | 0/27 | — | — | — | — | — |
| KG | 16/42 | 10/16 | 12/16 | 12/16 | 0.6351 / 0.6435 / 0.6240 | 0.4446 / 0.4505 / 0.4317 |
| MS | 15/39 | 7/15 | 4/15 | 4/15 | 1.2641 / 1.1835 / 1.2308 | 0.7774 / 0.7443 / 0.7765 |
| MS & 2.5 | 8/21 | 2/8 | 2/8 | 2/8 | 1.6848 / 1.7280 / 1.7222 | 0.8159 / 0.8108 / 0.8088 |
| MS & KG | 0/29 | — | — | — | — | — |
| İY | 5/9 | 1/5 | 2/5 | 1/5 | 1.1465 / 1.1988 / 1.2287 | 0.7241 / 0.7293 / 0.7489 |
| İY 1.5 | 10/32 | 5/10 | 5/10 | 5/10 | 0.7828 / 0.7204 / 0.7650 | 0.5751 / 0.5249 / 0.5623 |
| İY KG | 6/19 | 5/6 | 5/6 | 5/6 | 0.4592 / 0.4459 / 0.4072 | 0.2845 / 0.2735 / 0.2565 |
| İY/MS | 5/9 | 1/5 | 0/5 | 0/5 | 1.8744 / 1.9625 / 1.9268 | 0.8531 / 0.8702 / 0.8699 |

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
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 10 | 60.0% | 0.3238 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3481 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 4 | 25.0% | 0.3500 |
| 2.5 | deneysel | Hayır | 1–1.25 | 8 | 75.0% | 0.1025 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 3 | 33.3% | 0.3129 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 21 | 61.9% | 0.0272 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 8 | 75.0% | 0.2287 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 16 | 62.5% | 0.1303 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 9 | 33.3% | 0.0785 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 1 | 0.0% | 0.3617 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 3 | 66.7% | 0.3986 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2801 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 33.3% | 0.1827 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 17 | 47.1% | 0.0561 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 7 | 42.9% | 0.0655 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 29 | 86.2% | 0.1385 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 9 | 77.8% | 0.1231 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 15 | 73.3% | 0.1465 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5276 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 7 | 42.9% | 0.3227 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3341 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6027 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 3 | 66.7% | 0.0859 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 37.5% | 0.2106 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.0736 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 11 | 63.6% | 0.1735 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 18 | 50.0% | 0.0645 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 8 | 75.0% | 0.0865 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 100.0% | 0.3598 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 12 | 91.7% | 0.3148 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 33.3% | 0.1864 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 18 | 44.4% | 0.0232 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 9 | 33.3% | 0.1007 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 2 | 100.0% | 0.6348 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 3 | 33.3% | 0.3430 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3569 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.2553 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1177 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 33.3% | 0.1902 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 7 | 57.1% | 0.1304 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3668 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.1409 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 3 | 0.0% | 0.4832 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 6 | 50.0% | 0.1458 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.1432 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 25 | 68.0% | 0.1525 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 60.0% | 0.0774 |
| MS | deneysel | Hayır | 1–1.25 | 8 | 75.0% | 0.1171 |
| MS | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1466 |
| MS | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6144 |
| MS | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1203 |
| MS | deneysel | Hayır | 1.8–2.2 | 12 | 33.3% | 0.1202 |
| MS | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3633 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.4840 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4365 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 2 | 100.0% | 0.5967 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.2568 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 4 | 25.0% | 0.0063 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 33.3% | 0.2255 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 66.7% | 0.5758 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 9 | 33.3% | 0.0919 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 9 | 22.2% | 0.1597 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 5 | 60.0% | 0.3997 |
| İY | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4666 |
| İY | deneysel | Hayır | 1.8–2.2 | 7 | 57.1% | 0.1570 |
| İY | deneysel | Hayır | 2.2–3 | 1 | 100.0% | 0.6308 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 8 | 50.0% | 0.3272 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3576 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 68.4% | 0.2069 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 3 | 33.3% | 0.1972 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 19 | 73.7% | 0.0313 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 2 | 0.0% | 0.3959 |
| İY/MS | deneysel | Hayır | 2.2–3 | 2 | 0.0% | 0.2825 |
| İY/MS | deneysel | Hayır | 3–5 | 5 | 0.0% | 0.2450 |

## Gerçek Nesine oranı ≥ 1.25: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 6 | 3 | 3 | 50.0% | 37.5% |
| 1.5 | Temel motor | 6 | 3 | 3 | 50.0% | 37.5% |
| 1.5 | Nesine | 6 | 3 | 3 | 50.0% | 37.5% |
| 1.5 | İlk Motor | 3 | 2 | 1 | 66.7% | 33.3% |
| 1.5 | Temel motor (aynı maçlar) | 3 | 1 | 2 | 33.3% | 33.3% |
| 2.5 | Meta | 32 | 20 | 12 | 62.5% | 80.0% |
| 2.5 | Temel motor | 32 | 20 | 12 | 62.5% | 80.0% |
| 2.5 | Nesine | 32 | 19 | 13 | 59.4% | 80.0% |
| 2.5 | İlk Motor | 13 | 6 | 7 | 46.2% | 86.7% |
| 2.5 | Temel motor (aynı maçlar) | 13 | 8 | 5 | 61.5% | 86.7% |
| 2.5 & KG | Meta | 29 | 14 | 15 | 48.3% | 100.0% |
| 2.5 & KG | Temel motor | 29 | 14 | 15 | 48.3% | 100.0% |
| 2.5 & KG | Nesine | 29 | 14 | 15 | 48.3% | 100.0% |
| 2.5 & KG | İlk Motor | 14 | 6 | 8 | 42.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 14 | 8 | 6 | 57.1% | 100.0% |
| 2Y | Meta | 39 | 19 | 20 | 48.7% | 92.9% |
| 2Y | Temel motor | 39 | 19 | 20 | 48.7% | 92.9% |
| 2Y | Nesine | 39 | 18 | 21 | 46.2% | 92.9% |
| 2Y | İlk Motor | 15 | 3 | 12 | 20.0% | 93.8% |
| 2Y | Temel motor (aynı maçlar) | 15 | 4 | 11 | 26.7% | 93.8% |
| 2Y KG | Meta | 2 | 2 | 0 | 100.0% | 6.5% |
| 2Y KG | Temel motor | 2 | 2 | 0 | 100.0% | 6.5% |
| 2Y KG | Nesine | 2 | 2 | 0 | 100.0% | 6.5% |
| 2Y KG | İlk Motor | 2 | 2 | 0 | 100.0% | 22.2% |
| 2Y KG | Temel motor (aynı maçlar) | 2 | 2 | 0 | 100.0% | 22.2% |
| 3.5 | Meta | 18 | 13 | 5 | 72.2% | 66.7% |
| 3.5 | Temel motor | 18 | 13 | 5 | 72.2% | 66.7% |
| 3.5 | Nesine | 18 | 13 | 5 | 72.2% | 66.7% |
| 3.5 | İlk Motor | 7 | 7 | 0 | 100.0% | 63.6% |
| 3.5 | Temel motor (aynı maçlar) | 7 | 6 | 1 | 85.7% | 63.6% |
| 4.5 | Meta | 2 | 1 | 1 | 50.0% | 22.2% |
| 4.5 | Temel motor | 2 | 1 | 1 | 50.0% | 22.2% |
| 4.5 | Nesine | 2 | 1 | 1 | 50.0% | 22.2% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 19 | 11 | 8 | 57.9% | 86.4% |
| Dep 1.5 | Temel motor | 19 | 11 | 8 | 57.9% | 86.4% |
| Dep 1.5 | Nesine | 19 | 11 | 8 | 57.9% | 86.4% |
| En Çok Gol Yarı | Meta | 29 | 16 | 13 | 55.2% | 100.0% |
| En Çok Gol Yarı | Temel motor | 29 | 16 | 13 | 55.2% | 100.0% |
| En Çok Gol Yarı | Nesine | 29 | 16 | 13 | 55.2% | 100.0% |
| Ev 1.5 | Meta | 23 | 18 | 5 | 78.3% | 74.2% |
| Ev 1.5 | Temel motor | 23 | 18 | 5 | 78.3% | 74.2% |
| Ev 1.5 | Nesine | 23 | 18 | 5 | 78.3% | 74.2% |
| Gol Aralığı | Meta | 29 | 13 | 16 | 44.8% | 100.0% |
| Gol Aralığı | Temel motor | 29 | 13 | 16 | 44.8% | 100.0% |
| Gol Aralığı | Nesine | 29 | 13 | 16 | 44.8% | 100.0% |
| Hnd(+1) | Meta | 17 | 10 | 7 | 58.8% | 85.0% |
| Hnd(+1) | Temel motor | 17 | 10 | 7 | 58.8% | 85.0% |
| Hnd(+1) | Nesine | 17 | 11 | 6 | 64.7% | 85.0% |
| Hnd(-1) | Meta | 20 | 11 | 9 | 55.0% | 74.1% |
| Hnd(-1) | Temel motor | 20 | 11 | 9 | 55.0% | 74.1% |
| Hnd(-1) | Nesine | 20 | 12 | 8 | 60.0% | 74.1% |
| KG | Meta | 40 | 26 | 14 | 65.0% | 95.2% |
| KG | Temel motor | 40 | 26 | 14 | 65.0% | 95.2% |
| KG | Nesine | 40 | 26 | 14 | 65.0% | 95.2% |
| KG | İlk Motor | 15 | 9 | 6 | 60.0% | 93.8% |
| KG | Temel motor (aynı maçlar) | 15 | 11 | 4 | 73.3% | 93.8% |
| MS | Meta | 31 | 11 | 20 | 35.5% | 79.5% |
| MS | Temel motor | 31 | 11 | 20 | 35.5% | 79.5% |
| MS | Nesine | 31 | 11 | 20 | 35.5% | 79.5% |
| MS | İlk Motor | 13 | 7 | 6 | 53.8% | 86.7% |
| MS | Temel motor (aynı maçlar) | 13 | 4 | 9 | 30.8% | 86.7% |
| MS | Pro | 7 | 4 | 3 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 7 | 3 | 4 | 42.9% | 100.0% |
| MS & 2.5 | Meta | 19 | 8 | 11 | 42.1% | 90.5% |
| MS & 2.5 | Temel motor | 19 | 8 | 11 | 42.1% | 90.5% |
| MS & 2.5 | Nesine | 19 | 8 | 11 | 42.1% | 90.5% |
| MS & 2.5 | İlk Motor | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Meta | 29 | 11 | 18 | 37.9% | 100.0% |
| MS & KG | Temel motor | 29 | 11 | 18 | 37.9% | 100.0% |
| MS & KG | Nesine | 29 | 8 | 21 | 27.6% | 100.0% |
| İY | Meta | 9 | 5 | 4 | 55.6% | 100.0% |
| İY | Temel motor | 9 | 5 | 4 | 55.6% | 100.0% |
| İY | Nesine | 9 | 4 | 5 | 44.4% | 100.0% |
| İY | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| İY 1.5 | Meta | 24 | 16 | 8 | 66.7% | 75.0% |
| İY 1.5 | Temel motor | 24 | 16 | 8 | 66.7% | 75.0% |
| İY 1.5 | Nesine | 24 | 16 | 8 | 66.7% | 75.0% |
| İY 1.5 | İlk Motor | 7 | 5 | 2 | 71.4% | 70.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 7 | 4 | 3 | 57.1% | 70.0% |
| İY KG | Meta | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Nesine | 0 | 0 | 0 | — | 0.0% |
| İY KG | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| İY/MS | Meta | 9 | 0 | 9 | 0.0% | 100.0% |
| İY/MS | Temel motor | 9 | 0 | 9 | 0.0% | 100.0% |
| İY/MS | Nesine | 9 | 0 | 9 | 0.0% | 100.0% |
| İY/MS | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 5 | 0 | 5 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, 1,25+ ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
