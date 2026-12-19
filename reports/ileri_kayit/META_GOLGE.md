# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5388 tekil maç-pazar kaydı · 4587 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 72 | meta | 0.4766 | 0.2995 | 0.1058 | — |
| 1.5 | deneysel | Hayır | 72 | motor | 0.4757 | 0.2989 | 0.1044 | — |
| 1.5 | deneysel | Hayır | 72 | nesine | 0.4568 | 0.2884 | 0.1087 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 278 | meta | 0.7025 | 0.5080 | 0.0722 | — |
| 2.5 | deneysel | Hayır | 278 | motor | 0.7025 | 0.5081 | 0.0723 | — |
| 2.5 | deneysel | Hayır | 278 | nesine | 0.7234 | 0.5237 | 0.0935 | — |
| 2.5 & KG | deneysel | Hayır | 170 | meta | 1.2359 | 0.6695 | 0.0273 | — |
| 2.5 & KG | deneysel | Hayır | 170 | motor | 1.2365 | 0.6695 | 0.0288 | — |
| 2.5 & KG | deneysel | Hayır | 170 | nesine | 1.2591 | 0.6781 | 0.0782 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 232 | meta | 1.0746 | 0.6483 | 0.0576 | — |
| 2Y | deneysel | Hayır | 232 | motor | 1.0750 | 0.6485 | 0.0577 | — |
| 2Y | deneysel | Hayır | 232 | nesine | 1.0842 | 0.6512 | 0.0518 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 195 | meta | 0.5605 | 0.3737 | 0.0439 | — |
| 2Y KG | deneysel | Hayır | 195 | motor | 0.5606 | 0.3738 | 0.0444 | — |
| 2Y KG | deneysel | Hayır | 195 | nesine | 0.5620 | 0.3742 | 0.0571 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 161 | meta | 0.6960 | 0.5017 | 0.0863 | — |
| 3.5 | deneysel | Hayır | 161 | motor | 0.6957 | 0.5014 | 0.0857 | — |
| 3.5 | deneysel | Hayır | 161 | nesine | 0.7279 | 0.5257 | 0.1319 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 148 | meta | 0.6607 | 0.4692 | 0.0366 | — |
| Dep 1.5 | deneysel | Hayır | 148 | motor | 0.6607 | 0.4692 | 0.0446 | — |
| Dep 1.5 | deneysel | Hayır | 148 | nesine | 0.6700 | 0.4782 | 0.1052 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 167 | meta | 1.0745 | 0.6485 | 0.0078 | — |
| En Çok Gol Yarı | deneysel | Hayır | 167 | motor | 1.0746 | 0.6485 | 0.0079 | — |
| En Çok Gol Yarı | deneysel | Hayır | 167 | nesine | 1.0782 | 0.6501 | 0.0151 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 192 | meta | 0.6668 | 0.4745 | 0.0854 | — |
| Ev 1.5 | deneysel | Hayır | 192 | motor | 0.6668 | 0.4745 | 0.0853 | — |
| Ev 1.5 | deneysel | Hayır | 192 | nesine | 0.6701 | 0.4775 | 0.0389 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 171 | meta | 1.2537 | 0.6937 | 0.0598 | — |
| Gol Aralığı | deneysel | Hayır | 171 | motor | 1.2540 | 0.6938 | 0.0611 | — |
| Gol Aralığı | deneysel | Hayır | 171 | nesine | 1.2645 | 0.6989 | 0.0914 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 115 | meta | 0.9157 | 0.5339 | 0.0733 | — |
| Hnd(+1) | deneysel | Hayır | 115 | motor | 0.9159 | 0.5341 | 0.0741 | — |
| Hnd(+1) | deneysel | Hayır | 115 | nesine | 0.9516 | 0.5495 | 0.1059 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 150 | meta | 1.0045 | 0.5964 | 0.0503 | — |
| Hnd(-1) | deneysel | Hayır | 150 | motor | 1.0048 | 0.5965 | 0.0503 | — |
| Hnd(-1) | deneysel | Hayır | 150 | nesine | 1.0316 | 0.6079 | 0.0737 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 217 | meta | 0.6757 | 0.4827 | 0.0206 | — |
| KG | deneysel | Hayır | 217 | motor | 0.6757 | 0.4827 | 0.0234 | — |
| KG | deneysel | Hayır | 217 | nesine | 0.6839 | 0.4901 | 0.0450 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 232 | meta | 1.0173 | 0.6141 | 0.0549 | — |
| MS | deneysel | Hayır | 232 | motor | 1.0172 | 0.6141 | 0.0554 | — |
| MS | deneysel | Hayır | 232 | nesine | 1.0346 | 0.6248 | 0.0958 | — |
| MS | deneysel | Evet | 64 | meta | 1.0175 | 0.6099 | 0.0562 | — |
| MS | deneysel | Evet | 64 | motor | 1.0183 | 0.6110 | 0.1052 | — |
| MS | deneysel | Evet | 64 | nesine | 1.0212 | 0.6115 | 0.0996 | — |
| MS | deneysel | Evet | 64 | pro | 1.0261 | 0.6166 | 0.0703 | — |
| MS & 2.5 | deneysel | Hayır | 110 | meta | 1.6754 | 0.7888 | 0.0588 | — |
| MS & 2.5 | deneysel | Hayır | 110 | motor | 1.6757 | 0.7889 | 0.0593 | — |
| MS & 2.5 | deneysel | Hayır | 110 | nesine | 1.6843 | 0.7912 | 0.0332 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 170 | meta | 1.6464 | 0.7917 | 0.0366 | — |
| MS & KG | deneysel | Hayır | 170 | motor | 1.6462 | 0.7917 | 0.0373 | — |
| MS & KG | deneysel | Hayır | 170 | nesine | 1.6564 | 0.7955 | 0.0489 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 156 | meta | 1.0347 | 0.6278 | 0.0498 | — |
| İY | deneysel | Hayır | 156 | motor | 1.0346 | 0.6278 | 0.0473 | — |
| İY | deneysel | Hayır | 156 | nesine | 1.0326 | 0.6276 | 0.0397 | — |
| İY 1.5 | deneysel | Hayır | 200 | meta | 0.6857 | 0.4922 | 0.0802 | — |
| İY 1.5 | deneysel | Hayır | 200 | motor | 0.6856 | 0.4921 | 0.0840 | — |
| İY 1.5 | deneysel | Hayır | 200 | nesine | 0.7034 | 0.5067 | 0.0813 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 80 | meta | 0.5985 | 0.4065 | 0.0538 | — |
| İY KG | deneysel | Hayır | 80 | motor | 0.5982 | 0.4063 | 0.0525 | — |
| İY KG | deneysel | Hayır | 80 | nesine | 0.6773 | 0.4468 | 0.1605 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 156 | meta | 2.0240 | 0.8481 | 0.0727 | — |
| İY/MS | deneysel | Hayır | 156 | motor | 2.0242 | 0.8480 | 0.0721 | — |
| İY/MS | deneysel | Hayır | 156 | nesine | 2.0456 | 0.8546 | 0.0855 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 83 | 0.5870 | 0.5553 | 0.3909 | 0.3694 |
| 2.5 | 154 | 0.7434 | 0.6885 | 0.5403 | 0.4943 |
| 2.5 & KG | 152 | 1.2587 | 1.1911 | 0.6811 | 0.6488 |
| 2Y | 156 | 1.0809 | 1.0700 | 0.6583 | 0.6502 |
| 2Y KG | 139 | 0.5885 | 0.5766 | 0.3977 | 0.3884 |
| 3.5 | 146 | 0.7114 | 0.6751 | 0.5090 | 0.4823 |
| 4.5 | 53 | 0.7210 | 0.6706 | 0.4986 | 0.4709 |
| KG | 155 | 0.6861 | 0.6653 | 0.4921 | 0.4726 |
| MS | 152 | 1.0447 | 1.0195 | 0.6292 | 0.6154 |
| MS & 2.5 | 140 | 1.7035 | 1.6498 | 0.8073 | 0.7856 |
| İY | 125 | 1.0458 | 1.0410 | 0.6349 | 0.6303 |
| İY 1.5 | 146 | 0.6985 | 0.6821 | 0.5020 | 0.4893 |
| İY KG | 101 | 0.5748 | 0.5697 | 0.3847 | 0.3804 |
| İY/MS | 125 | 2.0289 | 2.0071 | 0.8510 | 0.8421 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 83/130 | 61/83 | 62/83 | 62/83 | 0.5870 / 0.5553 / 0.5842 | 0.3909 / 0.3694 / 0.3861 |
| 2.5 | 154/278 | 82/154 | 93/154 | 93/154 | 0.7434 / 0.6885 / 0.7004 | 0.5403 / 0.4943 / 0.5028 |
| 2.5 & KG | 152/237 | 67/152 | 74/152 | 73/152 | 1.2587 / 1.1911 / 1.2001 | 0.6811 / 0.6488 / 0.6506 |
| 2Y | 156/303 | 69/156 | 65/156 | 66/156 | 1.0809 / 1.0700 / 1.0727 | 0.6583 / 0.6502 / 0.6516 |
| 2Y KG | 139/249 | 102/139 | 102/139 | 102/139 | 0.5885 / 0.5766 / 0.5825 | 0.3977 / 0.3884 / 0.3915 |
| 3.5 | 146/233 | 84/146 | 87/146 | 87/146 | 0.7114 / 0.6751 / 0.6922 | 0.5090 / 0.4823 / 0.4965 |
| 4.5 | 53/87 | 35/53 | 35/53 | 35/53 | 0.7210 / 0.6706 / 0.7744 | 0.4986 / 0.4709 / 0.5244 |
| Dep 1.5 | 0/210 | — | — | — | — | — |
| En Çok Gol Yarı | 0/233 | — | — | — | — | — |
| Ev 1.5 | 0/246 | — | — | — | — | — |
| Gol Aralığı | 0/239 | — | — | — | — | — |
| Hnd(+1) | 0/168 | — | — | — | — | — |
| Hnd(-1) | 0/223 | — | — | — | — | — |
| KG | 155/293 | 89/155 | 94/155 | 93/155 | 0.6861 / 0.6653 / 0.6656 | 0.4921 / 0.4726 / 0.4729 |
| MS | 152/296 | 79/152 | 73/152 | 73/152 | 1.0447 / 1.0195 / 1.0238 | 0.6292 / 0.6154 / 0.6191 |
| MS & 2.5 | 140/196 | 43/140 | 43/140 | 44/140 | 1.7035 / 1.6498 / 1.6551 | 0.8073 / 0.7856 / 0.7891 |
| MS & KG | 0/237 | — | — | — | — | — |
| İY | 125/156 | 57/125 | 58/125 | 58/125 | 1.0458 / 1.0410 / 1.0387 | 0.6349 / 0.6303 / 0.6291 |
| İY 1.5 | 146/255 | 79/146 | 83/146 | 84/146 | 0.6985 / 0.6821 / 0.6962 | 0.5020 / 0.4893 / 0.5017 |
| İY KG | 101/162 | 76/101 | 76/101 | 76/101 | 0.5748 / 0.5697 / 0.6323 | 0.3847 / 0.3804 / 0.4103 |
| İY/MS | 125/156 | 32/125 | 34/125 | 34/125 | 2.0289 / 2.0071 / 2.0270 | 0.8510 / 0.8421 / 0.8465 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 83 | 61/83 | 62/83 | 62/83 |
| 2.5 | 154 | 82/154 | 93/154 | 93/154 |
| 2.5 & KG | 152 | 67/152 | 74/152 | 73/152 |
| 2Y | 156 | 69/156 | 65/156 | 66/156 |
| 2Y KG | 139 | 102/139 | 102/139 | 102/139 |
| 3.5 | 146 | 84/146 | 87/146 | 87/146 |
| 4.5 | 53 | 35/53 | 35/53 | 35/53 |
| KG | 155 | 89/155 | 94/155 | 93/155 |
| MS | 152 | 79/152 | 73/152 | 73/152 |
| MS & 2.5 | 140 | 43/140 | 43/140 | 44/140 |
| İY | 125 | 57/125 | 58/125 | 58/125 |
| İY 1.5 | 146 | 79/146 | 83/146 | 84/146 |
| İY KG | 101 | 76/101 | 76/101 | 76/101 |
| İY/MS | 125 | 32/125 | 34/125 | 34/125 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 65 | 84.6% | 0.0967 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6034 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 43 | 58.1% | 0.1284 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 16 | 62.5% | 0.0161 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 141 | 51.8% | 0.0712 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 78 | 61.5% | 0.0903 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 21 | 47.6% | 0.0955 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 81 | 48.1% | 0.0157 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 67 | 37.3% | 0.0413 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 8 | 50.0% | 0.3038 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 16 | 68.8% | 0.1848 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 52 | 53.8% | 0.0341 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 102 | 36.3% | 0.0546 |
| 2Y | deneysel | Hayır | 2.2–3 | 50 | 30.0% | 0.0670 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 168 | 77.4% | 0.0539 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 17 | 58.8% | 0.0666 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 10 | 60.0% | 0.0628 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 67 | 59.7% | 0.1308 |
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
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 50 | 74.0% | 0.0334 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 22 | 59.1% | 0.0579 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 52 | 46.2% | 0.1249 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 24 | 66.7% | 0.1493 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 51 | 51.0% | 0.0481 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 116 | 43.1% | 0.0204 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 40 | 70.0% | 0.0208 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 20 | 50.0% | 0.1501 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 78 | 65.4% | 0.1795 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 54 | 50.0% | 0.0267 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 97 | 39.2% | 0.0769 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 70 | 40.0% | 0.0415 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.1088 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 50 | 66.0% | 0.0921 |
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
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 40 | 52.5% | 0.0455 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 48 | 43.8% | 0.0916 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 21 | 52.4% | 0.1199 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 16 | 56.2% | 0.1835 |
| KG | deneysel | Hayır | 1.25–1.3 | 18 | 66.7% | 0.0340 |
| KG | deneysel | Hayır | 1.3–1.5 | 115 | 57.4% | 0.0341 |
| KG | deneysel | Hayır | 1.5–1.8 | 68 | 61.8% | 0.0894 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 31 | 71.0% | 0.0264 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 49 | 53.1% | 0.0561 |
| MS | deneysel | Hayır | 1.5–1.8 | 63 | 47.6% | 0.0819 |
| MS | deneysel | Hayır | 1.8–2.2 | 71 | 33.8% | 0.0803 |
| MS | deneysel | Hayır | 2.2–3 | 9 | 22.2% | 0.1405 |
| MS | deneysel | Evet | 1–1.25 | 7 | 71.4% | 0.2456 |
| MS | deneysel | Evet | 1.25–1.3 | 2 | 100.0% | 0.3474 |
| MS | deneysel | Evet | 1.3–1.5 | 4 | 50.0% | 0.2351 |
| MS | deneysel | Evet | 1.5–1.8 | 20 | 50.0% | 0.0770 |
| MS | deneysel | Evet | 1.8–2.2 | 25 | 52.0% | 0.1047 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 9 | 33.3% | 0.1420 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 18 | 44.4% | 0.0335 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 52 | 34.6% | 0.0979 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 28 | 21.4% | 0.0275 |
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
| MS & KG | deneysel | Hayır | 3–5 | 79 | 25.3% | 0.0218 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 31 | 51.6% | 0.1167 |
| İY | deneysel | Hayır | 1.8–2.2 | 111 | 40.5% | 0.0220 |
| İY | deneysel | Hayır | 2.2–3 | 9 | 44.4% | 0.0701 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 42 | 59.5% | 0.0961 |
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
| İY/MS | deneysel | Hayır | 2.2–3 | 66 | 27.3% | 0.0632 |
| İY/MS | deneysel | Hayır | 3–5 | 45 | 20.0% | 0.0676 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 130 | 97 | 33 | 74.6% | 100.0% |
| 1.5 | Temel motor | 130 | 97 | 33 | 74.6% | 100.0% |
| 1.5 | Nesine | 130 | 97 | 33 | 74.6% | 100.0% |
| 1.5 | İlk Motor | 83 | 61 | 22 | 73.5% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 83 | 62 | 21 | 74.7% | 100.0% |
| 2.5 | Meta | 278 | 156 | 122 | 56.1% | 100.0% |
| 2.5 | Temel motor | 278 | 156 | 122 | 56.1% | 100.0% |
| 2.5 | Nesine | 278 | 155 | 123 | 55.8% | 100.0% |
| 2.5 | İlk Motor | 154 | 82 | 72 | 53.2% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 154 | 93 | 61 | 60.4% | 100.0% |
| 2.5 & KG | Meta | 237 | 100 | 137 | 42.2% | 100.0% |
| 2.5 & KG | Temel motor | 237 | 100 | 137 | 42.2% | 100.0% |
| 2.5 & KG | Nesine | 237 | 99 | 138 | 41.8% | 100.0% |
| 2.5 & KG | İlk Motor | 152 | 67 | 85 | 44.1% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 152 | 74 | 78 | 48.7% | 100.0% |
| 2Y | Meta | 303 | 129 | 174 | 42.6% | 100.0% |
| 2Y | Temel motor | 303 | 129 | 174 | 42.6% | 100.0% |
| 2Y | Nesine | 303 | 132 | 171 | 43.6% | 100.0% |
| 2Y | İlk Motor | 156 | 69 | 87 | 44.2% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 156 | 65 | 91 | 41.7% | 100.0% |
| 2Y KG | Meta | 249 | 188 | 61 | 75.5% | 100.0% |
| 2Y KG | Temel motor | 249 | 188 | 61 | 75.5% | 100.0% |
| 2Y KG | Nesine | 249 | 188 | 61 | 75.5% | 100.0% |
| 2Y KG | İlk Motor | 139 | 102 | 37 | 73.4% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 139 | 102 | 37 | 73.4% | 100.0% |
| 3.5 | Meta | 233 | 146 | 87 | 62.7% | 100.0% |
| 3.5 | Temel motor | 233 | 146 | 87 | 62.7% | 100.0% |
| 3.5 | Nesine | 233 | 146 | 87 | 62.7% | 100.0% |
| 3.5 | İlk Motor | 146 | 84 | 62 | 57.5% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 146 | 87 | 59 | 59.6% | 100.0% |
| 4.5 | Meta | 87 | 61 | 26 | 70.1% | 100.0% |
| 4.5 | Temel motor | 87 | 61 | 26 | 70.1% | 100.0% |
| 4.5 | Nesine | 87 | 61 | 26 | 70.1% | 100.0% |
| 4.5 | İlk Motor | 53 | 35 | 18 | 66.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 53 | 35 | 18 | 66.0% | 100.0% |
| Dep 1.5 | Meta | 210 | 129 | 81 | 61.4% | 100.0% |
| Dep 1.5 | Temel motor | 210 | 129 | 81 | 61.4% | 100.0% |
| Dep 1.5 | Nesine | 210 | 124 | 86 | 59.0% | 100.0% |
| En Çok Gol Yarı | Meta | 233 | 105 | 128 | 45.1% | 100.0% |
| En Çok Gol Yarı | Temel motor | 233 | 105 | 128 | 45.1% | 100.0% |
| En Çok Gol Yarı | Nesine | 233 | 105 | 128 | 45.1% | 100.0% |
| Ev 1.5 | Meta | 246 | 154 | 92 | 62.6% | 100.0% |
| Ev 1.5 | Temel motor | 246 | 154 | 92 | 62.6% | 100.0% |
| Ev 1.5 | Nesine | 246 | 153 | 93 | 62.2% | 100.0% |
| Gol Aralığı | Meta | 239 | 96 | 143 | 40.2% | 100.0% |
| Gol Aralığı | Temel motor | 239 | 96 | 143 | 40.2% | 100.0% |
| Gol Aralığı | Nesine | 239 | 96 | 143 | 40.2% | 100.0% |
| Hnd(+1) | Meta | 168 | 105 | 63 | 62.5% | 100.0% |
| Hnd(+1) | Temel motor | 168 | 105 | 63 | 62.5% | 100.0% |
| Hnd(+1) | Nesine | 168 | 106 | 62 | 63.1% | 100.0% |
| Hnd(-1) | Meta | 223 | 122 | 101 | 54.7% | 100.0% |
| Hnd(-1) | Temel motor | 223 | 122 | 101 | 54.7% | 100.0% |
| Hnd(-1) | Nesine | 223 | 124 | 99 | 55.6% | 100.0% |
| KG | Meta | 293 | 175 | 118 | 59.7% | 100.0% |
| KG | Temel motor | 293 | 175 | 118 | 59.7% | 100.0% |
| KG | Nesine | 293 | 168 | 125 | 57.3% | 100.0% |
| KG | İlk Motor | 155 | 89 | 66 | 57.4% | 100.0% |
| KG | Temel motor (aynı maçlar) | 155 | 94 | 61 | 60.6% | 100.0% |
| MS | Meta | 296 | 142 | 154 | 48.0% | 100.0% |
| MS | Temel motor | 296 | 143 | 153 | 48.3% | 100.0% |
| MS | Nesine | 296 | 143 | 153 | 48.3% | 100.0% |
| MS | İlk Motor | 152 | 79 | 73 | 52.0% | 100.0% |
| MS | Temel motor (aynı maçlar) | 152 | 73 | 79 | 48.0% | 100.0% |
| MS | Pro | 64 | 34 | 30 | 53.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 64 | 34 | 30 | 53.1% | 100.0% |
| MS & 2.5 | Meta | 196 | 62 | 134 | 31.6% | 100.0% |
| MS & 2.5 | Temel motor | 196 | 62 | 134 | 31.6% | 100.0% |
| MS & 2.5 | Nesine | 196 | 63 | 133 | 32.1% | 100.0% |
| MS & 2.5 | İlk Motor | 140 | 43 | 97 | 30.7% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 140 | 43 | 97 | 30.7% | 100.0% |
| MS & KG | Meta | 237 | 67 | 170 | 28.3% | 100.0% |
| MS & KG | Temel motor | 237 | 67 | 170 | 28.3% | 100.0% |
| MS & KG | Nesine | 237 | 61 | 176 | 25.7% | 100.0% |
| İY | Meta | 156 | 69 | 87 | 44.2% | 100.0% |
| İY | Temel motor | 156 | 69 | 87 | 44.2% | 100.0% |
| İY | Nesine | 156 | 70 | 86 | 44.9% | 100.0% |
| İY | İlk Motor | 125 | 57 | 68 | 45.6% | 100.0% |
| İY | Temel motor (aynı maçlar) | 125 | 58 | 67 | 46.4% | 100.0% |
| İY 1.5 | Meta | 255 | 155 | 100 | 60.8% | 100.0% |
| İY 1.5 | Temel motor | 255 | 155 | 100 | 60.8% | 100.0% |
| İY 1.5 | Nesine | 255 | 156 | 99 | 61.2% | 100.0% |
| İY 1.5 | İlk Motor | 146 | 79 | 67 | 54.1% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 146 | 83 | 63 | 56.8% | 100.0% |
| İY KG | Meta | 162 | 125 | 37 | 77.2% | 100.0% |
| İY KG | Temel motor | 162 | 125 | 37 | 77.2% | 100.0% |
| İY KG | Nesine | 162 | 125 | 37 | 77.2% | 100.0% |
| İY KG | İlk Motor | 101 | 76 | 25 | 75.2% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 101 | 76 | 25 | 75.2% | 100.0% |
| İY/MS | Meta | 156 | 41 | 115 | 26.3% | 100.0% |
| İY/MS | Temel motor | 156 | 41 | 115 | 26.3% | 100.0% |
| İY/MS | Nesine | 156 | 41 | 115 | 26.3% | 100.0% |
| İY/MS | İlk Motor | 125 | 32 | 93 | 25.6% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 125 | 34 | 91 | 27.2% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
