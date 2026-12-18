# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 2534 tekil maç-pazar kaydı · 1680 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 41 | meta | 0.6485 | 0.4517 | 0.1242 | — |
| 1.5 | yetersiz_ornek | Hayır | 41 | motor | 0.6485 | 0.4517 | 0.1242 | — |
| 1.5 | yetersiz_ornek | Hayır | 41 | nesine | 0.7108 | 0.4834 | 0.1410 | — |
| 2.5 | deneysel | Hayır | 116 | meta | 0.7033 | 0.5098 | 0.0837 | — |
| 2.5 | deneysel | Hayır | 116 | motor | 0.7032 | 0.5097 | 0.0837 | — |
| 2.5 | deneysel | Hayır | 116 | nesine | 0.7216 | 0.5245 | 0.1159 | — |
| 2.5 & KG | deneysel | Hayır | 13 | meta | 1.2633 | 0.6954 | 0.2283 | — |
| 2.5 & KG | deneysel | Hayır | 13 | motor | 1.2631 | 0.6953 | 0.2286 | — |
| 2.5 & KG | deneysel | Hayır | 13 | nesine | 1.3050 | 0.7142 | 0.3441 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 55 | meta | 1.0149 | 0.6094 | 0.1949 | — |
| 2Y | deneysel | Hayır | 55 | motor | 1.0152 | 0.6094 | 0.1731 | — |
| 2Y | deneysel | Hayır | 55 | nesine | 1.0291 | 0.6113 | 0.0961 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 47 | meta | 0.5401 | 0.3549 | 0.0701 | — |
| 2Y KG | deneysel | Hayır | 47 | motor | 0.5403 | 0.3550 | 0.0705 | — |
| 2Y KG | deneysel | Hayır | 47 | nesine | 0.5448 | 0.3557 | 0.0661 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 11 | meta | 0.6607 | 0.4683 | 0.0904 | — |
| 3.5 | deneysel | Hayır | 11 | motor | 0.6606 | 0.4682 | 0.0904 | — |
| 3.5 | deneysel | Hayır | 11 | nesine | 0.6608 | 0.4675 | 0.1537 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 39 | meta | 0.6144 | 0.4238 | 0.0941 | — |
| 4.5 | yetersiz_ornek | Hayır | 39 | motor | 0.6144 | 0.4238 | 0.0941 | — |
| 4.5 | yetersiz_ornek | Hayır | 39 | nesine | 0.6707 | 0.4582 | 0.1798 | — |
| Dep 1.5 | deneysel | Hayır | 8 | meta | 0.6114 | 0.4190 | 0.1035 | — |
| Dep 1.5 | deneysel | Hayır | 8 | motor | 0.6113 | 0.4190 | 0.1032 | — |
| Dep 1.5 | deneysel | Hayır | 8 | nesine | 0.5940 | 0.4035 | 0.2127 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 12 | meta | 1.0644 | 0.6410 | 0.0619 | — |
| En Çok Gol Yarı | deneysel | Hayır | 12 | motor | 1.0645 | 0.6410 | 0.0622 | — |
| En Çok Gol Yarı | deneysel | Hayır | 12 | nesine | 1.0660 | 0.6416 | 0.0430 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 41 | meta | 0.6143 | 0.4256 | 0.1632 | — |
| Ev 1.5 | deneysel | Hayır | 41 | motor | 0.6143 | 0.4257 | 0.1632 | — |
| Ev 1.5 | deneysel | Hayır | 41 | nesine | 0.5931 | 0.4102 | 0.1243 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 13 | meta | 1.1836 | 0.6680 | 0.0678 | — |
| Gol Aralığı | deneysel | Hayır | 13 | motor | 1.1832 | 0.6682 | 0.0694 | — |
| Gol Aralığı | deneysel | Hayır | 13 | nesine | 1.1773 | 0.6677 | 0.2469 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 4 | meta | 0.8019 | 0.4705 | 0.3954 | — |
| Hnd(+1) | deneysel | Hayır | 4 | motor | 0.8014 | 0.4700 | 0.3952 | — |
| Hnd(+1) | deneysel | Hayır | 4 | nesine | 0.7452 | 0.4523 | 0.3601 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 16 | meta | 1.0862 | 0.6611 | 0.2098 | — |
| Hnd(-1) | deneysel | Hayır | 16 | motor | 1.0859 | 0.6609 | 0.2098 | — |
| Hnd(-1) | deneysel | Hayır | 16 | nesine | 1.1209 | 0.6887 | 0.2145 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 53 | meta | 0.6921 | 0.4989 | 0.0864 | — |
| KG | deneysel | Hayır | 53 | motor | 0.6921 | 0.4989 | 0.0864 | — |
| KG | deneysel | Hayır | 53 | nesine | 0.7075 | 0.5132 | 0.0713 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 112 | meta | 1.0073 | 0.6132 | 0.1207 | — |
| MS | deneysel | Hayır | 112 | motor | 1.0070 | 0.6130 | 0.1210 | — |
| MS | deneysel | Hayır | 112 | nesine | 1.0260 | 0.6274 | 0.1594 | — |
| MS | deneysel | Evet | 9 | meta | 1.0238 | 0.6167 | 0.1577 | — |
| MS | deneysel | Evet | 9 | motor | 1.0251 | 0.6202 | 0.2801 | — |
| MS | deneysel | Evet | 9 | nesine | 1.0301 | 0.6229 | 0.2969 | — |
| MS | deneysel | Evet | 9 | pro | 1.0282 | 0.6184 | 0.1726 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 60 | meta | 1.6044 | 0.7708 | 0.1459 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 60 | motor | 1.6044 | 0.7708 | 0.1459 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 60 | nesine | 1.6291 | 0.7823 | 0.1717 | — |
| MS & KG | deneysel | Hayır | 13 | meta | 1.6917 | 0.8075 | 0.4378 | — |
| MS & KG | deneysel | Hayır | 13 | motor | 1.6928 | 0.8079 | 0.4379 | — |
| MS & KG | deneysel | Hayır | 13 | nesine | 1.7349 | 0.8203 | 0.1333 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 37 | meta | 1.0302 | 0.6337 | 0.0772 | — |
| İY | deneysel | Hayır | 37 | motor | 1.0299 | 0.6337 | 0.0772 | — |
| İY | deneysel | Hayır | 37 | nesine | 1.0319 | 0.6416 | 0.1157 | — |
| İY 1.5 | deneysel | Hayır | 45 | meta | 0.6368 | 0.4440 | 0.0884 | — |
| İY 1.5 | deneysel | Hayır | 45 | motor | 0.6369 | 0.4441 | 0.0885 | — |
| İY 1.5 | deneysel | Hayır | 45 | nesine | 0.6308 | 0.4375 | 0.1524 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 60 | meta | 0.4713 | 0.2949 | 0.0759 | — |
| İY KG | yetersiz_ornek | Hayır | 60 | motor | 0.4713 | 0.2949 | 0.0759 | — |
| İY KG | yetersiz_ornek | Hayır | 60 | nesine | 0.4757 | 0.2959 | 0.0615 | — |
| İY/MS | deneysel | Hayır | 37 | meta | 2.0070 | 0.8523 | 0.1011 | — |
| İY/MS | deneysel | Hayır | 37 | motor | 2.0066 | 0.8519 | 0.1008 | — |
| İY/MS | deneysel | Hayır | 37 | nesine | 2.0199 | 0.8650 | 0.1330 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 15 | 0.7710 | 0.7258 | 0.5211 | 0.5179 |
| 2.5 | 35 | 0.7140 | 0.6906 | 0.5194 | 0.4973 |
| 2.5 & KG | 33 | 1.1968 | 1.1475 | 0.6567 | 0.6411 |
| 2Y | 35 | 1.1077 | 1.0628 | 0.6897 | 0.6532 |
| 2Y KG | 27 | 0.5631 | 0.5392 | 0.3656 | 0.3526 |
| 3.5 | 30 | 0.6293 | 0.5926 | 0.4294 | 0.4035 |
| 4.5 | 16 | 0.6923 | 0.6733 | 0.4730 | 0.4784 |
| KG | 36 | 0.6739 | 0.6672 | 0.4820 | 0.4745 |
| MS | 32 | 1.1185 | 1.0342 | 0.6868 | 0.6335 |
| MS & 2.5 | 25 | 1.5718 | 1.5248 | 0.7624 | 0.7446 |
| İY | 19 | 1.0114 | 1.0630 | 0.6241 | 0.6569 |
| İY 1.5 | 29 | 0.6562 | 0.6554 | 0.4603 | 0.4621 |
| İY KG | 20 | 0.4493 | 0.4537 | 0.2734 | 0.2762 |
| İY/MS | 19 | 1.9068 | 1.8757 | 0.8282 | 0.8261 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 15/41 | 10/15 | 9/15 | 9/15 | 0.7710 / 0.7258 / 0.8381 | 0.5211 / 0.5179 / 0.5749 |
| 2.5 | 35/116 | 20/35 | 20/35 | 20/35 | 0.7140 / 0.6906 / 0.6985 | 0.5194 / 0.4973 / 0.5038 |
| 2.5 & KG | 33/80 | 14/33 | 16/33 | 15/33 | 1.1968 / 1.1475 / 1.1398 | 0.6567 / 0.6411 / 0.6371 |
| 2Y | 35/126 | 13/35 | 15/35 | 14/35 | 1.1077 / 1.0628 / 1.0703 | 0.6897 / 0.6532 / 0.6596 |
| 2Y KG | 27/101 | 21/27 | 21/27 | 21/27 | 0.5631 / 0.5392 / 0.5297 | 0.3656 / 0.3526 / 0.3432 |
| 3.5 | 30/83 | 22/30 | 22/30 | 22/30 | 0.6293 / 0.5926 / 0.5679 | 0.4294 / 0.4035 / 0.3846 |
| 4.5 | 16/39 | 10/16 | 10/16 | 10/16 | 0.6923 / 0.6733 / 0.7902 | 0.4730 / 0.4784 / 0.5471 |
| Dep 1.5 | 0/70 | — | — | — | — | — |
| En Çok Gol Yarı | 0/78 | — | — | — | — | — |
| Ev 1.5 | 0/95 | — | — | — | — | — |
| Gol Aralığı | 0/81 | — | — | — | — | — |
| Hnd(+1) | 0/57 | — | — | — | — | — |
| Hnd(-1) | 0/89 | — | — | — | — | — |
| KG | 36/129 | 19/36 | 22/36 | 23/36 | 0.6739 / 0.6672 / 0.6586 | 0.4820 / 0.4745 / 0.4667 |
| MS | 32/121 | 18/32 | 15/32 | 15/32 | 1.1185 / 1.0342 / 1.0545 | 0.6868 / 0.6335 / 0.6498 |
| MS & 2.5 | 25/60 | 8/25 | 9/25 | 9/25 | 1.5718 / 1.5248 / 1.5284 | 0.7624 / 0.7446 / 0.7504 |
| MS & KG | 0/80 | — | — | — | — | — |
| İY | 19/37 | 9/19 | 8/19 | 7/19 | 1.0114 / 1.0630 / 1.0701 | 0.6241 / 0.6569 / 0.6691 |
| İY 1.5 | 29/100 | 19/29 | 18/29 | 18/29 | 0.6562 / 0.6554 / 0.6577 | 0.4603 / 0.4621 / 0.4629 |
| İY KG | 20/60 | 17/20 | 17/20 | 17/20 | 0.4493 / 0.4537 / 0.4464 | 0.2734 / 0.2762 / 0.2656 |
| İY/MS | 19/37 | 6/19 | 5/19 | 5/19 | 1.9068 / 1.8757 / 1.8743 | 0.8282 / 0.8261 / 0.8368 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 15 | 10/15 | 9/15 | 9/15 |
| 2.5 | 35 | 20/35 | 20/35 | 20/35 |
| 2.5 & KG | 33 | 14/33 | 16/33 | 15/33 |
| 2Y | 35 | 13/35 | 15/35 | 14/35 |
| 2Y KG | 27 | 21/27 | 21/27 | 21/27 |
| 3.5 | 30 | 22/30 | 22/30 | 22/30 |
| 4.5 | 16 | 10/16 | 10/16 | 10/16 |
| KG | 36 | 19/36 | 22/36 | 23/36 |
| MS | 32 | 18/32 | 15/32 | 15/32 |
| MS & 2.5 | 25 | 8/25 | 9/25 | 9/25 |
| İY | 19 | 9/19 | 8/19 | 7/19 |
| İY 1.5 | 29 | 19/29 | 18/29 | 18/29 |
| İY KG | 20 | 17/20 | 17/20 | 17/20 |
| İY/MS | 19 | 6/19 | 5/19 | 5/19 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 27 | 70.4% | 0.1431 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 33.3% | 0.2608 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 19 | 68.4% | 0.0624 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2390 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 67 | 49.3% | 0.0999 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0768 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.4951 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1089 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 5 | 0.0% | 0.4054 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 4 | 50.0% | 0.2552 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 9 | 77.8% | 0.3256 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 13 | 46.2% | 0.3065 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 23 | 39.1% | 0.0707 |
| 2Y | deneysel | Hayır | 2.2–3 | 5 | 20.0% | 0.1701 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 43 | 76.7% | 0.0511 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3362 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5920 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 5 | 80.0% | 0.0859 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1498 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2653 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4892 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 29 | 69.0% | 0.1009 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 2 | 100.0% | 0.3214 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1511 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 2 | 100.0% | 0.3946 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 2 | 100.0% | 0.5359 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 10 | 40.0% | 0.1534 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 7 | 100.0% | 0.2633 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 7 | 71.4% | 0.0721 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 13 | 61.5% | 0.3456 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 14 | 64.3% | 0.1097 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 9 | 44.4% | 0.0187 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 4 | 25.0% | 0.1782 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 2 | 100.0% | 0.2985 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5407 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4438 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3015 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3619 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 6 | 16.7% | 0.3799 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 6 | 33.3% | 0.1256 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 2 | 100.0% | 0.5839 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 2 | 50.0% | 0.4570 |
| KG | deneysel | Hayır | 1.25–1.3 | 4 | 25.0% | 0.3801 |
| KG | deneysel | Hayır | 1.3–1.5 | 27 | 55.6% | 0.0471 |
| KG | deneysel | Hayır | 1.5–1.8 | 20 | 70.0% | 0.1708 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 20 | 75.0% | 0.0677 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 17 | 41.2% | 0.1774 |
| MS | deneysel | Hayır | 1.5–1.8 | 33 | 48.5% | 0.1603 |
| MS | deneysel | Hayır | 1.8–2.2 | 31 | 38.7% | 0.0644 |
| MS | deneysel | Hayır | 2.2–3 | 5 | 0.0% | 0.3611 |
| MS | deneysel | Evet | 1–1.25 | 1 | 0.0% | 0.6365 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 5 | 20.0% | 0.2388 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 100.0% | 0.4305 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 7 | 28.6% | 0.4783 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.0510 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 31 | 25.8% | 0.1127 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 6 | 16.7% | 0.0819 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5045 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 2 | 50.0% | 0.4865 |
| MS & KG | deneysel | Hayır | 2.2–3 | 6 | 33.3% | 0.3552 |
| MS & KG | deneysel | Hayır | 3–5 | 4 | 75.0% | 0.5207 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0682 |
| İY | deneysel | Hayır | 1.5–1.8 | 8 | 25.0% | 0.3501 |
| İY | deneysel | Hayır | 1.8–2.2 | 23 | 43.5% | 0.0257 |
| İY | deneysel | Hayır | 2.2–3 | 4 | 50.0% | 0.1222 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 6 | 50.0% | 0.1680 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 5 | 60.0% | 0.0437 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 28 | 78.6% | 0.1893 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0161 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 58 | 82.8% | 0.0735 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 7 | 28.6% | 0.1796 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 6 | 16.7% | 0.2168 |
| İY/MS | deneysel | Hayır | 2.2–3 | 16 | 37.5% | 0.1452 |
| İY/MS | deneysel | Hayır | 3–5 | 7 | 0.0% | 0.2428 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 41 | 27 | 14 | 65.9% | 100.0% |
| 1.5 | Temel motor | 41 | 27 | 14 | 65.9% | 100.0% |
| 1.5 | Nesine | 41 | 27 | 14 | 65.9% | 100.0% |
| 1.5 | İlk Motor | 15 | 10 | 5 | 66.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 15 | 9 | 6 | 60.0% | 100.0% |
| 2.5 | Meta | 116 | 63 | 53 | 54.3% | 100.0% |
| 2.5 | Temel motor | 116 | 63 | 53 | 54.3% | 100.0% |
| 2.5 | Nesine | 116 | 62 | 54 | 53.4% | 100.0% |
| 2.5 | İlk Motor | 35 | 20 | 15 | 57.1% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 35 | 20 | 15 | 57.1% | 100.0% |
| 2.5 & KG | Meta | 80 | 29 | 51 | 36.2% | 100.0% |
| 2.5 & KG | Temel motor | 80 | 29 | 51 | 36.2% | 100.0% |
| 2.5 & KG | Nesine | 80 | 28 | 52 | 35.0% | 100.0% |
| 2.5 & KG | İlk Motor | 33 | 14 | 19 | 42.4% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 33 | 16 | 17 | 48.5% | 100.0% |
| 2Y | Meta | 126 | 58 | 68 | 46.0% | 100.0% |
| 2Y | Temel motor | 126 | 58 | 68 | 46.0% | 100.0% |
| 2Y | Nesine | 126 | 58 | 68 | 46.0% | 100.0% |
| 2Y | İlk Motor | 35 | 13 | 22 | 37.1% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 35 | 15 | 20 | 42.9% | 100.0% |
| 2Y KG | Meta | 101 | 78 | 23 | 77.2% | 100.0% |
| 2Y KG | Temel motor | 101 | 78 | 23 | 77.2% | 100.0% |
| 2Y KG | Nesine | 101 | 78 | 23 | 77.2% | 100.0% |
| 2Y KG | İlk Motor | 27 | 21 | 6 | 77.8% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 27 | 21 | 6 | 77.8% | 100.0% |
| 3.5 | Meta | 83 | 61 | 22 | 73.5% | 100.0% |
| 3.5 | Temel motor | 83 | 61 | 22 | 73.5% | 100.0% |
| 3.5 | Nesine | 83 | 61 | 22 | 73.5% | 100.0% |
| 3.5 | İlk Motor | 30 | 22 | 8 | 73.3% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 30 | 22 | 8 | 73.3% | 100.0% |
| 4.5 | Meta | 39 | 27 | 12 | 69.2% | 100.0% |
| 4.5 | Temel motor | 39 | 27 | 12 | 69.2% | 100.0% |
| 4.5 | Nesine | 39 | 27 | 12 | 69.2% | 100.0% |
| 4.5 | İlk Motor | 16 | 10 | 6 | 62.5% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 16 | 10 | 6 | 62.5% | 100.0% |
| Dep 1.5 | Meta | 70 | 45 | 25 | 64.3% | 100.0% |
| Dep 1.5 | Temel motor | 70 | 45 | 25 | 64.3% | 100.0% |
| Dep 1.5 | Nesine | 70 | 45 | 25 | 64.3% | 100.0% |
| En Çok Gol Yarı | Meta | 78 | 35 | 43 | 44.9% | 100.0% |
| En Çok Gol Yarı | Temel motor | 78 | 35 | 43 | 44.9% | 100.0% |
| En Çok Gol Yarı | Nesine | 78 | 35 | 43 | 44.9% | 100.0% |
| Ev 1.5 | Meta | 95 | 67 | 28 | 70.5% | 100.0% |
| Ev 1.5 | Temel motor | 95 | 67 | 28 | 70.5% | 100.0% |
| Ev 1.5 | Nesine | 95 | 67 | 28 | 70.5% | 100.0% |
| Gol Aralığı | Meta | 81 | 34 | 47 | 42.0% | 100.0% |
| Gol Aralığı | Temel motor | 81 | 34 | 47 | 42.0% | 100.0% |
| Gol Aralığı | Nesine | 81 | 34 | 47 | 42.0% | 100.0% |
| Hnd(+1) | Meta | 57 | 35 | 22 | 61.4% | 100.0% |
| Hnd(+1) | Temel motor | 57 | 35 | 22 | 61.4% | 100.0% |
| Hnd(+1) | Nesine | 57 | 36 | 21 | 63.2% | 100.0% |
| Hnd(-1) | Meta | 89 | 48 | 41 | 53.9% | 100.0% |
| Hnd(-1) | Temel motor | 89 | 48 | 41 | 53.9% | 100.0% |
| Hnd(-1) | Nesine | 89 | 49 | 40 | 55.1% | 100.0% |
| KG | Meta | 129 | 77 | 52 | 59.7% | 100.0% |
| KG | Temel motor | 129 | 77 | 52 | 59.7% | 100.0% |
| KG | Nesine | 129 | 74 | 55 | 57.4% | 100.0% |
| KG | İlk Motor | 36 | 19 | 17 | 52.8% | 100.0% |
| KG | Temel motor (aynı maçlar) | 36 | 22 | 14 | 61.1% | 100.0% |
| MS | Meta | 121 | 56 | 65 | 46.3% | 100.0% |
| MS | Temel motor | 121 | 56 | 65 | 46.3% | 100.0% |
| MS | Nesine | 121 | 56 | 65 | 46.3% | 100.0% |
| MS | İlk Motor | 32 | 18 | 14 | 56.2% | 100.0% |
| MS | Temel motor (aynı maçlar) | 32 | 15 | 17 | 46.9% | 100.0% |
| MS | Pro | 9 | 5 | 4 | 55.6% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 9 | 4 | 5 | 44.4% | 100.0% |
| MS & 2.5 | Meta | 60 | 20 | 40 | 33.3% | 100.0% |
| MS & 2.5 | Temel motor | 60 | 20 | 40 | 33.3% | 100.0% |
| MS & 2.5 | Nesine | 60 | 20 | 40 | 33.3% | 100.0% |
| MS & 2.5 | İlk Motor | 25 | 8 | 17 | 32.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 25 | 9 | 16 | 36.0% | 100.0% |
| MS & KG | Meta | 80 | 28 | 52 | 35.0% | 100.0% |
| MS & KG | Temel motor | 80 | 28 | 52 | 35.0% | 100.0% |
| MS & KG | Nesine | 80 | 22 | 58 | 27.5% | 100.0% |
| İY | Meta | 37 | 15 | 22 | 40.5% | 100.0% |
| İY | Temel motor | 37 | 15 | 22 | 40.5% | 100.0% |
| İY | Nesine | 37 | 14 | 23 | 37.8% | 100.0% |
| İY | İlk Motor | 19 | 9 | 10 | 47.4% | 100.0% |
| İY | Temel motor (aynı maçlar) | 19 | 8 | 11 | 42.1% | 100.0% |
| İY 1.5 | Meta | 100 | 68 | 32 | 68.0% | 100.0% |
| İY 1.5 | Temel motor | 100 | 68 | 32 | 68.0% | 100.0% |
| İY 1.5 | Nesine | 100 | 68 | 32 | 68.0% | 100.0% |
| İY 1.5 | İlk Motor | 29 | 19 | 10 | 65.5% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 29 | 18 | 11 | 62.1% | 100.0% |
| İY KG | Meta | 60 | 49 | 11 | 81.7% | 100.0% |
| İY KG | Temel motor | 60 | 49 | 11 | 81.7% | 100.0% |
| İY KG | Nesine | 60 | 49 | 11 | 81.7% | 100.0% |
| İY KG | İlk Motor | 20 | 17 | 3 | 85.0% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 20 | 17 | 3 | 85.0% | 100.0% |
| İY/MS | Meta | 37 | 9 | 28 | 24.3% | 100.0% |
| İY/MS | Temel motor | 37 | 9 | 28 | 24.3% | 100.0% |
| İY/MS | Nesine | 37 | 9 | 28 | 24.3% | 100.0% |
| İY/MS | İlk Motor | 19 | 6 | 13 | 31.6% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 19 | 5 | 14 | 26.3% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
