# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7015 tekil maç-pazar kaydı · 4761 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 78 | meta | 0.4754 | 0.2984 | 0.0998 | — |
| 1.5 | deneysel | Hayır | 78 | motor | 0.4746 | 0.2978 | 0.1045 | — |
| 1.5 | deneysel | Hayır | 78 | nesine | 0.4534 | 0.2858 | 0.0844 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 290 | meta | 0.7029 | 0.5085 | 0.0765 | — |
| 2.5 | deneysel | Hayır | 290 | motor | 0.7030 | 0.5085 | 0.0766 | — |
| 2.5 | deneysel | Hayır | 290 | nesine | 0.7239 | 0.5242 | 0.0945 | — |
| 2.5 & KG | deneysel | Hayır | 178 | meta | 1.2406 | 0.6728 | 0.0296 | — |
| 2.5 & KG | deneysel | Hayır | 178 | motor | 1.2413 | 0.6729 | 0.0312 | — |
| 2.5 & KG | deneysel | Hayır | 178 | nesine | 1.2649 | 0.6822 | 0.0735 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 246 | meta | 1.0707 | 0.6460 | 0.0530 | — |
| 2Y | deneysel | Hayır | 246 | motor | 1.0710 | 0.6461 | 0.0531 | — |
| 2Y | deneysel | Hayır | 246 | nesine | 1.0794 | 0.6486 | 0.0519 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 205 | meta | 0.5669 | 0.3796 | 0.0419 | — |
| 2Y KG | deneysel | Hayır | 205 | motor | 0.5669 | 0.3796 | 0.0424 | — |
| 2Y KG | deneysel | Hayır | 205 | nesine | 0.5723 | 0.3824 | 0.0579 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 169 | meta | 0.6998 | 0.5050 | 0.0853 | — |
| 3.5 | deneysel | Hayır | 169 | motor | 0.6995 | 0.5048 | 0.0848 | — |
| 3.5 | deneysel | Hayır | 169 | nesine | 0.7352 | 0.5315 | 0.1376 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 2 | meta | 0.3403 | 0.1668 | 0.2882 | — |
| 4.5 | deneysel | Hayır | 2 | motor | 0.3377 | 0.1647 | 0.2864 | — |
| 4.5 | deneysel | Hayır | 2 | nesine | 0.2703 | 0.1127 | 0.2366 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 157 | meta | 0.6573 | 0.4659 | 0.0334 | — |
| Dep 1.5 | deneysel | Hayır | 157 | motor | 0.6572 | 0.4658 | 0.0351 | — |
| Dep 1.5 | deneysel | Hayır | 157 | nesine | 0.6646 | 0.4732 | 0.1020 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 175 | meta | 1.0695 | 0.6451 | 0.0157 | — |
| En Çok Gol Yarı | deneysel | Hayır | 175 | motor | 1.0696 | 0.6451 | 0.0159 | — |
| En Çok Gol Yarı | deneysel | Hayır | 175 | nesine | 1.0721 | 0.6460 | 0.0073 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 201 | meta | 0.6671 | 0.4748 | 0.0833 | — |
| Ev 1.5 | deneysel | Hayır | 201 | motor | 0.6670 | 0.4748 | 0.0832 | — |
| Ev 1.5 | deneysel | Hayır | 201 | nesine | 0.6702 | 0.4777 | 0.0417 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 179 | meta | 1.2490 | 0.6924 | 0.0603 | — |
| Gol Aralığı | deneysel | Hayır | 179 | motor | 1.2493 | 0.6925 | 0.0615 | — |
| Gol Aralığı | deneysel | Hayır | 179 | nesine | 1.2595 | 0.6978 | 0.0932 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 122 | meta | 0.9183 | 0.5348 | 0.0741 | — |
| Hnd(+1) | deneysel | Hayır | 122 | motor | 0.9185 | 0.5349 | 0.0749 | — |
| Hnd(+1) | deneysel | Hayır | 122 | nesine | 0.9535 | 0.5499 | 0.0950 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 159 | meta | 1.0044 | 0.5971 | 0.0412 | — |
| Hnd(-1) | deneysel | Hayır | 159 | motor | 1.0047 | 0.5972 | 0.0413 | — |
| Hnd(-1) | deneysel | Hayır | 159 | nesine | 1.0316 | 0.6089 | 0.0780 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 229 | meta | 0.6735 | 0.4806 | 0.0349 | — |
| KG | deneysel | Hayır | 229 | motor | 0.6735 | 0.4806 | 0.0376 | — |
| KG | deneysel | Hayır | 229 | nesine | 0.6805 | 0.4869 | 0.0297 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 243 | meta | 1.0126 | 0.6103 | 0.0452 | — |
| MS | deneysel | Hayır | 243 | motor | 1.0125 | 0.6103 | 0.0457 | — |
| MS | deneysel | Hayır | 243 | nesine | 1.0277 | 0.6194 | 0.0858 | — |
| MS | deneysel | Evet | 67 | meta | 1.0159 | 0.6089 | 0.0529 | — |
| MS | deneysel | Evet | 67 | motor | 1.0169 | 0.6100 | 0.1192 | — |
| MS | deneysel | Evet | 67 | nesine | 1.0191 | 0.6102 | 0.1132 | — |
| MS | deneysel | Evet | 67 | pro | 1.0243 | 0.6158 | 0.0612 | — |
| MS & 2.5 | deneysel | Hayır | 115 | meta | 1.6698 | 0.7864 | 0.0483 | — |
| MS & 2.5 | deneysel | Hayır | 115 | motor | 1.6701 | 0.7865 | 0.0488 | — |
| MS & 2.5 | deneysel | Hayır | 115 | nesine | 1.6770 | 0.7882 | 0.0243 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 178 | meta | 1.6438 | 0.7910 | 0.0412 | — |
| MS & KG | deneysel | Hayır | 178 | motor | 1.6435 | 0.7911 | 0.0419 | — |
| MS & KG | deneysel | Hayır | 178 | nesine | 1.6522 | 0.7945 | 0.0538 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 162 | meta | 1.0299 | 0.6247 | 0.0472 | — |
| İY | deneysel | Hayır | 162 | motor | 1.0298 | 0.6247 | 0.0448 | — |
| İY | deneysel | Hayır | 162 | nesine | 1.0267 | 0.6238 | 0.0325 | — |
| İY 1.5 | deneysel | Hayır | 207 | meta | 0.6893 | 0.4955 | 0.0884 | — |
| İY 1.5 | deneysel | Hayır | 207 | motor | 0.6892 | 0.4954 | 0.0922 | — |
| İY 1.5 | deneysel | Hayır | 207 | nesine | 0.7078 | 0.5106 | 0.0905 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 86 | meta | 0.6068 | 0.4133 | 0.0689 | — |
| İY KG | deneysel | Hayır | 86 | motor | 0.6066 | 0.4132 | 0.0677 | — |
| İY KG | deneysel | Hayır | 86 | nesine | 0.6947 | 0.4570 | 0.1691 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 162 | meta | 2.0215 | 0.8455 | 0.0686 | — |
| İY/MS | deneysel | Hayır | 162 | motor | 2.0219 | 0.8454 | 0.0681 | — |
| İY/MS | deneysel | Hayır | 162 | nesine | 2.0423 | 0.8512 | 0.0819 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 86 | 0.5776 | 0.5465 | 0.3828 | 0.3614 |
| 2.5 | 160 | 0.7393 | 0.6883 | 0.5366 | 0.4939 |
| 2.5 & KG | 157 | 1.2728 | 1.2041 | 0.6874 | 0.6558 |
| 2Y | 163 | 1.0796 | 1.0683 | 0.6582 | 0.6491 |
| 2Y KG | 144 | 0.5835 | 0.5721 | 0.3935 | 0.3843 |
| 3.5 | 151 | 0.7076 | 0.6737 | 0.5057 | 0.4810 |
| 4.5 | 55 | 0.7047 | 0.6585 | 0.4848 | 0.4598 |
| KG | 161 | 0.6857 | 0.6637 | 0.4917 | 0.4711 |
| MS | 159 | 1.0392 | 1.0167 | 0.6257 | 0.6130 |
| MS & 2.5 | 145 | 1.6952 | 1.6463 | 0.8046 | 0.7839 |
| İY | 130 | 1.0460 | 1.0356 | 0.6350 | 0.6266 |
| İY 1.5 | 151 | 0.7013 | 0.6862 | 0.5044 | 0.4932 |
| İY KG | 105 | 0.5744 | 0.5715 | 0.3845 | 0.3817 |
| İY/MS | 130 | 2.0333 | 2.0121 | 0.8523 | 0.8416 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 86/136 | 64/86 | 65/86 | 65/86 | 0.5776 / 0.5465 / 0.5704 | 0.3828 / 0.3614 / 0.3747 |
| 2.5 | 160/290 | 87/160 | 98/160 | 98/160 | 0.7393 / 0.6883 / 0.7006 | 0.5366 / 0.4939 / 0.5027 |
| 2.5 & KG | 157/245 | 69/157 | 76/157 | 75/157 | 1.2728 / 1.2041 / 1.2163 | 0.6874 / 0.6558 / 0.6593 |
| 2Y | 163/317 | 72/163 | 67/163 | 67/163 | 1.0796 / 1.0683 / 1.0706 | 0.6582 / 0.6491 / 0.6504 |
| 2Y KG | 144/259 | 106/144 | 106/144 | 106/144 | 0.5835 / 0.5721 / 0.5754 | 0.3935 / 0.3843 / 0.3857 |
| 3.5 | 151/241 | 88/151 | 91/151 | 90/151 | 0.7076 / 0.6737 / 0.6912 | 0.5057 / 0.4810 / 0.4957 |
| 4.5 | 55/89 | 37/55 | 37/55 | 37/55 | 0.7047 / 0.6585 / 0.7561 | 0.4848 / 0.4598 / 0.5095 |
| Dep 1.5 | 0/219 | — | — | — | — | — |
| En Çok Gol Yarı | 0/241 | — | — | — | — | — |
| Ev 1.5 | 0/255 | — | — | — | — | — |
| Gol Aralığı | 0/247 | — | — | — | — | — |
| Hnd(+1) | 0/175 | — | — | — | — | — |
| Hnd(-1) | 0/232 | — | — | — | — | — |
| KG | 161/305 | 93/161 | 99/161 | 98/161 | 0.6857 / 0.6637 / 0.6634 | 0.4917 / 0.4711 / 0.4709 |
| MS | 159/310 | 84/159 | 76/159 | 76/159 | 1.0392 / 1.0167 / 1.0199 | 0.6257 / 0.6130 / 0.6158 |
| MS & 2.5 | 145/201 | 46/145 | 44/145 | 45/145 | 1.6952 / 1.6463 / 1.6503 | 0.8046 / 0.7839 / 0.7868 |
| MS & KG | 0/245 | — | — | — | — | — |
| İY | 130/162 | 59/130 | 61/130 | 62/130 | 1.0460 / 1.0356 / 1.0321 | 0.6350 / 0.6266 / 0.6246 |
| İY 1.5 | 151/262 | 82/151 | 86/151 | 87/151 | 0.7013 / 0.6862 / 0.7019 | 0.5044 / 0.4932 / 0.5068 |
| İY KG | 105/168 | 79/105 | 79/105 | 79/105 | 0.5744 / 0.5715 / 0.6374 | 0.3845 / 0.3817 / 0.4127 |
| İY/MS | 130/162 | 33/130 | 35/130 | 35/130 | 2.0333 / 2.0121 / 2.0315 | 0.8523 / 0.8416 / 0.8454 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 86 | 64/86 | 65/86 | 65/86 |
| 2.5 | 160 | 87/160 | 98/160 | 98/160 |
| 2.5 & KG | 157 | 69/157 | 76/157 | 75/157 |
| 2Y | 163 | 72/163 | 67/163 | 67/163 |
| 2Y KG | 144 | 106/144 | 106/144 | 106/144 |
| 3.5 | 151 | 88/151 | 91/151 | 90/151 |
| 4.5 | 55 | 37/55 | 37/55 | 37/55 |
| KG | 161 | 93/161 | 99/161 | 98/161 |
| MS | 159 | 84/159 | 76/159 | 76/159 |
| MS & 2.5 | 145 | 46/145 | 44/145 | 45/145 |
| İY | 130 | 59/130 | 61/130 | 62/130 |
| İY 1.5 | 151 | 82/151 | 86/151 | 87/151 |
| İY KG | 105 | 79/105 | 79/105 | 79/105 |
| İY/MS | 130 | 33/130 | 35/130 | 35/130 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 71 | 84.5% | 0.0950 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6034 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 45 | 57.8% | 0.1315 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 16 | 62.5% | 0.0161 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 146 | 52.1% | 0.0677 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 83 | 61.4% | 0.0892 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 22 | 45.5% | 0.1191 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 82 | 47.6% | 0.0095 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 73 | 38.4% | 0.0309 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 8 | 50.0% | 0.3038 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 16 | 68.8% | 0.1848 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 53 | 54.7% | 0.0422 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 110 | 38.2% | 0.0355 |
| 2Y | deneysel | Hayır | 2.2–3 | 55 | 29.1% | 0.0767 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 176 | 76.7% | 0.0464 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 18 | 61.1% | 0.0446 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 11 | 54.5% | 0.1115 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 73 | 58.9% | 0.1404 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 26 | 69.2% | 0.0294 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 49 | 46.9% | 0.1394 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 21 | 61.9% | 0.0902 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 2 | 100.0% | 0.2882 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 53 | 75.5% | 0.0485 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 24 | 58.3% | 0.0658 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 55 | 47.3% | 0.1125 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 25 | 64.0% | 0.1221 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 52 | 51.9% | 0.0574 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 123 | 43.9% | 0.0117 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 41 | 70.7% | 0.0277 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 20 | 50.0% | 0.1501 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 84 | 64.3% | 0.1752 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 56 | 50.0% | 0.0270 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 103 | 38.8% | 0.0807 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 72 | 41.7% | 0.0406 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.1088 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 52 | 65.4% | 0.0979 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 17 | 70.6% | 0.1420 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 28 | 60.7% | 0.0657 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.0929 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 7 | 42.9% | 0.3313 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 26 | 61.5% | 0.1821 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 16 | 75.0% | 0.1162 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 44 | 54.5% | 0.0234 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 51 | 43.1% | 0.0745 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 22 | 54.5% | 0.1407 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 17 | 58.8% | 0.1900 |
| KG | deneysel | Hayır | 1.25–1.3 | 18 | 66.7% | 0.0340 |
| KG | deneysel | Hayır | 1.3–1.5 | 120 | 57.5% | 0.0210 |
| KG | deneysel | Hayır | 1.5–1.8 | 74 | 63.5% | 0.1067 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 31 | 71.0% | 0.0264 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 49 | 53.1% | 0.0561 |
| MS | deneysel | Hayır | 1.5–1.8 | 70 | 51.4% | 0.0705 |
| MS | deneysel | Hayır | 1.8–2.2 | 74 | 33.8% | 0.0813 |
| MS | deneysel | Hayır | 2.2–3 | 10 | 20.0% | 0.1623 |
| MS | deneysel | Evet | 1–1.25 | 7 | 71.4% | 0.2456 |
| MS | deneysel | Evet | 1.25–1.3 | 3 | 100.0% | 0.3559 |
| MS | deneysel | Evet | 1.3–1.5 | 4 | 50.0% | 0.2351 |
| MS | deneysel | Evet | 1.5–1.8 | 20 | 50.0% | 0.0770 |
| MS | deneysel | Evet | 1.8–2.2 | 27 | 48.1% | 0.0633 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 10 | 40.0% | 0.0773 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 18 | 44.4% | 0.0335 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 53 | 34.0% | 0.1023 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 31 | 19.4% | 0.0486 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5533 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0203 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 14 | 35.7% | 0.1919 |
| MS & KG | deneysel | Hayır | 2.2–3 | 74 | 24.3% | 0.0637 |
| MS & KG | deneysel | Hayır | 3–5 | 83 | 24.1% | 0.0089 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 32 | 53.1% | 0.1286 |
| İY | deneysel | Hayır | 1.8–2.2 | 115 | 40.9% | 0.0189 |
| İY | deneysel | Hayır | 2.2–3 | 10 | 40.0% | 0.0273 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 43 | 58.1% | 0.1103 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 51.9% | 0.1386 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 109 | 58.7% | 0.0504 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 28 | 67.9% | 0.1547 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 86 | 72.1% | 0.0689 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 16 | 43.8% | 0.2083 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 27 | 25.9% | 0.1253 |
| İY/MS | deneysel | Hayır | 2.2–3 | 69 | 27.5% | 0.0430 |
| İY/MS | deneysel | Hayır | 3–5 | 47 | 19.1% | 0.0745 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 136 | 102 | 34 | 75.0% | 100.0% |
| 1.5 | Temel motor | 136 | 102 | 34 | 75.0% | 100.0% |
| 1.5 | Nesine | 136 | 102 | 34 | 75.0% | 100.0% |
| 1.5 | İlk Motor | 86 | 64 | 22 | 74.4% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 86 | 65 | 21 | 75.6% | 100.0% |
| 2.5 | Meta | 290 | 163 | 127 | 56.2% | 100.0% |
| 2.5 | Temel motor | 290 | 163 | 127 | 56.2% | 100.0% |
| 2.5 | Nesine | 290 | 162 | 128 | 55.9% | 100.0% |
| 2.5 | İlk Motor | 160 | 87 | 73 | 54.4% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 160 | 98 | 62 | 61.3% | 100.0% |
| 2.5 & KG | Meta | 245 | 103 | 142 | 42.0% | 100.0% |
| 2.5 & KG | Temel motor | 245 | 103 | 142 | 42.0% | 100.0% |
| 2.5 & KG | Nesine | 245 | 102 | 143 | 41.6% | 100.0% |
| 2.5 & KG | İlk Motor | 157 | 69 | 88 | 43.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 157 | 76 | 81 | 48.4% | 100.0% |
| 2Y | Meta | 317 | 136 | 181 | 42.9% | 100.0% |
| 2Y | Temel motor | 317 | 136 | 181 | 42.9% | 100.0% |
| 2Y | Nesine | 317 | 138 | 179 | 43.5% | 100.0% |
| 2Y | İlk Motor | 163 | 72 | 91 | 44.2% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 163 | 67 | 96 | 41.1% | 100.0% |
| 2Y KG | Meta | 259 | 194 | 65 | 74.9% | 100.0% |
| 2Y KG | Temel motor | 259 | 194 | 65 | 74.9% | 100.0% |
| 2Y KG | Nesine | 259 | 194 | 65 | 74.9% | 100.0% |
| 2Y KG | İlk Motor | 144 | 106 | 38 | 73.6% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 144 | 106 | 38 | 73.6% | 100.0% |
| 3.5 | Meta | 241 | 151 | 90 | 62.7% | 100.0% |
| 3.5 | Temel motor | 241 | 151 | 90 | 62.7% | 100.0% |
| 3.5 | Nesine | 241 | 150 | 91 | 62.2% | 100.0% |
| 3.5 | İlk Motor | 151 | 88 | 63 | 58.3% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 151 | 91 | 60 | 60.3% | 100.0% |
| 4.5 | Meta | 89 | 63 | 26 | 70.8% | 100.0% |
| 4.5 | Temel motor | 89 | 63 | 26 | 70.8% | 100.0% |
| 4.5 | Nesine | 89 | 63 | 26 | 70.8% | 100.0% |
| 4.5 | İlk Motor | 55 | 37 | 18 | 67.3% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 55 | 37 | 18 | 67.3% | 100.0% |
| Dep 1.5 | Meta | 219 | 135 | 84 | 61.6% | 100.0% |
| Dep 1.5 | Temel motor | 219 | 135 | 84 | 61.6% | 100.0% |
| Dep 1.5 | Nesine | 219 | 130 | 89 | 59.4% | 100.0% |
| En Çok Gol Yarı | Meta | 241 | 110 | 131 | 45.6% | 100.0% |
| En Çok Gol Yarı | Temel motor | 241 | 110 | 131 | 45.6% | 100.0% |
| En Çok Gol Yarı | Nesine | 241 | 110 | 131 | 45.6% | 100.0% |
| Ev 1.5 | Meta | 255 | 159 | 96 | 62.4% | 100.0% |
| Ev 1.5 | Temel motor | 255 | 159 | 96 | 62.4% | 100.0% |
| Ev 1.5 | Nesine | 255 | 158 | 97 | 62.0% | 100.0% |
| Gol Aralığı | Meta | 247 | 100 | 147 | 40.5% | 100.0% |
| Gol Aralığı | Temel motor | 247 | 100 | 147 | 40.5% | 100.0% |
| Gol Aralığı | Nesine | 247 | 100 | 147 | 40.5% | 100.0% |
| Hnd(+1) | Meta | 175 | 109 | 66 | 62.3% | 100.0% |
| Hnd(+1) | Temel motor | 175 | 109 | 66 | 62.3% | 100.0% |
| Hnd(+1) | Nesine | 175 | 110 | 65 | 62.9% | 100.0% |
| Hnd(-1) | Meta | 232 | 127 | 105 | 54.7% | 100.0% |
| Hnd(-1) | Temel motor | 232 | 127 | 105 | 54.7% | 100.0% |
| Hnd(-1) | Nesine | 232 | 129 | 103 | 55.6% | 100.0% |
| KG | Meta | 305 | 184 | 121 | 60.3% | 100.0% |
| KG | Temel motor | 305 | 184 | 121 | 60.3% | 100.0% |
| KG | Nesine | 305 | 178 | 127 | 58.4% | 100.0% |
| KG | İlk Motor | 161 | 93 | 68 | 57.8% | 100.0% |
| KG | Temel motor (aynı maçlar) | 161 | 99 | 62 | 61.5% | 100.0% |
| MS | Meta | 310 | 150 | 160 | 48.4% | 100.0% |
| MS | Temel motor | 310 | 151 | 159 | 48.7% | 100.0% |
| MS | Nesine | 310 | 151 | 159 | 48.7% | 100.0% |
| MS | İlk Motor | 159 | 84 | 75 | 52.8% | 100.0% |
| MS | Temel motor (aynı maçlar) | 159 | 76 | 83 | 47.8% | 100.0% |
| MS | Pro | 67 | 35 | 32 | 52.2% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 67 | 35 | 32 | 52.2% | 100.0% |
| MS & 2.5 | Meta | 201 | 63 | 138 | 31.3% | 100.0% |
| MS & 2.5 | Temel motor | 201 | 63 | 138 | 31.3% | 100.0% |
| MS & 2.5 | Nesine | 201 | 64 | 137 | 31.8% | 100.0% |
| MS & 2.5 | İlk Motor | 145 | 46 | 99 | 31.7% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 145 | 44 | 101 | 30.3% | 100.0% |
| MS & KG | Meta | 245 | 68 | 177 | 27.8% | 100.0% |
| MS & KG | Temel motor | 245 | 68 | 177 | 27.8% | 100.0% |
| MS & KG | Nesine | 245 | 62 | 183 | 25.3% | 100.0% |
| İY | Meta | 162 | 72 | 90 | 44.4% | 100.0% |
| İY | Temel motor | 162 | 72 | 90 | 44.4% | 100.0% |
| İY | Nesine | 162 | 74 | 88 | 45.7% | 100.0% |
| İY | İlk Motor | 130 | 59 | 71 | 45.4% | 100.0% |
| İY | Temel motor (aynı maçlar) | 130 | 61 | 69 | 46.9% | 100.0% |
| İY 1.5 | Meta | 262 | 159 | 103 | 60.7% | 100.0% |
| İY 1.5 | Temel motor | 262 | 159 | 103 | 60.7% | 100.0% |
| İY 1.5 | Nesine | 262 | 160 | 102 | 61.1% | 100.0% |
| İY 1.5 | İlk Motor | 151 | 82 | 69 | 54.3% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 151 | 86 | 65 | 57.0% | 100.0% |
| İY KG | Meta | 168 | 129 | 39 | 76.8% | 100.0% |
| İY KG | Temel motor | 168 | 129 | 39 | 76.8% | 100.0% |
| İY KG | Nesine | 168 | 129 | 39 | 76.8% | 100.0% |
| İY KG | İlk Motor | 105 | 79 | 26 | 75.2% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 105 | 79 | 26 | 75.2% | 100.0% |
| İY/MS | Meta | 162 | 43 | 119 | 26.5% | 100.0% |
| İY/MS | Temel motor | 162 | 43 | 119 | 26.5% | 100.0% |
| İY/MS | Nesine | 162 | 43 | 119 | 26.5% | 100.0% |
| İY/MS | İlk Motor | 130 | 33 | 97 | 25.4% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 130 | 35 | 95 | 26.9% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
