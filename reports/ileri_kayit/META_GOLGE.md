# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7003 tekil maç-pazar kaydı · 4667 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 74 | meta | 0.4722 | 0.2954 | 0.1039 | — |
| 1.5 | deneysel | Hayır | 74 | motor | 0.4714 | 0.2948 | 0.1089 | — |
| 1.5 | deneysel | Hayır | 74 | nesine | 0.4498 | 0.2825 | 0.1066 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 283 | meta | 0.7029 | 0.5084 | 0.0798 | — |
| 2.5 | deneysel | Hayır | 283 | motor | 0.7030 | 0.5084 | 0.0799 | — |
| 2.5 | deneysel | Hayır | 283 | nesine | 0.7240 | 0.5241 | 0.0981 | — |
| 2.5 & KG | deneysel | Hayır | 173 | meta | 1.2447 | 0.6739 | 0.0296 | — |
| 2.5 & KG | deneysel | Hayır | 173 | motor | 1.2455 | 0.6741 | 0.0311 | — |
| 2.5 & KG | deneysel | Hayır | 173 | nesine | 1.2700 | 0.6836 | 0.0735 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 239 | meta | 1.0720 | 0.6469 | 0.0553 | — |
| 2Y | deneysel | Hayır | 239 | motor | 1.0723 | 0.6471 | 0.0554 | — |
| 2Y | deneysel | Hayır | 239 | nesine | 1.0811 | 0.6497 | 0.0541 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 199 | meta | 0.5633 | 0.3765 | 0.0450 | — |
| 2Y KG | deneysel | Hayır | 199 | motor | 0.5634 | 0.3765 | 0.0454 | — |
| 2Y KG | deneysel | Hayır | 199 | nesine | 0.5652 | 0.3773 | 0.0551 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 164 | meta | 0.6911 | 0.4972 | 0.0786 | — |
| 3.5 | deneysel | Hayır | 164 | motor | 0.6908 | 0.4969 | 0.0780 | — |
| 3.5 | deneysel | Hayır | 164 | nesine | 0.7215 | 0.5202 | 0.1304 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 1 | meta | 0.3667 | 0.1884 | 0.3070 | — |
| 4.5 | deneysel | Hayır | 1 | motor | 0.3643 | 0.1865 | 0.3053 | — |
| 4.5 | deneysel | Hayır | 1 | nesine | 0.2954 | 0.1308 | 0.2558 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 152 | meta | 0.6578 | 0.4664 | 0.0343 | — |
| Dep 1.5 | deneysel | Hayır | 152 | motor | 0.6578 | 0.4664 | 0.0422 | — |
| Dep 1.5 | deneysel | Hayır | 152 | nesine | 0.6655 | 0.4740 | 0.1021 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 170 | meta | 1.0746 | 0.6486 | 0.0056 | — |
| En Çok Gol Yarı | deneysel | Hayır | 170 | motor | 1.0746 | 0.6486 | 0.0058 | — |
| En Çok Gol Yarı | deneysel | Hayır | 170 | nesine | 1.0782 | 0.6503 | 0.0173 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 196 | meta | 0.6682 | 0.4759 | 0.0881 | — |
| Ev 1.5 | deneysel | Hayır | 196 | motor | 0.6682 | 0.4758 | 0.0881 | — |
| Ev 1.5 | deneysel | Hayır | 196 | nesine | 0.6718 | 0.4792 | 0.0455 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 174 | meta | 1.2461 | 0.6893 | 0.0545 | — |
| Gol Aralığı | deneysel | Hayır | 174 | motor | 1.2464 | 0.6894 | 0.0557 | — |
| Gol Aralığı | deneysel | Hayır | 174 | nesine | 1.2560 | 0.6939 | 0.0876 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 119 | meta | 0.9049 | 0.5264 | 0.0708 | — |
| Hnd(+1) | deneysel | Hayır | 119 | motor | 0.9051 | 0.5265 | 0.0716 | — |
| Hnd(+1) | deneysel | Hayır | 119 | nesine | 0.9363 | 0.5396 | 0.0924 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 154 | meta | 1.0047 | 0.5969 | 0.0535 | — |
| Hnd(-1) | deneysel | Hayır | 154 | motor | 1.0050 | 0.5970 | 0.0535 | — |
| Hnd(-1) | deneysel | Hayır | 154 | nesine | 1.0325 | 0.6090 | 0.0750 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 222 | meta | 0.6731 | 0.4802 | 0.0297 | — |
| KG | deneysel | Hayır | 222 | motor | 0.6731 | 0.4802 | 0.0325 | — |
| KG | deneysel | Hayır | 222 | nesine | 0.6797 | 0.4862 | 0.0352 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 238 | meta | 1.0124 | 0.6103 | 0.0491 | — |
| MS | deneysel | Hayır | 238 | motor | 1.0123 | 0.6103 | 0.0497 | — |
| MS | deneysel | Hayır | 238 | nesine | 1.0282 | 0.6199 | 0.0897 | — |
| MS | deneysel | Evet | 65 | meta | 1.0209 | 0.6126 | 0.0481 | — |
| MS | deneysel | Evet | 65 | motor | 1.0216 | 0.6135 | 0.1107 | — |
| MS | deneysel | Evet | 65 | nesine | 1.0254 | 0.6147 | 0.1055 | — |
| MS | deneysel | Evet | 65 | pro | 1.0299 | 0.6197 | 0.0716 | — |
| MS & 2.5 | deneysel | Hayır | 113 | meta | 1.6768 | 0.7898 | 0.0560 | — |
| MS & 2.5 | deneysel | Hayır | 113 | motor | 1.6771 | 0.7899 | 0.0565 | — |
| MS & 2.5 | deneysel | Hayır | 113 | nesine | 1.6854 | 0.7923 | 0.0310 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 173 | meta | 1.6464 | 0.7919 | 0.0403 | — |
| MS & KG | deneysel | Hayır | 173 | motor | 1.6461 | 0.7919 | 0.0410 | — |
| MS & KG | deneysel | Hayır | 173 | nesine | 1.6560 | 0.7957 | 0.0526 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 160 | meta | 1.0319 | 0.6260 | 0.0421 | — |
| İY | deneysel | Hayır | 160 | motor | 1.0317 | 0.6260 | 0.0397 | — |
| İY | deneysel | Hayır | 160 | nesine | 1.0290 | 0.6253 | 0.0385 | — |
| İY 1.5 | deneysel | Hayır | 204 | meta | 0.6920 | 0.4982 | 0.0909 | — |
| İY 1.5 | deneysel | Hayır | 204 | motor | 0.6919 | 0.4981 | 0.0947 | — |
| İY 1.5 | deneysel | Hayır | 204 | nesine | 0.7114 | 0.5140 | 0.0926 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 83 | meta | 0.6195 | 0.4245 | 0.0747 | — |
| İY KG | deneysel | Hayır | 83 | motor | 0.6192 | 0.4244 | 0.0735 | — |
| İY KG | deneysel | Hayır | 83 | nesine | 0.7149 | 0.4723 | 0.1798 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 160 | meta | 2.0178 | 0.8468 | 0.0713 | — |
| İY/MS | deneysel | Hayır | 160 | motor | 2.0180 | 0.8467 | 0.0708 | — |
| İY/MS | deneysel | Hayır | 160 | nesine | 2.0378 | 0.8529 | 0.0842 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 85 | 0.5812 | 0.5496 | 0.3859 | 0.3642 |
| 2.5 | 158 | 0.7410 | 0.6902 | 0.5381 | 0.4958 |
| 2.5 & KG | 155 | 1.2680 | 1.2019 | 0.6855 | 0.6542 |
| 2Y | 161 | 1.0806 | 1.0694 | 0.6589 | 0.6501 |
| 2Y KG | 142 | 0.5868 | 0.5751 | 0.3965 | 0.3872 |
| 3.5 | 149 | 0.7056 | 0.6701 | 0.5039 | 0.4778 |
| 4.5 | 54 | 0.7138 | 0.6649 | 0.4924 | 0.4656 |
| KG | 159 | 0.6845 | 0.6624 | 0.4905 | 0.4698 |
| MS | 157 | 1.0416 | 1.0186 | 0.6273 | 0.6145 |
| MS & 2.5 | 143 | 1.7009 | 1.6515 | 0.8069 | 0.7865 |
| İY | 128 | 1.0430 | 1.0381 | 0.6331 | 0.6282 |
| İY 1.5 | 149 | 0.7046 | 0.6885 | 0.5076 | 0.4953 |
| İY KG | 103 | 0.5807 | 0.5776 | 0.3901 | 0.3871 |
| İY/MS | 128 | 2.0270 | 2.0070 | 0.8519 | 0.8431 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 85/132 | 63/85 | 64/85 | 64/85 | 0.5812 / 0.5496 / 0.5752 | 0.3859 / 0.3642 / 0.3786 |
| 2.5 | 158/283 | 85/158 | 96/158 | 96/158 | 0.7410 / 0.6902 / 0.7034 | 0.5381 / 0.4958 / 0.5052 |
| 2.5 & KG | 155/240 | 68/155 | 75/155 | 74/155 | 1.2680 / 1.2019 / 1.2135 | 0.6855 / 0.6542 / 0.6573 |
| 2Y | 161/310 | 70/161 | 66/161 | 66/161 | 1.0806 / 1.0694 / 1.0720 | 0.6589 / 0.6501 / 0.6516 |
| 2Y KG | 142/253 | 104/142 | 104/142 | 104/142 | 0.5868 / 0.5751 / 0.5796 | 0.3965 / 0.3872 / 0.3894 |
| 3.5 | 149/236 | 87/149 | 90/149 | 89/149 | 0.7056 / 0.6701 / 0.6859 | 0.5039 / 0.4778 / 0.4910 |
| 4.5 | 54/88 | 36/54 | 36/54 | 36/54 | 0.7138 / 0.6649 / 0.7656 | 0.4924 / 0.4656 / 0.5171 |
| Dep 1.5 | 0/214 | — | — | — | — | — |
| En Çok Gol Yarı | 0/236 | — | — | — | — | — |
| Ev 1.5 | 0/250 | — | — | — | — | — |
| Gol Aralığı | 0/242 | — | — | — | — | — |
| Hnd(+1) | 0/172 | — | — | — | — | — |
| Hnd(-1) | 0/227 | — | — | — | — | — |
| KG | 159/298 | 92/159 | 98/159 | 97/159 | 0.6845 / 0.6624 / 0.6613 | 0.4905 / 0.4698 / 0.4690 |
| MS | 157/303 | 82/157 | 75/157 | 75/157 | 1.0416 / 1.0186 / 1.0225 | 0.6273 / 0.6145 / 0.6178 |
| MS & 2.5 | 143/199 | 44/143 | 43/143 | 44/143 | 1.7009 / 1.6515 / 1.6566 | 0.8069 / 0.7865 / 0.7900 |
| MS & KG | 0/240 | — | — | — | — | — |
| İY | 128/160 | 59/128 | 60/128 | 61/128 | 1.0430 / 1.0381 / 1.0349 | 0.6331 / 0.6282 / 0.6264 |
| İY 1.5 | 149/259 | 80/149 | 84/149 | 85/149 | 0.7046 / 0.6885 / 0.7047 | 0.5076 / 0.4953 / 0.5095 |
| İY KG | 103/165 | 77/103 | 77/103 | 77/103 | 0.5807 / 0.5776 / 0.6469 | 0.3901 / 0.3871 / 0.4199 |
| İY/MS | 128/160 | 32/128 | 34/128 | 34/128 | 2.0270 / 2.0070 / 2.0258 | 0.8519 / 0.8431 / 0.8474 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 85 | 63/85 | 64/85 | 64/85 |
| 2.5 | 158 | 85/158 | 96/158 | 96/158 |
| 2.5 & KG | 155 | 68/155 | 75/155 | 74/155 |
| 2Y | 161 | 70/161 | 66/161 | 66/161 |
| 2Y KG | 142 | 104/142 | 104/142 | 104/142 |
| 3.5 | 149 | 87/149 | 90/149 | 89/149 |
| 4.5 | 54 | 36/54 | 36/54 | 36/54 |
| KG | 159 | 92/159 | 98/159 | 97/159 |
| MS | 157 | 82/157 | 75/157 | 75/157 |
| MS & 2.5 | 143 | 44/143 | 43/143 | 44/143 |
| İY | 128 | 59/128 | 60/128 | 61/128 |
| İY 1.5 | 149 | 80/149 | 84/149 | 85/149 |
| İY KG | 103 | 77/103 | 77/103 | 77/103 |
| İY/MS | 128 | 32/128 | 34/128 | 34/128 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 67 | 85.1% | 0.0993 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6034 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 44 | 56.8% | 0.1417 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 16 | 62.5% | 0.0161 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 143 | 52.4% | 0.0641 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 80 | 62.5% | 0.0996 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 22 | 45.5% | 0.1191 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 81 | 48.1% | 0.0157 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 69 | 37.7% | 0.0380 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 8 | 50.0% | 0.3038 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 16 | 68.8% | 0.1848 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 52 | 53.8% | 0.0341 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 106 | 36.8% | 0.0501 |
| 2Y | deneysel | Hayır | 2.2–3 | 53 | 30.2% | 0.0655 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 171 | 77.2% | 0.0518 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 17 | 58.8% | 0.0666 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 11 | 54.5% | 0.1115 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 69 | 60.9% | 0.1196 |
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
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 54 | 48.1% | 0.1042 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 25 | 64.0% | 0.1221 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 52 | 51.9% | 0.0574 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 118 | 42.4% | 0.0274 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 40 | 70.0% | 0.0208 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 20 | 50.0% | 0.1501 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 82 | 64.6% | 0.1815 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 54 | 50.0% | 0.0267 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 99 | 40.4% | 0.0647 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 71 | 40.8% | 0.0495 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.1088 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 51 | 66.7% | 0.0855 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 17 | 70.6% | 0.1420 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 26 | 61.5% | 0.0751 |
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
| KG | deneysel | Hayır | 1.5–1.8 | 70 | 62.9% | 0.1001 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 31 | 71.0% | 0.0264 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 49 | 53.1% | 0.0561 |
| MS | deneysel | Hayır | 1.5–1.8 | 67 | 50.7% | 0.0497 |
| MS | deneysel | Hayır | 1.8–2.2 | 72 | 33.3% | 0.0851 |
| MS | deneysel | Hayır | 2.2–3 | 10 | 20.0% | 0.1623 |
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
| MS & KG | deneysel | Hayır | 2.2–3 | 71 | 23.9% | 0.0683 |
| MS & KG | deneysel | Hayır | 3–5 | 81 | 24.7% | 0.0152 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 31 | 51.6% | 0.1167 |
| İY | deneysel | Hayır | 1.8–2.2 | 114 | 41.2% | 0.0154 |
| İY | deneysel | Hayır | 2.2–3 | 10 | 40.0% | 0.0273 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 43 | 58.1% | 0.1103 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 26 | 50.0% | 0.1567 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 108 | 58.3% | 0.0543 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 27 | 66.7% | 0.1431 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 83 | 71.1% | 0.0747 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 15 | 40.0% | 0.2600 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 27 | 25.9% | 0.1253 |
| İY/MS | deneysel | Hayır | 2.2–3 | 68 | 27.9% | 0.0475 |
| İY/MS | deneysel | Hayır | 3–5 | 47 | 19.1% | 0.0745 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 132 | 99 | 33 | 75.0% | 100.0% |
| 1.5 | Temel motor | 132 | 99 | 33 | 75.0% | 100.0% |
| 1.5 | Nesine | 132 | 99 | 33 | 75.0% | 100.0% |
| 1.5 | İlk Motor | 85 | 63 | 22 | 74.1% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 85 | 64 | 21 | 75.3% | 100.0% |
| 2.5 | Meta | 283 | 160 | 123 | 56.5% | 100.0% |
| 2.5 | Temel motor | 283 | 160 | 123 | 56.5% | 100.0% |
| 2.5 | Nesine | 283 | 159 | 124 | 56.2% | 100.0% |
| 2.5 | İlk Motor | 158 | 85 | 73 | 53.8% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 158 | 96 | 62 | 60.8% | 100.0% |
| 2.5 & KG | Meta | 240 | 101 | 139 | 42.1% | 100.0% |
| 2.5 & KG | Temel motor | 240 | 101 | 139 | 42.1% | 100.0% |
| 2.5 & KG | Nesine | 240 | 100 | 140 | 41.7% | 100.0% |
| 2.5 & KG | İlk Motor | 155 | 68 | 87 | 43.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 155 | 75 | 80 | 48.4% | 100.0% |
| 2Y | Meta | 310 | 132 | 178 | 42.6% | 100.0% |
| 2Y | Temel motor | 310 | 132 | 178 | 42.6% | 100.0% |
| 2Y | Nesine | 310 | 134 | 176 | 43.2% | 100.0% |
| 2Y | İlk Motor | 161 | 70 | 91 | 43.5% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 161 | 66 | 95 | 41.0% | 100.0% |
| 2Y KG | Meta | 253 | 190 | 63 | 75.1% | 100.0% |
| 2Y KG | Temel motor | 253 | 190 | 63 | 75.1% | 100.0% |
| 2Y KG | Nesine | 253 | 190 | 63 | 75.1% | 100.0% |
| 2Y KG | İlk Motor | 142 | 104 | 38 | 73.2% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 142 | 104 | 38 | 73.2% | 100.0% |
| 3.5 | Meta | 236 | 149 | 87 | 63.1% | 100.0% |
| 3.5 | Temel motor | 236 | 149 | 87 | 63.1% | 100.0% |
| 3.5 | Nesine | 236 | 148 | 88 | 62.7% | 100.0% |
| 3.5 | İlk Motor | 149 | 87 | 62 | 58.4% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 149 | 90 | 59 | 60.4% | 100.0% |
| 4.5 | Meta | 88 | 62 | 26 | 70.5% | 100.0% |
| 4.5 | Temel motor | 88 | 62 | 26 | 70.5% | 100.0% |
| 4.5 | Nesine | 88 | 62 | 26 | 70.5% | 100.0% |
| 4.5 | İlk Motor | 54 | 36 | 18 | 66.7% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 54 | 36 | 18 | 66.7% | 100.0% |
| Dep 1.5 | Meta | 214 | 132 | 82 | 61.7% | 100.0% |
| Dep 1.5 | Temel motor | 214 | 132 | 82 | 61.7% | 100.0% |
| Dep 1.5 | Nesine | 214 | 127 | 87 | 59.3% | 100.0% |
| En Çok Gol Yarı | Meta | 236 | 106 | 130 | 44.9% | 100.0% |
| En Çok Gol Yarı | Temel motor | 236 | 106 | 130 | 44.9% | 100.0% |
| En Çok Gol Yarı | Nesine | 236 | 106 | 130 | 44.9% | 100.0% |
| Ev 1.5 | Meta | 250 | 156 | 94 | 62.4% | 100.0% |
| Ev 1.5 | Temel motor | 250 | 156 | 94 | 62.4% | 100.0% |
| Ev 1.5 | Nesine | 250 | 155 | 95 | 62.0% | 100.0% |
| Gol Aralığı | Meta | 242 | 99 | 143 | 40.9% | 100.0% |
| Gol Aralığı | Temel motor | 242 | 99 | 143 | 40.9% | 100.0% |
| Gol Aralığı | Nesine | 242 | 99 | 143 | 40.9% | 100.0% |
| Hnd(+1) | Meta | 172 | 108 | 64 | 62.8% | 100.0% |
| Hnd(+1) | Temel motor | 172 | 108 | 64 | 62.8% | 100.0% |
| Hnd(+1) | Nesine | 172 | 109 | 63 | 63.4% | 100.0% |
| Hnd(-1) | Meta | 227 | 124 | 103 | 54.6% | 100.0% |
| Hnd(-1) | Temel motor | 227 | 124 | 103 | 54.6% | 100.0% |
| Hnd(-1) | Nesine | 227 | 126 | 101 | 55.5% | 100.0% |
| KG | Meta | 298 | 180 | 118 | 60.4% | 100.0% |
| KG | Temel motor | 298 | 180 | 118 | 60.4% | 100.0% |
| KG | Nesine | 298 | 173 | 125 | 58.1% | 100.0% |
| KG | İlk Motor | 159 | 92 | 67 | 57.9% | 100.0% |
| KG | Temel motor (aynı maçlar) | 159 | 98 | 61 | 61.6% | 100.0% |
| MS | Meta | 303 | 146 | 157 | 48.2% | 100.0% |
| MS | Temel motor | 303 | 147 | 156 | 48.5% | 100.0% |
| MS | Nesine | 303 | 147 | 156 | 48.5% | 100.0% |
| MS | İlk Motor | 157 | 82 | 75 | 52.2% | 100.0% |
| MS | Temel motor (aynı maçlar) | 157 | 75 | 82 | 47.8% | 100.0% |
| MS | Pro | 65 | 34 | 31 | 52.3% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 65 | 34 | 31 | 52.3% | 100.0% |
| MS & 2.5 | Meta | 199 | 62 | 137 | 31.2% | 100.0% |
| MS & 2.5 | Temel motor | 199 | 62 | 137 | 31.2% | 100.0% |
| MS & 2.5 | Nesine | 199 | 63 | 136 | 31.7% | 100.0% |
| MS & 2.5 | İlk Motor | 143 | 44 | 99 | 30.8% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 143 | 43 | 100 | 30.1% | 100.0% |
| MS & KG | Meta | 240 | 67 | 173 | 27.9% | 100.0% |
| MS & KG | Temel motor | 240 | 67 | 173 | 27.9% | 100.0% |
| MS & KG | Nesine | 240 | 61 | 179 | 25.4% | 100.0% |
| İY | Meta | 160 | 71 | 89 | 44.4% | 100.0% |
| İY | Temel motor | 160 | 71 | 89 | 44.4% | 100.0% |
| İY | Nesine | 160 | 73 | 87 | 45.6% | 100.0% |
| İY | İlk Motor | 128 | 59 | 69 | 46.1% | 100.0% |
| İY | Temel motor (aynı maçlar) | 128 | 60 | 68 | 46.9% | 100.0% |
| İY 1.5 | Meta | 259 | 156 | 103 | 60.2% | 100.0% |
| İY 1.5 | Temel motor | 259 | 156 | 103 | 60.2% | 100.0% |
| İY 1.5 | Nesine | 259 | 157 | 102 | 60.6% | 100.0% |
| İY 1.5 | İlk Motor | 149 | 80 | 69 | 53.7% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 149 | 84 | 65 | 56.4% | 100.0% |
| İY KG | Meta | 165 | 126 | 39 | 76.4% | 100.0% |
| İY KG | Temel motor | 165 | 126 | 39 | 76.4% | 100.0% |
| İY KG | Nesine | 165 | 126 | 39 | 76.4% | 100.0% |
| İY KG | İlk Motor | 103 | 77 | 26 | 74.8% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 103 | 77 | 26 | 74.8% | 100.0% |
| İY/MS | Meta | 160 | 42 | 118 | 26.2% | 100.0% |
| İY/MS | Temel motor | 160 | 42 | 118 | 26.2% | 100.0% |
| İY/MS | Nesine | 160 | 42 | 118 | 26.2% | 100.0% |
| İY/MS | İlk Motor | 128 | 32 | 96 | 25.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 128 | 34 | 94 | 26.6% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
