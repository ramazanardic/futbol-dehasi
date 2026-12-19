# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 3300 tekil maç-pazar kaydı · 2092 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 50 | meta | 0.6277 | 0.4329 | 0.0683 | — |
| 1.5 | yetersiz_ornek | Hayır | 50 | motor | 0.6277 | 0.4329 | 0.0683 | — |
| 1.5 | yetersiz_ornek | Hayır | 50 | nesine | 0.6823 | 0.4603 | 0.1123 | — |
| 2.5 | deneysel | Hayır | 138 | meta | 0.7052 | 0.5111 | 0.0727 | — |
| 2.5 | deneysel | Hayır | 138 | motor | 0.7051 | 0.5111 | 0.0728 | — |
| 2.5 | deneysel | Hayır | 138 | nesine | 0.7245 | 0.5261 | 0.1132 | — |
| 2.5 & KG | deneysel | Hayır | 35 | meta | 1.2539 | 0.6870 | 0.0942 | — |
| 2.5 & KG | deneysel | Hayır | 35 | motor | 1.2541 | 0.6871 | 0.0947 | — |
| 2.5 & KG | deneysel | Hayır | 35 | nesine | 1.2811 | 0.6995 | 0.1701 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 80 | meta | 1.0076 | 0.6063 | 0.1474 | — |
| 2Y | deneysel | Hayır | 80 | motor | 1.0076 | 0.6063 | 0.1324 | — |
| 2Y | deneysel | Hayır | 80 | nesine | 1.0159 | 0.6072 | 0.0778 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 67 | meta | 0.5581 | 0.3708 | 0.0535 | — |
| 2Y KG | deneysel | Hayır | 67 | motor | 0.5583 | 0.3709 | 0.0539 | — |
| 2Y KG | deneysel | Hayır | 67 | nesine | 0.5632 | 0.3709 | 0.0754 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 34 | meta | 0.6530 | 0.4615 | 0.0737 | — |
| 3.5 | deneysel | Hayır | 34 | motor | 0.6529 | 0.4614 | 0.0736 | — |
| 3.5 | deneysel | Hayır | 34 | nesine | 0.6555 | 0.4628 | 0.1289 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 50 | meta | 0.6046 | 0.4146 | 0.1088 | — |
| 4.5 | yetersiz_ornek | Hayır | 50 | motor | 0.6046 | 0.4146 | 0.1088 | — |
| 4.5 | yetersiz_ornek | Hayır | 50 | nesine | 0.6414 | 0.4360 | 0.1630 | — |
| Dep 1.5 | deneysel | Hayır | 30 | meta | 0.6003 | 0.4101 | 0.1446 | — |
| Dep 1.5 | deneysel | Hayır | 30 | motor | 0.6001 | 0.4100 | 0.1444 | — |
| Dep 1.5 | deneysel | Hayır | 30 | nesine | 0.5815 | 0.3938 | 0.1007 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 34 | meta | 1.1028 | 0.6677 | 0.0725 | — |
| En Çok Gol Yarı | deneysel | Hayır | 34 | motor | 1.1028 | 0.6677 | 0.0723 | — |
| En Çok Gol Yarı | deneysel | Hayır | 34 | nesine | 1.1148 | 0.6746 | 0.0601 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 63 | meta | 0.6222 | 0.4334 | 0.1811 | — |
| Ev 1.5 | deneysel | Hayır | 63 | motor | 0.6223 | 0.4335 | 0.1811 | — |
| Ev 1.5 | deneysel | Hayır | 63 | nesine | 0.6055 | 0.4217 | 0.0724 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 35 | meta | 1.2482 | 0.6704 | 0.0443 | — |
| Gol Aralığı | deneysel | Hayır | 35 | motor | 1.2493 | 0.6705 | 0.0429 | — |
| Gol Aralığı | deneysel | Hayır | 35 | nesine | 1.2537 | 0.6678 | 0.1006 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 22 | meta | 0.7775 | 0.4401 | 0.1887 | — |
| Hnd(+1) | deneysel | Hayır | 22 | motor | 0.7782 | 0.4406 | 0.1893 | — |
| Hnd(+1) | deneysel | Hayır | 22 | nesine | 0.7534 | 0.4264 | 0.2593 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 31 | meta | 1.0669 | 0.6501 | 0.1504 | — |
| Hnd(-1) | deneysel | Hayır | 31 | motor | 1.0668 | 0.6500 | 0.1504 | — |
| Hnd(-1) | deneysel | Hayır | 31 | nesine | 1.1053 | 0.6752 | 0.2507 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 77 | meta | 0.6892 | 0.4961 | 0.0636 | — |
| KG | deneysel | Hayır | 77 | motor | 0.6892 | 0.4961 | 0.0714 | — |
| KG | deneysel | Hayır | 77 | nesine | 0.7043 | 0.5098 | 0.0735 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 137 | meta | 0.9864 | 0.5967 | 0.0747 | — |
| MS | deneysel | Hayır | 137 | motor | 0.9859 | 0.5965 | 0.0789 | — |
| MS | deneysel | Hayır | 137 | nesine | 0.9984 | 0.6068 | 0.1204 | — |
| MS | deneysel | Evet | 10 | meta | 0.9830 | 0.5868 | 0.1879 | — |
| MS | deneysel | Evet | 10 | motor | 0.9820 | 0.5883 | 0.2968 | — |
| MS | deneysel | Evet | 10 | nesine | 0.9801 | 0.5860 | 0.3084 | — |
| MS | deneysel | Evet | 10 | pro | 0.9971 | 0.5959 | 0.1380 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 77 | meta | 1.6107 | 0.7751 | 0.1636 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 77 | motor | 1.6107 | 0.7751 | 0.1636 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 77 | nesine | 1.6330 | 0.7860 | 0.1499 | — |
| MS & KG | deneysel | Hayır | 35 | meta | 1.5671 | 0.7676 | 0.1012 | — |
| MS & KG | deneysel | Hayır | 35 | motor | 1.5661 | 0.7675 | 0.1181 | — |
| MS & KG | deneysel | Hayır | 35 | nesine | 1.5741 | 0.7704 | 0.0413 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 53 | meta | 1.0292 | 0.6259 | 0.0387 | — |
| İY | deneysel | Hayır | 53 | motor | 1.0290 | 0.6259 | 0.0384 | — |
| İY | deneysel | Hayır | 53 | nesine | 1.0322 | 0.6309 | 0.1051 | — |
| İY 1.5 | deneysel | Hayır | 66 | meta | 0.6583 | 0.4657 | 0.0380 | — |
| İY 1.5 | deneysel | Hayır | 66 | motor | 0.6583 | 0.4656 | 0.0501 | — |
| İY 1.5 | deneysel | Hayır | 66 | nesine | 0.6572 | 0.4644 | 0.0591 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 77 | meta | 0.4797 | 0.3013 | 0.0605 | — |
| İY KG | yetersiz_ornek | Hayır | 77 | motor | 0.4797 | 0.3013 | 0.0605 | — |
| İY KG | yetersiz_ornek | Hayır | 77 | nesine | 0.4897 | 0.3033 | 0.0605 | — |
| İY/MS | deneysel | Hayır | 53 | meta | 1.9381 | 0.8137 | 0.0539 | — |
| İY/MS | deneysel | Hayır | 53 | motor | 1.9381 | 0.8136 | 0.0535 | — |
| İY/MS | deneysel | Hayır | 53 | nesine | 1.9521 | 0.8184 | 0.0533 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 21 | 0.6661 | 0.6428 | 0.4413 | 0.4456 |
| 2.5 | 51 | 0.7269 | 0.6894 | 0.5260 | 0.4946 |
| 2.5 & KG | 49 | 1.2049 | 1.1519 | 0.6617 | 0.6404 |
| 2Y | 51 | 1.0367 | 1.0165 | 0.6352 | 0.6179 |
| 2Y KG | 41 | 0.5906 | 0.5698 | 0.3948 | 0.3811 |
| 3.5 | 46 | 0.6581 | 0.6181 | 0.4607 | 0.4290 |
| 4.5 | 25 | 0.6384 | 0.6357 | 0.4318 | 0.4423 |
| KG | 52 | 0.6774 | 0.6662 | 0.4839 | 0.4736 |
| MS | 48 | 1.0145 | 0.9777 | 0.6142 | 0.5908 |
| MS & 2.5 | 41 | 1.5941 | 1.5579 | 0.7645 | 0.7595 |
| İY | 34 | 0.9623 | 1.0428 | 0.5772 | 0.6319 |
| İY 1.5 | 45 | 0.6554 | 0.6547 | 0.4617 | 0.4624 |
| İY KG | 33 | 0.4402 | 0.4340 | 0.2630 | 0.2570 |
| İY/MS | 34 | 1.8087 | 1.8410 | 0.7575 | 0.7818 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 21/50 | 15/21 | 14/21 | 14/21 | 0.6661 / 0.6428 / 0.7098 | 0.4413 / 0.4456 / 0.4804 |
| 2.5 | 51/138 | 29/51 | 31/51 | 31/51 | 0.7269 / 0.6894 / 0.7012 | 0.5260 / 0.4946 / 0.5021 |
| 2.5 & KG | 49/102 | 21/49 | 25/49 | 24/49 | 1.2049 / 1.1519 / 1.1490 | 0.6617 / 0.6404 / 0.6385 |
| 2Y | 51/151 | 22/51 | 23/51 | 23/51 | 1.0367 / 1.0165 / 1.0166 | 0.6352 / 0.6179 / 0.6189 |
| 2Y KG | 41/121 | 31/41 | 31/41 | 31/41 | 0.5906 / 0.5698 / 0.5647 | 0.3948 / 0.3811 / 0.3749 |
| 3.5 | 46/106 | 30/46 | 30/46 | 30/46 | 0.6581 / 0.6181 / 0.6022 | 0.4607 / 0.4290 / 0.4187 |
| 4.5 | 25/50 | 18/25 | 17/25 | 17/25 | 0.6384 / 0.6357 / 0.7045 | 0.4318 / 0.4423 / 0.4805 |
| Dep 1.5 | 0/92 | — | — | — | — | — |
| En Çok Gol Yarı | 0/100 | — | — | — | — | — |
| Ev 1.5 | 0/117 | — | — | — | — | — |
| Gol Aralığı | 0/103 | — | — | — | — | — |
| Hnd(+1) | 0/75 | — | — | — | — | — |
| Hnd(-1) | 0/104 | — | — | — | — | — |
| KG | 52/153 | 28/52 | 32/52 | 33/52 | 0.6774 / 0.6662 / 0.6618 | 0.4839 / 0.4736 / 0.4696 |
| MS | 48/147 | 27/48 | 24/48 | 24/48 | 1.0145 / 0.9777 / 0.9837 | 0.6142 / 0.5908 / 0.5979 |
| MS & 2.5 | 41/77 | 13/41 | 12/41 | 12/41 | 1.5941 / 1.5579 / 1.5645 | 0.7645 / 0.7595 / 0.7660 |
| MS & KG | 0/102 | — | — | — | — | — |
| İY | 34/53 | 18/34 | 18/34 | 16/34 | 0.9623 / 1.0428 / 1.0479 | 0.5772 / 0.6319 / 0.6367 |
| İY 1.5 | 45/121 | 27/45 | 27/45 | 28/45 | 0.6554 / 0.6547 / 0.6501 | 0.4617 / 0.4624 / 0.4583 |
| İY KG | 33/77 | 29/33 | 29/33 | 29/33 | 0.4402 / 0.4340 / 0.4153 | 0.2630 / 0.2570 / 0.2364 |
| İY/MS | 34/53 | 13/34 | 12/34 | 12/34 | 1.8087 / 1.8410 / 1.8481 | 0.7575 / 0.7818 / 0.7811 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 21 | 15/21 | 14/21 | 14/21 |
| 2.5 | 51 | 29/51 | 31/51 | 31/51 |
| 2.5 & KG | 49 | 21/49 | 25/49 | 24/49 |
| 2Y | 51 | 22/51 | 23/51 | 23/51 |
| 2Y KG | 41 | 31/41 | 31/41 | 31/41 |
| 3.5 | 46 | 30/46 | 30/46 | 30/46 |
| 4.5 | 25 | 18/25 | 17/25 | 17/25 |
| KG | 52 | 28/52 | 32/52 | 33/52 |
| MS | 48 | 27/48 | 24/48 | 24/48 |
| MS & 2.5 | 41 | 13/41 | 12/41 | 12/41 |
| İY | 34 | 18/34 | 18/34 | 16/34 |
| İY 1.5 | 45 | 27/45 | 27/45 | 28/45 |
| İY KG | 33 | 29/33 | 29/33 | 29/33 |
| İY/MS | 34 | 13/34 | 12/34 | 12/34 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 36 | 72.2% | 0.0607 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 33.3% | 0.2608 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 26 | 65.4% | 0.0641 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 7 | 57.1% | 0.0740 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 77 | 49.4% | 0.0960 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 28 | 57.1% | 0.0476 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1842 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 15 | 46.7% | 0.0105 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 9 | 22.2% | 0.1862 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 6 | 50.0% | 0.2441 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 12 | 83.3% | 0.2711 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 17 | 52.9% | 0.1802 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 36 | 30.6% | 0.1083 |
| 2Y | deneysel | Hayır | 2.2–3 | 8 | 25.0% | 0.1102 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 55 | 76.4% | 0.0389 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1456 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1022 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 12 | 66.7% | 0.0640 |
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
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 9 | 88.9% | 0.1856 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1461 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 11 | 81.8% | 0.2357 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 4 | 75.0% | 0.2384 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 15 | 46.7% | 0.0020 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 19 | 36.8% | 0.1314 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 11 | 90.9% | 0.1764 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 9 | 66.7% | 0.0236 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 23 | 60.9% | 0.2730 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 20 | 70.0% | 0.1700 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 18 | 50.0% | 0.0338 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 16 | 50.0% | 0.0808 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3499 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 8 | 75.0% | 0.1445 |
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
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 9 | 22.2% | 0.3283 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 12 | 58.3% | 0.1324 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 4 | 100.0% | 0.5987 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1470 |
| KG | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2272 |
| KG | deneysel | Hayır | 1.3–1.5 | 36 | 50.0% | 0.0863 |
| KG | deneysel | Hayır | 1.5–1.8 | 25 | 72.0% | 0.1905 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 23 | 78.3% | 0.0537 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 23 | 52.2% | 0.0689 |
| MS | deneysel | Hayır | 1.5–1.8 | 38 | 44.7% | 0.1025 |
| MS | deneysel | Hayır | 1.8–2.2 | 41 | 41.5% | 0.0556 |
| MS | deneysel | Hayır | 2.2–3 | 6 | 16.7% | 0.1963 |
| MS | deneysel | Evet | 1–1.25 | 1 | 0.0% | 0.6365 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 3 | 100.0% | 0.4800 |
| MS | deneysel | Evet | 1.8–2.2 | 5 | 20.0% | 0.2388 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 12 | 25.0% | 0.1581 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 37 | 21.6% | 0.1146 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 8 | 12.5% | 0.1213 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.5068 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 5 | 40.0% | 0.0982 |
| MS & KG | deneysel | Hayır | 2.2–3 | 16 | 31.2% | 0.1722 |
| MS & KG | deneysel | Hayır | 3–5 | 12 | 25.0% | 0.0219 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1036 |
| İY | deneysel | Hayır | 1.5–1.8 | 12 | 50.0% | 0.1356 |
| İY | deneysel | Hayır | 1.8–2.2 | 33 | 42.4% | 0.0399 |
| İY | deneysel | Hayır | 2.2–3 | 5 | 60.0% | 0.2264 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 10 | 60.0% | 0.1355 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 7 | 57.1% | 0.0731 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 35 | 68.6% | 0.0885 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 14 | 50.0% | 0.0208 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 75 | 82.7% | 0.0660 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2450 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.0577 |
| İY/MS | deneysel | Hayır | 2.2–3 | 25 | 32.0% | 0.1149 |
| İY/MS | deneysel | Hayır | 3–5 | 9 | 11.1% | 0.1269 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 50 | 34 | 16 | 68.0% | 100.0% |
| 1.5 | Temel motor | 50 | 34 | 16 | 68.0% | 100.0% |
| 1.5 | Nesine | 50 | 34 | 16 | 68.0% | 100.0% |
| 1.5 | İlk Motor | 21 | 15 | 6 | 71.4% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 21 | 14 | 7 | 66.7% | 100.0% |
| 2.5 | Meta | 138 | 75 | 63 | 54.3% | 100.0% |
| 2.5 | Temel motor | 138 | 75 | 63 | 54.3% | 100.0% |
| 2.5 | Nesine | 138 | 74 | 64 | 53.6% | 100.0% |
| 2.5 | İlk Motor | 51 | 29 | 22 | 56.9% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 51 | 31 | 20 | 60.8% | 100.0% |
| 2.5 & KG | Meta | 102 | 39 | 63 | 38.2% | 100.0% |
| 2.5 & KG | Temel motor | 102 | 39 | 63 | 38.2% | 100.0% |
| 2.5 & KG | Nesine | 102 | 38 | 64 | 37.3% | 100.0% |
| 2.5 & KG | İlk Motor | 49 | 21 | 28 | 42.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 49 | 25 | 24 | 51.0% | 100.0% |
| 2Y | Meta | 151 | 68 | 83 | 45.0% | 100.0% |
| 2Y | Temel motor | 151 | 68 | 83 | 45.0% | 100.0% |
| 2Y | Nesine | 151 | 70 | 81 | 46.4% | 100.0% |
| 2Y | İlk Motor | 51 | 22 | 29 | 43.1% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 51 | 23 | 28 | 45.1% | 100.0% |
| 2Y KG | Meta | 121 | 93 | 28 | 76.9% | 100.0% |
| 2Y KG | Temel motor | 121 | 93 | 28 | 76.9% | 100.0% |
| 2Y KG | Nesine | 121 | 93 | 28 | 76.9% | 100.0% |
| 2Y KG | İlk Motor | 41 | 31 | 10 | 75.6% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 41 | 31 | 10 | 75.6% | 100.0% |
| 3.5 | Meta | 106 | 74 | 32 | 69.8% | 100.0% |
| 3.5 | Temel motor | 106 | 74 | 32 | 69.8% | 100.0% |
| 3.5 | Nesine | 106 | 74 | 32 | 69.8% | 100.0% |
| 3.5 | İlk Motor | 46 | 30 | 16 | 65.2% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 46 | 30 | 16 | 65.2% | 100.0% |
| 4.5 | Meta | 50 | 35 | 15 | 70.0% | 100.0% |
| 4.5 | Temel motor | 50 | 35 | 15 | 70.0% | 100.0% |
| 4.5 | Nesine | 50 | 35 | 15 | 70.0% | 100.0% |
| 4.5 | İlk Motor | 25 | 18 | 7 | 72.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 25 | 17 | 8 | 68.0% | 100.0% |
| Dep 1.5 | Meta | 92 | 62 | 30 | 67.4% | 100.0% |
| Dep 1.5 | Temel motor | 92 | 62 | 30 | 67.4% | 100.0% |
| Dep 1.5 | Nesine | 92 | 61 | 31 | 66.3% | 100.0% |
| En Çok Gol Yarı | Meta | 100 | 43 | 57 | 43.0% | 100.0% |
| En Çok Gol Yarı | Temel motor | 100 | 43 | 57 | 43.0% | 100.0% |
| En Çok Gol Yarı | Nesine | 100 | 43 | 57 | 43.0% | 100.0% |
| Ev 1.5 | Meta | 117 | 82 | 35 | 70.1% | 100.0% |
| Ev 1.5 | Temel motor | 117 | 82 | 35 | 70.1% | 100.0% |
| Ev 1.5 | Nesine | 117 | 80 | 37 | 68.4% | 100.0% |
| Gol Aralığı | Meta | 103 | 46 | 57 | 44.7% | 100.0% |
| Gol Aralığı | Temel motor | 103 | 46 | 57 | 44.7% | 100.0% |
| Gol Aralığı | Nesine | 103 | 46 | 57 | 44.7% | 100.0% |
| Hnd(+1) | Meta | 75 | 48 | 27 | 64.0% | 100.0% |
| Hnd(+1) | Temel motor | 75 | 48 | 27 | 64.0% | 100.0% |
| Hnd(+1) | Nesine | 75 | 49 | 26 | 65.3% | 100.0% |
| Hnd(-1) | Meta | 104 | 57 | 47 | 54.8% | 100.0% |
| Hnd(-1) | Temel motor | 104 | 57 | 47 | 54.8% | 100.0% |
| Hnd(-1) | Nesine | 104 | 58 | 46 | 55.8% | 100.0% |
| KG | Meta | 153 | 91 | 62 | 59.5% | 100.0% |
| KG | Temel motor | 153 | 91 | 62 | 59.5% | 100.0% |
| KG | Nesine | 153 | 88 | 65 | 57.5% | 100.0% |
| KG | İlk Motor | 52 | 28 | 24 | 53.8% | 100.0% |
| KG | Temel motor (aynı maçlar) | 52 | 32 | 20 | 61.5% | 100.0% |
| MS | Meta | 147 | 72 | 75 | 49.0% | 100.0% |
| MS | Temel motor | 147 | 72 | 75 | 49.0% | 100.0% |
| MS | Nesine | 147 | 72 | 75 | 49.0% | 100.0% |
| MS | İlk Motor | 48 | 27 | 21 | 56.2% | 100.0% |
| MS | Temel motor (aynı maçlar) | 48 | 24 | 24 | 50.0% | 100.0% |
| MS | Pro | 10 | 6 | 4 | 60.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 10 | 5 | 5 | 50.0% | 100.0% |
| MS & 2.5 | Meta | 77 | 23 | 54 | 29.9% | 100.0% |
| MS & 2.5 | Temel motor | 77 | 23 | 54 | 29.9% | 100.0% |
| MS & 2.5 | Nesine | 77 | 23 | 54 | 29.9% | 100.0% |
| MS & 2.5 | İlk Motor | 41 | 13 | 28 | 31.7% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 41 | 12 | 29 | 29.3% | 100.0% |
| MS & KG | Meta | 102 | 33 | 69 | 32.4% | 100.0% |
| MS & KG | Temel motor | 102 | 33 | 69 | 32.4% | 100.0% |
| MS & KG | Nesine | 102 | 27 | 75 | 26.5% | 100.0% |
| İY | Meta | 53 | 25 | 28 | 47.2% | 100.0% |
| İY | Temel motor | 53 | 25 | 28 | 47.2% | 100.0% |
| İY | Nesine | 53 | 23 | 30 | 43.4% | 100.0% |
| İY | İlk Motor | 34 | 18 | 16 | 52.9% | 100.0% |
| İY | Temel motor (aynı maçlar) | 34 | 18 | 16 | 52.9% | 100.0% |
| İY 1.5 | Meta | 121 | 78 | 43 | 64.5% | 100.0% |
| İY 1.5 | Temel motor | 121 | 78 | 43 | 64.5% | 100.0% |
| İY 1.5 | Nesine | 121 | 79 | 42 | 65.3% | 100.0% |
| İY 1.5 | İlk Motor | 45 | 27 | 18 | 60.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 45 | 27 | 18 | 60.0% | 100.0% |
| İY KG | Meta | 77 | 63 | 14 | 81.8% | 100.0% |
| İY KG | Temel motor | 77 | 63 | 14 | 81.8% | 100.0% |
| İY KG | Nesine | 77 | 63 | 14 | 81.8% | 100.0% |
| İY KG | İlk Motor | 33 | 29 | 4 | 87.9% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 33 | 29 | 4 | 87.9% | 100.0% |
| İY/MS | Meta | 53 | 17 | 36 | 32.1% | 100.0% |
| İY/MS | Temel motor | 53 | 17 | 36 | 32.1% | 100.0% |
| İY/MS | Nesine | 53 | 17 | 36 | 32.1% | 100.0% |
| İY/MS | İlk Motor | 34 | 13 | 21 | 38.2% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 34 | 12 | 22 | 35.3% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
