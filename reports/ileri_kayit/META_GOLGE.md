# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 2534 tekil maç-pazar kaydı · 1609 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 40 | meta | 0.6569 | 0.4594 | 0.1340 | — |
| 1.5 | yetersiz_ornek | Hayır | 40 | motor | 0.6569 | 0.4594 | 0.1340 | — |
| 1.5 | yetersiz_ornek | Hayır | 40 | nesine | 0.7234 | 0.4938 | 0.1491 | — |
| 2.5 | deneysel | Hayır | 112 | meta | 0.7077 | 0.5140 | 0.0935 | — |
| 2.5 | deneysel | Hayır | 112 | motor | 0.7077 | 0.5139 | 0.0935 | — |
| 2.5 | deneysel | Hayır | 112 | nesine | 0.7282 | 0.5305 | 0.1225 | — |
| 2.5 & KG | deneysel | Hayır | 9 | meta | 1.2341 | 0.7005 | 0.2453 | — |
| 2.5 & KG | deneysel | Hayır | 9 | motor | 1.2334 | 0.7003 | 0.2457 | — |
| 2.5 & KG | deneysel | Hayır | 9 | nesine | 1.2717 | 0.7235 | 0.3764 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 51 | meta | 1.0051 | 0.6029 | 0.1923 | — |
| 2Y | deneysel | Hayır | 51 | motor | 1.0053 | 0.6030 | 0.1688 | — |
| 2Y | deneysel | Hayır | 51 | nesine | 1.0191 | 0.6042 | 0.1015 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 43 | meta | 0.5271 | 0.3422 | 0.0656 | — |
| 2Y KG | deneysel | Hayır | 43 | motor | 0.5273 | 0.3424 | 0.0661 | — |
| 2Y KG | deneysel | Hayır | 43 | nesine | 0.5311 | 0.3414 | 0.0879 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 7 | meta | 0.7008 | 0.5043 | 0.0907 | — |
| 3.5 | deneysel | Hayır | 7 | motor | 0.7006 | 0.5042 | 0.0902 | — |
| 3.5 | deneysel | Hayır | 7 | nesine | 0.7197 | 0.5149 | 0.2047 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 37 | meta | 0.6102 | 0.4191 | 0.1232 | — |
| 4.5 | yetersiz_ornek | Hayır | 37 | motor | 0.6102 | 0.4191 | 0.1232 | — |
| 4.5 | yetersiz_ornek | Hayır | 37 | nesine | 0.6670 | 0.4521 | 0.1923 | — |
| Dep 1.5 | deneysel | Hayır | 4 | meta | 0.6101 | 0.4182 | 0.1118 | — |
| Dep 1.5 | deneysel | Hayır | 4 | motor | 0.6101 | 0.4181 | 0.1121 | — |
| Dep 1.5 | deneysel | Hayır | 4 | nesine | 0.5839 | 0.3961 | 0.1518 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 8 | meta | 1.0902 | 0.6576 | 0.0807 | — |
| En Çok Gol Yarı | deneysel | Hayır | 8 | motor | 1.0903 | 0.6576 | 0.0805 | — |
| En Çok Gol Yarı | deneysel | Hayır | 8 | nesine | 1.0929 | 0.6582 | 0.0538 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 37 | meta | 0.6152 | 0.4269 | 0.1799 | — |
| Ev 1.5 | deneysel | Hayır | 37 | motor | 0.6152 | 0.4269 | 0.1798 | — |
| Ev 1.5 | deneysel | Hayır | 37 | nesine | 0.5953 | 0.4132 | 0.1356 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 9 | meta | 1.2015 | 0.6845 | 0.1246 | — |
| Gol Aralığı | deneysel | Hayır | 9 | motor | 1.2014 | 0.6849 | 0.1262 | — |
| Gol Aralığı | deneysel | Hayır | 9 | nesine | 1.2019 | 0.6887 | 0.2621 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 1 | meta | 1.1482 | 0.7203 | 0.4438 | — |
| Hnd(+1) | deneysel | Hayır | 1 | motor | 1.1472 | 0.7193 | 0.4429 | — |
| Hnd(+1) | deneysel | Hayır | 1 | nesine | 1.1288 | 0.7207 | 0.4687 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 12 | meta | 1.2632 | 0.7892 | 0.2397 | — |
| Hnd(-1) | deneysel | Hayır | 12 | motor | 1.2627 | 0.7889 | 0.2394 | — |
| Hnd(-1) | deneysel | Hayır | 12 | nesine | 1.3483 | 0.8518 | 0.3213 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 49 | meta | 0.7081 | 0.5145 | 0.0779 | — |
| KG | deneysel | Hayır | 49 | motor | 0.7082 | 0.5146 | 0.0780 | — |
| KG | deneysel | Hayır | 49 | nesine | 0.7281 | 0.5327 | 0.1065 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 109 | meta | 0.9977 | 0.6066 | 0.1202 | — |
| MS | deneysel | Hayır | 109 | motor | 0.9973 | 0.6065 | 0.1205 | — |
| MS | deneysel | Hayır | 109 | nesine | 1.0153 | 0.6202 | 0.1597 | — |
| MS | deneysel | Evet | 8 | meta | 1.0529 | 0.6374 | 0.2457 | — |
| MS | deneysel | Evet | 8 | motor | 1.0564 | 0.6429 | 0.3825 | — |
| MS | deneysel | Evet | 8 | nesine | 1.0668 | 0.6494 | 0.3991 | — |
| MS | deneysel | Evet | 8 | pro | 1.0498 | 0.6326 | 0.2660 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 57 | meta | 1.5968 | 0.7690 | 0.1527 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 57 | motor | 1.5968 | 0.7690 | 0.1527 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 57 | nesine | 1.6222 | 0.7813 | 0.1788 | — |
| MS & KG | deneysel | Hayır | 9 | meta | 1.7679 | 0.8320 | 0.5242 | — |
| MS & KG | deneysel | Hayır | 9 | motor | 1.7704 | 0.8327 | 0.5248 | — |
| MS & KG | deneysel | Hayır | 9 | nesine | 1.8385 | 0.8530 | 0.2864 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 35 | meta | 1.0358 | 0.6380 | 0.0805 | — |
| İY | deneysel | Hayır | 35 | motor | 1.0354 | 0.6380 | 0.0805 | — |
| İY | deneysel | Hayır | 35 | nesine | 1.0393 | 0.6474 | 0.1231 | — |
| İY 1.5 | deneysel | Hayır | 42 | meta | 0.6300 | 0.4373 | 0.1118 | — |
| İY 1.5 | deneysel | Hayır | 42 | motor | 0.6301 | 0.4374 | 0.1119 | — |
| İY 1.5 | deneysel | Hayır | 42 | nesine | 0.6205 | 0.4276 | 0.1585 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 57 | meta | 0.4588 | 0.2841 | 0.0947 | — |
| İY KG | yetersiz_ornek | Hayır | 57 | motor | 0.4588 | 0.2841 | 0.0947 | — |
| İY KG | yetersiz_ornek | Hayır | 57 | nesine | 0.4512 | 0.2797 | 0.0556 | — |
| İY/MS | deneysel | Hayır | 35 | meta | 2.0030 | 0.8532 | 0.1139 | — |
| İY/MS | deneysel | Hayır | 35 | motor | 2.0026 | 0.8528 | 0.1125 | — |
| İY/MS | deneysel | Hayır | 35 | nesine | 2.0153 | 0.8669 | 0.1498 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 15 | 0.7710 | 0.7258 | 0.5211 | 0.5179 |
| 2.5 | 33 | 0.7311 | 0.7075 | 0.5343 | 0.5134 |
| 2.5 & KG | 31 | 1.2277 | 1.1839 | 0.6746 | 0.6647 |
| 2Y | 33 | 1.1060 | 1.0566 | 0.6933 | 0.6503 |
| 2Y KG | 25 | 0.5146 | 0.5003 | 0.3206 | 0.3153 |
| 3.5 | 28 | 0.6152 | 0.5759 | 0.4160 | 0.3873 |
| 4.5 | 14 | 0.7309 | 0.6706 | 0.5018 | 0.4736 |
| KG | 34 | 0.6809 | 0.6816 | 0.4887 | 0.4882 |
| MS | 30 | 1.1349 | 1.0292 | 0.6962 | 0.6303 |
| MS & 2.5 | 23 | 1.5570 | 1.5062 | 0.7727 | 0.7418 |
| İY | 17 | 1.0536 | 1.0783 | 0.6548 | 0.6685 |
| İY 1.5 | 27 | 0.6716 | 0.6584 | 0.4750 | 0.4650 |
| İY KG | 18 | 0.4659 | 0.4681 | 0.2879 | 0.2897 |
| İY/MS | 17 | 1.9104 | 1.8520 | 0.8431 | 0.8249 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 15/40 | 10/15 | 9/15 | 9/15 | 0.7710 / 0.7258 / 0.8381 | 0.5211 / 0.5179 / 0.5749 |
| 2.5 | 33/112 | 18/33 | 18/33 | 18/33 | 0.7311 / 0.7075 / 0.7193 | 0.5343 / 0.5134 / 0.5231 |
| 2.5 & KG | 31/76 | 13/31 | 14/31 | 13/31 | 1.2277 / 1.1839 / 1.1814 | 0.6746 / 0.6647 / 0.6637 |
| 2Y | 33/122 | 12/33 | 14/33 | 13/33 | 1.1060 / 1.0566 / 1.0624 | 0.6933 / 0.6503 / 0.6560 |
| 2Y KG | 25/97 | 21/25 | 21/25 | 21/25 | 0.5146 / 0.5003 / 0.4776 | 0.3206 / 0.3153 / 0.2946 |
| 3.5 | 28/79 | 21/28 | 21/28 | 21/28 | 0.6152 / 0.5759 / 0.5462 | 0.4160 / 0.3873 / 0.3641 |
| 4.5 | 14/37 | 9/14 | 9/14 | 9/14 | 0.7309 / 0.6706 / 0.7976 | 0.5018 / 0.4736 / 0.5437 |
| Dep 1.5 | 0/66 | — | — | — | — | — |
| En Çok Gol Yarı | 0/74 | — | — | — | — | — |
| Ev 1.5 | 0/91 | — | — | — | — | — |
| Gol Aralığı | 0/77 | — | — | — | — | — |
| Hnd(+1) | 0/54 | — | — | — | — | — |
| Hnd(-1) | 0/85 | — | — | — | — | — |
| KG | 34/125 | 18/34 | 20/34 | 21/34 | 0.6809 / 0.6816 / 0.6766 | 0.4887 / 0.4882 / 0.4834 |
| MS | 30/117 | 17/30 | 14/30 | 14/30 | 1.1349 / 1.0292 / 1.0495 | 0.6962 / 0.6303 / 0.6468 |
| MS & 2.5 | 23/57 | 7/23 | 8/23 | 8/23 | 1.5570 / 1.5062 / 1.5055 | 0.7727 / 0.7418 / 0.7476 |
| MS & KG | 0/76 | — | — | — | — | — |
| İY | 17/35 | 7/17 | 6/17 | 5/17 | 1.0536 / 1.0783 / 1.0899 | 0.6548 / 0.6685 / 0.6843 |
| İY 1.5 | 27/97 | 17/27 | 17/27 | 17/27 | 0.6716 / 0.6584 / 0.6627 | 0.4750 / 0.4650 / 0.4676 |
| İY KG | 18/57 | 15/18 | 15/18 | 15/18 | 0.4659 / 0.4681 / 0.4716 | 0.2879 / 0.2897 / 0.2859 |
| İY/MS | 17/35 | 5/17 | 4/17 | 4/17 | 1.9104 / 1.8520 / 1.8477 | 0.8431 / 0.8249 / 0.8374 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 15 | 10/15 | 9/15 | 9/15 |
| 2.5 | 33 | 18/33 | 18/33 | 18/33 |
| 2.5 & KG | 31 | 13/31 | 14/31 | 13/31 |
| 2Y | 33 | 12/33 | 14/33 | 13/33 |
| 2Y KG | 25 | 21/25 | 21/25 | 21/25 |
| 3.5 | 28 | 21/28 | 21/28 | 21/28 |
| 4.5 | 14 | 9/14 | 9/14 | 9/14 |
| KG | 34 | 18/34 | 20/34 | 21/34 |
| MS | 30 | 17/30 | 14/30 | 14/30 |
| MS & 2.5 | 23 | 7/23 | 8/23 | 8/23 |
| İY | 17 | 7/17 | 6/17 | 5/17 |
| İY 1.5 | 27 | 17/27 | 17/27 | 17/27 |
| İY KG | 18 | 15/18 | 15/18 | 15/18 |
| İY/MS | 17 | 5/17 | 4/17 | 4/17 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 26 | 69.2% | 0.1589 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 33.3% | 0.2608 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 18 | 66.7% | 0.0813 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2390 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 65 | 49.2% | 0.1063 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 24 | 58.3% | 0.0602 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 2 | 0.0% | 0.5540 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 3 | 66.7% | 0.1741 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 4 | 0.0% | 0.4056 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 4 | 50.0% | 0.2552 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 9 | 77.8% | 0.3256 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 13 | 46.2% | 0.3065 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 19 | 42.1% | 0.0378 |
| 2Y | deneysel | Hayır | 2.2–3 | 5 | 20.0% | 0.1701 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 40 | 77.5% | 0.0453 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3362 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 3 | 66.7% | 0.0549 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1498 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0853 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 27 | 70.4% | 0.1387 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 2 | 100.0% | 0.3214 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6787 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4112 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 1 | 100.0% | 0.5493 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1707 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 7 | 100.0% | 0.2633 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 6 | 66.7% | 0.0224 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 12 | 58.3% | 0.3392 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 12 | 66.7% | 0.1294 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 7 | 28.6% | 0.1765 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 2 | 50.0% | 0.0569 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4438 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.5509 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 5 | 20.0% | 0.2580 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 2 | 100.0% | 0.5839 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.6230 |
| KG | deneysel | Hayır | 1.25–1.3 | 4 | 25.0% | 0.3801 |
| KG | deneysel | Hayır | 1.3–1.5 | 25 | 52.0% | 0.0633 |
| KG | deneysel | Hayır | 1.5–1.8 | 19 | 68.4% | 0.1557 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 20 | 75.0% | 0.0677 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 17 | 41.2% | 0.1774 |
| MS | deneysel | Hayır | 1.5–1.8 | 31 | 51.6% | 0.1687 |
| MS | deneysel | Hayır | 1.8–2.2 | 31 | 38.7% | 0.0644 |
| MS | deneysel | Hayır | 2.2–3 | 4 | 0.0% | 0.3610 |
| MS | deneysel | Evet | 1–1.25 | 1 | 0.0% | 0.6365 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 100.0% | 0.4305 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 7 | 28.6% | 0.4783 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.0510 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 28 | 25.0% | 0.1230 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 6 | 16.7% | 0.0819 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5045 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 2 | 50.0% | 0.4865 |
| MS & KG | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.4272 |
| MS & KG | deneysel | Hayır | 3–5 | 2 | 100.0% | 0.7660 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0682 |
| İY | deneysel | Hayır | 1.5–1.8 | 8 | 25.0% | 0.3501 |
| İY | deneysel | Hayır | 1.8–2.2 | 21 | 38.1% | 0.0296 |
| İY | deneysel | Hayır | 2.2–3 | 4 | 50.0% | 0.1222 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 6 | 50.0% | 0.1680 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1004 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 27 | 77.8% | 0.1812 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.0818 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 55 | 83.6% | 0.0929 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 7 | 28.6% | 0.1796 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 6 | 16.7% | 0.2168 |
| İY/MS | deneysel | Hayır | 2.2–3 | 14 | 35.7% | 0.0905 |
| İY/MS | deneysel | Hayır | 3–5 | 7 | 0.0% | 0.2428 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 40 | 26 | 14 | 65.0% | 100.0% |
| 1.5 | Temel motor | 40 | 26 | 14 | 65.0% | 100.0% |
| 1.5 | Nesine | 40 | 26 | 14 | 65.0% | 100.0% |
| 1.5 | İlk Motor | 15 | 10 | 5 | 66.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 15 | 9 | 6 | 60.0% | 100.0% |
| 2.5 | Meta | 112 | 60 | 52 | 53.6% | 100.0% |
| 2.5 | Temel motor | 112 | 60 | 52 | 53.6% | 100.0% |
| 2.5 | Nesine | 112 | 59 | 53 | 52.7% | 100.0% |
| 2.5 | İlk Motor | 33 | 18 | 15 | 54.5% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 33 | 18 | 15 | 54.5% | 100.0% |
| 2.5 & KG | Meta | 76 | 27 | 49 | 35.5% | 100.0% |
| 2.5 & KG | Temel motor | 76 | 27 | 49 | 35.5% | 100.0% |
| 2.5 & KG | Nesine | 76 | 26 | 50 | 34.2% | 100.0% |
| 2.5 & KG | İlk Motor | 31 | 13 | 18 | 41.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 31 | 14 | 17 | 45.2% | 100.0% |
| 2Y | Meta | 122 | 57 | 65 | 46.7% | 100.0% |
| 2Y | Temel motor | 122 | 57 | 65 | 46.7% | 100.0% |
| 2Y | Nesine | 122 | 57 | 65 | 46.7% | 100.0% |
| 2Y | İlk Motor | 33 | 12 | 21 | 36.4% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 33 | 14 | 19 | 42.4% | 100.0% |
| 2Y KG | Meta | 97 | 76 | 21 | 78.4% | 100.0% |
| 2Y KG | Temel motor | 97 | 76 | 21 | 78.4% | 100.0% |
| 2Y KG | Nesine | 97 | 76 | 21 | 78.4% | 100.0% |
| 2Y KG | İlk Motor | 25 | 21 | 4 | 84.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 25 | 21 | 4 | 84.0% | 100.0% |
| 3.5 | Meta | 79 | 58 | 21 | 73.4% | 100.0% |
| 3.5 | Temel motor | 79 | 58 | 21 | 73.4% | 100.0% |
| 3.5 | Nesine | 79 | 58 | 21 | 73.4% | 100.0% |
| 3.5 | İlk Motor | 28 | 21 | 7 | 75.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 28 | 21 | 7 | 75.0% | 100.0% |
| 4.5 | Meta | 37 | 26 | 11 | 70.3% | 100.0% |
| 4.5 | Temel motor | 37 | 26 | 11 | 70.3% | 100.0% |
| 4.5 | Nesine | 37 | 26 | 11 | 70.3% | 100.0% |
| 4.5 | İlk Motor | 14 | 9 | 5 | 64.3% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 14 | 9 | 5 | 64.3% | 100.0% |
| Dep 1.5 | Meta | 66 | 42 | 24 | 63.6% | 100.0% |
| Dep 1.5 | Temel motor | 66 | 42 | 24 | 63.6% | 100.0% |
| Dep 1.5 | Nesine | 66 | 42 | 24 | 63.6% | 100.0% |
| En Çok Gol Yarı | Meta | 74 | 33 | 41 | 44.6% | 100.0% |
| En Çok Gol Yarı | Temel motor | 74 | 33 | 41 | 44.6% | 100.0% |
| En Çok Gol Yarı | Nesine | 74 | 33 | 41 | 44.6% | 100.0% |
| Ev 1.5 | Meta | 91 | 64 | 27 | 70.3% | 100.0% |
| Ev 1.5 | Temel motor | 91 | 64 | 27 | 70.3% | 100.0% |
| Ev 1.5 | Nesine | 91 | 64 | 27 | 70.3% | 100.0% |
| Gol Aralığı | Meta | 77 | 32 | 45 | 41.6% | 100.0% |
| Gol Aralığı | Temel motor | 77 | 32 | 45 | 41.6% | 100.0% |
| Gol Aralığı | Nesine | 77 | 32 | 45 | 41.6% | 100.0% |
| Hnd(+1) | Meta | 54 | 33 | 21 | 61.1% | 100.0% |
| Hnd(+1) | Temel motor | 54 | 33 | 21 | 61.1% | 100.0% |
| Hnd(+1) | Nesine | 54 | 34 | 20 | 63.0% | 100.0% |
| Hnd(-1) | Meta | 85 | 44 | 41 | 51.8% | 100.0% |
| Hnd(-1) | Temel motor | 85 | 44 | 41 | 51.8% | 100.0% |
| Hnd(-1) | Nesine | 85 | 45 | 40 | 52.9% | 100.0% |
| KG | Meta | 125 | 73 | 52 | 58.4% | 100.0% |
| KG | Temel motor | 125 | 73 | 52 | 58.4% | 100.0% |
| KG | Nesine | 125 | 70 | 55 | 56.0% | 100.0% |
| KG | İlk Motor | 34 | 18 | 16 | 52.9% | 100.0% |
| KG | Temel motor (aynı maçlar) | 34 | 20 | 14 | 58.8% | 100.0% |
| MS | Meta | 117 | 55 | 62 | 47.0% | 100.0% |
| MS | Temel motor | 117 | 55 | 62 | 47.0% | 100.0% |
| MS | Nesine | 117 | 55 | 62 | 47.0% | 100.0% |
| MS | İlk Motor | 30 | 17 | 13 | 56.7% | 100.0% |
| MS | Temel motor (aynı maçlar) | 30 | 14 | 16 | 46.7% | 100.0% |
| MS | Pro | 8 | 4 | 4 | 50.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 8 | 3 | 5 | 37.5% | 100.0% |
| MS & 2.5 | Meta | 57 | 19 | 38 | 33.3% | 100.0% |
| MS & 2.5 | Temel motor | 57 | 19 | 38 | 33.3% | 100.0% |
| MS & 2.5 | Nesine | 57 | 19 | 38 | 33.3% | 100.0% |
| MS & 2.5 | İlk Motor | 23 | 7 | 16 | 30.4% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 23 | 8 | 15 | 34.8% | 100.0% |
| MS & KG | Meta | 76 | 26 | 50 | 34.2% | 100.0% |
| MS & KG | Temel motor | 76 | 26 | 50 | 34.2% | 100.0% |
| MS & KG | Nesine | 76 | 21 | 55 | 27.6% | 100.0% |
| İY | Meta | 35 | 13 | 22 | 37.1% | 100.0% |
| İY | Temel motor | 35 | 13 | 22 | 37.1% | 100.0% |
| İY | Nesine | 35 | 12 | 23 | 34.3% | 100.0% |
| İY | İlk Motor | 17 | 7 | 10 | 41.2% | 100.0% |
| İY | Temel motor (aynı maçlar) | 17 | 6 | 11 | 35.3% | 100.0% |
| İY 1.5 | Meta | 97 | 67 | 30 | 69.1% | 100.0% |
| İY 1.5 | Temel motor | 97 | 67 | 30 | 69.1% | 100.0% |
| İY 1.5 | Nesine | 97 | 67 | 30 | 69.1% | 100.0% |
| İY 1.5 | İlk Motor | 27 | 17 | 10 | 63.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 27 | 17 | 10 | 63.0% | 100.0% |
| İY KG | Meta | 57 | 47 | 10 | 82.5% | 100.0% |
| İY KG | Temel motor | 57 | 47 | 10 | 82.5% | 100.0% |
| İY KG | Nesine | 57 | 47 | 10 | 82.5% | 100.0% |
| İY KG | İlk Motor | 18 | 15 | 3 | 83.3% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 18 | 15 | 3 | 83.3% | 100.0% |
| İY/MS | Meta | 35 | 8 | 27 | 22.9% | 100.0% |
| İY/MS | Temel motor | 35 | 8 | 27 | 22.9% | 100.0% |
| İY/MS | Nesine | 35 | 8 | 27 | 22.9% | 100.0% |
| İY/MS | İlk Motor | 17 | 5 | 12 | 29.4% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 17 | 4 | 13 | 23.5% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
