# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5367 tekil maç-pazar kaydı · 2982 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 28 | meta | 0.4352 | 0.2631 | 0.1931 | — |
| 1.5 | deneysel | Hayır | 28 | motor | 0.4339 | 0.2622 | 0.1918 | — |
| 1.5 | deneysel | Hayır | 28 | nesine | 0.3794 | 0.2319 | 0.1165 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 190 | meta | 0.6927 | 0.4989 | 0.0635 | — |
| 2.5 | deneysel | Hayır | 190 | motor | 0.6927 | 0.4989 | 0.0636 | — |
| 2.5 | deneysel | Hayır | 190 | nesine | 0.7067 | 0.5092 | 0.1006 | — |
| 2.5 & KG | deneysel | Hayır | 83 | meta | 1.2447 | 0.6642 | 0.0454 | — |
| 2.5 & KG | deneysel | Hayır | 83 | motor | 1.2456 | 0.6641 | 0.0446 | — |
| 2.5 & KG | deneysel | Hayır | 83 | nesine | 1.2674 | 0.6670 | 0.0518 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 133 | meta | 1.0721 | 0.6486 | 0.0940 | — |
| 2Y | deneysel | Hayır | 133 | motor | 1.0725 | 0.6488 | 0.0850 | — |
| 2Y | deneysel | Hayır | 133 | nesine | 1.0867 | 0.6537 | 0.0735 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 112 | meta | 0.5498 | 0.3639 | 0.0642 | — |
| 2Y KG | deneysel | Hayır | 112 | motor | 0.5499 | 0.3640 | 0.0642 | — |
| 2Y KG | deneysel | Hayır | 112 | nesine | 0.5483 | 0.3618 | 0.0402 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 77 | meta | 0.7023 | 0.5076 | 0.1252 | — |
| 3.5 | deneysel | Hayır | 77 | motor | 0.7020 | 0.5073 | 0.1246 | — |
| 3.5 | deneysel | Hayır | 77 | nesine | 0.7348 | 0.5319 | 0.1735 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 60 | meta | 0.6504 | 0.4548 | 0.1322 | — |
| 4.5 | yetersiz_ornek | Hayır | 60 | motor | 0.6504 | 0.4548 | 0.1322 | — |
| 4.5 | yetersiz_ornek | Hayır | 60 | nesine | 0.7205 | 0.4931 | 0.1946 | — |
| Dep 1.5 | deneysel | Hayır | 72 | meta | 0.6365 | 0.4455 | 0.0205 | — |
| Dep 1.5 | deneysel | Hayır | 72 | motor | 0.6365 | 0.4454 | 0.0255 | — |
| Dep 1.5 | deneysel | Hayır | 72 | nesine | 0.6422 | 0.4503 | 0.0757 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 79 | meta | 1.0898 | 0.6594 | 0.0429 | — |
| En Çok Gol Yarı | deneysel | Hayır | 79 | motor | 1.0898 | 0.6594 | 0.0427 | — |
| En Çok Gol Yarı | deneysel | Hayır | 79 | nesine | 1.0983 | 0.6646 | 0.0489 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 110 | meta | 0.6504 | 0.4597 | 0.1604 | — |
| Ev 1.5 | deneysel | Hayır | 110 | motor | 0.6504 | 0.4597 | 0.1603 | — |
| Ev 1.5 | deneysel | Hayır | 110 | nesine | 0.6428 | 0.4544 | 0.0840 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 83 | meta | 1.2303 | 0.6734 | 0.0312 | — |
| Gol Aralığı | deneysel | Hayır | 83 | motor | 1.2310 | 0.6735 | 0.0323 | — |
| Gol Aralığı | deneysel | Hayır | 83 | nesine | 1.2362 | 0.6742 | 0.0744 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 56 | meta | 0.8819 | 0.5101 | 0.0767 | — |
| Hnd(+1) | deneysel | Hayır | 56 | motor | 0.8822 | 0.5102 | 0.0775 | — |
| Hnd(+1) | deneysel | Hayır | 56 | nesine | 0.9033 | 0.5208 | 0.1224 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 75 | meta | 1.0242 | 0.6163 | 0.0651 | — |
| Hnd(-1) | deneysel | Hayır | 75 | motor | 1.0242 | 0.6163 | 0.0651 | — |
| Hnd(-1) | deneysel | Hayır | 75 | nesine | 1.0443 | 0.6292 | 0.1163 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 130 | meta | 0.6675 | 0.4747 | 0.0531 | — |
| KG | deneysel | Hayır | 130 | motor | 0.6675 | 0.4747 | 0.0529 | — |
| KG | deneysel | Hayır | 130 | nesine | 0.6707 | 0.4776 | 0.0207 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 173 | meta | 1.0180 | 0.6164 | 0.0643 | — |
| MS | deneysel | Hayır | 173 | motor | 1.0179 | 0.6163 | 0.0647 | — |
| MS | deneysel | Hayır | 173 | nesine | 1.0385 | 0.6294 | 0.1170 | — |
| MS | deneysel | Evet | 26 | meta | 0.9709 | 0.5797 | 0.1918 | — |
| MS | deneysel | Evet | 26 | motor | 0.9719 | 0.5813 | 0.1905 | — |
| MS | deneysel | Evet | 26 | nesine | 0.9642 | 0.5773 | 0.1496 | — |
| MS | deneysel | Evet | 26 | pro | 0.9782 | 0.5841 | 0.1209 | — |
| MS & 2.5 | deneysel | Hayır | 31 | meta | 1.5235 | 0.7279 | 0.1891 | — |
| MS & 2.5 | deneysel | Hayır | 31 | motor | 1.5225 | 0.7275 | 0.1878 | — |
| MS & 2.5 | deneysel | Hayır | 31 | nesine | 1.5053 | 0.7176 | 0.1867 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 83 | meta | 1.6279 | 0.7891 | 0.0512 | — |
| MS & KG | deneysel | Hayır | 83 | motor | 1.6274 | 0.7891 | 0.0583 | — |
| MS & KG | deneysel | Hayır | 83 | nesine | 1.6371 | 0.7924 | 0.0668 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 90 | meta | 1.0402 | 0.6318 | 0.0574 | — |
| İY | deneysel | Hayır | 90 | motor | 1.0400 | 0.6317 | 0.0575 | — |
| İY | deneysel | Hayır | 90 | nesine | 1.0431 | 0.6351 | 0.0414 | — |
| İY 1.5 | deneysel | Hayır | 114 | meta | 0.6899 | 0.4963 | 0.0603 | — |
| İY 1.5 | deneysel | Hayır | 114 | motor | 0.6897 | 0.4962 | 0.0672 | — |
| İY 1.5 | deneysel | Hayır | 114 | nesine | 0.7075 | 0.5110 | 0.0724 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 23 | meta | 0.8476 | 0.6277 | 0.2461 | — |
| İY KG | deneysel | Hayır | 23 | motor | 0.8458 | 0.6265 | 0.2448 | — |
| İY KG | deneysel | Hayır | 23 | nesine | 1.1075 | 0.7626 | 0.3706 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 90 | meta | 1.9733 | 0.8281 | 0.0962 | — |
| İY/MS | deneysel | Hayır | 90 | motor | 1.9733 | 0.8280 | 0.0959 | — |
| İY/MS | deneysel | Hayır | 90 | nesine | 1.9910 | 0.8325 | 0.0760 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 47 | 0.6358 | 0.5818 | 0.4280 | 0.3923 |
| 2.5 | 88 | 0.7281 | 0.6736 | 0.5253 | 0.4794 |
| 2.5 & KG | 86 | 1.2321 | 1.1534 | 0.6650 | 0.6283 |
| 2Y | 88 | 1.0642 | 1.0532 | 0.6528 | 0.6431 |
| 2Y KG | 73 | 0.5827 | 0.5718 | 0.3920 | 0.3840 |
| 3.5 | 80 | 0.7391 | 0.6870 | 0.5270 | 0.4937 |
| 4.5 | 34 | 0.7618 | 0.7186 | 0.5316 | 0.5150 |
| KG | 89 | 0.6861 | 0.6534 | 0.4919 | 0.4609 |
| MS | 84 | 1.0042 | 0.9938 | 0.6070 | 0.6009 |
| MS & 2.5 | 75 | 1.5887 | 1.5575 | 0.7556 | 0.7517 |
| İY | 67 | 1.0225 | 1.0471 | 0.6169 | 0.6340 |
| İY 1.5 | 80 | 0.7148 | 0.6931 | 0.5147 | 0.4998 |
| İY KG | 55 | 0.5957 | 0.5850 | 0.4011 | 0.3930 |
| İY/MS | 67 | 1.9214 | 1.9306 | 0.8083 | 0.8141 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 47/86 | 33/47 | 34/47 | 34/47 | 0.6358 / 0.5818 / 0.6161 | 0.4280 / 0.3923 / 0.4110 |
| 2.5 | 88/190 | 48/88 | 56/88 | 55/88 | 0.7281 / 0.6736 / 0.6796 | 0.5253 / 0.4794 / 0.4817 |
| 2.5 & KG | 86/150 | 39/86 | 46/86 | 45/86 | 1.2321 / 1.1534 / 1.1547 | 0.6650 / 0.6283 / 0.6244 |
| 2Y | 88/204 | 39/88 | 37/88 | 38/88 | 1.0642 / 1.0532 / 1.0573 | 0.6528 / 0.6431 / 0.6464 |
| 2Y KG | 73/166 | 54/73 | 54/73 | 54/73 | 0.5827 / 0.5718 / 0.5745 | 0.3920 / 0.3840 / 0.3850 |
| 3.5 | 80/149 | 46/80 | 44/80 | 44/80 | 0.7391 / 0.6870 / 0.7063 | 0.5270 / 0.4937 / 0.5094 |
| 4.5 | 34/60 | 21/34 | 21/34 | 21/34 | 0.7618 / 0.7186 / 0.8417 | 0.5316 / 0.5150 / 0.5811 |
| Dep 1.5 | 0/134 | — | — | — | — | — |
| En Çok Gol Yarı | 0/145 | — | — | — | — | — |
| Ev 1.5 | 0/164 | — | — | — | — | — |
| Gol Aralığı | 0/151 | — | — | — | — | — |
| Hnd(+1) | 0/109 | — | — | — | — | — |
| Hnd(-1) | 0/148 | — | — | — | — | — |
| KG | 89/206 | 50/89 | 58/89 | 57/89 | 0.6861 / 0.6534 / 0.6485 | 0.4919 / 0.4609 / 0.4566 |
| MS | 84/199 | 49/84 | 43/84 | 43/84 | 1.0042 / 0.9938 / 0.9962 | 0.6070 / 0.6009 / 0.6054 |
| MS & 2.5 | 75/117 | 29/75 | 28/75 | 28/75 | 1.5887 / 1.5575 / 1.5536 | 0.7556 / 0.7517 / 0.7511 |
| MS & KG | 0/150 | — | — | — | — | — |
| İY | 67/90 | 32/67 | 32/67 | 31/67 | 1.0225 / 1.0471 / 1.0527 | 0.6169 / 0.6340 / 0.6378 |
| İY 1.5 | 80/169 | 43/80 | 43/80 | 44/80 | 0.7148 / 0.6931 / 0.7119 | 0.5147 / 0.4998 / 0.5157 |
| İY KG | 55/105 | 41/55 | 41/55 | 41/55 | 0.5957 / 0.5850 / 0.6681 | 0.4011 / 0.3930 / 0.4305 |
| İY/MS | 67/90 | 22/67 | 23/67 | 23/67 | 1.9214 / 1.9306 / 1.9480 | 0.8083 / 0.8141 / 0.8159 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 47 | 33/47 | 34/47 | 34/47 |
| 2.5 | 88 | 48/88 | 56/88 | 55/88 |
| 2.5 & KG | 86 | 39/86 | 46/86 | 45/86 |
| 2Y | 88 | 39/88 | 37/88 | 38/88 |
| 2Y KG | 73 | 54/73 | 54/73 | 54/73 |
| 3.5 | 80 | 46/80 | 44/80 | 44/80 |
| 4.5 | 34 | 21/34 | 21/34 | 21/34 |
| KG | 89 | 50/89 | 58/89 | 57/89 |
| MS | 84 | 49/84 | 43/84 | 43/84 |
| MS & 2.5 | 75 | 29/75 | 28/75 | 28/75 |
| İY | 67 | 32/67 | 32/67 | 31/67 |
| İY 1.5 | 80 | 43/80 | 43/80 | 44/80 |
| İY KG | 55 | 41/55 | 41/55 | 41/55 |
| İY/MS | 67 | 22/67 | 23/67 | 23/67 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 23 | 91.3% | 0.1891 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3657 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 3 | 0.0% | 0.5963 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 31 | 67.7% | 0.0927 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 10 | 70.0% | 0.0510 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 98 | 52.0% | 0.0933 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 51 | 56.9% | 0.0445 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 13 | 53.8% | 0.0930 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 34 | 55.9% | 0.0713 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 35 | 34.3% | 0.0718 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 7 | 42.9% | 0.3204 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1643 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 13 | 76.9% | 0.2034 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 27 | 51.9% | 0.1600 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 61 | 32.8% | 0.0889 |
| 2Y | deneysel | Hayır | 2.2–3 | 23 | 26.1% | 0.1073 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 96 | 78.1% | 0.0685 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 8 | 62.5% | 0.0325 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 8 | 62.5% | 0.0446 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 38 | 57.9% | 0.1455 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 11 | 81.8% | 0.1627 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 17 | 35.3% | 0.2421 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 11 | 36.4% | 0.1619 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 47 | 66.0% | 0.1355 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 25 | 80.0% | 0.0925 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 12 | 58.3% | 0.0669 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 23 | 52.2% | 0.0606 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 12 | 58.3% | 0.0647 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 18 | 44.4% | 0.0194 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 61 | 41.0% | 0.0499 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 20 | 80.0% | 0.1345 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 14 | 57.1% | 0.0780 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 41 | 61.0% | 0.2284 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 35 | 65.7% | 0.1286 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 52 | 42.3% | 0.0448 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 29 | 44.8% | 0.0208 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 2 | 50.0% | 0.1445 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 25 | 72.0% | 0.1151 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1262 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 15 | 53.3% | 0.0706 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 9 | 66.7% | 0.1965 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 3 | 33.3% | 0.4856 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 9 | 55.6% | 0.2118 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 9 | 77.8% | 0.1392 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 22 | 36.4% | 0.1989 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 23 | 52.2% | 0.0789 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 12 | 58.3% | 0.1778 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1470 |
| KG | deneysel | Hayır | 1.25–1.3 | 10 | 70.0% | 0.0709 |
| KG | deneysel | Hayır | 1.3–1.5 | 67 | 58.2% | 0.0366 |
| KG | deneysel | Hayır | 1.5–1.8 | 42 | 69.0% | 0.1597 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 25 | 72.0% | 0.0259 |
| MS | deneysel | Hayır | 1.25–1.3 | 7 | 42.9% | 0.2158 |
| MS | deneysel | Hayır | 1.3–1.5 | 33 | 51.5% | 0.0718 |
| MS | deneysel | Hayır | 1.5–1.8 | 47 | 44.7% | 0.1220 |
| MS | deneysel | Hayır | 1.8–2.2 | 52 | 38.5% | 0.0341 |
| MS | deneysel | Hayır | 2.2–3 | 9 | 22.2% | 0.1405 |
| MS | deneysel | Evet | 1–1.25 | 2 | 50.0% | 0.4475 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.3–1.5 | 2 | 50.0% | 0.5297 |
| MS | deneysel | Evet | 1.5–1.8 | 9 | 66.7% | 0.1545 |
| MS | deneysel | Evet | 1.8–2.2 | 11 | 54.5% | 0.1538 |
| MS | deneysel | Evet | 2.2–3 | 1 | 100.0% | 0.6331 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 3 | 66.7% | 0.1892 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 5 | 40.0% | 0.0212 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 15 | 60.0% | 0.2937 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 8 | 37.5% | 0.1243 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5533 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 3 | 66.7% | 0.5063 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 8 | 25.0% | 0.1484 |
| MS & KG | deneysel | Hayır | 2.2–3 | 35 | 25.7% | 0.0504 |
| MS & KG | deneysel | Hayır | 3–5 | 36 | 27.8% | 0.0459 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1036 |
| İY | deneysel | Hayır | 1.5–1.8 | 21 | 52.4% | 0.0892 |
| İY | deneysel | Hayır | 1.8–2.2 | 60 | 36.7% | 0.0444 |
| İY | deneysel | Hayır | 2.2–3 | 6 | 66.7% | 0.2946 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 21 | 57.1% | 0.1519 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 18 | 50.0% | 0.1564 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 57 | 59.6% | 0.0063 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.0327 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 23 | 52.2% | 0.2461 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.2826 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 16 | 37.5% | 0.0525 |
| İY/MS | deneysel | Hayır | 2.2–3 | 40 | 25.0% | 0.0734 |
| İY/MS | deneysel | Hayır | 3–5 | 22 | 36.4% | 0.1323 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 86 | 62 | 24 | 72.1% | 100.0% |
| 1.5 | Temel motor | 86 | 62 | 24 | 72.1% | 100.0% |
| 1.5 | Nesine | 86 | 62 | 24 | 72.1% | 100.0% |
| 1.5 | İlk Motor | 47 | 33 | 14 | 70.2% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 47 | 34 | 13 | 72.3% | 100.0% |
| 2.5 | Meta | 190 | 108 | 82 | 56.8% | 100.0% |
| 2.5 | Temel motor | 190 | 108 | 82 | 56.8% | 100.0% |
| 2.5 | Nesine | 190 | 107 | 83 | 56.3% | 100.0% |
| 2.5 | İlk Motor | 88 | 48 | 40 | 54.5% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 88 | 56 | 32 | 63.6% | 100.0% |
| 2.5 & KG | Meta | 150 | 64 | 86 | 42.7% | 100.0% |
| 2.5 & KG | Temel motor | 150 | 64 | 86 | 42.7% | 100.0% |
| 2.5 & KG | Nesine | 150 | 64 | 86 | 42.7% | 100.0% |
| 2.5 & KG | İlk Motor | 86 | 39 | 47 | 45.3% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 86 | 46 | 40 | 53.5% | 100.0% |
| 2Y | Meta | 204 | 86 | 118 | 42.2% | 100.0% |
| 2Y | Temel motor | 204 | 86 | 118 | 42.2% | 100.0% |
| 2Y | Nesine | 204 | 89 | 115 | 43.6% | 100.0% |
| 2Y | İlk Motor | 88 | 39 | 49 | 44.3% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 88 | 37 | 51 | 42.0% | 100.0% |
| 2Y KG | Meta | 166 | 127 | 39 | 76.5% | 100.0% |
| 2Y KG | Temel motor | 166 | 127 | 39 | 76.5% | 100.0% |
| 2Y KG | Nesine | 166 | 127 | 39 | 76.5% | 100.0% |
| 2Y KG | İlk Motor | 73 | 54 | 19 | 74.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 73 | 54 | 19 | 74.0% | 100.0% |
| 3.5 | Meta | 149 | 95 | 54 | 63.8% | 100.0% |
| 3.5 | Temel motor | 149 | 95 | 54 | 63.8% | 100.0% |
| 3.5 | Nesine | 149 | 95 | 54 | 63.8% | 100.0% |
| 3.5 | İlk Motor | 80 | 46 | 34 | 57.5% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 80 | 44 | 36 | 55.0% | 100.0% |
| 4.5 | Meta | 60 | 40 | 20 | 66.7% | 100.0% |
| 4.5 | Temel motor | 60 | 40 | 20 | 66.7% | 100.0% |
| 4.5 | Nesine | 60 | 40 | 20 | 66.7% | 100.0% |
| 4.5 | İlk Motor | 34 | 21 | 13 | 61.8% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 34 | 21 | 13 | 61.8% | 100.0% |
| Dep 1.5 | Meta | 134 | 85 | 49 | 63.4% | 100.0% |
| Dep 1.5 | Temel motor | 134 | 85 | 49 | 63.4% | 100.0% |
| Dep 1.5 | Nesine | 134 | 82 | 52 | 61.2% | 100.0% |
| En Çok Gol Yarı | Meta | 145 | 62 | 83 | 42.8% | 100.0% |
| En Çok Gol Yarı | Temel motor | 145 | 62 | 83 | 42.8% | 100.0% |
| En Çok Gol Yarı | Nesine | 145 | 62 | 83 | 42.8% | 100.0% |
| Ev 1.5 | Meta | 164 | 110 | 54 | 67.1% | 100.0% |
| Ev 1.5 | Temel motor | 164 | 110 | 54 | 67.1% | 100.0% |
| Ev 1.5 | Nesine | 164 | 109 | 55 | 66.5% | 100.0% |
| Gol Aralığı | Meta | 151 | 65 | 86 | 43.0% | 100.0% |
| Gol Aralığı | Temel motor | 151 | 65 | 86 | 43.0% | 100.0% |
| Gol Aralığı | Nesine | 151 | 65 | 86 | 43.0% | 100.0% |
| Hnd(+1) | Meta | 109 | 69 | 40 | 63.3% | 100.0% |
| Hnd(+1) | Temel motor | 109 | 69 | 40 | 63.3% | 100.0% |
| Hnd(+1) | Nesine | 109 | 70 | 39 | 64.2% | 100.0% |
| Hnd(-1) | Meta | 148 | 80 | 68 | 54.1% | 100.0% |
| Hnd(-1) | Temel motor | 148 | 80 | 68 | 54.1% | 100.0% |
| Hnd(-1) | Nesine | 148 | 82 | 66 | 55.4% | 100.0% |
| KG | Meta | 206 | 128 | 78 | 62.1% | 100.0% |
| KG | Temel motor | 206 | 128 | 78 | 62.1% | 100.0% |
| KG | Nesine | 206 | 123 | 83 | 59.7% | 100.0% |
| KG | İlk Motor | 89 | 50 | 39 | 56.2% | 100.0% |
| KG | Temel motor (aynı maçlar) | 89 | 58 | 31 | 65.2% | 100.0% |
| MS | Meta | 199 | 97 | 102 | 48.7% | 100.0% |
| MS | Temel motor | 199 | 97 | 102 | 48.7% | 100.0% |
| MS | Nesine | 199 | 97 | 102 | 48.7% | 100.0% |
| MS | İlk Motor | 84 | 49 | 35 | 58.3% | 100.0% |
| MS | Temel motor (aynı maçlar) | 84 | 43 | 41 | 51.2% | 100.0% |
| MS | Pro | 26 | 15 | 11 | 57.7% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 26 | 16 | 10 | 61.5% | 100.0% |
| MS & 2.5 | Meta | 117 | 41 | 76 | 35.0% | 100.0% |
| MS & 2.5 | Temel motor | 117 | 41 | 76 | 35.0% | 100.0% |
| MS & 2.5 | Nesine | 117 | 41 | 76 | 35.0% | 100.0% |
| MS & 2.5 | İlk Motor | 75 | 29 | 46 | 38.7% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 75 | 28 | 47 | 37.3% | 100.0% |
| MS & KG | Meta | 150 | 45 | 105 | 30.0% | 100.0% |
| MS & KG | Temel motor | 150 | 45 | 105 | 30.0% | 100.0% |
| MS & KG | Nesine | 150 | 38 | 112 | 25.3% | 100.0% |
| İY | Meta | 90 | 39 | 51 | 43.3% | 100.0% |
| İY | Temel motor | 90 | 39 | 51 | 43.3% | 100.0% |
| İY | Nesine | 90 | 39 | 51 | 43.3% | 100.0% |
| İY | İlk Motor | 67 | 32 | 35 | 47.8% | 100.0% |
| İY | Temel motor (aynı maçlar) | 67 | 32 | 35 | 47.8% | 100.0% |
| İY 1.5 | Meta | 169 | 102 | 67 | 60.4% | 100.0% |
| İY 1.5 | Temel motor | 169 | 102 | 67 | 60.4% | 100.0% |
| İY 1.5 | Nesine | 169 | 103 | 66 | 60.9% | 100.0% |
| İY 1.5 | İlk Motor | 80 | 43 | 37 | 53.8% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 80 | 43 | 37 | 53.8% | 100.0% |
| İY KG | Meta | 105 | 79 | 26 | 75.2% | 100.0% |
| İY KG | Temel motor | 105 | 79 | 26 | 75.2% | 100.0% |
| İY KG | Nesine | 105 | 79 | 26 | 75.2% | 100.0% |
| İY KG | İlk Motor | 55 | 41 | 14 | 74.5% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 55 | 41 | 14 | 74.5% | 100.0% |
| İY/MS | Meta | 90 | 29 | 61 | 32.2% | 100.0% |
| İY/MS | Temel motor | 90 | 29 | 61 | 32.2% | 100.0% |
| İY/MS | Nesine | 90 | 29 | 61 | 32.2% | 100.0% |
| İY/MS | İlk Motor | 67 | 22 | 45 | 32.8% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 67 | 23 | 44 | 34.3% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
