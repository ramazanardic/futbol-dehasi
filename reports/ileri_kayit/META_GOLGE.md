# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 930 tekil maç-pazar kaydı · 518 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 16 | meta | 0.7378 | 0.5339 | 0.1800 | — |
| 1.5 | yetersiz_ornek | Hayır | 16 | motor | 0.7378 | 0.5339 | 0.1800 | — |
| 1.5 | yetersiz_ornek | Hayır | 16 | nesine | 0.8235 | 0.5852 | 0.2241 | — |
| 2.5 | deneysel | Hayır | 37 | meta | 0.6659 | 0.4733 | 0.0378 | — |
| 2.5 | deneysel | Hayır | 37 | motor | 0.6659 | 0.4732 | 0.0377 | — |
| 2.5 | deneysel | Hayır | 37 | nesine | 0.6729 | 0.4782 | 0.0687 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 29 | meta | 1.1628 | 0.6452 | 0.0750 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 29 | motor | 1.1628 | 0.6452 | 0.0750 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 29 | nesine | 1.1704 | 0.6491 | 0.1183 | — |
| 2Y | yetersiz_ornek | Hayır | 38 | meta | 1.0673 | 0.6405 | 0.1222 | — |
| 2Y | yetersiz_ornek | Hayır | 38 | motor | 1.0673 | 0.6405 | 0.1222 | — |
| 2Y | yetersiz_ornek | Hayır | 38 | nesine | 1.0725 | 0.6420 | 0.1073 | — |
| 2Y KG | yetersiz_ornek | Hayır | 27 | meta | 0.4762 | 0.2946 | 0.1343 | — |
| 2Y KG | yetersiz_ornek | Hayır | 27 | motor | 0.4762 | 0.2946 | 0.1343 | — |
| 2Y KG | yetersiz_ornek | Hayır | 27 | nesine | 0.4488 | 0.2715 | 0.1152 | — |
| 3.5 | yetersiz_ornek | Hayır | 26 | meta | 0.5569 | 0.3707 | 0.1141 | — |
| 3.5 | yetersiz_ornek | Hayır | 26 | motor | 0.5569 | 0.3707 | 0.1141 | — |
| 3.5 | yetersiz_ornek | Hayır | 26 | nesine | 0.5303 | 0.3533 | 0.1950 | — |
| 4.5 | yetersiz_ornek | Hayır | 9 | meta | 0.8442 | 0.6343 | 0.2808 | — |
| 4.5 | yetersiz_ornek | Hayır | 9 | motor | 0.8442 | 0.6343 | 0.2808 | — |
| 4.5 | yetersiz_ornek | Hayır | 9 | nesine | 1.0591 | 0.7686 | 0.4434 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 20 | meta | 0.6776 | 0.4823 | 0.0637 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 20 | motor | 0.6776 | 0.4823 | 0.0637 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 20 | nesine | 0.7026 | 0.4926 | 0.1150 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 29 | meta | 1.0205 | 0.6128 | 0.1059 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 29 | motor | 1.0205 | 0.6128 | 0.1059 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 29 | nesine | 1.0108 | 0.6060 | 0.0887 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 28 | meta | 0.5812 | 0.3893 | 0.1740 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 28 | motor | 0.5812 | 0.3893 | 0.1740 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 28 | nesine | 0.5717 | 0.3713 | 0.1720 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 29 | meta | 1.2202 | 0.6805 | 0.0894 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 29 | motor | 1.2202 | 0.6805 | 0.0894 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 29 | nesine | 1.2376 | 0.6867 | 0.1442 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 19 | meta | 0.9623 | 0.5697 | 0.1719 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 19 | motor | 0.9623 | 0.5697 | 0.1719 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 19 | nesine | 0.9660 | 0.5670 | 0.1517 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 25 | meta | 0.9465 | 0.5674 | 0.1146 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 25 | motor | 0.9465 | 0.5674 | 0.1146 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 25 | nesine | 0.9810 | 0.5842 | 0.1805 | — |
| KG | yetersiz_ornek | Hayır | 38 | meta | 0.6648 | 0.4718 | 0.1166 | — |
| KG | yetersiz_ornek | Hayır | 38 | motor | 0.6648 | 0.4718 | 0.1166 | — |
| KG | yetersiz_ornek | Hayır | 38 | nesine | 0.6625 | 0.4690 | 0.0593 | — |
| MS | deneysel | Hayır | 28 | meta | 1.0808 | 0.6729 | 0.1967 | — |
| MS | deneysel | Hayır | 28 | motor | 1.0797 | 0.6722 | 0.1962 | — |
| MS | deneysel | Hayır | 28 | nesine | 1.1140 | 0.7001 | 0.2141 | — |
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
| İY 1.5 | yetersiz_ornek | Hayır | 28 | meta | 0.5986 | 0.4079 | 0.2192 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 28 | motor | 0.5986 | 0.4079 | 0.2192 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 28 | nesine | 0.5909 | 0.4012 | 0.2063 | — |
| İY KG | yetersiz_ornek | Hayır | 17 | meta | 0.5342 | 0.3517 | 0.0029 | — |
| İY KG | yetersiz_ornek | Hayır | 17 | motor | 0.5342 | 0.3517 | 0.0029 | — |
| İY KG | yetersiz_ornek | Hayır | 17 | nesine | 0.5836 | 0.3794 | 0.1164 | — |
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
| 2.5 | 15/37 | 8/15 | 10/15 | 10/15 | 0.7170 / 0.6574 / 0.6489 | 0.5173 / 0.4648 / 0.4571 |
| 2.5 & KG | 14/29 | 6/14 | 8/14 | 7/14 | 1.2417 / 1.1569 / 1.1518 | 0.6643 / 0.6381 / 0.6306 |
| 2Y | 16/38 | 3/16 | 4/16 | 3/16 | 1.2138 / 1.1964 / 1.2261 | 0.7708 / 0.7449 / 0.7636 |
| 2Y KG | 9/27 | 8/9 | 8/9 | 8/9 | 0.4933 / 0.4625 / 0.4142 | 0.2958 / 0.2804 / 0.2432 |
| 3.5 | 11/26 | 9/11 | 9/11 | 9/11 | 0.6186 / 0.5511 / 0.5110 | 0.4029 / 0.3646 / 0.3343 |
| 4.5 | 4/9 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/20 | — | — | — | — | — |
| En Çok Gol Yarı | 0/29 | — | — | — | — | — |
| Ev 1.5 | 0/28 | — | — | — | — | — |
| Gol Aralığı | 0/29 | — | — | — | — | — |
| Hnd(+1) | 0/19 | — | — | — | — | — |
| Hnd(-1) | 0/25 | — | — | — | — | — |
| KG | 16/38 | 10/16 | 12/16 | 12/16 | 0.6351 / 0.6435 / 0.6240 | 0.4446 / 0.4505 / 0.4317 |
| MS | 15/35 | 7/15 | 4/15 | 4/15 | 1.2641 / 1.1835 / 1.2308 | 0.7774 / 0.7443 / 0.7765 |
| MS & 2.5 | 8/21 | 2/8 | 2/8 | 2/8 | 1.6848 / 1.7280 / 1.7222 | 0.8159 / 0.8108 / 0.8088 |
| MS & KG | 0/29 | — | — | — | — | — |
| İY | 5/9 | 1/5 | 2/5 | 1/5 | 1.1465 / 1.1988 / 1.2287 | 0.7241 / 0.7293 / 0.7489 |
| İY 1.5 | 10/28 | 5/10 | 5/10 | 5/10 | 0.7828 / 0.7204 / 0.7650 | 0.5751 / 0.5249 / 0.5623 |
| İY KG | 6/17 | 5/6 | 5/6 | 5/6 | 0.4592 / 0.4459 / 0.4072 | 0.2845 / 0.2735 / 0.2565 |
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
| 2.5 | deneysel | Hayır | 1.3–1.5 | 20 | 60.0% | 0.0071 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 6 | 66.7% | 0.1446 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 16 | 62.5% | 0.1303 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 9 | 33.3% | 0.0785 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 1 | 0.0% | 0.3617 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 3 | 66.7% | 0.3986 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2650 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 8 | 25.0% | 0.2670 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 16 | 43.8% | 0.0348 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 6 | 50.0% | 0.1347 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 25 | 84.0% | 0.1171 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 9 | 77.8% | 0.1231 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 71.4% | 0.1248 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5276 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 7 | 42.9% | 0.3227 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3341 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6027 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 3 | 66.7% | 0.0859 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1510 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 42.9% | 0.1596 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.0736 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 11 | 63.6% | 0.1735 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 18 | 50.0% | 0.0645 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 8 | 75.0% | 0.0865 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 100.0% | 0.3598 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 90.0% | 0.2991 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1222 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 18 | 44.4% | 0.0232 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 9 | 33.3% | 0.1007 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 2 | 100.0% | 0.6348 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 3 | 33.3% | 0.3430 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3569 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 71.4% | 0.2051 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1177 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 33.3% | 0.1902 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 7 | 57.1% | 0.1304 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3668 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.1409 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.4814 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 5 | 60.0% | 0.2089 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.1432 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 70.8% | 0.1831 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 12 | 50.0% | 0.0207 |
| MS | deneysel | Hayır | 1–1.25 | 7 | 71.4% | 0.1015 |
| MS | deneysel | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6651 |
| MS | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6144 |
| MS | deneysel | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0288 |
| MS | deneysel | Hayır | 1.8–2.2 | 11 | 27.3% | 0.1296 |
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
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 66.7% | 0.2176 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3576 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 17 | 70.6% | 0.2939 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 3 | 33.3% | 0.1972 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 17 | 76.5% | 0.0029 |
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
| 2.5 | Meta | 29 | 17 | 12 | 58.6% | 78.4% |
| 2.5 | Temel motor | 29 | 17 | 12 | 58.6% | 78.4% |
| 2.5 | Nesine | 29 | 17 | 12 | 58.6% | 78.4% |
| 2.5 | İlk Motor | 13 | 6 | 7 | 46.2% | 86.7% |
| 2.5 | Temel motor (aynı maçlar) | 13 | 8 | 5 | 61.5% | 86.7% |
| 2.5 & KG | Meta | 29 | 14 | 15 | 48.3% | 100.0% |
| 2.5 & KG | Temel motor | 29 | 14 | 15 | 48.3% | 100.0% |
| 2.5 & KG | Nesine | 29 | 14 | 15 | 48.3% | 100.0% |
| 2.5 & KG | İlk Motor | 14 | 6 | 8 | 42.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 14 | 8 | 6 | 57.1% | 100.0% |
| 2Y | Meta | 35 | 16 | 19 | 45.7% | 92.1% |
| 2Y | Temel motor | 35 | 16 | 19 | 45.7% | 92.1% |
| 2Y | Nesine | 35 | 15 | 20 | 42.9% | 92.1% |
| 2Y | İlk Motor | 15 | 3 | 12 | 20.0% | 93.8% |
| 2Y | Temel motor (aynı maçlar) | 15 | 4 | 11 | 26.7% | 93.8% |
| 2Y KG | Meta | 2 | 2 | 0 | 100.0% | 7.4% |
| 2Y KG | Temel motor | 2 | 2 | 0 | 100.0% | 7.4% |
| 2Y KG | Nesine | 2 | 2 | 0 | 100.0% | 7.4% |
| 2Y KG | İlk Motor | 2 | 2 | 0 | 100.0% | 22.2% |
| 2Y KG | Temel motor (aynı maçlar) | 2 | 2 | 0 | 100.0% | 22.2% |
| 3.5 | Meta | 17 | 12 | 5 | 70.6% | 65.4% |
| 3.5 | Temel motor | 17 | 12 | 5 | 70.6% | 65.4% |
| 3.5 | Nesine | 17 | 12 | 5 | 70.6% | 65.4% |
| 3.5 | İlk Motor | 7 | 7 | 0 | 100.0% | 63.6% |
| 3.5 | Temel motor (aynı maçlar) | 7 | 6 | 1 | 85.7% | 63.6% |
| 4.5 | Meta | 2 | 1 | 1 | 50.0% | 22.2% |
| 4.5 | Temel motor | 2 | 1 | 1 | 50.0% | 22.2% |
| 4.5 | Nesine | 2 | 1 | 1 | 50.0% | 22.2% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 17 | 10 | 7 | 58.8% | 85.0% |
| Dep 1.5 | Temel motor | 17 | 10 | 7 | 58.8% | 85.0% |
| Dep 1.5 | Nesine | 17 | 10 | 7 | 58.8% | 85.0% |
| En Çok Gol Yarı | Meta | 29 | 16 | 13 | 55.2% | 100.0% |
| En Çok Gol Yarı | Temel motor | 29 | 16 | 13 | 55.2% | 100.0% |
| En Çok Gol Yarı | Nesine | 29 | 16 | 13 | 55.2% | 100.0% |
| Ev 1.5 | Meta | 20 | 16 | 4 | 80.0% | 71.4% |
| Ev 1.5 | Temel motor | 20 | 16 | 4 | 80.0% | 71.4% |
| Ev 1.5 | Nesine | 20 | 16 | 4 | 80.0% | 71.4% |
| Gol Aralığı | Meta | 29 | 13 | 16 | 44.8% | 100.0% |
| Gol Aralığı | Temel motor | 29 | 13 | 16 | 44.8% | 100.0% |
| Gol Aralığı | Nesine | 29 | 13 | 16 | 44.8% | 100.0% |
| Hnd(+1) | Meta | 16 | 10 | 6 | 62.5% | 84.2% |
| Hnd(+1) | Temel motor | 16 | 10 | 6 | 62.5% | 84.2% |
| Hnd(+1) | Nesine | 16 | 11 | 5 | 68.8% | 84.2% |
| Hnd(-1) | Meta | 18 | 11 | 7 | 61.1% | 72.0% |
| Hnd(-1) | Temel motor | 18 | 11 | 7 | 61.1% | 72.0% |
| Hnd(-1) | Nesine | 18 | 11 | 7 | 61.1% | 72.0% |
| KG | Meta | 36 | 23 | 13 | 63.9% | 94.7% |
| KG | Temel motor | 36 | 23 | 13 | 63.9% | 94.7% |
| KG | Nesine | 36 | 23 | 13 | 63.9% | 94.7% |
| KG | İlk Motor | 15 | 9 | 6 | 60.0% | 93.8% |
| KG | Temel motor (aynı maçlar) | 15 | 11 | 4 | 73.3% | 93.8% |
| MS | Meta | 28 | 8 | 20 | 28.6% | 80.0% |
| MS | Temel motor | 28 | 8 | 20 | 28.6% | 80.0% |
| MS | Nesine | 28 | 8 | 20 | 28.6% | 80.0% |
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
| İY 1.5 | Meta | 22 | 15 | 7 | 68.2% | 78.6% |
| İY 1.5 | Temel motor | 22 | 15 | 7 | 68.2% | 78.6% |
| İY 1.5 | Nesine | 22 | 15 | 7 | 68.2% | 78.6% |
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
