# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5326 tekil maç-pazar kaydı · 2264 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 1 | meta | 0.2296 | 0.0842 | 0.2052 | — |
| 1.5 | deneysel | Hayır | 1 | motor | 0.2265 | 0.0821 | 0.2027 | — |
| 1.5 | deneysel | Hayır | 1 | nesine | 0.0873 | 0.0140 | 0.0836 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 147 | meta | 0.7036 | 0.5097 | 0.0621 | — |
| 2.5 | deneysel | Hayır | 147 | motor | 0.7036 | 0.5096 | 0.0620 | — |
| 2.5 | deneysel | Hayır | 147 | nesine | 0.7215 | 0.5235 | 0.1086 | — |
| 2.5 & KG | deneysel | Hayır | 44 | meta | 1.2753 | 0.6994 | 0.1189 | — |
| 2.5 & KG | deneysel | Hayır | 44 | motor | 1.2755 | 0.6995 | 0.1194 | — |
| 2.5 & KG | deneysel | Hayır | 44 | nesine | 1.3077 | 0.7139 | 0.1800 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 89 | meta | 1.0342 | 0.6239 | 0.1566 | — |
| 2Y | deneysel | Hayır | 89 | motor | 1.0344 | 0.6240 | 0.1431 | — |
| 2Y | deneysel | Hayır | 89 | nesine | 1.0420 | 0.6248 | 0.1014 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 75 | meta | 0.5472 | 0.3606 | 0.0637 | — |
| 2Y KG | deneysel | Hayır | 75 | motor | 0.5474 | 0.3608 | 0.0641 | — |
| 2Y KG | deneysel | Hayır | 75 | nesine | 0.5475 | 0.3574 | 0.0822 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 42 | meta | 0.6569 | 0.4643 | 0.0616 | — |
| 3.5 | deneysel | Hayır | 42 | motor | 0.6568 | 0.4642 | 0.0758 | — |
| 3.5 | deneysel | Hayır | 42 | nesine | 0.6669 | 0.4704 | 0.1002 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 51 | meta | 0.5970 | 0.4080 | 0.1105 | — |
| 4.5 | yetersiz_ornek | Hayır | 51 | motor | 0.5970 | 0.4080 | 0.1105 | — |
| 4.5 | yetersiz_ornek | Hayır | 51 | nesine | 0.6306 | 0.4278 | 0.1582 | — |
| Dep 1.5 | deneysel | Hayır | 39 | meta | 0.6061 | 0.4165 | 0.0953 | — |
| Dep 1.5 | deneysel | Hayır | 39 | motor | 0.6060 | 0.4164 | 0.0950 | — |
| Dep 1.5 | deneysel | Hayır | 39 | nesine | 0.5861 | 0.4004 | 0.0752 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 43 | meta | 1.0857 | 0.6559 | 0.0362 | — |
| En Çok Gol Yarı | deneysel | Hayır | 43 | motor | 1.0857 | 0.6559 | 0.0360 | — |
| En Çok Gol Yarı | deneysel | Hayır | 43 | nesine | 1.0946 | 0.6607 | 0.0277 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 71 | meta | 0.6199 | 0.4312 | 0.1759 | — |
| Ev 1.5 | deneysel | Hayır | 71 | motor | 0.6200 | 0.4312 | 0.1759 | — |
| Ev 1.5 | deneysel | Hayır | 71 | nesine | 0.6025 | 0.4188 | 0.0885 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 44 | meta | 1.2765 | 0.6852 | 0.0075 | — |
| Gol Aralığı | deneysel | Hayır | 44 | motor | 1.2781 | 0.6853 | 0.0086 | — |
| Gol Aralığı | deneysel | Hayır | 44 | nesine | 1.2893 | 0.6853 | 0.0670 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 30 | meta | 0.7888 | 0.4426 | 0.2212 | — |
| Hnd(+1) | deneysel | Hayır | 30 | motor | 0.7898 | 0.4433 | 0.2218 | — |
| Hnd(+1) | deneysel | Hayır | 30 | nesine | 0.7632 | 0.4244 | 0.2646 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 39 | meta | 1.1005 | 0.6731 | 0.1497 | — |
| Hnd(-1) | deneysel | Hayır | 39 | motor | 1.1006 | 0.6732 | 0.1498 | — |
| Hnd(-1) | deneysel | Hayır | 39 | nesine | 1.1538 | 0.7069 | 0.2486 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 86 | meta | 0.6926 | 0.4994 | 0.0717 | — |
| KG | deneysel | Hayır | 86 | motor | 0.6927 | 0.4995 | 0.0787 | — |
| KG | deneysel | Hayır | 86 | nesine | 0.7089 | 0.5143 | 0.0795 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 146 | meta | 0.9976 | 0.6049 | 0.0601 | — |
| MS | deneysel | Hayır | 146 | motor | 0.9972 | 0.6048 | 0.0641 | — |
| MS | deneysel | Hayır | 146 | nesine | 1.0096 | 0.6151 | 0.1123 | — |
| MS | deneysel | Evet | 10 | meta | 0.9830 | 0.5868 | 0.1879 | — |
| MS | deneysel | Evet | 10 | motor | 0.9820 | 0.5883 | 0.2968 | — |
| MS | deneysel | Evet | 10 | nesine | 0.9801 | 0.5860 | 0.3084 | — |
| MS | deneysel | Evet | 10 | pro | 0.9971 | 0.5959 | 0.1380 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 44 | meta | 1.6320 | 0.7904 | 0.0477 | — |
| MS & KG | deneysel | Hayır | 44 | motor | 1.6315 | 0.7904 | 0.0617 | — |
| MS & KG | deneysel | Hayır | 44 | nesine | 1.6395 | 0.7945 | 0.0900 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 62 | meta | 1.0221 | 0.6213 | 0.0458 | — |
| İY | deneysel | Hayır | 62 | motor | 1.0219 | 0.6212 | 0.0458 | — |
| İY | deneysel | Hayır | 62 | nesine | 1.0215 | 0.6241 | 0.1059 | — |
| İY 1.5 | deneysel | Hayır | 75 | meta | 0.6457 | 0.4537 | 0.0357 | — |
| İY 1.5 | deneysel | Hayır | 75 | motor | 0.6457 | 0.4538 | 0.0464 | — |
| İY 1.5 | deneysel | Hayır | 75 | nesine | 0.6433 | 0.4517 | 0.0761 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 62 | meta | 1.9431 | 0.8203 | 0.0565 | — |
| İY/MS | deneysel | Hayır | 62 | motor | 1.9429 | 0.8202 | 0.0562 | — |
| İY/MS | deneysel | Hayır | 62 | nesine | 1.9498 | 0.8242 | 0.0422 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 28 | 0.7022 | 0.6790 | 0.4762 | 0.4786 |
| 2.5 | 58 | 0.7195 | 0.6853 | 0.5195 | 0.4908 |
| 2.5 & KG | 56 | 1.2184 | 1.1706 | 0.6690 | 0.6507 |
| 2Y | 58 | 1.0548 | 1.0366 | 0.6473 | 0.6316 |
| 2Y KG | 47 | 0.5782 | 0.5613 | 0.3847 | 0.3731 |
| 3.5 | 52 | 0.6690 | 0.6372 | 0.4721 | 0.4462 |
| 4.5 | 26 | 0.6235 | 0.6196 | 0.4191 | 0.4283 |
| KG | 59 | 0.6820 | 0.6760 | 0.4883 | 0.4831 |
| MS | 55 | 1.0424 | 1.0084 | 0.6344 | 0.6133 |
| MS & 2.5 | 48 | 1.6163 | 1.5862 | 0.7774 | 0.7718 |
| İY | 41 | 0.9727 | 1.0345 | 0.5865 | 0.6263 |
| İY 1.5 | 52 | 0.6343 | 0.6314 | 0.4421 | 0.4404 |
| İY KG | 37 | 0.4535 | 0.4497 | 0.2756 | 0.2710 |
| İY/MS | 41 | 1.8373 | 1.8609 | 0.7818 | 0.7979 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 28/59 | 19/28 | 18/28 | 18/28 | 0.7022 / 0.6790 / 0.7650 | 0.4762 / 0.4786 / 0.5266 |
| 2.5 | 58/147 | 33/58 | 35/58 | 35/58 | 0.7195 / 0.6853 / 0.6938 | 0.5195 / 0.4908 / 0.4957 |
| 2.5 & KG | 56/111 | 25/56 | 27/56 | 26/56 | 1.2184 / 1.1706 / 1.1733 | 0.6690 / 0.6507 / 0.6513 |
| 2Y | 58/160 | 26/58 | 24/58 | 24/58 | 1.0548 / 1.0366 / 1.0345 | 0.6473 / 0.6316 / 0.6313 |
| 2Y KG | 47/129 | 36/47 | 36/47 | 36/47 | 0.5782 / 0.5613 / 0.5555 | 0.3847 / 0.3731 / 0.3661 |
| 3.5 | 52/114 | 33/52 | 33/52 | 33/52 | 0.6690 / 0.6372 / 0.6324 | 0.4721 / 0.4462 / 0.4433 |
| 4.5 | 26/51 | 19/26 | 18/26 | 18/26 | 0.6235 / 0.6196 / 0.6808 | 0.4191 / 0.4283 / 0.4626 |
| Dep 1.5 | 0/101 | — | — | — | — | — |
| En Çok Gol Yarı | 0/109 | — | — | — | — | — |
| Ev 1.5 | 0/125 | — | — | — | — | — |
| Gol Aralığı | 0/112 | — | — | — | — | — |
| Hnd(+1) | 0/83 | — | — | — | — | — |
| Hnd(-1) | 0/112 | — | — | — | — | — |
| KG | 59/162 | 32/59 | 35/59 | 36/59 | 0.6820 / 0.6760 / 0.6759 | 0.4883 / 0.4831 / 0.4832 |
| MS | 55/156 | 30/55 | 26/55 | 26/55 | 1.0424 / 1.0084 / 1.0157 | 0.6344 / 0.6133 / 0.6214 |
| MS & 2.5 | 48/86 | 16/48 | 13/48 | 13/48 | 1.6163 / 1.5862 / 1.5892 | 0.7774 / 0.7718 / 0.7771 |
| MS & KG | 0/111 | — | — | — | — | — |
| İY | 41/62 | 21/41 | 22/41 | 20/41 | 0.9727 / 1.0345 / 1.0372 | 0.5865 / 0.6263 / 0.6301 |
| İY 1.5 | 52/130 | 33/52 | 33/52 | 34/52 | 0.6343 / 0.6314 / 0.6229 | 0.4421 / 0.4404 / 0.4336 |
| İY KG | 37/82 | 32/37 | 32/37 | 32/37 | 0.4535 / 0.4497 / 0.4470 | 0.2756 / 0.2710 / 0.2584 |
| İY/MS | 41/62 | 14/41 | 14/41 | 14/41 | 1.8373 / 1.8609 / 1.8604 | 0.7818 / 0.7979 / 0.7979 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 28 | 19/28 | 18/28 | 18/28 |
| 2.5 | 58 | 33/58 | 35/58 | 35/58 |
| 2.5 & KG | 56 | 25/56 | 27/56 | 26/56 |
| 2Y | 58 | 26/58 | 24/58 | 24/58 |
| 2Y KG | 47 | 36/47 | 36/47 | 36/47 |
| 3.5 | 52 | 33/52 | 33/52 | 33/52 |
| 4.5 | 26 | 19/26 | 18/26 | 18/26 |
| KG | 59 | 32/59 | 35/59 | 36/59 |
| MS | 55 | 30/55 | 26/55 | 26/55 |
| MS & 2.5 | 48 | 16/48 | 13/48 | 13/48 |
| İY | 41 | 21/41 | 22/41 | 20/41 |
| İY 1.5 | 52 | 33/52 | 33/52 | 34/52 |
| İY KG | 37 | 32/37 | 32/37 | 32/37 |
| İY/MS | 41 | 14/41 | 14/41 | 14/41 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.2052 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 26 | 65.4% | 0.0641 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 7 | 57.1% | 0.0740 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 79 | 50.6% | 0.0838 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 35 | 51.4% | 0.0093 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1842 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 17 | 41.2% | 0.0673 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 16 | 25.0% | 0.1640 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 6 | 50.0% | 0.2441 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 12 | 83.3% | 0.2711 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 18 | 50.0% | 0.2009 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 39 | 30.8% | 0.1078 |
| 2Y | deneysel | Hayır | 2.2–3 | 13 | 15.4% | 0.2140 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 63 | 77.8% | 0.0529 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1456 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1022 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 18 | 66.7% | 0.0642 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 8 | 87.5% | 0.2190 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 7 | 28.6% | 0.3068 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 9 | 44.4% | 0.0803 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 39 | 71.8% | 0.1133 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 12 | 91.7% | 0.2094 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 7 | 42.9% | 0.2222 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 13 | 76.9% | 0.1850 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 7 | 57.1% | 0.0505 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 15 | 46.7% | 0.0020 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 28 | 42.9% | 0.0567 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 14 | 92.9% | 0.2003 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 9 | 66.7% | 0.0236 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 26 | 57.7% | 0.2587 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 22 | 72.7% | 0.1982 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 25 | 44.0% | 0.0280 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 18 | 50.0% | 0.0768 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3499 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 12 | 75.0% | 0.2395 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3685 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 8 | 75.0% | 0.1925 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1334 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 2 | 0.0% | 0.4259 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 5 | 40.0% | 0.3190 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 5 | 60.0% | 0.0298 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 12 | 25.0% | 0.3110 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 12 | 58.3% | 0.1324 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 5 | 80.0% | 0.3899 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1470 |
| KG | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2272 |
| KG | deneysel | Hayır | 1.3–1.5 | 41 | 48.8% | 0.0967 |
| KG | deneysel | Hayır | 1.5–1.8 | 29 | 72.4% | 0.1944 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 24 | 75.0% | 0.0231 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 24 | 54.2% | 0.0675 |
| MS | deneysel | Hayır | 1.5–1.8 | 39 | 43.6% | 0.1136 |
| MS | deneysel | Hayır | 1.8–2.2 | 45 | 40.0% | 0.0170 |
| MS | deneysel | Hayır | 2.2–3 | 8 | 25.0% | 0.1140 |
| MS | deneysel | Evet | 1–1.25 | 1 | 0.0% | 0.6365 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 3 | 100.0% | 0.4800 |
| MS | deneysel | Evet | 1.8–2.2 | 5 | 20.0% | 0.2388 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.5068 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 6 | 33.3% | 0.1527 |
| MS & KG | deneysel | Hayır | 2.2–3 | 18 | 27.8% | 0.1556 |
| MS & KG | deneysel | Hayır | 3–5 | 18 | 16.7% | 0.0622 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1036 |
| İY | deneysel | Hayır | 1.5–1.8 | 14 | 50.0% | 0.1122 |
| İY | deneysel | Hayır | 1.8–2.2 | 40 | 42.5% | 0.0156 |
| İY | deneysel | Hayır | 2.2–3 | 5 | 60.0% | 0.2264 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 13 | 61.5% | 0.1982 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 11 | 63.6% | 0.0185 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 37 | 70.3% | 0.1037 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 14 | 50.0% | 0.0208 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 10 | 40.0% | 0.2624 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.0577 |
| İY/MS | deneysel | Hayır | 2.2–3 | 30 | 30.0% | 0.0579 |
| İY/MS | deneysel | Hayır | 3–5 | 12 | 25.0% | 0.1148 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 59 | 40 | 19 | 67.8% | 100.0% |
| 1.5 | Temel motor | 59 | 40 | 19 | 67.8% | 100.0% |
| 1.5 | Nesine | 59 | 40 | 19 | 67.8% | 100.0% |
| 1.5 | İlk Motor | 28 | 19 | 9 | 67.9% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 28 | 18 | 10 | 64.3% | 100.0% |
| 2.5 | Meta | 147 | 79 | 68 | 53.7% | 100.0% |
| 2.5 | Temel motor | 147 | 79 | 68 | 53.7% | 100.0% |
| 2.5 | Nesine | 147 | 78 | 69 | 53.1% | 100.0% |
| 2.5 | İlk Motor | 58 | 33 | 25 | 56.9% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 58 | 35 | 23 | 60.3% | 100.0% |
| 2.5 & KG | Meta | 111 | 41 | 70 | 36.9% | 100.0% |
| 2.5 & KG | Temel motor | 111 | 41 | 70 | 36.9% | 100.0% |
| 2.5 & KG | Nesine | 111 | 40 | 71 | 36.0% | 100.0% |
| 2.5 & KG | İlk Motor | 56 | 25 | 31 | 44.6% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 56 | 27 | 29 | 48.2% | 100.0% |
| 2Y | Meta | 160 | 69 | 91 | 43.1% | 100.0% |
| 2Y | Temel motor | 160 | 69 | 91 | 43.1% | 100.0% |
| 2Y | Nesine | 160 | 71 | 89 | 44.4% | 100.0% |
| 2Y | İlk Motor | 58 | 26 | 32 | 44.8% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 58 | 24 | 34 | 41.4% | 100.0% |
| 2Y KG | Meta | 129 | 100 | 29 | 77.5% | 100.0% |
| 2Y KG | Temel motor | 129 | 100 | 29 | 77.5% | 100.0% |
| 2Y KG | Nesine | 129 | 100 | 29 | 77.5% | 100.0% |
| 2Y KG | İlk Motor | 47 | 36 | 11 | 76.6% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 47 | 36 | 11 | 76.6% | 100.0% |
| 3.5 | Meta | 114 | 79 | 35 | 69.3% | 100.0% |
| 3.5 | Temel motor | 114 | 79 | 35 | 69.3% | 100.0% |
| 3.5 | Nesine | 114 | 79 | 35 | 69.3% | 100.0% |
| 3.5 | İlk Motor | 52 | 33 | 19 | 63.5% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 52 | 33 | 19 | 63.5% | 100.0% |
| 4.5 | Meta | 51 | 36 | 15 | 70.6% | 100.0% |
| 4.5 | Temel motor | 51 | 36 | 15 | 70.6% | 100.0% |
| 4.5 | Nesine | 51 | 36 | 15 | 70.6% | 100.0% |
| 4.5 | İlk Motor | 26 | 19 | 7 | 73.1% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 26 | 18 | 8 | 69.2% | 100.0% |
| Dep 1.5 | Meta | 101 | 67 | 34 | 66.3% | 100.0% |
| Dep 1.5 | Temel motor | 101 | 67 | 34 | 66.3% | 100.0% |
| Dep 1.5 | Nesine | 101 | 66 | 35 | 65.3% | 100.0% |
| En Çok Gol Yarı | Meta | 109 | 48 | 61 | 44.0% | 100.0% |
| En Çok Gol Yarı | Temel motor | 109 | 48 | 61 | 44.0% | 100.0% |
| En Çok Gol Yarı | Nesine | 109 | 48 | 61 | 44.0% | 100.0% |
| Ev 1.5 | Meta | 125 | 88 | 37 | 70.4% | 100.0% |
| Ev 1.5 | Temel motor | 125 | 88 | 37 | 70.4% | 100.0% |
| Ev 1.5 | Nesine | 125 | 86 | 39 | 68.8% | 100.0% |
| Gol Aralığı | Meta | 112 | 49 | 63 | 43.8% | 100.0% |
| Gol Aralığı | Temel motor | 112 | 49 | 63 | 43.8% | 100.0% |
| Gol Aralığı | Nesine | 112 | 49 | 63 | 43.8% | 100.0% |
| Hnd(+1) | Meta | 83 | 54 | 29 | 65.1% | 100.0% |
| Hnd(+1) | Temel motor | 83 | 54 | 29 | 65.1% | 100.0% |
| Hnd(+1) | Nesine | 83 | 55 | 28 | 66.3% | 100.0% |
| Hnd(-1) | Meta | 112 | 60 | 52 | 53.6% | 100.0% |
| Hnd(-1) | Temel motor | 112 | 60 | 52 | 53.6% | 100.0% |
| Hnd(-1) | Nesine | 112 | 61 | 51 | 54.5% | 100.0% |
| KG | Meta | 162 | 96 | 66 | 59.3% | 100.0% |
| KG | Temel motor | 162 | 96 | 66 | 59.3% | 100.0% |
| KG | Nesine | 162 | 92 | 70 | 56.8% | 100.0% |
| KG | İlk Motor | 59 | 32 | 27 | 54.2% | 100.0% |
| KG | Temel motor (aynı maçlar) | 59 | 35 | 24 | 59.3% | 100.0% |
| MS | Meta | 156 | 75 | 81 | 48.1% | 100.0% |
| MS | Temel motor | 156 | 75 | 81 | 48.1% | 100.0% |
| MS | Nesine | 156 | 75 | 81 | 48.1% | 100.0% |
| MS | İlk Motor | 55 | 30 | 25 | 54.5% | 100.0% |
| MS | Temel motor (aynı maçlar) | 55 | 26 | 29 | 47.3% | 100.0% |
| MS | Pro | 10 | 6 | 4 | 60.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 10 | 5 | 5 | 50.0% | 100.0% |
| MS & 2.5 | Meta | 86 | 25 | 61 | 29.1% | 100.0% |
| MS & 2.5 | Temel motor | 86 | 25 | 61 | 29.1% | 100.0% |
| MS & 2.5 | Nesine | 86 | 25 | 61 | 29.1% | 100.0% |
| MS & 2.5 | İlk Motor | 48 | 16 | 32 | 33.3% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 48 | 13 | 35 | 27.1% | 100.0% |
| MS & KG | Meta | 111 | 33 | 78 | 29.7% | 100.0% |
| MS & KG | Temel motor | 111 | 33 | 78 | 29.7% | 100.0% |
| MS & KG | Nesine | 111 | 27 | 84 | 24.3% | 100.0% |
| İY | Meta | 62 | 29 | 33 | 46.8% | 100.0% |
| İY | Temel motor | 62 | 29 | 33 | 46.8% | 100.0% |
| İY | Nesine | 62 | 28 | 34 | 45.2% | 100.0% |
| İY | İlk Motor | 41 | 21 | 20 | 51.2% | 100.0% |
| İY | Temel motor (aynı maçlar) | 41 | 22 | 19 | 53.7% | 100.0% |
| İY 1.5 | Meta | 130 | 85 | 45 | 65.4% | 100.0% |
| İY 1.5 | Temel motor | 130 | 85 | 45 | 65.4% | 100.0% |
| İY 1.5 | Nesine | 130 | 86 | 44 | 66.2% | 100.0% |
| İY 1.5 | İlk Motor | 52 | 33 | 19 | 63.5% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 52 | 33 | 19 | 63.5% | 100.0% |
| İY KG | Meta | 82 | 67 | 15 | 81.7% | 100.0% |
| İY KG | Temel motor | 82 | 67 | 15 | 81.7% | 100.0% |
| İY KG | Nesine | 82 | 67 | 15 | 81.7% | 100.0% |
| İY KG | İlk Motor | 37 | 32 | 5 | 86.5% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 37 | 32 | 5 | 86.5% | 100.0% |
| İY/MS | Meta | 62 | 20 | 42 | 32.3% | 100.0% |
| İY/MS | Temel motor | 62 | 20 | 42 | 32.3% | 100.0% |
| İY/MS | Nesine | 62 | 20 | 42 | 32.3% | 100.0% |
| İY/MS | İlk Motor | 41 | 14 | 27 | 34.1% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 41 | 14 | 27 | 34.1% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
