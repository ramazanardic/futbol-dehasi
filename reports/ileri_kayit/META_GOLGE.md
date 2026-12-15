# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 448 tekil maç-pazar kaydı · 20 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 2.5 | deneysel | Hayır | 1 | meta | 0.9822 | 0.7826 | 0.6255 | — |
| 2.5 | deneysel | Hayır | 1 | motor | 0.9813 | 0.7817 | 0.6252 | — |
| 2.5 | deneysel | Hayır | 1 | nesine | 1.0595 | 0.8538 | 0.6534 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 1 | meta | 1.3310 | 0.8454 | 0.5321 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 1 | motor | 1.3310 | 0.8454 | 0.5321 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 1 | nesine | 1.3289 | 0.8910 | 0.5817 | — |
| 2Y | yetersiz_ornek | Hayır | 1 | meta | 1.1314 | 0.6905 | 0.3719 | — |
| 2Y | yetersiz_ornek | Hayır | 1 | motor | 1.1314 | 0.6905 | 0.3719 | — |
| 2Y | yetersiz_ornek | Hayır | 1 | nesine | 1.1224 | 0.6841 | 0.3665 | — |
| 2Y KG | yetersiz_ornek | Hayır | 1 | meta | 0.4170 | 0.2325 | 0.3409 | — |
| 2Y KG | yetersiz_ornek | Hayır | 1 | motor | 0.4170 | 0.2325 | 0.3409 | — |
| 2Y KG | yetersiz_ornek | Hayır | 1 | nesine | 0.3388 | 0.1652 | 0.2874 | — |
| 3.5 | yetersiz_ornek | Hayır | 1 | meta | 0.5185 | 0.3273 | 0.4046 | — |
| 3.5 | yetersiz_ornek | Hayır | 1 | motor | 0.5185 | 0.3273 | 0.4046 | — |
| 3.5 | yetersiz_ornek | Hayır | 1 | nesine | 0.4553 | 0.2675 | 0.3657 | — |
| 4.5 | yetersiz_ornek | Hayır | 1 | meta | 0.2526 | 0.0997 | 0.2233 | — |
| 4.5 | yetersiz_ornek | Hayır | 1 | motor | 0.2526 | 0.0997 | 0.2233 | — |
| 4.5 | yetersiz_ornek | Hayır | 1 | nesine | 0.1264 | 0.0282 | 0.1187 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 1 | meta | 0.5579 | 0.3657 | 0.4276 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 1 | motor | 0.5579 | 0.3657 | 0.4276 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 1 | nesine | 0.5367 | 0.3450 | 0.4153 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1 | meta | 1.2033 | 0.7577 | 0.4574 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1 | motor | 1.2033 | 0.7577 | 0.4574 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1 | nesine | 1.2284 | 0.7846 | 0.4845 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 1 | meta | 0.7346 | 0.5415 | 0.5203 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 1 | motor | 0.7346 | 0.5415 | 0.5203 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 1 | nesine | 0.6972 | 0.5041 | 0.5020 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 1 | meta | 1.8079 | 0.9890 | 0.4390 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 1 | motor | 1.8079 | 0.9890 | 0.4390 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 1 | nesine | 1.8544 | 1.0184 | 0.4614 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 1 | meta | 1.7491 | 1.1651 | 0.6790 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 1 | motor | 1.7491 | 1.1651 | 0.6790 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 1 | nesine | 2.0148 | 1.3275 | 0.7503 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 1 | meta | 0.5562 | 0.2730 | 0.4266 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 1 | motor | 0.5562 | 0.2730 | 0.4266 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 1 | nesine | 0.4273 | 0.1815 | 0.3477 | — |
| KG | yetersiz_ornek | Hayır | 1 | meta | 1.0291 | 0.8261 | 0.6427 | — |
| KG | yetersiz_ornek | Hayır | 1 | motor | 1.0291 | 0.8261 | 0.6427 | — |
| KG | yetersiz_ornek | Hayır | 1 | nesine | 1.1576 | 0.9405 | 0.6857 | — |
| MS | deneysel | Hayır | 1 | meta | 1.1372 | 0.7075 | 0.4273 | — |
| MS | deneysel | Hayır | 1 | motor | 1.1365 | 0.7068 | 0.4266 | — |
| MS | deneysel | Hayır | 1 | nesine | 1.0869 | 0.6774 | 0.4279 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 1 | meta | 2.3509 | 1.0115 | 0.3058 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 1 | motor | 2.3509 | 1.0115 | 0.3058 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 1 | nesine | 2.3331 | 1.0113 | 0.3059 | — |
| MS & KG | yetersiz_ornek | Hayır | 1 | meta | 2.0332 | 0.9298 | 0.2439 | — |
| MS & KG | yetersiz_ornek | Hayır | 1 | motor | 2.0332 | 0.9298 | 0.2439 | — |
| MS & KG | yetersiz_ornek | Hayır | 1 | nesine | 2.0052 | 0.9242 | 0.2449 | — |
| İY | deneysel | Hayır | 1 | meta | 1.2848 | 0.7850 | 0.3733 | — |
| İY | deneysel | Hayır | 1 | motor | 1.2854 | 0.7854 | 0.3734 | — |
| İY | deneysel | Hayır | 1 | nesine | 1.2943 | 0.7925 | 0.3957 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 1 | meta | 0.5427 | 0.3508 | 0.4188 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 1 | motor | 0.5427 | 0.3508 | 0.4188 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 1 | nesine | 0.4843 | 0.2947 | 0.3839 | — |
| İY KG | yetersiz_ornek | Hayır | 1 | meta | 0.3032 | 0.1368 | 0.2615 | — |
| İY KG | yetersiz_ornek | Hayır | 1 | motor | 0.3032 | 0.1368 | 0.2615 | — |
| İY KG | yetersiz_ornek | Hayır | 1 | nesine | 0.1879 | 0.0587 | 0.1713 | — |
| İY/MS | deneysel | Hayır | 1 | meta | 1.7053 | 0.7932 | 0.2601 | — |
| İY/MS | deneysel | Hayır | 1 | motor | 1.7068 | 0.7931 | 0.2581 | — |
| İY/MS | deneysel | Hayır | 1 | nesine | 1.6017 | 0.7623 | 0.2627 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 2.5 | 1 | 0.6819 | 0.9813 | 0.4887 | 0.7817 |
| 2.5 & KG | 1 | 0.9795 | 1.3310 | 0.5834 | 0.8454 |
| 2Y | 1 | 1.0183 | 1.1314 | 0.6168 | 0.6905 |
| 2Y KG | 1 | 0.3049 | 0.4170 | 0.1381 | 0.2325 |
| 3.5 | 1 | 0.3218 | 0.5185 | 0.1514 | 0.3273 |
| 4.5 | 1 | 0.1392 | 0.2526 | 0.0338 | 0.0997 |
| KG | 1 | 0.7810 | 1.0291 | 0.5876 | 0.8261 |
| MS | 1 | 0.8571 | 1.1365 | 0.4974 | 0.7068 |
| MS & 2.5 | 1 | 1.7698 | 2.3509 | 0.8473 | 1.0115 |
| İY | 1 | 1.1403 | 1.2854 | 0.7075 | 0.7854 |
| İY 1.5 | 1 | 0.3991 | 0.5427 | 0.2166 | 0.3508 |
| İY KG | 1 | 0.2199 | 0.3032 | 0.0780 | 0.1368 |
| İY/MS | 1 | 1.4081 | 1.7068 | 0.6690 | 0.7931 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 2.5 | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6255 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5321 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 1 | 0.0% | 0.3719 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3409 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4046 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2233 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4276 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4574 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5203 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4390 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 1 | 0.0% | 0.6790 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4266 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6427 |
| MS | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4273 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 1 | 0.0% | 0.3058 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 1 | 0.0% | 0.2439 |
| İY | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.3733 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4188 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2615 |
| İY/MS | deneysel | Hayır | 3–5 | 1 | 0.0% | 0.2601 |

## Gerçek Nesine oranı ≥ 1.25: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 2.5 | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| 2.5 | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| 2.5 | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| 2.5 | İlk Motor | 1 | 1 | 0 | 100.0% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| 2.5 & KG | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| 2.5 & KG | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| 2.5 & KG | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| 2.5 & KG | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| 2Y | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| 2Y | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| 2Y | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| 2Y | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| 2Y KG | Meta | 1 | 1 | 0 | 100.0% | 100.0% |
| 2Y KG | Temel motor | 1 | 1 | 0 | 100.0% | 100.0% |
| 2Y KG | Nesine | 1 | 1 | 0 | 100.0% | 100.0% |
| 2Y KG | İlk Motor | 1 | 1 | 0 | 100.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 1 | 1 | 0 | 100.0% | 100.0% |
| 3.5 | Meta | 1 | 1 | 0 | 100.0% | 100.0% |
| 3.5 | Temel motor | 1 | 1 | 0 | 100.0% | 100.0% |
| 3.5 | Nesine | 1 | 1 | 0 | 100.0% | 100.0% |
| 3.5 | İlk Motor | 1 | 1 | 0 | 100.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 1 | 1 | 0 | 100.0% | 100.0% |
| 4.5 | Meta | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Nesine | 0 | 0 | 0 | — | 0.0% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 1 | 1 | 0 | 100.0% | 100.0% |
| Dep 1.5 | Temel motor | 1 | 1 | 0 | 100.0% | 100.0% |
| Dep 1.5 | Nesine | 1 | 1 | 0 | 100.0% | 100.0% |
| En Çok Gol Yarı | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| En Çok Gol Yarı | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| En Çok Gol Yarı | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| Ev 1.5 | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| Ev 1.5 | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| Ev 1.5 | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| Gol Aralığı | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| Gol Aralığı | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| Gol Aralığı | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| Hnd(+1) | Meta | 0 | 0 | 0 | — | 0.0% |
| Hnd(+1) | Temel motor | 0 | 0 | 0 | — | 0.0% |
| Hnd(+1) | Nesine | 0 | 0 | 0 | — | 0.0% |
| Hnd(-1) | Meta | 1 | 1 | 0 | 100.0% | 100.0% |
| Hnd(-1) | Temel motor | 1 | 1 | 0 | 100.0% | 100.0% |
| Hnd(-1) | Nesine | 1 | 1 | 0 | 100.0% | 100.0% |
| KG | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| KG | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| KG | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| KG | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |
| KG | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| MS | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| MS | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| MS | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| MS | İlk Motor | 1 | 1 | 0 | 100.0% | 100.0% |
| MS | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| MS & 2.5 | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| MS & 2.5 | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| MS & 2.5 | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| MS & 2.5 | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| MS & KG | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| MS & KG | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| MS & KG | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| İY 1.5 | Meta | 1 | 1 | 0 | 100.0% | 100.0% |
| İY 1.5 | Temel motor | 1 | 1 | 0 | 100.0% | 100.0% |
| İY 1.5 | Nesine | 1 | 1 | 0 | 100.0% | 100.0% |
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
