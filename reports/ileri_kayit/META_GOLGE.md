# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 2534 tekil maç-pazar kaydı · 1644 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 41 | meta | 0.6485 | 0.4517 | 0.1242 | — |
| 1.5 | yetersiz_ornek | Hayır | 41 | motor | 0.6485 | 0.4517 | 0.1242 | — |
| 1.5 | yetersiz_ornek | Hayır | 41 | nesine | 0.7108 | 0.4834 | 0.1410 | — |
| 2.5 | deneysel | Hayır | 114 | meta | 0.7038 | 0.5103 | 0.0936 | — |
| 2.5 | deneysel | Hayır | 114 | motor | 0.7038 | 0.5103 | 0.0936 | — |
| 2.5 | deneysel | Hayır | 114 | nesine | 0.7228 | 0.5256 | 0.1262 | — |
| 2.5 & KG | deneysel | Hayır | 11 | meta | 1.2345 | 0.6880 | 0.2718 | — |
| 2.5 & KG | deneysel | Hayır | 11 | motor | 1.2340 | 0.6878 | 0.2721 | — |
| 2.5 & KG | deneysel | Hayır | 11 | nesine | 1.2752 | 0.7082 | 0.3190 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 53 | meta | 1.0053 | 0.6030 | 0.2031 | — |
| 2Y | deneysel | Hayır | 53 | motor | 1.0055 | 0.6031 | 0.1805 | — |
| 2Y | deneysel | Hayır | 53 | nesine | 1.0195 | 0.6047 | 0.1159 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 45 | meta | 0.5303 | 0.3456 | 0.0817 | — |
| 2Y KG | deneysel | Hayır | 45 | motor | 0.5305 | 0.3458 | 0.0821 | — |
| 2Y KG | deneysel | Hayır | 45 | nesine | 0.5328 | 0.3444 | 0.0810 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 9 | meta | 0.6524 | 0.4599 | 0.0787 | — |
| 3.5 | deneysel | Hayır | 9 | motor | 0.6523 | 0.4598 | 0.0789 | — |
| 3.5 | deneysel | Hayır | 9 | nesine | 0.6533 | 0.4587 | 0.0873 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 38 | meta | 0.6247 | 0.4329 | 0.1019 | — |
| 4.5 | yetersiz_ornek | Hayır | 38 | motor | 0.6247 | 0.4329 | 0.1019 | — |
| 4.5 | yetersiz_ornek | Hayır | 38 | nesine | 0.6860 | 0.4699 | 0.1867 | — |
| Dep 1.5 | deneysel | Hayır | 6 | meta | 0.5628 | 0.3719 | 0.1871 | — |
| Dep 1.5 | deneysel | Hayır | 6 | motor | 0.5627 | 0.3718 | 0.1868 | — |
| Dep 1.5 | deneysel | Hayır | 6 | nesine | 0.5259 | 0.3397 | 0.2132 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 10 | meta | 1.0770 | 0.6483 | 0.0645 | — |
| En Çok Gol Yarı | deneysel | Hayır | 10 | motor | 1.0771 | 0.6483 | 0.0647 | — |
| En Çok Gol Yarı | deneysel | Hayır | 10 | nesine | 1.0810 | 0.6501 | 0.0467 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 39 | meta | 0.6132 | 0.4247 | 0.1739 | — |
| Ev 1.5 | deneysel | Hayır | 39 | motor | 0.6132 | 0.4248 | 0.1739 | — |
| Ev 1.5 | deneysel | Hayır | 39 | nesine | 0.5927 | 0.4103 | 0.1076 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 11 | meta | 1.2128 | 0.6837 | 0.0889 | — |
| Gol Aralığı | deneysel | Hayır | 11 | motor | 1.2127 | 0.6840 | 0.0904 | — |
| Gol Aralığı | deneysel | Hayır | 11 | nesine | 1.2120 | 0.6858 | 0.2948 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 3 | meta | 0.9831 | 0.6010 | 0.4513 | — |
| Hnd(+1) | deneysel | Hayır | 3 | motor | 0.9825 | 0.6003 | 0.4510 | — |
| Hnd(+1) | deneysel | Hayır | 3 | nesine | 0.9568 | 0.5974 | 0.4452 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 14 | meta | 1.1404 | 0.7004 | 0.2529 | — |
| Hnd(-1) | deneysel | Hayır | 14 | motor | 1.1399 | 0.7001 | 0.2525 | — |
| Hnd(-1) | deneysel | Hayır | 14 | nesine | 1.1949 | 0.7427 | 0.3095 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 51 | meta | 0.6991 | 0.5059 | 0.0896 | — |
| KG | deneysel | Hayır | 51 | motor | 0.6992 | 0.5060 | 0.0896 | — |
| KG | deneysel | Hayır | 51 | nesine | 0.7166 | 0.5221 | 0.0889 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 110 | meta | 1.0001 | 0.6082 | 0.1224 | — |
| MS | deneysel | Hayır | 110 | motor | 0.9997 | 0.6080 | 0.1227 | — |
| MS | deneysel | Hayır | 110 | nesine | 1.0181 | 0.6219 | 0.1616 | — |
| MS | deneysel | Evet | 9 | meta | 1.0238 | 0.6167 | 0.1577 | — |
| MS | deneysel | Evet | 9 | motor | 1.0251 | 0.6202 | 0.2801 | — |
| MS | deneysel | Evet | 9 | nesine | 1.0301 | 0.6229 | 0.2969 | — |
| MS | deneysel | Evet | 9 | pro | 1.0282 | 0.6184 | 0.1726 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 58 | meta | 1.5866 | 0.7643 | 0.1391 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 58 | motor | 1.5866 | 0.7643 | 0.1391 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 58 | nesine | 1.6106 | 0.7759 | 0.1652 | — |
| MS & KG | deneysel | Hayır | 11 | meta | 1.7016 | 0.8068 | 0.5653 | — |
| MS & KG | deneysel | Hayır | 11 | motor | 1.7032 | 0.8073 | 0.5656 | — |
| MS & KG | deneysel | Hayır | 11 | nesine | 1.7554 | 0.8223 | 0.2061 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 36 | meta | 1.0343 | 0.6367 | 0.0956 | — |
| İY | deneysel | Hayır | 36 | motor | 1.0339 | 0.6366 | 0.0956 | — |
| İY | deneysel | Hayır | 36 | nesine | 1.0365 | 0.6449 | 0.1028 | — |
| İY 1.5 | deneysel | Hayır | 43 | meta | 0.6318 | 0.4391 | 0.0974 | — |
| İY 1.5 | deneysel | Hayır | 43 | motor | 0.6319 | 0.4391 | 0.0975 | — |
| İY 1.5 | deneysel | Hayır | 43 | nesine | 0.6228 | 0.4298 | 0.1667 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 58 | meta | 0.4574 | 0.2825 | 0.0877 | — |
| İY KG | yetersiz_ornek | Hayır | 58 | motor | 0.4574 | 0.2825 | 0.0877 | — |
| İY KG | yetersiz_ornek | Hayır | 58 | nesine | 0.4484 | 0.2770 | 0.0504 | — |
| İY/MS | deneysel | Hayır | 36 | meta | 1.9826 | 0.8461 | 0.0946 | — |
| İY/MS | deneysel | Hayır | 36 | motor | 1.9822 | 0.8457 | 0.0943 | — |
| İY/MS | deneysel | Hayır | 36 | nesine | 1.9917 | 0.8582 | 0.1419 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 15 | 0.7710 | 0.7258 | 0.5211 | 0.5179 |
| 2.5 | 34 | 0.7146 | 0.6962 | 0.5200 | 0.5028 |
| 2.5 & KG | 32 | 1.2023 | 1.1617 | 0.6587 | 0.6500 |
| 2Y | 34 | 1.0860 | 1.0513 | 0.6782 | 0.6462 |
| 2Y KG | 26 | 0.5274 | 0.5155 | 0.3335 | 0.3301 |
| 3.5 | 29 | 0.6072 | 0.5793 | 0.4086 | 0.3905 |
| 4.5 | 15 | 0.7289 | 0.7033 | 0.5022 | 0.5050 |
| KG | 35 | 0.6715 | 0.6719 | 0.4797 | 0.4791 |
| MS | 31 | 1.1070 | 1.0210 | 0.6764 | 0.6241 |
| MS & 2.5 | 24 | 1.5082 | 1.4854 | 0.7457 | 0.7317 |
| İY | 18 | 1.0244 | 1.0729 | 0.6327 | 0.6641 |
| İY 1.5 | 28 | 0.6649 | 0.6601 | 0.4685 | 0.4667 |
| İY KG | 19 | 0.4632 | 0.4631 | 0.2848 | 0.2846 |
| İY/MS | 18 | 1.8385 | 1.8197 | 0.8104 | 0.8124 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 15/41 | 10/15 | 9/15 | 9/15 | 0.7710 / 0.7258 / 0.8381 | 0.5211 / 0.5179 / 0.5749 |
| 2.5 | 34/114 | 19/34 | 19/34 | 19/34 | 0.7146 / 0.6962 / 0.7053 | 0.5200 / 0.5028 / 0.5105 |
| 2.5 & KG | 32/78 | 14/32 | 15/32 | 14/32 | 1.2023 / 1.1617 / 1.1558 | 0.6587 / 0.6500 / 0.6471 |
| 2Y | 34/124 | 13/34 | 15/34 | 14/34 | 1.0860 / 1.0513 / 1.0573 | 0.6782 / 0.6462 / 0.6519 |
| 2Y KG | 26/99 | 21/26 | 21/26 | 21/26 | 0.5274 / 0.5155 / 0.4967 | 0.3335 / 0.3301 / 0.3130 |
| 3.5 | 29/81 | 22/29 | 22/29 | 22/29 | 0.6072 / 0.5793 / 0.5503 | 0.4086 / 0.3905 / 0.3678 |
| 4.5 | 15/38 | 9/15 | 9/15 | 9/15 | 0.7289 / 0.7033 / 0.8370 | 0.5022 / 0.5050 / 0.5826 |
| Dep 1.5 | 0/68 | — | — | — | — | — |
| En Çok Gol Yarı | 0/76 | — | — | — | — | — |
| Ev 1.5 | 0/93 | — | — | — | — | — |
| Gol Aralığı | 0/79 | — | — | — | — | — |
| Hnd(+1) | 0/56 | — | — | — | — | — |
| Hnd(-1) | 0/87 | — | — | — | — | — |
| KG | 35/127 | 19/35 | 21/35 | 22/35 | 0.6715 / 0.6719 / 0.6643 | 0.4797 / 0.4791 / 0.4723 |
| MS | 31/119 | 18/31 | 15/31 | 15/31 | 1.1070 / 1.0210 / 1.0394 | 0.6764 / 0.6241 / 0.6392 |
| MS & 2.5 | 24/58 | 8/24 | 9/24 | 9/24 | 1.5082 / 1.4854 / 1.4821 | 0.7457 / 0.7317 / 0.7359 |
| MS & KG | 0/78 | — | — | — | — | — |
| İY | 18/36 | 8/18 | 7/18 | 6/18 | 1.0244 / 1.0729 / 1.0814 | 0.6327 / 0.6641 / 0.6772 |
| İY 1.5 | 28/98 | 18/28 | 17/28 | 17/28 | 0.6649 / 0.6601 / 0.6647 | 0.4685 / 0.4667 / 0.4696 |
| İY KG | 19/58 | 16/19 | 16/19 | 16/19 | 0.4632 / 0.4631 / 0.4618 | 0.2848 / 0.2846 / 0.2774 |
| İY/MS | 18/36 | 6/18 | 5/18 | 5/18 | 1.8385 / 1.8197 / 1.8099 | 0.8104 / 0.8124 / 0.8217 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 15 | 10/15 | 9/15 | 9/15 |
| 2.5 | 34 | 19/34 | 19/34 | 19/34 |
| 2.5 & KG | 32 | 14/32 | 15/32 | 14/32 |
| 2Y | 34 | 13/34 | 15/34 | 14/34 |
| 2Y KG | 26 | 21/26 | 21/26 | 21/26 |
| 3.5 | 29 | 22/29 | 22/29 | 22/29 |
| 4.5 | 15 | 9/15 | 9/15 | 9/15 |
| KG | 35 | 19/35 | 21/35 | 22/35 |
| MS | 31 | 18/31 | 15/31 | 15/31 |
| MS & 2.5 | 24 | 8/24 | 9/24 | 9/24 |
| İY | 18 | 8/18 | 7/18 | 6/18 |
| İY 1.5 | 28 | 18/28 | 17/28 | 17/28 |
| İY KG | 19 | 16/19 | 16/19 | 16/19 |
| İY/MS | 18 | 6/18 | 5/18 | 5/18 |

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
| 2.5 | deneysel | Hayır | 1.3–1.5 | 65 | 49.2% | 0.1063 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0768 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.4951 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 3 | 66.7% | 0.1741 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 5 | 0.0% | 0.4054 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 4 | 50.0% | 0.2552 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 9 | 77.8% | 0.3256 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 13 | 46.2% | 0.3065 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 21 | 42.9% | 0.0797 |
| 2Y | deneysel | Hayır | 2.2–3 | 5 | 20.0% | 0.1701 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 41 | 78.0% | 0.0506 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3362 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5920 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 4 | 75.0% | 0.0225 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1498 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0853 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4892 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 28 | 67.9% | 0.1116 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 2 | 100.0% | 0.3214 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1546 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 2 | 100.0% | 0.3946 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 2 | 100.0% | 0.5359 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 8 | 37.5% | 0.2041 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 7 | 100.0% | 0.2633 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 7 | 71.4% | 0.0721 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 12 | 58.3% | 0.3392 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 13 | 69.2% | 0.1577 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 8 | 37.5% | 0.0888 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 3 | 33.3% | 0.1649 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3695 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5407 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4438 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3015 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3619 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.5509 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 5 | 20.0% | 0.2580 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 2 | 100.0% | 0.5839 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 2 | 50.0% | 0.4570 |
| KG | deneysel | Hayır | 1.25–1.3 | 4 | 25.0% | 0.3801 |
| KG | deneysel | Hayır | 1.3–1.5 | 25 | 52.0% | 0.0633 |
| KG | deneysel | Hayır | 1.5–1.8 | 20 | 70.0% | 0.1708 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 20 | 75.0% | 0.0677 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 17 | 41.2% | 0.1774 |
| MS | deneysel | Hayır | 1.5–1.8 | 31 | 51.6% | 0.1687 |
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
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 29 | 27.6% | 0.0968 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 6 | 16.7% | 0.0819 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5045 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 2 | 50.0% | 0.4865 |
| MS & KG | deneysel | Hayır | 2.2–3 | 5 | 40.0% | 0.4826 |
| MS & KG | deneysel | Hayır | 3–5 | 3 | 100.0% | 0.7759 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0682 |
| İY | deneysel | Hayır | 1.5–1.8 | 8 | 25.0% | 0.3501 |
| İY | deneysel | Hayır | 1.8–2.2 | 22 | 40.9% | 0.0132 |
| İY | deneysel | Hayır | 2.2–3 | 4 | 50.0% | 0.1222 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 6 | 50.0% | 0.1680 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1004 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 27 | 77.8% | 0.1812 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0161 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 56 | 83.9% | 0.0856 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 7 | 28.6% | 0.1796 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 6 | 16.7% | 0.2168 |
| İY/MS | deneysel | Hayır | 2.2–3 | 15 | 40.0% | 0.1324 |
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
| 2.5 | Meta | 114 | 62 | 52 | 54.4% | 100.0% |
| 2.5 | Temel motor | 114 | 62 | 52 | 54.4% | 100.0% |
| 2.5 | Nesine | 114 | 61 | 53 | 53.5% | 100.0% |
| 2.5 | İlk Motor | 34 | 19 | 15 | 55.9% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 34 | 19 | 15 | 55.9% | 100.0% |
| 2.5 & KG | Meta | 78 | 28 | 50 | 35.9% | 100.0% |
| 2.5 & KG | Temel motor | 78 | 28 | 50 | 35.9% | 100.0% |
| 2.5 & KG | Nesine | 78 | 27 | 51 | 34.6% | 100.0% |
| 2.5 & KG | İlk Motor | 32 | 14 | 18 | 43.8% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 32 | 15 | 17 | 46.9% | 100.0% |
| 2Y | Meta | 124 | 58 | 66 | 46.8% | 100.0% |
| 2Y | Temel motor | 124 | 58 | 66 | 46.8% | 100.0% |
| 2Y | Nesine | 124 | 58 | 66 | 46.8% | 100.0% |
| 2Y | İlk Motor | 34 | 13 | 21 | 38.2% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 34 | 15 | 19 | 44.1% | 100.0% |
| 2Y KG | Meta | 99 | 77 | 22 | 77.8% | 100.0% |
| 2Y KG | Temel motor | 99 | 77 | 22 | 77.8% | 100.0% |
| 2Y KG | Nesine | 99 | 77 | 22 | 77.8% | 100.0% |
| 2Y KG | İlk Motor | 26 | 21 | 5 | 80.8% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 26 | 21 | 5 | 80.8% | 100.0% |
| 3.5 | Meta | 81 | 60 | 21 | 74.1% | 100.0% |
| 3.5 | Temel motor | 81 | 60 | 21 | 74.1% | 100.0% |
| 3.5 | Nesine | 81 | 60 | 21 | 74.1% | 100.0% |
| 3.5 | İlk Motor | 29 | 22 | 7 | 75.9% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 29 | 22 | 7 | 75.9% | 100.0% |
| 4.5 | Meta | 38 | 26 | 12 | 68.4% | 100.0% |
| 4.5 | Temel motor | 38 | 26 | 12 | 68.4% | 100.0% |
| 4.5 | Nesine | 38 | 26 | 12 | 68.4% | 100.0% |
| 4.5 | İlk Motor | 15 | 9 | 6 | 60.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 15 | 9 | 6 | 60.0% | 100.0% |
| Dep 1.5 | Meta | 68 | 44 | 24 | 64.7% | 100.0% |
| Dep 1.5 | Temel motor | 68 | 44 | 24 | 64.7% | 100.0% |
| Dep 1.5 | Nesine | 68 | 44 | 24 | 64.7% | 100.0% |
| En Çok Gol Yarı | Meta | 76 | 34 | 42 | 44.7% | 100.0% |
| En Çok Gol Yarı | Temel motor | 76 | 34 | 42 | 44.7% | 100.0% |
| En Çok Gol Yarı | Nesine | 76 | 34 | 42 | 44.7% | 100.0% |
| Ev 1.5 | Meta | 93 | 66 | 27 | 71.0% | 100.0% |
| Ev 1.5 | Temel motor | 93 | 66 | 27 | 71.0% | 100.0% |
| Ev 1.5 | Nesine | 93 | 65 | 28 | 69.9% | 100.0% |
| Gol Aralığı | Meta | 79 | 33 | 46 | 41.8% | 100.0% |
| Gol Aralığı | Temel motor | 79 | 33 | 46 | 41.8% | 100.0% |
| Gol Aralığı | Nesine | 79 | 33 | 46 | 41.8% | 100.0% |
| Hnd(+1) | Meta | 56 | 34 | 22 | 60.7% | 100.0% |
| Hnd(+1) | Temel motor | 56 | 34 | 22 | 60.7% | 100.0% |
| Hnd(+1) | Nesine | 56 | 35 | 21 | 62.5% | 100.0% |
| Hnd(-1) | Meta | 87 | 46 | 41 | 52.9% | 100.0% |
| Hnd(-1) | Temel motor | 87 | 46 | 41 | 52.9% | 100.0% |
| Hnd(-1) | Nesine | 87 | 47 | 40 | 54.0% | 100.0% |
| KG | Meta | 127 | 75 | 52 | 59.1% | 100.0% |
| KG | Temel motor | 127 | 75 | 52 | 59.1% | 100.0% |
| KG | Nesine | 127 | 72 | 55 | 56.7% | 100.0% |
| KG | İlk Motor | 35 | 19 | 16 | 54.3% | 100.0% |
| KG | Temel motor (aynı maçlar) | 35 | 21 | 14 | 60.0% | 100.0% |
| MS | Meta | 119 | 56 | 63 | 47.1% | 100.0% |
| MS | Temel motor | 119 | 56 | 63 | 47.1% | 100.0% |
| MS | Nesine | 119 | 56 | 63 | 47.1% | 100.0% |
| MS | İlk Motor | 31 | 18 | 13 | 58.1% | 100.0% |
| MS | Temel motor (aynı maçlar) | 31 | 15 | 16 | 48.4% | 100.0% |
| MS | Pro | 9 | 5 | 4 | 55.6% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 9 | 4 | 5 | 44.4% | 100.0% |
| MS & 2.5 | Meta | 58 | 20 | 38 | 34.5% | 100.0% |
| MS & 2.5 | Temel motor | 58 | 20 | 38 | 34.5% | 100.0% |
| MS & 2.5 | Nesine | 58 | 20 | 38 | 34.5% | 100.0% |
| MS & 2.5 | İlk Motor | 24 | 8 | 16 | 33.3% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 24 | 9 | 15 | 37.5% | 100.0% |
| MS & KG | Meta | 78 | 28 | 50 | 35.9% | 100.0% |
| MS & KG | Temel motor | 78 | 28 | 50 | 35.9% | 100.0% |
| MS & KG | Nesine | 78 | 22 | 56 | 28.2% | 100.0% |
| İY | Meta | 36 | 14 | 22 | 38.9% | 100.0% |
| İY | Temel motor | 36 | 14 | 22 | 38.9% | 100.0% |
| İY | Nesine | 36 | 13 | 23 | 36.1% | 100.0% |
| İY | İlk Motor | 18 | 8 | 10 | 44.4% | 100.0% |
| İY | Temel motor (aynı maçlar) | 18 | 7 | 11 | 38.9% | 100.0% |
| İY 1.5 | Meta | 98 | 67 | 31 | 68.4% | 100.0% |
| İY 1.5 | Temel motor | 98 | 67 | 31 | 68.4% | 100.0% |
| İY 1.5 | Nesine | 98 | 67 | 31 | 68.4% | 100.0% |
| İY 1.5 | İlk Motor | 28 | 18 | 10 | 64.3% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 28 | 17 | 11 | 60.7% | 100.0% |
| İY KG | Meta | 58 | 48 | 10 | 82.8% | 100.0% |
| İY KG | Temel motor | 58 | 48 | 10 | 82.8% | 100.0% |
| İY KG | Nesine | 58 | 48 | 10 | 82.8% | 100.0% |
| İY KG | İlk Motor | 19 | 16 | 3 | 84.2% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 19 | 16 | 3 | 84.2% | 100.0% |
| İY/MS | Meta | 36 | 9 | 27 | 25.0% | 100.0% |
| İY/MS | Temel motor | 36 | 9 | 27 | 25.0% | 100.0% |
| İY/MS | Nesine | 36 | 9 | 27 | 25.0% | 100.0% |
| İY/MS | İlk Motor | 18 | 6 | 12 | 33.3% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 18 | 5 | 13 | 27.8% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
