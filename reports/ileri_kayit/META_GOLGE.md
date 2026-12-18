# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 2534 tekil maç-pazar kaydı · 1927 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 44 | meta | 0.6223 | 0.4284 | 0.0999 | — |
| 1.5 | yetersiz_ornek | Hayır | 44 | motor | 0.6223 | 0.4284 | 0.0999 | — |
| 1.5 | yetersiz_ornek | Hayır | 44 | nesine | 0.6719 | 0.4532 | 0.1317 | — |
| 2.5 | deneysel | Hayır | 129 | meta | 0.7055 | 0.5117 | 0.0785 | — |
| 2.5 | deneysel | Hayır | 129 | motor | 0.7054 | 0.5117 | 0.0785 | — |
| 2.5 | deneysel | Hayır | 129 | nesine | 0.7239 | 0.5265 | 0.1149 | — |
| 2.5 & KG | deneysel | Hayır | 26 | meta | 1.2488 | 0.6886 | 0.1187 | — |
| 2.5 & KG | deneysel | Hayır | 26 | motor | 1.2489 | 0.6887 | 0.1192 | — |
| 2.5 & KG | deneysel | Hayır | 26 | nesine | 1.2744 | 0.7011 | 0.2226 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 68 | meta | 1.0148 | 0.6097 | 0.1449 | — |
| 2Y | deneysel | Hayır | 68 | motor | 1.0149 | 0.6097 | 0.1273 | — |
| 2Y | deneysel | Hayır | 68 | nesine | 1.0231 | 0.6090 | 0.0681 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 59 | meta | 0.5345 | 0.3492 | 0.0779 | — |
| 2Y KG | deneysel | Hayır | 59 | motor | 0.5347 | 0.3494 | 0.0783 | — |
| 2Y KG | deneysel | Hayır | 59 | nesine | 0.5268 | 0.3407 | 0.0692 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 25 | meta | 0.6401 | 0.4489 | 0.0195 | — |
| 3.5 | deneysel | Hayır | 25 | motor | 0.6402 | 0.4489 | 0.0199 | — |
| 3.5 | deneysel | Hayır | 25 | nesine | 0.6280 | 0.4382 | 0.0740 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 47 | meta | 0.5963 | 0.4075 | 0.0854 | — |
| 4.5 | yetersiz_ornek | Hayır | 47 | motor | 0.5963 | 0.4075 | 0.0854 | — |
| 4.5 | yetersiz_ornek | Hayır | 47 | nesine | 0.6309 | 0.4279 | 0.1541 | — |
| Dep 1.5 | deneysel | Hayır | 21 | meta | 0.5974 | 0.4072 | 0.1474 | — |
| Dep 1.5 | deneysel | Hayır | 21 | motor | 0.5973 | 0.4071 | 0.1472 | — |
| Dep 1.5 | deneysel | Hayır | 21 | nesine | 0.5733 | 0.3871 | 0.0735 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 25 | meta | 1.1004 | 0.6677 | 0.0970 | — |
| En Çok Gol Yarı | deneysel | Hayır | 25 | motor | 1.1004 | 0.6676 | 0.0968 | — |
| En Çok Gol Yarı | deneysel | Hayır | 25 | nesine | 1.1116 | 0.6748 | 0.0716 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 56 | meta | 0.6278 | 0.4381 | 0.1697 | — |
| Ev 1.5 | deneysel | Hayır | 56 | motor | 0.6278 | 0.4381 | 0.1697 | — |
| Ev 1.5 | deneysel | Hayır | 56 | nesine | 0.6095 | 0.4245 | 0.0930 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 26 | meta | 1.1828 | 0.6419 | 0.0977 | — |
| Gol Aralığı | deneysel | Hayır | 26 | motor | 1.1829 | 0.6417 | 0.0962 | — |
| Gol Aralığı | deneysel | Hayır | 26 | nesine | 1.1730 | 0.6349 | 0.0729 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 14 | meta | 0.9260 | 0.5479 | 0.3123 | — |
| Hnd(+1) | deneysel | Hayır | 14 | motor | 0.9259 | 0.5478 | 0.3120 | — |
| Hnd(+1) | deneysel | Hayır | 14 | nesine | 0.9477 | 0.5631 | 0.3934 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 26 | meta | 1.0367 | 0.6264 | 0.1770 | — |
| Hnd(-1) | deneysel | Hayır | 26 | motor | 1.0366 | 0.6263 | 0.1770 | — |
| Hnd(-1) | deneysel | Hayır | 26 | nesine | 1.0519 | 0.6382 | 0.1880 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 68 | meta | 0.6869 | 0.4937 | 0.0550 | — |
| KG | deneysel | Hayır | 68 | motor | 0.6870 | 0.4938 | 0.0639 | — |
| KG | deneysel | Hayır | 68 | nesine | 0.7017 | 0.5068 | 0.0781 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 127 | meta | 0.9919 | 0.6005 | 0.0931 | — |
| MS | deneysel | Hayır | 127 | motor | 0.9915 | 0.6004 | 0.0951 | — |
| MS | deneysel | Hayır | 127 | nesine | 1.0053 | 0.6112 | 0.1384 | — |
| MS | deneysel | Evet | 10 | meta | 0.9830 | 0.5868 | 0.1879 | — |
| MS | deneysel | Evet | 10 | motor | 0.9820 | 0.5883 | 0.2968 | — |
| MS | deneysel | Evet | 10 | nesine | 0.9801 | 0.5860 | 0.3084 | — |
| MS | deneysel | Evet | 10 | pro | 0.9971 | 0.5959 | 0.1380 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 70 | meta | 1.6041 | 0.7715 | 0.1441 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 70 | motor | 1.6041 | 0.7715 | 0.1441 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 70 | nesine | 1.6240 | 0.7815 | 0.1611 | — |
| MS & KG | deneysel | Hayır | 26 | meta | 1.5717 | 0.7649 | 0.1737 | — |
| MS & KG | deneysel | Hayır | 26 | motor | 1.5710 | 0.7648 | 0.1736 | — |
| MS & KG | deneysel | Hayır | 26 | nesine | 1.5763 | 0.7648 | 0.0587 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 46 | meta | 1.0244 | 0.6267 | 0.0269 | — |
| İY | deneysel | Hayır | 46 | motor | 1.0240 | 0.6266 | 0.0265 | — |
| İY | deneysel | Hayır | 46 | nesine | 1.0240 | 0.6319 | 0.1458 | — |
| İY 1.5 | deneysel | Hayır | 58 | meta | 0.6632 | 0.4702 | 0.0546 | — |
| İY 1.5 | deneysel | Hayır | 58 | motor | 0.6632 | 0.4702 | 0.0684 | — |
| İY 1.5 | deneysel | Hayır | 58 | nesine | 0.6647 | 0.4708 | 0.0504 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 72 | meta | 0.4932 | 0.3135 | 0.0481 | — |
| İY KG | yetersiz_ornek | Hayır | 72 | motor | 0.4932 | 0.3135 | 0.0481 | — |
| İY KG | yetersiz_ornek | Hayır | 72 | nesine | 0.5116 | 0.3204 | 0.0653 | — |
| İY/MS | deneysel | Hayır | 46 | meta | 1.9294 | 0.8205 | 0.0469 | — |
| İY/MS | deneysel | Hayır | 46 | motor | 1.9294 | 0.8204 | 0.0465 | — |
| İY/MS | deneysel | Hayır | 46 | nesine | 1.9316 | 0.8261 | 0.0682 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 18 | 0.6787 | 0.6490 | 0.4473 | 0.4499 |
| 2.5 | 45 | 0.7327 | 0.6924 | 0.5329 | 0.4985 |
| 2.5 & KG | 43 | 1.2122 | 1.1557 | 0.6686 | 0.6437 |
| 2Y | 45 | 1.0745 | 1.0445 | 0.6630 | 0.6381 |
| 2Y KG | 36 | 0.5691 | 0.5427 | 0.3739 | 0.3560 |
| 3.5 | 40 | 0.6495 | 0.6081 | 0.4513 | 0.4186 |
| 4.5 | 22 | 0.6431 | 0.6221 | 0.4347 | 0.4308 |
| KG | 46 | 0.6852 | 0.6654 | 0.4909 | 0.4726 |
| MS | 42 | 1.0488 | 0.9946 | 0.6359 | 0.6016 |
| MS & 2.5 | 35 | 1.5974 | 1.5468 | 0.7643 | 0.7536 |
| İY | 28 | 0.9601 | 1.0428 | 0.5819 | 0.6379 |
| İY 1.5 | 39 | 0.6716 | 0.6687 | 0.4765 | 0.4754 |
| İY KG | 29 | 0.4583 | 0.4535 | 0.2791 | 0.2743 |
| İY/MS | 28 | 1.7728 | 1.7909 | 0.7626 | 0.7826 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 18/44 | 13/18 | 12/18 | 12/18 | 0.6787 / 0.6490 / 0.7220 | 0.4473 / 0.4499 / 0.4857 |
| 2.5 | 45/129 | 25/45 | 26/45 | 26/45 | 0.7327 / 0.6924 / 0.7021 | 0.5329 / 0.4985 / 0.5062 |
| 2.5 & KG | 43/93 | 18/43 | 21/43 | 20/43 | 1.2122 / 1.1557 / 1.1506 | 0.6686 / 0.6437 / 0.6411 |
| 2Y | 45/139 | 18/45 | 19/45 | 19/45 | 1.0745 / 1.0445 / 1.0472 | 0.6630 / 0.6381 / 0.6410 |
| 2Y KG | 36/113 | 28/36 | 28/36 | 28/36 | 0.5691 / 0.5427 / 0.5249 | 0.3739 / 0.3560 / 0.3406 |
| 3.5 | 40/97 | 27/40 | 28/40 | 28/40 | 0.6495 / 0.6081 / 0.5879 | 0.4513 / 0.4186 / 0.4034 |
| 4.5 | 22/47 | 15/22 | 15/22 | 15/22 | 0.6431 / 0.6221 / 0.6905 | 0.4347 / 0.4308 / 0.4691 |
| Dep 1.5 | 0/83 | — | — | — | — | — |
| En Çok Gol Yarı | 0/91 | — | — | — | — | — |
| Ev 1.5 | 0/110 | — | — | — | — | — |
| Gol Aralığı | 0/94 | — | — | — | — | — |
| Hnd(+1) | 0/67 | — | — | — | — | — |
| Hnd(-1) | 0/99 | — | — | — | — | — |
| KG | 46/144 | 24/46 | 28/46 | 29/46 | 0.6852 / 0.6654 / 0.6587 | 0.4909 / 0.4726 / 0.4661 |
| MS | 42/137 | 24/42 | 21/42 | 21/42 | 1.0488 / 0.9946 / 1.0015 | 0.6359 / 0.6016 / 0.6086 |
| MS & 2.5 | 35/70 | 11/35 | 11/35 | 11/35 | 1.5974 / 1.5468 / 1.5471 | 0.7643 / 0.7536 / 0.7579 |
| MS & KG | 0/93 | — | — | — | — | — |
| İY | 28/46 | 15/28 | 14/28 | 12/28 | 0.9601 / 1.0428 / 1.0449 | 0.5819 / 0.6379 / 0.6443 |
| İY 1.5 | 39/113 | 23/39 | 23/39 | 24/39 | 0.6716 / 0.6687 / 0.6713 | 0.4765 / 0.4754 / 0.4768 |
| İY KG | 29/72 | 25/29 | 25/29 | 25/29 | 0.4583 / 0.4535 / 0.4473 | 0.2791 / 0.2743 / 0.2604 |
| İY/MS | 28/46 | 11/28 | 10/28 | 10/28 | 1.7728 / 1.7909 / 1.7761 | 0.7626 / 0.7826 / 0.7819 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 18 | 13/18 | 12/18 | 12/18 |
| 2.5 | 45 | 25/45 | 26/45 | 26/45 |
| 2.5 & KG | 43 | 18/43 | 21/43 | 20/43 |
| 2Y | 45 | 18/45 | 19/45 | 19/45 |
| 2Y KG | 36 | 28/36 | 28/36 | 28/36 |
| 3.5 | 40 | 27/40 | 28/40 | 28/40 |
| 4.5 | 22 | 15/22 | 15/22 | 15/22 |
| KG | 46 | 24/46 | 28/46 | 29/46 |
| MS | 42 | 24/42 | 21/42 | 21/42 |
| MS & 2.5 | 35 | 11/35 | 11/35 | 11/35 |
| İY | 28 | 15/28 | 14/28 | 12/28 |
| İY 1.5 | 39 | 23/39 | 23/39 | 24/39 |
| İY KG | 29 | 25/29 | 25/29 | 25/29 |
| İY/MS | 28 | 11/28 | 10/28 | 10/28 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 30 | 73.3% | 0.1056 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 33.3% | 0.2608 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 24 | 66.7% | 0.0490 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1413 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 74 | 48.6% | 0.1046 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0768 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 9 | 44.4% | 0.1404 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 12 | 50.0% | 0.0243 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 5 | 0.0% | 0.4054 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 4 | 50.0% | 0.2552 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 10 | 80.0% | 0.2494 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 16 | 56.2% | 0.2204 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 30 | 30.0% | 0.1163 |
| 2Y | deneysel | Hayır | 2.2–3 | 7 | 14.3% | 0.2192 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 49 | 79.6% | 0.0721 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1456 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 5 | 60.0% | 0.0664 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 7 | 71.4% | 0.0973 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1844 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 5 | 40.0% | 0.1917 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 7 | 57.1% | 0.0494 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 36 | 72.2% | 0.0878 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 50.0% | 0.0942 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 5 | 100.0% | 0.3068 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1461 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 7 | 85.7% | 0.2808 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 3 | 66.7% | 0.1574 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0013 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 12 | 33.3% | 0.2007 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 8 | 100.0% | 0.2686 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 9 | 66.7% | 0.0236 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 21 | 57.1% | 0.2592 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 18 | 72.2% | 0.1895 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 13 | 53.8% | 0.0757 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 13 | 53.8% | 0.1197 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 6 | 66.7% | 0.2741 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3739 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2147 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 2 | 0.0% | 0.4458 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4438 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3015 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0385 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 8 | 25.0% | 0.3010 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 10 | 50.0% | 0.0617 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 4 | 100.0% | 0.5987 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 10 | 60.0% | 0.1321 |
| KG | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2272 |
| KG | deneysel | Hayır | 1.3–1.5 | 33 | 54.5% | 0.0646 |
| KG | deneysel | Hayır | 1.5–1.8 | 20 | 70.0% | 0.1708 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 21 | 76.2% | 0.0508 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 21 | 52.4% | 0.0699 |
| MS | deneysel | Hayır | 1.5–1.8 | 36 | 47.2% | 0.1350 |
| MS | deneysel | Hayır | 1.8–2.2 | 38 | 42.1% | 0.0675 |
| MS | deneysel | Hayır | 2.2–3 | 5 | 0.0% | 0.3611 |
| MS | deneysel | Evet | 1–1.25 | 1 | 0.0% | 0.6365 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 3 | 100.0% | 0.4800 |
| MS | deneysel | Evet | 1.8–2.2 | 5 | 20.0% | 0.2388 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 100.0% | 0.4305 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 11 | 27.3% | 0.1390 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 35 | 22.9% | 0.1037 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 6 | 16.7% | 0.0819 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.5068 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 3 | 66.7% | 0.2755 |
| MS & KG | deneysel | Hayır | 2.2–3 | 13 | 30.8% | 0.1523 |
| MS & KG | deneysel | Hayır | 3–5 | 8 | 37.5% | 0.1487 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0682 |
| İY | deneysel | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1749 |
| İY | deneysel | Hayır | 1.8–2.2 | 29 | 44.8% | 0.0823 |
| İY | deneysel | Hayır | 2.2–3 | 5 | 60.0% | 0.2264 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 7 | 57.1% | 0.0990 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1425 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 34 | 67.6% | 0.0802 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 11 | 54.5% | 0.0288 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 70 | 81.4% | 0.0530 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 7 | 28.6% | 0.1796 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.0577 |
| İY/MS | deneysel | Hayır | 2.2–3 | 21 | 38.1% | 0.1325 |
| İY/MS | deneysel | Hayır | 3–5 | 8 | 0.0% | 0.2404 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 44 | 30 | 14 | 68.2% | 100.0% |
| 1.5 | Temel motor | 44 | 30 | 14 | 68.2% | 100.0% |
| 1.5 | Nesine | 44 | 30 | 14 | 68.2% | 100.0% |
| 1.5 | İlk Motor | 18 | 13 | 5 | 72.2% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 18 | 12 | 6 | 66.7% | 100.0% |
| 2.5 | Meta | 129 | 70 | 59 | 54.3% | 100.0% |
| 2.5 | Temel motor | 129 | 70 | 59 | 54.3% | 100.0% |
| 2.5 | Nesine | 129 | 69 | 60 | 53.5% | 100.0% |
| 2.5 | İlk Motor | 45 | 25 | 20 | 55.6% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 45 | 26 | 19 | 57.8% | 100.0% |
| 2.5 & KG | Meta | 93 | 35 | 58 | 37.6% | 100.0% |
| 2.5 & KG | Temel motor | 93 | 35 | 58 | 37.6% | 100.0% |
| 2.5 & KG | Nesine | 93 | 34 | 59 | 36.6% | 100.0% |
| 2.5 & KG | İlk Motor | 43 | 18 | 25 | 41.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 43 | 21 | 22 | 48.8% | 100.0% |
| 2Y | Meta | 139 | 62 | 77 | 44.6% | 100.0% |
| 2Y | Temel motor | 139 | 62 | 77 | 44.6% | 100.0% |
| 2Y | Nesine | 139 | 64 | 75 | 46.0% | 100.0% |
| 2Y | İlk Motor | 45 | 18 | 27 | 40.0% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 45 | 19 | 26 | 42.2% | 100.0% |
| 2Y KG | Meta | 113 | 88 | 25 | 77.9% | 100.0% |
| 2Y KG | Temel motor | 113 | 88 | 25 | 77.9% | 100.0% |
| 2Y KG | Nesine | 113 | 88 | 25 | 77.9% | 100.0% |
| 2Y KG | İlk Motor | 36 | 28 | 8 | 77.8% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 36 | 28 | 8 | 77.8% | 100.0% |
| 3.5 | Meta | 97 | 70 | 27 | 72.2% | 100.0% |
| 3.5 | Temel motor | 97 | 70 | 27 | 72.2% | 100.0% |
| 3.5 | Nesine | 97 | 70 | 27 | 72.2% | 100.0% |
| 3.5 | İlk Motor | 40 | 27 | 13 | 67.5% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 40 | 28 | 12 | 70.0% | 100.0% |
| 4.5 | Meta | 47 | 33 | 14 | 70.2% | 100.0% |
| 4.5 | Temel motor | 47 | 33 | 14 | 70.2% | 100.0% |
| 4.5 | Nesine | 47 | 33 | 14 | 70.2% | 100.0% |
| 4.5 | İlk Motor | 22 | 15 | 7 | 68.2% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 22 | 15 | 7 | 68.2% | 100.0% |
| Dep 1.5 | Meta | 83 | 55 | 28 | 66.3% | 100.0% |
| Dep 1.5 | Temel motor | 83 | 55 | 28 | 66.3% | 100.0% |
| Dep 1.5 | Nesine | 83 | 54 | 29 | 65.1% | 100.0% |
| En Çok Gol Yarı | Meta | 91 | 39 | 52 | 42.9% | 100.0% |
| En Çok Gol Yarı | Temel motor | 91 | 39 | 52 | 42.9% | 100.0% |
| En Çok Gol Yarı | Nesine | 91 | 39 | 52 | 42.9% | 100.0% |
| Ev 1.5 | Meta | 110 | 77 | 33 | 70.0% | 100.0% |
| Ev 1.5 | Temel motor | 110 | 77 | 33 | 70.0% | 100.0% |
| Ev 1.5 | Nesine | 110 | 76 | 34 | 69.1% | 100.0% |
| Gol Aralığı | Meta | 94 | 43 | 51 | 45.7% | 100.0% |
| Gol Aralığı | Temel motor | 94 | 43 | 51 | 45.7% | 100.0% |
| Gol Aralığı | Nesine | 94 | 43 | 51 | 45.7% | 100.0% |
| Hnd(+1) | Meta | 67 | 40 | 27 | 59.7% | 100.0% |
| Hnd(+1) | Temel motor | 67 | 40 | 27 | 59.7% | 100.0% |
| Hnd(+1) | Nesine | 67 | 41 | 26 | 61.2% | 100.0% |
| Hnd(-1) | Meta | 99 | 55 | 44 | 55.6% | 100.0% |
| Hnd(-1) | Temel motor | 99 | 55 | 44 | 55.6% | 100.0% |
| Hnd(-1) | Nesine | 99 | 56 | 43 | 56.6% | 100.0% |
| KG | Meta | 144 | 86 | 58 | 59.7% | 100.0% |
| KG | Temel motor | 144 | 86 | 58 | 59.7% | 100.0% |
| KG | Nesine | 144 | 83 | 61 | 57.6% | 100.0% |
| KG | İlk Motor | 46 | 24 | 22 | 52.2% | 100.0% |
| KG | Temel motor (aynı maçlar) | 46 | 28 | 18 | 60.9% | 100.0% |
| MS | Meta | 137 | 67 | 70 | 48.9% | 100.0% |
| MS | Temel motor | 137 | 67 | 70 | 48.9% | 100.0% |
| MS | Nesine | 137 | 67 | 70 | 48.9% | 100.0% |
| MS | İlk Motor | 42 | 24 | 18 | 57.1% | 100.0% |
| MS | Temel motor (aynı maçlar) | 42 | 21 | 21 | 50.0% | 100.0% |
| MS | Pro | 10 | 6 | 4 | 60.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 10 | 5 | 5 | 50.0% | 100.0% |
| MS & 2.5 | Meta | 70 | 22 | 48 | 31.4% | 100.0% |
| MS & 2.5 | Temel motor | 70 | 22 | 48 | 31.4% | 100.0% |
| MS & 2.5 | Nesine | 70 | 22 | 48 | 31.4% | 100.0% |
| MS & 2.5 | İlk Motor | 35 | 11 | 24 | 31.4% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 35 | 11 | 24 | 31.4% | 100.0% |
| MS & KG | Meta | 93 | 32 | 61 | 34.4% | 100.0% |
| MS & KG | Temel motor | 93 | 32 | 61 | 34.4% | 100.0% |
| MS & KG | Nesine | 93 | 26 | 67 | 28.0% | 100.0% |
| İY | Meta | 46 | 21 | 25 | 45.7% | 100.0% |
| İY | Temel motor | 46 | 21 | 25 | 45.7% | 100.0% |
| İY | Nesine | 46 | 19 | 27 | 41.3% | 100.0% |
| İY | İlk Motor | 28 | 15 | 13 | 53.6% | 100.0% |
| İY | Temel motor (aynı maçlar) | 28 | 14 | 14 | 50.0% | 100.0% |
| İY 1.5 | Meta | 113 | 73 | 40 | 64.6% | 100.0% |
| İY 1.5 | Temel motor | 113 | 73 | 40 | 64.6% | 100.0% |
| İY 1.5 | Nesine | 113 | 74 | 39 | 65.5% | 100.0% |
| İY 1.5 | İlk Motor | 39 | 23 | 16 | 59.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 39 | 23 | 16 | 59.0% | 100.0% |
| İY KG | Meta | 72 | 58 | 14 | 80.6% | 100.0% |
| İY KG | Temel motor | 72 | 58 | 14 | 80.6% | 100.0% |
| İY KG | Nesine | 72 | 58 | 14 | 80.6% | 100.0% |
| İY KG | İlk Motor | 29 | 25 | 4 | 86.2% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 29 | 25 | 4 | 86.2% | 100.0% |
| İY/MS | Meta | 46 | 14 | 32 | 30.4% | 100.0% |
| İY/MS | Temel motor | 46 | 14 | 32 | 30.4% | 100.0% |
| İY/MS | Nesine | 46 | 14 | 32 | 30.4% | 100.0% |
| İY/MS | İlk Motor | 28 | 11 | 17 | 39.3% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 28 | 10 | 18 | 35.7% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
