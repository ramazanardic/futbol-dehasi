# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 2395 tekil maç-pazar kaydı · 1492 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 35 | meta | 0.6852 | 0.4844 | 0.1803 | — |
| 1.5 | yetersiz_ornek | Hayır | 35 | motor | 0.6852 | 0.4844 | 0.1803 | — |
| 1.5 | yetersiz_ornek | Hayır | 35 | nesine | 0.7717 | 0.5303 | 0.1748 | — |
| 2.5 | deneysel | Hayır | 104 | meta | 0.7029 | 0.5094 | 0.1077 | — |
| 2.5 | deneysel | Hayır | 104 | motor | 0.7029 | 0.5093 | 0.1077 | — |
| 2.5 | deneysel | Hayır | 104 | nesine | 0.7234 | 0.5257 | 0.1423 | — |
| 2.5 & KG | deneysel | Hayır | 1 | meta | 1.4813 | 0.9476 | 0.5707 | — |
| 2.5 & KG | deneysel | Hayır | 1 | motor | 1.4787 | 0.9473 | 0.5713 | — |
| 2.5 & KG | deneysel | Hayır | 1 | nesine | 1.7264 | 1.1504 | 0.6796 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 43 | meta | 1.0199 | 0.6075 | 0.2007 | — |
| 2Y | deneysel | Hayır | 43 | motor | 1.0203 | 0.6076 | 0.2007 | — |
| 2Y | deneysel | Hayır | 43 | nesine | 1.0402 | 0.6104 | 0.1376 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 38 | meta | 0.5032 | 0.3202 | 0.0910 | — |
| 2Y KG | deneysel | Hayır | 38 | motor | 0.5035 | 0.3205 | 0.0915 | — |
| 2Y KG | deneysel | Hayır | 38 | nesine | 0.4934 | 0.3109 | 0.0985 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 1 | meta | 0.8575 | 0.6631 | 0.5758 | — |
| 3.5 | deneysel | Hayır | 1 | motor | 0.8566 | 0.6621 | 0.5754 | — |
| 3.5 | deneysel | Hayır | 1 | nesine | 0.8648 | 0.6702 | 0.5789 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 36 | meta | 0.6201 | 0.4279 | 0.1328 | — |
| 4.5 | yetersiz_ornek | Hayır | 36 | motor | 0.6201 | 0.4279 | 0.1328 | — |
| 4.5 | yetersiz_ornek | Hayır | 36 | nesine | 0.6817 | 0.4638 | 0.2013 | — |
| Dep 1.5 | deneysel | Hayır | 1 | meta | 0.3942 | 0.2123 | 0.3258 | — |
| Dep 1.5 | deneysel | Hayır | 1 | motor | 0.3936 | 0.2118 | 0.3254 | — |
| Dep 1.5 | deneysel | Hayır | 1 | nesine | 0.2875 | 0.1248 | 0.2498 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 1 | meta | 0.9234 | 0.5463 | 0.6028 | — |
| En Çok Gol Yarı | deneysel | Hayır | 1 | motor | 0.9237 | 0.5465 | 0.6030 | — |
| En Çok Gol Yarı | deneysel | Hayır | 1 | nesine | 0.9076 | 0.5379 | 0.5965 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 30 | meta | 0.5996 | 0.4114 | 0.2428 | — |
| Ev 1.5 | deneysel | Hayır | 30 | motor | 0.5997 | 0.4115 | 0.2427 | — |
| Ev 1.5 | deneysel | Hayır | 30 | nesine | 0.5764 | 0.3944 | 0.1419 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 1 | meta | 0.8290 | 0.5285 | 0.4470 | — |
| Gol Aralığı | deneysel | Hayır | 1 | motor | 0.8256 | 0.5278 | 0.4486 | — |
| Gol Aralığı | deneysel | Hayır | 1 | nesine | 0.8271 | 0.5616 | 0.4908 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 5 | meta | 1.2821 | 0.8035 | 0.2760 | — |
| Hnd(-1) | deneysel | Hayır | 5 | motor | 1.2815 | 0.8031 | 0.2757 | — |
| Hnd(-1) | deneysel | Hayır | 5 | nesine | 1.4376 | 0.9029 | 0.3687 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 41 | meta | 0.7008 | 0.5072 | 0.0655 | — |
| KG | deneysel | Hayır | 41 | motor | 0.7008 | 0.5073 | 0.0655 | — |
| KG | deneysel | Hayır | 41 | nesine | 0.7194 | 0.5242 | 0.0825 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 102 | meta | 1.0035 | 0.6094 | 0.1065 | — |
| MS | deneysel | Hayır | 102 | motor | 1.0031 | 0.6092 | 0.1123 | — |
| MS | deneysel | Hayır | 102 | nesine | 1.0186 | 0.6220 | 0.1458 | — |
| MS | deneysel | Evet | 7 | meta | 0.9714 | 0.5746 | 0.2926 | — |
| MS | deneysel | Evet | 7 | motor | 0.9673 | 0.5712 | 0.4369 | — |
| MS | deneysel | Evet | 7 | nesine | 0.9418 | 0.5545 | 0.4253 | — |
| MS | deneysel | Evet | 7 | pro | 0.9970 | 0.5981 | 0.2388 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 52 | meta | 1.5597 | 0.7514 | 0.1421 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 52 | motor | 1.5597 | 0.7514 | 0.1421 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 52 | nesine | 1.5781 | 0.7614 | 0.1571 | — |
| MS & KG | deneysel | Hayır | 1 | meta | 2.0232 | 0.9395 | 0.3245 | — |
| MS & KG | deneysel | Hayır | 1 | motor | 2.0249 | 0.9405 | 0.3256 | — |
| MS & KG | deneysel | Hayır | 1 | nesine | 2.2576 | 1.0071 | 0.3460 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 32 | meta | 1.0489 | 0.6432 | 0.0750 | — |
| İY | deneysel | Hayır | 32 | motor | 1.0487 | 0.6432 | 0.0751 | — |
| İY | deneysel | Hayır | 32 | nesine | 1.0541 | 0.6524 | 0.1127 | — |
| İY 1.5 | deneysel | Hayır | 36 | meta | 0.6401 | 0.4471 | 0.0967 | — |
| İY 1.5 | deneysel | Hayır | 36 | motor | 0.6402 | 0.4472 | 0.0968 | — |
| İY 1.5 | deneysel | Hayır | 36 | nesine | 0.6316 | 0.4381 | 0.1719 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 55 | meta | 0.4661 | 0.2907 | 0.0899 | — |
| İY KG | yetersiz_ornek | Hayır | 55 | motor | 0.4661 | 0.2907 | 0.0899 | — |
| İY KG | yetersiz_ornek | Hayır | 55 | nesine | 0.4628 | 0.2887 | 0.0622 | — |
| İY/MS | deneysel | Hayır | 32 | meta | 2.0308 | 0.8565 | 0.1108 | — |
| İY/MS | deneysel | Hayır | 32 | motor | 2.0307 | 0.8561 | 0.1093 | — |
| İY/MS | deneysel | Hayır | 32 | nesine | 2.0398 | 0.8682 | 0.1434 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 14 | 0.8033 | 0.7581 | 0.5477 | 0.5468 |
| 2.5 | 30 | 0.7197 | 0.6902 | 0.5232 | 0.4964 |
| 2.5 & KG | 28 | 1.2406 | 1.1879 | 0.6771 | 0.6621 |
| 2Y | 30 | 1.1153 | 1.0716 | 0.6989 | 0.6594 |
| 2Y KG | 22 | 0.5441 | 0.5253 | 0.3460 | 0.3381 |
| 3.5 | 25 | 0.6376 | 0.5928 | 0.4359 | 0.4036 |
| 4.5 | 13 | 0.7630 | 0.7025 | 0.5293 | 0.5022 |
| KG | 31 | 0.6769 | 0.6733 | 0.4848 | 0.4799 |
| MS | 27 | 1.1460 | 1.0421 | 0.7017 | 0.6385 |
| MS & 2.5 | 21 | 1.5146 | 1.4697 | 0.7519 | 0.7227 |
| İY | 15 | 1.0765 | 1.1102 | 0.6672 | 0.6882 |
| İY 1.5 | 24 | 0.6953 | 0.6790 | 0.4974 | 0.4851 |
| İY KG | 17 | 0.4779 | 0.4810 | 0.2986 | 0.3010 |
| İY/MS | 15 | 1.9581 | 1.8987 | 0.8602 | 0.8434 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 14/35 | 9/14 | 8/14 | 8/14 | 0.8033 / 0.7581 / 0.8881 | 0.5477 / 0.5468 / 0.6136 |
| 2.5 | 30/104 | 17/30 | 18/30 | 18/30 | 0.7197 / 0.6902 / 0.6973 | 0.5232 / 0.4964 / 0.5015 |
| 2.5 & KG | 28/68 | 11/28 | 14/28 | 13/28 | 1.2406 / 1.1879 / 1.1891 | 0.6771 / 0.6621 / 0.6612 |
| 2Y | 30/114 | 11/30 | 12/30 | 11/30 | 1.1153 / 1.0716 / 1.0804 | 0.6989 / 0.6594 / 0.6668 |
| 2Y KG | 22/92 | 18/22 | 18/22 | 18/22 | 0.5441 / 0.5253 / 0.5171 | 0.3460 / 0.3381 / 0.3265 |
| 3.5 | 25/73 | 18/25 | 18/25 | 18/25 | 0.6376 / 0.5928 / 0.5673 | 0.4359 / 0.4036 / 0.3842 |
| 4.5 | 13/36 | 8/13 | 8/13 | 8/13 | 0.7630 / 0.7025 / 0.8483 | 0.5293 / 0.5022 / 0.5830 |
| Dep 1.5 | 0/63 | — | — | — | — | — |
| En Çok Gol Yarı | 0/67 | — | — | — | — | — |
| Ev 1.5 | 0/84 | — | — | — | — | — |
| Gol Aralığı | 0/69 | — | — | — | — | — |
| Hnd(+1) | 0/53 | — | — | — | — | — |
| Hnd(-1) | 0/78 | — | — | — | — | — |
| KG | 31/117 | 17/31 | 19/31 | 20/31 | 0.6769 / 0.6733 / 0.6672 | 0.4848 / 0.4799 / 0.4741 |
| MS | 27/109 | 15/27 | 12/27 | 12/27 | 1.1460 / 1.0421 / 1.0611 | 0.7017 / 0.6385 / 0.6541 |
| MS & 2.5 | 21/52 | 7/21 | 8/21 | 8/21 | 1.5146 / 1.4697 / 1.4636 | 0.7519 / 0.7227 / 0.7254 |
| MS & KG | 0/68 | — | — | — | — | — |
| İY | 15/32 | 6/15 | 5/15 | 4/15 | 1.0765 / 1.1102 / 1.1271 | 0.6672 / 0.6882 / 0.7065 |
| İY 1.5 | 24/91 | 14/24 | 14/24 | 14/24 | 0.6953 / 0.6790 / 0.6906 | 0.4974 / 0.4851 / 0.4941 |
| İY KG | 17/55 | 14/17 | 14/17 | 14/17 | 0.4779 / 0.4810 / 0.4918 | 0.2986 / 0.3010 / 0.3011 |
| İY/MS | 15/32 | 4/15 | 3/15 | 3/15 | 1.9581 / 1.8987 / 1.8980 | 0.8602 / 0.8434 / 0.8577 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 14 | 9/14 | 8/14 | 8/14 |
| 2.5 | 30 | 17/30 | 18/30 | 18/30 |
| 2.5 & KG | 28 | 11/28 | 14/28 | 13/28 |
| 2Y | 30 | 11/30 | 12/30 | 11/30 |
| 2Y KG | 22 | 18/22 | 18/22 | 18/22 |
| 3.5 | 25 | 18/25 | 18/25 | 18/25 |
| 4.5 | 13 | 8/13 | 8/13 | 8/13 |
| KG | 31 | 17/31 | 19/31 | 20/31 |
| MS | 27 | 15/27 | 12/27 | 12/27 |
| MS & 2.5 | 21 | 7/21 | 8/21 | 8/21 |
| İY | 15 | 6/15 | 5/15 | 4/15 |
| İY 1.5 | 24 | 14/24 | 14/24 | 14/24 |
| İY KG | 17 | 14/17 | 14/17 | 14/17 |
| İY/MS | 15 | 4/15 | 3/15 | 3/15 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 23 | 65.2% | 0.2119 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 28.6% | 0.3054 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 16 | 68.8% | 0.1124 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2390 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 62 | 50.0% | 0.1038 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 21 | 66.7% | 0.1422 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5707 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 4 | 50.0% | 0.2552 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 7 | 85.7% | 0.3920 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.2621 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 16 | 31.2% | 0.1062 |
| 2Y | deneysel | Hayır | 2.2–3 | 4 | 0.0% | 0.3741 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 35 | 80.0% | 0.0700 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3362 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5758 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 26 | 69.2% | 0.1527 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3258 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 1 | 100.0% | 0.6028 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 5 | 100.0% | 0.2518 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1547 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 11 | 63.6% | 0.4244 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 9 | 77.8% | 0.2366 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4470 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 2 | 0.0% | 0.5441 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 2 | 0.0% | 0.4408 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 1 | 100.0% | 0.5899 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.6230 |
| KG | deneysel | Hayır | 1.25–1.3 | 3 | 33.3% | 0.2998 |
| KG | deneysel | Hayır | 1.3–1.5 | 21 | 52.4% | 0.0652 |
| KG | deneysel | Hayır | 1.5–1.8 | 16 | 68.8% | 0.1581 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 18 | 77.8% | 0.0509 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 15 | 40.0% | 0.1920 |
| MS | deneysel | Hayır | 1.5–1.8 | 30 | 50.0% | 0.1568 |
| MS | deneysel | Hayır | 1.8–2.2 | 29 | 34.5% | 0.0669 |
| MS | deneysel | Hayır | 2.2–3 | 4 | 0.0% | 0.3610 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 100.0% | 0.4305 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.4802 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.0510 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 25 | 28.0% | 0.1230 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 6 | 16.7% | 0.0819 |
| MS & KG | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3245 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0682 |
| İY | deneysel | Hayır | 1.5–1.8 | 5 | 20.0% | 0.4769 |
| İY | deneysel | Hayır | 1.8–2.2 | 21 | 38.1% | 0.0296 |
| İY | deneysel | Hayır | 2.2–3 | 4 | 50.0% | 0.1222 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 3 | 33.3% | 0.3397 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1004 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 24 | 75.0% | 0.1537 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.0818 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 53 | 83.0% | 0.0878 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 4 | 25.0% | 0.4511 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 6 | 16.7% | 0.2168 |
| İY/MS | deneysel | Hayır | 2.2–3 | 14 | 35.7% | 0.0905 |
| İY/MS | deneysel | Hayır | 3–5 | 7 | 0.0% | 0.2428 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 35 | 22 | 13 | 62.9% | 100.0% |
| 1.5 | Temel motor | 35 | 22 | 13 | 62.9% | 100.0% |
| 1.5 | Nesine | 35 | 22 | 13 | 62.9% | 100.0% |
| 1.5 | İlk Motor | 14 | 9 | 5 | 64.3% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 14 | 8 | 6 | 57.1% | 100.0% |
| 2.5 | Meta | 104 | 58 | 46 | 55.8% | 100.0% |
| 2.5 | Temel motor | 104 | 58 | 46 | 55.8% | 100.0% |
| 2.5 | Nesine | 104 | 57 | 47 | 54.8% | 100.0% |
| 2.5 | İlk Motor | 30 | 17 | 13 | 56.7% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 30 | 18 | 12 | 60.0% | 100.0% |
| 2.5 & KG | Meta | 68 | 25 | 43 | 36.8% | 100.0% |
| 2.5 & KG | Temel motor | 68 | 25 | 43 | 36.8% | 100.0% |
| 2.5 & KG | Nesine | 68 | 24 | 44 | 35.3% | 100.0% |
| 2.5 & KG | İlk Motor | 28 | 11 | 17 | 39.3% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 28 | 14 | 14 | 50.0% | 100.0% |
| 2Y | Meta | 114 | 51 | 63 | 44.7% | 100.0% |
| 2Y | Temel motor | 114 | 51 | 63 | 44.7% | 100.0% |
| 2Y | Nesine | 114 | 51 | 63 | 44.7% | 100.0% |
| 2Y | İlk Motor | 30 | 11 | 19 | 36.7% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 30 | 12 | 18 | 40.0% | 100.0% |
| 2Y KG | Meta | 92 | 73 | 19 | 79.3% | 100.0% |
| 2Y KG | Temel motor | 92 | 73 | 19 | 79.3% | 100.0% |
| 2Y KG | Nesine | 92 | 73 | 19 | 79.3% | 100.0% |
| 2Y KG | İlk Motor | 22 | 18 | 4 | 81.8% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 22 | 18 | 4 | 81.8% | 100.0% |
| 3.5 | Meta | 73 | 54 | 19 | 74.0% | 100.0% |
| 3.5 | Temel motor | 73 | 54 | 19 | 74.0% | 100.0% |
| 3.5 | Nesine | 73 | 54 | 19 | 74.0% | 100.0% |
| 3.5 | İlk Motor | 25 | 18 | 7 | 72.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 25 | 18 | 7 | 72.0% | 100.0% |
| 4.5 | Meta | 36 | 25 | 11 | 69.4% | 100.0% |
| 4.5 | Temel motor | 36 | 25 | 11 | 69.4% | 100.0% |
| 4.5 | Nesine | 36 | 25 | 11 | 69.4% | 100.0% |
| 4.5 | İlk Motor | 13 | 8 | 5 | 61.5% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 13 | 8 | 5 | 61.5% | 100.0% |
| Dep 1.5 | Meta | 63 | 40 | 23 | 63.5% | 100.0% |
| Dep 1.5 | Temel motor | 63 | 40 | 23 | 63.5% | 100.0% |
| Dep 1.5 | Nesine | 63 | 40 | 23 | 63.5% | 100.0% |
| En Çok Gol Yarı | Meta | 67 | 30 | 37 | 44.8% | 100.0% |
| En Çok Gol Yarı | Temel motor | 67 | 30 | 37 | 44.8% | 100.0% |
| En Çok Gol Yarı | Nesine | 67 | 30 | 37 | 44.8% | 100.0% |
| Ev 1.5 | Meta | 84 | 61 | 23 | 72.6% | 100.0% |
| Ev 1.5 | Temel motor | 84 | 61 | 23 | 72.6% | 100.0% |
| Ev 1.5 | Nesine | 84 | 61 | 23 | 72.6% | 100.0% |
| Gol Aralığı | Meta | 69 | 29 | 40 | 42.0% | 100.0% |
| Gol Aralığı | Temel motor | 69 | 29 | 40 | 42.0% | 100.0% |
| Gol Aralığı | Nesine | 69 | 29 | 40 | 42.0% | 100.0% |
| Hnd(+1) | Meta | 53 | 33 | 20 | 62.3% | 100.0% |
| Hnd(+1) | Temel motor | 53 | 33 | 20 | 62.3% | 100.0% |
| Hnd(+1) | Nesine | 53 | 34 | 19 | 64.2% | 100.0% |
| Hnd(-1) | Meta | 78 | 42 | 36 | 53.8% | 100.0% |
| Hnd(-1) | Temel motor | 78 | 42 | 36 | 53.8% | 100.0% |
| Hnd(-1) | Nesine | 78 | 43 | 35 | 55.1% | 100.0% |
| KG | Meta | 117 | 69 | 48 | 59.0% | 100.0% |
| KG | Temel motor | 117 | 69 | 48 | 59.0% | 100.0% |
| KG | Nesine | 117 | 67 | 50 | 57.3% | 100.0% |
| KG | İlk Motor | 31 | 17 | 14 | 54.8% | 100.0% |
| KG | Temel motor (aynı maçlar) | 31 | 19 | 12 | 61.3% | 100.0% |
| MS | Meta | 109 | 50 | 59 | 45.9% | 100.0% |
| MS | Temel motor | 109 | 50 | 59 | 45.9% | 100.0% |
| MS | Nesine | 109 | 50 | 59 | 45.9% | 100.0% |
| MS | İlk Motor | 27 | 15 | 12 | 55.6% | 100.0% |
| MS | Temel motor (aynı maçlar) | 27 | 12 | 15 | 44.4% | 100.0% |
| MS | Pro | 7 | 4 | 3 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 7 | 3 | 4 | 42.9% | 100.0% |
| MS & 2.5 | Meta | 52 | 19 | 33 | 36.5% | 100.0% |
| MS & 2.5 | Temel motor | 52 | 19 | 33 | 36.5% | 100.0% |
| MS & 2.5 | Nesine | 52 | 19 | 33 | 36.5% | 100.0% |
| MS & 2.5 | İlk Motor | 21 | 7 | 14 | 33.3% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 21 | 8 | 13 | 38.1% | 100.0% |
| MS & KG | Meta | 68 | 22 | 46 | 32.4% | 100.0% |
| MS & KG | Temel motor | 68 | 22 | 46 | 32.4% | 100.0% |
| MS & KG | Nesine | 68 | 17 | 51 | 25.0% | 100.0% |
| İY | Meta | 32 | 12 | 20 | 37.5% | 100.0% |
| İY | Temel motor | 32 | 12 | 20 | 37.5% | 100.0% |
| İY | Nesine | 32 | 11 | 21 | 34.4% | 100.0% |
| İY | İlk Motor | 15 | 6 | 9 | 40.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 15 | 5 | 10 | 33.3% | 100.0% |
| İY 1.5 | Meta | 91 | 62 | 29 | 68.1% | 100.0% |
| İY 1.5 | Temel motor | 91 | 62 | 29 | 68.1% | 100.0% |
| İY 1.5 | Nesine | 91 | 62 | 29 | 68.1% | 100.0% |
| İY 1.5 | İlk Motor | 24 | 14 | 10 | 58.3% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 24 | 14 | 10 | 58.3% | 100.0% |
| İY KG | Meta | 55 | 45 | 10 | 81.8% | 100.0% |
| İY KG | Temel motor | 55 | 45 | 10 | 81.8% | 100.0% |
| İY KG | Nesine | 55 | 45 | 10 | 81.8% | 100.0% |
| İY KG | İlk Motor | 17 | 14 | 3 | 82.4% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 17 | 14 | 3 | 82.4% | 100.0% |
| İY/MS | Meta | 32 | 7 | 25 | 21.9% | 100.0% |
| İY/MS | Temel motor | 32 | 7 | 25 | 21.9% | 100.0% |
| İY/MS | Nesine | 32 | 7 | 25 | 21.9% | 100.0% |
| İY/MS | İlk Motor | 15 | 4 | 11 | 26.7% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 15 | 3 | 12 | 20.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
