# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7086 tekil maç-pazar kaydı · 5644 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 99 | meta | 0.5106 | 0.3310 | 0.0862 | — |
| 1.5 | deneysel | Hayır | 99 | motor | 0.5099 | 0.3306 | 0.0911 | — |
| 1.5 | deneysel | Hayır | 99 | nesine | 0.5048 | 0.3298 | 0.0895 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 340 | meta | 0.6856 | 0.4917 | 0.0594 | — |
| 2.5 | deneysel | Hayır | 340 | motor | 0.6856 | 0.4917 | 0.0595 | — |
| 2.5 | deneysel | Hayır | 340 | nesine | 0.6995 | 0.5015 | 0.0737 | — |
| 2.5 & KG | deneysel | Hayır | 227 | meta | 1.1906 | 0.6483 | 0.0320 | — |
| 2.5 & KG | deneysel | Hayır | 227 | motor | 1.1906 | 0.6482 | 0.0356 | — |
| 2.5 & KG | deneysel | Hayır | 227 | nesine | 1.2016 | 0.6516 | 0.0273 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 300 | meta | 1.0529 | 0.6330 | 0.0436 | — |
| 2Y | deneysel | Hayır | 300 | motor | 1.0531 | 0.6330 | 0.0432 | — |
| 2Y | deneysel | Hayır | 300 | nesine | 1.0604 | 0.6348 | 0.0449 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 252 | meta | 0.5899 | 0.4012 | 0.0137 | — |
| 2Y KG | deneysel | Hayır | 252 | motor | 0.5899 | 0.4012 | 0.0143 | — |
| 2Y KG | deneysel | Hayır | 252 | nesine | 0.6048 | 0.4109 | 0.0793 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 217 | meta | 0.6921 | 0.4984 | 0.0849 | — |
| 3.5 | deneysel | Hayır | 217 | motor | 0.6919 | 0.4983 | 0.0846 | — |
| 3.5 | deneysel | Hayır | 217 | nesine | 0.7214 | 0.5211 | 0.1332 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 26 | meta | 0.7473 | 0.5429 | 0.1860 | — |
| 4.5 | deneysel | Hayır | 26 | motor | 0.7493 | 0.5444 | 0.1877 | — |
| 4.5 | deneysel | Hayır | 26 | nesine | 0.8633 | 0.6147 | 0.2974 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 196 | meta | 0.6587 | 0.4667 | 0.0269 | — |
| Dep 1.5 | deneysel | Hayır | 196 | motor | 0.6587 | 0.4667 | 0.0273 | — |
| Dep 1.5 | deneysel | Hayır | 196 | nesine | 0.6703 | 0.4761 | 0.0854 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 223 | meta | 1.0600 | 0.6389 | 0.0276 | — |
| En Çok Gol Yarı | deneysel | Hayır | 223 | motor | 1.0600 | 0.6389 | 0.0277 | — |
| En Çok Gol Yarı | deneysel | Hayır | 223 | nesine | 1.0609 | 0.6389 | 0.0052 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 244 | meta | 0.6467 | 0.4552 | 0.0656 | — |
| Ev 1.5 | deneysel | Hayır | 244 | motor | 0.6466 | 0.4551 | 0.0656 | — |
| Ev 1.5 | deneysel | Hayır | 244 | nesine | 0.6422 | 0.4516 | 0.0180 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 228 | meta | 1.2367 | 0.6890 | 0.0640 | — |
| Gol Aralığı | deneysel | Hayır | 228 | motor | 1.2367 | 0.6891 | 0.0654 | — |
| Gol Aralığı | deneysel | Hayır | 228 | nesine | 1.2425 | 0.6932 | 0.0921 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 151 | meta | 0.9299 | 0.5445 | 0.0492 | — |
| Hnd(+1) | deneysel | Hayır | 151 | motor | 0.9299 | 0.5445 | 0.0570 | — |
| Hnd(+1) | deneysel | Hayır | 151 | nesine | 0.9637 | 0.5614 | 0.1007 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 198 | meta | 0.9792 | 0.5793 | 0.0511 | — |
| Hnd(-1) | deneysel | Hayır | 198 | motor | 0.9792 | 0.5793 | 0.0512 | — |
| Hnd(-1) | deneysel | Hayır | 198 | nesine | 1.0010 | 0.5890 | 0.0620 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 280 | meta | 0.6688 | 0.4759 | 0.0343 | — |
| KG | deneysel | Hayır | 280 | motor | 0.6688 | 0.4759 | 0.0341 | — |
| KG | deneysel | Hayır | 280 | nesine | 0.6721 | 0.4788 | 0.0345 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 277 | meta | 0.9914 | 0.5950 | 0.0335 | — |
| MS | deneysel | Hayır | 277 | motor | 0.9912 | 0.5948 | 0.0340 | — |
| MS | deneysel | Hayır | 277 | nesine | 1.0019 | 0.6013 | 0.0777 | — |
| MS | deneysel | Evet | 84 | meta | 0.9814 | 0.5841 | 0.0888 | — |
| MS | deneysel | Evet | 84 | motor | 0.9819 | 0.5848 | 0.1129 | — |
| MS | deneysel | Evet | 84 | nesine | 0.9791 | 0.5819 | 0.1035 | — |
| MS | deneysel | Evet | 84 | pro | 0.9920 | 0.5925 | 0.0769 | — |
| MS & 2.5 | deneysel | Hayır | 157 | meta | 1.5933 | 0.7510 | 0.0595 | — |
| MS & 2.5 | deneysel | Hayır | 157 | motor | 1.5931 | 0.7508 | 0.0704 | — |
| MS & 2.5 | deneysel | Hayır | 157 | nesine | 1.5931 | 0.7481 | 0.0541 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 227 | meta | 1.6102 | 0.7754 | 0.0328 | — |
| MS & KG | deneysel | Hayır | 227 | motor | 1.6100 | 0.7755 | 0.0353 | — |
| MS & KG | deneysel | Hayır | 227 | nesine | 1.6145 | 0.7764 | 0.0314 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 199 | meta | 1.0224 | 0.6193 | 0.0540 | — |
| İY | deneysel | Hayır | 199 | motor | 1.0222 | 0.6192 | 0.0520 | — |
| İY | deneysel | Hayır | 199 | nesine | 1.0172 | 0.6170 | 0.0228 | — |
| İY 1.5 | deneysel | Hayır | 256 | meta | 0.6762 | 0.4832 | 0.0659 | — |
| İY 1.5 | deneysel | Hayır | 256 | motor | 0.6761 | 0.4831 | 0.0689 | — |
| İY 1.5 | deneysel | Hayır | 256 | nesine | 0.6883 | 0.4932 | 0.0672 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 113 | meta | 0.5920 | 0.3999 | 0.0511 | — |
| İY KG | deneysel | Hayır | 113 | motor | 0.5918 | 0.3998 | 0.0501 | — |
| İY KG | deneysel | Hayır | 113 | nesine | 0.6633 | 0.4351 | 0.1712 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 199 | meta | 1.9707 | 0.8265 | 0.0420 | — |
| İY/MS | deneysel | Hayır | 199 | motor | 1.9707 | 0.8262 | 0.0446 | — |
| İY/MS | deneysel | Hayır | 199 | nesine | 1.9876 | 0.8293 | 0.0604 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 98 | 0.6022 | 0.5666 | 0.4050 | 0.3801 |
| 2.5 | 196 | 0.7163 | 0.6696 | 0.5154 | 0.4759 |
| 2.5 & KG | 193 | 1.2358 | 1.1751 | 0.6696 | 0.6413 |
| 2Y | 200 | 1.0586 | 1.0481 | 0.6439 | 0.6345 |
| 2Y KG | 179 | 0.5934 | 0.5852 | 0.4035 | 0.3972 |
| 3.5 | 187 | 0.7025 | 0.6658 | 0.5026 | 0.4741 |
| 4.5 | 77 | 0.7300 | 0.6831 | 0.5126 | 0.4825 |
| KG | 197 | 0.6788 | 0.6583 | 0.4852 | 0.4658 |
| MS | 195 | 1.0061 | 0.9837 | 0.6032 | 0.5889 |
| MS & 2.5 | 179 | 1.6277 | 1.5845 | 0.7707 | 0.7534 |
| İY | 164 | 1.0399 | 1.0285 | 0.6306 | 0.6217 |
| İY 1.5 | 187 | 0.6988 | 0.6747 | 0.5028 | 0.4822 |
| İY KG | 131 | 0.5803 | 0.5683 | 0.3886 | 0.3788 |
| İY/MS | 164 | 1.9817 | 1.9601 | 0.8317 | 0.8207 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 98/157 | 71/98 | 72/98 | 72/98 | 0.6022 / 0.5666 / 0.6009 | 0.4050 / 0.3801 / 0.4005 |
| 2.5 | 196/340 | 111/196 | 125/196 | 126/196 | 0.7163 / 0.6696 / 0.6755 | 0.5154 / 0.4759 / 0.4792 |
| 2.5 & KG | 193/294 | 90/193 | 98/193 | 97/193 | 1.2358 / 1.1751 / 1.1814 | 0.6696 / 0.6413 / 0.6422 |
| 2Y | 200/371 | 93/200 | 89/200 | 89/200 | 1.0586 / 1.0481 / 1.0489 | 0.6439 / 0.6345 / 0.6347 |
| 2Y KG | 179/306 | 129/179 | 128/179 | 128/179 | 0.5934 / 0.5852 / 0.5895 | 0.4035 / 0.3972 / 0.4008 |
| 3.5 | 187/289 | 110/187 | 112/187 | 112/187 | 0.7025 / 0.6658 / 0.6778 | 0.5026 / 0.4741 / 0.4848 |
| 4.5 | 77/113 | 49/77 | 50/77 | 50/77 | 0.7300 / 0.6831 / 0.7847 | 0.5126 / 0.4825 / 0.5371 |
| Dep 1.5 | 0/258 | — | — | — | — | — |
| En Çok Gol Yarı | 0/289 | — | — | — | — | — |
| Ev 1.5 | 0/298 | — | — | — | — | — |
| Gol Aralığı | 0/296 | — | — | — | — | — |
| Hnd(+1) | 0/204 | — | — | — | — | — |
| Hnd(-1) | 0/271 | — | — | — | — | — |
| KG | 197/356 | 117/197 | 125/197 | 124/197 | 0.6788 / 0.6583 / 0.6556 | 0.4852 / 0.4658 / 0.4633 |
| MS | 195/361 | 107/195 | 100/195 | 100/195 | 1.0061 / 0.9837 / 0.9819 | 0.6032 / 0.5889 / 0.5884 |
| MS & 2.5 | 179/243 | 65/179 | 63/179 | 64/179 | 1.6277 / 1.5845 / 1.5817 | 0.7707 / 0.7534 / 0.7522 |
| MS & KG | 0/294 | — | — | — | — | — |
| İY | 164/199 | 75/164 | 77/164 | 77/164 | 1.0399 / 1.0285 / 1.0233 | 0.6306 / 0.6217 / 0.6187 |
| İY 1.5 | 187/311 | 101/187 | 109/187 | 110/187 | 0.6988 / 0.6747 / 0.6840 | 0.5028 / 0.4822 / 0.4906 |
| İY KG | 131/195 | 99/131 | 99/131 | 99/131 | 0.5803 / 0.5683 / 0.6259 | 0.3886 / 0.3788 / 0.4058 |
| İY/MS | 164/199 | 47/164 | 50/164 | 50/164 | 1.9817 / 1.9601 / 1.9757 | 0.8317 / 0.8207 / 0.8215 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 98 | 71/98 | 72/98 | 72/98 |
| 2.5 | 196 | 111/196 | 125/196 | 126/196 |
| 2.5 & KG | 193 | 90/193 | 98/193 | 97/193 |
| 2Y | 200 | 93/200 | 89/200 | 89/200 |
| 2Y KG | 179 | 129/179 | 128/179 | 128/179 |
| 3.5 | 187 | 110/187 | 112/187 | 112/187 |
| 4.5 | 77 | 49/77 | 50/77 | 50/77 |
| KG | 197 | 117/197 | 125/197 | 124/197 |
| MS | 195 | 107/195 | 100/195 | 100/195 |
| MS & 2.5 | 179 | 65/179 | 63/179 | 64/179 |
| İY | 164 | 75/164 | 77/164 | 77/164 |
| İY 1.5 | 187 | 101/187 | 109/187 | 110/187 |
| İY KG | 131 | 99/131 | 99/131 | 99/131 |
| İY/MS | 164 | 47/164 | 50/164 | 50/164 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 90 | 81.1% | 0.0662 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1075 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 59 | 62.7% | 0.0780 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 20 | 70.0% | 0.0561 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 164 | 55.5% | 0.0473 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 97 | 61.9% | 0.0923 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 30 | 50.0% | 0.0750 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 102 | 52.0% | 0.0335 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 94 | 44.7% | 0.0328 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 10 | 60.0% | 0.1935 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2713 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 23 | 65.2% | 0.1490 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 63 | 58.7% | 0.0814 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 130 | 40.8% | 0.0303 |
| 2Y | deneysel | Hayır | 2.2–3 | 69 | 33.3% | 0.0350 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 212 | 74.5% | 0.0237 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 22 | 54.5% | 0.1122 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 18 | 55.6% | 0.0601 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 92 | 60.9% | 0.1253 |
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
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 69 | 73.9% | 0.0296 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 59.3% | 0.0578 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 69 | 49.3% | 0.0933 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 31 | 61.3% | 0.0938 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 65 | 53.8% | 0.0758 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 158 | 44.9% | 0.0078 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 48 | 75.0% | 0.0378 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 63.0% | 0.0201 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 101 | 66.3% | 0.1447 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 68 | 52.9% | 0.0036 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 125 | 38.4% | 0.0852 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 98 | 39.8% | 0.0321 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 5 | 20.0% | 0.1584 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 63 | 68.3% | 0.0715 |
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
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 18 | 77.8% | 0.1439 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 53 | 54.7% | 0.0310 |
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
| KG | deneysel | Hayır | 1.5–1.8 | 90 | 62.2% | 0.0951 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 37 | 73.0% | 0.0235 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 53 | 56.6% | 0.0219 |
| MS | deneysel | Hayır | 1.5–1.8 | 78 | 52.6% | 0.0538 |
| MS | deneysel | Hayır | 1.8–2.2 | 88 | 39.8% | 0.0229 |
| MS | deneysel | Hayır | 2.2–3 | 12 | 25.0% | 0.1116 |
| MS | deneysel | Evet | 1–1.25 | 10 | 80.0% | 0.2645 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 7 | 57.1% | 0.3422 |
| MS | deneysel | Evet | 1.5–1.8 | 23 | 52.2% | 0.1286 |
| MS | deneysel | Evet | 1.8–2.2 | 34 | 44.1% | 0.0472 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3592 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.1451 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 26 | 57.7% | 0.1688 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 69 | 31.9% | 0.0835 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 39 | 23.1% | 0.0118 |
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
| MS & KG | deneysel | Hayır | 2.2–3 | 96 | 32.3% | 0.0220 |
| MS & KG | deneysel | Hayır | 3–5 | 102 | 28.4% | 0.0521 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 43 | 58.1% | 0.1471 |
| İY | deneysel | Hayır | 1.8–2.2 | 135 | 39.3% | 0.0217 |
| İY | deneysel | Hayır | 2.2–3 | 15 | 46.7% | 0.0949 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 57 | 63.2% | 0.0610 |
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
| İY/MS | deneysel | Hayır | 3–5 | 57 | 17.5% | 0.0838 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 157 | 115 | 42 | 73.2% | 100.0% |
| 1.5 | Temel motor | 157 | 115 | 42 | 73.2% | 100.0% |
| 1.5 | Nesine | 157 | 115 | 42 | 73.2% | 100.0% |
| 1.5 | İlk Motor | 98 | 71 | 27 | 72.4% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 98 | 72 | 26 | 73.5% | 100.0% |
| 2.5 | Meta | 340 | 202 | 138 | 59.4% | 100.0% |
| 2.5 | Temel motor | 340 | 202 | 138 | 59.4% | 100.0% |
| 2.5 | Nesine | 340 | 202 | 138 | 59.4% | 100.0% |
| 2.5 | İlk Motor | 196 | 111 | 85 | 56.6% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 196 | 125 | 71 | 63.8% | 100.0% |
| 2.5 & KG | Meta | 294 | 136 | 158 | 46.3% | 100.0% |
| 2.5 & KG | Temel motor | 294 | 136 | 158 | 46.3% | 100.0% |
| 2.5 & KG | Nesine | 294 | 135 | 159 | 45.9% | 100.0% |
| 2.5 & KG | İlk Motor | 193 | 90 | 103 | 46.6% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 193 | 98 | 95 | 50.8% | 100.0% |
| 2Y | Meta | 371 | 168 | 203 | 45.3% | 100.0% |
| 2Y | Temel motor | 371 | 168 | 203 | 45.3% | 100.0% |
| 2Y | Nesine | 371 | 169 | 202 | 45.6% | 100.0% |
| 2Y | İlk Motor | 200 | 93 | 107 | 46.5% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 200 | 89 | 111 | 44.5% | 100.0% |
| 2Y KG | Meta | 306 | 222 | 84 | 72.5% | 100.0% |
| 2Y KG | Temel motor | 306 | 222 | 84 | 72.5% | 100.0% |
| 2Y KG | Nesine | 306 | 222 | 84 | 72.5% | 100.0% |
| 2Y KG | İlk Motor | 179 | 129 | 50 | 72.1% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 179 | 128 | 51 | 71.5% | 100.0% |
| 3.5 | Meta | 289 | 178 | 111 | 61.6% | 100.0% |
| 3.5 | Temel motor | 289 | 178 | 111 | 61.6% | 100.0% |
| 3.5 | Nesine | 289 | 177 | 112 | 61.2% | 100.0% |
| 3.5 | İlk Motor | 187 | 110 | 77 | 58.8% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 187 | 112 | 75 | 59.9% | 100.0% |
| 4.5 | Meta | 113 | 76 | 37 | 67.3% | 100.0% |
| 4.5 | Temel motor | 113 | 76 | 37 | 67.3% | 100.0% |
| 4.5 | Nesine | 113 | 76 | 37 | 67.3% | 100.0% |
| 4.5 | İlk Motor | 77 | 49 | 28 | 63.6% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 77 | 50 | 27 | 64.9% | 100.0% |
| Dep 1.5 | Meta | 258 | 159 | 99 | 61.6% | 100.0% |
| Dep 1.5 | Temel motor | 258 | 159 | 99 | 61.6% | 100.0% |
| Dep 1.5 | Nesine | 258 | 154 | 104 | 59.7% | 100.0% |
| En Çok Gol Yarı | Meta | 289 | 135 | 154 | 46.7% | 100.0% |
| En Çok Gol Yarı | Temel motor | 289 | 135 | 154 | 46.7% | 100.0% |
| En Çok Gol Yarı | Nesine | 289 | 135 | 154 | 46.7% | 100.0% |
| Ev 1.5 | Meta | 298 | 194 | 104 | 65.1% | 100.0% |
| Ev 1.5 | Temel motor | 298 | 194 | 104 | 65.1% | 100.0% |
| Ev 1.5 | Nesine | 298 | 192 | 106 | 64.4% | 100.0% |
| Gol Aralığı | Meta | 296 | 117 | 179 | 39.5% | 100.0% |
| Gol Aralığı | Temel motor | 296 | 117 | 179 | 39.5% | 100.0% |
| Gol Aralığı | Nesine | 296 | 117 | 179 | 39.5% | 100.0% |
| Hnd(+1) | Meta | 204 | 123 | 81 | 60.3% | 100.0% |
| Hnd(+1) | Temel motor | 204 | 123 | 81 | 60.3% | 100.0% |
| Hnd(+1) | Nesine | 204 | 124 | 80 | 60.8% | 100.0% |
| Hnd(-1) | Meta | 271 | 149 | 122 | 55.0% | 100.0% |
| Hnd(-1) | Temel motor | 271 | 149 | 122 | 55.0% | 100.0% |
| Hnd(-1) | Nesine | 271 | 151 | 120 | 55.7% | 100.0% |
| KG | Meta | 356 | 217 | 139 | 61.0% | 100.0% |
| KG | Temel motor | 356 | 217 | 139 | 61.0% | 100.0% |
| KG | Nesine | 356 | 211 | 145 | 59.3% | 100.0% |
| KG | İlk Motor | 197 | 117 | 80 | 59.4% | 100.0% |
| KG | Temel motor (aynı maçlar) | 197 | 125 | 72 | 63.5% | 100.0% |
| MS | Meta | 361 | 185 | 176 | 51.2% | 100.0% |
| MS | Temel motor | 361 | 186 | 175 | 51.5% | 100.0% |
| MS | Nesine | 361 | 186 | 175 | 51.5% | 100.0% |
| MS | İlk Motor | 195 | 107 | 88 | 54.9% | 100.0% |
| MS | Temel motor (aynı maçlar) | 195 | 100 | 95 | 51.3% | 100.0% |
| MS | Pro | 84 | 47 | 37 | 56.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 84 | 45 | 39 | 53.6% | 100.0% |
| MS & 2.5 | Meta | 243 | 85 | 158 | 35.0% | 100.0% |
| MS & 2.5 | Temel motor | 243 | 85 | 158 | 35.0% | 100.0% |
| MS & 2.5 | Nesine | 243 | 86 | 157 | 35.4% | 100.0% |
| MS & 2.5 | İlk Motor | 179 | 65 | 114 | 36.3% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 179 | 63 | 116 | 35.2% | 100.0% |
| MS & KG | Meta | 294 | 93 | 201 | 31.6% | 100.0% |
| MS & KG | Temel motor | 294 | 93 | 201 | 31.6% | 100.0% |
| MS & KG | Nesine | 294 | 84 | 210 | 28.6% | 100.0% |
| İY | Meta | 199 | 90 | 109 | 45.2% | 100.0% |
| İY | Temel motor | 199 | 90 | 109 | 45.2% | 100.0% |
| İY | Nesine | 199 | 91 | 108 | 45.7% | 100.0% |
| İY | İlk Motor | 164 | 75 | 89 | 45.7% | 100.0% |
| İY | Temel motor (aynı maçlar) | 164 | 77 | 87 | 47.0% | 100.0% |
| İY 1.5 | Meta | 311 | 192 | 119 | 61.7% | 100.0% |
| İY 1.5 | Temel motor | 311 | 192 | 119 | 61.7% | 100.0% |
| İY 1.5 | Nesine | 311 | 193 | 118 | 62.1% | 100.0% |
| İY 1.5 | İlk Motor | 187 | 101 | 86 | 54.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 187 | 109 | 78 | 58.3% | 100.0% |
| İY KG | Meta | 195 | 150 | 45 | 76.9% | 100.0% |
| İY KG | Temel motor | 195 | 150 | 45 | 76.9% | 100.0% |
| İY KG | Nesine | 195 | 150 | 45 | 76.9% | 100.0% |
| İY KG | İlk Motor | 131 | 99 | 32 | 75.6% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 131 | 99 | 32 | 75.6% | 100.0% |
| İY/MS | Meta | 199 | 59 | 140 | 29.6% | 100.0% |
| İY/MS | Temel motor | 199 | 59 | 140 | 29.6% | 100.0% |
| İY/MS | Nesine | 199 | 59 | 140 | 29.6% | 100.0% |
| İY/MS | İlk Motor | 164 | 47 | 117 | 28.7% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 164 | 50 | 114 | 30.5% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
