# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 467 tekil maç-pazar kaydı · 287 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 10 | meta | 0.5859 | 0.3946 | 0.1878 | — |
| 1.5 | yetersiz_ornek | Hayır | 10 | motor | 0.5859 | 0.3946 | 0.1878 | — |
| 1.5 | yetersiz_ornek | Hayır | 10 | nesine | 0.6030 | 0.4003 | 0.2544 | — |
| 2.5 | deneysel | Hayır | 20 | meta | 0.5968 | 0.4081 | 0.0828 | — |
| 2.5 | deneysel | Hayır | 20 | motor | 0.5969 | 0.4082 | 0.0831 | — |
| 2.5 | deneysel | Hayır | 20 | nesine | 0.5786 | 0.3941 | 0.1273 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 17 | meta | 1.1626 | 0.6426 | 0.1244 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 17 | motor | 1.1626 | 0.6426 | 0.1244 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 17 | nesine | 1.1828 | 0.6523 | 0.1205 | — |
| 2Y | yetersiz_ornek | Hayır | 20 | meta | 1.0203 | 0.6015 | 0.0834 | — |
| 2Y | yetersiz_ornek | Hayır | 20 | motor | 1.0203 | 0.6015 | 0.0834 | — |
| 2Y | yetersiz_ornek | Hayır | 20 | nesine | 1.0205 | 0.5984 | 0.1575 | — |
| 2Y KG | yetersiz_ornek | Hayır | 14 | meta | 0.5004 | 0.3134 | 0.2176 | — |
| 2Y KG | yetersiz_ornek | Hayır | 14 | motor | 0.5004 | 0.3134 | 0.2176 | — |
| 2Y KG | yetersiz_ornek | Hayır | 14 | nesine | 0.4928 | 0.2950 | 0.2341 | — |
| 3.5 | yetersiz_ornek | Hayır | 13 | meta | 0.5801 | 0.3941 | 0.1218 | — |
| 3.5 | yetersiz_ornek | Hayır | 13 | motor | 0.5801 | 0.3941 | 0.1218 | — |
| 3.5 | yetersiz_ornek | Hayır | 13 | nesine | 0.5669 | 0.3907 | 0.1015 | — |
| 4.5 | yetersiz_ornek | Hayır | 6 | meta | 0.9357 | 0.7184 | 0.3969 | — |
| 4.5 | yetersiz_ornek | Hayır | 6 | motor | 0.9357 | 0.7184 | 0.3969 | — |
| 4.5 | yetersiz_ornek | Hayır | 6 | nesine | 1.2125 | 0.8893 | 0.4964 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 10 | meta | 0.6067 | 0.4168 | 0.2030 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 10 | motor | 0.6067 | 0.4168 | 0.2030 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 10 | nesine | 0.5876 | 0.3999 | 0.1762 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 17 | meta | 1.0006 | 0.6035 | 0.1339 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 17 | motor | 1.0006 | 0.6035 | 0.1339 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 17 | nesine | 0.9839 | 0.5945 | 0.0660 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 17 | meta | 0.5301 | 0.3434 | 0.2560 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 17 | motor | 0.5301 | 0.3434 | 0.2560 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 17 | nesine | 0.4895 | 0.3095 | 0.2460 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 17 | meta | 1.1372 | 0.6469 | 0.0558 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 17 | motor | 1.1372 | 0.6469 | 0.0558 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 17 | nesine | 1.1370 | 0.6485 | 0.2525 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 11 | meta | 0.9896 | 0.5850 | 0.2499 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 11 | motor | 0.9896 | 0.5850 | 0.2499 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 11 | nesine | 1.0166 | 0.5913 | 0.3006 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 14 | meta | 0.8580 | 0.5030 | 0.2142 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 14 | motor | 0.8580 | 0.5030 | 0.2142 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 14 | nesine | 0.8498 | 0.4911 | 0.3285 | — |
| KG | yetersiz_ornek | Hayır | 20 | meta | 0.6840 | 0.4905 | 0.1407 | — |
| KG | yetersiz_ornek | Hayır | 20 | motor | 0.6840 | 0.4905 | 0.1407 | — |
| KG | yetersiz_ornek | Hayır | 20 | nesine | 0.6977 | 0.5028 | 0.0567 | — |
| MS | deneysel | Hayır | 13 | meta | 1.1146 | 0.6953 | 0.3750 | — |
| MS | deneysel | Hayır | 13 | motor | 1.1135 | 0.6945 | 0.3745 | — |
| MS | deneysel | Hayır | 13 | nesine | 1.1457 | 0.7223 | 0.3577 | — |
| MS | deneysel | Evet | 6 | meta | 1.0591 | 0.6375 | 0.2814 | — |
| MS | deneysel | Evet | 6 | motor | 1.0592 | 0.6370 | 0.4530 | — |
| MS | deneysel | Evet | 6 | nesine | 1.0465 | 0.6284 | 0.4512 | — |
| MS | deneysel | Evet | 6 | pro | 1.0686 | 0.6502 | 0.2415 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 12 | meta | 1.6410 | 0.7253 | 0.0653 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 12 | motor | 1.6410 | 0.7253 | 0.0653 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 12 | nesine | 1.6489 | 0.7169 | 0.2013 | — |
| MS & KG | yetersiz_ornek | Hayır | 17 | meta | 1.6578 | 0.8035 | 0.0345 | — |
| MS & KG | yetersiz_ornek | Hayır | 17 | motor | 1.6578 | 0.8035 | 0.0345 | — |
| MS & KG | yetersiz_ornek | Hayır | 17 | nesine | 1.9059 | 0.8349 | 0.0919 | — |
| İY | deneysel | Hayır | 5 | meta | 1.1981 | 0.7276 | 0.3429 | — |
| İY | deneysel | Hayır | 5 | motor | 1.1984 | 0.7278 | 0.3429 | — |
| İY | deneysel | Hayır | 5 | nesine | 1.2230 | 0.7424 | 0.2185 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 13 | meta | 0.6915 | 0.4976 | 0.1395 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 13 | motor | 0.6915 | 0.4976 | 0.1395 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 13 | nesine | 0.7155 | 0.5180 | 0.1937 | — |
| İY KG | yetersiz_ornek | Hayır | 10 | meta | 0.6029 | 0.4147 | 0.0620 | — |
| İY KG | yetersiz_ornek | Hayır | 10 | motor | 0.6029 | 0.4147 | 0.0620 | — |
| İY KG | yetersiz_ornek | Hayır | 10 | nesine | 0.6815 | 0.4641 | 0.2119 | — |
| İY/MS | deneysel | Hayır | 5 | meta | 1.9378 | 0.8637 | 0.2565 | — |
| İY/MS | deneysel | Hayır | 5 | motor | 1.9363 | 0.8627 | 0.2546 | — |
| İY/MS | deneysel | Hayır | 5 | nesine | 1.8877 | 0.8581 | 0.2715 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 6 | 0.4662 | 0.4611 | 0.2870 | 0.2817 |
| 2.5 | 10 | 0.6754 | 0.6359 | 0.4816 | 0.4436 |
| 2.5 & KG | 10 | 1.3037 | 1.2200 | 0.6788 | 0.6628 |
| 2Y | 10 | 1.0751 | 1.0985 | 0.6720 | 0.6704 |
| 2Y KG | 7 | 0.5431 | 0.4919 | 0.3373 | 0.3082 |
| 3.5 | 7 | 0.6586 | 0.6021 | 0.4265 | 0.4145 |
| 4.5 | 3 | 0.5135 | 0.6727 | 0.3541 | 0.4720 |
| KG | 10 | 0.6745 | 0.6437 | 0.4810 | 0.4509 |
| MS | 10 | 1.0986 | 1.1182 | 0.6844 | 0.6868 |
| MS & 2.5 | 7 | 1.5801 | 1.6289 | 0.7844 | 0.7789 |
| İY | 4 | 1.2065 | 1.2677 | 0.7688 | 0.7732 |
| İY 1.5 | 6 | 0.8619 | 0.8342 | 0.6429 | 0.6340 |
| İY KG | 4 | 0.5814 | 0.5460 | 0.3893 | 0.3629 |
| İY/MS | 4 | 1.7313 | 1.8589 | 0.8158 | 0.8423 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 83.3% | 0.2024 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3481 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 0.0% | 0.5939 |
| 2.5 | deneysel | Hayır | 1–1.25 | 4 | 100.0% | 0.2885 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1442 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 12 | 66.7% | 0.0684 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0155 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0487 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 11 | 54.5% | 0.1172 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.2308 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2562 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4050 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 3 | 33.3% | 0.1785 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 11 | 45.5% | 0.0712 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0375 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1957 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 4 | 75.0% | 0.0075 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.1221 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3557 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6027 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2640 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0135 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 66.7% | 0.0990 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 3 | 100.0% | 0.4763 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 8 | 62.5% | 0.1616 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 9 | 44.4% | 0.1094 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.1025 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3649 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 100.0% | 0.4009 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 3 | 66.7% | 0.1551 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 11 | 54.5% | 0.0775 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 5 | 20.0% | 0.2305 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 1 | 100.0% | 0.6491 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 2 | 0.0% | 0.6815 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2666 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 3 | 66.7% | 0.1841 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 4 | 50.0% | 0.1998 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 100.0% | 0.4256 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4748 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 66.7% | 0.2900 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.1432 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 13 | 61.5% | 0.1605 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.0880 |
| MS | deneysel | Hayır | 1–1.25 | 2 | 100.0% | 0.2820 |
| MS | deneysel | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6651 |
| MS | deneysel | Hayır | 1.3–1.5 | 2 | 0.0% | 0.6201 |
| MS | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0437 |
| MS | deneysel | Hayır | 1.8–2.2 | 6 | 0.0% | 0.4156 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2722 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4412 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 100.0% | 0.6221 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 6 | 16.7% | 0.1562 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 3 | 33.3% | 0.0818 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 66.7% | 0.5758 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 6 | 16.7% | 0.0782 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 6 | 16.7% | 0.2913 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 2 | 50.0% | 0.3690 |
| İY | deneysel | Hayır | 1.8–2.2 | 4 | 25.0% | 0.2709 |
| İY | deneysel | Hayır | 2.2–3 | 1 | 100.0% | 0.6308 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 3 | 33.3% | 0.5488 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3709 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.3493 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0420 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 10 | 70.0% | 0.0620 |
| İY/MS | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.2735 |
| İY/MS | deneysel | Hayır | 3–5 | 4 | 0.0% | 0.2522 |

## Gerçek Nesine oranı ≥ 1.25: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 4 | 2 | 2 | 50.0% | 40.0% |
| 1.5 | Temel motor | 4 | 2 | 2 | 50.0% | 40.0% |
| 1.5 | Nesine | 4 | 2 | 2 | 50.0% | 40.0% |
| 1.5 | İlk Motor | 2 | 1 | 1 | 50.0% | 33.3% |
| 1.5 | Temel motor (aynı maçlar) | 2 | 1 | 1 | 50.0% | 33.3% |
| 2.5 | Meta | 16 | 10 | 6 | 62.5% | 80.0% |
| 2.5 | Temel motor | 16 | 10 | 6 | 62.5% | 80.0% |
| 2.5 | Nesine | 16 | 10 | 6 | 62.5% | 80.0% |
| 2.5 | İlk Motor | 9 | 5 | 4 | 55.6% | 90.0% |
| 2.5 | Temel motor (aynı maçlar) | 9 | 6 | 3 | 66.7% | 90.0% |
| 2.5 & KG | Meta | 17 | 9 | 8 | 52.9% | 100.0% |
| 2.5 & KG | Temel motor | 17 | 9 | 8 | 52.9% | 100.0% |
| 2.5 & KG | Nesine | 17 | 8 | 9 | 47.1% | 100.0% |
| 2.5 & KG | İlk Motor | 10 | 5 | 5 | 50.0% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 10 | 6 | 4 | 60.0% | 100.0% |
| 2Y | Meta | 19 | 9 | 10 | 47.4% | 95.0% |
| 2Y | Temel motor | 19 | 9 | 10 | 47.4% | 95.0% |
| 2Y | Nesine | 19 | 8 | 11 | 42.1% | 95.0% |
| 2Y | İlk Motor | 10 | 2 | 8 | 20.0% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 10 | 3 | 7 | 30.0% | 100.0% |
| 2Y KG | Meta | 2 | 2 | 0 | 100.0% | 14.3% |
| 2Y KG | Temel motor | 2 | 2 | 0 | 100.0% | 14.3% |
| 2Y KG | Nesine | 2 | 2 | 0 | 100.0% | 14.3% |
| 2Y KG | İlk Motor | 2 | 2 | 0 | 100.0% | 28.6% |
| 2Y KG | Temel motor (aynı maçlar) | 2 | 2 | 0 | 100.0% | 28.6% |
| 3.5 | Meta | 9 | 6 | 3 | 66.7% | 69.2% |
| 3.5 | Temel motor | 9 | 6 | 3 | 66.7% | 69.2% |
| 3.5 | Nesine | 9 | 6 | 3 | 66.7% | 69.2% |
| 3.5 | İlk Motor | 4 | 4 | 0 | 100.0% | 57.1% |
| 3.5 | Temel motor (aynı maçlar) | 4 | 3 | 1 | 75.0% | 57.1% |
| 4.5 | Meta | 1 | 0 | 1 | 0.0% | 16.7% |
| 4.5 | Temel motor | 1 | 0 | 1 | 0.0% | 16.7% |
| 4.5 | Nesine | 1 | 0 | 1 | 0.0% | 16.7% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 9 | 7 | 2 | 77.8% | 90.0% |
| Dep 1.5 | Temel motor | 9 | 7 | 2 | 77.8% | 90.0% |
| Dep 1.5 | Nesine | 9 | 7 | 2 | 77.8% | 90.0% |
| En Çok Gol Yarı | Meta | 17 | 9 | 8 | 52.9% | 100.0% |
| En Çok Gol Yarı | Temel motor | 17 | 9 | 8 | 52.9% | 100.0% |
| En Çok Gol Yarı | Nesine | 17 | 9 | 8 | 52.9% | 100.0% |
| Ev 1.5 | Meta | 12 | 11 | 1 | 91.7% | 70.6% |
| Ev 1.5 | Temel motor | 12 | 11 | 1 | 91.7% | 70.6% |
| Ev 1.5 | Nesine | 12 | 11 | 1 | 91.7% | 70.6% |
| Gol Aralığı | Meta | 17 | 8 | 9 | 47.1% | 100.0% |
| Gol Aralığı | Temel motor | 17 | 8 | 9 | 47.1% | 100.0% |
| Gol Aralığı | Nesine | 17 | 8 | 9 | 47.1% | 100.0% |
| Hnd(+1) | Meta | 9 | 7 | 2 | 77.8% | 81.8% |
| Hnd(+1) | Temel motor | 9 | 7 | 2 | 77.8% | 81.8% |
| Hnd(+1) | Nesine | 9 | 7 | 2 | 77.8% | 81.8% |
| Hnd(-1) | Meta | 10 | 8 | 2 | 80.0% | 71.4% |
| Hnd(-1) | Temel motor | 10 | 8 | 2 | 80.0% | 71.4% |
| Hnd(-1) | Nesine | 10 | 8 | 2 | 80.0% | 71.4% |
| KG | Meta | 18 | 11 | 7 | 61.1% | 90.0% |
| KG | Temel motor | 18 | 11 | 7 | 61.1% | 90.0% |
| KG | Nesine | 18 | 10 | 8 | 55.6% | 90.0% |
| KG | İlk Motor | 9 | 5 | 4 | 55.6% | 90.0% |
| KG | Temel motor (aynı maçlar) | 9 | 6 | 3 | 66.7% | 90.0% |
| MS | Meta | 17 | 3 | 14 | 17.6% | 89.5% |
| MS | Temel motor | 17 | 3 | 14 | 17.6% | 89.5% |
| MS | Nesine | 17 | 3 | 14 | 17.6% | 89.5% |
| MS | İlk Motor | 10 | 5 | 5 | 50.0% | 100.0% |
| MS | Temel motor (aynı maçlar) | 10 | 3 | 7 | 30.0% | 100.0% |
| MS | Pro | 6 | 3 | 3 | 50.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 6 | 2 | 4 | 33.3% | 100.0% |
| MS & 2.5 | Meta | 11 | 4 | 7 | 36.4% | 91.7% |
| MS & 2.5 | Temel motor | 11 | 4 | 7 | 36.4% | 91.7% |
| MS & 2.5 | Nesine | 11 | 4 | 7 | 36.4% | 91.7% |
| MS & 2.5 | İlk Motor | 7 | 2 | 5 | 28.6% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 7 | 2 | 5 | 28.6% | 100.0% |
| MS & KG | Meta | 17 | 5 | 12 | 29.4% | 100.0% |
| MS & KG | Temel motor | 17 | 5 | 12 | 29.4% | 100.0% |
| MS & KG | Nesine | 17 | 5 | 12 | 29.4% | 100.0% |
| İY | Meta | 5 | 2 | 3 | 40.0% | 100.0% |
| İY | Temel motor | 5 | 2 | 3 | 40.0% | 100.0% |
| İY | Nesine | 5 | 1 | 4 | 20.0% | 100.0% |
| İY | İlk Motor | 4 | 0 | 4 | 0.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 4 | 1 | 3 | 25.0% | 100.0% |
| İY 1.5 | Meta | 10 | 6 | 4 | 60.0% | 76.9% |
| İY 1.5 | Temel motor | 10 | 6 | 4 | 60.0% | 76.9% |
| İY 1.5 | Nesine | 10 | 6 | 4 | 60.0% | 76.9% |
| İY 1.5 | İlk Motor | 4 | 3 | 1 | 75.0% | 66.7% |
| İY 1.5 | Temel motor (aynı maçlar) | 4 | 2 | 2 | 50.0% | 66.7% |
| İY KG | Meta | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Nesine | 0 | 0 | 0 | — | 0.0% |
| İY KG | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| İY/MS | Meta | 5 | 0 | 5 | 0.0% | 100.0% |
| İY/MS | Temel motor | 5 | 0 | 5 | 0.0% | 100.0% |
| İY/MS | Nesine | 5 | 0 | 5 | 0.0% | 100.0% |
| İY/MS | İlk Motor | 4 | 1 | 3 | 25.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 4 | 0 | 4 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, 1,25+ ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
