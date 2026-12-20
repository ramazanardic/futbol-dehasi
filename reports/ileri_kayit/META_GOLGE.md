# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7086 tekil maç-pazar kaydı · 5692 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 102 | meta | 0.5051 | 0.3258 | 0.0856 | — |
| 1.5 | deneysel | Hayır | 102 | motor | 0.5045 | 0.3254 | 0.0904 | — |
| 1.5 | deneysel | Hayır | 102 | nesine | 0.4967 | 0.3226 | 0.0809 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 343 | meta | 0.6853 | 0.4914 | 0.0571 | — |
| 2.5 | deneysel | Hayır | 343 | motor | 0.6853 | 0.4914 | 0.0572 | — |
| 2.5 | deneysel | Hayır | 343 | nesine | 0.6993 | 0.5014 | 0.0688 | — |
| 2.5 & KG | deneysel | Hayır | 230 | meta | 1.1865 | 0.6464 | 0.0392 | — |
| 2.5 & KG | deneysel | Hayır | 230 | motor | 1.1864 | 0.6462 | 0.0427 | — |
| 2.5 & KG | deneysel | Hayır | 230 | nesine | 1.1969 | 0.6496 | 0.0299 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 303 | meta | 1.0534 | 0.6333 | 0.0404 | — |
| 2Y | deneysel | Hayır | 303 | motor | 1.0536 | 0.6334 | 0.0400 | — |
| 2Y | deneysel | Hayır | 303 | nesine | 1.0609 | 0.6351 | 0.0391 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 255 | meta | 0.5904 | 0.4017 | 0.0126 | — |
| 2Y KG | deneysel | Hayır | 255 | motor | 0.5903 | 0.4016 | 0.0132 | — |
| 2Y KG | deneysel | Hayır | 255 | nesine | 0.6059 | 0.4118 | 0.0806 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 220 | meta | 0.6866 | 0.4933 | 0.0804 | — |
| 3.5 | deneysel | Hayır | 220 | motor | 0.6864 | 0.4932 | 0.0801 | — |
| 3.5 | deneysel | Hayır | 220 | nesine | 0.7137 | 0.5146 | 0.1294 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 26 | meta | 0.7473 | 0.5429 | 0.1860 | — |
| 4.5 | deneysel | Hayır | 26 | motor | 0.7493 | 0.5444 | 0.1877 | — |
| 4.5 | deneysel | Hayır | 26 | nesine | 0.8633 | 0.6147 | 0.2974 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 198 | meta | 0.6638 | 0.4715 | 0.0261 | — |
| Dep 1.5 | deneysel | Hayır | 198 | motor | 0.6638 | 0.4715 | 0.0265 | — |
| Dep 1.5 | deneysel | Hayır | 198 | nesine | 0.6780 | 0.4828 | 0.0922 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 226 | meta | 1.0570 | 0.6368 | 0.0348 | — |
| En Çok Gol Yarı | deneysel | Hayır | 226 | motor | 1.0570 | 0.6368 | 0.0349 | — |
| En Çok Gol Yarı | deneysel | Hayır | 226 | nesine | 1.0573 | 0.6364 | 0.0123 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 247 | meta | 0.6458 | 0.4544 | 0.0595 | — |
| Ev 1.5 | deneysel | Hayır | 247 | motor | 0.6458 | 0.4543 | 0.0595 | — |
| Ev 1.5 | deneysel | Hayır | 247 | nesine | 0.6414 | 0.4508 | 0.0127 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 231 | meta | 1.2303 | 0.6852 | 0.0563 | — |
| Gol Aralığı | deneysel | Hayır | 231 | motor | 1.2303 | 0.6852 | 0.0577 | — |
| Gol Aralığı | deneysel | Hayır | 231 | nesine | 1.2352 | 0.6888 | 0.0845 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 152 | meta | 0.9395 | 0.5502 | 0.0538 | — |
| Hnd(+1) | deneysel | Hayır | 152 | motor | 0.9396 | 0.5502 | 0.0615 | — |
| Hnd(+1) | deneysel | Hayır | 152 | nesine | 0.9776 | 0.5685 | 0.1056 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 201 | meta | 0.9767 | 0.5776 | 0.0527 | — |
| Hnd(-1) | deneysel | Hayır | 201 | motor | 0.9767 | 0.5775 | 0.0528 | — |
| Hnd(-1) | deneysel | Hayır | 201 | nesine | 0.9980 | 0.5869 | 0.0636 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 283 | meta | 0.6684 | 0.4756 | 0.0389 | — |
| KG | deneysel | Hayır | 283 | motor | 0.6684 | 0.4756 | 0.0387 | — |
| KG | deneysel | Hayır | 283 | nesine | 0.6717 | 0.4784 | 0.0291 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 279 | meta | 0.9908 | 0.5945 | 0.0364 | — |
| MS | deneysel | Hayır | 279 | motor | 0.9905 | 0.5943 | 0.0370 | — |
| MS | deneysel | Hayır | 279 | nesine | 1.0011 | 0.6006 | 0.0803 | — |
| MS | deneysel | Evet | 85 | meta | 0.9857 | 0.5870 | 0.0930 | — |
| MS | deneysel | Evet | 85 | motor | 0.9862 | 0.5877 | 0.1166 | — |
| MS | deneysel | Evet | 85 | nesine | 0.9836 | 0.5849 | 0.1075 | — |
| MS | deneysel | Evet | 85 | pro | 0.9961 | 0.5955 | 0.0703 | — |
| MS & 2.5 | deneysel | Hayır | 159 | meta | 1.5939 | 0.7513 | 0.0616 | — |
| MS & 2.5 | deneysel | Hayır | 159 | motor | 1.5937 | 0.7511 | 0.0724 | — |
| MS & 2.5 | deneysel | Hayır | 159 | nesine | 1.5937 | 0.7485 | 0.0562 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 230 | meta | 1.6119 | 0.7762 | 0.0292 | — |
| MS & KG | deneysel | Hayır | 230 | motor | 1.6117 | 0.7762 | 0.0316 | — |
| MS & KG | deneysel | Hayır | 230 | nesine | 1.6166 | 0.7772 | 0.0343 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 200 | meta | 1.0212 | 0.6184 | 0.0510 | — |
| İY | deneysel | Hayır | 200 | motor | 1.0210 | 0.6183 | 0.0490 | — |
| İY | deneysel | Hayır | 200 | nesine | 1.0158 | 0.6160 | 0.0230 | — |
| İY 1.5 | deneysel | Hayır | 258 | meta | 0.6737 | 0.4809 | 0.0630 | — |
| İY 1.5 | deneysel | Hayır | 258 | motor | 0.6736 | 0.4807 | 0.0661 | — |
| İY 1.5 | deneysel | Hayır | 258 | nesine | 0.6851 | 0.4903 | 0.0649 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 113 | meta | 0.5920 | 0.3999 | 0.0511 | — |
| İY KG | deneysel | Hayır | 113 | motor | 0.5918 | 0.3998 | 0.0501 | — |
| İY KG | deneysel | Hayır | 113 | nesine | 0.6633 | 0.4351 | 0.1712 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 200 | meta | 1.9720 | 0.8271 | 0.0430 | — |
| İY/MS | deneysel | Hayır | 200 | motor | 1.9721 | 0.8268 | 0.0456 | — |
| İY/MS | deneysel | Hayır | 200 | nesine | 1.9890 | 0.8300 | 0.0614 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 99 | 0.5991 | 0.5647 | 0.4021 | 0.3782 |
| 2.5 | 197 | 0.7161 | 0.6690 | 0.5152 | 0.4752 |
| 2.5 & KG | 194 | 1.2345 | 1.1733 | 0.6692 | 0.6404 |
| 2Y | 201 | 1.0596 | 1.0498 | 0.6445 | 0.6355 |
| 2Y KG | 180 | 0.5918 | 0.5834 | 0.4021 | 0.3956 |
| 3.5 | 188 | 0.7004 | 0.6635 | 0.5007 | 0.4720 |
| 4.5 | 77 | 0.7300 | 0.6831 | 0.5126 | 0.4825 |
| KG | 198 | 0.6793 | 0.6585 | 0.4857 | 0.4659 |
| MS | 196 | 1.0070 | 0.9856 | 0.6038 | 0.5901 |
| MS & 2.5 | 180 | 1.6300 | 1.5870 | 0.7716 | 0.7544 |
| İY | 165 | 1.0388 | 1.0271 | 0.6298 | 0.6207 |
| İY 1.5 | 188 | 0.6972 | 0.6728 | 0.5013 | 0.4804 |
| İY KG | 131 | 0.5803 | 0.5683 | 0.3886 | 0.3788 |
| İY/MS | 165 | 1.9828 | 1.9618 | 0.8323 | 0.8215 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 99/160 | 72/99 | 73/99 | 73/99 | 0.5991 / 0.5647 / 0.5977 | 0.4021 / 0.3782 / 0.3977 |
| 2.5 | 197/343 | 112/197 | 126/197 | 127/197 | 0.7161 / 0.6690 / 0.6746 | 0.5152 / 0.4752 / 0.4783 |
| 2.5 & KG | 194/297 | 90/194 | 99/194 | 98/194 | 1.2345 / 1.1733 / 1.1792 | 0.6692 / 0.6404 / 0.6411 |
| 2Y | 201/374 | 93/201 | 89/201 | 89/201 | 1.0596 / 1.0498 / 1.0508 | 0.6445 / 0.6355 / 0.6359 |
| 2Y KG | 180/309 | 130/180 | 129/180 | 129/180 | 0.5918 / 0.5834 / 0.5870 | 0.4021 / 0.3956 / 0.3988 |
| 3.5 | 188/292 | 111/188 | 113/188 | 113/188 | 0.7004 / 0.6635 / 0.6749 | 0.5007 / 0.4720 / 0.4824 |
| 4.5 | 77/113 | 49/77 | 50/77 | 50/77 | 0.7300 / 0.6831 / 0.7847 | 0.5126 / 0.4825 / 0.5371 |
| Dep 1.5 | 0/260 | — | — | — | — | — |
| En Çok Gol Yarı | 0/292 | — | — | — | — | — |
| Ev 1.5 | 0/301 | — | — | — | — | — |
| Gol Aralığı | 0/299 | — | — | — | — | — |
| Hnd(+1) | 0/205 | — | — | — | — | — |
| Hnd(-1) | 0/274 | — | — | — | — | — |
| KG | 198/359 | 117/198 | 126/198 | 125/198 | 0.6793 / 0.6585 / 0.6556 | 0.4857 / 0.4659 / 0.4633 |
| MS | 196/364 | 107/196 | 100/196 | 100/196 | 1.0070 / 0.9856 / 0.9839 | 0.6038 / 0.5901 / 0.5897 |
| MS & 2.5 | 180/245 | 65/180 | 63/180 | 64/180 | 1.6300 / 1.5870 / 1.5843 | 0.7716 / 0.7544 / 0.7532 |
| MS & KG | 0/297 | — | — | — | — | — |
| İY | 165/200 | 76/165 | 78/165 | 78/165 | 1.0388 / 1.0271 / 1.0215 | 0.6298 / 0.6207 / 0.6175 |
| İY 1.5 | 188/313 | 102/188 | 110/188 | 111/188 | 0.6972 / 0.6728 / 0.6816 | 0.5013 / 0.4804 / 0.4884 |
| İY KG | 131/195 | 99/131 | 99/131 | 99/131 | 0.5803 / 0.5683 / 0.6259 | 0.3886 / 0.3788 / 0.4058 |
| İY/MS | 165/200 | 47/165 | 50/165 | 50/165 | 1.9828 / 1.9618 / 1.9775 | 0.8323 / 0.8215 / 0.8224 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 99 | 72/99 | 73/99 | 73/99 |
| 2.5 | 197 | 112/197 | 126/197 | 127/197 |
| 2.5 & KG | 194 | 90/194 | 99/194 | 98/194 |
| 2Y | 201 | 93/201 | 89/201 | 89/201 |
| 2Y KG | 180 | 130/180 | 129/180 | 129/180 |
| 3.5 | 188 | 111/188 | 113/188 | 113/188 |
| 4.5 | 77 | 49/77 | 50/77 | 50/77 |
| KG | 198 | 117/198 | 126/198 | 125/198 |
| MS | 196 | 107/196 | 100/196 | 100/196 |
| MS & 2.5 | 180 | 65/180 | 63/180 | 64/180 |
| İY | 165 | 76/165 | 78/165 | 78/165 |
| İY 1.5 | 188 | 102/188 | 110/188 | 111/188 |
| İY KG | 131 | 99/131 | 99/131 | 99/131 |
| İY/MS | 165 | 47/165 | 50/165 | 50/165 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 93 | 81.7% | 0.0696 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1075 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 59 | 62.7% | 0.0780 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 20 | 70.0% | 0.0561 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 165 | 55.8% | 0.0495 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 99 | 60.6% | 0.0801 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 30 | 50.0% | 0.0750 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 102 | 52.0% | 0.0335 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 97 | 46.4% | 0.0498 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 10 | 60.0% | 0.1935 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2713 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 23 | 65.2% | 0.1490 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 63 | 58.7% | 0.0814 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 133 | 41.4% | 0.0233 |
| 2Y | deneysel | Hayır | 2.2–3 | 69 | 33.3% | 0.0350 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 215 | 74.4% | 0.0223 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 22 | 54.5% | 0.1122 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 18 | 55.6% | 0.0601 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 95 | 62.1% | 0.1134 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 30 | 70.0% | 0.0372 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 60 | 43.3% | 0.1735 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 35 | 60.0% | 0.0683 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 26 | 57.7% | 0.1860 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 70 | 72.9% | 0.0187 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 28 | 57.1% | 0.0783 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 69 | 49.3% | 0.0933 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 31 | 61.3% | 0.0938 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 65 | 53.8% | 0.0758 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 161 | 46.0% | 0.0182 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 48 | 75.0% | 0.0378 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 63.0% | 0.0201 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 104 | 66.3% | 0.1280 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 68 | 52.9% | 0.0036 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 128 | 39.8% | 0.0709 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 98 | 39.8% | 0.0321 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 5 | 20.0% | 0.1584 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 64 | 67.2% | 0.0819 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 19 | 63.2% | 0.0611 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 37 | 54.1% | 0.0332 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 22 | 50.0% | 0.0317 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 10 | 40.0% | 0.1763 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 35 | 71.4% | 0.1197 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 19 | 78.9% | 0.1563 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 55 | 54.5% | 0.0314 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 66 | 42.4% | 0.0577 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 26 | 46.2% | 0.1386 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 23 | 60.9% | 0.1719 |
| KG | deneysel | Hayır | 1.25–1.3 | 21 | 66.7% | 0.0313 |
| KG | deneysel | Hayır | 1.3–1.5 | 146 | 59.6% | 0.0285 |
| KG | deneysel | Hayır | 1.5–1.8 | 93 | 63.4% | 0.1072 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 37 | 73.0% | 0.0235 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 53 | 56.6% | 0.0219 |
| MS | deneysel | Hayır | 1.5–1.8 | 79 | 53.2% | 0.0596 |
| MS | deneysel | Hayır | 1.8–2.2 | 89 | 39.3% | 0.0269 |
| MS | deneysel | Hayır | 2.2–3 | 12 | 25.0% | 0.1116 |
| MS | deneysel | Evet | 1–1.25 | 10 | 80.0% | 0.2645 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 7 | 57.1% | 0.3422 |
| MS | deneysel | Evet | 1.5–1.8 | 23 | 52.2% | 0.1286 |
| MS | deneysel | Evet | 1.8–2.2 | 35 | 42.9% | 0.0585 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3592 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.1451 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 26 | 57.7% | 0.1688 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 70 | 32.9% | 0.0924 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 40 | 22.5% | 0.0177 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3212 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.5406 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 7 | 42.9% | 0.0551 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 19 | 31.6% | 0.1673 |
| MS & KG | deneysel | Hayır | 2.2–3 | 97 | 32.0% | 0.0245 |
| MS & KG | deneysel | Hayır | 3–5 | 104 | 27.9% | 0.0466 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 43 | 58.1% | 0.1471 |
| İY | deneysel | Hayır | 1.8–2.2 | 136 | 39.7% | 0.0176 |
| İY | deneysel | Hayır | 2.2–3 | 15 | 46.7% | 0.0949 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 59 | 64.4% | 0.0487 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 32 | 59.4% | 0.0609 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 122 | 59.0% | 0.0589 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 45 | 62.2% | 0.0946 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 113 | 73.5% | 0.0511 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 22 | 59.1% | 0.1238 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 32 | 25.0% | 0.1354 |
| İY/MS | deneysel | Hayır | 2.2–3 | 85 | 31.8% | 0.0726 |
| İY/MS | deneysel | Hayır | 3–5 | 58 | 17.2% | 0.0865 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 160 | 118 | 42 | 73.8% | 100.0% |
| 1.5 | Temel motor | 160 | 118 | 42 | 73.8% | 100.0% |
| 1.5 | Nesine | 160 | 118 | 42 | 73.8% | 100.0% |
| 1.5 | İlk Motor | 99 | 72 | 27 | 72.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 99 | 73 | 26 | 73.7% | 100.0% |
| 2.5 | Meta | 343 | 203 | 140 | 59.2% | 100.0% |
| 2.5 | Temel motor | 343 | 203 | 140 | 59.2% | 100.0% |
| 2.5 | Nesine | 343 | 203 | 140 | 59.2% | 100.0% |
| 2.5 | İlk Motor | 197 | 112 | 85 | 56.9% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 197 | 126 | 71 | 64.0% | 100.0% |
| 2.5 & KG | Meta | 297 | 139 | 158 | 46.8% | 100.0% |
| 2.5 & KG | Temel motor | 297 | 139 | 158 | 46.8% | 100.0% |
| 2.5 & KG | Nesine | 297 | 137 | 160 | 46.1% | 100.0% |
| 2.5 & KG | İlk Motor | 194 | 90 | 104 | 46.4% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 194 | 99 | 95 | 51.0% | 100.0% |
| 2Y | Meta | 374 | 170 | 204 | 45.5% | 100.0% |
| 2Y | Temel motor | 374 | 170 | 204 | 45.5% | 100.0% |
| 2Y | Nesine | 374 | 171 | 203 | 45.7% | 100.0% |
| 2Y | İlk Motor | 201 | 93 | 108 | 46.3% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 201 | 89 | 112 | 44.3% | 100.0% |
| 2Y KG | Meta | 309 | 224 | 85 | 72.5% | 100.0% |
| 2Y KG | Temel motor | 309 | 224 | 85 | 72.5% | 100.0% |
| 2Y KG | Nesine | 309 | 224 | 85 | 72.5% | 100.0% |
| 2Y KG | İlk Motor | 180 | 130 | 50 | 72.2% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 180 | 129 | 51 | 71.7% | 100.0% |
| 3.5 | Meta | 292 | 181 | 111 | 62.0% | 100.0% |
| 3.5 | Temel motor | 292 | 181 | 111 | 62.0% | 100.0% |
| 3.5 | Nesine | 292 | 180 | 112 | 61.6% | 100.0% |
| 3.5 | İlk Motor | 188 | 111 | 77 | 59.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 188 | 113 | 75 | 60.1% | 100.0% |
| 4.5 | Meta | 113 | 76 | 37 | 67.3% | 100.0% |
| 4.5 | Temel motor | 113 | 76 | 37 | 67.3% | 100.0% |
| 4.5 | Nesine | 113 | 76 | 37 | 67.3% | 100.0% |
| 4.5 | İlk Motor | 77 | 49 | 28 | 63.6% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 77 | 50 | 27 | 64.9% | 100.0% |
| Dep 1.5 | Meta | 260 | 159 | 101 | 61.2% | 100.0% |
| Dep 1.5 | Temel motor | 260 | 159 | 101 | 61.2% | 100.0% |
| Dep 1.5 | Nesine | 260 | 154 | 106 | 59.2% | 100.0% |
| En Çok Gol Yarı | Meta | 292 | 138 | 154 | 47.3% | 100.0% |
| En Çok Gol Yarı | Temel motor | 292 | 138 | 154 | 47.3% | 100.0% |
| En Çok Gol Yarı | Nesine | 292 | 138 | 154 | 47.3% | 100.0% |
| Ev 1.5 | Meta | 301 | 196 | 105 | 65.1% | 100.0% |
| Ev 1.5 | Temel motor | 301 | 196 | 105 | 65.1% | 100.0% |
| Ev 1.5 | Nesine | 301 | 194 | 107 | 64.5% | 100.0% |
| Gol Aralığı | Meta | 299 | 120 | 179 | 40.1% | 100.0% |
| Gol Aralığı | Temel motor | 299 | 120 | 179 | 40.1% | 100.0% |
| Gol Aralığı | Nesine | 299 | 120 | 179 | 40.1% | 100.0% |
| Hnd(+1) | Meta | 205 | 123 | 82 | 60.0% | 100.0% |
| Hnd(+1) | Temel motor | 205 | 123 | 82 | 60.0% | 100.0% |
| Hnd(+1) | Nesine | 205 | 124 | 81 | 60.5% | 100.0% |
| Hnd(-1) | Meta | 274 | 151 | 123 | 55.1% | 100.0% |
| Hnd(-1) | Temel motor | 274 | 151 | 123 | 55.1% | 100.0% |
| Hnd(-1) | Nesine | 274 | 153 | 121 | 55.8% | 100.0% |
| KG | Meta | 359 | 220 | 139 | 61.3% | 100.0% |
| KG | Temel motor | 359 | 220 | 139 | 61.3% | 100.0% |
| KG | Nesine | 359 | 214 | 145 | 59.6% | 100.0% |
| KG | İlk Motor | 198 | 117 | 81 | 59.1% | 100.0% |
| KG | Temel motor (aynı maçlar) | 198 | 126 | 72 | 63.6% | 100.0% |
| MS | Meta | 364 | 186 | 178 | 51.1% | 100.0% |
| MS | Temel motor | 364 | 187 | 177 | 51.4% | 100.0% |
| MS | Nesine | 364 | 187 | 177 | 51.4% | 100.0% |
| MS | İlk Motor | 196 | 107 | 89 | 54.6% | 100.0% |
| MS | Temel motor (aynı maçlar) | 196 | 100 | 96 | 51.0% | 100.0% |
| MS | Pro | 85 | 47 | 38 | 55.3% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 85 | 45 | 40 | 52.9% | 100.0% |
| MS & 2.5 | Meta | 245 | 86 | 159 | 35.1% | 100.0% |
| MS & 2.5 | Temel motor | 245 | 86 | 159 | 35.1% | 100.0% |
| MS & 2.5 | Nesine | 245 | 87 | 158 | 35.5% | 100.0% |
| MS & 2.5 | İlk Motor | 180 | 65 | 115 | 36.1% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 180 | 63 | 117 | 35.0% | 100.0% |
| MS & KG | Meta | 297 | 93 | 204 | 31.3% | 100.0% |
| MS & KG | Temel motor | 297 | 93 | 204 | 31.3% | 100.0% |
| MS & KG | Nesine | 297 | 84 | 213 | 28.3% | 100.0% |
| İY | Meta | 200 | 91 | 109 | 45.5% | 100.0% |
| İY | Temel motor | 200 | 91 | 109 | 45.5% | 100.0% |
| İY | Nesine | 200 | 92 | 108 | 46.0% | 100.0% |
| İY | İlk Motor | 165 | 76 | 89 | 46.1% | 100.0% |
| İY | Temel motor (aynı maçlar) | 165 | 78 | 87 | 47.3% | 100.0% |
| İY 1.5 | Meta | 313 | 194 | 119 | 62.0% | 100.0% |
| İY 1.5 | Temel motor | 313 | 194 | 119 | 62.0% | 100.0% |
| İY 1.5 | Nesine | 313 | 195 | 118 | 62.3% | 100.0% |
| İY 1.5 | İlk Motor | 188 | 102 | 86 | 54.3% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 188 | 110 | 78 | 58.5% | 100.0% |
| İY KG | Meta | 195 | 150 | 45 | 76.9% | 100.0% |
| İY KG | Temel motor | 195 | 150 | 45 | 76.9% | 100.0% |
| İY KG | Nesine | 195 | 150 | 45 | 76.9% | 100.0% |
| İY KG | İlk Motor | 131 | 99 | 32 | 75.6% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 131 | 99 | 32 | 75.6% | 100.0% |
| İY/MS | Meta | 200 | 59 | 141 | 29.5% | 100.0% |
| İY/MS | Temel motor | 200 | 59 | 141 | 29.5% | 100.0% |
| İY/MS | Nesine | 200 | 59 | 141 | 29.5% | 100.0% |
| İY/MS | İlk Motor | 165 | 47 | 118 | 28.5% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 165 | 50 | 115 | 30.3% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
