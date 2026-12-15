# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 461 tekil maç-pazar kaydı · 43 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 2.5 | deneysel | Hayır | 3 | meta | 0.6128 | 0.4237 | 0.0227 | — |
| 2.5 | deneysel | Hayır | 3 | motor | 0.6128 | 0.4236 | 0.0230 | — |
| 2.5 | deneysel | Hayır | 3 | nesine | 0.5979 | 0.4122 | 0.1859 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 2 | meta | 1.0009 | 0.5889 | 0.0217 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 2 | motor | 1.0009 | 0.5889 | 0.0217 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 2 | nesine | 0.9670 | 0.5919 | 0.0639 | — |
| 2Y | yetersiz_ornek | Hayır | 3 | meta | 0.8444 | 0.4884 | 0.4534 | — |
| 2Y | yetersiz_ornek | Hayır | 3 | motor | 0.8444 | 0.4884 | 0.4534 | — |
| 2Y | yetersiz_ornek | Hayır | 3 | nesine | 0.8226 | 0.4738 | 0.4409 | — |
| 2Y KG | yetersiz_ornek | Hayır | 2 | meta | 0.3968 | 0.2148 | 0.3274 | — |
| 2Y KG | yetersiz_ornek | Hayır | 2 | motor | 0.3968 | 0.2148 | 0.3274 | — |
| 2Y KG | yetersiz_ornek | Hayır | 2 | nesine | 0.2967 | 0.1331 | 0.2561 | — |
| 3.5 | yetersiz_ornek | Hayır | 2 | meta | 0.6252 | 0.4331 | 0.0572 | — |
| 3.5 | yetersiz_ornek | Hayır | 2 | motor | 0.6252 | 0.4331 | 0.0572 | — |
| 3.5 | yetersiz_ornek | Hayır | 2 | nesine | 0.6324 | 0.4417 | 0.4603 | — |
| 4.5 | yetersiz_ornek | Hayır | 2 | meta | 0.7405 | 0.5500 | 0.2420 | — |
| 4.5 | yetersiz_ornek | Hayır | 2 | motor | 0.7405 | 0.5500 | 0.2420 | — |
| 4.5 | yetersiz_ornek | Hayır | 2 | nesine | 0.9345 | 0.6946 | 0.3531 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 2 | meta | 0.4323 | 0.2526 | 0.3458 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 2 | motor | 0.4323 | 0.2526 | 0.3458 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 2 | nesine | 0.3818 | 0.2137 | 0.3092 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 2 | meta | 1.1994 | 0.7606 | 0.4681 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 2 | motor | 1.1994 | 0.7606 | 0.4681 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 2 | nesine | 1.1970 | 0.7675 | 0.4849 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 3 | meta | 0.4964 | 0.3143 | 0.3816 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 3 | motor | 0.4964 | 0.3143 | 0.3816 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 3 | nesine | 0.4128 | 0.2490 | 0.3226 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 2 | meta | 1.8837 | 1.0073 | 0.4221 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 2 | motor | 1.8837 | 1.0073 | 0.4221 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 2 | nesine | 1.9817 | 1.0486 | 0.4456 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 2 | meta | 1.2251 | 0.7736 | 0.5915 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 2 | motor | 1.2251 | 0.7736 | 0.5915 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 2 | nesine | 1.3209 | 0.8283 | 0.6081 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 2 | meta | 0.5584 | 0.2757 | 0.4279 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 2 | motor | 0.5584 | 0.2757 | 0.4279 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 2 | nesine | 0.4286 | 0.1828 | 0.3486 | — |
| KG | yetersiz_ornek | Hayır | 3 | meta | 0.7707 | 0.5746 | 0.2495 | — |
| KG | yetersiz_ornek | Hayır | 3 | motor | 0.7707 | 0.5746 | 0.2495 | — |
| KG | yetersiz_ornek | Hayır | 3 | nesine | 0.8289 | 0.6282 | 0.2785 | — |
| MS | deneysel | Hayır | 3 | meta | 0.8728 | 0.5144 | 0.3772 | — |
| MS | deneysel | Hayır | 3 | motor | 0.8724 | 0.5141 | 0.3769 | — |
| MS | deneysel | Hayır | 3 | nesine | 0.8391 | 0.4977 | 0.3535 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 2 | meta | 1.4664 | 0.6275 | 0.3735 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 2 | motor | 1.4664 | 0.6275 | 0.3735 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 2 | nesine | 1.4119 | 0.6014 | 0.3469 | — |
| MS & KG | yetersiz_ornek | Hayır | 2 | meta | 1.5035 | 0.7314 | 0.4331 | — |
| MS & KG | yetersiz_ornek | Hayır | 2 | motor | 1.5035 | 0.7314 | 0.4331 | — |
| MS & KG | yetersiz_ornek | Hayır | 2 | nesine | 2.0715 | 0.9997 | 0.3172 | — |
| İY | deneysel | Hayır | 1 | meta | 1.2848 | 0.7850 | 0.3733 | — |
| İY | deneysel | Hayır | 1 | motor | 1.2854 | 0.7854 | 0.3734 | — |
| İY | deneysel | Hayır | 1 | nesine | 1.2943 | 0.7925 | 0.3957 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 2 | meta | 0.6514 | 0.4589 | 0.0568 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 2 | motor | 0.6514 | 0.4589 | 0.0568 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 2 | nesine | 0.6386 | 0.4471 | 0.4657 | — |
| İY KG | yetersiz_ornek | Hayır | 2 | meta | 0.8576 | 0.6405 | 0.2474 | — |
| İY KG | yetersiz_ornek | Hayır | 2 | motor | 0.8576 | 0.6405 | 0.2474 | — |
| İY KG | yetersiz_ornek | Hayır | 2 | nesine | 1.1179 | 0.7880 | 0.3498 | — |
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
| 2.5 | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3041 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.1180 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0217 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3952 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 100.0% | 0.5931 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 1 | 0.0% | 0.3719 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.3139 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3409 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0572 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.2420 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2640 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4276 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4788 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4574 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2583 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3661 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5203 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 2 | 0.0% | 0.4221 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 1 | 0.0% | 0.6790 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.5040 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4279 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2495 |
| MS | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.2746 |
| MS | deneysel | Hayır | 1.8–2.2 | 2 | 0.0% | 0.4285 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4412 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 1 | 0.0% | 0.3058 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 1 | 0.0% | 0.2439 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 1 | 100.0% | 0.6223 |
| İY | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.3733 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4188 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5324 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.2474 |
| İY/MS | deneysel | Hayır | 3–5 | 1 | 0.0% | 0.2601 |

## Gerçek Nesine oranı ≥ 1.25: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 2.5 | Meta | 2 | 1 | 1 | 50.0% | 66.7% |
| 2.5 | Temel motor | 2 | 1 | 1 | 50.0% | 66.7% |
| 2.5 | Nesine | 2 | 1 | 1 | 50.0% | 66.7% |
| 2.5 | İlk Motor | 1 | 1 | 0 | 100.0% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| 2.5 & KG | Meta | 2 | 1 | 1 | 50.0% | 100.0% |
| 2.5 & KG | Temel motor | 2 | 1 | 1 | 50.0% | 100.0% |
| 2.5 & KG | Nesine | 2 | 1 | 1 | 50.0% | 100.0% |
| 2.5 & KG | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| 2Y | Meta | 3 | 2 | 1 | 66.7% | 100.0% |
| 2Y | Temel motor | 3 | 2 | 1 | 66.7% | 100.0% |
| 2Y | Nesine | 3 | 2 | 1 | 66.7% | 100.0% |
| 2Y | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| 2Y KG | Meta | 1 | 1 | 0 | 100.0% | 50.0% |
| 2Y KG | Temel motor | 1 | 1 | 0 | 100.0% | 50.0% |
| 2Y KG | Nesine | 1 | 1 | 0 | 100.0% | 50.0% |
| 2Y KG | İlk Motor | 1 | 1 | 0 | 100.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 1 | 1 | 0 | 100.0% | 100.0% |
| 3.5 | Meta | 2 | 1 | 1 | 50.0% | 100.0% |
| 3.5 | Temel motor | 2 | 1 | 1 | 50.0% | 100.0% |
| 3.5 | Nesine | 2 | 1 | 1 | 50.0% | 100.0% |
| 3.5 | İlk Motor | 1 | 1 | 0 | 100.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 1 | 1 | 0 | 100.0% | 100.0% |
| 4.5 | Meta | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Nesine | 0 | 0 | 0 | — | 0.0% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 1 | 1 | 0 | 100.0% | 50.0% |
| Dep 1.5 | Temel motor | 1 | 1 | 0 | 100.0% | 50.0% |
| Dep 1.5 | Nesine | 1 | 1 | 0 | 100.0% | 50.0% |
| En Çok Gol Yarı | Meta | 2 | 0 | 2 | 0.0% | 100.0% |
| En Çok Gol Yarı | Temel motor | 2 | 0 | 2 | 0.0% | 100.0% |
| En Çok Gol Yarı | Nesine | 2 | 0 | 2 | 0.0% | 100.0% |
| Ev 1.5 | Meta | 2 | 1 | 1 | 50.0% | 66.7% |
| Ev 1.5 | Temel motor | 2 | 1 | 1 | 50.0% | 66.7% |
| Ev 1.5 | Nesine | 2 | 1 | 1 | 50.0% | 66.7% |
| Gol Aralığı | Meta | 2 | 0 | 2 | 0.0% | 100.0% |
| Gol Aralığı | Temel motor | 2 | 0 | 2 | 0.0% | 100.0% |
| Gol Aralığı | Nesine | 2 | 0 | 2 | 0.0% | 100.0% |
| Hnd(+1) | Meta | 1 | 1 | 0 | 100.0% | 50.0% |
| Hnd(+1) | Temel motor | 1 | 1 | 0 | 100.0% | 50.0% |
| Hnd(+1) | Nesine | 1 | 1 | 0 | 100.0% | 50.0% |
| Hnd(-1) | Meta | 2 | 2 | 0 | 100.0% | 100.0% |
| Hnd(-1) | Temel motor | 2 | 2 | 0 | 100.0% | 100.0% |
| Hnd(-1) | Nesine | 2 | 2 | 0 | 100.0% | 100.0% |
| KG | Meta | 3 | 1 | 2 | 33.3% | 100.0% |
| KG | Temel motor | 3 | 1 | 2 | 33.3% | 100.0% |
| KG | Nesine | 3 | 1 | 2 | 33.3% | 100.0% |
| KG | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |
| KG | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| MS | Meta | 2 | 0 | 2 | 0.0% | 66.7% |
| MS | Temel motor | 2 | 0 | 2 | 0.0% | 66.7% |
| MS | Nesine | 2 | 0 | 2 | 0.0% | 66.7% |
| MS | İlk Motor | 1 | 1 | 0 | 100.0% | 100.0% |
| MS | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| MS & 2.5 | Meta | 2 | 1 | 1 | 50.0% | 100.0% |
| MS & 2.5 | Temel motor | 2 | 1 | 1 | 50.0% | 100.0% |
| MS & 2.5 | Nesine | 2 | 1 | 1 | 50.0% | 100.0% |
| MS & 2.5 | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| MS & KG | Meta | 2 | 1 | 1 | 50.0% | 100.0% |
| MS & KG | Temel motor | 2 | 1 | 1 | 50.0% | 100.0% |
| MS & KG | Nesine | 2 | 0 | 2 | 0.0% | 100.0% |
| İY | Meta | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Temel motor | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Nesine | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 1 | 0 | 1 | 0.0% | 100.0% |
| İY 1.5 | Meta | 2 | 1 | 1 | 50.0% | 100.0% |
| İY 1.5 | Temel motor | 2 | 1 | 1 | 50.0% | 100.0% |
| İY 1.5 | Nesine | 2 | 1 | 1 | 50.0% | 100.0% |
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
