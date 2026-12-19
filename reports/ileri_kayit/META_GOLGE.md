# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5349 tekil maç-pazar kaydı · 2594 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 9 | meta | 0.4139 | 0.2413 | 0.1295 | — |
| 1.5 | deneysel | Hayır | 9 | motor | 0.4127 | 0.2404 | 0.1275 | — |
| 1.5 | deneysel | Hayır | 9 | nesine | 0.3657 | 0.2110 | 0.1133 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 166 | meta | 0.6976 | 0.5038 | 0.0482 | — |
| 2.5 | deneysel | Hayır | 166 | motor | 0.6975 | 0.5037 | 0.0481 | — |
| 2.5 | deneysel | Hayır | 166 | nesine | 0.7124 | 0.5151 | 0.0922 | — |
| 2.5 & KG | deneysel | Hayır | 59 | meta | 1.2057 | 0.6583 | 0.0671 | — |
| 2.5 & KG | deneysel | Hayır | 59 | motor | 1.2055 | 0.6581 | 0.0674 | — |
| 2.5 & KG | deneysel | Hayır | 59 | nesine | 1.2215 | 0.6642 | 0.1364 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 109 | meta | 1.0619 | 0.6417 | 0.1205 | — |
| 2Y | deneysel | Hayır | 109 | motor | 1.0622 | 0.6419 | 0.1100 | — |
| 2Y | deneysel | Hayır | 109 | nesine | 1.0760 | 0.6461 | 0.0969 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 94 | meta | 0.5661 | 0.3789 | 0.0472 | — |
| 2Y KG | deneysel | Hayır | 94 | motor | 0.5662 | 0.3790 | 0.0473 | — |
| 2Y KG | deneysel | Hayır | 94 | nesine | 0.5737 | 0.3830 | 0.0671 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 58 | meta | 0.7026 | 0.5077 | 0.1178 | — |
| 3.5 | deneysel | Hayır | 58 | motor | 0.7023 | 0.5074 | 0.1173 | — |
| 3.5 | deneysel | Hayır | 58 | nesine | 0.7327 | 0.5295 | 0.1643 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6648 | 0.4675 | 0.1382 | — |
| 4.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6648 | 0.4675 | 0.1382 | — |
| 4.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.7451 | 0.5113 | 0.2112 | — |
| Dep 1.5 | deneysel | Hayır | 56 | meta | 0.6623 | 0.4697 | 0.0270 | — |
| Dep 1.5 | deneysel | Hayır | 56 | motor | 0.6623 | 0.4697 | 0.0487 | — |
| Dep 1.5 | deneysel | Hayır | 56 | nesine | 0.6775 | 0.4809 | 0.0913 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 57 | meta | 1.0983 | 0.6651 | 0.0668 | — |
| En Çok Gol Yarı | deneysel | Hayır | 57 | motor | 1.0983 | 0.6651 | 0.0666 | — |
| En Çok Gol Yarı | deneysel | Hayır | 57 | nesine | 1.1092 | 0.6718 | 0.0664 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 90 | meta | 0.6562 | 0.4655 | 0.1839 | — |
| Ev 1.5 | deneysel | Hayır | 90 | motor | 0.6561 | 0.4654 | 0.1838 | — |
| Ev 1.5 | deneysel | Hayır | 90 | nesine | 0.6509 | 0.4625 | 0.1129 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 59 | meta | 1.2953 | 0.7020 | 0.0539 | — |
| Gol Aralığı | deneysel | Hayır | 59 | motor | 1.2966 | 0.7022 | 0.0551 | — |
| Gol Aralığı | deneysel | Hayır | 59 | nesine | 1.3104 | 0.7052 | 0.0910 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 44 | meta | 0.9053 | 0.5263 | 0.1166 | — |
| Hnd(+1) | deneysel | Hayır | 44 | motor | 0.9056 | 0.5265 | 0.1172 | — |
| Hnd(+1) | deneysel | Hayır | 44 | nesine | 0.9322 | 0.5396 | 0.1342 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 55 | meta | 1.0228 | 0.6177 | 0.0947 | — |
| Hnd(-1) | deneysel | Hayır | 55 | motor | 1.0228 | 0.6177 | 0.0949 | — |
| Hnd(-1) | deneysel | Hayır | 55 | nesine | 1.0501 | 0.6349 | 0.1609 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 106 | meta | 0.6745 | 0.4816 | 0.0400 | — |
| KG | deneysel | Hayır | 106 | motor | 0.6745 | 0.4816 | 0.0457 | — |
| KG | deneysel | Hayır | 106 | nesine | 0.6835 | 0.4899 | 0.0475 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 155 | meta | 1.0149 | 0.6155 | 0.0601 | — |
| MS | deneysel | Hayır | 155 | motor | 1.0147 | 0.6155 | 0.0605 | — |
| MS | deneysel | Hayır | 155 | nesine | 1.0358 | 0.6289 | 0.1270 | — |
| MS | deneysel | Evet | 21 | meta | 0.9627 | 0.5729 | 0.1512 | — |
| MS | deneysel | Evet | 21 | motor | 0.9641 | 0.5751 | 0.2007 | — |
| MS | deneysel | Evet | 21 | nesine | 0.9599 | 0.5735 | 0.1392 | — |
| MS | deneysel | Evet | 21 | pro | 0.9701 | 0.5766 | 0.0940 | — |
| MS & 2.5 | deneysel | Hayır | 15 | meta | 1.6489 | 0.7750 | 0.1920 | — |
| MS & 2.5 | deneysel | Hayır | 15 | motor | 1.6492 | 0.7749 | 0.1922 | — |
| MS & 2.5 | deneysel | Hayır | 15 | nesine | 1.6670 | 0.7772 | 0.1963 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 59 | meta | 1.6120 | 0.7817 | 0.0776 | — |
| MS & KG | deneysel | Hayır | 59 | motor | 1.6112 | 0.7817 | 0.0875 | — |
| MS & KG | deneysel | Hayır | 59 | nesine | 1.6168 | 0.7847 | 0.0486 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 77 | meta | 1.0250 | 0.6225 | 0.0551 | — |
| İY | deneysel | Hayır | 77 | motor | 1.0248 | 0.6224 | 0.0551 | — |
| İY | deneysel | Hayır | 77 | nesine | 1.0251 | 0.6247 | 0.0869 | — |
| İY 1.5 | deneysel | Hayır | 95 | meta | 0.6896 | 0.4958 | 0.0502 | — |
| İY 1.5 | deneysel | Hayır | 95 | motor | 0.6894 | 0.4957 | 0.0586 | — |
| İY 1.5 | deneysel | Hayır | 95 | nesine | 0.7050 | 0.5083 | 0.0680 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 14 | meta | 0.9449 | 0.7171 | 0.3384 | — |
| İY KG | deneysel | Hayır | 14 | motor | 0.9424 | 0.7153 | 0.3371 | — |
| İY KG | deneysel | Hayır | 14 | nesine | 1.2557 | 0.8869 | 0.4454 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 77 | meta | 1.9464 | 0.8219 | 0.1101 | — |
| İY/MS | deneysel | Hayır | 77 | motor | 1.9463 | 0.8218 | 0.1098 | — |
| İY/MS | deneysel | Hayır | 77 | nesine | 1.9581 | 0.8263 | 0.0837 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 36 | 0.6531 | 0.6250 | 0.4402 | 0.4301 |
| 2.5 | 73 | 0.7273 | 0.6781 | 0.5255 | 0.4841 |
| 2.5 & KG | 71 | 1.2054 | 1.1346 | 0.6604 | 0.6266 |
| 2Y | 73 | 1.0583 | 1.0566 | 0.6479 | 0.6448 |
| 2Y KG | 61 | 0.6053 | 0.5908 | 0.4125 | 0.4017 |
| 3.5 | 67 | 0.7337 | 0.6817 | 0.5213 | 0.4885 |
| 4.5 | 30 | 0.7863 | 0.7409 | 0.5494 | 0.5346 |
| KG | 74 | 0.6808 | 0.6533 | 0.4865 | 0.4608 |
| MS | 70 | 1.0174 | 1.0098 | 0.6162 | 0.6135 |
| MS & 2.5 | 63 | 1.6327 | 1.6012 | 0.7735 | 0.7725 |
| İY | 56 | 0.9958 | 1.0351 | 0.5990 | 0.6267 |
| İY 1.5 | 67 | 0.7118 | 0.6908 | 0.5114 | 0.4974 |
| İY KG | 48 | 0.5904 | 0.5792 | 0.3961 | 0.3879 |
| İY/MS | 56 | 1.8671 | 1.8875 | 0.7941 | 0.8061 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 36/67 | 25/36 | 25/36 | 25/36 | 0.6531 / 0.6250 / 0.6840 | 0.4402 / 0.4301 / 0.4620 |
| 2.5 | 73/166 | 41/73 | 44/73 | 44/73 | 0.7273 / 0.6781 / 0.6836 | 0.5255 / 0.4841 / 0.4868 |
| 2.5 & KG | 71/126 | 33/71 | 37/71 | 36/71 | 1.2054 / 1.1346 / 1.1300 | 0.6604 / 0.6266 / 0.6231 |
| 2Y | 73/180 | 33/73 | 28/73 | 29/73 | 1.0583 / 1.0566 / 1.0596 | 0.6479 / 0.6448 / 0.6476 |
| 2Y KG | 61/148 | 44/61 | 44/61 | 44/61 | 0.6053 / 0.5908 / 0.6010 | 0.4125 / 0.4017 / 0.4087 |
| 3.5 | 67/130 | 38/67 | 38/67 | 38/67 | 0.7337 / 0.6817 / 0.6982 | 0.5213 / 0.4885 / 0.5016 |
| 4.5 | 30/55 | 19/30 | 18/30 | 18/30 | 0.7863 / 0.7409 / 0.8840 | 0.5494 / 0.5346 / 0.6110 |
| Dep 1.5 | 0/118 | — | — | — | — | — |
| En Çok Gol Yarı | 0/123 | — | — | — | — | — |
| Ev 1.5 | 0/144 | — | — | — | — | — |
| Gol Aralığı | 0/127 | — | — | — | — | — |
| Hnd(+1) | 0/97 | — | — | — | — | — |
| Hnd(-1) | 0/128 | — | — | — | — | — |
| KG | 74/182 | 42/74 | 48/74 | 48/74 | 0.6808 / 0.6533 / 0.6473 | 0.4865 / 0.4608 / 0.4556 |
| MS | 70/176 | 40/70 | 35/70 | 35/70 | 1.0174 / 1.0098 / 1.0183 | 0.6162 / 0.6135 / 0.6224 |
| MS & 2.5 | 63/101 | 22/63 | 20/63 | 20/63 | 1.6327 / 1.6012 / 1.6077 | 0.7735 / 0.7725 / 0.7771 |
| MS & KG | 0/126 | — | — | — | — | — |
| İY | 56/77 | 29/56 | 28/56 | 27/56 | 0.9958 / 1.0351 / 1.0379 | 0.5990 / 0.6267 / 0.6293 |
| İY 1.5 | 67/150 | 36/67 | 36/67 | 37/67 | 0.7118 / 0.6908 / 0.7078 | 0.5114 / 0.4974 / 0.5113 |
| İY KG | 48/96 | 36/48 | 36/48 | 36/48 | 0.5904 / 0.5792 / 0.6563 | 0.3961 / 0.3879 / 0.4225 |
| İY/MS | 56/77 | 19/56 | 20/56 | 20/56 | 1.8671 / 1.8875 / 1.8957 | 0.7941 / 0.8061 / 0.8079 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 36 | 25/36 | 25/36 | 25/36 |
| 2.5 | 73 | 41/73 | 44/73 | 44/73 |
| 2.5 & KG | 71 | 33/71 | 37/71 | 36/71 |
| 2Y | 73 | 33/73 | 28/73 | 29/73 |
| 2Y KG | 61 | 44/61 | 44/61 | 44/61 |
| 3.5 | 67 | 38/67 | 38/67 | 38/67 |
| 4.5 | 30 | 19/30 | 18/30 | 18/30 |
| KG | 74 | 42/74 | 48/74 | 48/74 |
| MS | 70 | 40/70 | 35/70 | 35/70 |
| MS & 2.5 | 63 | 22/63 | 20/63 | 20/63 |
| İY | 56 | 29/56 | 28/56 | 27/56 |
| İY 1.5 | 67 | 36/67 | 36/67 | 37/67 |
| İY KG | 48 | 36/48 | 36/48 | 36/48 |
| İY/MS | 56 | 19/56 | 20/56 | 20/56 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 9 | 88.9% | 0.1295 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 26 | 65.4% | 0.0641 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 8 | 62.5% | 0.0196 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 91 | 52.7% | 0.0706 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 41 | 51.2% | 0.0122 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1842 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 26 | 57.7% | 0.0914 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 22 | 27.3% | 0.1443 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 6 | 50.0% | 0.2441 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1643 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 13 | 76.9% | 0.2034 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 20 | 50.0% | 0.2318 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 50 | 28.0% | 0.1351 |
| 2Y | deneysel | Hayır | 2.2–3 | 18 | 22.2% | 0.1435 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 80 | 75.0% | 0.0642 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 7 | 71.4% | 0.0589 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1022 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 26 | 61.5% | 0.1091 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 9 | 77.8% | 0.1238 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 14 | 28.6% | 0.3133 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 9 | 44.4% | 0.0803 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 65.1% | 0.1483 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 17 | 76.5% | 0.0587 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 9 | 44.4% | 0.2042 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0371 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 11 | 63.6% | 0.1172 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 18 | 44.4% | 0.0194 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 39 | 38.5% | 0.0886 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 17 | 76.5% | 0.2151 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 11 | 54.5% | 0.0993 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 33 | 60.6% | 0.2469 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 29 | 65.5% | 0.1260 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 34 | 41.2% | 0.0559 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 24 | 41.7% | 0.0678 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3499 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 18 | 72.2% | 0.2222 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1262 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 12 | 50.0% | 0.1362 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 8 | 62.5% | 0.1541 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 2 | 0.0% | 0.4259 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 7 | 57.1% | 0.1452 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 8 | 75.0% | 0.1123 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 15 | 26.7% | 0.2984 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 19 | 57.9% | 0.1000 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 6 | 66.7% | 0.2627 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1470 |
| KG | deneysel | Hayır | 1.25–1.3 | 7 | 57.1% | 0.0594 |
| KG | deneysel | Hayır | 1.3–1.5 | 56 | 55.4% | 0.0686 |
| KG | deneysel | Hayır | 1.5–1.8 | 32 | 71.9% | 0.1892 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 25 | 72.0% | 0.0259 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 27 | 51.9% | 0.0801 |
| MS | deneysel | Hayır | 1.5–1.8 | 42 | 42.9% | 0.0961 |
| MS | deneysel | Hayır | 1.8–2.2 | 47 | 40.4% | 0.0135 |
| MS | deneysel | Hayır | 2.2–3 | 8 | 25.0% | 0.1140 |
| MS | deneysel | Evet | 1–1.25 | 2 | 50.0% | 0.4475 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.3–1.5 | 1 | 100.0% | 0.4214 |
| MS | deneysel | Evet | 1.5–1.8 | 7 | 57.1% | 0.0916 |
| MS | deneysel | Evet | 1.8–2.2 | 9 | 55.6% | 0.1307 |
| MS | deneysel | Evet | 2.2–3 | 1 | 100.0% | 0.6331 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4748 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 2 | 50.0% | 0.0813 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 8 | 50.0% | 0.1966 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 4 | 50.0% | 0.2486 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 3 | 66.7% | 0.5063 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 6 | 33.3% | 0.1527 |
| MS & KG | deneysel | Hayır | 2.2–3 | 22 | 27.3% | 0.1126 |
| MS & KG | deneysel | Hayır | 3–5 | 28 | 28.6% | 0.0536 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1036 |
| İY | deneysel | Hayır | 1.5–1.8 | 17 | 52.9% | 0.1150 |
| İY | deneysel | Hayır | 1.8–2.2 | 51 | 39.2% | 0.0170 |
| İY | deneysel | Hayır | 2.2–3 | 6 | 66.7% | 0.2946 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 16 | 50.0% | 0.2003 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 12 | 58.3% | 0.0715 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 52 | 59.6% | 0.0103 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0117 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 14 | 42.9% | 0.3384 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.2826 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 11 | 36.4% | 0.0220 |
| İY/MS | deneysel | Hayır | 2.2–3 | 36 | 27.8% | 0.0795 |
| İY/MS | deneysel | Hayır | 3–5 | 18 | 38.9% | 0.1570 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 67 | 47 | 20 | 70.1% | 100.0% |
| 1.5 | Temel motor | 67 | 47 | 20 | 70.1% | 100.0% |
| 1.5 | Nesine | 67 | 47 | 20 | 70.1% | 100.0% |
| 1.5 | İlk Motor | 36 | 25 | 11 | 69.4% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 36 | 25 | 11 | 69.4% | 100.0% |
| 2.5 | Meta | 166 | 91 | 75 | 54.8% | 100.0% |
| 2.5 | Temel motor | 166 | 91 | 75 | 54.8% | 100.0% |
| 2.5 | Nesine | 166 | 90 | 76 | 54.2% | 100.0% |
| 2.5 | İlk Motor | 73 | 41 | 32 | 56.2% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 73 | 44 | 29 | 60.3% | 100.0% |
| 2.5 & KG | Meta | 126 | 51 | 75 | 40.5% | 100.0% |
| 2.5 & KG | Temel motor | 126 | 51 | 75 | 40.5% | 100.0% |
| 2.5 & KG | Nesine | 126 | 50 | 76 | 39.7% | 100.0% |
| 2.5 & KG | İlk Motor | 71 | 33 | 38 | 46.5% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 71 | 37 | 34 | 52.1% | 100.0% |
| 2Y | Meta | 180 | 74 | 106 | 41.1% | 100.0% |
| 2Y | Temel motor | 180 | 74 | 106 | 41.1% | 100.0% |
| 2Y | Nesine | 180 | 77 | 103 | 42.8% | 100.0% |
| 2Y | İlk Motor | 73 | 33 | 40 | 45.2% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 73 | 28 | 45 | 38.4% | 100.0% |
| 2Y KG | Meta | 148 | 112 | 36 | 75.7% | 100.0% |
| 2Y KG | Temel motor | 148 | 112 | 36 | 75.7% | 100.0% |
| 2Y KG | Nesine | 148 | 112 | 36 | 75.7% | 100.0% |
| 2Y KG | İlk Motor | 61 | 44 | 17 | 72.1% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 61 | 44 | 17 | 72.1% | 100.0% |
| 3.5 | Meta | 130 | 85 | 45 | 65.4% | 100.0% |
| 3.5 | Temel motor | 130 | 85 | 45 | 65.4% | 100.0% |
| 3.5 | Nesine | 130 | 85 | 45 | 65.4% | 100.0% |
| 3.5 | İlk Motor | 67 | 38 | 29 | 56.7% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 67 | 38 | 29 | 56.7% | 100.0% |
| 4.5 | Meta | 55 | 36 | 19 | 65.5% | 100.0% |
| 4.5 | Temel motor | 55 | 36 | 19 | 65.5% | 100.0% |
| 4.5 | Nesine | 55 | 36 | 19 | 65.5% | 100.0% |
| 4.5 | İlk Motor | 30 | 19 | 11 | 63.3% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 30 | 18 | 12 | 60.0% | 100.0% |
| Dep 1.5 | Meta | 118 | 74 | 44 | 62.7% | 100.0% |
| Dep 1.5 | Temel motor | 118 | 74 | 44 | 62.7% | 100.0% |
| Dep 1.5 | Nesine | 118 | 71 | 47 | 60.2% | 100.0% |
| En Çok Gol Yarı | Meta | 123 | 52 | 71 | 42.3% | 100.0% |
| En Çok Gol Yarı | Temel motor | 123 | 52 | 71 | 42.3% | 100.0% |
| En Çok Gol Yarı | Nesine | 123 | 52 | 71 | 42.3% | 100.0% |
| Ev 1.5 | Meta | 144 | 96 | 48 | 66.7% | 100.0% |
| Ev 1.5 | Temel motor | 144 | 96 | 48 | 66.7% | 100.0% |
| Ev 1.5 | Nesine | 144 | 95 | 49 | 66.0% | 100.0% |
| Gol Aralığı | Meta | 127 | 53 | 74 | 41.7% | 100.0% |
| Gol Aralığı | Temel motor | 127 | 53 | 74 | 41.7% | 100.0% |
| Gol Aralığı | Nesine | 127 | 53 | 74 | 41.7% | 100.0% |
| Hnd(+1) | Meta | 97 | 60 | 37 | 61.9% | 100.0% |
| Hnd(+1) | Temel motor | 97 | 60 | 37 | 61.9% | 100.0% |
| Hnd(+1) | Nesine | 97 | 61 | 36 | 62.9% | 100.0% |
| Hnd(-1) | Meta | 128 | 70 | 58 | 54.7% | 100.0% |
| Hnd(-1) | Temel motor | 128 | 70 | 58 | 54.7% | 100.0% |
| Hnd(-1) | Nesine | 128 | 71 | 57 | 55.5% | 100.0% |
| KG | Meta | 182 | 111 | 71 | 61.0% | 100.0% |
| KG | Temel motor | 182 | 111 | 71 | 61.0% | 100.0% |
| KG | Nesine | 182 | 106 | 76 | 58.2% | 100.0% |
| KG | İlk Motor | 74 | 42 | 32 | 56.8% | 100.0% |
| KG | Temel motor (aynı maçlar) | 74 | 48 | 26 | 64.9% | 100.0% |
| MS | Meta | 176 | 86 | 90 | 48.9% | 100.0% |
| MS | Temel motor | 176 | 86 | 90 | 48.9% | 100.0% |
| MS | Nesine | 176 | 86 | 90 | 48.9% | 100.0% |
| MS | İlk Motor | 70 | 40 | 30 | 57.1% | 100.0% |
| MS | Temel motor (aynı maçlar) | 70 | 35 | 35 | 50.0% | 100.0% |
| MS | Pro | 21 | 12 | 9 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 21 | 13 | 8 | 61.9% | 100.0% |
| MS & 2.5 | Meta | 101 | 32 | 69 | 31.7% | 100.0% |
| MS & 2.5 | Temel motor | 101 | 32 | 69 | 31.7% | 100.0% |
| MS & 2.5 | Nesine | 101 | 32 | 69 | 31.7% | 100.0% |
| MS & 2.5 | İlk Motor | 63 | 22 | 41 | 34.9% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 63 | 20 | 43 | 31.7% | 100.0% |
| MS & KG | Meta | 126 | 40 | 86 | 31.7% | 100.0% |
| MS & KG | Temel motor | 126 | 40 | 86 | 31.7% | 100.0% |
| MS & KG | Nesine | 126 | 33 | 93 | 26.2% | 100.0% |
| İY | Meta | 77 | 35 | 42 | 45.5% | 100.0% |
| İY | Temel motor | 77 | 35 | 42 | 45.5% | 100.0% |
| İY | Nesine | 77 | 35 | 42 | 45.5% | 100.0% |
| İY | İlk Motor | 56 | 29 | 27 | 51.8% | 100.0% |
| İY | Temel motor (aynı maçlar) | 56 | 28 | 28 | 50.0% | 100.0% |
| İY 1.5 | Meta | 150 | 91 | 59 | 60.7% | 100.0% |
| İY 1.5 | Temel motor | 150 | 91 | 59 | 60.7% | 100.0% |
| İY 1.5 | Nesine | 150 | 92 | 58 | 61.3% | 100.0% |
| İY 1.5 | İlk Motor | 67 | 36 | 31 | 53.7% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 67 | 36 | 31 | 53.7% | 100.0% |
| İY KG | Meta | 96 | 73 | 23 | 76.0% | 100.0% |
| İY KG | Temel motor | 96 | 73 | 23 | 76.0% | 100.0% |
| İY KG | Nesine | 96 | 73 | 23 | 76.0% | 100.0% |
| İY KG | İlk Motor | 48 | 36 | 12 | 75.0% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 48 | 36 | 12 | 75.0% | 100.0% |
| İY/MS | Meta | 77 | 26 | 51 | 33.8% | 100.0% |
| İY/MS | Temel motor | 77 | 26 | 51 | 33.8% | 100.0% |
| İY/MS | Nesine | 77 | 26 | 51 | 33.8% | 100.0% |
| İY/MS | İlk Motor | 56 | 19 | 37 | 33.9% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 56 | 20 | 36 | 35.7% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
