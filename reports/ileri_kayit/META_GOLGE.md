# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7023 tekil maç-pazar kaydı · 5084 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 84 | meta | 0.4741 | 0.2972 | 0.0978 | — |
| 1.5 | deneysel | Hayır | 84 | motor | 0.4733 | 0.2967 | 0.1021 | — |
| 1.5 | deneysel | Hayır | 84 | nesine | 0.4518 | 0.2848 | 0.0898 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 308 | meta | 0.6957 | 0.5016 | 0.0659 | — |
| 2.5 | deneysel | Hayır | 308 | motor | 0.6957 | 0.5016 | 0.0660 | — |
| 2.5 | deneysel | Hayır | 308 | nesine | 0.7138 | 0.5150 | 0.0822 | — |
| 2.5 & KG | deneysel | Hayır | 195 | meta | 1.2243 | 0.6648 | 0.0235 | — |
| 2.5 & KG | deneysel | Hayır | 195 | motor | 1.2248 | 0.6649 | 0.0271 | — |
| 2.5 & KG | deneysel | Hayır | 195 | nesine | 1.2440 | 0.6721 | 0.0618 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 266 | meta | 1.0551 | 0.6351 | 0.0492 | — |
| 2Y | deneysel | Hayır | 266 | motor | 1.0553 | 0.6352 | 0.0488 | — |
| 2Y | deneysel | Hayır | 266 | nesine | 1.0616 | 0.6366 | 0.0466 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 223 | meta | 0.5727 | 0.3848 | 0.0364 | — |
| 2Y KG | deneysel | Hayır | 223 | motor | 0.5727 | 0.3849 | 0.0370 | — |
| 2Y KG | deneysel | Hayır | 223 | nesine | 0.5811 | 0.3891 | 0.0579 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 187 | meta | 0.6913 | 0.4972 | 0.0723 | — |
| 3.5 | deneysel | Hayır | 187 | motor | 0.6911 | 0.4970 | 0.0719 | — |
| 3.5 | deneysel | Hayır | 187 | nesine | 0.7218 | 0.5202 | 0.1262 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 12 | meta | 0.6520 | 0.4536 | 0.1196 | — |
| 4.5 | deneysel | Hayır | 12 | motor | 0.6531 | 0.4543 | 0.1184 | — |
| 4.5 | deneysel | Hayır | 12 | nesine | 0.7382 | 0.5004 | 0.1475 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 171 | meta | 0.6555 | 0.4638 | 0.0167 | — |
| Dep 1.5 | deneysel | Hayır | 171 | motor | 0.6555 | 0.4638 | 0.0237 | — |
| Dep 1.5 | deneysel | Hayır | 171 | nesine | 0.6625 | 0.4703 | 0.0773 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 192 | meta | 1.0637 | 0.6414 | 0.0208 | — |
| En Çok Gol Yarı | deneysel | Hayır | 192 | motor | 1.0637 | 0.6414 | 0.0209 | — |
| En Çok Gol Yarı | deneysel | Hayır | 192 | nesine | 1.0654 | 0.6418 | 0.0020 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 216 | meta | 0.6619 | 0.4698 | 0.0633 | — |
| Ev 1.5 | deneysel | Hayır | 216 | motor | 0.6619 | 0.4697 | 0.0633 | — |
| Ev 1.5 | deneysel | Hayır | 216 | nesine | 0.6628 | 0.4707 | 0.0372 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 196 | meta | 1.2303 | 0.6830 | 0.0423 | — |
| Gol Aralığı | deneysel | Hayır | 196 | motor | 1.2303 | 0.6831 | 0.0436 | — |
| Gol Aralığı | deneysel | Hayır | 196 | nesine | 1.2374 | 0.6869 | 0.0710 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 134 | meta | 0.9281 | 0.5425 | 0.0606 | — |
| Hnd(+1) | deneysel | Hayır | 134 | motor | 0.9283 | 0.5425 | 0.0614 | — |
| Hnd(+1) | deneysel | Hayır | 134 | nesine | 0.9639 | 0.5590 | 0.1008 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 173 | meta | 0.9931 | 0.5886 | 0.0559 | — |
| Hnd(-1) | deneysel | Hayır | 173 | motor | 0.9932 | 0.5886 | 0.0558 | — |
| Hnd(-1) | deneysel | Hayır | 173 | nesine | 1.0175 | 0.5989 | 0.0596 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 248 | meta | 0.6723 | 0.4795 | 0.0199 | — |
| KG | deneysel | Hayır | 248 | motor | 0.6723 | 0.4795 | 0.0197 | — |
| KG | deneysel | Hayır | 248 | nesine | 0.6784 | 0.4850 | 0.0351 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 257 | meta | 0.9988 | 0.6003 | 0.0280 | — |
| MS | deneysel | Hayır | 257 | motor | 0.9986 | 0.6002 | 0.0296 | — |
| MS | deneysel | Hayır | 257 | nesine | 1.0107 | 0.6074 | 0.0719 | — |
| MS | deneysel | Evet | 72 | meta | 1.0044 | 0.6008 | 0.0650 | — |
| MS | deneysel | Evet | 72 | motor | 1.0065 | 0.6026 | 0.1273 | — |
| MS | deneysel | Evet | 72 | nesine | 1.0064 | 0.6013 | 0.1101 | — |
| MS | deneysel | Evet | 72 | pro | 1.0092 | 0.6048 | 0.0854 | — |
| MS & 2.5 | deneysel | Hayır | 130 | meta | 1.6405 | 0.7741 | 0.0523 | — |
| MS & 2.5 | deneysel | Hayır | 130 | motor | 1.6405 | 0.7740 | 0.0658 | — |
| MS & 2.5 | deneysel | Hayır | 130 | nesine | 1.6435 | 0.7737 | 0.0327 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 195 | meta | 1.6207 | 0.7833 | 0.0300 | — |
| MS & KG | deneysel | Hayır | 195 | motor | 1.6203 | 0.7833 | 0.0329 | — |
| MS & KG | deneysel | Hayır | 195 | nesine | 1.6256 | 0.7855 | 0.0506 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 175 | meta | 1.0335 | 0.6270 | 0.0439 | — |
| İY | deneysel | Hayır | 175 | motor | 1.0334 | 0.6269 | 0.0417 | — |
| İY | deneysel | Hayır | 175 | nesine | 1.0314 | 0.6267 | 0.0192 | — |
| İY 1.5 | deneysel | Hayır | 226 | meta | 0.6817 | 0.4883 | 0.0739 | — |
| İY 1.5 | deneysel | Hayır | 226 | motor | 0.6816 | 0.4882 | 0.0773 | — |
| İY 1.5 | deneysel | Hayır | 226 | nesine | 0.6965 | 0.5003 | 0.0791 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 98 | meta | 0.6039 | 0.4106 | 0.0598 | — |
| İY KG | deneysel | Hayır | 98 | motor | 0.6037 | 0.4104 | 0.0587 | — |
| İY KG | deneysel | Hayır | 98 | nesine | 0.6852 | 0.4508 | 0.1766 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 175 | meta | 2.0297 | 0.8466 | 0.0679 | — |
| İY/MS | deneysel | Hayır | 175 | motor | 2.0303 | 0.8466 | 0.0676 | — |
| İY/MS | deneysel | Hayır | 175 | nesine | 2.0540 | 0.8526 | 0.0825 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 90 | 0.5742 | 0.5465 | 0.3808 | 0.3615 |
| 2.5 | 173 | 0.7271 | 0.6802 | 0.5256 | 0.4862 |
| 2.5 & KG | 170 | 1.2582 | 1.1937 | 0.6795 | 0.6501 |
| 2Y | 177 | 1.0766 | 1.0619 | 0.6548 | 0.6442 |
| 2Y KG | 157 | 0.5811 | 0.5738 | 0.3917 | 0.3859 |
| 3.5 | 164 | 0.7079 | 0.6695 | 0.5067 | 0.4771 |
| 4.5 | 64 | 0.7054 | 0.6616 | 0.4890 | 0.4621 |
| KG | 174 | 0.6818 | 0.6604 | 0.4882 | 0.4679 |
| MS | 173 | 1.0355 | 1.0088 | 0.6240 | 0.6070 |
| MS & 2.5 | 158 | 1.6794 | 1.6301 | 0.7962 | 0.7761 |
| İY | 143 | 1.0578 | 1.0395 | 0.6422 | 0.6291 |
| İY 1.5 | 164 | 0.7009 | 0.6829 | 0.5044 | 0.4900 |
| İY KG | 116 | 0.5839 | 0.5753 | 0.3924 | 0.3850 |
| İY/MS | 143 | 2.0541 | 2.0233 | 0.8590 | 0.8433 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 90/142 | 67/90 | 68/90 | 68/90 | 0.5742 / 0.5465 / 0.5708 | 0.3808 / 0.3615 / 0.3754 |
| 2.5 | 173/308 | 96/173 | 107/173 | 108/173 | 0.7271 / 0.6802 / 0.6897 | 0.5256 / 0.4862 / 0.4927 |
| 2.5 & KG | 170/262 | 76/170 | 83/170 | 82/170 | 1.2582 / 1.1937 / 1.2044 | 0.6795 / 0.6501 / 0.6530 |
| 2Y | 177/337 | 79/177 | 75/177 | 75/177 | 1.0766 / 1.0619 / 1.0636 | 0.6548 / 0.6442 / 0.6451 |
| 2Y KG | 157/277 | 116/157 | 115/157 | 115/157 | 0.5811 / 0.5738 / 0.5753 | 0.3917 / 0.3859 / 0.3862 |
| 3.5 | 164/259 | 96/164 | 99/164 | 99/164 | 0.7079 / 0.6695 / 0.6840 | 0.5067 / 0.4771 / 0.4895 |
| 4.5 | 64/99 | 42/64 | 43/64 | 43/64 | 0.7054 / 0.6616 / 0.7600 | 0.4890 / 0.4621 / 0.5121 |
| Dep 1.5 | 0/233 | — | — | — | — | — |
| En Çok Gol Yarı | 0/258 | — | — | — | — | — |
| Ev 1.5 | 0/270 | — | — | — | — | — |
| Gol Aralığı | 0/264 | — | — | — | — | — |
| Hnd(+1) | 0/187 | — | — | — | — | — |
| Hnd(-1) | 0/246 | — | — | — | — | — |
| KG | 174/324 | 102/174 | 108/174 | 107/174 | 0.6818 / 0.6604 / 0.6594 | 0.4882 / 0.4679 / 0.4673 |
| MS | 173/329 | 91/173 | 85/173 | 85/173 | 1.0355 / 1.0088 / 1.0104 | 0.6240 / 0.6070 / 0.6086 |
| MS & 2.5 | 158/216 | 53/158 | 51/158 | 52/158 | 1.6794 / 1.6301 / 1.6321 | 0.7962 / 0.7761 / 0.7778 |
| MS & KG | 0/262 | — | — | — | — | — |
| İY | 143/175 | 62/143 | 65/143 | 66/143 | 1.0578 / 1.0395 / 1.0372 | 0.6422 / 0.6291 / 0.6280 |
| İY 1.5 | 164/281 | 89/164 | 94/164 | 95/164 | 0.7009 / 0.6829 / 0.6960 | 0.5044 / 0.4900 / 0.5015 |
| İY KG | 116/180 | 87/116 | 87/116 | 87/116 | 0.5839 / 0.5753 / 0.6396 | 0.3924 / 0.3850 / 0.4153 |
| İY/MS | 143/175 | 35/143 | 38/143 | 38/143 | 2.0541 / 2.0233 / 2.0469 | 0.8590 / 0.8433 / 0.8476 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 90 | 67/90 | 68/90 | 68/90 |
| 2.5 | 173 | 96/173 | 107/173 | 108/173 |
| 2.5 & KG | 170 | 76/170 | 83/170 | 82/170 |
| 2Y | 177 | 79/177 | 75/177 | 75/177 |
| 2Y KG | 157 | 116/157 | 115/157 | 115/157 |
| 3.5 | 164 | 96/164 | 99/164 | 99/164 |
| 4.5 | 64 | 42/64 | 43/64 | 43/64 |
| KG | 174 | 102/174 | 108/174 | 107/174 |
| MS | 173 | 91/173 | 85/173 | 85/173 |
| MS & 2.5 | 158 | 53/158 | 51/158 | 52/158 |
| İY | 143 | 62/143 | 65/143 | 66/143 |
| İY 1.5 | 164 | 89/164 | 94/164 | 95/164 |
| İY KG | 116 | 87/116 | 87/116 | 87/116 |
| İY/MS | 143 | 35/143 | 38/143 | 38/143 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 77 | 84.4% | 0.0932 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6034 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 50 | 60.0% | 0.1086 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 18 | 66.7% | 0.0246 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 153 | 52.9% | 0.0585 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 87 | 60.9% | 0.0838 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 26 | 50.0% | 0.0758 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 88 | 47.7% | 0.0411 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 80 | 40.0% | 0.0143 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 9 | 55.6% | 0.2415 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 18 | 72.2% | 0.2069 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 58 | 58.6% | 0.0810 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 116 | 38.8% | 0.0294 |
| 2Y | deneysel | Hayır | 2.2–3 | 61 | 31.1% | 0.0565 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 188 | 76.6% | 0.0452 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 20 | 60.0% | 0.0564 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 15 | 53.3% | 0.0804 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 77 | 61.0% | 0.1189 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 29 | 69.0% | 0.0271 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 53 | 45.3% | 0.1561 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 28 | 64.3% | 0.1116 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 12 | 66.7% | 0.1196 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 56 | 75.0% | 0.0443 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 26 | 61.5% | 0.0341 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 59 | 49.2% | 0.0946 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 30 | 63.3% | 0.1147 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 58 | 53.4% | 0.0719 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 134 | 44.0% | 0.0103 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 42 | 71.4% | 0.0206 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 21 | 52.4% | 0.1251 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 91 | 65.9% | 0.1475 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 62 | 48.4% | 0.0423 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 107 | 40.2% | 0.0673 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 84 | 42.9% | 0.0156 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 5 | 20.0% | 0.1584 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 57 | 66.7% | 0.1043 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 19 | 63.2% | 0.0611 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 30 | 56.7% | 0.0634 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 19 | 57.9% | 0.1128 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.2397 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 29 | 65.5% | 0.1556 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 18 | 77.8% | 0.1439 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 47 | 55.3% | 0.0158 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 55 | 41.8% | 0.1025 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 24 | 50.0% | 0.1507 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 21 | 61.9% | 0.1416 |
| KG | deneysel | Hayır | 1.25–1.3 | 19 | 68.4% | 0.0513 |
| KG | deneysel | Hayır | 1.3–1.5 | 129 | 56.6% | 0.0404 |
| KG | deneysel | Hayır | 1.5–1.8 | 79 | 62.0% | 0.0920 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 34 | 73.5% | 0.0197 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 51 | 54.9% | 0.0387 |
| MS | deneysel | Hayır | 1.5–1.8 | 73 | 52.1% | 0.0485 |
| MS | deneysel | Hayır | 1.8–2.2 | 78 | 35.9% | 0.0589 |
| MS | deneysel | Hayır | 2.2–3 | 12 | 25.0% | 0.1116 |
| MS | deneysel | Evet | 1–1.25 | 7 | 71.4% | 0.2456 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 5 | 60.0% | 0.2716 |
| MS | deneysel | Evet | 1.5–1.8 | 21 | 47.6% | 0.0965 |
| MS | deneysel | Evet | 1.8–2.2 | 29 | 48.3% | 0.0626 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.0238 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 23 | 52.2% | 0.1141 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 60 | 33.3% | 0.0974 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 33 | 21.2% | 0.0289 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.5406 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0203 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 16 | 31.2% | 0.1636 |
| MS & KG | deneysel | Hayır | 2.2–3 | 81 | 25.9% | 0.0480 |
| MS & KG | deneysel | Hayır | 3–5 | 90 | 25.6% | 0.0235 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 34 | 52.9% | 0.1198 |
| İY | deneysel | Hayır | 1.8–2.2 | 123 | 39.0% | 0.0228 |
| İY | deneysel | Hayır | 2.2–3 | 13 | 46.2% | 0.0907 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 47 | 61.7% | 0.0740 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 28 | 53.6% | 0.1208 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 115 | 59.1% | 0.0417 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 36 | 66.7% | 0.1403 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 98 | 72.4% | 0.0598 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 17 | 47.1% | 0.1625 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 29 | 24.1% | 0.1425 |
| İY/MS | deneysel | Hayır | 2.2–3 | 75 | 28.0% | 0.0520 |
| İY/MS | deneysel | Hayır | 3–5 | 51 | 17.6% | 0.0858 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 142 | 107 | 35 | 75.4% | 100.0% |
| 1.5 | Temel motor | 142 | 107 | 35 | 75.4% | 100.0% |
| 1.5 | Nesine | 142 | 107 | 35 | 75.4% | 100.0% |
| 1.5 | İlk Motor | 90 | 67 | 23 | 74.4% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 90 | 68 | 22 | 75.6% | 100.0% |
| 2.5 | Meta | 308 | 176 | 132 | 57.1% | 100.0% |
| 2.5 | Temel motor | 308 | 176 | 132 | 57.1% | 100.0% |
| 2.5 | Nesine | 308 | 176 | 132 | 57.1% | 100.0% |
| 2.5 | İlk Motor | 173 | 96 | 77 | 55.5% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 173 | 107 | 66 | 61.8% | 100.0% |
| 2.5 & KG | Meta | 262 | 113 | 149 | 43.1% | 100.0% |
| 2.5 & KG | Temel motor | 262 | 113 | 149 | 43.1% | 100.0% |
| 2.5 & KG | Nesine | 262 | 112 | 150 | 42.7% | 100.0% |
| 2.5 & KG | İlk Motor | 170 | 76 | 94 | 44.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 170 | 83 | 87 | 48.8% | 100.0% |
| 2Y | Meta | 337 | 150 | 187 | 44.5% | 100.0% |
| 2Y | Temel motor | 337 | 150 | 187 | 44.5% | 100.0% |
| 2Y | Nesine | 337 | 152 | 185 | 45.1% | 100.0% |
| 2Y | İlk Motor | 177 | 79 | 98 | 44.6% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 177 | 75 | 102 | 42.4% | 100.0% |
| 2Y KG | Meta | 277 | 206 | 71 | 74.4% | 100.0% |
| 2Y KG | Temel motor | 277 | 206 | 71 | 74.4% | 100.0% |
| 2Y KG | Nesine | 277 | 206 | 71 | 74.4% | 100.0% |
| 2Y KG | İlk Motor | 157 | 116 | 41 | 73.9% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 157 | 115 | 42 | 73.2% | 100.0% |
| 3.5 | Meta | 259 | 163 | 96 | 62.9% | 100.0% |
| 3.5 | Temel motor | 259 | 163 | 96 | 62.9% | 100.0% |
| 3.5 | Nesine | 259 | 162 | 97 | 62.5% | 100.0% |
| 3.5 | İlk Motor | 164 | 96 | 68 | 58.5% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 164 | 99 | 65 | 60.4% | 100.0% |
| 4.5 | Meta | 99 | 69 | 30 | 69.7% | 100.0% |
| 4.5 | Temel motor | 99 | 69 | 30 | 69.7% | 100.0% |
| 4.5 | Nesine | 99 | 69 | 30 | 69.7% | 100.0% |
| 4.5 | İlk Motor | 64 | 42 | 22 | 65.6% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 64 | 43 | 21 | 67.2% | 100.0% |
| Dep 1.5 | Meta | 233 | 145 | 88 | 62.2% | 100.0% |
| Dep 1.5 | Temel motor | 233 | 145 | 88 | 62.2% | 100.0% |
| Dep 1.5 | Nesine | 233 | 140 | 93 | 60.1% | 100.0% |
| En Çok Gol Yarı | Meta | 258 | 119 | 139 | 46.1% | 100.0% |
| En Çok Gol Yarı | Temel motor | 258 | 119 | 139 | 46.1% | 100.0% |
| En Çok Gol Yarı | Nesine | 258 | 119 | 139 | 46.1% | 100.0% |
| Ev 1.5 | Meta | 270 | 169 | 101 | 62.6% | 100.0% |
| Ev 1.5 | Temel motor | 270 | 169 | 101 | 62.6% | 100.0% |
| Ev 1.5 | Nesine | 270 | 167 | 103 | 61.9% | 100.0% |
| Gol Aralığı | Meta | 264 | 109 | 155 | 41.3% | 100.0% |
| Gol Aralığı | Temel motor | 264 | 109 | 155 | 41.3% | 100.0% |
| Gol Aralığı | Nesine | 264 | 109 | 155 | 41.3% | 100.0% |
| Hnd(+1) | Meta | 187 | 115 | 72 | 61.5% | 100.0% |
| Hnd(+1) | Temel motor | 187 | 115 | 72 | 61.5% | 100.0% |
| Hnd(+1) | Nesine | 187 | 116 | 71 | 62.0% | 100.0% |
| Hnd(-1) | Meta | 246 | 135 | 111 | 54.9% | 100.0% |
| Hnd(-1) | Temel motor | 246 | 135 | 111 | 54.9% | 100.0% |
| Hnd(-1) | Nesine | 246 | 137 | 109 | 55.7% | 100.0% |
| KG | Meta | 324 | 194 | 130 | 59.9% | 100.0% |
| KG | Temel motor | 324 | 194 | 130 | 59.9% | 100.0% |
| KG | Nesine | 324 | 188 | 136 | 58.0% | 100.0% |
| KG | İlk Motor | 174 | 102 | 72 | 58.6% | 100.0% |
| KG | Temel motor (aynı maçlar) | 174 | 108 | 66 | 62.1% | 100.0% |
| MS | Meta | 329 | 164 | 165 | 49.8% | 100.0% |
| MS | Temel motor | 329 | 165 | 164 | 50.2% | 100.0% |
| MS | Nesine | 329 | 165 | 164 | 50.2% | 100.0% |
| MS | İlk Motor | 173 | 91 | 82 | 52.6% | 100.0% |
| MS | Temel motor (aynı maçlar) | 173 | 85 | 88 | 49.1% | 100.0% |
| MS | Pro | 72 | 39 | 33 | 54.2% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 72 | 38 | 34 | 52.8% | 100.0% |
| MS & 2.5 | Meta | 216 | 71 | 145 | 32.9% | 100.0% |
| MS & 2.5 | Temel motor | 216 | 71 | 145 | 32.9% | 100.0% |
| MS & 2.5 | Nesine | 216 | 72 | 144 | 33.3% | 100.0% |
| MS & 2.5 | İlk Motor | 158 | 53 | 105 | 33.5% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 158 | 51 | 107 | 32.3% | 100.0% |
| MS & KG | Meta | 262 | 75 | 187 | 28.6% | 100.0% |
| MS & KG | Temel motor | 262 | 75 | 187 | 28.6% | 100.0% |
| MS & KG | Nesine | 262 | 68 | 194 | 26.0% | 100.0% |
| İY | Meta | 175 | 76 | 99 | 43.4% | 100.0% |
| İY | Temel motor | 175 | 76 | 99 | 43.4% | 100.0% |
| İY | Nesine | 175 | 78 | 97 | 44.6% | 100.0% |
| İY | İlk Motor | 143 | 62 | 81 | 43.4% | 100.0% |
| İY | Temel motor (aynı maçlar) | 143 | 65 | 78 | 45.5% | 100.0% |
| İY 1.5 | Meta | 281 | 173 | 108 | 61.6% | 100.0% |
| İY 1.5 | Temel motor | 281 | 173 | 108 | 61.6% | 100.0% |
| İY 1.5 | Nesine | 281 | 174 | 107 | 61.9% | 100.0% |
| İY 1.5 | İlk Motor | 164 | 89 | 75 | 54.3% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 164 | 94 | 70 | 57.3% | 100.0% |
| İY KG | Meta | 180 | 138 | 42 | 76.7% | 100.0% |
| İY KG | Temel motor | 180 | 138 | 42 | 76.7% | 100.0% |
| İY KG | Nesine | 180 | 138 | 42 | 76.7% | 100.0% |
| İY KG | İlk Motor | 116 | 87 | 29 | 75.0% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 116 | 87 | 29 | 75.0% | 100.0% |
| İY/MS | Meta | 175 | 46 | 129 | 26.3% | 100.0% |
| İY/MS | Temel motor | 175 | 46 | 129 | 26.3% | 100.0% |
| İY/MS | Nesine | 175 | 46 | 129 | 26.3% | 100.0% |
| İY/MS | İlk Motor | 143 | 35 | 108 | 24.5% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 143 | 38 | 105 | 26.6% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
