# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7013 tekil maç-pazar kaydı · 4728 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 76 | meta | 0.4800 | 0.3027 | 0.0955 | — |
| 1.5 | deneysel | Hayır | 76 | motor | 0.4792 | 0.3021 | 0.1004 | — |
| 1.5 | deneysel | Hayır | 76 | nesine | 0.4604 | 0.2918 | 0.0911 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 288 | meta | 0.7028 | 0.5083 | 0.0772 | — |
| 2.5 | deneysel | Hayır | 288 | motor | 0.7029 | 0.5084 | 0.0772 | — |
| 2.5 | deneysel | Hayır | 288 | nesine | 0.7239 | 0.5241 | 0.0953 | — |
| 2.5 & KG | deneysel | Hayır | 176 | meta | 1.2445 | 0.6745 | 0.0310 | — |
| 2.5 & KG | deneysel | Hayır | 176 | motor | 1.2453 | 0.6746 | 0.0325 | — |
| 2.5 & KG | deneysel | Hayır | 176 | nesine | 1.2695 | 0.6842 | 0.0750 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 244 | meta | 1.0699 | 0.6454 | 0.0503 | — |
| 2Y | deneysel | Hayır | 244 | motor | 1.0702 | 0.6456 | 0.0504 | — |
| 2Y | deneysel | Hayır | 244 | nesine | 1.0788 | 0.6482 | 0.0533 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 203 | meta | 0.5641 | 0.3771 | 0.0446 | — |
| 2Y KG | deneysel | Hayır | 203 | motor | 0.5641 | 0.3771 | 0.0451 | — |
| 2Y KG | deneysel | Hayır | 203 | nesine | 0.5672 | 0.3786 | 0.0552 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 167 | meta | 0.6922 | 0.4981 | 0.0775 | — |
| 3.5 | deneysel | Hayır | 167 | motor | 0.6919 | 0.4979 | 0.0770 | — |
| 3.5 | deneysel | Hayır | 167 | nesine | 0.7240 | 0.5222 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 2 | meta | 0.3403 | 0.1668 | 0.2882 | — |
| 4.5 | deneysel | Hayır | 2 | motor | 0.3377 | 0.1647 | 0.2864 | — |
| 4.5 | deneysel | Hayır | 2 | nesine | 0.2703 | 0.1127 | 0.2366 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 156 | meta | 0.6542 | 0.4630 | 0.0293 | — |
| Dep 1.5 | deneysel | Hayır | 156 | motor | 0.6542 | 0.4629 | 0.0310 | — |
| Dep 1.5 | deneysel | Hayır | 156 | nesine | 0.6605 | 0.4695 | 0.0980 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 173 | meta | 1.0724 | 0.6471 | 0.0094 | — |
| En Çok Gol Yarı | deneysel | Hayır | 173 | motor | 1.0724 | 0.6471 | 0.0096 | — |
| En Çok Gol Yarı | deneysel | Hayır | 173 | nesine | 1.0755 | 0.6484 | 0.0136 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 199 | meta | 0.6664 | 0.4741 | 0.0847 | — |
| Ev 1.5 | deneysel | Hayır | 199 | motor | 0.6664 | 0.4741 | 0.0846 | — |
| Ev 1.5 | deneysel | Hayır | 199 | nesine | 0.6696 | 0.4771 | 0.0429 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 177 | meta | 1.2458 | 0.6900 | 0.0557 | — |
| Gol Aralığı | deneysel | Hayır | 177 | motor | 1.2461 | 0.6901 | 0.0568 | — |
| Gol Aralığı | deneysel | Hayır | 177 | nesine | 1.2558 | 0.6949 | 0.0886 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 121 | meta | 0.9071 | 0.5279 | 0.0687 | — |
| Hnd(+1) | deneysel | Hayır | 121 | motor | 0.9074 | 0.5281 | 0.0695 | — |
| Hnd(+1) | deneysel | Hayır | 121 | nesine | 0.9383 | 0.5413 | 0.0889 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 157 | meta | 1.0044 | 0.5969 | 0.0424 | — |
| Hnd(-1) | deneysel | Hayır | 157 | motor | 1.0046 | 0.5970 | 0.0425 | — |
| Hnd(-1) | deneysel | Hayır | 157 | nesine | 1.0316 | 0.6087 | 0.0776 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 227 | meta | 0.6740 | 0.4811 | 0.0312 | — |
| KG | deneysel | Hayır | 227 | motor | 0.6740 | 0.4811 | 0.0339 | — |
| KG | deneysel | Hayır | 227 | nesine | 0.6811 | 0.4875 | 0.0340 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 242 | meta | 1.0134 | 0.6110 | 0.0477 | — |
| MS | deneysel | Hayır | 242 | motor | 1.0133 | 0.6109 | 0.0482 | — |
| MS | deneysel | Hayır | 242 | nesine | 1.0290 | 0.6204 | 0.0883 | — |
| MS | deneysel | Evet | 66 | meta | 1.0125 | 0.6065 | 0.0530 | — |
| MS | deneysel | Evet | 66 | motor | 1.0125 | 0.6069 | 0.1142 | — |
| MS | deneysel | Evet | 66 | nesine | 1.0147 | 0.6071 | 0.1080 | — |
| MS | deneysel | Evet | 66 | pro | 1.0245 | 0.6158 | 0.0680 | — |
| MS & 2.5 | deneysel | Hayır | 114 | meta | 1.6682 | 0.7856 | 0.0511 | — |
| MS & 2.5 | deneysel | Hayır | 114 | motor | 1.6685 | 0.7857 | 0.0516 | — |
| MS & 2.5 | deneysel | Hayır | 114 | nesine | 1.6755 | 0.7874 | 0.0270 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 176 | meta | 1.6419 | 0.7903 | 0.0389 | — |
| MS & KG | deneysel | Hayır | 176 | motor | 1.6416 | 0.7904 | 0.0396 | — |
| MS & KG | deneysel | Hayır | 176 | nesine | 1.6505 | 0.7938 | 0.0515 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 161 | meta | 1.0298 | 0.6245 | 0.0449 | — |
| İY | deneysel | Hayır | 161 | motor | 1.0296 | 0.6245 | 0.0425 | — |
| İY | deneysel | Hayır | 161 | nesine | 1.0264 | 0.6235 | 0.0354 | — |
| İY 1.5 | deneysel | Hayır | 206 | meta | 0.6907 | 0.4969 | 0.0905 | — |
| İY 1.5 | deneysel | Hayır | 206 | motor | 0.6905 | 0.4968 | 0.0942 | — |
| İY 1.5 | deneysel | Hayır | 206 | nesine | 0.7096 | 0.5123 | 0.0924 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 85 | meta | 0.6113 | 0.4173 | 0.0673 | — |
| İY KG | deneysel | Hayır | 85 | motor | 0.6111 | 0.4171 | 0.0662 | — |
| İY KG | deneysel | Hayır | 85 | nesine | 0.7018 | 0.4622 | 0.1721 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 161 | meta | 2.0105 | 0.8438 | 0.0674 | — |
| İY/MS | deneysel | Hayır | 161 | motor | 2.0106 | 0.8437 | 0.0668 | — |
| İY/MS | deneysel | Hayır | 161 | nesine | 2.0294 | 0.8494 | 0.0806 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 85 | 0.5812 | 0.5496 | 0.3859 | 0.3642 |
| 2.5 | 159 | 0.7397 | 0.6883 | 0.5369 | 0.4940 |
| 2.5 & KG | 156 | 1.2755 | 1.2063 | 0.6887 | 0.6569 |
| 2Y | 162 | 1.0803 | 1.0666 | 0.6587 | 0.6481 |
| 2Y KG | 143 | 0.5854 | 0.5739 | 0.3952 | 0.3860 |
| 3.5 | 150 | 0.7039 | 0.6697 | 0.5023 | 0.4773 |
| 4.5 | 55 | 0.7047 | 0.6585 | 0.4848 | 0.4598 |
| KG | 160 | 0.6862 | 0.6642 | 0.4922 | 0.4716 |
| MS | 158 | 1.0406 | 1.0148 | 0.6267 | 0.6117 |
| MS & 2.5 | 144 | 1.6979 | 1.6449 | 0.8057 | 0.7832 |
| İY | 129 | 1.0433 | 1.0355 | 0.6334 | 0.6264 |
| İY 1.5 | 150 | 0.7033 | 0.6881 | 0.5063 | 0.4950 |
| İY KG | 104 | 0.5778 | 0.5749 | 0.3874 | 0.3846 |
| İY/MS | 129 | 2.0221 | 1.9979 | 0.8504 | 0.8394 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 85/134 | 63/85 | 64/85 | 64/85 | 0.5812 / 0.5496 / 0.5752 | 0.3859 / 0.3642 / 0.3786 |
| 2.5 | 159/288 | 86/159 | 97/159 | 97/159 | 0.7397 / 0.6883 / 0.7007 | 0.5369 / 0.4940 / 0.5028 |
| 2.5 & KG | 156/243 | 68/156 | 75/156 | 74/156 | 1.2755 / 1.2063 / 1.2189 | 0.6887 / 0.6569 / 0.6605 |
| 2Y | 162/315 | 71/162 | 67/162 | 67/162 | 1.0803 / 1.0666 / 1.0688 | 0.6587 / 0.6481 / 0.6493 |
| 2Y KG | 143/257 | 105/143 | 105/143 | 105/143 | 0.5854 / 0.5739 / 0.5779 | 0.3952 / 0.3860 / 0.3879 |
| 3.5 | 150/239 | 88/150 | 91/150 | 90/150 | 0.7039 / 0.6697 / 0.6856 | 0.5023 / 0.4773 / 0.4908 |
| 4.5 | 55/89 | 37/55 | 37/55 | 37/55 | 0.7047 / 0.6585 / 0.7561 | 0.4848 / 0.4598 / 0.5095 |
| Dep 1.5 | 0/218 | — | — | — | — | — |
| En Çok Gol Yarı | 0/239 | — | — | — | — | — |
| Ev 1.5 | 0/253 | — | — | — | — | — |
| Gol Aralığı | 0/245 | — | — | — | — | — |
| Hnd(+1) | 0/174 | — | — | — | — | — |
| Hnd(-1) | 0/230 | — | — | — | — | — |
| KG | 160/303 | 92/160 | 98/160 | 97/160 | 0.6862 / 0.6642 / 0.6640 | 0.4922 / 0.4716 / 0.4716 |
| MS | 158/308 | 83/158 | 76/158 | 76/158 | 1.0406 / 1.0148 / 1.0180 | 0.6267 / 0.6117 / 0.6146 |
| MS & 2.5 | 144/200 | 45/144 | 44/144 | 45/144 | 1.6979 / 1.6449 / 1.6490 | 0.8057 / 0.7832 / 0.7861 |
| MS & KG | 0/243 | — | — | — | — | — |
| İY | 129/161 | 59/129 | 61/129 | 62/129 | 1.0433 / 1.0355 / 1.0317 | 0.6334 / 0.6264 / 0.6241 |
| İY 1.5 | 150/261 | 81/150 | 85/150 | 86/150 | 0.7033 / 0.6881 / 0.7043 | 0.5063 / 0.4950 / 0.5091 |
| İY KG | 104/167 | 78/104 | 78/104 | 78/104 | 0.5778 / 0.5749 / 0.6426 | 0.3874 / 0.3846 / 0.4166 |
| İY/MS | 129/161 | 33/129 | 35/129 | 35/129 | 2.0221 / 1.9979 / 2.0154 | 0.8504 / 0.8394 / 0.8431 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 85 | 63/85 | 64/85 | 64/85 |
| 2.5 | 159 | 86/159 | 97/159 | 97/159 |
| 2.5 & KG | 156 | 68/156 | 75/156 | 74/156 |
| 2Y | 162 | 71/162 | 67/162 | 67/162 |
| 2Y KG | 143 | 105/143 | 105/143 | 105/143 |
| 3.5 | 150 | 88/150 | 91/150 | 90/150 |
| 4.5 | 55 | 37/55 | 37/55 | 37/55 |
| KG | 160 | 92/160 | 98/160 | 97/160 |
| MS | 158 | 83/158 | 76/158 | 76/158 |
| MS & 2.5 | 144 | 45/144 | 44/144 | 45/144 |
| İY | 129 | 59/129 | 61/129 | 62/129 |
| İY 1.5 | 150 | 81/150 | 85/150 | 86/150 |
| İY KG | 104 | 78/104 | 78/104 | 78/104 |
| İY/MS | 129 | 33/129 | 35/129 | 35/129 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 69 | 84.1% | 0.0902 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6034 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 45 | 57.8% | 0.1315 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 16 | 62.5% | 0.0161 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 146 | 52.1% | 0.0677 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 81 | 61.7% | 0.0918 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 22 | 45.5% | 0.1191 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 82 | 47.6% | 0.0095 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 71 | 38.0% | 0.0343 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 8 | 50.0% | 0.3038 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 16 | 68.8% | 0.1848 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 53 | 54.7% | 0.0422 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 110 | 38.2% | 0.0355 |
| 2Y | deneysel | Hayır | 2.2–3 | 53 | 30.2% | 0.0655 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 174 | 77.0% | 0.0496 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 18 | 61.1% | 0.0446 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 11 | 54.5% | 0.1115 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 71 | 60.6% | 0.1237 |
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
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 23 | 60.9% | 0.0392 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 55 | 47.3% | 0.1125 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 25 | 64.0% | 0.1221 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 52 | 51.9% | 0.0574 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 121 | 43.0% | 0.0211 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 41 | 70.7% | 0.0277 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 20 | 50.0% | 0.1501 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 83 | 65.1% | 0.1843 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 55 | 49.1% | 0.0357 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 101 | 39.6% | 0.0729 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 72 | 41.7% | 0.0406 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.1088 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 51 | 66.7% | 0.0855 |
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
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 42 | 54.8% | 0.0222 |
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
| KG | deneysel | Hayır | 1.5–1.8 | 72 | 62.5% | 0.0969 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 31 | 71.0% | 0.0264 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 49 | 53.1% | 0.0561 |
| MS | deneysel | Hayır | 1.5–1.8 | 69 | 50.7% | 0.0635 |
| MS | deneysel | Hayır | 1.8–2.2 | 74 | 33.8% | 0.0813 |
| MS | deneysel | Hayır | 2.2–3 | 10 | 20.0% | 0.1623 |
| MS | deneysel | Evet | 1–1.25 | 7 | 71.4% | 0.2456 |
| MS | deneysel | Evet | 1.25–1.3 | 3 | 100.0% | 0.3559 |
| MS | deneysel | Evet | 1.3–1.5 | 4 | 50.0% | 0.2351 |
| MS | deneysel | Evet | 1.5–1.8 | 20 | 50.0% | 0.0770 |
| MS | deneysel | Evet | 1.8–2.2 | 26 | 50.0% | 0.0826 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 10 | 40.0% | 0.0773 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 18 | 44.4% | 0.0335 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 53 | 34.0% | 0.1023 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 30 | 20.0% | 0.0411 |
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
| MS & KG | deneysel | Hayır | 2.2–3 | 73 | 24.7% | 0.0612 |
| MS & KG | deneysel | Hayır | 3–5 | 82 | 24.4% | 0.0119 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 32 | 53.1% | 0.1286 |
| İY | deneysel | Hayır | 1.8–2.2 | 114 | 41.2% | 0.0154 |
| İY | deneysel | Hayır | 2.2–3 | 10 | 40.0% | 0.0273 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 43 | 58.1% | 0.1103 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 26 | 50.0% | 0.1567 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 109 | 58.7% | 0.0504 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 28 | 67.9% | 0.1547 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 85 | 71.8% | 0.0673 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 16 | 43.8% | 0.2083 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 27 | 25.9% | 0.1253 |
| İY/MS | deneysel | Hayır | 2.2–3 | 68 | 27.9% | 0.0475 |
| İY/MS | deneysel | Hayır | 3–5 | 47 | 19.1% | 0.0745 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 134 | 100 | 34 | 74.6% | 100.0% |
| 1.5 | Temel motor | 134 | 100 | 34 | 74.6% | 100.0% |
| 1.5 | Nesine | 134 | 100 | 34 | 74.6% | 100.0% |
| 1.5 | İlk Motor | 85 | 63 | 22 | 74.1% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 85 | 64 | 21 | 75.3% | 100.0% |
| 2.5 | Meta | 288 | 162 | 126 | 56.2% | 100.0% |
| 2.5 | Temel motor | 288 | 162 | 126 | 56.2% | 100.0% |
| 2.5 | Nesine | 288 | 161 | 127 | 55.9% | 100.0% |
| 2.5 | İlk Motor | 159 | 86 | 73 | 54.1% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 159 | 97 | 62 | 61.0% | 100.0% |
| 2.5 & KG | Meta | 243 | 102 | 141 | 42.0% | 100.0% |
| 2.5 & KG | Temel motor | 243 | 102 | 141 | 42.0% | 100.0% |
| 2.5 & KG | Nesine | 243 | 101 | 142 | 41.6% | 100.0% |
| 2.5 & KG | İlk Motor | 156 | 68 | 88 | 43.6% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 156 | 75 | 81 | 48.1% | 100.0% |
| 2Y | Meta | 315 | 136 | 179 | 43.2% | 100.0% |
| 2Y | Temel motor | 315 | 136 | 179 | 43.2% | 100.0% |
| 2Y | Nesine | 315 | 137 | 178 | 43.5% | 100.0% |
| 2Y | İlk Motor | 162 | 71 | 91 | 43.8% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 162 | 67 | 95 | 41.4% | 100.0% |
| 2Y KG | Meta | 257 | 193 | 64 | 75.1% | 100.0% |
| 2Y KG | Temel motor | 257 | 193 | 64 | 75.1% | 100.0% |
| 2Y KG | Nesine | 257 | 193 | 64 | 75.1% | 100.0% |
| 2Y KG | İlk Motor | 143 | 105 | 38 | 73.4% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 143 | 105 | 38 | 73.4% | 100.0% |
| 3.5 | Meta | 239 | 151 | 88 | 63.2% | 100.0% |
| 3.5 | Temel motor | 239 | 151 | 88 | 63.2% | 100.0% |
| 3.5 | Nesine | 239 | 150 | 89 | 62.8% | 100.0% |
| 3.5 | İlk Motor | 150 | 88 | 62 | 58.7% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 150 | 91 | 59 | 60.7% | 100.0% |
| 4.5 | Meta | 89 | 63 | 26 | 70.8% | 100.0% |
| 4.5 | Temel motor | 89 | 63 | 26 | 70.8% | 100.0% |
| 4.5 | Nesine | 89 | 63 | 26 | 70.8% | 100.0% |
| 4.5 | İlk Motor | 55 | 37 | 18 | 67.3% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 55 | 37 | 18 | 67.3% | 100.0% |
| Dep 1.5 | Meta | 218 | 135 | 83 | 61.9% | 100.0% |
| Dep 1.5 | Temel motor | 218 | 135 | 83 | 61.9% | 100.0% |
| Dep 1.5 | Nesine | 218 | 130 | 88 | 59.6% | 100.0% |
| En Çok Gol Yarı | Meta | 239 | 108 | 131 | 45.2% | 100.0% |
| En Çok Gol Yarı | Temel motor | 239 | 108 | 131 | 45.2% | 100.0% |
| En Çok Gol Yarı | Nesine | 239 | 108 | 131 | 45.2% | 100.0% |
| Ev 1.5 | Meta | 253 | 158 | 95 | 62.5% | 100.0% |
| Ev 1.5 | Temel motor | 253 | 158 | 95 | 62.5% | 100.0% |
| Ev 1.5 | Nesine | 253 | 157 | 96 | 62.1% | 100.0% |
| Gol Aralığı | Meta | 245 | 100 | 145 | 40.8% | 100.0% |
| Gol Aralığı | Temel motor | 245 | 100 | 145 | 40.8% | 100.0% |
| Gol Aralığı | Nesine | 245 | 100 | 145 | 40.8% | 100.0% |
| Hnd(+1) | Meta | 174 | 109 | 65 | 62.6% | 100.0% |
| Hnd(+1) | Temel motor | 174 | 109 | 65 | 62.6% | 100.0% |
| Hnd(+1) | Nesine | 174 | 110 | 64 | 63.2% | 100.0% |
| Hnd(-1) | Meta | 230 | 126 | 104 | 54.8% | 100.0% |
| Hnd(-1) | Temel motor | 230 | 126 | 104 | 54.8% | 100.0% |
| Hnd(-1) | Nesine | 230 | 128 | 102 | 55.7% | 100.0% |
| KG | Meta | 303 | 182 | 121 | 60.1% | 100.0% |
| KG | Temel motor | 303 | 182 | 121 | 60.1% | 100.0% |
| KG | Nesine | 303 | 176 | 127 | 58.1% | 100.0% |
| KG | İlk Motor | 160 | 92 | 68 | 57.5% | 100.0% |
| KG | Temel motor (aynı maçlar) | 160 | 98 | 62 | 61.3% | 100.0% |
| MS | Meta | 308 | 149 | 159 | 48.4% | 100.0% |
| MS | Temel motor | 308 | 150 | 158 | 48.7% | 100.0% |
| MS | Nesine | 308 | 150 | 158 | 48.7% | 100.0% |
| MS | İlk Motor | 158 | 83 | 75 | 52.5% | 100.0% |
| MS | Temel motor (aynı maçlar) | 158 | 76 | 82 | 48.1% | 100.0% |
| MS | Pro | 66 | 35 | 31 | 53.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 66 | 35 | 31 | 53.0% | 100.0% |
| MS & 2.5 | Meta | 200 | 63 | 137 | 31.5% | 100.0% |
| MS & 2.5 | Temel motor | 200 | 63 | 137 | 31.5% | 100.0% |
| MS & 2.5 | Nesine | 200 | 64 | 136 | 32.0% | 100.0% |
| MS & 2.5 | İlk Motor | 144 | 45 | 99 | 31.2% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 144 | 44 | 100 | 30.6% | 100.0% |
| MS & KG | Meta | 243 | 68 | 175 | 28.0% | 100.0% |
| MS & KG | Temel motor | 243 | 68 | 175 | 28.0% | 100.0% |
| MS & KG | Nesine | 243 | 62 | 181 | 25.5% | 100.0% |
| İY | Meta | 161 | 72 | 89 | 44.7% | 100.0% |
| İY | Temel motor | 161 | 72 | 89 | 44.7% | 100.0% |
| İY | Nesine | 161 | 74 | 87 | 46.0% | 100.0% |
| İY | İlk Motor | 129 | 59 | 70 | 45.7% | 100.0% |
| İY | Temel motor (aynı maçlar) | 129 | 61 | 68 | 47.3% | 100.0% |
| İY 1.5 | Meta | 261 | 158 | 103 | 60.5% | 100.0% |
| İY 1.5 | Temel motor | 261 | 158 | 103 | 60.5% | 100.0% |
| İY 1.5 | Nesine | 261 | 159 | 102 | 60.9% | 100.0% |
| İY 1.5 | İlk Motor | 150 | 81 | 69 | 54.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 150 | 85 | 65 | 56.7% | 100.0% |
| İY KG | Meta | 167 | 128 | 39 | 76.6% | 100.0% |
| İY KG | Temel motor | 167 | 128 | 39 | 76.6% | 100.0% |
| İY KG | Nesine | 167 | 128 | 39 | 76.6% | 100.0% |
| İY KG | İlk Motor | 104 | 78 | 26 | 75.0% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 104 | 78 | 26 | 75.0% | 100.0% |
| İY/MS | Meta | 161 | 43 | 118 | 26.7% | 100.0% |
| İY/MS | Temel motor | 161 | 43 | 118 | 26.7% | 100.0% |
| İY/MS | Nesine | 161 | 43 | 118 | 26.7% | 100.0% |
| İY/MS | İlk Motor | 129 | 33 | 96 | 25.6% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 129 | 35 | 94 | 27.1% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
