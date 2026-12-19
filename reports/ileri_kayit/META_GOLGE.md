# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5384 tekil maç-pazar kaydı · 4376 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 64 | meta | 0.4930 | 0.3136 | 0.0969 | — |
| 1.5 | deneysel | Hayır | 64 | motor | 0.4923 | 0.3131 | 0.0834 | — |
| 1.5 | deneysel | Hayır | 64 | nesine | 0.4825 | 0.3070 | 0.1068 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 267 | meta | 0.7014 | 0.5070 | 0.0697 | — |
| 2.5 | deneysel | Hayır | 267 | motor | 0.7015 | 0.5071 | 0.0698 | — |
| 2.5 | deneysel | Hayır | 267 | nesine | 0.7220 | 0.5224 | 0.0978 | — |
| 2.5 & KG | deneysel | Hayır | 159 | meta | 1.2381 | 0.6694 | 0.0270 | — |
| 2.5 & KG | deneysel | Hayır | 159 | motor | 1.2388 | 0.6694 | 0.0300 | — |
| 2.5 & KG | deneysel | Hayır | 159 | nesine | 1.2620 | 0.6777 | 0.0778 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 219 | meta | 1.0738 | 0.6480 | 0.0516 | — |
| 2Y | deneysel | Hayır | 219 | motor | 1.0742 | 0.6482 | 0.0503 | — |
| 2Y | deneysel | Hayır | 219 | nesine | 1.0840 | 0.6513 | 0.0488 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 186 | meta | 0.5561 | 0.3697 | 0.0469 | — |
| 2Y KG | deneysel | Hayır | 186 | motor | 0.5562 | 0.3697 | 0.0474 | — |
| 2Y KG | deneysel | Hayır | 186 | nesine | 0.5569 | 0.3695 | 0.0525 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 151 | meta | 0.6869 | 0.4934 | 0.0817 | — |
| 3.5 | deneysel | Hayır | 151 | motor | 0.6867 | 0.4932 | 0.0811 | — |
| 3.5 | deneysel | Hayır | 151 | nesine | 0.7136 | 0.5147 | 0.1276 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 84 | meta | 0.6107 | 0.4191 | 0.0763 | — |
| 4.5 | yetersiz_ornek | Hayır | 84 | motor | 0.6107 | 0.4191 | 0.0763 | — |
| 4.5 | yetersiz_ornek | Hayır | 84 | nesine | 0.6647 | 0.4484 | 0.1614 | — |
| Dep 1.5 | deneysel | Hayır | 139 | meta | 0.6500 | 0.4589 | 0.0515 | — |
| Dep 1.5 | deneysel | Hayır | 139 | motor | 0.6500 | 0.4589 | 0.0601 | — |
| Dep 1.5 | deneysel | Hayır | 139 | nesine | 0.6566 | 0.4658 | 0.0936 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 156 | meta | 1.0781 | 0.6508 | 0.0065 | — |
| En Çok Gol Yarı | deneysel | Hayır | 156 | motor | 1.0782 | 0.6508 | 0.0063 | — |
| En Çok Gol Yarı | deneysel | Hayır | 156 | nesine | 1.0834 | 0.6533 | 0.0215 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 181 | meta | 0.6636 | 0.4714 | 0.0995 | — |
| Ev 1.5 | deneysel | Hayır | 181 | motor | 0.6636 | 0.4714 | 0.0994 | — |
| Ev 1.5 | deneysel | Hayır | 181 | nesine | 0.6659 | 0.4736 | 0.0445 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 160 | meta | 1.2421 | 0.6884 | 0.0514 | — |
| Gol Aralığı | deneysel | Hayır | 160 | motor | 1.2423 | 0.6885 | 0.0527 | — |
| Gol Aralığı | deneysel | Hayır | 160 | nesine | 1.2513 | 0.6931 | 0.0835 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 107 | meta | 0.8789 | 0.5102 | 0.0711 | — |
| Hnd(+1) | deneysel | Hayır | 107 | motor | 0.8791 | 0.5103 | 0.0719 | — |
| Hnd(+1) | deneysel | Hayır | 107 | nesine | 0.8975 | 0.5196 | 0.0981 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 139 | meta | 1.0300 | 0.6145 | 0.0589 | — |
| Hnd(-1) | deneysel | Hayır | 139 | motor | 1.0304 | 0.6146 | 0.0588 | — |
| Hnd(-1) | deneysel | Hayır | 139 | nesine | 1.0645 | 0.6305 | 0.0931 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 206 | meta | 0.6742 | 0.4813 | 0.0215 | — |
| KG | deneysel | Hayır | 206 | motor | 0.6742 | 0.4813 | 0.0242 | — |
| KG | deneysel | Hayır | 206 | nesine | 0.6817 | 0.4880 | 0.0420 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 224 | meta | 1.0234 | 0.6187 | 0.0597 | — |
| MS | deneysel | Hayır | 224 | motor | 1.0234 | 0.6187 | 0.0602 | — |
| MS | deneysel | Hayır | 224 | nesine | 1.0430 | 0.6308 | 0.1003 | — |
| MS | deneysel | Evet | 59 | meta | 0.9883 | 0.5899 | 0.0963 | — |
| MS | deneysel | Evet | 59 | motor | 0.9906 | 0.5922 | 0.1073 | — |
| MS | deneysel | Evet | 59 | nesine | 0.9907 | 0.5905 | 0.1074 | — |
| MS | deneysel | Evet | 59 | pro | 0.9926 | 0.5926 | 0.1201 | — |
| MS & 2.5 | deneysel | Hayır | 99 | meta | 1.6573 | 0.7817 | 0.0781 | — |
| MS & 2.5 | deneysel | Hayır | 99 | motor | 1.6575 | 0.7817 | 0.0786 | — |
| MS & 2.5 | deneysel | Hayır | 99 | nesine | 1.6652 | 0.7836 | 0.0425 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 159 | meta | 1.6306 | 0.7881 | 0.0256 | — |
| MS & KG | deneysel | Hayır | 159 | motor | 1.6302 | 0.7881 | 0.0263 | — |
| MS & KG | deneysel | Hayır | 159 | nesine | 1.6399 | 0.7922 | 0.0450 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 146 | meta | 1.0324 | 0.6267 | 0.0467 | — |
| İY | deneysel | Hayır | 146 | motor | 1.0322 | 0.6266 | 0.0468 | — |
| İY | deneysel | Hayır | 146 | nesine | 1.0311 | 0.6272 | 0.0387 | — |
| İY 1.5 | deneysel | Hayır | 190 | meta | 0.6803 | 0.4868 | 0.0632 | — |
| İY 1.5 | deneysel | Hayır | 190 | motor | 0.6802 | 0.4867 | 0.0673 | — |
| İY 1.5 | deneysel | Hayır | 190 | nesine | 0.6965 | 0.4997 | 0.0668 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 71 | meta | 0.5884 | 0.3977 | 0.0482 | — |
| İY KG | deneysel | Hayır | 71 | motor | 0.5882 | 0.3975 | 0.0469 | — |
| İY KG | deneysel | Hayır | 71 | nesine | 0.6614 | 0.4349 | 0.1564 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 146 | meta | 2.0261 | 0.8458 | 0.0651 | — |
| İY/MS | deneysel | Hayır | 146 | motor | 2.0265 | 0.8458 | 0.0645 | — |
| İY/MS | deneysel | Hayır | 146 | nesine | 2.0504 | 0.8522 | 0.0772 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 77 | 0.6153 | 0.5801 | 0.4149 | 0.3912 |
| 2.5 | 145 | 0.7420 | 0.6846 | 0.5390 | 0.4905 |
| 2.5 & KG | 143 | 1.2570 | 1.1854 | 0.6789 | 0.6446 |
| 2Y | 146 | 1.0773 | 1.0674 | 0.6563 | 0.6488 |
| 2Y KG | 130 | 0.5828 | 0.5714 | 0.3924 | 0.3836 |
| 3.5 | 137 | 0.7079 | 0.6693 | 0.5050 | 0.4769 |
| 4.5 | 50 | 0.7127 | 0.6656 | 0.4922 | 0.4675 |
| KG | 146 | 0.6844 | 0.6616 | 0.4904 | 0.4691 |
| MS | 142 | 1.0222 | 1.0064 | 0.6141 | 0.6068 |
| MS & 2.5 | 131 | 1.6756 | 1.6261 | 0.7972 | 0.7771 |
| İY | 116 | 1.0326 | 1.0363 | 0.6266 | 0.6277 |
| İY 1.5 | 137 | 0.6893 | 0.6714 | 0.4928 | 0.4789 |
| İY KG | 92 | 0.5653 | 0.5592 | 0.3761 | 0.3711 |
| İY/MS | 116 | 2.0151 | 2.0044 | 0.8424 | 0.8384 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 77/122 | 55/77 | 56/77 | 56/77 | 0.6153 / 0.5801 / 0.6212 | 0.4149 / 0.3912 / 0.4144 |
| 2.5 | 145/267 | 76/145 | 88/145 | 88/145 | 0.7420 / 0.6846 / 0.6950 | 0.5390 / 0.4905 / 0.4979 |
| 2.5 & KG | 143/226 | 63/143 | 70/143 | 69/143 | 1.2570 / 1.1854 / 1.1932 | 0.6789 / 0.6446 / 0.6453 |
| 2Y | 146/290 | 64/146 | 62/146 | 63/146 | 1.0773 / 1.0674 / 1.0705 | 0.6563 / 0.6488 / 0.6506 |
| 2Y KG | 130/240 | 96/130 | 96/130 | 96/130 | 0.5828 / 0.5714 / 0.5765 | 0.3924 / 0.3836 / 0.3861 |
| 3.5 | 137/223 | 80/137 | 82/137 | 82/137 | 0.7079 / 0.6693 / 0.6852 | 0.5050 / 0.4769 / 0.4902 |
| 4.5 | 50/84 | 33/50 | 33/50 | 33/50 | 0.7127 / 0.6656 / 0.7641 | 0.4922 / 0.4675 / 0.5200 |
| Dep 1.5 | 0/201 | — | — | — | — | — |
| En Çok Gol Yarı | 0/222 | — | — | — | — | — |
| Ev 1.5 | 0/235 | — | — | — | — | — |
| Gol Aralığı | 0/228 | — | — | — | — | — |
| Hnd(+1) | 0/160 | — | — | — | — | — |
| Hnd(-1) | 0/212 | — | — | — | — | — |
| KG | 146/282 | 84/146 | 89/146 | 88/146 | 0.6844 / 0.6616 / 0.6600 | 0.4904 / 0.4691 / 0.4678 |
| MS | 142/283 | 76/142 | 71/142 | 71/142 | 1.0222 / 1.0064 / 1.0104 | 0.6141 / 0.6068 / 0.6102 |
| MS & 2.5 | 131/185 | 41/131 | 43/131 | 44/131 | 1.6756 / 1.6261 / 1.6298 | 0.7972 / 0.7771 / 0.7800 |
| MS & KG | 0/226 | — | — | — | — | — |
| İY | 116/146 | 54/116 | 53/116 | 53/116 | 1.0326 / 1.0363 / 1.0347 | 0.6266 / 0.6277 / 0.6273 |
| İY 1.5 | 137/245 | 77/137 | 80/137 | 81/137 | 0.6893 / 0.6714 / 0.6821 | 0.4928 / 0.4789 / 0.4883 |
| İY KG | 92/153 | 70/92 | 70/92 | 70/92 | 0.5653 / 0.5592 / 0.6155 | 0.3761 / 0.3711 / 0.3975 |
| İY/MS | 116/146 | 32/116 | 33/116 | 33/116 | 2.0151 / 2.0044 / 2.0273 | 0.8424 / 0.8384 / 0.8426 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 77 | 55/77 | 56/77 | 56/77 |
| 2.5 | 145 | 76/145 | 88/145 | 88/145 |
| 2.5 & KG | 143 | 63/143 | 70/143 | 69/143 |
| 2Y | 146 | 64/146 | 62/146 | 63/146 |
| 2Y KG | 130 | 96/130 | 96/130 | 96/130 |
| 3.5 | 137 | 80/137 | 82/137 | 82/137 |
| 4.5 | 50 | 33/50 | 33/50 | 33/50 |
| KG | 146 | 84/146 | 89/146 | 88/146 |
| MS | 142 | 76/142 | 71/142 | 71/142 |
| MS & 2.5 | 131 | 41/131 | 43/131 | 44/131 |
| İY | 116 | 54/116 | 53/116 | 53/116 |
| İY 1.5 | 137 | 77/137 | 80/137 | 81/137 |
| İY KG | 92 | 70/92 | 70/92 | 70/92 |
| İY/MS | 116 | 32/116 | 33/116 | 33/116 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 58 | 82.8% | 0.0813 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 3 | 0.0% | 0.5963 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 42 | 59.5% | 0.1150 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 15 | 60.0% | 0.0409 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 134 | 52.2% | 0.0670 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 76 | 60.5% | 0.0804 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 19 | 47.4% | 0.1012 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 74 | 50.0% | 0.0153 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 65 | 35.4% | 0.0597 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 8 | 50.0% | 0.3038 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 16 | 68.8% | 0.1848 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 48 | 52.1% | 0.0169 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 99 | 36.4% | 0.0533 |
| 2Y | deneysel | Hayır | 2.2–3 | 44 | 31.8% | 0.0488 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 162 | 77.8% | 0.0571 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 14 | 57.1% | 0.0819 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 10 | 60.0% | 0.0628 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 64 | 62.5% | 0.1033 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 24 | 66.7% | 0.0032 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 45 | 46.7% | 0.1394 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.0259 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 70 | 70.0% | 0.0637 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 49 | 75.5% | 0.0486 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 20 | 60.0% | 0.0498 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 48 | 47.9% | 0.1085 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 22 | 68.2% | 0.1640 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 49 | 51.0% | 0.0486 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 107 | 42.1% | 0.0317 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 39 | 71.8% | 0.0386 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 20 | 50.0% | 0.1501 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 73 | 64.4% | 0.1871 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 49 | 55.1% | 0.0242 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 92 | 40.2% | 0.0666 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 64 | 40.6% | 0.0350 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.1088 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 46 | 71.7% | 0.0958 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 14 | 64.3% | 0.0973 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 23 | 60.9% | 0.0730 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1256 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 7 | 42.9% | 0.3313 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 23 | 56.5% | 0.1890 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 14 | 78.6% | 0.1526 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 38 | 50.0% | 0.0694 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 45 | 42.2% | 0.0893 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 19 | 52.6% | 0.1221 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 14 | 57.1% | 0.1902 |
| KG | deneysel | Hayır | 1.25–1.3 | 18 | 66.7% | 0.0340 |
| KG | deneysel | Hayır | 1.3–1.5 | 107 | 57.9% | 0.0309 |
| KG | deneysel | Hayır | 1.5–1.8 | 67 | 61.2% | 0.0842 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 29 | 69.0% | 0.0363 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 46 | 52.2% | 0.0651 |
| MS | deneysel | Hayır | 1.5–1.8 | 63 | 47.6% | 0.0819 |
| MS | deneysel | Hayır | 1.8–2.2 | 68 | 33.8% | 0.0800 |
| MS | deneysel | Hayır | 2.2–3 | 9 | 22.2% | 0.1405 |
| MS | deneysel | Evet | 1–1.25 | 7 | 71.4% | 0.2456 |
| MS | deneysel | Evet | 1.25–1.3 | 2 | 100.0% | 0.3474 |
| MS | deneysel | Evet | 1.3–1.5 | 4 | 50.0% | 0.2351 |
| MS | deneysel | Evet | 1.5–1.8 | 18 | 55.6% | 0.0879 |
| MS | deneysel | Evet | 1.8–2.2 | 23 | 56.5% | 0.1515 |
| MS | deneysel | Evet | 2.2–3 | 5 | 20.0% | 0.1732 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 8 | 37.5% | 0.1026 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 18 | 44.4% | 0.0335 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 44 | 36.4% | 0.1437 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 26 | 23.1% | 0.0107 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5533 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0203 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 13 | 30.8% | 0.1621 |
| MS & KG | deneysel | Hayır | 2.2–3 | 67 | 25.4% | 0.0538 |
| MS & KG | deneysel | Hayır | 3–5 | 72 | 26.4% | 0.0322 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 29 | 51.7% | 0.1273 |
| İY | deneysel | Hayır | 1.8–2.2 | 103 | 38.8% | 0.0259 |
| İY | deneysel | Hayır | 2.2–3 | 9 | 44.4% | 0.0701 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 41 | 58.5% | 0.1043 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 24 | 54.2% | 0.1151 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 100 | 61.0% | 0.0208 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 25 | 64.0% | 0.1158 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 71 | 73.2% | 0.0482 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 15 | 40.0% | 0.2600 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 25 | 28.0% | 0.1052 |
| İY/MS | deneysel | Hayır | 2.2–3 | 63 | 27.0% | 0.0540 |
| İY/MS | deneysel | Hayır | 3–5 | 40 | 22.5% | 0.0466 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 122 | 90 | 32 | 73.8% | 100.0% |
| 1.5 | Temel motor | 122 | 90 | 32 | 73.8% | 100.0% |
| 1.5 | Nesine | 122 | 90 | 32 | 73.8% | 100.0% |
| 1.5 | İlk Motor | 77 | 55 | 22 | 71.4% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 77 | 56 | 21 | 72.7% | 100.0% |
| 2.5 | Meta | 267 | 150 | 117 | 56.2% | 100.0% |
| 2.5 | Temel motor | 267 | 150 | 117 | 56.2% | 100.0% |
| 2.5 | Nesine | 267 | 149 | 118 | 55.8% | 100.0% |
| 2.5 | İlk Motor | 145 | 76 | 69 | 52.4% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 145 | 88 | 57 | 60.7% | 100.0% |
| 2.5 & KG | Meta | 226 | 95 | 131 | 42.0% | 100.0% |
| 2.5 & KG | Temel motor | 226 | 95 | 131 | 42.0% | 100.0% |
| 2.5 & KG | Nesine | 226 | 94 | 132 | 41.6% | 100.0% |
| 2.5 & KG | İlk Motor | 143 | 63 | 80 | 44.1% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 143 | 70 | 73 | 49.0% | 100.0% |
| 2Y | Meta | 290 | 124 | 166 | 42.8% | 100.0% |
| 2Y | Temel motor | 290 | 124 | 166 | 42.8% | 100.0% |
| 2Y | Nesine | 290 | 127 | 163 | 43.8% | 100.0% |
| 2Y | İlk Motor | 146 | 64 | 82 | 43.8% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 146 | 62 | 84 | 42.5% | 100.0% |
| 2Y KG | Meta | 240 | 182 | 58 | 75.8% | 100.0% |
| 2Y KG | Temel motor | 240 | 182 | 58 | 75.8% | 100.0% |
| 2Y KG | Nesine | 240 | 182 | 58 | 75.8% | 100.0% |
| 2Y KG | İlk Motor | 130 | 96 | 34 | 73.8% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 130 | 96 | 34 | 73.8% | 100.0% |
| 3.5 | Meta | 223 | 141 | 82 | 63.2% | 100.0% |
| 3.5 | Temel motor | 223 | 141 | 82 | 63.2% | 100.0% |
| 3.5 | Nesine | 223 | 141 | 82 | 63.2% | 100.0% |
| 3.5 | İlk Motor | 137 | 80 | 57 | 58.4% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 137 | 82 | 55 | 59.9% | 100.0% |
| 4.5 | Meta | 84 | 59 | 25 | 70.2% | 100.0% |
| 4.5 | Temel motor | 84 | 59 | 25 | 70.2% | 100.0% |
| 4.5 | Nesine | 84 | 59 | 25 | 70.2% | 100.0% |
| 4.5 | İlk Motor | 50 | 33 | 17 | 66.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 50 | 33 | 17 | 66.0% | 100.0% |
| Dep 1.5 | Meta | 201 | 126 | 75 | 62.7% | 100.0% |
| Dep 1.5 | Temel motor | 201 | 126 | 75 | 62.7% | 100.0% |
| Dep 1.5 | Nesine | 201 | 121 | 80 | 60.2% | 100.0% |
| En Çok Gol Yarı | Meta | 222 | 99 | 123 | 44.6% | 100.0% |
| En Çok Gol Yarı | Temel motor | 222 | 99 | 123 | 44.6% | 100.0% |
| En Çok Gol Yarı | Nesine | 222 | 99 | 123 | 44.6% | 100.0% |
| Ev 1.5 | Meta | 235 | 150 | 85 | 63.8% | 100.0% |
| Ev 1.5 | Temel motor | 235 | 150 | 85 | 63.8% | 100.0% |
| Ev 1.5 | Nesine | 235 | 149 | 86 | 63.4% | 100.0% |
| Gol Aralığı | Meta | 228 | 93 | 135 | 40.8% | 100.0% |
| Gol Aralığı | Temel motor | 228 | 93 | 135 | 40.8% | 100.0% |
| Gol Aralığı | Nesine | 228 | 93 | 135 | 40.8% | 100.0% |
| Hnd(+1) | Meta | 160 | 102 | 58 | 63.7% | 100.0% |
| Hnd(+1) | Temel motor | 160 | 102 | 58 | 63.7% | 100.0% |
| Hnd(+1) | Nesine | 160 | 103 | 57 | 64.4% | 100.0% |
| Hnd(-1) | Meta | 212 | 113 | 99 | 53.3% | 100.0% |
| Hnd(-1) | Temel motor | 212 | 113 | 99 | 53.3% | 100.0% |
| Hnd(-1) | Nesine | 212 | 115 | 97 | 54.2% | 100.0% |
| KG | Meta | 282 | 169 | 113 | 59.9% | 100.0% |
| KG | Temel motor | 282 | 169 | 113 | 59.9% | 100.0% |
| KG | Nesine | 282 | 162 | 120 | 57.4% | 100.0% |
| KG | İlk Motor | 146 | 84 | 62 | 57.5% | 100.0% |
| KG | Temel motor (aynı maçlar) | 146 | 89 | 57 | 61.0% | 100.0% |
| MS | Meta | 283 | 137 | 146 | 48.4% | 100.0% |
| MS | Temel motor | 283 | 138 | 145 | 48.8% | 100.0% |
| MS | Nesine | 283 | 138 | 145 | 48.8% | 100.0% |
| MS | İlk Motor | 142 | 76 | 66 | 53.5% | 100.0% |
| MS | Temel motor (aynı maçlar) | 142 | 71 | 71 | 50.0% | 100.0% |
| MS | Pro | 59 | 34 | 25 | 57.6% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 59 | 34 | 25 | 57.6% | 100.0% |
| MS & 2.5 | Meta | 185 | 60 | 125 | 32.4% | 100.0% |
| MS & 2.5 | Temel motor | 185 | 60 | 125 | 32.4% | 100.0% |
| MS & 2.5 | Nesine | 185 | 61 | 124 | 33.0% | 100.0% |
| MS & 2.5 | İlk Motor | 131 | 41 | 90 | 31.3% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 131 | 43 | 88 | 32.8% | 100.0% |
| MS & KG | Meta | 226 | 65 | 161 | 28.8% | 100.0% |
| MS & KG | Temel motor | 226 | 65 | 161 | 28.8% | 100.0% |
| MS & KG | Nesine | 226 | 59 | 167 | 26.1% | 100.0% |
| İY | Meta | 146 | 63 | 83 | 43.2% | 100.0% |
| İY | Temel motor | 146 | 63 | 83 | 43.2% | 100.0% |
| İY | Nesine | 146 | 64 | 82 | 43.8% | 100.0% |
| İY | İlk Motor | 116 | 54 | 62 | 46.6% | 100.0% |
| İY | Temel motor (aynı maçlar) | 116 | 53 | 63 | 45.7% | 100.0% |
| İY 1.5 | Meta | 245 | 151 | 94 | 61.6% | 100.0% |
| İY 1.5 | Temel motor | 245 | 151 | 94 | 61.6% | 100.0% |
| İY 1.5 | Nesine | 245 | 152 | 93 | 62.0% | 100.0% |
| İY 1.5 | İlk Motor | 137 | 77 | 60 | 56.2% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 137 | 80 | 57 | 58.4% | 100.0% |
| İY KG | Meta | 153 | 119 | 34 | 77.8% | 100.0% |
| İY KG | Temel motor | 153 | 119 | 34 | 77.8% | 100.0% |
| İY KG | Nesine | 153 | 119 | 34 | 77.8% | 100.0% |
| İY KG | İlk Motor | 92 | 70 | 22 | 76.1% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 92 | 70 | 22 | 76.1% | 100.0% |
| İY/MS | Meta | 146 | 40 | 106 | 27.4% | 100.0% |
| İY/MS | Temel motor | 146 | 40 | 106 | 27.4% | 100.0% |
| İY/MS | Nesine | 146 | 40 | 106 | 27.4% | 100.0% |
| İY/MS | İlk Motor | 116 | 32 | 84 | 27.6% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 116 | 33 | 83 | 28.4% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
