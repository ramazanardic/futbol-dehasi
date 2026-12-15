# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 461 tekil maç-pazar kaydı · 119 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 5 | meta | 0.6079 | 0.4193 | 0.1958 | — |
| 1.5 | yetersiz_ornek | Hayır | 5 | motor | 0.6079 | 0.4193 | 0.1958 | — |
| 1.5 | yetersiz_ornek | Hayır | 5 | nesine | 0.6051 | 0.4210 | 0.2955 | — |
| 2.5 | deneysel | Hayır | 10 | meta | 0.5396 | 0.3516 | 0.1698 | — |
| 2.5 | deneysel | Hayır | 10 | motor | 0.5398 | 0.3518 | 0.1701 | — |
| 2.5 | deneysel | Hayır | 10 | nesine | 0.4924 | 0.3106 | 0.2422 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 7 | meta | 1.1469 | 0.6176 | 0.1877 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 7 | motor | 1.1469 | 0.6176 | 0.1877 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 7 | nesine | 1.1596 | 0.6123 | 0.1535 | — |
| 2Y | yetersiz_ornek | Hayır | 10 | meta | 0.9994 | 0.5991 | 0.2143 | — |
| 2Y | yetersiz_ornek | Hayır | 10 | motor | 0.9994 | 0.5991 | 0.2143 | — |
| 2Y | yetersiz_ornek | Hayır | 10 | nesine | 1.0016 | 0.5998 | 0.2130 | — |
| 2Y KG | yetersiz_ornek | Hayır | 5 | meta | 0.3413 | 0.1693 | 0.2879 | — |
| 2Y KG | yetersiz_ornek | Hayır | 5 | motor | 0.3413 | 0.1693 | 0.2879 | — |
| 2Y KG | yetersiz_ornek | Hayır | 5 | nesine | 0.2214 | 0.0854 | 0.1960 | — |
| 3.5 | yetersiz_ornek | Hayır | 4 | meta | 0.4955 | 0.3146 | 0.1792 | — |
| 3.5 | yetersiz_ornek | Hayır | 4 | motor | 0.4955 | 0.3146 | 0.1792 | — |
| 3.5 | yetersiz_ornek | Hayır | 4 | nesine | 0.4476 | 0.2860 | 0.3403 | — |
| 4.5 | yetersiz_ornek | Hayır | 2 | meta | 0.7405 | 0.5500 | 0.2420 | — |
| 4.5 | yetersiz_ornek | Hayır | 2 | motor | 0.7405 | 0.5500 | 0.2420 | — |
| 4.5 | yetersiz_ornek | Hayır | 2 | nesine | 0.9345 | 0.6946 | 0.3531 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 4 | meta | 0.4811 | 0.2971 | 0.3764 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 4 | motor | 0.4811 | 0.2971 | 0.3764 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 4 | nesine | 0.4322 | 0.2555 | 0.3438 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 7 | meta | 1.1027 | 0.6775 | 0.1436 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 7 | motor | 1.1027 | 0.6775 | 0.1436 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 7 | nesine | 1.1030 | 0.6820 | 0.1637 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 7 | meta | 0.5049 | 0.3189 | 0.2492 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 7 | motor | 0.5049 | 0.3189 | 0.2492 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 7 | nesine | 0.4357 | 0.2606 | 0.2055 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 7 | meta | 1.1141 | 0.6312 | 0.0242 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 7 | motor | 1.1141 | 0.6312 | 0.0242 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 7 | nesine | 1.1161 | 0.6334 | 0.3333 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 5 | meta | 1.0247 | 0.6291 | 0.3694 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 5 | motor | 1.0247 | 0.6291 | 0.3694 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 5 | nesine | 1.0620 | 0.6486 | 0.3926 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 6 | meta | 0.6344 | 0.3328 | 0.4627 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 6 | motor | 0.6344 | 0.3328 | 0.4627 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 6 | nesine | 0.5256 | 0.2545 | 0.4002 | — |
| KG | yetersiz_ornek | Hayır | 10 | meta | 0.7215 | 0.5273 | 0.1705 | — |
| KG | yetersiz_ornek | Hayır | 10 | motor | 0.7215 | 0.5273 | 0.1705 | — |
| KG | yetersiz_ornek | Hayır | 10 | nesine | 0.7360 | 0.5405 | 0.2049 | — |
| MS | deneysel | Hayır | 10 | meta | 1.0147 | 0.6187 | 0.3221 | — |
| MS | deneysel | Hayır | 10 | motor | 1.0140 | 0.6182 | 0.3216 | — |
| MS | deneysel | Hayır | 10 | nesine | 1.0123 | 0.6234 | 0.3245 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 3 | meta | 1.4983 | 0.6966 | 0.3565 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 3 | motor | 1.4983 | 0.6966 | 0.3565 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 3 | nesine | 1.4617 | 0.6819 | 0.3425 | — |
| MS & KG | yetersiz_ornek | Hayır | 7 | meta | 1.6586 | 0.8022 | 0.1169 | — |
| MS & KG | yetersiz_ornek | Hayır | 7 | motor | 1.6586 | 0.8022 | 0.1169 | — |
| MS & KG | yetersiz_ornek | Hayır | 7 | nesine | 1.7150 | 0.7946 | 0.2013 | — |
| İY | deneysel | Hayır | 1 | meta | 1.2848 | 0.7850 | 0.3733 | — |
| İY | deneysel | Hayır | 1 | motor | 1.2854 | 0.7854 | 0.3734 | — |
| İY | deneysel | Hayır | 1 | nesine | 1.2943 | 0.7925 | 0.3957 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 4 | meta | 0.5677 | 0.3767 | 0.2202 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 4 | motor | 0.5677 | 0.3767 | 0.2202 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 4 | nesine | 0.5334 | 0.3454 | 0.4065 | — |
| İY KG | yetersiz_ornek | Hayır | 4 | meta | 0.5538 | 0.3692 | 0.0131 | — |
| İY KG | yetersiz_ornek | Hayır | 4 | motor | 0.5538 | 0.3692 | 0.0131 | — |
| İY KG | yetersiz_ornek | Hayır | 4 | nesine | 0.6072 | 0.4024 | 0.2209 | — |
| İY/MS | deneysel | Hayır | 1 | meta | 1.7053 | 0.7932 | 0.2601 | — |
| İY/MS | deneysel | Hayır | 1 | motor | 1.7068 | 0.7931 | 0.2581 | — |
| İY/MS | deneysel | Hayır | 1 | nesine | 1.6017 | 0.7623 | 0.2627 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 4 | 0.4799 | 0.5445 | 0.3012 | 0.3574 |
| 2.5 | 5 | 0.5667 | 0.5720 | 0.3770 | 0.3817 |
| 2.5 & KG | 5 | 1.3633 | 1.3512 | 0.6919 | 0.7399 |
| 2Y | 5 | 1.1618 | 1.1936 | 0.7328 | 0.7391 |
| 2Y KG | 2 | 0.2828 | 0.3346 | 0.1217 | 0.1659 |
| 3.5 | 2 | 0.2851 | 0.3805 | 0.1241 | 0.2100 |
| 4.5 | 1 | 0.1392 | 0.2526 | 0.0338 | 0.0997 |
| KG | 5 | 0.7034 | 0.7579 | 0.5099 | 0.5625 |
| MS | 5 | 1.2172 | 1.2046 | 0.7697 | 0.7584 |
| MS & 2.5 | 2 | 1.8296 | 1.9565 | 0.9342 | 0.9231 |
| İY | 1 | 1.1403 | 1.2854 | 0.7075 | 0.7854 |
| İY 1.5 | 1 | 0.3991 | 0.5427 | 0.2166 | 0.3508 |
| İY KG | 1 | 0.2199 | 0.3032 | 0.0780 | 0.1368 |
| İY/MS | 1 | 1.4081 | 1.7068 | 0.6690 | 0.7931 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 2 | 100.0% | 0.3247 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3625 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 0.0% | 0.5939 |
| 2.5 | deneysel | Hayır | 1–1.25 | 3 | 100.0% | 0.3113 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 6 | 66.7% | 0.0675 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4520 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.1437 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4050 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4896 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 6 | 33.3% | 0.0785 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 1 | 0.0% | 0.3719 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 4 | 100.0% | 0.2747 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3409 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2153 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1671 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.2420 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2640 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3352 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4276 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4788 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4788 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 6 | 33.3% | 0.0878 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2583 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3649 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3661 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0128 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1350 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 2 | 0.0% | 0.4221 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 1 | 0.0% | 0.6790 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0625 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 100.0% | 0.5215 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 100.0% | 0.4285 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 100.0% | 0.6338 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 50.0% | 0.0851 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.5123 |
| MS | deneysel | Hayır | 1–1.25 | 2 | 100.0% | 0.2820 |
| MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6347 |
| MS | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0437 |
| MS | deneysel | Hayır | 1.8–2.2 | 5 | 0.0% | 0.4219 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4412 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 2 | 0.0% | 0.3141 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 1 | 100.0% | 0.7041 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 1 | 0.0% | 0.2439 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 5 | 20.0% | 0.2557 |
| İY | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.3733 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3709 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4075 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5324 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 4 | 75.0% | 0.0131 |
| İY/MS | deneysel | Hayır | 3–5 | 1 | 0.0% | 0.2601 |

## Gerçek Nesine oranı ≥ 1.25: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 3 | 1 | 2 | 33.3% | 60.0% |
| 1.5 | Temel motor | 3 | 1 | 2 | 33.3% | 60.0% |
| 1.5 | Nesine | 3 | 1 | 2 | 33.3% | 60.0% |
| 1.5 | İlk Motor | 2 | 1 | 1 | 50.0% | 50.0% |
| 1.5 | Temel motor (aynı maçlar) | 2 | 1 | 1 | 50.0% | 50.0% |
| 2.5 | Meta | 7 | 5 | 2 | 71.4% | 70.0% |
| 2.5 | Temel motor | 7 | 5 | 2 | 71.4% | 70.0% |
| 2.5 | Nesine | 7 | 5 | 2 | 71.4% | 70.0% |
| 2.5 | İlk Motor | 4 | 3 | 1 | 75.0% | 80.0% |
| 2.5 | Temel motor (aynı maçlar) | 4 | 3 | 1 | 75.0% | 80.0% |
| 2.5 & KG | Meta | 7 | 4 | 3 | 57.1% | 100.0% |
| 2.5 & KG | Temel motor | 7 | 4 | 3 | 57.1% | 100.0% |
| 2.5 & KG | Nesine | 7 | 4 | 3 | 57.1% | 100.0% |
| 2.5 & KG | İlk Motor | 5 | 2 | 3 | 40.0% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| 2Y | Meta | 10 | 4 | 6 | 40.0% | 100.0% |
| 2Y | Temel motor | 10 | 4 | 6 | 40.0% | 100.0% |
| 2Y | Nesine | 10 | 4 | 6 | 40.0% | 100.0% |
| 2Y | İlk Motor | 5 | 0 | 5 | 0.0% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 5 | 0 | 5 | 0.0% | 100.0% |
| 2Y KG | Meta | 1 | 1 | 0 | 100.0% | 20.0% |
| 2Y KG | Temel motor | 1 | 1 | 0 | 100.0% | 20.0% |
| 2Y KG | Nesine | 1 | 1 | 0 | 100.0% | 20.0% |
| 2Y KG | İlk Motor | 1 | 1 | 0 | 100.0% | 50.0% |
| 2Y KG | Temel motor (aynı maçlar) | 1 | 1 | 0 | 100.0% | 50.0% |
| 3.5 | Meta | 3 | 2 | 1 | 66.7% | 75.0% |
| 3.5 | Temel motor | 3 | 2 | 1 | 66.7% | 75.0% |
| 3.5 | Nesine | 3 | 2 | 1 | 66.7% | 75.0% |
| 3.5 | İlk Motor | 1 | 1 | 0 | 100.0% | 50.0% |
| 3.5 | Temel motor (aynı maçlar) | 1 | 1 | 0 | 100.0% | 50.0% |
| 4.5 | Meta | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Nesine | 0 | 0 | 0 | — | 0.0% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 3 | 3 | 0 | 100.0% | 75.0% |
| Dep 1.5 | Temel motor | 3 | 3 | 0 | 100.0% | 75.0% |
| Dep 1.5 | Nesine | 3 | 3 | 0 | 100.0% | 75.0% |
| En Çok Gol Yarı | Meta | 7 | 2 | 5 | 28.6% | 100.0% |
| En Çok Gol Yarı | Temel motor | 7 | 2 | 5 | 28.6% | 100.0% |
| En Çok Gol Yarı | Nesine | 7 | 2 | 5 | 28.6% | 100.0% |
| Ev 1.5 | Meta | 6 | 5 | 1 | 83.3% | 85.7% |
| Ev 1.5 | Temel motor | 6 | 5 | 1 | 83.3% | 85.7% |
| Ev 1.5 | Nesine | 6 | 5 | 1 | 83.3% | 85.7% |
| Gol Aralığı | Meta | 7 | 3 | 4 | 42.9% | 100.0% |
| Gol Aralığı | Temel motor | 7 | 3 | 4 | 42.9% | 100.0% |
| Gol Aralığı | Nesine | 7 | 3 | 4 | 42.9% | 100.0% |
| Hnd(+1) | Meta | 4 | 3 | 1 | 75.0% | 80.0% |
| Hnd(+1) | Temel motor | 4 | 3 | 1 | 75.0% | 80.0% |
| Hnd(+1) | Nesine | 4 | 3 | 1 | 75.0% | 80.0% |
| Hnd(-1) | Meta | 6 | 6 | 0 | 100.0% | 100.0% |
| Hnd(-1) | Temel motor | 6 | 6 | 0 | 100.0% | 100.0% |
| Hnd(-1) | Nesine | 6 | 6 | 0 | 100.0% | 100.0% |
| KG | Meta | 10 | 4 | 6 | 40.0% | 100.0% |
| KG | Temel motor | 10 | 4 | 6 | 40.0% | 100.0% |
| KG | Nesine | 10 | 4 | 6 | 40.0% | 100.0% |
| KG | İlk Motor | 5 | 2 | 3 | 40.0% | 100.0% |
| KG | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| MS | Meta | 8 | 1 | 7 | 12.5% | 80.0% |
| MS | Temel motor | 8 | 1 | 7 | 12.5% | 80.0% |
| MS | Nesine | 8 | 1 | 7 | 12.5% | 80.0% |
| MS | İlk Motor | 5 | 2 | 3 | 40.0% | 100.0% |
| MS | Temel motor (aynı maçlar) | 5 | 1 | 4 | 20.0% | 100.0% |
| MS & 2.5 | Meta | 3 | 1 | 2 | 33.3% | 100.0% |
| MS & 2.5 | Temel motor | 3 | 1 | 2 | 33.3% | 100.0% |
| MS & 2.5 | Nesine | 3 | 1 | 2 | 33.3% | 100.0% |
| MS & 2.5 | İlk Motor | 2 | 0 | 2 | 0.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 2 | 0 | 2 | 0.0% | 100.0% |
| MS & KG | Meta | 7 | 2 | 5 | 28.6% | 100.0% |
| MS & KG | Temel motor | 7 | 2 | 5 | 28.6% | 100.0% |
| MS & KG | Nesine | 7 | 3 | 4 | 42.9% | 100.0% |
| İY | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| İY 1.5 | Meta | 4 | 3 | 1 | 75.0% | 100.0% |
| İY 1.5 | Temel motor | 4 | 3 | 1 | 75.0% | 100.0% |
| İY 1.5 | Nesine | 4 | 3 | 1 | 75.0% | 100.0% |
| İY 1.5 | İlk Motor | 1 | 1 | 0 | 100.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 1 | 1 | 0 | 100.0% | 100.0% |
| İY KG | Meta | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Nesine | 0 | 0 | 0 | — | 0.0% |
| İY KG | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| İY/MS | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| İY/MS | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| İY/MS | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| İY/MS | İlk Motor | 1 | 1 | 0 | 100.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, 1,25+ ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
