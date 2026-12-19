# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5384 tekil maç-pazar kaydı · 4219 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 60 | meta | 0.4911 | 0.3117 | 0.1018 | — |
| 1.5 | deneysel | Hayır | 60 | motor | 0.4905 | 0.3112 | 0.0802 | — |
| 1.5 | deneysel | Hayır | 60 | nesine | 0.4822 | 0.3055 | 0.1245 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 259 | meta | 0.7003 | 0.5060 | 0.0703 | — |
| 2.5 | deneysel | Hayır | 259 | motor | 0.7003 | 0.5060 | 0.0704 | — |
| 2.5 | deneysel | Hayır | 259 | nesine | 0.7201 | 0.5208 | 0.1018 | — |
| 2.5 & KG | deneysel | Hayır | 151 | meta | 1.2464 | 0.6733 | 0.0287 | — |
| 2.5 & KG | deneysel | Hayır | 151 | motor | 1.2472 | 0.6734 | 0.0301 | — |
| 2.5 & KG | deneysel | Hayır | 151 | nesine | 1.2717 | 0.6820 | 0.0797 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 210 | meta | 1.0675 | 0.6434 | 0.0360 | — |
| 2Y | deneysel | Hayır | 210 | motor | 1.0678 | 0.6435 | 0.0345 | — |
| 2Y | deneysel | Hayır | 210 | nesine | 1.0781 | 0.6468 | 0.0377 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 178 | meta | 0.5574 | 0.3708 | 0.0463 | — |
| 2Y KG | deneysel | Hayır | 178 | motor | 0.5575 | 0.3708 | 0.0468 | — |
| 2Y KG | deneysel | Hayır | 178 | nesine | 0.5600 | 0.3715 | 0.0472 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 143 | meta | 0.6855 | 0.4922 | 0.0850 | — |
| 3.5 | deneysel | Hayır | 143 | motor | 0.6852 | 0.4919 | 0.0844 | — |
| 3.5 | deneysel | Hayır | 143 | nesine | 0.7113 | 0.5128 | 0.1307 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 80 | meta | 0.6264 | 0.4334 | 0.0930 | — |
| 4.5 | yetersiz_ornek | Hayır | 80 | motor | 0.6264 | 0.4334 | 0.0930 | — |
| 4.5 | yetersiz_ornek | Hayır | 80 | nesine | 0.6888 | 0.4679 | 0.1779 | — |
| Dep 1.5 | deneysel | Hayır | 131 | meta | 0.6553 | 0.4640 | 0.0467 | — |
| Dep 1.5 | deneysel | Hayır | 131 | motor | 0.6552 | 0.4640 | 0.0558 | — |
| Dep 1.5 | deneysel | Hayır | 131 | nesine | 0.6636 | 0.4724 | 0.1050 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 148 | meta | 1.0841 | 0.6545 | 0.0161 | — |
| En Çok Gol Yarı | deneysel | Hayır | 148 | motor | 1.0841 | 0.6545 | 0.0159 | — |
| En Çok Gol Yarı | deneysel | Hayır | 148 | nesine | 1.0915 | 0.6584 | 0.0308 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 173 | meta | 0.6604 | 0.4684 | 0.1024 | — |
| Ev 1.5 | deneysel | Hayır | 173 | motor | 0.6603 | 0.4684 | 0.1023 | — |
| Ev 1.5 | deneysel | Hayır | 173 | nesine | 0.6616 | 0.4697 | 0.0461 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 152 | meta | 1.2426 | 0.6879 | 0.0506 | — |
| Gol Aralığı | deneysel | Hayır | 152 | motor | 1.2429 | 0.6880 | 0.0519 | — |
| Gol Aralığı | deneysel | Hayır | 152 | nesine | 1.2518 | 0.6924 | 0.0830 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 100 | meta | 0.8839 | 0.5126 | 0.0658 | — |
| Hnd(+1) | deneysel | Hayır | 100 | motor | 0.8841 | 0.5128 | 0.0666 | — |
| Hnd(+1) | deneysel | Hayır | 100 | nesine | 0.9053 | 0.5232 | 0.0942 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 132 | meta | 1.0301 | 0.6154 | 0.0561 | — |
| Hnd(-1) | deneysel | Hayır | 132 | motor | 1.0304 | 0.6155 | 0.0560 | — |
| Hnd(-1) | deneysel | Hayır | 132 | nesine | 1.0638 | 0.6310 | 0.0862 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 198 | meta | 0.6770 | 0.4840 | 0.0237 | — |
| KG | deneysel | Hayır | 198 | motor | 0.6770 | 0.4840 | 0.0268 | — |
| KG | deneysel | Hayır | 198 | nesine | 0.6849 | 0.4912 | 0.0539 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 219 | meta | 1.0176 | 0.6148 | 0.0549 | — |
| MS | deneysel | Hayır | 219 | motor | 1.0175 | 0.6148 | 0.0554 | — |
| MS | deneysel | Hayır | 219 | nesine | 1.0369 | 0.6267 | 0.0960 | — |
| MS | deneysel | Evet | 55 | meta | 0.9854 | 0.5876 | 0.1016 | — |
| MS | deneysel | Evet | 55 | motor | 0.9863 | 0.5890 | 0.1339 | — |
| MS | deneysel | Evet | 55 | nesine | 0.9860 | 0.5868 | 0.0998 | — |
| MS | deneysel | Evet | 55 | pro | 0.9948 | 0.5937 | 0.1088 | — |
| MS & 2.5 | deneysel | Hayır | 91 | meta | 1.6433 | 0.7769 | 0.0805 | — |
| MS & 2.5 | deneysel | Hayır | 91 | motor | 1.6433 | 0.7770 | 0.0800 | — |
| MS & 2.5 | deneysel | Hayır | 91 | nesine | 1.6503 | 0.7785 | 0.0570 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 151 | meta | 1.6248 | 0.7861 | 0.0260 | — |
| MS & KG | deneysel | Hayır | 151 | motor | 1.6243 | 0.7861 | 0.0267 | — |
| MS & KG | deneysel | Hayır | 151 | nesine | 1.6343 | 0.7904 | 0.0457 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 138 | meta | 1.0260 | 0.6227 | 0.0471 | — |
| İY | deneysel | Hayır | 138 | motor | 1.0258 | 0.6226 | 0.0443 | — |
| İY | deneysel | Hayır | 138 | nesine | 1.0237 | 0.6226 | 0.0467 | — |
| İY 1.5 | deneysel | Hayır | 182 | meta | 0.6846 | 0.4908 | 0.0630 | — |
| İY 1.5 | deneysel | Hayır | 182 | motor | 0.6845 | 0.4907 | 0.0673 | — |
| İY 1.5 | deneysel | Hayır | 182 | nesine | 0.7026 | 0.5050 | 0.0659 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 66 | meta | 0.5766 | 0.3871 | 0.0414 | — |
| İY KG | deneysel | Hayır | 66 | motor | 0.5765 | 0.3870 | 0.0402 | — |
| İY KG | deneysel | Hayır | 66 | nesine | 0.6473 | 0.4224 | 0.1512 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 138 | meta | 2.0041 | 0.8420 | 0.0669 | — |
| İY/MS | deneysel | Hayır | 138 | motor | 2.0043 | 0.8419 | 0.0663 | — |
| İY/MS | deneysel | Hayır | 138 | nesine | 2.0265 | 0.8483 | 0.0782 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 73 | 0.6225 | 0.5834 | 0.4201 | 0.3940 |
| 2.5 | 137 | 0.7392 | 0.6814 | 0.5362 | 0.4876 |
| 2.5 & KG | 135 | 1.2630 | 1.1916 | 0.6807 | 0.6476 |
| 2Y | 138 | 1.0716 | 1.0601 | 0.6520 | 0.6435 |
| 2Y KG | 122 | 0.5826 | 0.5744 | 0.3927 | 0.3861 |
| 3.5 | 129 | 0.7075 | 0.6667 | 0.5039 | 0.4745 |
| 4.5 | 46 | 0.7490 | 0.6975 | 0.5223 | 0.4966 |
| KG | 138 | 0.6868 | 0.6648 | 0.4926 | 0.4722 |
| MS | 134 | 1.0146 | 0.9982 | 0.6098 | 0.6013 |
| MS & 2.5 | 123 | 1.6640 | 1.6136 | 0.7950 | 0.7733 |
| İY | 108 | 1.0228 | 1.0285 | 0.6209 | 0.6227 |
| İY 1.5 | 129 | 0.6958 | 0.6769 | 0.4987 | 0.4841 |
| İY KG | 87 | 0.5550 | 0.5486 | 0.3669 | 0.3616 |
| İY/MS | 108 | 1.9856 | 1.9744 | 0.8366 | 0.8330 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 73/118 | 52/73 | 53/73 | 53/73 | 0.6225 / 0.5834 / 0.6286 | 0.4201 / 0.3940 / 0.4191 |
| 2.5 | 137/259 | 72/137 | 84/137 | 84/137 | 0.7392 / 0.6814 / 0.6900 | 0.5362 / 0.4876 / 0.4934 |
| 2.5 & KG | 135/218 | 59/135 | 66/135 | 65/135 | 1.2630 / 1.1916 / 1.2001 | 0.6807 / 0.6476 / 0.6482 |
| 2Y | 138/281 | 62/138 | 62/138 | 63/138 | 1.0716 / 1.0601 / 1.0639 | 0.6520 / 0.6435 / 0.6456 |
| 2Y KG | 122/232 | 90/122 | 90/122 | 90/122 | 0.5826 / 0.5744 / 0.5823 | 0.3927 / 0.3861 / 0.3901 |
| 3.5 | 129/215 | 77/129 | 77/129 | 77/129 | 0.7075 / 0.6667 / 0.6809 | 0.5039 / 0.4745 / 0.4867 |
| 4.5 | 46/80 | 29/46 | 29/46 | 29/46 | 0.7490 / 0.6975 / 0.8146 | 0.5223 / 0.4966 / 0.5602 |
| Dep 1.5 | 0/193 | — | — | — | — | — |
| En Çok Gol Yarı | 0/214 | — | — | — | — | — |
| Ev 1.5 | 0/227 | — | — | — | — | — |
| Gol Aralığı | 0/220 | — | — | — | — | — |
| Hnd(+1) | 0/153 | — | — | — | — | — |
| Hnd(-1) | 0/205 | — | — | — | — | — |
| KG | 138/274 | 79/138 | 83/138 | 81/138 | 0.6868 / 0.6648 / 0.6634 | 0.4926 / 0.4722 / 0.4712 |
| MS | 134/274 | 73/134 | 68/134 | 68/134 | 1.0146 / 0.9982 / 1.0016 | 0.6098 / 0.6013 / 0.6043 |
| MS & 2.5 | 123/177 | 39/123 | 40/123 | 41/123 | 1.6640 / 1.6136 / 1.6165 | 0.7950 / 0.7733 / 0.7761 |
| MS & KG | 0/218 | — | — | — | — | — |
| İY | 108/138 | 51/108 | 51/108 | 51/108 | 1.0228 / 1.0285 / 1.0255 | 0.6209 / 0.6227 / 0.6214 |
| İY 1.5 | 129/237 | 72/129 | 74/129 | 75/129 | 0.6958 / 0.6769 / 0.6898 | 0.4987 / 0.4841 / 0.4951 |
| İY KG | 87/148 | 67/87 | 67/87 | 67/87 | 0.5550 / 0.5486 / 0.6022 | 0.3669 / 0.3616 / 0.3860 |
| İY/MS | 108/138 | 30/108 | 31/108 | 31/108 | 1.9856 / 1.9744 / 1.9950 | 0.8366 / 0.8330 / 0.8369 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 73 | 52/73 | 53/73 | 53/73 |
| 2.5 | 137 | 72/137 | 84/137 | 84/137 |
| 2.5 & KG | 135 | 59/135 | 66/135 | 65/135 |
| 2Y | 138 | 62/138 | 62/138 | 63/138 |
| 2Y KG | 122 | 90/122 | 90/122 | 90/122 |
| 3.5 | 129 | 77/129 | 77/129 | 77/129 |
| 4.5 | 46 | 29/46 | 29/46 | 29/46 |
| KG | 138 | 79/138 | 83/138 | 81/138 |
| MS | 134 | 73/134 | 68/134 | 68/134 |
| MS & 2.5 | 123 | 39/123 | 40/123 | 41/123 |
| İY | 108 | 51/108 | 51/108 | 51/108 |
| İY 1.5 | 129 | 72/129 | 74/129 | 75/129 |
| İY KG | 87 | 67/87 | 67/87 | 67/87 |
| İY/MS | 108 | 30/108 | 31/108 | 31/108 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 54 | 83.3% | 0.0824 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 3 | 0.0% | 0.5963 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 40 | 62.5% | 0.0861 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 15 | 60.0% | 0.0409 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 129 | 51.2% | 0.0774 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 75 | 61.3% | 0.0890 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 17 | 52.9% | 0.0462 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 71 | 47.9% | 0.0076 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 62 | 35.5% | 0.0587 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 8 | 50.0% | 0.3038 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 16 | 68.8% | 0.1848 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 46 | 54.3% | 0.0389 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 95 | 37.9% | 0.0386 |
| 2Y | deneysel | Hayır | 2.2–3 | 41 | 34.1% | 0.0241 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 158 | 77.2% | 0.0519 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 10 | 60.0% | 0.0581 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 10 | 60.0% | 0.0628 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 61 | 62.3% | 0.1032 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 24 | 66.7% | 0.0032 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 41 | 46.3% | 0.1448 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 17 | 52.9% | 0.0004 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 66 | 68.2% | 0.0832 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 47 | 74.5% | 0.0383 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 18 | 61.1% | 0.0401 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 46 | 45.7% | 0.1299 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 20 | 65.0% | 0.1328 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 47 | 51.1% | 0.0497 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 101 | 40.6% | 0.0467 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 38 | 73.7% | 0.0578 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 19 | 52.6% | 0.1233 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 68 | 63.2% | 0.2086 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 48 | 56.2% | 0.0360 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 89 | 40.4% | 0.0641 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 59 | 40.7% | 0.0360 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.1088 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 43 | 72.1% | 0.0977 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 14 | 64.3% | 0.0973 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 20 | 60.0% | 0.1101 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 16 | 56.2% | 0.0977 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 7 | 42.9% | 0.3313 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 20 | 55.0% | 0.2208 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 14 | 78.6% | 0.1526 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 36 | 50.0% | 0.0690 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 44 | 43.2% | 0.0802 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 18 | 50.0% | 0.0967 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 13 | 61.5% | 0.1543 |
| KG | deneysel | Hayır | 1.25–1.3 | 16 | 62.5% | 0.0050 |
| KG | deneysel | Hayır | 1.3–1.5 | 105 | 57.1% | 0.0245 |
| KG | deneysel | Hayır | 1.5–1.8 | 64 | 60.9% | 0.0810 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 29 | 69.0% | 0.0363 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 45 | 53.3% | 0.0537 |
| MS | deneysel | Hayır | 1.5–1.8 | 62 | 48.4% | 0.0912 |
| MS | deneysel | Hayır | 1.8–2.2 | 65 | 33.8% | 0.0794 |
| MS | deneysel | Hayır | 2.2–3 | 9 | 22.2% | 0.1405 |
| MS | deneysel | Evet | 1–1.25 | 7 | 71.4% | 0.2456 |
| MS | deneysel | Evet | 1.25–1.3 | 2 | 100.0% | 0.3474 |
| MS | deneysel | Evet | 1.3–1.5 | 3 | 66.7% | 0.5035 |
| MS | deneysel | Evet | 1.5–1.8 | 17 | 52.9% | 0.0637 |
| MS | deneysel | Evet | 1.8–2.2 | 21 | 57.1% | 0.1579 |
| MS | deneysel | Evet | 2.2–3 | 5 | 20.0% | 0.1732 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 8 | 37.5% | 0.1026 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 16 | 50.0% | 0.0926 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 41 | 34.1% | 0.1448 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 23 | 21.7% | 0.0236 |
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
| MS & KG | deneysel | Hayır | 2.2–3 | 64 | 25.0% | 0.0570 |
| MS & KG | deneysel | Hayır | 3–5 | 67 | 26.9% | 0.0374 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 29 | 51.7% | 0.1273 |
| İY | deneysel | Hayır | 1.8–2.2 | 96 | 39.6% | 0.0172 |
| İY | deneysel | Hayır | 2.2–3 | 8 | 50.0% | 0.1248 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 38 | 55.3% | 0.1356 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 24 | 54.2% | 0.1151 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 96 | 61.5% | 0.0117 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 24 | 62.5% | 0.1012 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 66 | 74.2% | 0.0414 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 15 | 40.0% | 0.2600 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 23 | 30.4% | 0.0826 |
| İY/MS | deneysel | Hayır | 2.2–3 | 60 | 25.0% | 0.0600 |
| İY/MS | deneysel | Hayır | 3–5 | 37 | 24.3% | 0.0315 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 118 | 87 | 31 | 73.7% | 100.0% |
| 1.5 | Temel motor | 118 | 87 | 31 | 73.7% | 100.0% |
| 1.5 | Nesine | 118 | 87 | 31 | 73.7% | 100.0% |
| 1.5 | İlk Motor | 73 | 52 | 21 | 71.2% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 73 | 53 | 20 | 72.6% | 100.0% |
| 2.5 | Meta | 259 | 146 | 113 | 56.4% | 100.0% |
| 2.5 | Temel motor | 259 | 146 | 113 | 56.4% | 100.0% |
| 2.5 | Nesine | 259 | 145 | 114 | 56.0% | 100.0% |
| 2.5 | İlk Motor | 137 | 72 | 65 | 52.6% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 137 | 84 | 53 | 61.3% | 100.0% |
| 2.5 & KG | Meta | 218 | 91 | 127 | 41.7% | 100.0% |
| 2.5 & KG | Temel motor | 218 | 91 | 127 | 41.7% | 100.0% |
| 2.5 & KG | Nesine | 218 | 90 | 128 | 41.3% | 100.0% |
| 2.5 & KG | İlk Motor | 135 | 59 | 76 | 43.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 135 | 66 | 69 | 48.9% | 100.0% |
| 2Y | Meta | 281 | 124 | 157 | 44.1% | 100.0% |
| 2Y | Temel motor | 281 | 124 | 157 | 44.1% | 100.0% |
| 2Y | Nesine | 281 | 127 | 154 | 45.2% | 100.0% |
| 2Y | İlk Motor | 138 | 62 | 76 | 44.9% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 138 | 62 | 76 | 44.9% | 100.0% |
| 2Y KG | Meta | 232 | 176 | 56 | 75.9% | 100.0% |
| 2Y KG | Temel motor | 232 | 176 | 56 | 75.9% | 100.0% |
| 2Y KG | Nesine | 232 | 176 | 56 | 75.9% | 100.0% |
| 2Y KG | İlk Motor | 122 | 90 | 32 | 73.8% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 122 | 90 | 32 | 73.8% | 100.0% |
| 3.5 | Meta | 215 | 136 | 79 | 63.3% | 100.0% |
| 3.5 | Temel motor | 215 | 136 | 79 | 63.3% | 100.0% |
| 3.5 | Nesine | 215 | 136 | 79 | 63.3% | 100.0% |
| 3.5 | İlk Motor | 129 | 77 | 52 | 59.7% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 129 | 77 | 52 | 59.7% | 100.0% |
| 4.5 | Meta | 80 | 55 | 25 | 68.8% | 100.0% |
| 4.5 | Temel motor | 80 | 55 | 25 | 68.8% | 100.0% |
| 4.5 | Nesine | 80 | 55 | 25 | 68.8% | 100.0% |
| 4.5 | İlk Motor | 46 | 29 | 17 | 63.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 46 | 29 | 17 | 63.0% | 100.0% |
| Dep 1.5 | Meta | 193 | 119 | 74 | 61.7% | 100.0% |
| Dep 1.5 | Temel motor | 193 | 119 | 74 | 61.7% | 100.0% |
| Dep 1.5 | Nesine | 193 | 115 | 78 | 59.6% | 100.0% |
| En Çok Gol Yarı | Meta | 214 | 94 | 120 | 43.9% | 100.0% |
| En Çok Gol Yarı | Temel motor | 214 | 94 | 120 | 43.9% | 100.0% |
| En Çok Gol Yarı | Nesine | 214 | 94 | 120 | 43.9% | 100.0% |
| Ev 1.5 | Meta | 227 | 146 | 81 | 64.3% | 100.0% |
| Ev 1.5 | Temel motor | 227 | 146 | 81 | 64.3% | 100.0% |
| Ev 1.5 | Nesine | 227 | 145 | 82 | 63.9% | 100.0% |
| Gol Aralığı | Meta | 220 | 90 | 130 | 40.9% | 100.0% |
| Gol Aralığı | Temel motor | 220 | 90 | 130 | 40.9% | 100.0% |
| Gol Aralığı | Nesine | 220 | 90 | 130 | 40.9% | 100.0% |
| Hnd(+1) | Meta | 153 | 97 | 56 | 63.4% | 100.0% |
| Hnd(+1) | Temel motor | 153 | 97 | 56 | 63.4% | 100.0% |
| Hnd(+1) | Nesine | 153 | 98 | 55 | 64.1% | 100.0% |
| Hnd(-1) | Meta | 205 | 109 | 96 | 53.2% | 100.0% |
| Hnd(-1) | Temel motor | 205 | 109 | 96 | 53.2% | 100.0% |
| Hnd(-1) | Nesine | 205 | 111 | 94 | 54.1% | 100.0% |
| KG | Meta | 274 | 163 | 111 | 59.5% | 100.0% |
| KG | Temel motor | 274 | 163 | 111 | 59.5% | 100.0% |
| KG | Nesine | 274 | 155 | 119 | 56.6% | 100.0% |
| KG | İlk Motor | 138 | 79 | 59 | 57.2% | 100.0% |
| KG | Temel motor (aynı maçlar) | 138 | 83 | 55 | 60.1% | 100.0% |
| MS | Meta | 274 | 134 | 140 | 48.9% | 100.0% |
| MS | Temel motor | 274 | 135 | 139 | 49.3% | 100.0% |
| MS | Nesine | 274 | 135 | 139 | 49.3% | 100.0% |
| MS | İlk Motor | 134 | 73 | 61 | 54.5% | 100.0% |
| MS | Temel motor (aynı maçlar) | 134 | 68 | 66 | 50.7% | 100.0% |
| MS | Pro | 55 | 31 | 24 | 56.4% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 55 | 32 | 23 | 58.2% | 100.0% |
| MS & 2.5 | Meta | 177 | 57 | 120 | 32.2% | 100.0% |
| MS & 2.5 | Temel motor | 177 | 57 | 120 | 32.2% | 100.0% |
| MS & 2.5 | Nesine | 177 | 58 | 119 | 32.8% | 100.0% |
| MS & 2.5 | İlk Motor | 123 | 39 | 84 | 31.7% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 123 | 40 | 83 | 32.5% | 100.0% |
| MS & KG | Meta | 218 | 63 | 155 | 28.9% | 100.0% |
| MS & KG | Temel motor | 218 | 63 | 155 | 28.9% | 100.0% |
| MS & KG | Nesine | 218 | 57 | 161 | 26.1% | 100.0% |
| İY | Meta | 138 | 61 | 77 | 44.2% | 100.0% |
| İY | Temel motor | 138 | 61 | 77 | 44.2% | 100.0% |
| İY | Nesine | 138 | 62 | 76 | 44.9% | 100.0% |
| İY | İlk Motor | 108 | 51 | 57 | 47.2% | 100.0% |
| İY | Temel motor (aynı maçlar) | 108 | 51 | 57 | 47.2% | 100.0% |
| İY 1.5 | Meta | 237 | 145 | 92 | 61.2% | 100.0% |
| İY 1.5 | Temel motor | 237 | 145 | 92 | 61.2% | 100.0% |
| İY 1.5 | Nesine | 237 | 146 | 91 | 61.6% | 100.0% |
| İY 1.5 | İlk Motor | 129 | 72 | 57 | 55.8% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 129 | 74 | 55 | 57.4% | 100.0% |
| İY KG | Meta | 148 | 116 | 32 | 78.4% | 100.0% |
| İY KG | Temel motor | 148 | 116 | 32 | 78.4% | 100.0% |
| İY KG | Nesine | 148 | 116 | 32 | 78.4% | 100.0% |
| İY KG | İlk Motor | 87 | 67 | 20 | 77.0% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 87 | 67 | 20 | 77.0% | 100.0% |
| İY/MS | Meta | 138 | 38 | 100 | 27.5% | 100.0% |
| İY/MS | Temel motor | 138 | 38 | 100 | 27.5% | 100.0% |
| İY/MS | Nesine | 138 | 38 | 100 | 27.5% | 100.0% |
| İY/MS | İlk Motor | 108 | 30 | 78 | 27.8% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 108 | 31 | 77 | 28.7% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
