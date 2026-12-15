# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 461 tekil maç-pazar kaydı · 135 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 6 | meta | 0.5679 | 0.3810 | 0.2145 | — |
| 1.5 | yetersiz_ornek | Hayır | 6 | motor | 0.5679 | 0.3810 | 0.2145 | — |
| 1.5 | yetersiz_ornek | Hayır | 6 | nesine | 0.5484 | 0.3688 | 0.2850 | — |
| 2.5 | deneysel | Hayır | 11 | meta | 0.5401 | 0.3518 | 0.1926 | — |
| 2.5 | deneysel | Hayır | 11 | motor | 0.5404 | 0.3520 | 0.1929 | — |
| 2.5 | deneysel | Hayır | 11 | nesine | 0.4939 | 0.3113 | 0.2565 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 8 | meta | 1.2439 | 0.6713 | 0.2184 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 8 | motor | 1.2439 | 0.6713 | 0.2184 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 8 | nesine | 1.2834 | 0.6776 | 0.1928 | — |
| 2Y | yetersiz_ornek | Hayır | 11 | meta | 0.9938 | 0.5952 | 0.1395 | — |
| 2Y | yetersiz_ornek | Hayır | 11 | motor | 0.9938 | 0.5952 | 0.1395 | — |
| 2Y | yetersiz_ornek | Hayır | 11 | nesine | 0.9943 | 0.5948 | 0.1390 | — |
| 2Y KG | yetersiz_ornek | Hayır | 6 | meta | 0.5279 | 0.3377 | 0.2071 | — |
| 2Y KG | yetersiz_ornek | Hayır | 6 | motor | 0.5279 | 0.3377 | 0.2071 | — |
| 2Y KG | yetersiz_ornek | Hayır | 6 | nesine | 0.5594 | 0.3379 | 0.2581 | — |
| 3.5 | yetersiz_ornek | Hayır | 5 | meta | 0.4447 | 0.2701 | 0.1862 | — |
| 3.5 | yetersiz_ornek | Hayır | 5 | motor | 0.4447 | 0.2701 | 0.1862 | — |
| 3.5 | yetersiz_ornek | Hayır | 5 | nesine | 0.3775 | 0.2322 | 0.2908 | — |
| 4.5 | yetersiz_ornek | Hayır | 2 | meta | 0.7405 | 0.5500 | 0.2420 | — |
| 4.5 | yetersiz_ornek | Hayır | 2 | motor | 0.7405 | 0.5500 | 0.2420 | — |
| 4.5 | yetersiz_ornek | Hayır | 2 | nesine | 0.9345 | 0.6946 | 0.3531 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 5 | meta | 0.4718 | 0.2873 | 0.3716 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 5 | motor | 0.4718 | 0.2873 | 0.3716 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 5 | nesine | 0.4210 | 0.2438 | 0.3377 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 8 | meta | 1.0714 | 0.6545 | 0.0540 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 8 | motor | 1.0714 | 0.6545 | 0.0540 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 8 | nesine | 1.0638 | 0.6526 | 0.0750 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 8 | meta | 0.4871 | 0.3021 | 0.2560 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 8 | motor | 0.4871 | 0.3021 | 0.2560 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 8 | nesine | 0.4130 | 0.2406 | 0.2079 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 8 | meta | 1.0672 | 0.6027 | 0.0442 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 8 | motor | 1.0672 | 0.6027 | 0.0442 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 8 | nesine | 1.0609 | 0.5995 | 0.3530 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 6 | meta | 0.9344 | 0.5613 | 0.2439 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 6 | motor | 0.9344 | 0.5613 | 0.2439 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 6 | nesine | 0.9471 | 0.5648 | 0.2971 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 6 | meta | 0.6344 | 0.3328 | 0.4627 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 6 | motor | 0.6344 | 0.3328 | 0.4627 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 6 | nesine | 0.5256 | 0.2545 | 0.4002 | — |
| KG | yetersiz_ornek | Hayır | 11 | meta | 0.7186 | 0.5245 | 0.1098 | — |
| KG | yetersiz_ornek | Hayır | 11 | motor | 0.7186 | 0.5245 | 0.1098 | — |
| KG | yetersiz_ornek | Hayır | 11 | nesine | 0.7342 | 0.5390 | 0.2327 | — |
| MS | deneysel | Hayır | 11 | meta | 1.0323 | 0.6298 | 0.3277 | — |
| MS | deneysel | Hayır | 11 | motor | 1.0316 | 0.6293 | 0.3272 | — |
| MS | deneysel | Hayır | 11 | nesine | 1.0334 | 0.6363 | 0.3317 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 4 | meta | 1.4747 | 0.6965 | 0.4559 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 4 | motor | 1.4747 | 0.6965 | 0.4559 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 4 | nesine | 1.4441 | 0.6845 | 0.4447 | — |
| MS & KG | yetersiz_ornek | Hayır | 8 | meta | 1.6495 | 0.7979 | 0.1300 | — |
| MS & KG | yetersiz_ornek | Hayır | 8 | motor | 1.6495 | 0.7979 | 0.1300 | — |
| MS & KG | yetersiz_ornek | Hayır | 8 | nesine | 1.7143 | 0.7976 | 0.1463 | — |
| İY | deneysel | Hayır | 1 | meta | 1.2848 | 0.7850 | 0.3733 | — |
| İY | deneysel | Hayır | 1 | motor | 1.2854 | 0.7854 | 0.3734 | — |
| İY | deneysel | Hayır | 1 | nesine | 1.2943 | 0.7925 | 0.3957 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 5 | meta | 0.5199 | 0.3327 | 0.2322 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 5 | motor | 0.5199 | 0.3327 | 0.2322 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 5 | nesine | 0.4721 | 0.2928 | 0.3658 | — |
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
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 3 | 100.0% | 0.3191 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3625 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 0.0% | 0.5939 |
| 2.5 | deneysel | Hayır | 1–1.25 | 3 | 100.0% | 0.3113 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1179 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4520 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.1437 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4329 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4050 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4896 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.0457 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 1 | 0.0% | 0.3719 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.1804 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3409 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 2 | 100.0% | 0.2149 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1671 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.2420 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2640 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3438 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4276 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4788 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4788 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1209 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 2 | 100.0% | 0.2810 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3649 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3661 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0128 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 66.7% | 0.1996 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 2 | 0.0% | 0.4221 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 1 | 0.0% | 0.6790 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1694 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 100.0% | 0.5215 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 100.0% | 0.4285 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 100.0% | 0.6338 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 50.0% | 0.0851 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 3 | 33.3% | 0.1755 |
| MS | deneysel | Hayır | 1–1.25 | 2 | 100.0% | 0.2820 |
| MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6347 |
| MS | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0437 |
| MS | deneysel | Hayır | 1.8–2.2 | 6 | 0.0% | 0.4156 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4412 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 2 | 0.0% | 0.3141 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 1 | 100.0% | 0.7544 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 1 | 100.0% | 0.7041 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 2 | 0.0% | 0.2328 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 5 | 20.0% | 0.2557 |
| İY | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.3733 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2800 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3709 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4075 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5324 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 4 | 75.0% | 0.0131 |
| İY/MS | deneysel | Hayır | 3–5 | 1 | 0.0% | 0.2601 |

## Gerçek Nesine oranı ≥ 1.25: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 3 | 1 | 2 | 33.3% | 50.0% |
| 1.5 | Temel motor | 3 | 1 | 2 | 33.3% | 50.0% |
| 1.5 | Nesine | 3 | 1 | 2 | 33.3% | 50.0% |
| 1.5 | İlk Motor | 2 | 1 | 1 | 50.0% | 50.0% |
| 1.5 | Temel motor (aynı maçlar) | 2 | 1 | 1 | 50.0% | 50.0% |
| 2.5 | Meta | 8 | 6 | 2 | 75.0% | 72.7% |
| 2.5 | Temel motor | 8 | 6 | 2 | 75.0% | 72.7% |
| 2.5 | Nesine | 8 | 6 | 2 | 75.0% | 72.7% |
| 2.5 | İlk Motor | 4 | 3 | 1 | 75.0% | 80.0% |
| 2.5 | Temel motor (aynı maçlar) | 4 | 3 | 1 | 75.0% | 80.0% |
| 2.5 & KG | Meta | 8 | 4 | 4 | 50.0% | 100.0% |
| 2.5 & KG | Temel motor | 8 | 4 | 4 | 50.0% | 100.0% |
| 2.5 & KG | Nesine | 8 | 4 | 4 | 50.0% | 100.0% |
| 2.5 & KG | İlk Motor | 5 | 2 | 3 | 40.0% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| 2Y | Meta | 11 | 5 | 6 | 45.5% | 100.0% |
| 2Y | Temel motor | 11 | 5 | 6 | 45.5% | 100.0% |
| 2Y | Nesine | 11 | 5 | 6 | 45.5% | 100.0% |
| 2Y | İlk Motor | 5 | 0 | 5 | 0.0% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 5 | 0 | 5 | 0.0% | 100.0% |
| 2Y KG | Meta | 1 | 1 | 0 | 100.0% | 16.7% |
| 2Y KG | Temel motor | 1 | 1 | 0 | 100.0% | 16.7% |
| 2Y KG | Nesine | 1 | 1 | 0 | 100.0% | 16.7% |
| 2Y KG | İlk Motor | 1 | 1 | 0 | 100.0% | 50.0% |
| 2Y KG | Temel motor (aynı maçlar) | 1 | 1 | 0 | 100.0% | 50.0% |
| 3.5 | Meta | 3 | 2 | 1 | 66.7% | 60.0% |
| 3.5 | Temel motor | 3 | 2 | 1 | 66.7% | 60.0% |
| 3.5 | Nesine | 3 | 2 | 1 | 66.7% | 60.0% |
| 3.5 | İlk Motor | 1 | 1 | 0 | 100.0% | 50.0% |
| 3.5 | Temel motor (aynı maçlar) | 1 | 1 | 0 | 100.0% | 50.0% |
| 4.5 | Meta | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Nesine | 0 | 0 | 0 | — | 0.0% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 4 | 4 | 0 | 100.0% | 80.0% |
| Dep 1.5 | Temel motor | 4 | 4 | 0 | 100.0% | 80.0% |
| Dep 1.5 | Nesine | 4 | 4 | 0 | 100.0% | 80.0% |
| En Çok Gol Yarı | Meta | 8 | 3 | 5 | 37.5% | 100.0% |
| En Çok Gol Yarı | Temel motor | 8 | 3 | 5 | 37.5% | 100.0% |
| En Çok Gol Yarı | Nesine | 8 | 3 | 5 | 37.5% | 100.0% |
| Ev 1.5 | Meta | 6 | 5 | 1 | 83.3% | 75.0% |
| Ev 1.5 | Temel motor | 6 | 5 | 1 | 83.3% | 75.0% |
| Ev 1.5 | Nesine | 6 | 5 | 1 | 83.3% | 75.0% |
| Gol Aralığı | Meta | 8 | 4 | 4 | 50.0% | 100.0% |
| Gol Aralığı | Temel motor | 8 | 4 | 4 | 50.0% | 100.0% |
| Gol Aralığı | Nesine | 8 | 4 | 4 | 50.0% | 100.0% |
| Hnd(+1) | Meta | 5 | 4 | 1 | 80.0% | 83.3% |
| Hnd(+1) | Temel motor | 5 | 4 | 1 | 80.0% | 83.3% |
| Hnd(+1) | Nesine | 5 | 4 | 1 | 80.0% | 83.3% |
| Hnd(-1) | Meta | 6 | 6 | 0 | 100.0% | 100.0% |
| Hnd(-1) | Temel motor | 6 | 6 | 0 | 100.0% | 100.0% |
| Hnd(-1) | Nesine | 6 | 6 | 0 | 100.0% | 100.0% |
| KG | Meta | 11 | 5 | 6 | 45.5% | 100.0% |
| KG | Temel motor | 11 | 5 | 6 | 45.5% | 100.0% |
| KG | Nesine | 11 | 4 | 7 | 36.4% | 100.0% |
| KG | İlk Motor | 5 | 2 | 3 | 40.0% | 100.0% |
| KG | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| MS | Meta | 9 | 1 | 8 | 11.1% | 81.8% |
| MS | Temel motor | 9 | 1 | 8 | 11.1% | 81.8% |
| MS | Nesine | 9 | 1 | 8 | 11.1% | 81.8% |
| MS | İlk Motor | 5 | 2 | 3 | 40.0% | 100.0% |
| MS | Temel motor (aynı maçlar) | 5 | 1 | 4 | 20.0% | 100.0% |
| MS & 2.5 | Meta | 4 | 2 | 2 | 50.0% | 100.0% |
| MS & 2.5 | Temel motor | 4 | 2 | 2 | 50.0% | 100.0% |
| MS & 2.5 | Nesine | 4 | 2 | 2 | 50.0% | 100.0% |
| MS & 2.5 | İlk Motor | 2 | 0 | 2 | 0.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 2 | 0 | 2 | 0.0% | 100.0% |
| MS & KG | Meta | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Temel motor | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Nesine | 8 | 3 | 5 | 37.5% | 100.0% |
| İY | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| İY 1.5 | Meta | 4 | 3 | 1 | 75.0% | 80.0% |
| İY 1.5 | Temel motor | 4 | 3 | 1 | 75.0% | 80.0% |
| İY 1.5 | Nesine | 4 | 3 | 1 | 75.0% | 80.0% |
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
