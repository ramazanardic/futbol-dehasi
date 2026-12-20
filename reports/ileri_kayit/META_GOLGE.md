# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7086 tekil maç-pazar kaydı · 5895 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 110 | meta | 0.5189 | 0.3381 | 0.0710 | — |
| 1.5 | deneysel | Hayır | 110 | motor | 0.5183 | 0.3377 | 0.0754 | — |
| 1.5 | deneysel | Hayır | 110 | nesine | 0.5187 | 0.3395 | 0.0749 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 354 | meta | 0.6865 | 0.4922 | 0.0574 | — |
| 2.5 | deneysel | Hayır | 354 | motor | 0.6865 | 0.4922 | 0.0575 | — |
| 2.5 | deneysel | Hayır | 354 | nesine | 0.7017 | 0.5023 | 0.0689 | — |
| 2.5 & KG | deneysel | Hayır | 241 | meta | 1.1867 | 0.6462 | 0.0417 | — |
| 2.5 & KG | deneysel | Hayır | 241 | motor | 1.1866 | 0.6460 | 0.0450 | — |
| 2.5 & KG | deneysel | Hayır | 241 | nesine | 1.1959 | 0.6485 | 0.0214 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 315 | meta | 1.0483 | 0.6301 | 0.0376 | — |
| 2Y | deneysel | Hayır | 315 | motor | 1.0484 | 0.6301 | 0.0372 | — |
| 2Y | deneysel | Hayır | 315 | nesine | 1.0547 | 0.6314 | 0.0366 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 266 | meta | 0.5853 | 0.3971 | 0.0207 | — |
| 2Y KG | deneysel | Hayır | 266 | motor | 0.5852 | 0.3971 | 0.0208 | — |
| 2Y KG | deneysel | Hayır | 266 | nesine | 0.5976 | 0.4054 | 0.0776 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 231 | meta | 0.6774 | 0.4850 | 0.0750 | — |
| 3.5 | deneysel | Hayır | 231 | motor | 0.6772 | 0.4848 | 0.0748 | — |
| 3.5 | deneysel | Hayır | 231 | nesine | 0.7008 | 0.5038 | 0.1245 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 29 | meta | 0.7077 | 0.5072 | 0.1658 | — |
| 4.5 | deneysel | Hayır | 29 | motor | 0.7092 | 0.5083 | 0.1675 | — |
| 4.5 | deneysel | Hayır | 29 | nesine | 0.8026 | 0.5654 | 0.2703 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 208 | meta | 0.6543 | 0.4625 | 0.0226 | — |
| Dep 1.5 | deneysel | Hayır | 208 | motor | 0.6543 | 0.4625 | 0.0284 | — |
| Dep 1.5 | deneysel | Hayır | 208 | nesine | 0.6648 | 0.4710 | 0.0776 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 237 | meta | 1.0530 | 0.6341 | 0.0420 | — |
| En Çok Gol Yarı | deneysel | Hayır | 237 | motor | 1.0530 | 0.6341 | 0.0421 | — |
| En Çok Gol Yarı | deneysel | Hayır | 237 | nesine | 1.0524 | 0.6330 | 0.0196 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 257 | meta | 0.6480 | 0.4566 | 0.0598 | — |
| Ev 1.5 | deneysel | Hayır | 257 | motor | 0.6480 | 0.4565 | 0.0598 | — |
| Ev 1.5 | deneysel | Hayır | 257 | nesine | 0.6443 | 0.4538 | 0.0201 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 242 | meta | 1.2281 | 0.6834 | 0.0537 | — |
| Gol Aralığı | deneysel | Hayır | 242 | motor | 1.2280 | 0.6834 | 0.0551 | — |
| Gol Aralığı | deneysel | Hayır | 242 | nesine | 1.2323 | 0.6866 | 0.0787 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 160 | meta | 0.9142 | 0.5322 | 0.0506 | — |
| Hnd(+1) | deneysel | Hayır | 160 | motor | 0.9143 | 0.5323 | 0.0579 | — |
| Hnd(+1) | deneysel | Hayır | 160 | nesine | 0.9443 | 0.5460 | 0.0873 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 210 | meta | 0.9910 | 0.5880 | 0.0503 | — |
| Hnd(-1) | deneysel | Hayır | 210 | motor | 0.9911 | 0.5880 | 0.0504 | — |
| Hnd(-1) | deneysel | Hayır | 210 | nesine | 1.0161 | 0.6001 | 0.0739 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 294 | meta | 0.6675 | 0.4747 | 0.0371 | — |
| KG | deneysel | Hayır | 294 | motor | 0.6675 | 0.4747 | 0.0369 | — |
| KG | deneysel | Hayır | 294 | nesine | 0.6696 | 0.4765 | 0.0303 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 282 | meta | 0.9927 | 0.5961 | 0.0411 | — |
| MS | deneysel | Hayır | 282 | motor | 0.9924 | 0.5960 | 0.0416 | — |
| MS | deneysel | Hayır | 282 | nesine | 1.0036 | 0.6028 | 0.0847 | — |
| MS | deneysel | Evet | 93 | meta | 0.9831 | 0.5849 | 0.0928 | — |
| MS | deneysel | Evet | 93 | motor | 0.9818 | 0.5842 | 0.1160 | — |
| MS | deneysel | Evet | 93 | nesine | 0.9780 | 0.5807 | 0.0974 | — |
| MS | deneysel | Evet | 93 | pro | 1.0001 | 0.5978 | 0.0681 | — |
| MS & 2.5 | deneysel | Hayır | 169 | meta | 1.5961 | 0.7564 | 0.0672 | — |
| MS & 2.5 | deneysel | Hayır | 169 | motor | 1.5958 | 0.7563 | 0.0774 | — |
| MS & 2.5 | deneysel | Hayır | 169 | nesine | 1.5980 | 0.7554 | 0.0530 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 241 | meta | 1.6061 | 0.7738 | 0.0371 | — |
| MS & KG | deneysel | Hayır | 241 | motor | 1.6059 | 0.7738 | 0.0394 | — |
| MS & KG | deneysel | Hayır | 241 | nesine | 1.6094 | 0.7743 | 0.0337 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 209 | meta | 1.0227 | 0.6195 | 0.0457 | — |
| İY | deneysel | Hayır | 209 | motor | 1.0225 | 0.6194 | 0.0458 | — |
| İY | deneysel | Hayır | 209 | nesine | 1.0178 | 0.6174 | 0.0236 | — |
| İY 1.5 | deneysel | Hayır | 268 | meta | 0.6724 | 0.4796 | 0.0568 | — |
| İY 1.5 | deneysel | Hayır | 268 | motor | 0.6723 | 0.4795 | 0.0597 | — |
| İY 1.5 | deneysel | Hayır | 268 | nesine | 0.6831 | 0.4885 | 0.0615 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 119 | meta | 0.5833 | 0.3926 | 0.0484 | — |
| İY KG | deneysel | Hayır | 119 | motor | 0.5832 | 0.3925 | 0.0476 | — |
| İY KG | deneysel | Hayır | 119 | nesine | 0.6480 | 0.4246 | 0.1511 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 209 | meta | 1.9691 | 0.8273 | 0.0455 | — |
| İY/MS | deneysel | Hayır | 209 | motor | 1.9691 | 0.8271 | 0.0478 | — |
| İY/MS | deneysel | Hayır | 209 | nesine | 1.9860 | 0.8305 | 0.0622 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 106 | 0.6142 | 0.5766 | 0.4145 | 0.3890 |
| 2.5 | 207 | 0.7267 | 0.6723 | 0.5236 | 0.4778 |
| 2.5 & KG | 204 | 1.2423 | 1.1757 | 0.6730 | 0.6411 |
| 2Y | 212 | 1.0515 | 1.0416 | 0.6395 | 0.6302 |
| 2Y KG | 190 | 0.5869 | 0.5783 | 0.3978 | 0.3910 |
| 3.5 | 198 | 0.6969 | 0.6561 | 0.4976 | 0.4652 |
| 4.5 | 80 | 0.7184 | 0.6711 | 0.5038 | 0.4718 |
| KG | 208 | 0.6769 | 0.6574 | 0.4833 | 0.4649 |
| MS | 206 | 1.0175 | 0.9860 | 0.6117 | 0.5907 |
| MS & 2.5 | 190 | 1.6498 | 1.5893 | 0.7838 | 0.7588 |
| İY | 174 | 1.0461 | 1.0286 | 0.6351 | 0.6219 |
| İY 1.5 | 198 | 0.6983 | 0.6711 | 0.5024 | 0.4788 |
| İY KG | 137 | 0.5752 | 0.5618 | 0.3841 | 0.3733 |
| İY/MS | 174 | 1.9920 | 1.9587 | 0.8375 | 0.8221 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 106/168 | 76/106 | 77/106 | 77/106 | 0.6142 / 0.5766 / 0.6163 | 0.4145 / 0.3890 / 0.4124 |
| 2.5 | 207/354 | 115/207 | 132/207 | 133/207 | 0.7267 / 0.6723 / 0.6806 | 0.5236 / 0.4778 / 0.4817 |
| 2.5 & KG | 204/308 | 94/204 | 104/204 | 103/204 | 1.2423 / 1.1757 / 1.1808 | 0.6730 / 0.6411 / 0.6412 |
| 2Y | 212/386 | 101/212 | 97/212 | 97/212 | 1.0515 / 1.0416 / 1.0415 | 0.6395 / 0.6302 / 0.6298 |
| 2Y KG | 190/320 | 138/190 | 137/190 | 137/190 | 0.5869 / 0.5783 / 0.5787 | 0.3978 / 0.3910 / 0.3924 |
| 3.5 | 198/303 | 118/198 | 120/198 | 120/198 | 0.6969 / 0.6561 / 0.6647 | 0.4976 / 0.4652 / 0.4738 |
| 4.5 | 80/116 | 51/80 | 53/80 | 53/80 | 0.7184 / 0.6711 / 0.7657 | 0.5038 / 0.4718 / 0.5221 |
| Dep 1.5 | 0/270 | — | — | — | — | — |
| En Çok Gol Yarı | 0/303 | — | — | — | — | — |
| Ev 1.5 | 0/311 | — | — | — | — | — |
| Gol Aralığı | 0/310 | — | — | — | — | — |
| Hnd(+1) | 0/213 | — | — | — | — | — |
| Hnd(-1) | 0/283 | — | — | — | — | — |
| KG | 208/370 | 125/208 | 132/208 | 132/208 | 0.6769 / 0.6574 / 0.6532 | 0.4833 / 0.4649 / 0.4611 |
| MS | 206/375 | 110/206 | 105/206 | 105/206 | 1.0175 / 0.9860 / 0.9847 | 0.6117 / 0.5907 / 0.5905 |
| MS & 2.5 | 190/255 | 66/190 | 65/190 | 66/190 | 1.6498 / 1.5893 / 1.5886 | 0.7838 / 0.7588 / 0.7591 |
| MS & KG | 0/308 | — | — | — | — | — |
| İY | 174/209 | 77/174 | 81/174 | 81/174 | 1.0461 / 1.0286 / 1.0237 | 0.6351 / 0.6219 / 0.6192 |
| İY 1.5 | 198/323 | 108/198 | 116/198 | 117/198 | 0.6983 / 0.6711 / 0.6791 | 0.5024 / 0.4788 / 0.4861 |
| İY KG | 137/201 | 104/137 | 104/137 | 104/137 | 0.5752 / 0.5618 / 0.6142 | 0.3841 / 0.3733 / 0.3980 |
| İY/MS | 174/209 | 48/174 | 52/174 | 52/174 | 1.9920 / 1.9587 / 1.9746 | 0.8375 / 0.8221 / 0.8234 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 106 | 76/106 | 77/106 | 77/106 |
| 2.5 | 207 | 115/207 | 132/207 | 133/207 |
| 2.5 & KG | 204 | 94/204 | 104/204 | 103/204 |
| 2Y | 212 | 101/212 | 97/212 | 97/212 |
| 2Y KG | 190 | 138/190 | 137/190 | 137/190 |
| 3.5 | 198 | 118/198 | 120/198 | 120/198 |
| 4.5 | 80 | 51/80 | 53/80 | 53/80 |
| KG | 208 | 125/208 | 132/208 | 132/208 |
| MS | 206 | 110/206 | 105/206 | 105/206 |
| MS & 2.5 | 190 | 66/190 | 65/190 | 66/190 |
| İY | 174 | 77/174 | 81/174 | 81/174 |
| İY 1.5 | 198 | 108/198 | 116/198 | 117/198 |
| İY KG | 137 | 104/137 | 104/137 | 104/137 |
| İY/MS | 174 | 48/174 | 52/174 | 52/174 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 101 | 80.2% | 0.0549 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1075 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 61 | 62.3% | 0.0891 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 20 | 70.0% | 0.0561 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 170 | 56.5% | 0.0502 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 103 | 60.2% | 0.0758 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 31 | 51.6% | 0.0588 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 105 | 52.4% | 0.0376 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 104 | 46.2% | 0.0473 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1540 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2713 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 23 | 65.2% | 0.1490 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 64 | 59.4% | 0.0883 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 139 | 42.4% | 0.0214 |
| 2Y | deneysel | Hayır | 2.2–3 | 73 | 34.2% | 0.0258 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 224 | 75.0% | 0.0274 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 23 | 52.2% | 0.1366 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0660 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 101 | 64.4% | 0.0920 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 32 | 68.8% | 0.0246 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 62 | 43.5% | 0.1719 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 36 | 58.3% | 0.0510 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 28 | 60.7% | 0.1562 |
| 4.5 | deneysel | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4334 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 75 | 74.7% | 0.0362 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 29 | 58.6% | 0.0636 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 71 | 50.7% | 0.0781 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 33 | 60.6% | 0.0870 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 66 | 54.5% | 0.0826 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 171 | 46.8% | 0.0263 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 50 | 74.0% | 0.0296 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 63.0% | 0.0201 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 108 | 64.8% | 0.1036 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 72 | 55.6% | 0.0299 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 134 | 41.0% | 0.0591 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 102 | 39.2% | 0.0385 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 6 | 16.7% | 0.1910 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 68 | 69.1% | 0.0790 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 21 | 66.7% | 0.0895 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 38 | 55.3% | 0.0215 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 23 | 52.2% | 0.0530 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 10 | 40.0% | 0.1763 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 36 | 69.4% | 0.0974 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 20 | 75.0% | 0.1176 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 59 | 54.2% | 0.0275 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 68 | 41.2% | 0.0621 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 27 | 44.4% | 0.1185 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 24 | 62.5% | 0.1513 |
| KG | deneysel | Hayır | 1.25–1.3 | 21 | 66.7% | 0.0313 |
| KG | deneysel | Hayır | 1.3–1.5 | 148 | 60.1% | 0.0333 |
| KG | deneysel | Hayır | 1.5–1.8 | 101 | 61.4% | 0.0869 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 37 | 73.0% | 0.0235 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 53 | 56.6% | 0.0219 |
| MS | deneysel | Hayır | 1.5–1.8 | 81 | 51.9% | 0.0711 |
| MS | deneysel | Hayır | 1.8–2.2 | 89 | 39.3% | 0.0269 |
| MS | deneysel | Hayır | 2.2–3 | 13 | 23.1% | 0.1306 |
| MS | deneysel | Evet | 1–1.25 | 10 | 80.0% | 0.2645 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 8 | 62.5% | 0.3533 |
| MS | deneysel | Evet | 1.5–1.8 | 25 | 56.0% | 0.1166 |
| MS | deneysel | Evet | 1.8–2.2 | 40 | 42.5% | 0.0652 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.7558 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3592 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.1451 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 27 | 55.6% | 0.1482 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 75 | 32.0% | 0.0888 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 43 | 23.3% | 0.0112 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3212 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.5406 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 8 | 50.0% | 0.0233 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 19 | 31.6% | 0.1673 |
| MS & KG | deneysel | Hayır | 2.2–3 | 101 | 33.7% | 0.0277 |
| MS & KG | deneysel | Hayır | 3–5 | 110 | 28.2% | 0.0499 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 43 | 58.1% | 0.1471 |
| İY | deneysel | Hayır | 1.8–2.2 | 144 | 39.6% | 0.0192 |
| İY | deneysel | Hayır | 2.2–3 | 16 | 43.8% | 0.0665 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 63 | 65.1% | 0.0422 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 33 | 60.6% | 0.0490 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 126 | 58.7% | 0.0575 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 46 | 60.9% | 0.0806 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 119 | 73.9% | 0.0484 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 22 | 59.1% | 0.1238 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 33 | 24.2% | 0.1425 |
| İY/MS | deneysel | Hayır | 2.2–3 | 89 | 31.5% | 0.0813 |
| İY/MS | deneysel | Hayır | 3–5 | 62 | 17.7% | 0.0800 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 168 | 123 | 45 | 73.2% | 100.0% |
| 1.5 | Temel motor | 168 | 123 | 45 | 73.2% | 100.0% |
| 1.5 | Nesine | 168 | 123 | 45 | 73.2% | 100.0% |
| 1.5 | İlk Motor | 106 | 76 | 30 | 71.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 106 | 77 | 29 | 72.6% | 100.0% |
| 2.5 | Meta | 354 | 210 | 144 | 59.3% | 100.0% |
| 2.5 | Temel motor | 354 | 210 | 144 | 59.3% | 100.0% |
| 2.5 | Nesine | 354 | 210 | 144 | 59.3% | 100.0% |
| 2.5 | İlk Motor | 207 | 115 | 92 | 55.6% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 207 | 132 | 75 | 63.8% | 100.0% |
| 2.5 & KG | Meta | 308 | 145 | 163 | 47.1% | 100.0% |
| 2.5 & KG | Temel motor | 308 | 145 | 163 | 47.1% | 100.0% |
| 2.5 & KG | Nesine | 308 | 143 | 165 | 46.4% | 100.0% |
| 2.5 & KG | İlk Motor | 204 | 94 | 110 | 46.1% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 204 | 104 | 100 | 51.0% | 100.0% |
| 2Y | Meta | 386 | 178 | 208 | 46.1% | 100.0% |
| 2Y | Temel motor | 386 | 178 | 208 | 46.1% | 100.0% |
| 2Y | Nesine | 386 | 179 | 207 | 46.4% | 100.0% |
| 2Y | İlk Motor | 212 | 101 | 111 | 47.6% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 212 | 97 | 115 | 45.8% | 100.0% |
| 2Y KG | Meta | 320 | 233 | 87 | 72.8% | 100.0% |
| 2Y KG | Temel motor | 320 | 233 | 87 | 72.8% | 100.0% |
| 2Y KG | Nesine | 320 | 233 | 87 | 72.8% | 100.0% |
| 2Y KG | İlk Motor | 190 | 138 | 52 | 72.6% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 190 | 137 | 53 | 72.1% | 100.0% |
| 3.5 | Meta | 303 | 189 | 114 | 62.4% | 100.0% |
| 3.5 | Temel motor | 303 | 189 | 114 | 62.4% | 100.0% |
| 3.5 | Nesine | 303 | 188 | 115 | 62.0% | 100.0% |
| 3.5 | İlk Motor | 198 | 118 | 80 | 59.6% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 198 | 120 | 78 | 60.6% | 100.0% |
| 4.5 | Meta | 116 | 79 | 37 | 68.1% | 100.0% |
| 4.5 | Temel motor | 116 | 79 | 37 | 68.1% | 100.0% |
| 4.5 | Nesine | 116 | 79 | 37 | 68.1% | 100.0% |
| 4.5 | İlk Motor | 80 | 51 | 29 | 63.7% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 80 | 53 | 27 | 66.2% | 100.0% |
| Dep 1.5 | Meta | 270 | 168 | 102 | 62.2% | 100.0% |
| Dep 1.5 | Temel motor | 270 | 168 | 102 | 62.2% | 100.0% |
| Dep 1.5 | Nesine | 270 | 163 | 107 | 60.4% | 100.0% |
| En Çok Gol Yarı | Meta | 303 | 145 | 158 | 47.9% | 100.0% |
| En Çok Gol Yarı | Temel motor | 303 | 145 | 158 | 47.9% | 100.0% |
| En Çok Gol Yarı | Nesine | 303 | 145 | 158 | 47.9% | 100.0% |
| Ev 1.5 | Meta | 311 | 202 | 109 | 65.0% | 100.0% |
| Ev 1.5 | Temel motor | 311 | 202 | 109 | 65.0% | 100.0% |
| Ev 1.5 | Nesine | 311 | 199 | 112 | 64.0% | 100.0% |
| Gol Aralığı | Meta | 310 | 125 | 185 | 40.3% | 100.0% |
| Gol Aralığı | Temel motor | 310 | 125 | 185 | 40.3% | 100.0% |
| Gol Aralığı | Nesine | 310 | 125 | 185 | 40.3% | 100.0% |
| Hnd(+1) | Meta | 213 | 131 | 82 | 61.5% | 100.0% |
| Hnd(+1) | Temel motor | 213 | 131 | 82 | 61.5% | 100.0% |
| Hnd(+1) | Nesine | 213 | 132 | 81 | 62.0% | 100.0% |
| Hnd(-1) | Meta | 283 | 153 | 130 | 54.1% | 100.0% |
| Hnd(-1) | Temel motor | 283 | 153 | 130 | 54.1% | 100.0% |
| Hnd(-1) | Nesine | 283 | 155 | 128 | 54.8% | 100.0% |
| KG | Meta | 370 | 226 | 144 | 61.1% | 100.0% |
| KG | Temel motor | 370 | 226 | 144 | 61.1% | 100.0% |
| KG | Nesine | 370 | 221 | 149 | 59.7% | 100.0% |
| KG | İlk Motor | 208 | 125 | 83 | 60.1% | 100.0% |
| KG | Temel motor (aynı maçlar) | 208 | 132 | 76 | 63.5% | 100.0% |
| MS | Meta | 375 | 191 | 184 | 50.9% | 100.0% |
| MS | Temel motor | 375 | 192 | 183 | 51.2% | 100.0% |
| MS | Nesine | 375 | 192 | 183 | 51.2% | 100.0% |
| MS | İlk Motor | 206 | 110 | 96 | 53.4% | 100.0% |
| MS | Temel motor (aynı maçlar) | 206 | 105 | 101 | 51.0% | 100.0% |
| MS | Pro | 93 | 51 | 42 | 54.8% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 93 | 50 | 43 | 53.8% | 100.0% |
| MS & 2.5 | Meta | 255 | 88 | 167 | 34.5% | 100.0% |
| MS & 2.5 | Temel motor | 255 | 88 | 167 | 34.5% | 100.0% |
| MS & 2.5 | Nesine | 255 | 89 | 166 | 34.9% | 100.0% |
| MS & 2.5 | İlk Motor | 190 | 66 | 124 | 34.7% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 190 | 65 | 125 | 34.2% | 100.0% |
| MS & KG | Meta | 308 | 99 | 209 | 32.1% | 100.0% |
| MS & KG | Temel motor | 308 | 99 | 209 | 32.1% | 100.0% |
| MS & KG | Nesine | 308 | 90 | 218 | 29.2% | 100.0% |
| İY | Meta | 209 | 94 | 115 | 45.0% | 100.0% |
| İY | Temel motor | 209 | 94 | 115 | 45.0% | 100.0% |
| İY | Nesine | 209 | 95 | 114 | 45.5% | 100.0% |
| İY | İlk Motor | 174 | 77 | 97 | 44.3% | 100.0% |
| İY | Temel motor (aynı maçlar) | 174 | 81 | 93 | 46.6% | 100.0% |
| İY 1.5 | Meta | 323 | 200 | 123 | 61.9% | 100.0% |
| İY 1.5 | Temel motor | 323 | 200 | 123 | 61.9% | 100.0% |
| İY 1.5 | Nesine | 323 | 201 | 122 | 62.2% | 100.0% |
| İY 1.5 | İlk Motor | 198 | 108 | 90 | 54.5% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 198 | 116 | 82 | 58.6% | 100.0% |
| İY KG | Meta | 201 | 155 | 46 | 77.1% | 100.0% |
| İY KG | Temel motor | 201 | 155 | 46 | 77.1% | 100.0% |
| İY KG | Nesine | 201 | 155 | 46 | 77.1% | 100.0% |
| İY KG | İlk Motor | 137 | 104 | 33 | 75.9% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 137 | 104 | 33 | 75.9% | 100.0% |
| İY/MS | Meta | 209 | 61 | 148 | 29.2% | 100.0% |
| İY/MS | Temel motor | 209 | 61 | 148 | 29.2% | 100.0% |
| İY/MS | Nesine | 209 | 61 | 148 | 29.2% | 100.0% |
| İY/MS | İlk Motor | 174 | 48 | 126 | 27.6% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 174 | 52 | 122 | 29.9% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
