# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 6228 tekil maç-pazar kaydı · 4618 sonuçlanan kayıt.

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
| 2.5 | deneysel | Hayır | 280 | meta | 0.7014 | 0.5070 | 0.0747 | — |
| 2.5 | deneysel | Hayır | 280 | motor | 0.7014 | 0.5070 | 0.0748 | — |
| 2.5 | deneysel | Hayır | 280 | nesine | 0.7219 | 0.5223 | 0.0931 | — |
| 2.5 & KG | deneysel | Hayır | 171 | meta | 1.2401 | 0.6717 | 0.0296 | — |
| 2.5 & KG | deneysel | Hayır | 171 | motor | 1.2408 | 0.6718 | 0.0311 | — |
| 2.5 & KG | deneysel | Hayır | 171 | nesine | 1.2644 | 0.6807 | 0.0803 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 236 | meta | 1.0721 | 0.6470 | 0.0553 | — |
| 2Y | deneysel | Hayır | 236 | motor | 1.0725 | 0.6472 | 0.0553 | — |
| 2Y | deneysel | Hayır | 236 | nesine | 1.0815 | 0.6500 | 0.0539 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 196 | meta | 0.5590 | 0.3724 | 0.0449 | — |
| 2Y KG | deneysel | Hayır | 196 | motor | 0.5591 | 0.3725 | 0.0453 | — |
| 2Y KG | deneysel | Hayır | 196 | nesine | 0.5600 | 0.3724 | 0.0561 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 162 | meta | 0.6933 | 0.4992 | 0.0844 | — |
| 3.5 | deneysel | Hayır | 162 | motor | 0.6930 | 0.4989 | 0.0838 | — |
| 3.5 | deneysel | Hayır | 162 | nesine | 0.7244 | 0.5228 | 0.1301 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 149 | meta | 0.6583 | 0.4669 | 0.0381 | — |
| Dep 1.5 | deneysel | Hayır | 149 | motor | 0.6583 | 0.4669 | 0.0461 | — |
| Dep 1.5 | deneysel | Hayır | 149 | nesine | 0.6670 | 0.4755 | 0.1058 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 168 | meta | 1.0755 | 0.6492 | 0.0052 | — |
| En Çok Gol Yarı | deneysel | Hayır | 168 | motor | 1.0756 | 0.6492 | 0.0053 | — |
| En Çok Gol Yarı | deneysel | Hayır | 168 | nesine | 1.0794 | 0.6510 | 0.0177 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 194 | meta | 0.6658 | 0.4735 | 0.0889 | — |
| Ev 1.5 | deneysel | Hayır | 194 | motor | 0.6657 | 0.4734 | 0.0889 | — |
| Ev 1.5 | deneysel | Hayır | 194 | nesine | 0.6686 | 0.4760 | 0.0395 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 172 | meta | 1.2507 | 0.6920 | 0.0564 | — |
| Gol Aralığı | deneysel | Hayır | 172 | motor | 1.2511 | 0.6921 | 0.0577 | — |
| Gol Aralığı | deneysel | Hayır | 172 | nesine | 1.2611 | 0.6969 | 0.0880 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 116 | meta | 0.9102 | 0.5301 | 0.0706 | — |
| Hnd(+1) | deneysel | Hayır | 116 | motor | 0.9105 | 0.5303 | 0.0714 | — |
| Hnd(+1) | deneysel | Hayır | 116 | nesine | 0.9447 | 0.5451 | 0.1038 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 152 | meta | 1.0038 | 0.5959 | 0.0557 | — |
| Hnd(-1) | deneysel | Hayır | 152 | motor | 1.0040 | 0.5960 | 0.0557 | — |
| Hnd(-1) | deneysel | Hayır | 152 | nesine | 1.0309 | 0.6075 | 0.0734 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 219 | meta | 0.6754 | 0.4824 | 0.0248 | — |
| KG | deneysel | Hayır | 219 | motor | 0.6754 | 0.4824 | 0.0275 | — |
| KG | deneysel | Hayır | 219 | nesine | 0.6831 | 0.4893 | 0.0404 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 235 | meta | 1.0121 | 0.6103 | 0.0484 | — |
| MS | deneysel | Hayır | 235 | motor | 1.0120 | 0.6103 | 0.0489 | — |
| MS | deneysel | Hayır | 235 | nesine | 1.0283 | 0.6202 | 0.0892 | — |
| MS | deneysel | Evet | 65 | meta | 1.0209 | 0.6126 | 0.0481 | — |
| MS | deneysel | Evet | 65 | motor | 1.0216 | 0.6135 | 0.1107 | — |
| MS | deneysel | Evet | 65 | nesine | 1.0254 | 0.6147 | 0.1055 | — |
| MS | deneysel | Evet | 65 | pro | 1.0299 | 0.6197 | 0.0716 | — |
| MS & 2.5 | deneysel | Hayır | 111 | meta | 1.6735 | 0.7883 | 0.0560 | — |
| MS & 2.5 | deneysel | Hayır | 111 | motor | 1.6738 | 0.7884 | 0.0565 | — |
| MS & 2.5 | deneysel | Hayır | 111 | nesine | 1.6823 | 0.7907 | 0.0305 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 171 | meta | 1.6462 | 0.7917 | 0.0379 | — |
| MS & KG | deneysel | Hayır | 171 | motor | 1.6460 | 0.7917 | 0.0387 | — |
| MS & KG | deneysel | Hayır | 171 | nesine | 1.6561 | 0.7956 | 0.0503 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 158 | meta | 1.0327 | 0.6266 | 0.0486 | — |
| İY | deneysel | Hayır | 158 | motor | 1.0325 | 0.6266 | 0.0461 | — |
| İY | deneysel | Hayır | 158 | nesine | 1.0303 | 0.6263 | 0.0396 | — |
| İY 1.5 | deneysel | Hayır | 201 | meta | 0.6884 | 0.4947 | 0.0833 | — |
| İY 1.5 | deneysel | Hayır | 201 | motor | 0.6883 | 0.4946 | 0.0871 | — |
| İY 1.5 | deneysel | Hayır | 201 | nesine | 0.7070 | 0.5099 | 0.0847 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 80 | meta | 0.5985 | 0.4065 | 0.0538 | — |
| İY KG | deneysel | Hayır | 80 | motor | 0.5982 | 0.4063 | 0.0525 | — |
| İY KG | deneysel | Hayır | 80 | nesine | 0.6773 | 0.4468 | 0.1605 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 158 | meta | 2.0162 | 0.8458 | 0.0693 | — |
| İY/MS | deneysel | Hayır | 158 | motor | 2.0163 | 0.8457 | 0.0687 | — |
| İY/MS | deneysel | Hayır | 158 | nesine | 2.0369 | 0.8520 | 0.0822 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 84 | 0.5857 | 0.5529 | 0.3897 | 0.3672 |
| 2.5 | 156 | 0.7398 | 0.6867 | 0.5369 | 0.4925 |
| 2.5 & KG | 153 | 1.2647 | 1.1961 | 0.6842 | 0.6514 |
| 2Y | 159 | 1.0801 | 1.0679 | 0.6586 | 0.6491 |
| 2Y KG | 140 | 0.5855 | 0.5744 | 0.3952 | 0.3864 |
| 3.5 | 147 | 0.7077 | 0.6722 | 0.5059 | 0.4797 |
| 4.5 | 53 | 0.7210 | 0.6706 | 0.4986 | 0.4709 |
| KG | 157 | 0.6878 | 0.6650 | 0.4937 | 0.4723 |
| MS | 155 | 1.0397 | 1.0157 | 0.6262 | 0.6126 |
| MS & 2.5 | 141 | 1.7014 | 1.6485 | 0.8070 | 0.7853 |
| İY | 126 | 1.0436 | 1.0392 | 0.6336 | 0.6290 |
| İY 1.5 | 147 | 0.7036 | 0.6858 | 0.5066 | 0.4928 |
| İY KG | 101 | 0.5748 | 0.5697 | 0.3847 | 0.3804 |
| İY/MS | 126 | 2.0257 | 2.0047 | 0.8509 | 0.8418 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 84/131 | 62/84 | 63/84 | 63/84 | 0.5857 / 0.5529 / 0.5801 | 0.3897 / 0.3672 / 0.3825 |
| 2.5 | 156/280 | 84/156 | 95/156 | 95/156 | 0.7398 / 0.6867 / 0.6980 | 0.5369 / 0.4925 / 0.5005 |
| 2.5 & KG | 153/238 | 67/153 | 74/153 | 73/153 | 1.2647 / 1.1961 / 1.2064 | 0.6842 / 0.6514 / 0.6537 |
| 2Y | 159/307 | 69/159 | 66/159 | 66/159 | 1.0801 / 1.0679 / 1.0706 | 0.6586 / 0.6491 / 0.6507 |
| 2Y KG | 140/250 | 103/140 | 103/140 | 103/140 | 0.5855 / 0.5744 / 0.5794 | 0.3952 / 0.3864 / 0.3890 |
| 3.5 | 147/234 | 85/147 | 88/147 | 88/147 | 0.7077 / 0.6722 / 0.6886 | 0.5059 / 0.4797 / 0.4934 |
| 4.5 | 53/87 | 35/53 | 35/53 | 35/53 | 0.7210 / 0.6706 / 0.7744 | 0.4986 / 0.4709 / 0.5244 |
| Dep 1.5 | 0/211 | — | — | — | — | — |
| En Çok Gol Yarı | 0/234 | — | — | — | — | — |
| Ev 1.5 | 0/248 | — | — | — | — | — |
| Gol Aralığı | 0/240 | — | — | — | — | — |
| Hnd(+1) | 0/169 | — | — | — | — | — |
| Hnd(-1) | 0/225 | — | — | — | — | — |
| KG | 157/295 | 90/157 | 96/157 | 95/157 | 0.6878 / 0.6650 / 0.6648 | 0.4937 / 0.4723 / 0.4721 |
| MS | 155/300 | 81/155 | 75/155 | 75/155 | 1.0397 / 1.0157 / 1.0194 | 0.6262 / 0.6126 / 0.6159 |
| MS & 2.5 | 141/197 | 43/141 | 43/141 | 44/141 | 1.7014 / 1.6485 / 1.6538 | 0.8070 / 0.7853 / 0.7887 |
| MS & KG | 0/238 | — | — | — | — | — |
| İY | 126/158 | 58/126 | 59/126 | 59/126 | 1.0436 / 1.0392 / 1.0367 | 0.6336 / 0.6290 / 0.6277 |
| İY 1.5 | 147/256 | 79/147 | 83/147 | 84/147 | 0.7036 / 0.6858 / 0.7011 | 0.5066 / 0.4928 / 0.5061 |
| İY KG | 101/162 | 76/101 | 76/101 | 76/101 | 0.5748 / 0.5697 / 0.6323 | 0.3847 / 0.3804 / 0.4103 |
| İY/MS | 126/158 | 32/126 | 34/126 | 34/126 | 2.0257 / 2.0047 / 2.0245 | 0.8509 / 0.8418 / 0.8462 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 84 | 62/84 | 63/84 | 63/84 |
| 2.5 | 156 | 84/156 | 95/156 | 95/156 |
| 2.5 & KG | 153 | 67/153 | 74/153 | 73/153 |
| 2Y | 159 | 69/159 | 66/159 | 66/159 |
| 2Y KG | 140 | 103/140 | 103/140 | 103/140 |
| 3.5 | 147 | 85/147 | 88/147 | 88/147 |
| 4.5 | 53 | 35/53 | 35/53 | 35/53 |
| KG | 157 | 90/157 | 96/157 | 95/157 |
| MS | 155 | 81/155 | 75/155 | 75/155 |
| MS & 2.5 | 141 | 43/141 | 43/141 | 44/141 |
| İY | 126 | 58/126 | 59/126 | 59/126 |
| İY 1.5 | 147 | 79/147 | 83/147 | 84/147 |
| İY KG | 101 | 76/101 | 76/101 | 76/101 |
| İY/MS | 126 | 32/126 | 34/126 | 34/126 |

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
| 2.5 | deneysel | Hayır | 1–1.25 | 43 | 58.1% | 0.1284 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 16 | 62.5% | 0.0161 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 142 | 52.1% | 0.0678 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 79 | 62.0% | 0.0947 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 21 | 47.6% | 0.0955 |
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
| 2Y | deneysel | Hayır | 1.8–2.2 | 105 | 36.2% | 0.0558 |
| 2Y | deneysel | Hayır | 2.2–3 | 51 | 31.4% | 0.0536 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 169 | 77.5% | 0.0550 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 17 | 58.8% | 0.0666 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 10 | 60.0% | 0.0628 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 68 | 60.3% | 0.1256 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 26 | 69.2% | 0.0294 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 49 | 46.9% | 0.1394 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 19 | 57.9% | 0.0494 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 51 | 74.5% | 0.0379 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 22 | 59.1% | 0.0579 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 52 | 46.2% | 0.1249 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 24 | 66.7% | 0.1493 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 51 | 51.0% | 0.0481 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 117 | 42.7% | 0.0239 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 40 | 70.0% | 0.0208 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 20 | 50.0% | 0.1501 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 80 | 66.2% | 0.1858 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 54 | 50.0% | 0.0267 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 98 | 39.8% | 0.0708 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 70 | 40.0% | 0.0415 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.1088 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 51 | 66.7% | 0.0855 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 15 | 66.7% | 0.1143 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 26 | 61.5% | 0.0751 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1256 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 7 | 42.9% | 0.3313 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 26 | 61.5% | 0.1821 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 15 | 80.0% | 0.1669 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 41 | 53.7% | 0.0331 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 49 | 42.9% | 0.0990 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 21 | 52.4% | 0.1199 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 16 | 56.2% | 0.1835 |
| KG | deneysel | Hayır | 1.25–1.3 | 18 | 66.7% | 0.0340 |
| KG | deneysel | Hayır | 1.3–1.5 | 116 | 57.8% | 0.0300 |
| KG | deneysel | Hayır | 1.5–1.8 | 69 | 62.3% | 0.0954 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 31 | 71.0% | 0.0264 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 49 | 53.1% | 0.0561 |
| MS | deneysel | Hayır | 1.5–1.8 | 66 | 50.0% | 0.0575 |
| MS | deneysel | Hayır | 1.8–2.2 | 71 | 33.8% | 0.0803 |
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
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 52 | 34.6% | 0.0979 |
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
| MS & KG | deneysel | Hayır | 2.2–3 | 70 | 24.3% | 0.0654 |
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
| İY | deneysel | Hayır | 2.2–3 | 9 | 44.4% | 0.0701 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 43 | 58.1% | 0.1103 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 25 | 52.0% | 0.1365 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 107 | 58.9% | 0.0487 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 26 | 65.4% | 0.1297 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 80 | 72.5% | 0.0538 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 15 | 40.0% | 0.2600 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 27 | 25.9% | 0.1253 |
| İY/MS | deneysel | Hayır | 2.2–3 | 68 | 27.9% | 0.0475 |
| İY/MS | deneysel | Hayır | 3–5 | 45 | 20.0% | 0.0676 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 131 | 98 | 33 | 74.8% | 100.0% |
| 1.5 | Temel motor | 131 | 98 | 33 | 74.8% | 100.0% |
| 1.5 | Nesine | 131 | 98 | 33 | 74.8% | 100.0% |
| 1.5 | İlk Motor | 84 | 62 | 22 | 73.8% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 84 | 63 | 21 | 75.0% | 100.0% |
| 2.5 | Meta | 280 | 158 | 122 | 56.4% | 100.0% |
| 2.5 | Temel motor | 280 | 158 | 122 | 56.4% | 100.0% |
| 2.5 | Nesine | 280 | 157 | 123 | 56.1% | 100.0% |
| 2.5 | İlk Motor | 156 | 84 | 72 | 53.8% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 156 | 95 | 61 | 60.9% | 100.0% |
| 2.5 & KG | Meta | 238 | 100 | 138 | 42.0% | 100.0% |
| 2.5 & KG | Temel motor | 238 | 100 | 138 | 42.0% | 100.0% |
| 2.5 & KG | Nesine | 238 | 99 | 139 | 41.6% | 100.0% |
| 2.5 & KG | İlk Motor | 153 | 67 | 86 | 43.8% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 153 | 74 | 79 | 48.4% | 100.0% |
| 2Y | Meta | 307 | 131 | 176 | 42.7% | 100.0% |
| 2Y | Temel motor | 307 | 131 | 176 | 42.7% | 100.0% |
| 2Y | Nesine | 307 | 133 | 174 | 43.3% | 100.0% |
| 2Y | İlk Motor | 159 | 69 | 90 | 43.4% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 159 | 66 | 93 | 41.5% | 100.0% |
| 2Y KG | Meta | 250 | 189 | 61 | 75.6% | 100.0% |
| 2Y KG | Temel motor | 250 | 189 | 61 | 75.6% | 100.0% |
| 2Y KG | Nesine | 250 | 189 | 61 | 75.6% | 100.0% |
| 2Y KG | İlk Motor | 140 | 103 | 37 | 73.6% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 140 | 103 | 37 | 73.6% | 100.0% |
| 3.5 | Meta | 234 | 147 | 87 | 62.8% | 100.0% |
| 3.5 | Temel motor | 234 | 147 | 87 | 62.8% | 100.0% |
| 3.5 | Nesine | 234 | 147 | 87 | 62.8% | 100.0% |
| 3.5 | İlk Motor | 147 | 85 | 62 | 57.8% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 147 | 88 | 59 | 59.9% | 100.0% |
| 4.5 | Meta | 87 | 61 | 26 | 70.1% | 100.0% |
| 4.5 | Temel motor | 87 | 61 | 26 | 70.1% | 100.0% |
| 4.5 | Nesine | 87 | 61 | 26 | 70.1% | 100.0% |
| 4.5 | İlk Motor | 53 | 35 | 18 | 66.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 53 | 35 | 18 | 66.0% | 100.0% |
| Dep 1.5 | Meta | 211 | 130 | 81 | 61.6% | 100.0% |
| Dep 1.5 | Temel motor | 211 | 130 | 81 | 61.6% | 100.0% |
| Dep 1.5 | Nesine | 211 | 125 | 86 | 59.2% | 100.0% |
| En Çok Gol Yarı | Meta | 234 | 105 | 129 | 44.9% | 100.0% |
| En Çok Gol Yarı | Temel motor | 234 | 105 | 129 | 44.9% | 100.0% |
| En Çok Gol Yarı | Nesine | 234 | 105 | 129 | 44.9% | 100.0% |
| Ev 1.5 | Meta | 248 | 156 | 92 | 62.9% | 100.0% |
| Ev 1.5 | Temel motor | 248 | 156 | 92 | 62.9% | 100.0% |
| Ev 1.5 | Nesine | 248 | 155 | 93 | 62.5% | 100.0% |
| Gol Aralığı | Meta | 240 | 97 | 143 | 40.4% | 100.0% |
| Gol Aralığı | Temel motor | 240 | 97 | 143 | 40.4% | 100.0% |
| Gol Aralığı | Nesine | 240 | 97 | 143 | 40.4% | 100.0% |
| Hnd(+1) | Meta | 169 | 106 | 63 | 62.7% | 100.0% |
| Hnd(+1) | Temel motor | 169 | 106 | 63 | 62.7% | 100.0% |
| Hnd(+1) | Nesine | 169 | 107 | 62 | 63.3% | 100.0% |
| Hnd(-1) | Meta | 225 | 123 | 102 | 54.7% | 100.0% |
| Hnd(-1) | Temel motor | 225 | 123 | 102 | 54.7% | 100.0% |
| Hnd(-1) | Nesine | 225 | 125 | 100 | 55.6% | 100.0% |
| KG | Meta | 295 | 177 | 118 | 60.0% | 100.0% |
| KG | Temel motor | 295 | 177 | 118 | 60.0% | 100.0% |
| KG | Nesine | 295 | 170 | 125 | 57.6% | 100.0% |
| KG | İlk Motor | 157 | 90 | 67 | 57.3% | 100.0% |
| KG | Temel motor (aynı maçlar) | 157 | 96 | 61 | 61.1% | 100.0% |
| MS | Meta | 300 | 145 | 155 | 48.3% | 100.0% |
| MS | Temel motor | 300 | 146 | 154 | 48.7% | 100.0% |
| MS | Nesine | 300 | 146 | 154 | 48.7% | 100.0% |
| MS | İlk Motor | 155 | 81 | 74 | 52.3% | 100.0% |
| MS | Temel motor (aynı maçlar) | 155 | 75 | 80 | 48.4% | 100.0% |
| MS | Pro | 65 | 34 | 31 | 52.3% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 65 | 34 | 31 | 52.3% | 100.0% |
| MS & 2.5 | Meta | 197 | 62 | 135 | 31.5% | 100.0% |
| MS & 2.5 | Temel motor | 197 | 62 | 135 | 31.5% | 100.0% |
| MS & 2.5 | Nesine | 197 | 63 | 134 | 32.0% | 100.0% |
| MS & 2.5 | İlk Motor | 141 | 43 | 98 | 30.5% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 141 | 43 | 98 | 30.5% | 100.0% |
| MS & KG | Meta | 238 | 67 | 171 | 28.2% | 100.0% |
| MS & KG | Temel motor | 238 | 67 | 171 | 28.2% | 100.0% |
| MS & KG | Nesine | 238 | 61 | 177 | 25.6% | 100.0% |
| İY | Meta | 158 | 70 | 88 | 44.3% | 100.0% |
| İY | Temel motor | 158 | 70 | 88 | 44.3% | 100.0% |
| İY | Nesine | 158 | 71 | 87 | 44.9% | 100.0% |
| İY | İlk Motor | 126 | 58 | 68 | 46.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 126 | 59 | 67 | 46.8% | 100.0% |
| İY 1.5 | Meta | 256 | 155 | 101 | 60.5% | 100.0% |
| İY 1.5 | Temel motor | 256 | 155 | 101 | 60.5% | 100.0% |
| İY 1.5 | Nesine | 256 | 156 | 100 | 60.9% | 100.0% |
| İY 1.5 | İlk Motor | 147 | 79 | 68 | 53.7% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 147 | 83 | 64 | 56.5% | 100.0% |
| İY KG | Meta | 162 | 125 | 37 | 77.2% | 100.0% |
| İY KG | Temel motor | 162 | 125 | 37 | 77.2% | 100.0% |
| İY KG | Nesine | 162 | 125 | 37 | 77.2% | 100.0% |
| İY KG | İlk Motor | 101 | 76 | 25 | 75.2% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 101 | 76 | 25 | 75.2% | 100.0% |
| İY/MS | Meta | 158 | 42 | 116 | 26.6% | 100.0% |
| İY/MS | Temel motor | 158 | 42 | 116 | 26.6% | 100.0% |
| İY/MS | Nesine | 158 | 42 | 116 | 26.6% | 100.0% |
| İY/MS | İlk Motor | 126 | 32 | 94 | 25.4% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 126 | 34 | 92 | 27.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
