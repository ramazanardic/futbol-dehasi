# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 6998 tekil maç-pazar kaydı · 4647 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 73 | meta | 0.4749 | 0.2979 | 0.1020 | — |
| 1.5 | deneysel | Hayır | 73 | motor | 0.4741 | 0.2973 | 0.1071 | — |
| 1.5 | deneysel | Hayır | 73 | nesine | 0.4537 | 0.2857 | 0.1101 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 282 | meta | 0.7030 | 0.5085 | 0.0784 | — |
| 2.5 | deneysel | Hayır | 282 | motor | 0.7031 | 0.5086 | 0.0785 | — |
| 2.5 | deneysel | Hayır | 282 | nesine | 0.7241 | 0.5242 | 0.0967 | — |
| 2.5 & KG | deneysel | Hayır | 172 | meta | 1.2470 | 0.6751 | 0.0330 | — |
| 2.5 & KG | deneysel | Hayır | 172 | motor | 1.2479 | 0.6753 | 0.0345 | — |
| 2.5 & KG | deneysel | Hayır | 172 | nesine | 1.2728 | 0.6849 | 0.0771 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 238 | meta | 1.0716 | 0.6466 | 0.0541 | — |
| 2Y | deneysel | Hayır | 238 | motor | 1.0719 | 0.6468 | 0.0542 | — |
| 2Y | deneysel | Hayır | 238 | nesine | 1.0807 | 0.6494 | 0.0528 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 198 | meta | 0.5645 | 0.3776 | 0.0438 | — |
| 2Y KG | deneysel | Hayır | 198 | motor | 0.5646 | 0.3776 | 0.0442 | — |
| 2Y KG | deneysel | Hayır | 198 | nesine | 0.5670 | 0.3788 | 0.0564 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 163 | meta | 0.6933 | 0.4992 | 0.0808 | — |
| 3.5 | deneysel | Hayır | 163 | motor | 0.6930 | 0.4989 | 0.0802 | — |
| 3.5 | deneysel | Hayır | 163 | nesine | 0.7244 | 0.5229 | 0.1325 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 1 | meta | 0.3667 | 0.1884 | 0.3070 | — |
| 4.5 | deneysel | Hayır | 1 | motor | 0.3643 | 0.1865 | 0.3053 | — |
| 4.5 | deneysel | Hayır | 1 | nesine | 0.2954 | 0.1308 | 0.2558 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 151 | meta | 0.6588 | 0.4674 | 0.0372 | — |
| Dep 1.5 | deneysel | Hayır | 151 | motor | 0.6588 | 0.4674 | 0.0451 | — |
| Dep 1.5 | deneysel | Hayır | 151 | nesine | 0.6670 | 0.4755 | 0.1052 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 169 | meta | 1.0736 | 0.6479 | 0.0083 | — |
| En Çok Gol Yarı | deneysel | Hayır | 169 | motor | 1.0737 | 0.6479 | 0.0084 | — |
| En Çok Gol Yarı | deneysel | Hayır | 169 | nesine | 1.0771 | 0.6494 | 0.0146 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 195 | meta | 0.6669 | 0.4745 | 0.0855 | — |
| Ev 1.5 | deneysel | Hayır | 195 | motor | 0.6668 | 0.4745 | 0.0854 | — |
| Ev 1.5 | deneysel | Hayır | 195 | nesine | 0.6699 | 0.4773 | 0.0424 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 173 | meta | 1.2490 | 0.6910 | 0.0579 | — |
| Gol Aralığı | deneysel | Hayır | 173 | motor | 1.2493 | 0.6911 | 0.0590 | — |
| Gol Aralığı | deneysel | Hayır | 173 | nesine | 1.2592 | 0.6959 | 0.0910 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 118 | meta | 0.9088 | 0.5292 | 0.0684 | — |
| Hnd(+1) | deneysel | Hayır | 118 | motor | 0.9091 | 0.5293 | 0.0692 | — |
| Hnd(+1) | deneysel | Hayır | 118 | nesine | 0.9413 | 0.5431 | 0.0956 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 153 | meta | 1.0008 | 0.5938 | 0.0581 | — |
| Hnd(-1) | deneysel | Hayır | 153 | motor | 1.0011 | 0.5939 | 0.0581 | — |
| Hnd(-1) | deneysel | Hayır | 153 | nesine | 1.0270 | 0.6048 | 0.0707 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 221 | meta | 0.6736 | 0.4807 | 0.0279 | — |
| KG | deneysel | Hayır | 221 | motor | 0.6736 | 0.4807 | 0.0307 | — |
| KG | deneysel | Hayır | 221 | nesine | 0.6803 | 0.4867 | 0.0373 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 237 | meta | 1.0123 | 0.6102 | 0.0478 | — |
| MS | deneysel | Hayır | 237 | motor | 1.0122 | 0.6102 | 0.0484 | — |
| MS | deneysel | Hayır | 237 | nesine | 1.0282 | 0.6199 | 0.0885 | — |
| MS | deneysel | Evet | 65 | meta | 1.0209 | 0.6126 | 0.0481 | — |
| MS | deneysel | Evet | 65 | motor | 1.0216 | 0.6135 | 0.1107 | — |
| MS | deneysel | Evet | 65 | nesine | 1.0254 | 0.6147 | 0.1055 | — |
| MS | deneysel | Evet | 65 | pro | 1.0299 | 0.6197 | 0.0716 | — |
| MS & 2.5 | deneysel | Hayır | 112 | meta | 1.6779 | 0.7901 | 0.0585 | — |
| MS & 2.5 | deneysel | Hayır | 112 | motor | 1.6782 | 0.7902 | 0.0590 | — |
| MS & 2.5 | deneysel | Hayır | 112 | nesine | 1.6867 | 0.7927 | 0.0333 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 172 | meta | 1.6458 | 0.7917 | 0.0393 | — |
| MS & KG | deneysel | Hayır | 172 | motor | 1.6456 | 0.7917 | 0.0400 | — |
| MS & KG | deneysel | Hayır | 172 | nesine | 1.6555 | 0.7955 | 0.0516 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 159 | meta | 1.0329 | 0.6268 | 0.0460 | — |
| İY | deneysel | Hayır | 159 | motor | 1.0328 | 0.6267 | 0.0436 | — |
| İY | deneysel | Hayır | 159 | nesine | 1.0303 | 0.6263 | 0.0353 | — |
| İY 1.5 | deneysel | Hayır | 203 | meta | 0.6901 | 0.4964 | 0.0881 | — |
| İY 1.5 | deneysel | Hayır | 203 | motor | 0.6900 | 0.4963 | 0.0919 | — |
| İY 1.5 | deneysel | Hayır | 203 | nesine | 0.7086 | 0.5115 | 0.0895 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 82 | meta | 0.6078 | 0.4144 | 0.0660 | — |
| İY KG | deneysel | Hayır | 82 | motor | 0.6076 | 0.4142 | 0.0647 | — |
| İY KG | deneysel | Hayır | 82 | nesine | 0.6935 | 0.4576 | 0.1708 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 159 | meta | 2.0174 | 0.8464 | 0.0705 | — |
| İY/MS | deneysel | Hayır | 159 | motor | 2.0176 | 0.8463 | 0.0699 | — |
| İY/MS | deneysel | Hayır | 159 | nesine | 2.0378 | 0.8526 | 0.0834 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 84 | 0.5857 | 0.5529 | 0.3897 | 0.3672 |
| 2.5 | 157 | 0.7424 | 0.6903 | 0.5395 | 0.4959 |
| 2.5 & KG | 154 | 1.2718 | 1.2043 | 0.6877 | 0.6554 |
| 2Y | 160 | 1.0809 | 1.0688 | 0.6591 | 0.6497 |
| 2Y KG | 141 | 0.5881 | 0.5768 | 0.3978 | 0.3888 |
| 3.5 | 148 | 0.7073 | 0.6724 | 0.5055 | 0.4799 |
| 4.5 | 54 | 0.7138 | 0.6649 | 0.4924 | 0.4656 |
| KG | 158 | 0.6859 | 0.6630 | 0.4918 | 0.4705 |
| MS | 156 | 1.0425 | 1.0185 | 0.6279 | 0.6144 |
| MS & 2.5 | 142 | 1.7038 | 1.6522 | 0.8081 | 0.7867 |
| İY | 127 | 1.0437 | 1.0395 | 0.6336 | 0.6292 |
| İY 1.5 | 148 | 0.7032 | 0.6858 | 0.5061 | 0.4928 |
| İY KG | 102 | 0.5726 | 0.5678 | 0.3827 | 0.3785 |
| İY/MS | 127 | 2.0269 | 2.0064 | 0.8516 | 0.8426 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 84/131 | 62/84 | 63/84 | 63/84 | 0.5857 / 0.5529 / 0.5801 | 0.3897 / 0.3672 / 0.3825 |
| 2.5 | 157/282 | 84/157 | 95/157 | 95/157 | 0.7424 / 0.6903 / 0.7035 | 0.5395 / 0.4959 / 0.5053 |
| 2.5 & KG | 154/239 | 67/154 | 74/154 | 73/154 | 1.2718 / 1.2043 / 1.2162 | 0.6877 / 0.6554 / 0.6585 |
| 2Y | 160/309 | 69/160 | 66/160 | 66/160 | 1.0809 / 1.0688 / 1.0715 | 0.6591 / 0.6497 / 0.6512 |
| 2Y KG | 141/252 | 103/141 | 103/141 | 103/141 | 0.5881 / 0.5768 / 0.5821 | 0.3978 / 0.3888 / 0.3916 |
| 3.5 | 148/235 | 86/148 | 89/148 | 88/148 | 0.7073 / 0.6724 / 0.6889 | 0.5055 / 0.4799 / 0.4937 |
| 4.5 | 54/88 | 36/54 | 36/54 | 36/54 | 0.7138 / 0.6649 / 0.7656 | 0.4924 / 0.4656 / 0.5171 |
| Dep 1.5 | 0/213 | — | — | — | — | — |
| En Çok Gol Yarı | 0/235 | — | — | — | — | — |
| Ev 1.5 | 0/249 | — | — | — | — | — |
| Gol Aralığı | 0/241 | — | — | — | — | — |
| Hnd(+1) | 0/171 | — | — | — | — | — |
| Hnd(-1) | 0/226 | — | — | — | — | — |
| KG | 158/297 | 91/158 | 97/158 | 96/158 | 0.6859 / 0.6630 / 0.6620 | 0.4918 / 0.4705 / 0.4697 |
| MS | 156/302 | 81/156 | 75/156 | 75/156 | 1.0425 / 1.0185 / 1.0225 | 0.6279 / 0.6144 / 0.6178 |
| MS & 2.5 | 142/198 | 43/142 | 43/142 | 44/142 | 1.7038 / 1.6522 / 1.6575 | 0.8081 / 0.7867 / 0.7903 |
| MS & KG | 0/239 | — | — | — | — | — |
| İY | 127/159 | 58/127 | 59/127 | 60/127 | 1.0437 / 1.0395 / 1.0367 | 0.6336 / 0.6292 / 0.6277 |
| İY 1.5 | 148/258 | 80/148 | 84/148 | 85/148 | 0.7032 / 0.6858 / 0.7009 | 0.5061 / 0.4928 / 0.5060 |
| İY KG | 102/164 | 77/102 | 77/102 | 77/102 | 0.5726 / 0.5678 / 0.6290 | 0.3827 / 0.3785 / 0.4076 |
| İY/MS | 127/159 | 32/127 | 34/127 | 34/127 | 2.0269 / 2.0064 / 2.0256 | 0.8516 / 0.8426 / 0.8470 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 84 | 62/84 | 63/84 | 63/84 |
| 2.5 | 157 | 84/157 | 95/157 | 95/157 |
| 2.5 & KG | 154 | 67/154 | 74/154 | 73/154 |
| 2Y | 160 | 69/160 | 66/160 | 66/160 |
| 2Y KG | 141 | 103/141 | 103/141 | 103/141 |
| 3.5 | 148 | 86/148 | 89/148 | 88/148 |
| 4.5 | 54 | 36/54 | 36/54 | 36/54 |
| KG | 158 | 91/158 | 97/158 | 96/158 |
| MS | 156 | 81/156 | 75/156 | 75/156 |
| MS & 2.5 | 142 | 43/142 | 43/142 | 44/142 |
| İY | 127 | 58/127 | 59/127 | 60/127 |
| İY 1.5 | 148 | 80/148 | 84/148 | 85/148 |
| İY KG | 102 | 77/102 | 77/102 | 77/102 |
| İY/MS | 127 | 32/127 | 34/127 | 34/127 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 66 | 84.8% | 0.0971 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6034 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 44 | 56.8% | 0.1417 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 16 | 62.5% | 0.0161 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 143 | 52.4% | 0.0641 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 79 | 62.0% | 0.0947 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 22 | 45.5% | 0.1191 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 81 | 48.1% | 0.0157 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 68 | 36.8% | 0.0469 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 8 | 50.0% | 0.3038 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 16 | 68.8% | 0.1848 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 52 | 53.8% | 0.0341 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 106 | 36.8% | 0.0501 |
| 2Y | deneysel | Hayır | 2.2–3 | 52 | 30.8% | 0.0598 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 170 | 77.1% | 0.0504 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 17 | 58.8% | 0.0666 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 11 | 54.5% | 0.1115 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 68 | 60.3% | 0.1256 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 26 | 69.2% | 0.0294 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 49 | 46.9% | 0.1394 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 20 | 60.0% | 0.0719 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3070 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 51 | 74.5% | 0.0379 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 22 | 59.1% | 0.0579 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 53 | 47.2% | 0.1136 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 25 | 64.0% | 0.1221 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 52 | 51.9% | 0.0574 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 117 | 42.7% | 0.0239 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 40 | 70.0% | 0.0208 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 20 | 50.0% | 0.1501 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 81 | 65.4% | 0.1762 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 54 | 50.0% | 0.0267 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 98 | 39.8% | 0.0708 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 71 | 40.8% | 0.0495 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.1088 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 51 | 66.7% | 0.0855 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 16 | 68.8% | 0.1286 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 26 | 61.5% | 0.0751 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.0929 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 7 | 42.9% | 0.3313 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 26 | 61.5% | 0.1821 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 15 | 80.0% | 0.1669 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 42 | 54.8% | 0.0222 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 49 | 42.9% | 0.0990 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 21 | 52.4% | 0.1199 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 17 | 58.8% | 0.1900 |
| KG | deneysel | Hayır | 1.25–1.3 | 18 | 66.7% | 0.0340 |
| KG | deneysel | Hayır | 1.3–1.5 | 117 | 58.1% | 0.0259 |
| KG | deneysel | Hayır | 1.5–1.8 | 69 | 62.3% | 0.0954 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 31 | 71.0% | 0.0264 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 49 | 53.1% | 0.0561 |
| MS | deneysel | Hayır | 1.5–1.8 | 67 | 50.7% | 0.0497 |
| MS | deneysel | Hayır | 1.8–2.2 | 72 | 33.3% | 0.0851 |
| MS | deneysel | Hayır | 2.2–3 | 9 | 22.2% | 0.1405 |
| MS | deneysel | Evet | 1–1.25 | 7 | 71.4% | 0.2456 |
| MS | deneysel | Evet | 1.25–1.3 | 2 | 100.0% | 0.3474 |
| MS | deneysel | Evet | 1.3–1.5 | 4 | 50.0% | 0.2351 |
| MS | deneysel | Evet | 1.5–1.8 | 20 | 50.0% | 0.0770 |
| MS | deneysel | Evet | 1.8–2.2 | 26 | 50.0% | 0.0826 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 9 | 33.3% | 0.1420 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 18 | 44.4% | 0.0335 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 53 | 34.0% | 0.1023 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 29 | 20.7% | 0.0351 |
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
| MS & KG | deneysel | Hayır | 2.2–3 | 71 | 23.9% | 0.0683 |
| MS & KG | deneysel | Hayır | 3–5 | 80 | 25.0% | 0.0181 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 31 | 51.6% | 0.1167 |
| İY | deneysel | Hayır | 1.8–2.2 | 113 | 40.7% | 0.0207 |
| İY | deneysel | Hayır | 2.2–3 | 10 | 40.0% | 0.0273 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 43 | 58.1% | 0.1103 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 25 | 52.0% | 0.1365 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 108 | 58.3% | 0.0543 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 27 | 66.7% | 0.1431 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 82 | 72.0% | 0.0660 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 15 | 40.0% | 0.2600 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 27 | 25.9% | 0.1253 |
| İY/MS | deneysel | Hayır | 2.2–3 | 68 | 27.9% | 0.0475 |
| İY/MS | deneysel | Hayır | 3–5 | 46 | 19.6% | 0.0717 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 131 | 98 | 33 | 74.8% | 100.0% |
| 1.5 | Temel motor | 131 | 98 | 33 | 74.8% | 100.0% |
| 1.5 | Nesine | 131 | 98 | 33 | 74.8% | 100.0% |
| 1.5 | İlk Motor | 84 | 62 | 22 | 73.8% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 84 | 63 | 21 | 75.0% | 100.0% |
| 2.5 | Meta | 282 | 159 | 123 | 56.4% | 100.0% |
| 2.5 | Temel motor | 282 | 159 | 123 | 56.4% | 100.0% |
| 2.5 | Nesine | 282 | 158 | 124 | 56.0% | 100.0% |
| 2.5 | İlk Motor | 157 | 84 | 73 | 53.5% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 157 | 95 | 62 | 60.5% | 100.0% |
| 2.5 & KG | Meta | 239 | 100 | 139 | 41.8% | 100.0% |
| 2.5 & KG | Temel motor | 239 | 100 | 139 | 41.8% | 100.0% |
| 2.5 & KG | Nesine | 239 | 99 | 140 | 41.4% | 100.0% |
| 2.5 & KG | İlk Motor | 154 | 67 | 87 | 43.5% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 154 | 74 | 80 | 48.1% | 100.0% |
| 2Y | Meta | 309 | 132 | 177 | 42.7% | 100.0% |
| 2Y | Temel motor | 309 | 132 | 177 | 42.7% | 100.0% |
| 2Y | Nesine | 309 | 134 | 175 | 43.4% | 100.0% |
| 2Y | İlk Motor | 160 | 69 | 91 | 43.1% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 160 | 66 | 94 | 41.2% | 100.0% |
| 2Y KG | Meta | 252 | 189 | 63 | 75.0% | 100.0% |
| 2Y KG | Temel motor | 252 | 189 | 63 | 75.0% | 100.0% |
| 2Y KG | Nesine | 252 | 189 | 63 | 75.0% | 100.0% |
| 2Y KG | İlk Motor | 141 | 103 | 38 | 73.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 141 | 103 | 38 | 73.0% | 100.0% |
| 3.5 | Meta | 235 | 148 | 87 | 63.0% | 100.0% |
| 3.5 | Temel motor | 235 | 148 | 87 | 63.0% | 100.0% |
| 3.5 | Nesine | 235 | 147 | 88 | 62.6% | 100.0% |
| 3.5 | İlk Motor | 148 | 86 | 62 | 58.1% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 148 | 89 | 59 | 60.1% | 100.0% |
| 4.5 | Meta | 88 | 62 | 26 | 70.5% | 100.0% |
| 4.5 | Temel motor | 88 | 62 | 26 | 70.5% | 100.0% |
| 4.5 | Nesine | 88 | 62 | 26 | 70.5% | 100.0% |
| 4.5 | İlk Motor | 54 | 36 | 18 | 66.7% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 54 | 36 | 18 | 66.7% | 100.0% |
| Dep 1.5 | Meta | 213 | 131 | 82 | 61.5% | 100.0% |
| Dep 1.5 | Temel motor | 213 | 131 | 82 | 61.5% | 100.0% |
| Dep 1.5 | Nesine | 213 | 126 | 87 | 59.2% | 100.0% |
| En Çok Gol Yarı | Meta | 235 | 106 | 129 | 45.1% | 100.0% |
| En Çok Gol Yarı | Temel motor | 235 | 106 | 129 | 45.1% | 100.0% |
| En Çok Gol Yarı | Nesine | 235 | 106 | 129 | 45.1% | 100.0% |
| Ev 1.5 | Meta | 249 | 156 | 93 | 62.7% | 100.0% |
| Ev 1.5 | Temel motor | 249 | 156 | 93 | 62.7% | 100.0% |
| Ev 1.5 | Nesine | 249 | 155 | 94 | 62.2% | 100.0% |
| Gol Aralığı | Meta | 241 | 98 | 143 | 40.7% | 100.0% |
| Gol Aralığı | Temel motor | 241 | 98 | 143 | 40.7% | 100.0% |
| Gol Aralığı | Nesine | 241 | 98 | 143 | 40.7% | 100.0% |
| Hnd(+1) | Meta | 171 | 107 | 64 | 62.6% | 100.0% |
| Hnd(+1) | Temel motor | 171 | 107 | 64 | 62.6% | 100.0% |
| Hnd(+1) | Nesine | 171 | 108 | 63 | 63.2% | 100.0% |
| Hnd(-1) | Meta | 226 | 124 | 102 | 54.9% | 100.0% |
| Hnd(-1) | Temel motor | 226 | 124 | 102 | 54.9% | 100.0% |
| Hnd(-1) | Nesine | 226 | 126 | 100 | 55.8% | 100.0% |
| KG | Meta | 297 | 179 | 118 | 60.3% | 100.0% |
| KG | Temel motor | 297 | 179 | 118 | 60.3% | 100.0% |
| KG | Nesine | 297 | 172 | 125 | 57.9% | 100.0% |
| KG | İlk Motor | 158 | 91 | 67 | 57.6% | 100.0% |
| KG | Temel motor (aynı maçlar) | 158 | 97 | 61 | 61.4% | 100.0% |
| MS | Meta | 302 | 146 | 156 | 48.3% | 100.0% |
| MS | Temel motor | 302 | 147 | 155 | 48.7% | 100.0% |
| MS | Nesine | 302 | 147 | 155 | 48.7% | 100.0% |
| MS | İlk Motor | 156 | 81 | 75 | 51.9% | 100.0% |
| MS | Temel motor (aynı maçlar) | 156 | 75 | 81 | 48.1% | 100.0% |
| MS | Pro | 65 | 34 | 31 | 52.3% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 65 | 34 | 31 | 52.3% | 100.0% |
| MS & 2.5 | Meta | 198 | 62 | 136 | 31.3% | 100.0% |
| MS & 2.5 | Temel motor | 198 | 62 | 136 | 31.3% | 100.0% |
| MS & 2.5 | Nesine | 198 | 63 | 135 | 31.8% | 100.0% |
| MS & 2.5 | İlk Motor | 142 | 43 | 99 | 30.3% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 142 | 43 | 99 | 30.3% | 100.0% |
| MS & KG | Meta | 239 | 67 | 172 | 28.0% | 100.0% |
| MS & KG | Temel motor | 239 | 67 | 172 | 28.0% | 100.0% |
| MS & KG | Nesine | 239 | 61 | 178 | 25.5% | 100.0% |
| İY | Meta | 159 | 70 | 89 | 44.0% | 100.0% |
| İY | Temel motor | 159 | 70 | 89 | 44.0% | 100.0% |
| İY | Nesine | 159 | 72 | 87 | 45.3% | 100.0% |
| İY | İlk Motor | 127 | 58 | 69 | 45.7% | 100.0% |
| İY | Temel motor (aynı maçlar) | 127 | 59 | 68 | 46.5% | 100.0% |
| İY 1.5 | Meta | 258 | 156 | 102 | 60.5% | 100.0% |
| İY 1.5 | Temel motor | 258 | 156 | 102 | 60.5% | 100.0% |
| İY 1.5 | Nesine | 258 | 157 | 101 | 60.9% | 100.0% |
| İY 1.5 | İlk Motor | 148 | 80 | 68 | 54.1% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 148 | 84 | 64 | 56.8% | 100.0% |
| İY KG | Meta | 164 | 126 | 38 | 76.8% | 100.0% |
| İY KG | Temel motor | 164 | 126 | 38 | 76.8% | 100.0% |
| İY KG | Nesine | 164 | 126 | 38 | 76.8% | 100.0% |
| İY KG | İlk Motor | 102 | 77 | 25 | 75.5% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 102 | 77 | 25 | 75.5% | 100.0% |
| İY/MS | Meta | 159 | 42 | 117 | 26.4% | 100.0% |
| İY/MS | Temel motor | 159 | 42 | 117 | 26.4% | 100.0% |
| İY/MS | Nesine | 159 | 42 | 117 | 26.4% | 100.0% |
| İY/MS | İlk Motor | 127 | 32 | 95 | 25.2% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 127 | 34 | 93 | 26.8% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
