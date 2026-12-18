# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 2412 tekil maç-pazar kaydı · 1508 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 36 | meta | 0.6737 | 0.4741 | 0.1687 | — |
| 1.5 | yetersiz_ornek | Hayır | 36 | motor | 0.6737 | 0.4741 | 0.1687 | — |
| 1.5 | yetersiz_ornek | Hayır | 36 | nesine | 0.7541 | 0.5165 | 0.1663 | — |
| 2.5 | deneysel | Hayır | 105 | meta | 0.7031 | 0.5096 | 0.1018 | — |
| 2.5 | deneysel | Hayır | 105 | motor | 0.7031 | 0.5095 | 0.1018 | — |
| 2.5 | deneysel | Hayır | 105 | nesine | 0.7234 | 0.5258 | 0.1360 | — |
| 2.5 & KG | deneysel | Hayır | 2 | meta | 1.2530 | 0.7831 | 0.5000 | — |
| 2.5 & KG | deneysel | Hayır | 2 | motor | 1.2507 | 0.7826 | 0.5006 | — |
| 2.5 & KG | deneysel | Hayır | 2 | nesine | 1.3566 | 0.8835 | 0.5677 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 44 | meta | 1.0179 | 0.6064 | 0.1824 | — |
| 2Y | deneysel | Hayır | 44 | motor | 1.0184 | 0.6065 | 0.1824 | — |
| 2Y | deneysel | Hayır | 44 | nesine | 1.0374 | 0.6090 | 0.1208 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 39 | meta | 0.4985 | 0.3159 | 0.0957 | — |
| 2Y KG | deneysel | Hayır | 39 | motor | 0.4988 | 0.3161 | 0.0962 | — |
| 2Y KG | deneysel | Hayır | 39 | nesine | 0.4856 | 0.3045 | 0.0915 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 2 | meta | 0.5984 | 0.4143 | 0.4318 | — |
| 3.5 | deneysel | Hayır | 2 | motor | 0.5983 | 0.4142 | 0.4318 | — |
| 3.5 | deneysel | Hayır | 2 | nesine | 0.5580 | 0.3844 | 0.4005 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 36 | meta | 0.6201 | 0.4279 | 0.1328 | — |
| 4.5 | yetersiz_ornek | Hayır | 36 | motor | 0.6201 | 0.4279 | 0.1328 | — |
| 4.5 | yetersiz_ornek | Hayır | 36 | nesine | 0.6817 | 0.4638 | 0.2013 | — |
| Dep 1.5 | deneysel | Hayır | 2 | meta | 0.3877 | 0.2066 | 0.3214 | — |
| Dep 1.5 | deneysel | Hayır | 2 | motor | 0.3871 | 0.2061 | 0.3210 | — |
| Dep 1.5 | deneysel | Hayır | 2 | nesine | 0.2871 | 0.1245 | 0.2495 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 2 | meta | 1.1298 | 0.6860 | 0.5221 | — |
| En Çok Gol Yarı | deneysel | Hayır | 2 | motor | 1.1298 | 0.6860 | 0.5220 | — |
| En Çok Gol Yarı | deneysel | Hayır | 2 | nesine | 1.1511 | 0.7013 | 0.0650 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 31 | meta | 0.6043 | 0.4159 | 0.2180 | — |
| Ev 1.5 | deneysel | Hayır | 31 | motor | 0.6043 | 0.4160 | 0.2180 | — |
| Ev 1.5 | deneysel | Hayır | 31 | nesine | 0.5829 | 0.4005 | 0.1199 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 2 | meta | 0.7911 | 0.4615 | 0.0411 | — |
| Gol Aralığı | deneysel | Hayır | 2 | motor | 0.7876 | 0.4602 | 0.0394 | — |
| Gol Aralığı | deneysel | Hayır | 2 | nesine | 0.7565 | 0.4564 | 0.4935 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 6 | meta | 1.3104 | 0.8230 | 0.3176 | — |
| Hnd(-1) | deneysel | Hayır | 6 | motor | 1.3097 | 0.8226 | 0.3172 | — |
| Hnd(-1) | deneysel | Hayır | 6 | nesine | 1.4539 | 0.9195 | 0.4058 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 42 | meta | 0.7034 | 0.5098 | 0.0507 | — |
| KG | deneysel | Hayır | 42 | motor | 0.7034 | 0.5099 | 0.0507 | — |
| KG | deneysel | Hayır | 42 | nesine | 0.7225 | 0.5274 | 0.0942 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 103 | meta | 1.0010 | 0.6075 | 0.1105 | — |
| MS | deneysel | Hayır | 103 | motor | 1.0006 | 0.6073 | 0.1163 | — |
| MS | deneysel | Hayır | 103 | nesine | 1.0156 | 0.6197 | 0.1493 | — |
| MS | deneysel | Evet | 7 | meta | 0.9714 | 0.5746 | 0.2926 | — |
| MS | deneysel | Evet | 7 | motor | 0.9673 | 0.5712 | 0.4369 | — |
| MS | deneysel | Evet | 7 | nesine | 0.9418 | 0.5545 | 0.4253 | — |
| MS | deneysel | Evet | 7 | pro | 0.9970 | 0.5981 | 0.2388 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 53 | meta | 1.5621 | 0.7528 | 0.1339 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 53 | motor | 1.5621 | 0.7528 | 0.1339 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 53 | nesine | 1.5810 | 0.7630 | 0.1600 | — |
| MS & KG | deneysel | Hayır | 2 | meta | 1.7060 | 0.8155 | 0.5376 | — |
| MS & KG | deneysel | Hayır | 2 | motor | 1.7056 | 0.8156 | 0.5378 | — |
| MS & KG | deneysel | Hayır | 2 | nesine | 1.8104 | 0.8446 | 0.5451 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 32 | meta | 1.0489 | 0.6432 | 0.0750 | — |
| İY | deneysel | Hayır | 32 | motor | 1.0487 | 0.6432 | 0.0751 | — |
| İY | deneysel | Hayır | 32 | nesine | 1.0541 | 0.6524 | 0.1127 | — |
| İY 1.5 | deneysel | Hayır | 37 | meta | 0.6341 | 0.4413 | 0.1033 | — |
| İY 1.5 | deneysel | Hayır | 37 | motor | 0.6342 | 0.4414 | 0.1034 | — |
| İY 1.5 | deneysel | Hayır | 37 | nesine | 0.6235 | 0.4306 | 0.1596 | — |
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
| 1.5 | 15 | 0.7710 | 0.7258 | 0.5211 | 0.5179 |
| 2.5 | 31 | 0.7167 | 0.6912 | 0.5202 | 0.4975 |
| 2.5 & KG | 29 | 1.2294 | 1.1822 | 0.6722 | 0.6605 |
| 2Y | 31 | 1.1168 | 1.0672 | 0.6992 | 0.6561 |
| 2Y KG | 23 | 0.5330 | 0.5164 | 0.3364 | 0.3299 |
| 3.5 | 26 | 0.6241 | 0.5831 | 0.4239 | 0.3945 |
| 4.5 | 13 | 0.7630 | 0.7025 | 0.5293 | 0.5022 |
| KG | 32 | 0.6789 | 0.6775 | 0.4868 | 0.4842 |
| MS | 28 | 1.1409 | 1.0315 | 0.6982 | 0.6305 |
| MS & 2.5 | 22 | 1.5291 | 1.4796 | 0.7570 | 0.7274 |
| İY | 15 | 1.0765 | 1.1102 | 0.6672 | 0.6882 |
| İY 1.5 | 25 | 0.6823 | 0.6686 | 0.4852 | 0.4750 |
| İY KG | 17 | 0.4779 | 0.4810 | 0.2986 | 0.3010 |
| İY/MS | 15 | 1.9581 | 1.8987 | 0.8602 | 0.8434 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 15/36 | 10/15 | 9/15 | 9/15 | 0.7710 / 0.7258 / 0.8381 | 0.5211 / 0.5179 / 0.5749 |
| 2.5 | 31/105 | 18/31 | 18/31 | 18/31 | 0.7167 / 0.6912 / 0.6982 | 0.5202 / 0.4975 / 0.5025 |
| 2.5 & KG | 29/69 | 12/29 | 14/29 | 13/29 | 1.2294 / 1.1822 / 1.1822 | 0.6722 / 0.6605 / 0.6597 |
| 2Y | 31/115 | 11/31 | 13/31 | 12/31 | 1.1168 / 1.0672 / 1.0752 | 0.6992 / 0.6561 / 0.6630 |
| 2Y KG | 23/93 | 19/23 | 19/23 | 19/23 | 0.5330 / 0.5164 / 0.5029 | 0.3364 / 0.3299 / 0.3149 |
| 3.5 | 26/74 | 19/26 | 19/26 | 19/26 | 0.6241 / 0.5831 / 0.5552 | 0.4239 / 0.3945 / 0.3732 |
| 4.5 | 13/36 | 8/13 | 8/13 | 8/13 | 0.7630 / 0.7025 / 0.8483 | 0.5293 / 0.5022 / 0.5830 |
| Dep 1.5 | 0/64 | — | — | — | — | — |
| En Çok Gol Yarı | 0/68 | — | — | — | — | — |
| Ev 1.5 | 0/85 | — | — | — | — | — |
| Gol Aralığı | 0/70 | — | — | — | — | — |
| Hnd(+1) | 0/53 | — | — | — | — | — |
| Hnd(-1) | 0/79 | — | — | — | — | — |
| KG | 32/118 | 17/32 | 19/32 | 20/32 | 0.6789 / 0.6775 / 0.6729 | 0.4868 / 0.4842 / 0.4797 |
| MS | 28/110 | 16/28 | 13/28 | 13/28 | 1.1409 / 1.0315 / 1.0483 | 0.6982 / 0.6305 / 0.6444 |
| MS & 2.5 | 22/53 | 7/22 | 8/22 | 8/22 | 1.5291 / 1.4796 / 1.4759 | 0.7570 / 0.7274 / 0.7311 |
| MS & KG | 0/69 | — | — | — | — | — |
| İY | 15/32 | 6/15 | 5/15 | 4/15 | 1.0765 / 1.1102 / 1.1271 | 0.6672 / 0.6882 / 0.7065 |
| İY 1.5 | 25/92 | 15/25 | 15/25 | 15/25 | 0.6823 / 0.6686 / 0.6763 | 0.4852 / 0.4750 / 0.4808 |
| İY KG | 17/55 | 14/17 | 14/17 | 14/17 | 0.4779 / 0.4810 / 0.4918 | 0.2986 / 0.3010 / 0.3011 |
| İY/MS | 15/32 | 4/15 | 3/15 | 3/15 | 1.9581 / 1.8987 / 1.8980 | 0.8602 / 0.8434 / 0.8577 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 15 | 10/15 | 9/15 | 9/15 |
| 2.5 | 31 | 18/31 | 18/31 | 18/31 |
| 2.5 & KG | 29 | 12/29 | 14/29 | 13/29 |
| 2Y | 31 | 11/31 | 13/31 | 12/31 |
| 2Y KG | 23 | 19/23 | 19/23 | 19/23 |
| 3.5 | 26 | 19/26 | 19/26 | 19/26 |
| 4.5 | 13 | 8/13 | 8/13 | 8/13 |
| KG | 32 | 17/32 | 19/32 | 20/32 |
| MS | 28 | 16/28 | 13/28 | 13/28 |
| MS & 2.5 | 22 | 7/22 | 8/22 | 8/22 |
| İY | 15 | 6/15 | 5/15 | 4/15 |
| İY 1.5 | 25 | 15/25 | 15/25 | 15/25 |
| İY KG | 17 | 14/17 | 14/17 | 14/17 |
| İY/MS | 15 | 4/15 | 3/15 | 3/15 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 24 | 66.7% | 0.1931 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 28.6% | 0.3054 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 16 | 68.8% | 0.1124 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2390 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 62 | 50.0% | 0.1038 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 22 | 63.6% | 0.1123 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5707 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4293 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 4 | 50.0% | 0.2552 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 7 | 85.7% | 0.3920 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.2621 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 17 | 35.3% | 0.0642 |
| 2Y | deneysel | Hayır | 2.2–3 | 4 | 0.0% | 0.3741 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 36 | 80.6% | 0.0756 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3362 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.2878 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5758 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 26 | 69.2% | 0.1527 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 2 | 100.0% | 0.3214 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 2 | 50.0% | 0.5221 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 5 | 100.0% | 0.2518 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1547 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 11 | 63.6% | 0.4244 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 10 | 70.0% | 0.1604 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0411 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 3 | 0.0% | 0.5379 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 2 | 0.0% | 0.4408 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 1 | 100.0% | 0.5899 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.6230 |
| KG | deneysel | Hayır | 1.25–1.3 | 3 | 33.3% | 0.2998 |
| KG | deneysel | Hayır | 1.3–1.5 | 22 | 50.0% | 0.0874 |
| KG | deneysel | Hayır | 1.5–1.8 | 16 | 68.8% | 0.1581 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 18 | 77.8% | 0.0509 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 15 | 40.0% | 0.1920 |
| MS | deneysel | Hayır | 1.5–1.8 | 31 | 51.6% | 0.1687 |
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
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 26 | 26.9% | 0.1072 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 6 | 16.7% | 0.0819 |
| MS & KG | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3245 |
| MS & KG | deneysel | Hayır | 3–5 | 1 | 100.0% | 0.7506 |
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
| İY 1.5 | deneysel | Hayır | 1–1.25 | 4 | 50.0% | 0.1693 |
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
| 1.5 | Meta | 36 | 23 | 13 | 63.9% | 100.0% |
| 1.5 | Temel motor | 36 | 23 | 13 | 63.9% | 100.0% |
| 1.5 | Nesine | 36 | 23 | 13 | 63.9% | 100.0% |
| 1.5 | İlk Motor | 15 | 10 | 5 | 66.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 15 | 9 | 6 | 60.0% | 100.0% |
| 2.5 | Meta | 105 | 58 | 47 | 55.2% | 100.0% |
| 2.5 | Temel motor | 105 | 58 | 47 | 55.2% | 100.0% |
| 2.5 | Nesine | 105 | 57 | 48 | 54.3% | 100.0% |
| 2.5 | İlk Motor | 31 | 18 | 13 | 58.1% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 31 | 18 | 13 | 58.1% | 100.0% |
| 2.5 & KG | Meta | 69 | 25 | 44 | 36.2% | 100.0% |
| 2.5 & KG | Temel motor | 69 | 25 | 44 | 36.2% | 100.0% |
| 2.5 & KG | Nesine | 69 | 24 | 45 | 34.8% | 100.0% |
| 2.5 & KG | İlk Motor | 29 | 12 | 17 | 41.4% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 29 | 14 | 15 | 48.3% | 100.0% |
| 2Y | Meta | 115 | 52 | 63 | 45.2% | 100.0% |
| 2Y | Temel motor | 115 | 52 | 63 | 45.2% | 100.0% |
| 2Y | Nesine | 115 | 52 | 63 | 45.2% | 100.0% |
| 2Y | İlk Motor | 31 | 11 | 20 | 35.5% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 31 | 13 | 18 | 41.9% | 100.0% |
| 2Y KG | Meta | 93 | 74 | 19 | 79.6% | 100.0% |
| 2Y KG | Temel motor | 93 | 74 | 19 | 79.6% | 100.0% |
| 2Y KG | Nesine | 93 | 74 | 19 | 79.6% | 100.0% |
| 2Y KG | İlk Motor | 23 | 19 | 4 | 82.6% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 23 | 19 | 4 | 82.6% | 100.0% |
| 3.5 | Meta | 74 | 55 | 19 | 74.3% | 100.0% |
| 3.5 | Temel motor | 74 | 55 | 19 | 74.3% | 100.0% |
| 3.5 | Nesine | 74 | 55 | 19 | 74.3% | 100.0% |
| 3.5 | İlk Motor | 26 | 19 | 7 | 73.1% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 26 | 19 | 7 | 73.1% | 100.0% |
| 4.5 | Meta | 36 | 25 | 11 | 69.4% | 100.0% |
| 4.5 | Temel motor | 36 | 25 | 11 | 69.4% | 100.0% |
| 4.5 | Nesine | 36 | 25 | 11 | 69.4% | 100.0% |
| 4.5 | İlk Motor | 13 | 8 | 5 | 61.5% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 13 | 8 | 5 | 61.5% | 100.0% |
| Dep 1.5 | Meta | 64 | 41 | 23 | 64.1% | 100.0% |
| Dep 1.5 | Temel motor | 64 | 41 | 23 | 64.1% | 100.0% |
| Dep 1.5 | Nesine | 64 | 41 | 23 | 64.1% | 100.0% |
| En Çok Gol Yarı | Meta | 68 | 30 | 38 | 44.1% | 100.0% |
| En Çok Gol Yarı | Temel motor | 68 | 30 | 38 | 44.1% | 100.0% |
| En Çok Gol Yarı | Nesine | 68 | 30 | 38 | 44.1% | 100.0% |
| Ev 1.5 | Meta | 85 | 61 | 24 | 71.8% | 100.0% |
| Ev 1.5 | Temel motor | 85 | 61 | 24 | 71.8% | 100.0% |
| Ev 1.5 | Nesine | 85 | 61 | 24 | 71.8% | 100.0% |
| Gol Aralığı | Meta | 70 | 30 | 40 | 42.9% | 100.0% |
| Gol Aralığı | Temel motor | 70 | 30 | 40 | 42.9% | 100.0% |
| Gol Aralığı | Nesine | 70 | 30 | 40 | 42.9% | 100.0% |
| Hnd(+1) | Meta | 53 | 33 | 20 | 62.3% | 100.0% |
| Hnd(+1) | Temel motor | 53 | 33 | 20 | 62.3% | 100.0% |
| Hnd(+1) | Nesine | 53 | 34 | 19 | 64.2% | 100.0% |
| Hnd(-1) | Meta | 79 | 42 | 37 | 53.2% | 100.0% |
| Hnd(-1) | Temel motor | 79 | 42 | 37 | 53.2% | 100.0% |
| Hnd(-1) | Nesine | 79 | 43 | 36 | 54.4% | 100.0% |
| KG | Meta | 118 | 69 | 49 | 58.5% | 100.0% |
| KG | Temel motor | 118 | 69 | 49 | 58.5% | 100.0% |
| KG | Nesine | 118 | 67 | 51 | 56.8% | 100.0% |
| KG | İlk Motor | 32 | 17 | 15 | 53.1% | 100.0% |
| KG | Temel motor (aynı maçlar) | 32 | 19 | 13 | 59.4% | 100.0% |
| MS | Meta | 110 | 51 | 59 | 46.4% | 100.0% |
| MS | Temel motor | 110 | 51 | 59 | 46.4% | 100.0% |
| MS | Nesine | 110 | 51 | 59 | 46.4% | 100.0% |
| MS | İlk Motor | 28 | 16 | 12 | 57.1% | 100.0% |
| MS | Temel motor (aynı maçlar) | 28 | 13 | 15 | 46.4% | 100.0% |
| MS | Pro | 7 | 4 | 3 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 7 | 3 | 4 | 42.9% | 100.0% |
| MS & 2.5 | Meta | 53 | 19 | 34 | 35.8% | 100.0% |
| MS & 2.5 | Temel motor | 53 | 19 | 34 | 35.8% | 100.0% |
| MS & 2.5 | Nesine | 53 | 19 | 34 | 35.8% | 100.0% |
| MS & 2.5 | İlk Motor | 22 | 7 | 15 | 31.8% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 22 | 8 | 14 | 36.4% | 100.0% |
| MS & KG | Meta | 69 | 23 | 46 | 33.3% | 100.0% |
| MS & KG | Temel motor | 69 | 23 | 46 | 33.3% | 100.0% |
| MS & KG | Nesine | 69 | 18 | 51 | 26.1% | 100.0% |
| İY | Meta | 32 | 12 | 20 | 37.5% | 100.0% |
| İY | Temel motor | 32 | 12 | 20 | 37.5% | 100.0% |
| İY | Nesine | 32 | 11 | 21 | 34.4% | 100.0% |
| İY | İlk Motor | 15 | 6 | 9 | 40.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 15 | 5 | 10 | 33.3% | 100.0% |
| İY 1.5 | Meta | 92 | 63 | 29 | 68.5% | 100.0% |
| İY 1.5 | Temel motor | 92 | 63 | 29 | 68.5% | 100.0% |
| İY 1.5 | Nesine | 92 | 63 | 29 | 68.5% | 100.0% |
| İY 1.5 | İlk Motor | 25 | 15 | 10 | 60.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 25 | 15 | 10 | 60.0% | 100.0% |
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
