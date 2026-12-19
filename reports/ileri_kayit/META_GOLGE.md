# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5353 tekil maç-pazar kaydı · 2718 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 14 | meta | 0.4592 | 0.2847 | 0.2237 | — |
| 1.5 | deneysel | Hayır | 14 | motor | 0.4581 | 0.2840 | 0.1737 | — |
| 1.5 | deneysel | Hayır | 14 | nesine | 0.4164 | 0.2604 | 0.1544 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 174 | meta | 0.6978 | 0.5038 | 0.0494 | — |
| 2.5 | deneysel | Hayır | 174 | motor | 0.6978 | 0.5038 | 0.0494 | — |
| 2.5 | deneysel | Hayır | 174 | nesine | 0.7132 | 0.5151 | 0.0990 | — |
| 2.5 & KG | deneysel | Hayır | 67 | meta | 1.2353 | 0.6646 | 0.0664 | — |
| 2.5 & KG | deneysel | Hayır | 67 | motor | 1.2359 | 0.6645 | 0.0666 | — |
| 2.5 & KG | deneysel | Hayır | 67 | nesine | 1.2579 | 0.6690 | 0.0887 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 117 | meta | 1.0698 | 0.6480 | 0.1211 | — |
| 2Y | deneysel | Hayır | 117 | motor | 1.0702 | 0.6482 | 0.1113 | — |
| 2Y | deneysel | Hayır | 117 | nesine | 1.0859 | 0.6537 | 0.1008 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 99 | meta | 0.5657 | 0.3782 | 0.0386 | — |
| 2Y KG | deneysel | Hayır | 99 | motor | 0.5658 | 0.3783 | 0.0391 | — |
| 2Y KG | deneysel | Hayır | 99 | nesine | 0.5746 | 0.3825 | 0.0642 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 64 | meta | 0.7120 | 0.5168 | 0.1357 | — |
| 3.5 | deneysel | Hayır | 64 | motor | 0.7116 | 0.5164 | 0.1352 | — |
| 3.5 | deneysel | Hayır | 64 | nesine | 0.7431 | 0.5398 | 0.1823 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6474 | 0.4515 | 0.1285 | — |
| 4.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6474 | 0.4515 | 0.1285 | — |
| 4.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7177 | 0.4892 | 0.1905 | — |
| Dep 1.5 | deneysel | Hayır | 60 | meta | 0.6540 | 0.4620 | 0.0387 | — |
| Dep 1.5 | deneysel | Hayır | 60 | motor | 0.6540 | 0.4620 | 0.0586 | — |
| Dep 1.5 | deneysel | Hayır | 60 | nesine | 0.6655 | 0.4709 | 0.0877 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 63 | meta | 1.0973 | 0.6646 | 0.0543 | — |
| En Çok Gol Yarı | deneysel | Hayır | 63 | motor | 1.0973 | 0.6646 | 0.0541 | — |
| En Çok Gol Yarı | deneysel | Hayır | 63 | nesine | 1.1072 | 0.6706 | 0.0555 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 97 | meta | 0.6531 | 0.4623 | 0.1700 | — |
| Ev 1.5 | deneysel | Hayır | 97 | motor | 0.6530 | 0.4623 | 0.1699 | — |
| Ev 1.5 | deneysel | Hayır | 97 | nesine | 0.6451 | 0.4569 | 0.0977 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 67 | meta | 1.2863 | 0.6975 | 0.0744 | — |
| Gol Aralığı | deneysel | Hayır | 67 | motor | 1.2875 | 0.6977 | 0.0756 | — |
| Gol Aralığı | deneysel | Hayır | 67 | nesine | 1.2984 | 0.6998 | 0.1213 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 46 | meta | 0.9209 | 0.5349 | 0.1228 | — |
| Hnd(+1) | deneysel | Hayır | 46 | motor | 0.9213 | 0.5351 | 0.1234 | — |
| Hnd(+1) | deneysel | Hayır | 46 | nesine | 0.9561 | 0.5514 | 0.1484 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 62 | meta | 1.0186 | 0.6152 | 0.0987 | — |
| Hnd(-1) | deneysel | Hayır | 62 | motor | 1.0186 | 0.6152 | 0.0989 | — |
| Hnd(-1) | deneysel | Hayır | 62 | nesine | 1.0417 | 0.6299 | 0.1740 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 114 | meta | 0.6740 | 0.4811 | 0.0381 | — |
| KG | deneysel | Hayır | 114 | motor | 0.6740 | 0.4811 | 0.0434 | — |
| KG | deneysel | Hayır | 114 | nesine | 0.6825 | 0.4890 | 0.0515 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 160 | meta | 1.0136 | 0.6136 | 0.0577 | — |
| MS | deneysel | Hayır | 160 | motor | 1.0134 | 0.6135 | 0.0581 | — |
| MS | deneysel | Hayır | 160 | nesine | 1.0332 | 0.6260 | 0.1236 | — |
| MS | deneysel | Evet | 23 | meta | 0.9787 | 0.5859 | 0.1875 | — |
| MS | deneysel | Evet | 23 | motor | 0.9789 | 0.5872 | 0.2322 | — |
| MS | deneysel | Evet | 23 | nesine | 0.9769 | 0.5871 | 0.1435 | — |
| MS | deneysel | Evet | 23 | pro | 0.9899 | 0.5925 | 0.1058 | — |
| MS & 2.5 | deneysel | Hayır | 20 | meta | 1.5751 | 0.7463 | 0.1665 | — |
| MS & 2.5 | deneysel | Hayır | 20 | motor | 1.5748 | 0.7460 | 0.1655 | — |
| MS & 2.5 | deneysel | Hayır | 20 | nesine | 1.5707 | 0.7398 | 0.1463 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 67 | meta | 1.6300 | 0.7907 | 0.0801 | — |
| MS & KG | deneysel | Hayır | 67 | motor | 1.6297 | 0.7908 | 0.0890 | — |
| MS & KG | deneysel | Hayır | 67 | nesine | 1.6448 | 0.7956 | 0.0739 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 82 | meta | 1.0216 | 0.6203 | 0.0429 | — |
| İY | deneysel | Hayır | 82 | motor | 1.0213 | 0.6203 | 0.0430 | — |
| İY | deneysel | Hayır | 82 | nesine | 1.0194 | 0.6209 | 0.0652 | — |
| İY 1.5 | deneysel | Hayır | 101 | meta | 0.6954 | 0.5016 | 0.0581 | — |
| İY 1.5 | deneysel | Hayır | 101 | motor | 0.6953 | 0.5015 | 0.0585 | — |
| İY 1.5 | deneysel | Hayır | 101 | nesine | 0.7127 | 0.5160 | 0.0824 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 17 | meta | 0.9749 | 0.7421 | 0.3558 | — |
| İY KG | deneysel | Hayır | 17 | motor | 0.9723 | 0.7403 | 0.3545 | — |
| İY KG | deneysel | Hayır | 17 | nesine | 1.3102 | 0.9213 | 0.4623 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 82 | meta | 1.9212 | 0.8148 | 0.0947 | — |
| İY/MS | deneysel | Hayır | 82 | motor | 1.9209 | 0.8147 | 0.0944 | — |
| İY/MS | deneysel | Hayır | 82 | nesine | 1.9274 | 0.8175 | 0.0721 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 38 | 0.6428 | 0.6086 | 0.4312 | 0.4151 |
| 2.5 | 78 | 0.7493 | 0.6885 | 0.5440 | 0.4936 |
| 2.5 & KG | 76 | 1.2730 | 1.1862 | 0.6860 | 0.6462 |
| 2Y | 78 | 1.0718 | 1.0556 | 0.6589 | 0.6462 |
| 2Y KG | 65 | 0.6082 | 0.5925 | 0.4146 | 0.4029 |
| 3.5 | 72 | 0.7449 | 0.6840 | 0.5308 | 0.4908 |
| 4.5 | 33 | 0.7578 | 0.7034 | 0.5265 | 0.5005 |
| KG | 79 | 0.6956 | 0.6596 | 0.5009 | 0.4670 |
| MS | 74 | 1.0148 | 0.9975 | 0.6149 | 0.6047 |
| MS & 2.5 | 67 | 1.6244 | 1.5787 | 0.7713 | 0.7624 |
| İY | 60 | 0.9916 | 1.0221 | 0.5974 | 0.6189 |
| İY 1.5 | 72 | 0.7137 | 0.6936 | 0.5132 | 0.5002 |
| İY KG | 50 | 0.6045 | 0.5909 | 0.4083 | 0.3984 |
| İY/MS | 60 | 1.8493 | 1.8566 | 0.7910 | 0.7964 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 38/72 | 27/38 | 27/38 | 27/38 | 0.6428 / 0.6086 / 0.6589 | 0.4312 / 0.4151 / 0.4414 |
| 2.5 | 78/174 | 42/78 | 46/78 | 46/78 | 0.7493 / 0.6885 / 0.6989 | 0.5440 / 0.4936 / 0.4993 |
| 2.5 & KG | 76/134 | 33/76 | 38/76 | 37/76 | 1.2730 / 1.1862 / 1.1934 | 0.6860 / 0.6462 / 0.6449 |
| 2Y | 78/188 | 34/78 | 31/78 | 32/78 | 1.0718 / 1.0556 / 1.0607 | 0.6589 / 0.6462 / 0.6503 |
| 2Y KG | 65/153 | 47/65 | 47/65 | 47/65 | 0.6082 / 0.5925 / 0.6064 | 0.4146 / 0.4029 / 0.4111 |
| 3.5 | 72/136 | 41/72 | 40/72 | 40/72 | 0.7449 / 0.6840 / 0.6994 | 0.5308 / 0.4908 / 0.5034 |
| 4.5 | 33/58 | 21/33 | 21/33 | 21/33 | 0.7578 / 0.7034 / 0.8232 | 0.5265 / 0.5005 / 0.5632 |
| Dep 1.5 | 0/122 | — | — | — | — | — |
| En Çok Gol Yarı | 0/129 | — | — | — | — | — |
| Ev 1.5 | 0/151 | — | — | — | — | — |
| Gol Aralığı | 0/135 | — | — | — | — | — |
| Hnd(+1) | 0/99 | — | — | — | — | — |
| Hnd(-1) | 0/135 | — | — | — | — | — |
| KG | 79/190 | 43/79 | 50/79 | 49/79 | 0.6956 / 0.6596 / 0.6572 | 0.5009 / 0.4670 / 0.4651 |
| MS | 74/183 | 43/74 | 38/74 | 38/74 | 1.0148 / 0.9975 / 1.0032 | 0.6149 / 0.6047 / 0.6116 |
| MS & 2.5 | 67/106 | 23/67 | 23/67 | 23/67 | 1.6244 / 1.5787 / 1.5796 | 0.7713 / 0.7624 / 0.7642 |
| MS & KG | 0/134 | — | — | — | — | — |
| İY | 60/82 | 31/60 | 31/60 | 30/60 | 0.9916 / 1.0221 / 1.0206 | 0.5974 / 0.6189 / 0.6188 |
| İY 1.5 | 72/156 | 39/72 | 38/72 | 39/72 | 0.7137 / 0.6936 / 0.7112 | 0.5132 / 0.5002 / 0.5151 |
| İY KG | 50/99 | 37/50 | 37/50 | 37/50 | 0.6045 / 0.5909 / 0.6745 | 0.4083 / 0.3984 / 0.4370 |
| İY/MS | 60/82 | 21/60 | 22/60 | 22/60 | 1.8493 / 1.8566 / 1.8585 | 0.7910 / 0.7964 / 0.7961 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 38 | 27/38 | 27/38 | 27/38 |
| 2.5 | 78 | 42/78 | 46/78 | 46/78 |
| 2.5 & KG | 76 | 33/76 | 38/76 | 37/76 |
| 2Y | 78 | 34/78 | 31/78 | 32/78 |
| 2Y KG | 65 | 47/65 | 47/65 | 47/65 |
| 3.5 | 72 | 41/72 | 40/72 | 40/72 |
| 4.5 | 33 | 21/33 | 21/33 | 21/33 |
| KG | 79 | 43/79 | 50/79 | 49/79 |
| MS | 74 | 43/74 | 38/74 | 38/74 |
| MS & 2.5 | 67 | 23/67 | 23/67 | 23/67 |
| İY | 60 | 31/60 | 31/60 | 30/60 |
| İY 1.5 | 72 | 39/72 | 38/72 | 39/72 |
| İY KG | 50 | 37/50 | 37/50 | 37/50 |
| İY/MS | 60 | 21/60 | 22/60 | 22/60 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 12 | 91.7% | 0.1622 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 2 | 0.0% | 0.5928 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 29 | 65.5% | 0.0978 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 9 | 66.7% | 0.0183 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 93 | 52.7% | 0.0809 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 43 | 51.2% | 0.0128 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 12 | 50.0% | 0.0763 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0482 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 26 | 30.8% | 0.1068 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 7 | 42.9% | 0.3204 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1643 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 13 | 76.9% | 0.2034 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 23 | 52.2% | 0.1831 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 54 | 27.8% | 0.1376 |
| 2Y | deneysel | Hayır | 2.2–3 | 18 | 22.2% | 0.1435 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 85 | 75.3% | 0.0500 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 7 | 71.4% | 0.0589 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1022 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 29 | 58.6% | 0.1380 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 9 | 77.8% | 0.1238 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 16 | 31.2% | 0.2828 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1269 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 45 | 66.7% | 0.1309 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 21 | 76.2% | 0.0518 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 9 | 44.4% | 0.2042 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0371 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 11 | 63.6% | 0.1172 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 18 | 44.4% | 0.0194 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 45 | 40.0% | 0.0683 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 18 | 77.8% | 0.1837 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 12 | 58.3% | 0.0649 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 36 | 61.1% | 0.2448 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 31 | 64.5% | 0.1159 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 39 | 38.5% | 0.0827 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 26 | 42.3% | 0.0567 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 2 | 50.0% | 0.1445 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 20 | 70.0% | 0.2260 |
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
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 17 | 29.4% | 0.2656 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 21 | 57.1% | 0.0935 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 9 | 66.7% | 0.2650 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1470 |
| KG | deneysel | Hayır | 1.25–1.3 | 9 | 66.7% | 0.0402 |
| KG | deneysel | Hayır | 1.3–1.5 | 59 | 54.2% | 0.0575 |
| KG | deneysel | Hayır | 1.5–1.8 | 35 | 71.4% | 0.1852 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 25 | 72.0% | 0.0259 |
| MS | deneysel | Hayır | 1.25–1.3 | 7 | 42.9% | 0.2158 |
| MS | deneysel | Hayır | 1.3–1.5 | 29 | 51.7% | 0.0701 |
| MS | deneysel | Hayır | 1.5–1.8 | 43 | 44.2% | 0.1065 |
| MS | deneysel | Hayır | 1.8–2.2 | 48 | 39.6% | 0.0230 |
| MS | deneysel | Hayır | 2.2–3 | 8 | 25.0% | 0.1140 |
| MS | deneysel | Evet | 1–1.25 | 2 | 50.0% | 0.4475 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.3–1.5 | 2 | 50.0% | 0.5297 |
| MS | deneysel | Evet | 1.5–1.8 | 8 | 62.5% | 0.1134 |
| MS | deneysel | Evet | 1.8–2.2 | 9 | 55.6% | 0.1307 |
| MS | deneysel | Evet | 2.2–3 | 1 | 100.0% | 0.6331 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0220 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 4 | 50.0% | 0.0741 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 10 | 50.0% | 0.1996 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 4 | 50.0% | 0.2486 |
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
| MS & KG | deneysel | Hayır | 2.2–3 | 26 | 26.9% | 0.0844 |
| MS & KG | deneysel | Hayır | 3–5 | 29 | 27.6% | 0.0433 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1036 |
| İY | deneysel | Hayır | 1.5–1.8 | 20 | 55.0% | 0.0698 |
| İY | deneysel | Hayır | 1.8–2.2 | 53 | 39.6% | 0.0133 |
| İY | deneysel | Hayır | 2.2–3 | 6 | 66.7% | 0.2946 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 17 | 52.9% | 0.1705 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 13 | 53.8% | 0.1166 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 54 | 57.4% | 0.0287 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 17 | 52.9% | 0.0058 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 17 | 41.2% | 0.3558 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.2826 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 14 | 42.9% | 0.0634 |
| İY/MS | deneysel | Hayır | 2.2–3 | 38 | 26.3% | 0.0760 |
| İY/MS | deneysel | Hayır | 3–5 | 18 | 38.9% | 0.1570 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 72 | 50 | 22 | 69.4% | 100.0% |
| 1.5 | Temel motor | 72 | 50 | 22 | 69.4% | 100.0% |
| 1.5 | Nesine | 72 | 50 | 22 | 69.4% | 100.0% |
| 1.5 | İlk Motor | 38 | 27 | 11 | 71.1% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 38 | 27 | 11 | 71.1% | 100.0% |
| 2.5 | Meta | 174 | 96 | 78 | 55.2% | 100.0% |
| 2.5 | Temel motor | 174 | 96 | 78 | 55.2% | 100.0% |
| 2.5 | Nesine | 174 | 95 | 79 | 54.6% | 100.0% |
| 2.5 | İlk Motor | 78 | 42 | 36 | 53.8% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 78 | 46 | 32 | 59.0% | 100.0% |
| 2.5 & KG | Meta | 134 | 55 | 79 | 41.0% | 100.0% |
| 2.5 & KG | Temel motor | 134 | 55 | 79 | 41.0% | 100.0% |
| 2.5 & KG | Nesine | 134 | 54 | 80 | 40.3% | 100.0% |
| 2.5 & KG | İlk Motor | 76 | 33 | 43 | 43.4% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 76 | 38 | 38 | 50.0% | 100.0% |
| 2Y | Meta | 188 | 77 | 111 | 41.0% | 100.0% |
| 2Y | Temel motor | 188 | 77 | 111 | 41.0% | 100.0% |
| 2Y | Nesine | 188 | 80 | 108 | 42.6% | 100.0% |
| 2Y | İlk Motor | 78 | 34 | 44 | 43.6% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 78 | 31 | 47 | 39.7% | 100.0% |
| 2Y KG | Meta | 153 | 116 | 37 | 75.8% | 100.0% |
| 2Y KG | Temel motor | 153 | 116 | 37 | 75.8% | 100.0% |
| 2Y KG | Nesine | 153 | 116 | 37 | 75.8% | 100.0% |
| 2Y KG | İlk Motor | 65 | 47 | 18 | 72.3% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 65 | 47 | 18 | 72.3% | 100.0% |
| 3.5 | Meta | 136 | 87 | 49 | 64.0% | 100.0% |
| 3.5 | Temel motor | 136 | 87 | 49 | 64.0% | 100.0% |
| 3.5 | Nesine | 136 | 87 | 49 | 64.0% | 100.0% |
| 3.5 | İlk Motor | 72 | 41 | 31 | 56.9% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 72 | 40 | 32 | 55.6% | 100.0% |
| 4.5 | Meta | 58 | 39 | 19 | 67.2% | 100.0% |
| 4.5 | Temel motor | 58 | 39 | 19 | 67.2% | 100.0% |
| 4.5 | Nesine | 58 | 39 | 19 | 67.2% | 100.0% |
| 4.5 | İlk Motor | 33 | 21 | 12 | 63.6% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 33 | 21 | 12 | 63.6% | 100.0% |
| Dep 1.5 | Meta | 122 | 77 | 45 | 63.1% | 100.0% |
| Dep 1.5 | Temel motor | 122 | 77 | 45 | 63.1% | 100.0% |
| Dep 1.5 | Nesine | 122 | 74 | 48 | 60.7% | 100.0% |
| En Çok Gol Yarı | Meta | 129 | 55 | 74 | 42.6% | 100.0% |
| En Çok Gol Yarı | Temel motor | 129 | 55 | 74 | 42.6% | 100.0% |
| En Çok Gol Yarı | Nesine | 129 | 55 | 74 | 42.6% | 100.0% |
| Ev 1.5 | Meta | 151 | 101 | 50 | 66.9% | 100.0% |
| Ev 1.5 | Temel motor | 151 | 101 | 50 | 66.9% | 100.0% |
| Ev 1.5 | Nesine | 151 | 100 | 51 | 66.2% | 100.0% |
| Gol Aralığı | Meta | 135 | 56 | 79 | 41.5% | 100.0% |
| Gol Aralığı | Temel motor | 135 | 56 | 79 | 41.5% | 100.0% |
| Gol Aralığı | Nesine | 135 | 56 | 79 | 41.5% | 100.0% |
| Hnd(+1) | Meta | 99 | 61 | 38 | 61.6% | 100.0% |
| Hnd(+1) | Temel motor | 99 | 61 | 38 | 61.6% | 100.0% |
| Hnd(+1) | Nesine | 99 | 62 | 37 | 62.6% | 100.0% |
| Hnd(-1) | Meta | 135 | 74 | 61 | 54.8% | 100.0% |
| Hnd(-1) | Temel motor | 135 | 74 | 61 | 54.8% | 100.0% |
| Hnd(-1) | Nesine | 135 | 76 | 59 | 56.3% | 100.0% |
| KG | Meta | 190 | 116 | 74 | 61.1% | 100.0% |
| KG | Temel motor | 190 | 116 | 74 | 61.1% | 100.0% |
| KG | Nesine | 190 | 110 | 80 | 57.9% | 100.0% |
| KG | İlk Motor | 79 | 43 | 36 | 54.4% | 100.0% |
| KG | Temel motor (aynı maçlar) | 79 | 50 | 29 | 63.3% | 100.0% |
| MS | Meta | 183 | 90 | 93 | 49.2% | 100.0% |
| MS | Temel motor | 183 | 90 | 93 | 49.2% | 100.0% |
| MS | Nesine | 183 | 90 | 93 | 49.2% | 100.0% |
| MS | İlk Motor | 74 | 43 | 31 | 58.1% | 100.0% |
| MS | Temel motor (aynı maçlar) | 74 | 38 | 36 | 51.4% | 100.0% |
| MS | Pro | 23 | 13 | 10 | 56.5% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 23 | 14 | 9 | 60.9% | 100.0% |
| MS & 2.5 | Meta | 106 | 35 | 71 | 33.0% | 100.0% |
| MS & 2.5 | Temel motor | 106 | 35 | 71 | 33.0% | 100.0% |
| MS & 2.5 | Nesine | 106 | 35 | 71 | 33.0% | 100.0% |
| MS & 2.5 | İlk Motor | 67 | 23 | 44 | 34.3% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 67 | 23 | 44 | 34.3% | 100.0% |
| MS & KG | Meta | 134 | 41 | 93 | 30.6% | 100.0% |
| MS & KG | Temel motor | 134 | 41 | 93 | 30.6% | 100.0% |
| MS & KG | Nesine | 134 | 34 | 100 | 25.4% | 100.0% |
| İY | Meta | 82 | 38 | 44 | 46.3% | 100.0% |
| İY | Temel motor | 82 | 38 | 44 | 46.3% | 100.0% |
| İY | Nesine | 82 | 38 | 44 | 46.3% | 100.0% |
| İY | İlk Motor | 60 | 31 | 29 | 51.7% | 100.0% |
| İY | Temel motor (aynı maçlar) | 60 | 31 | 29 | 51.7% | 100.0% |
| İY 1.5 | Meta | 156 | 93 | 63 | 59.6% | 100.0% |
| İY 1.5 | Temel motor | 156 | 93 | 63 | 59.6% | 100.0% |
| İY 1.5 | Nesine | 156 | 94 | 62 | 60.3% | 100.0% |
| İY 1.5 | İlk Motor | 72 | 39 | 33 | 54.2% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 72 | 38 | 34 | 52.8% | 100.0% |
| İY KG | Meta | 99 | 74 | 25 | 74.7% | 100.0% |
| İY KG | Temel motor | 99 | 74 | 25 | 74.7% | 100.0% |
| İY KG | Nesine | 99 | 74 | 25 | 74.7% | 100.0% |
| İY KG | İlk Motor | 50 | 37 | 13 | 74.0% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 50 | 37 | 13 | 74.0% | 100.0% |
| İY/MS | Meta | 82 | 28 | 54 | 34.1% | 100.0% |
| İY/MS | Temel motor | 82 | 28 | 54 | 34.1% | 100.0% |
| İY/MS | Nesine | 82 | 28 | 54 | 34.1% | 100.0% |
| İY/MS | İlk Motor | 60 | 21 | 39 | 35.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 60 | 22 | 38 | 36.7% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
