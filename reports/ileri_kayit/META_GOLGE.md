# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 3335 tekil maç-pazar kaydı · 2151 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 53 | meta | 0.6317 | 0.4362 | 0.0689 | — |
| 1.5 | yetersiz_ornek | Hayır | 53 | motor | 0.6317 | 0.4362 | 0.0689 | — |
| 1.5 | yetersiz_ornek | Hayır | 53 | nesine | 0.6900 | 0.4656 | 0.1237 | — |
| 2.5 | deneysel | Hayır | 141 | meta | 0.7059 | 0.5119 | 0.0670 | — |
| 2.5 | deneysel | Hayır | 141 | motor | 0.7059 | 0.5119 | 0.0671 | — |
| 2.5 | deneysel | Hayır | 141 | nesine | 0.7251 | 0.5268 | 0.1103 | — |
| 2.5 & KG | deneysel | Hayır | 38 | meta | 1.2311 | 0.6780 | 0.0942 | — |
| 2.5 & KG | deneysel | Hayır | 38 | motor | 1.2312 | 0.6780 | 0.0947 | — |
| 2.5 & KG | deneysel | Hayır | 38 | nesine | 1.2531 | 0.6891 | 0.1666 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 83 | meta | 1.0142 | 0.6107 | 0.1555 | — |
| 2Y | deneysel | Hayır | 83 | motor | 1.0143 | 0.6107 | 0.1411 | — |
| 2Y | deneysel | Hayır | 83 | nesine | 1.0217 | 0.6112 | 0.0886 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 70 | meta | 0.5633 | 0.3754 | 0.0486 | — |
| 2Y KG | deneysel | Hayır | 70 | motor | 0.5634 | 0.3755 | 0.0491 | — |
| 2Y KG | deneysel | Hayır | 70 | nesine | 0.5727 | 0.3780 | 0.0845 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 37 | meta | 0.6834 | 0.4887 | 0.0998 | — |
| 3.5 | deneysel | Hayır | 37 | motor | 0.6833 | 0.4886 | 0.1159 | — |
| 3.5 | deneysel | Hayır | 37 | nesine | 0.7009 | 0.4996 | 0.1554 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 50 | meta | 0.6046 | 0.4146 | 0.1088 | — |
| 4.5 | yetersiz_ornek | Hayır | 50 | motor | 0.6046 | 0.4146 | 0.1088 | — |
| 4.5 | yetersiz_ornek | Hayır | 50 | nesine | 0.6414 | 0.4360 | 0.1630 | — |
| Dep 1.5 | deneysel | Hayır | 33 | meta | 0.6073 | 0.4167 | 0.1328 | — |
| Dep 1.5 | deneysel | Hayır | 33 | motor | 0.6072 | 0.4166 | 0.1325 | — |
| Dep 1.5 | deneysel | Hayır | 33 | nesine | 0.5897 | 0.4013 | 0.1165 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 37 | meta | 1.0893 | 0.6585 | 0.0489 | — |
| En Çok Gol Yarı | deneysel | Hayır | 37 | motor | 1.0893 | 0.6585 | 0.0487 | — |
| En Çok Gol Yarı | deneysel | Hayır | 37 | nesine | 1.0998 | 0.6646 | 0.0388 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 66 | meta | 0.6263 | 0.4372 | 0.1956 | — |
| Ev 1.5 | deneysel | Hayır | 66 | motor | 0.6263 | 0.4372 | 0.1956 | — |
| Ev 1.5 | deneysel | Hayır | 66 | nesine | 0.6107 | 0.4263 | 0.0798 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 38 | meta | 1.3126 | 0.6972 | 0.0138 | — |
| Gol Aralığı | deneysel | Hayır | 38 | motor | 1.3147 | 0.6975 | 0.0149 | — |
| Gol Aralığı | deneysel | Hayır | 38 | nesine | 1.3301 | 0.6976 | 0.1055 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 25 | meta | 0.8068 | 0.4551 | 0.2217 | — |
| Hnd(+1) | deneysel | Hayır | 25 | motor | 0.8077 | 0.4556 | 0.2223 | — |
| Hnd(+1) | deneysel | Hayır | 25 | nesine | 0.7938 | 0.4448 | 0.2803 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 34 | meta | 1.0902 | 0.6659 | 0.1599 | — |
| Hnd(-1) | deneysel | Hayır | 34 | motor | 1.0901 | 0.6659 | 0.1600 | — |
| Hnd(-1) | deneysel | Hayır | 34 | nesine | 1.1328 | 0.6937 | 0.2575 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 80 | meta | 0.6897 | 0.4966 | 0.0655 | — |
| KG | deneysel | Hayır | 80 | motor | 0.6897 | 0.4966 | 0.0731 | — |
| KG | deneysel | Hayır | 80 | nesine | 0.7048 | 0.5104 | 0.0667 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 140 | meta | 0.9884 | 0.5980 | 0.0610 | — |
| MS | deneysel | Hayır | 140 | motor | 0.9879 | 0.5978 | 0.0651 | — |
| MS | deneysel | Hayır | 140 | nesine | 0.9994 | 0.6074 | 0.1143 | — |
| MS | deneysel | Evet | 10 | meta | 0.9830 | 0.5868 | 0.1879 | — |
| MS | deneysel | Evet | 10 | motor | 0.9820 | 0.5883 | 0.2968 | — |
| MS | deneysel | Evet | 10 | nesine | 0.9801 | 0.5860 | 0.3084 | — |
| MS | deneysel | Evet | 10 | pro | 0.9971 | 0.5959 | 0.1380 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 80 | meta | 1.6170 | 0.7777 | 0.1666 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 80 | motor | 1.6170 | 0.7777 | 0.1666 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 80 | nesine | 1.6377 | 0.7879 | 0.1480 | — |
| MS & KG | deneysel | Hayır | 38 | meta | 1.5869 | 0.7744 | 0.0754 | — |
| MS & KG | deneysel | Hayır | 38 | motor | 1.5860 | 0.7743 | 0.0910 | — |
| MS & KG | deneysel | Hayır | 38 | nesine | 1.5924 | 0.7769 | 0.0555 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 56 | meta | 1.0371 | 0.6307 | 0.0363 | — |
| İY | deneysel | Hayır | 56 | motor | 1.0369 | 0.6306 | 0.0363 | — |
| İY | deneysel | Hayır | 56 | nesine | 1.0407 | 0.6359 | 0.0933 | — |
| İY 1.5 | deneysel | Hayır | 69 | meta | 0.6563 | 0.4638 | 0.0452 | — |
| İY 1.5 | deneysel | Hayır | 69 | motor | 0.6563 | 0.4638 | 0.0568 | — |
| İY 1.5 | deneysel | Hayır | 69 | nesine | 0.6554 | 0.4628 | 0.0678 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 79 | meta | 0.4908 | 0.3109 | 0.0515 | — |
| İY KG | yetersiz_ornek | Hayır | 79 | motor | 0.4908 | 0.3109 | 0.0515 | — |
| İY KG | yetersiz_ornek | Hayır | 79 | nesine | 0.5100 | 0.3171 | 0.0691 | — |
| İY/MS | deneysel | Hayır | 56 | meta | 1.9320 | 0.8143 | 0.0562 | — |
| İY/MS | deneysel | Hayır | 56 | motor | 1.9320 | 0.8142 | 0.0558 | — |
| İY/MS | deneysel | Hayır | 56 | nesine | 1.9423 | 0.8182 | 0.0460 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 24 | 0.6847 | 0.6497 | 0.4558 | 0.4513 |
| 2.5 | 54 | 0.7302 | 0.6923 | 0.5296 | 0.4976 |
| 2.5 & KG | 52 | 1.1950 | 1.1410 | 0.6590 | 0.6365 |
| 2Y | 54 | 1.0398 | 1.0263 | 0.6363 | 0.6239 |
| 2Y KG | 44 | 0.5984 | 0.5773 | 0.4022 | 0.3877 |
| 3.5 | 49 | 0.6788 | 0.6431 | 0.4803 | 0.4515 |
| 4.5 | 25 | 0.6384 | 0.6357 | 0.4318 | 0.4423 |
| KG | 55 | 0.6813 | 0.6682 | 0.4877 | 0.4755 |
| MS | 51 | 1.0123 | 0.9837 | 0.6123 | 0.5947 |
| MS & 2.5 | 44 | 1.6055 | 1.5731 | 0.7702 | 0.7652 |
| İY | 37 | 0.9820 | 1.0536 | 0.5902 | 0.6386 |
| İY 1.5 | 48 | 0.6544 | 0.6521 | 0.4609 | 0.4600 |
| İY KG | 35 | 0.4672 | 0.4616 | 0.2868 | 0.2812 |
| İY/MS | 37 | 1.8045 | 1.8396 | 0.7617 | 0.7853 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 24/53 | 17/24 | 16/24 | 16/24 | 0.6847 / 0.6497 / 0.7232 | 0.4558 / 0.4513 / 0.4894 |
| 2.5 | 54/141 | 30/54 | 32/54 | 32/54 | 0.7302 / 0.6923 / 0.7041 | 0.5296 / 0.4976 / 0.5053 |
| 2.5 & KG | 52/105 | 23/52 | 26/52 | 25/52 | 1.1950 / 1.1410 / 1.1362 | 0.6590 / 0.6365 / 0.6344 |
| 2Y | 54/154 | 24/54 | 23/54 | 23/54 | 1.0398 / 1.0263 / 1.0256 | 0.6363 / 0.6239 / 0.6245 |
| 2Y KG | 44/124 | 33/44 | 33/44 | 33/44 | 0.5984 / 0.5773 / 0.5797 | 0.4022 / 0.3877 / 0.3860 |
| 3.5 | 49/109 | 31/49 | 31/49 | 31/49 | 0.6788 / 0.6431 / 0.6397 | 0.4803 / 0.4515 / 0.4492 |
| 4.5 | 25/50 | 18/25 | 17/25 | 17/25 | 0.6384 / 0.6357 / 0.7045 | 0.4318 / 0.4423 / 0.4805 |
| Dep 1.5 | 0/95 | — | — | — | — | — |
| En Çok Gol Yarı | 0/103 | — | — | — | — | — |
| Ev 1.5 | 0/120 | — | — | — | — | — |
| Gol Aralığı | 0/106 | — | — | — | — | — |
| Hnd(+1) | 0/78 | — | — | — | — | — |
| Hnd(-1) | 0/107 | — | — | — | — | — |
| KG | 55/156 | 30/55 | 34/55 | 35/55 | 0.6813 / 0.6682 / 0.6649 | 0.4877 / 0.4755 / 0.4726 |
| MS | 51/150 | 29/51 | 26/51 | 26/51 | 1.0123 / 0.9837 / 0.9872 | 0.6123 / 0.5947 / 0.6000 |
| MS & 2.5 | 44/80 | 14/44 | 12/44 | 12/44 | 1.6055 / 1.5731 / 1.5776 | 0.7702 / 0.7652 / 0.7709 |
| MS & KG | 0/105 | — | — | — | — | — |
| İY | 37/56 | 18/37 | 19/37 | 17/37 | 0.9820 / 1.0536 / 1.0593 | 0.5902 / 0.6386 / 0.6438 |
| İY 1.5 | 48/124 | 29/48 | 29/48 | 30/48 | 0.6544 / 0.6521 / 0.6478 | 0.4609 / 0.4600 / 0.4564 |
| İY KG | 35/79 | 30/35 | 30/35 | 30/35 | 0.4672 / 0.4616 / 0.4653 | 0.2868 / 0.2812 / 0.2715 |
| İY/MS | 37/56 | 14/37 | 13/37 | 13/37 | 1.8045 / 1.8396 / 1.8418 | 0.7617 / 0.7853 / 0.7838 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 24 | 17/24 | 16/24 | 16/24 |
| 2.5 | 54 | 30/54 | 32/54 | 32/54 |
| 2.5 & KG | 52 | 23/52 | 26/52 | 25/52 |
| 2Y | 54 | 24/54 | 23/54 | 23/54 |
| 2Y KG | 44 | 33/44 | 33/44 | 33/44 |
| 3.5 | 49 | 31/49 | 31/49 | 31/49 |
| 4.5 | 25 | 18/25 | 17/25 | 17/25 |
| KG | 55 | 30/55 | 34/55 | 35/55 |
| MS | 51 | 29/51 | 26/51 | 26/51 |
| MS & 2.5 | 44 | 14/44 | 12/44 | 12/44 |
| İY | 37 | 18/37 | 19/37 | 17/37 |
| İY 1.5 | 48 | 29/48 | 29/48 | 30/48 |
| İY KG | 35 | 30/35 | 30/35 | 30/35 |
| İY/MS | 37 | 14/37 | 13/37 | 13/37 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 39 | 71.8% | 0.0621 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 33.3% | 0.2608 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 26 | 65.4% | 0.0641 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 7 | 57.1% | 0.0740 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 77 | 49.4% | 0.0960 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 31 | 54.8% | 0.0242 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1842 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 15 | 46.7% | 0.0105 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 12 | 25.0% | 0.1632 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 6 | 50.0% | 0.2441 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 12 | 83.3% | 0.2711 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 17 | 52.9% | 0.1802 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 36 | 30.6% | 0.1083 |
| 2Y | deneysel | Hayır | 2.2–3 | 11 | 18.2% | 0.1815 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 58 | 75.9% | 0.0338 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1456 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1022 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 15 | 60.0% | 0.1303 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2045 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 6 | 33.3% | 0.2534 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 9 | 44.4% | 0.0803 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 38 | 71.1% | 0.1111 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 10 | 90.0% | 0.1994 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 7 | 42.9% | 0.2222 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 12 | 83.3% | 0.2493 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 4 | 75.0% | 0.2384 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 15 | 46.7% | 0.0020 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 22 | 40.9% | 0.0837 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 11 | 90.9% | 0.1764 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 9 | 66.7% | 0.0236 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 25 | 60.0% | 0.2928 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 21 | 71.4% | 0.1839 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 21 | 42.9% | 0.0385 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 16 | 50.0% | 0.0808 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3499 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 11 | 72.7% | 0.2315 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3685 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 6 | 66.7% | 0.1081 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 4 | 50.0% | 0.1996 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4438 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 2 | 50.0% | 0.1939 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1280 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 12 | 25.0% | 0.3110 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 12 | 58.3% | 0.1324 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 4 | 100.0% | 0.5987 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1470 |
| KG | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2272 |
| KG | deneysel | Hayır | 1.3–1.5 | 37 | 48.6% | 0.0997 |
| KG | deneysel | Hayır | 1.5–1.8 | 27 | 74.1% | 0.2107 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 23 | 78.3% | 0.0537 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 23 | 52.2% | 0.0689 |
| MS | deneysel | Hayır | 1.5–1.8 | 38 | 44.7% | 0.1025 |
| MS | deneysel | Hayır | 1.8–2.2 | 43 | 41.9% | 0.0282 |
| MS | deneysel | Hayır | 2.2–3 | 7 | 28.6% | 0.0785 |
| MS | deneysel | Evet | 1–1.25 | 1 | 0.0% | 0.6365 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 3 | 100.0% | 0.4800 |
| MS | deneysel | Evet | 1.8–2.2 | 5 | 20.0% | 0.2388 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 12 | 25.0% | 0.1581 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 38 | 21.1% | 0.1101 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 10 | 10.0% | 0.1426 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.5068 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 5 | 40.0% | 0.0982 |
| MS & KG | deneysel | Hayır | 2.2–3 | 16 | 31.2% | 0.1722 |
| MS & KG | deneysel | Hayır | 3–5 | 15 | 20.0% | 0.0275 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1036 |
| İY | deneysel | Hayır | 1.5–1.8 | 12 | 50.0% | 0.1356 |
| İY | deneysel | Hayır | 1.8–2.2 | 36 | 41.7% | 0.0288 |
| İY | deneysel | Hayır | 2.2–3 | 5 | 60.0% | 0.2264 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1493 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0931 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 35 | 68.6% | 0.0885 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 14 | 50.0% | 0.0208 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 77 | 81.8% | 0.0566 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2450 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.0577 |
| İY/MS | deneysel | Hayır | 2.2–3 | 26 | 30.8% | 0.0999 |
| İY/MS | deneysel | Hayır | 3–5 | 11 | 18.2% | 0.0525 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 53 | 36 | 17 | 67.9% | 100.0% |
| 1.5 | Temel motor | 53 | 36 | 17 | 67.9% | 100.0% |
| 1.5 | Nesine | 53 | 36 | 17 | 67.9% | 100.0% |
| 1.5 | İlk Motor | 24 | 17 | 7 | 70.8% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 24 | 16 | 8 | 66.7% | 100.0% |
| 2.5 | Meta | 141 | 76 | 65 | 53.9% | 100.0% |
| 2.5 | Temel motor | 141 | 76 | 65 | 53.9% | 100.0% |
| 2.5 | Nesine | 141 | 75 | 66 | 53.2% | 100.0% |
| 2.5 | İlk Motor | 54 | 30 | 24 | 55.6% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 54 | 32 | 22 | 59.3% | 100.0% |
| 2.5 & KG | Meta | 105 | 40 | 65 | 38.1% | 100.0% |
| 2.5 & KG | Temel motor | 105 | 40 | 65 | 38.1% | 100.0% |
| 2.5 & KG | Nesine | 105 | 39 | 66 | 37.1% | 100.0% |
| 2.5 & KG | İlk Motor | 52 | 23 | 29 | 44.2% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 52 | 26 | 26 | 50.0% | 100.0% |
| 2Y | Meta | 154 | 68 | 86 | 44.2% | 100.0% |
| 2Y | Temel motor | 154 | 68 | 86 | 44.2% | 100.0% |
| 2Y | Nesine | 154 | 70 | 84 | 45.5% | 100.0% |
| 2Y | İlk Motor | 54 | 24 | 30 | 44.4% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 54 | 23 | 31 | 42.6% | 100.0% |
| 2Y KG | Meta | 124 | 95 | 29 | 76.6% | 100.0% |
| 2Y KG | Temel motor | 124 | 95 | 29 | 76.6% | 100.0% |
| 2Y KG | Nesine | 124 | 95 | 29 | 76.6% | 100.0% |
| 2Y KG | İlk Motor | 44 | 33 | 11 | 75.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 44 | 33 | 11 | 75.0% | 100.0% |
| 3.5 | Meta | 109 | 75 | 34 | 68.8% | 100.0% |
| 3.5 | Temel motor | 109 | 75 | 34 | 68.8% | 100.0% |
| 3.5 | Nesine | 109 | 75 | 34 | 68.8% | 100.0% |
| 3.5 | İlk Motor | 49 | 31 | 18 | 63.3% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 49 | 31 | 18 | 63.3% | 100.0% |
| 4.5 | Meta | 50 | 35 | 15 | 70.0% | 100.0% |
| 4.5 | Temel motor | 50 | 35 | 15 | 70.0% | 100.0% |
| 4.5 | Nesine | 50 | 35 | 15 | 70.0% | 100.0% |
| 4.5 | İlk Motor | 25 | 18 | 7 | 72.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 25 | 17 | 8 | 68.0% | 100.0% |
| Dep 1.5 | Meta | 95 | 64 | 31 | 67.4% | 100.0% |
| Dep 1.5 | Temel motor | 95 | 64 | 31 | 67.4% | 100.0% |
| Dep 1.5 | Nesine | 95 | 63 | 32 | 66.3% | 100.0% |
| En Çok Gol Yarı | Meta | 103 | 45 | 58 | 43.7% | 100.0% |
| En Çok Gol Yarı | Temel motor | 103 | 45 | 58 | 43.7% | 100.0% |
| En Çok Gol Yarı | Nesine | 103 | 45 | 58 | 43.7% | 100.0% |
| Ev 1.5 | Meta | 120 | 84 | 36 | 70.0% | 100.0% |
| Ev 1.5 | Temel motor | 120 | 84 | 36 | 70.0% | 100.0% |
| Ev 1.5 | Nesine | 120 | 82 | 38 | 68.3% | 100.0% |
| Gol Aralığı | Meta | 106 | 46 | 60 | 43.4% | 100.0% |
| Gol Aralığı | Temel motor | 106 | 46 | 60 | 43.4% | 100.0% |
| Gol Aralığı | Nesine | 106 | 46 | 60 | 43.4% | 100.0% |
| Hnd(+1) | Meta | 78 | 50 | 28 | 64.1% | 100.0% |
| Hnd(+1) | Temel motor | 78 | 50 | 28 | 64.1% | 100.0% |
| Hnd(+1) | Nesine | 78 | 51 | 27 | 65.4% | 100.0% |
| Hnd(-1) | Meta | 107 | 58 | 49 | 54.2% | 100.0% |
| Hnd(-1) | Temel motor | 107 | 58 | 49 | 54.2% | 100.0% |
| Hnd(-1) | Nesine | 107 | 59 | 48 | 55.1% | 100.0% |
| KG | Meta | 156 | 93 | 63 | 59.6% | 100.0% |
| KG | Temel motor | 156 | 93 | 63 | 59.6% | 100.0% |
| KG | Nesine | 156 | 90 | 66 | 57.7% | 100.0% |
| KG | İlk Motor | 55 | 30 | 25 | 54.5% | 100.0% |
| KG | Temel motor (aynı maçlar) | 55 | 34 | 21 | 61.8% | 100.0% |
| MS | Meta | 150 | 74 | 76 | 49.3% | 100.0% |
| MS | Temel motor | 150 | 74 | 76 | 49.3% | 100.0% |
| MS | Nesine | 150 | 74 | 76 | 49.3% | 100.0% |
| MS | İlk Motor | 51 | 29 | 22 | 56.9% | 100.0% |
| MS | Temel motor (aynı maçlar) | 51 | 26 | 25 | 51.0% | 100.0% |
| MS | Pro | 10 | 6 | 4 | 60.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 10 | 5 | 5 | 50.0% | 100.0% |
| MS & 2.5 | Meta | 80 | 23 | 57 | 28.7% | 100.0% |
| MS & 2.5 | Temel motor | 80 | 23 | 57 | 28.7% | 100.0% |
| MS & 2.5 | Nesine | 80 | 23 | 57 | 28.7% | 100.0% |
| MS & 2.5 | İlk Motor | 44 | 14 | 30 | 31.8% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 44 | 12 | 32 | 27.3% | 100.0% |
| MS & KG | Meta | 105 | 33 | 72 | 31.4% | 100.0% |
| MS & KG | Temel motor | 105 | 33 | 72 | 31.4% | 100.0% |
| MS & KG | Nesine | 105 | 27 | 78 | 25.7% | 100.0% |
| İY | Meta | 56 | 26 | 30 | 46.4% | 100.0% |
| İY | Temel motor | 56 | 26 | 30 | 46.4% | 100.0% |
| İY | Nesine | 56 | 24 | 32 | 42.9% | 100.0% |
| İY | İlk Motor | 37 | 18 | 19 | 48.6% | 100.0% |
| İY | Temel motor (aynı maçlar) | 37 | 19 | 18 | 51.4% | 100.0% |
| İY 1.5 | Meta | 124 | 80 | 44 | 64.5% | 100.0% |
| İY 1.5 | Temel motor | 124 | 80 | 44 | 64.5% | 100.0% |
| İY 1.5 | Nesine | 124 | 81 | 43 | 65.3% | 100.0% |
| İY 1.5 | İlk Motor | 48 | 29 | 19 | 60.4% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 48 | 29 | 19 | 60.4% | 100.0% |
| İY KG | Meta | 79 | 64 | 15 | 81.0% | 100.0% |
| İY KG | Temel motor | 79 | 64 | 15 | 81.0% | 100.0% |
| İY KG | Nesine | 79 | 64 | 15 | 81.0% | 100.0% |
| İY KG | İlk Motor | 35 | 30 | 5 | 85.7% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 35 | 30 | 5 | 85.7% | 100.0% |
| İY/MS | Meta | 56 | 18 | 38 | 32.1% | 100.0% |
| İY/MS | Temel motor | 56 | 18 | 38 | 32.1% | 100.0% |
| İY/MS | Nesine | 56 | 18 | 38 | 32.1% | 100.0% |
| İY/MS | İlk Motor | 37 | 14 | 23 | 37.8% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 37 | 13 | 24 | 35.1% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
