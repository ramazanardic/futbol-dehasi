# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7021 tekil maç-pazar kaydı · 4813 sonuçlanan kayıt.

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
| 2.5 | deneysel | Hayır | 293 | meta | 0.7015 | 0.5071 | 0.0714 | — |
| 2.5 | deneysel | Hayır | 293 | motor | 0.7016 | 0.5071 | 0.0715 | — |
| 2.5 | deneysel | Hayır | 293 | nesine | 0.7219 | 0.5224 | 0.0895 | — |
| 2.5 & KG | deneysel | Hayır | 180 | meta | 1.2409 | 0.6729 | 0.0293 | — |
| 2.5 & KG | deneysel | Hayır | 180 | motor | 1.2416 | 0.6730 | 0.0309 | — |
| 2.5 & KG | deneysel | Hayır | 180 | nesine | 1.2655 | 0.6826 | 0.0733 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 250 | meta | 1.0638 | 0.6412 | 0.0512 | — |
| 2Y | deneysel | Hayır | 250 | motor | 1.0641 | 0.6413 | 0.0513 | — |
| 2Y | deneysel | Hayır | 250 | nesine | 1.0718 | 0.6433 | 0.0500 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 208 | meta | 0.5641 | 0.3769 | 0.0458 | — |
| 2Y KG | deneysel | Hayır | 208 | motor | 0.5642 | 0.3770 | 0.0463 | — |
| 2Y KG | deneysel | Hayır | 208 | nesine | 0.5681 | 0.3786 | 0.0535 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 172 | meta | 0.6975 | 0.5028 | 0.0791 | — |
| 3.5 | deneysel | Hayır | 172 | motor | 0.6973 | 0.5026 | 0.0787 | — |
| 3.5 | deneysel | Hayır | 172 | nesine | 0.7323 | 0.5289 | 0.1335 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 4 | meta | 0.3018 | 0.1371 | 0.2598 | — |
| 4.5 | deneysel | Hayır | 4 | motor | 0.2990 | 0.1350 | 0.2577 | — |
| 4.5 | deneysel | Hayır | 4 | nesine | 0.2088 | 0.0767 | 0.1862 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 160 | meta | 0.6542 | 0.4629 | 0.0260 | — |
| Dep 1.5 | deneysel | Hayır | 160 | motor | 0.6541 | 0.4628 | 0.0335 | — |
| Dep 1.5 | deneysel | Hayır | 160 | nesine | 0.6603 | 0.4692 | 0.0937 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 177 | meta | 1.0685 | 0.6445 | 0.0160 | — |
| En Çok Gol Yarı | deneysel | Hayır | 177 | motor | 1.0685 | 0.6445 | 0.0161 | — |
| En Çok Gol Yarı | deneysel | Hayır | 177 | nesine | 1.0707 | 0.6452 | 0.0070 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 203 | meta | 0.6646 | 0.4724 | 0.0792 | — |
| Ev 1.5 | deneysel | Hayır | 203 | motor | 0.6645 | 0.4723 | 0.0791 | — |
| Ev 1.5 | deneysel | Hayır | 203 | nesine | 0.6671 | 0.4748 | 0.0384 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 181 | meta | 1.2445 | 0.6897 | 0.0534 | — |
| Gol Aralığı | deneysel | Hayır | 181 | motor | 1.2447 | 0.6898 | 0.0545 | — |
| Gol Aralığı | deneysel | Hayır | 181 | nesine | 1.2544 | 0.6948 | 0.0861 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 124 | meta | 0.9194 | 0.5358 | 0.0742 | — |
| Hnd(+1) | deneysel | Hayır | 124 | motor | 0.9197 | 0.5359 | 0.0750 | — |
| Hnd(+1) | deneysel | Hayır | 124 | nesine | 0.9538 | 0.5505 | 0.0943 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 160 | meta | 1.0071 | 0.5989 | 0.0434 | — |
| Hnd(-1) | deneysel | Hayır | 160 | motor | 1.0074 | 0.5990 | 0.0434 | — |
| Hnd(-1) | deneysel | Hayır | 160 | nesine | 1.0352 | 0.6111 | 0.0746 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 233 | meta | 0.6747 | 0.4818 | 0.0254 | — |
| KG | deneysel | Hayır | 233 | motor | 0.6747 | 0.4818 | 0.0280 | — |
| KG | deneysel | Hayır | 233 | nesine | 0.6825 | 0.4888 | 0.0353 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 245 | meta | 1.0076 | 0.6068 | 0.0422 | — |
| MS | deneysel | Hayır | 245 | motor | 1.0075 | 0.6067 | 0.0427 | — |
| MS | deneysel | Hayır | 245 | nesine | 1.0217 | 0.6153 | 0.0831 | — |
| MS | deneysel | Evet | 69 | meta | 1.0003 | 0.5976 | 0.0623 | — |
| MS | deneysel | Evet | 69 | motor | 1.0016 | 0.5989 | 0.1269 | — |
| MS | deneysel | Evet | 69 | nesine | 1.0012 | 0.5974 | 0.1084 | — |
| MS | deneysel | Evet | 69 | pro | 1.0076 | 0.6036 | 0.0699 | — |
| MS & 2.5 | deneysel | Hayır | 117 | meta | 1.6553 | 0.7795 | 0.0421 | — |
| MS & 2.5 | deneysel | Hayır | 117 | motor | 1.6554 | 0.7795 | 0.0519 | — |
| MS & 2.5 | deneysel | Hayır | 117 | nesine | 1.6605 | 0.7802 | 0.0187 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 180 | meta | 1.6385 | 0.7891 | 0.0388 | — |
| MS & KG | deneysel | Hayır | 180 | motor | 1.6382 | 0.7891 | 0.0395 | — |
| MS & KG | deneysel | Hayır | 180 | nesine | 1.6466 | 0.7925 | 0.0514 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 164 | meta | 1.0314 | 0.6254 | 0.0462 | — |
| İY | deneysel | Hayır | 164 | motor | 1.0312 | 0.6253 | 0.0438 | — |
| İY | deneysel | Hayır | 164 | nesine | 1.0286 | 0.6246 | 0.0265 | — |
| İY 1.5 | deneysel | Hayır | 211 | meta | 0.6875 | 0.4939 | 0.0869 | — |
| İY 1.5 | deneysel | Hayır | 211 | motor | 0.6874 | 0.4938 | 0.0906 | — |
| İY 1.5 | deneysel | Hayır | 211 | nesine | 0.7051 | 0.5082 | 0.0855 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 89 | meta | 0.5955 | 0.4032 | 0.0585 | — |
| İY KG | deneysel | Hayır | 89 | motor | 0.5953 | 0.4031 | 0.0574 | — |
| İY KG | deneysel | Hayır | 89 | nesine | 0.6763 | 0.4429 | 0.1588 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 164 | meta | 2.0214 | 0.8443 | 0.0664 | — |
| İY/MS | deneysel | Hayır | 164 | motor | 2.0219 | 0.8442 | 0.0660 | — |
| İY/MS | deneysel | Hayır | 164 | nesine | 2.0432 | 0.8498 | 0.0803 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 86 | 0.5776 | 0.5465 | 0.3828 | 0.3614 |
| 2.5 | 162 | 0.7351 | 0.6853 | 0.5326 | 0.4910 |
| 2.5 & KG | 159 | 1.2715 | 1.2049 | 0.6869 | 0.6562 |
| 2Y | 165 | 1.0732 | 1.0635 | 0.6536 | 0.6457 |
| 2Y KG | 146 | 0.5806 | 0.5695 | 0.3907 | 0.3818 |
| 3.5 | 153 | 0.7063 | 0.6718 | 0.5045 | 0.4792 |
| 4.5 | 57 | 0.6909 | 0.6445 | 0.4728 | 0.4473 |
| KG | 163 | 0.6856 | 0.6640 | 0.4916 | 0.4713 |
| MS | 161 | 1.0310 | 1.0101 | 0.6197 | 0.6082 |
| MS & 2.5 | 147 | 1.6810 | 1.6349 | 0.7976 | 0.7783 |
| İY | 132 | 1.0484 | 1.0373 | 0.6359 | 0.6273 |
| İY 1.5 | 153 | 0.7010 | 0.6860 | 0.5041 | 0.4930 |
| İY KG | 107 | 0.5687 | 0.5660 | 0.3794 | 0.3767 |
| İY/MS | 132 | 2.0319 | 2.0122 | 0.8506 | 0.8401 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 86/136 | 64/86 | 65/86 | 65/86 | 0.5776 / 0.5465 / 0.5704 | 0.3828 / 0.3614 / 0.3747 |
| 2.5 | 162/293 | 89/162 | 100/162 | 100/162 | 0.7351 / 0.6853 / 0.6966 | 0.5326 / 0.4910 / 0.4989 |
| 2.5 & KG | 159/247 | 70/159 | 77/159 | 76/159 | 1.2715 / 1.2049 / 1.2176 | 0.6869 / 0.6562 / 0.6600 |
| 2Y | 165/321 | 74/165 | 69/165 | 69/165 | 1.0732 / 1.0635 / 1.0654 | 0.6536 / 0.6457 / 0.6467 |
| 2Y KG | 146/262 | 108/146 | 108/146 | 108/146 | 0.5806 / 0.5695 / 0.5714 | 0.3907 / 0.3818 / 0.3822 |
| 3.5 | 153/244 | 90/153 | 93/153 | 92/153 | 0.7063 / 0.6718 / 0.6888 | 0.5045 / 0.4792 / 0.4933 |
| 4.5 | 57/91 | 39/57 | 39/57 | 39/57 | 0.6909 / 0.6445 / 0.7347 | 0.4728 / 0.4473 / 0.4930 |
| Dep 1.5 | 0/222 | — | — | — | — | — |
| En Çok Gol Yarı | 0/243 | — | — | — | — | — |
| Ev 1.5 | 0/257 | — | — | — | — | — |
| Gol Aralığı | 0/249 | — | — | — | — | — |
| Hnd(+1) | 0/177 | — | — | — | — | — |
| Hnd(-1) | 0/233 | — | — | — | — | — |
| KG | 163/309 | 94/163 | 100/163 | 99/163 | 0.6856 / 0.6640 / 0.6641 | 0.4916 / 0.4713 / 0.4716 |
| MS | 161/314 | 86/161 | 78/161 | 78/161 | 1.0310 / 1.0101 / 1.0122 | 0.6197 / 0.6082 / 0.6103 |
| MS & 2.5 | 147/203 | 48/147 | 46/147 | 47/147 | 1.6810 / 1.6349 / 1.6376 | 0.7976 / 0.7783 / 0.7804 |
| MS & KG | 0/247 | — | — | — | — | — |
| İY | 132/164 | 60/132 | 62/132 | 63/132 | 1.0484 / 1.0373 / 1.0343 | 0.6359 / 0.6273 / 0.6254 |
| İY 1.5 | 153/266 | 83/153 | 87/153 | 88/153 | 0.7010 / 0.6860 / 0.7012 | 0.5041 / 0.4930 / 0.5062 |
| İY KG | 107/171 | 81/107 | 81/107 | 81/107 | 0.5687 / 0.5660 / 0.6283 | 0.3794 / 0.3767 / 0.4058 |
| İY/MS | 132/164 | 34/132 | 36/132 | 36/132 | 2.0319 / 2.0122 / 2.0329 | 0.8506 / 0.8401 / 0.8437 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 86 | 64/86 | 65/86 | 65/86 |
| 2.5 | 162 | 89/162 | 100/162 | 100/162 |
| 2.5 & KG | 159 | 70/159 | 77/159 | 76/159 |
| 2Y | 165 | 74/165 | 69/165 | 69/165 |
| 2Y KG | 146 | 108/146 | 108/146 | 108/146 |
| 3.5 | 153 | 90/153 | 93/153 | 92/153 |
| 4.5 | 57 | 39/57 | 39/57 | 39/57 |
| KG | 163 | 94/163 | 100/163 | 99/163 |
| MS | 161 | 86/161 | 78/161 | 78/161 |
| MS & 2.5 | 147 | 48/147 | 46/147 | 47/147 |
| İY | 132 | 60/132 | 62/132 | 63/132 |
| İY 1.5 | 153 | 83/153 | 87/153 | 88/153 |
| İY KG | 107 | 81/107 | 81/107 | 81/107 |
| İY/MS | 132 | 34/132 | 36/132 | 36/132 |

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
| 2.5 | deneysel | Hayır | 1.25–1.3 | 17 | 64.7% | 0.0051 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 148 | 52.0% | 0.0680 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 83 | 61.4% | 0.0892 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 22 | 45.5% | 0.1191 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 84 | 47.6% | 0.0207 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 73 | 38.4% | 0.0309 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 8 | 50.0% | 0.3038 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 17 | 70.6% | 0.1963 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 56 | 57.1% | 0.0666 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 110 | 38.2% | 0.0355 |
| 2Y | deneysel | Hayır | 2.2–3 | 55 | 29.1% | 0.0767 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 179 | 77.1% | 0.0508 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 18 | 61.1% | 0.0446 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 11 | 54.5% | 0.1115 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 73 | 58.9% | 0.1404 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 26 | 69.2% | 0.0294 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 50 | 48.0% | 0.1287 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 23 | 65.2% | 0.1218 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 4 | 100.0% | 0.2598 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 55 | 76.4% | 0.0586 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 24 | 58.3% | 0.0658 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 55 | 47.3% | 0.1125 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 26 | 65.4% | 0.1365 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 53 | 52.8% | 0.0664 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 124 | 43.5% | 0.0153 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 42 | 71.4% | 0.0206 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 20 | 50.0% | 0.1501 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 85 | 64.7% | 0.1685 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 56 | 50.0% | 0.0270 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 103 | 38.8% | 0.0807 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 74 | 43.2% | 0.0242 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.1088 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 52 | 65.4% | 0.0979 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 17 | 70.6% | 0.1420 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 28 | 60.7% | 0.0657 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.0929 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.2397 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 26 | 61.5% | 0.1821 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 16 | 75.0% | 0.1162 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 44 | 54.5% | 0.0234 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 52 | 42.3% | 0.0815 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 22 | 54.5% | 0.1407 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 17 | 58.8% | 0.1900 |
| KG | deneysel | Hayır | 1.25–1.3 | 18 | 66.7% | 0.0340 |
| KG | deneysel | Hayır | 1.3–1.5 | 124 | 56.5% | 0.0371 |
| KG | deneysel | Hayır | 1.5–1.8 | 74 | 63.5% | 0.1067 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 32 | 71.9% | 0.0179 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 50 | 54.0% | 0.0469 |
| MS | deneysel | Hayır | 1.5–1.8 | 70 | 51.4% | 0.0705 |
| MS | deneysel | Hayır | 1.8–2.2 | 74 | 33.8% | 0.0813 |
| MS | deneysel | Hayır | 2.2–3 | 10 | 20.0% | 0.1623 |
| MS | deneysel | Evet | 1–1.25 | 7 | 71.4% | 0.2456 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 5 | 60.0% | 0.2716 |
| MS | deneysel | Evet | 1.5–1.8 | 20 | 50.0% | 0.0770 |
| MS | deneysel | Evet | 1.8–2.2 | 27 | 48.1% | 0.0633 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.0238 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 19 | 47.4% | 0.0634 |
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
| MS & KG | deneysel | Hayır | 2.2–3 | 76 | 25.0% | 0.0573 |
| MS & KG | deneysel | Hayır | 3–5 | 83 | 24.1% | 0.0089 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 33 | 54.5% | 0.1094 |
| İY | deneysel | Hayır | 1.8–2.2 | 116 | 40.5% | 0.0225 |
| İY | deneysel | Hayır | 2.2–3 | 10 | 40.0% | 0.0273 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 44 | 59.1% | 0.1008 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 51.9% | 0.1386 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 110 | 59.1% | 0.0537 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 30 | 66.7% | 0.1421 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 89 | 73.0% | 0.0585 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 17 | 47.1% | 0.1625 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 28 | 25.0% | 0.1334 |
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
| 2.5 | Meta | 293 | 165 | 128 | 56.3% | 100.0% |
| 2.5 | Temel motor | 293 | 165 | 128 | 56.3% | 100.0% |
| 2.5 | Nesine | 293 | 164 | 129 | 56.0% | 100.0% |
| 2.5 | İlk Motor | 162 | 89 | 73 | 54.9% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 162 | 100 | 62 | 61.7% | 100.0% |
| 2.5 & KG | Meta | 247 | 104 | 143 | 42.1% | 100.0% |
| 2.5 & KG | Temel motor | 247 | 104 | 143 | 42.1% | 100.0% |
| 2.5 & KG | Nesine | 247 | 103 | 144 | 41.7% | 100.0% |
| 2.5 & KG | İlk Motor | 159 | 70 | 89 | 44.0% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 159 | 77 | 82 | 48.4% | 100.0% |
| 2Y | Meta | 321 | 140 | 181 | 43.6% | 100.0% |
| 2Y | Temel motor | 321 | 140 | 181 | 43.6% | 100.0% |
| 2Y | Nesine | 321 | 142 | 179 | 44.2% | 100.0% |
| 2Y | İlk Motor | 165 | 74 | 91 | 44.8% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 165 | 69 | 96 | 41.8% | 100.0% |
| 2Y KG | Meta | 262 | 197 | 65 | 75.2% | 100.0% |
| 2Y KG | Temel motor | 262 | 197 | 65 | 75.2% | 100.0% |
| 2Y KG | Nesine | 262 | 197 | 65 | 75.2% | 100.0% |
| 2Y KG | İlk Motor | 146 | 108 | 38 | 74.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 146 | 108 | 38 | 74.0% | 100.0% |
| 3.5 | Meta | 244 | 154 | 90 | 63.1% | 100.0% |
| 3.5 | Temel motor | 244 | 154 | 90 | 63.1% | 100.0% |
| 3.5 | Nesine | 244 | 152 | 92 | 62.3% | 100.0% |
| 3.5 | İlk Motor | 153 | 90 | 63 | 58.8% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 153 | 93 | 60 | 60.8% | 100.0% |
| 4.5 | Meta | 91 | 65 | 26 | 71.4% | 100.0% |
| 4.5 | Temel motor | 91 | 65 | 26 | 71.4% | 100.0% |
| 4.5 | Nesine | 91 | 65 | 26 | 71.4% | 100.0% |
| 4.5 | İlk Motor | 57 | 39 | 18 | 68.4% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 57 | 39 | 18 | 68.4% | 100.0% |
| Dep 1.5 | Meta | 222 | 138 | 84 | 62.2% | 100.0% |
| Dep 1.5 | Temel motor | 222 | 138 | 84 | 62.2% | 100.0% |
| Dep 1.5 | Nesine | 222 | 133 | 89 | 59.9% | 100.0% |
| En Çok Gol Yarı | Meta | 243 | 111 | 132 | 45.7% | 100.0% |
| En Çok Gol Yarı | Temel motor | 243 | 111 | 132 | 45.7% | 100.0% |
| En Çok Gol Yarı | Nesine | 243 | 111 | 132 | 45.7% | 100.0% |
| Ev 1.5 | Meta | 257 | 161 | 96 | 62.6% | 100.0% |
| Ev 1.5 | Temel motor | 257 | 161 | 96 | 62.6% | 100.0% |
| Ev 1.5 | Nesine | 257 | 160 | 97 | 62.3% | 100.0% |
| Gol Aralığı | Meta | 249 | 102 | 147 | 41.0% | 100.0% |
| Gol Aralığı | Temel motor | 249 | 102 | 147 | 41.0% | 100.0% |
| Gol Aralığı | Nesine | 249 | 102 | 147 | 41.0% | 100.0% |
| Hnd(+1) | Meta | 177 | 110 | 67 | 62.1% | 100.0% |
| Hnd(+1) | Temel motor | 177 | 110 | 67 | 62.1% | 100.0% |
| Hnd(+1) | Nesine | 177 | 111 | 66 | 62.7% | 100.0% |
| Hnd(-1) | Meta | 233 | 127 | 106 | 54.5% | 100.0% |
| Hnd(-1) | Temel motor | 233 | 127 | 106 | 54.5% | 100.0% |
| Hnd(-1) | Nesine | 233 | 129 | 104 | 55.4% | 100.0% |
| KG | Meta | 309 | 185 | 124 | 59.9% | 100.0% |
| KG | Temel motor | 309 | 185 | 124 | 59.9% | 100.0% |
| KG | Nesine | 309 | 179 | 130 | 57.9% | 100.0% |
| KG | İlk Motor | 163 | 94 | 69 | 57.7% | 100.0% |
| KG | Temel motor (aynı maçlar) | 163 | 100 | 63 | 61.3% | 100.0% |
| MS | Meta | 314 | 154 | 160 | 49.0% | 100.0% |
| MS | Temel motor | 314 | 155 | 159 | 49.4% | 100.0% |
| MS | Nesine | 314 | 155 | 159 | 49.4% | 100.0% |
| MS | İlk Motor | 161 | 86 | 75 | 53.4% | 100.0% |
| MS | Temel motor (aynı maçlar) | 161 | 78 | 83 | 48.4% | 100.0% |
| MS | Pro | 69 | 37 | 32 | 53.6% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 69 | 37 | 32 | 53.6% | 100.0% |
| MS & 2.5 | Meta | 203 | 65 | 138 | 32.0% | 100.0% |
| MS & 2.5 | Temel motor | 203 | 65 | 138 | 32.0% | 100.0% |
| MS & 2.5 | Nesine | 203 | 66 | 137 | 32.5% | 100.0% |
| MS & 2.5 | İlk Motor | 147 | 48 | 99 | 32.7% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 147 | 46 | 101 | 31.3% | 100.0% |
| MS & KG | Meta | 247 | 69 | 178 | 27.9% | 100.0% |
| MS & KG | Temel motor | 247 | 69 | 178 | 27.9% | 100.0% |
| MS & KG | Nesine | 247 | 63 | 184 | 25.5% | 100.0% |
| İY | Meta | 164 | 73 | 91 | 44.5% | 100.0% |
| İY | Temel motor | 164 | 73 | 91 | 44.5% | 100.0% |
| İY | Nesine | 164 | 75 | 89 | 45.7% | 100.0% |
| İY | İlk Motor | 132 | 60 | 72 | 45.5% | 100.0% |
| İY | Temel motor (aynı maçlar) | 132 | 62 | 70 | 47.0% | 100.0% |
| İY 1.5 | Meta | 266 | 162 | 104 | 60.9% | 100.0% |
| İY 1.5 | Temel motor | 266 | 162 | 104 | 60.9% | 100.0% |
| İY 1.5 | Nesine | 266 | 163 | 103 | 61.3% | 100.0% |
| İY 1.5 | İlk Motor | 153 | 83 | 70 | 54.2% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 153 | 87 | 66 | 56.9% | 100.0% |
| İY KG | Meta | 171 | 132 | 39 | 77.2% | 100.0% |
| İY KG | Temel motor | 171 | 132 | 39 | 77.2% | 100.0% |
| İY KG | Nesine | 171 | 132 | 39 | 77.2% | 100.0% |
| İY KG | İlk Motor | 107 | 81 | 26 | 75.7% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 107 | 81 | 26 | 75.7% | 100.0% |
| İY/MS | Meta | 164 | 44 | 120 | 26.8% | 100.0% |
| İY/MS | Temel motor | 164 | 44 | 120 | 26.8% | 100.0% |
| İY/MS | Nesine | 164 | 44 | 120 | 26.8% | 100.0% |
| İY/MS | İlk Motor | 132 | 34 | 98 | 25.8% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 132 | 36 | 96 | 27.3% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
