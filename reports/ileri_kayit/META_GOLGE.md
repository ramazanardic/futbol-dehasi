# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5369 tekil maç-pazar kaydı · 4046 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 54 | meta | 0.5094 | 0.3287 | 0.0824 | — |
| 1.5 | deneysel | Hayır | 54 | motor | 0.5089 | 0.3283 | 0.0665 | — |
| 1.5 | deneysel | Hayır | 54 | nesine | 0.5115 | 0.3299 | 0.1420 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 248 | meta | 0.6919 | 0.4982 | 0.0555 | — |
| 2.5 | deneysel | Hayır | 248 | motor | 0.6919 | 0.4982 | 0.0555 | — |
| 2.5 | deneysel | Hayır | 248 | nesine | 0.7063 | 0.5094 | 0.0973 | — |
| 2.5 & KG | deneysel | Hayır | 141 | meta | 1.2324 | 0.6655 | 0.0202 | — |
| 2.5 & KG | deneysel | Hayır | 141 | motor | 1.2330 | 0.6655 | 0.0267 | — |
| 2.5 & KG | deneysel | Hayır | 141 | nesine | 1.2551 | 0.6724 | 0.0719 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 198 | meta | 1.0708 | 0.6465 | 0.0509 | — |
| 2Y | deneysel | Hayır | 198 | motor | 1.0712 | 0.6467 | 0.0448 | — |
| 2Y | deneysel | Hayır | 198 | nesine | 1.0821 | 0.6504 | 0.0339 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 169 | meta | 0.5590 | 0.3721 | 0.0461 | — |
| 2Y KG | deneysel | Hayır | 169 | motor | 0.5591 | 0.3722 | 0.0465 | — |
| 2Y KG | deneysel | Hayır | 169 | nesine | 0.5623 | 0.3733 | 0.0465 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 134 | meta | 0.6864 | 0.4932 | 0.0922 | — |
| 3.5 | deneysel | Hayır | 134 | motor | 0.6861 | 0.4929 | 0.0916 | — |
| 3.5 | deneysel | Hayır | 134 | nesine | 0.7121 | 0.5136 | 0.1385 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 76 | meta | 0.6420 | 0.4477 | 0.1024 | — |
| 4.5 | yetersiz_ornek | Hayır | 76 | motor | 0.6420 | 0.4477 | 0.1024 | — |
| 4.5 | yetersiz_ornek | Hayır | 76 | nesine | 0.7124 | 0.4871 | 0.1886 | — |
| Dep 1.5 | deneysel | Hayır | 125 | meta | 0.6580 | 0.4666 | 0.0521 | — |
| Dep 1.5 | deneysel | Hayır | 125 | motor | 0.6580 | 0.4666 | 0.0617 | — |
| Dep 1.5 | deneysel | Hayır | 125 | nesine | 0.6685 | 0.4768 | 0.1070 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 137 | meta | 1.0809 | 0.6526 | 0.0106 | — |
| En Çok Gol Yarı | deneysel | Hayır | 137 | motor | 1.0809 | 0.6526 | 0.0104 | — |
| En Çok Gol Yarı | deneysel | Hayır | 137 | nesine | 1.0867 | 0.6555 | 0.0247 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 166 | meta | 0.6473 | 0.4564 | 0.1113 | — |
| Ev 1.5 | deneysel | Hayır | 166 | motor | 0.6473 | 0.4564 | 0.1113 | — |
| Ev 1.5 | deneysel | Hayır | 166 | nesine | 0.6423 | 0.4531 | 0.0469 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 141 | meta | 1.2286 | 0.6820 | 0.0511 | — |
| Gol Aralığı | deneysel | Hayır | 141 | motor | 1.2288 | 0.6820 | 0.0522 | — |
| Gol Aralığı | deneysel | Hayır | 141 | nesine | 1.2346 | 0.6855 | 0.0865 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 95 | meta | 0.9018 | 0.5255 | 0.0587 | — |
| Hnd(+1) | deneysel | Hayır | 95 | motor | 0.9019 | 0.5256 | 0.0592 | — |
| Hnd(+1) | deneysel | Hayır | 95 | nesine | 0.9296 | 0.5402 | 0.0992 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 125 | meta | 1.0146 | 0.6062 | 0.0414 | — |
| Hnd(-1) | deneysel | Hayır | 125 | motor | 1.0149 | 0.6063 | 0.0414 | — |
| Hnd(-1) | deneysel | Hayır | 125 | nesine | 1.0456 | 0.6200 | 0.0774 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 188 | meta | 0.6746 | 0.4817 | 0.0332 | — |
| KG | deneysel | Hayır | 188 | motor | 0.6746 | 0.4817 | 0.0364 | — |
| KG | deneysel | Hayır | 188 | nesine | 0.6817 | 0.4880 | 0.0474 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 212 | meta | 1.0234 | 0.6190 | 0.0575 | — |
| MS | deneysel | Hayır | 212 | motor | 1.0233 | 0.6190 | 0.0580 | — |
| MS | deneysel | Hayır | 212 | nesine | 1.0442 | 0.6317 | 0.0983 | — |
| MS | deneysel | Evet | 51 | meta | 0.9613 | 0.5706 | 0.1021 | — |
| MS | deneysel | Evet | 51 | motor | 0.9612 | 0.5716 | 0.1365 | — |
| MS | deneysel | Evet | 51 | nesine | 0.9487 | 0.5649 | 0.1024 | — |
| MS | deneysel | Evet | 51 | pro | 0.9743 | 0.5789 | 0.1246 | — |
| MS & 2.5 | deneysel | Hayır | 84 | meta | 1.6263 | 0.7674 | 0.1055 | — |
| MS & 2.5 | deneysel | Hayır | 84 | motor | 1.6261 | 0.7672 | 0.1050 | — |
| MS & 2.5 | deneysel | Hayır | 84 | nesine | 1.6297 | 0.7666 | 0.0830 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 141 | meta | 1.6176 | 0.7842 | 0.0262 | — |
| MS & KG | deneysel | Hayır | 141 | motor | 1.6169 | 0.7841 | 0.0269 | — |
| MS & KG | deneysel | Hayır | 141 | nesine | 1.6260 | 0.7882 | 0.0545 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 132 | meta | 1.0268 | 0.6228 | 0.0372 | — |
| İY | deneysel | Hayır | 132 | motor | 1.0266 | 0.6228 | 0.0342 | — |
| İY | deneysel | Hayır | 132 | nesine | 1.0237 | 0.6220 | 0.0484 | — |
| İY 1.5 | deneysel | Hayır | 172 | meta | 0.6818 | 0.4883 | 0.0518 | — |
| İY 1.5 | deneysel | Hayır | 172 | motor | 0.6817 | 0.4882 | 0.0563 | — |
| İY 1.5 | deneysel | Hayır | 172 | nesine | 0.6970 | 0.5007 | 0.0578 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 61 | meta | 0.5834 | 0.3929 | 0.0401 | — |
| İY KG | deneysel | Hayır | 61 | motor | 0.5832 | 0.3928 | 0.0389 | — |
| İY KG | deneysel | Hayır | 61 | nesine | 0.6579 | 0.4300 | 0.1564 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 132 | meta | 1.9960 | 0.8385 | 0.0805 | — |
| İY/MS | deneysel | Hayır | 132 | motor | 1.9960 | 0.8384 | 0.0803 | — |
| İY/MS | deneysel | Hayır | 132 | nesine | 2.0149 | 0.8436 | 0.0734 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 70 | 0.6389 | 0.5966 | 0.4341 | 0.4058 |
| 2.5 | 131 | 0.7275 | 0.6735 | 0.5264 | 0.4800 |
| 2.5 & KG | 129 | 1.2430 | 1.1751 | 0.6737 | 0.6402 |
| 2Y | 131 | 1.0597 | 1.0528 | 0.6472 | 0.6404 |
| 2Y KG | 116 | 0.5907 | 0.5794 | 0.4000 | 0.3907 |
| 3.5 | 123 | 0.7105 | 0.6715 | 0.5061 | 0.4792 |
| 4.5 | 44 | 0.7563 | 0.7159 | 0.5280 | 0.5132 |
| KG | 132 | 0.6859 | 0.6621 | 0.4915 | 0.4696 |
| MS | 127 | 1.0003 | 0.9872 | 0.6008 | 0.5937 |
| MS & 2.5 | 118 | 1.6407 | 1.5934 | 0.7816 | 0.7638 |
| İY | 103 | 1.0225 | 1.0289 | 0.6194 | 0.6228 |
| İY 1.5 | 123 | 0.6983 | 0.6812 | 0.5008 | 0.4883 |
| İY KG | 82 | 0.5626 | 0.5520 | 0.3729 | 0.3643 |
| İY/MS | 103 | 1.9585 | 1.9539 | 0.8247 | 0.8252 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 70/112 | 49/70 | 50/70 | 50/70 | 0.6389 / 0.5966 / 0.6486 | 0.4341 / 0.4058 / 0.4350 |
| 2.5 | 131/248 | 70/131 | 82/131 | 82/131 | 0.7275 / 0.6735 / 0.6789 | 0.5264 / 0.4800 / 0.4831 |
| 2.5 & KG | 129/208 | 58/129 | 64/129 | 63/129 | 1.2430 / 1.1751 / 1.1815 | 0.6737 / 0.6402 / 0.6399 |
| 2Y | 131/269 | 60/131 | 59/131 | 60/131 | 1.0597 / 1.0528 / 1.0554 | 0.6472 / 0.6404 / 0.6424 |
| 2Y KG | 116/223 | 85/116 | 85/116 | 85/116 | 0.5907 / 0.5794 / 0.5902 | 0.4000 / 0.3907 / 0.3966 |
| 3.5 | 123/206 | 74/123 | 72/123 | 72/123 | 0.7105 / 0.6715 / 0.6871 | 0.5061 / 0.4792 / 0.4923 |
| 4.5 | 44/76 | 27/44 | 27/44 | 27/44 | 0.7563 / 0.7159 / 0.8426 | 0.5280 / 0.5132 / 0.5827 |
| Dep 1.5 | 0/187 | — | — | — | — | — |
| En Çok Gol Yarı | 0/203 | — | — | — | — | — |
| Ev 1.5 | 0/220 | — | — | — | — | — |
| Gol Aralığı | 0/209 | — | — | — | — | — |
| Hnd(+1) | 0/148 | — | — | — | — | — |
| Hnd(-1) | 0/198 | — | — | — | — | — |
| KG | 132/264 | 77/132 | 81/132 | 79/132 | 0.6859 / 0.6621 / 0.6603 | 0.4915 / 0.4696 / 0.4682 |
| MS | 127/263 | 71/127 | 66/127 | 66/127 | 1.0003 / 0.9872 / 0.9858 | 0.6008 / 0.5937 / 0.5950 |
| MS & 2.5 | 118/170 | 39/118 | 40/118 | 41/118 | 1.6407 / 1.5934 / 1.5931 | 0.7816 / 0.7638 / 0.7649 |
| MS & KG | 0/208 | — | — | — | — | — |
| İY | 103/132 | 49/103 | 49/103 | 49/103 | 1.0225 / 1.0289 / 1.0253 | 0.6194 / 0.6228 / 0.6210 |
| İY 1.5 | 123/227 | 69/123 | 69/123 | 70/123 | 0.6983 / 0.6812 / 0.6955 | 0.5008 / 0.4883 / 0.5005 |
| İY KG | 82/143 | 63/82 | 63/82 | 63/82 | 0.5626 / 0.5520 / 0.6074 | 0.3729 / 0.3643 / 0.3894 |
| İY/MS | 103/132 | 30/103 | 31/103 | 31/103 | 1.9585 / 1.9539 / 1.9694 | 0.8247 / 0.8252 / 0.8272 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 70 | 49/70 | 50/70 | 50/70 |
| 2.5 | 131 | 70/131 | 82/131 | 82/131 |
| 2.5 & KG | 129 | 58/129 | 64/129 | 63/129 |
| 2Y | 131 | 60/131 | 59/131 | 60/131 |
| 2Y KG | 116 | 85/116 | 85/116 | 85/116 |
| 3.5 | 123 | 74/123 | 72/123 | 72/123 |
| 4.5 | 44 | 27/44 | 27/44 | 27/44 |
| KG | 132 | 77/132 | 81/132 | 79/132 |
| MS | 127 | 71/127 | 66/127 | 66/127 |
| MS & 2.5 | 118 | 39/118 | 40/118 | 41/118 |
| İY | 103 | 49/103 | 49/103 | 49/103 |
| İY 1.5 | 123 | 69/123 | 69/123 | 70/123 |
| İY KG | 82 | 63/82 | 63/82 | 63/82 |
| İY/MS | 103 | 30/103 | 31/103 | 31/103 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 49 | 81.6% | 0.0640 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3657 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 3 | 0.0% | 0.5963 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 37 | 67.6% | 0.0594 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 13 | 69.2% | 0.0487 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 127 | 51.2% | 0.0769 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 71 | 60.6% | 0.0817 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 17 | 52.9% | 0.0462 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 66 | 50.0% | 0.0167 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 57 | 35.1% | 0.0621 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 7 | 42.9% | 0.3204 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0043 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 15 | 66.7% | 0.1719 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 43 | 53.5% | 0.0402 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 92 | 39.1% | 0.0287 |
| 2Y | deneysel | Hayır | 2.2–3 | 38 | 34.2% | 0.0237 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 149 | 77.2% | 0.0520 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 10 | 60.0% | 0.0581 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 10 | 60.0% | 0.0628 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 58 | 62.1% | 0.1055 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 23 | 69.6% | 0.0329 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 37 | 43.2% | 0.1767 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 16 | 50.0% | 0.0288 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 63 | 66.7% | 0.0986 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 45 | 73.3% | 0.0266 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 18 | 61.1% | 0.0401 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 42 | 45.2% | 0.1337 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 20 | 65.0% | 0.1328 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 44 | 50.0% | 0.0396 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 93 | 41.9% | 0.0343 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 35 | 80.0% | 0.0881 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 19 | 52.6% | 0.1233 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 65 | 64.6% | 0.2295 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 47 | 57.4% | 0.0475 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 83 | 39.8% | 0.0708 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 55 | 41.8% | 0.0254 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 3 | 33.3% | 0.0256 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 43 | 72.1% | 0.0977 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 11 | 54.5% | 0.0802 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0938 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0659 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 7 | 42.9% | 0.3313 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 19 | 57.9% | 0.1943 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 12 | 75.0% | 0.1165 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 35 | 51.4% | 0.0533 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 41 | 46.3% | 0.0525 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 18 | 50.0% | 0.0967 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 13 | 61.5% | 0.1543 |
| KG | deneysel | Hayır | 1.25–1.3 | 16 | 62.5% | 0.0050 |
| KG | deneysel | Hayır | 1.3–1.5 | 99 | 57.6% | 0.0214 |
| KG | deneysel | Hayır | 1.5–1.8 | 60 | 63.3% | 0.1045 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 27 | 66.7% | 0.0600 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 44 | 54.5% | 0.0419 |
| MS | deneysel | Hayır | 1.5–1.8 | 60 | 46.7% | 0.1101 |
| MS | deneysel | Hayır | 1.8–2.2 | 63 | 34.9% | 0.0695 |
| MS | deneysel | Hayır | 2.2–3 | 9 | 22.2% | 0.1405 |
| MS | deneysel | Evet | 1–1.25 | 5 | 80.0% | 0.1156 |
| MS | deneysel | Evet | 1.25–1.3 | 2 | 100.0% | 0.3474 |
| MS | deneysel | Evet | 1.3–1.5 | 3 | 66.7% | 0.5035 |
| MS | deneysel | Evet | 1.5–1.8 | 17 | 52.9% | 0.0637 |
| MS | deneysel | Evet | 1.8–2.2 | 21 | 57.1% | 0.1579 |
| MS | deneysel | Evet | 2.2–3 | 3 | 33.3% | 0.0349 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4270 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 7 | 42.9% | 0.0478 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 16 | 50.0% | 0.0926 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 39 | 33.3% | 0.1768 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 20 | 25.0% | 0.0084 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5533 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1208 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 12 | 25.0% | 0.1408 |
| MS & KG | deneysel | Hayır | 2.2–3 | 60 | 26.7% | 0.0564 |
| MS & KG | deneysel | Hayır | 3–5 | 63 | 25.4% | 0.0219 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.1786 |
| İY | deneysel | Hayır | 1.5–1.8 | 27 | 55.6% | 0.1012 |
| İY | deneysel | Hayır | 1.8–2.2 | 93 | 39.8% | 0.0150 |
| İY | deneysel | Hayır | 2.2–3 | 8 | 50.0% | 0.1248 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 35 | 57.1% | 0.1157 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 24 | 54.2% | 0.1151 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 90 | 61.1% | 0.0074 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 23 | 60.9% | 0.0852 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 61 | 73.8% | 0.0401 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0599 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 14 | 42.9% | 0.2472 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 23 | 30.4% | 0.0826 |
| İY/MS | deneysel | Hayır | 2.2–3 | 59 | 23.7% | 0.0725 |
| İY/MS | deneysel | Hayır | 3–5 | 34 | 26.5% | 0.0326 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 112 | 81 | 31 | 72.3% | 100.0% |
| 1.5 | Temel motor | 112 | 81 | 31 | 72.3% | 100.0% |
| 1.5 | Nesine | 112 | 81 | 31 | 72.3% | 100.0% |
| 1.5 | İlk Motor | 70 | 49 | 21 | 70.0% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 70 | 50 | 20 | 71.4% | 100.0% |
| 2.5 | Meta | 248 | 142 | 106 | 57.3% | 100.0% |
| 2.5 | Temel motor | 248 | 142 | 106 | 57.3% | 100.0% |
| 2.5 | Nesine | 248 | 141 | 107 | 56.9% | 100.0% |
| 2.5 | İlk Motor | 131 | 70 | 61 | 53.4% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 131 | 82 | 49 | 62.6% | 100.0% |
| 2.5 & KG | Meta | 208 | 88 | 120 | 42.3% | 100.0% |
| 2.5 & KG | Temel motor | 208 | 88 | 120 | 42.3% | 100.0% |
| 2.5 & KG | Nesine | 208 | 87 | 121 | 41.8% | 100.0% |
| 2.5 & KG | İlk Motor | 129 | 58 | 71 | 45.0% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 129 | 64 | 65 | 49.6% | 100.0% |
| 2Y | Meta | 269 | 119 | 150 | 44.2% | 100.0% |
| 2Y | Temel motor | 269 | 119 | 150 | 44.2% | 100.0% |
| 2Y | Nesine | 269 | 122 | 147 | 45.4% | 100.0% |
| 2Y | İlk Motor | 131 | 60 | 71 | 45.8% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 131 | 59 | 72 | 45.0% | 100.0% |
| 2Y KG | Meta | 223 | 169 | 54 | 75.8% | 100.0% |
| 2Y KG | Temel motor | 223 | 169 | 54 | 75.8% | 100.0% |
| 2Y KG | Nesine | 223 | 169 | 54 | 75.8% | 100.0% |
| 2Y KG | İlk Motor | 116 | 85 | 31 | 73.3% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 116 | 85 | 31 | 73.3% | 100.0% |
| 3.5 | Meta | 206 | 130 | 76 | 63.1% | 100.0% |
| 3.5 | Temel motor | 206 | 130 | 76 | 63.1% | 100.0% |
| 3.5 | Nesine | 206 | 130 | 76 | 63.1% | 100.0% |
| 3.5 | İlk Motor | 123 | 74 | 49 | 60.2% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 123 | 72 | 51 | 58.5% | 100.0% |
| 4.5 | Meta | 76 | 51 | 25 | 67.1% | 100.0% |
| 4.5 | Temel motor | 76 | 51 | 25 | 67.1% | 100.0% |
| 4.5 | Nesine | 76 | 51 | 25 | 67.1% | 100.0% |
| 4.5 | İlk Motor | 44 | 27 | 17 | 61.4% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 44 | 27 | 17 | 61.4% | 100.0% |
| Dep 1.5 | Meta | 187 | 115 | 72 | 61.5% | 100.0% |
| Dep 1.5 | Temel motor | 187 | 115 | 72 | 61.5% | 100.0% |
| Dep 1.5 | Nesine | 187 | 111 | 76 | 59.4% | 100.0% |
| En Çok Gol Yarı | Meta | 203 | 90 | 113 | 44.3% | 100.0% |
| En Çok Gol Yarı | Temel motor | 203 | 90 | 113 | 44.3% | 100.0% |
| En Çok Gol Yarı | Nesine | 203 | 90 | 113 | 44.3% | 100.0% |
| Ev 1.5 | Meta | 220 | 145 | 75 | 65.9% | 100.0% |
| Ev 1.5 | Temel motor | 220 | 145 | 75 | 65.9% | 100.0% |
| Ev 1.5 | Nesine | 220 | 144 | 76 | 65.5% | 100.0% |
| Gol Aralığı | Meta | 209 | 86 | 123 | 41.1% | 100.0% |
| Gol Aralığı | Temel motor | 209 | 86 | 123 | 41.1% | 100.0% |
| Gol Aralığı | Nesine | 209 | 86 | 123 | 41.1% | 100.0% |
| Hnd(+1) | Meta | 148 | 92 | 56 | 62.2% | 100.0% |
| Hnd(+1) | Temel motor | 148 | 92 | 56 | 62.2% | 100.0% |
| Hnd(+1) | Nesine | 148 | 93 | 55 | 62.8% | 100.0% |
| Hnd(-1) | Meta | 198 | 107 | 91 | 54.0% | 100.0% |
| Hnd(-1) | Temel motor | 198 | 107 | 91 | 54.0% | 100.0% |
| Hnd(-1) | Nesine | 198 | 109 | 89 | 55.1% | 100.0% |
| KG | Meta | 264 | 159 | 105 | 60.2% | 100.0% |
| KG | Temel motor | 264 | 159 | 105 | 60.2% | 100.0% |
| KG | Nesine | 264 | 151 | 113 | 57.2% | 100.0% |
| KG | İlk Motor | 132 | 77 | 55 | 58.3% | 100.0% |
| KG | Temel motor (aynı maçlar) | 132 | 81 | 51 | 61.4% | 100.0% |
| MS | Meta | 263 | 129 | 134 | 49.0% | 100.0% |
| MS | Temel motor | 263 | 130 | 133 | 49.4% | 100.0% |
| MS | Nesine | 263 | 130 | 133 | 49.4% | 100.0% |
| MS | İlk Motor | 127 | 71 | 56 | 55.9% | 100.0% |
| MS | Temel motor (aynı maçlar) | 127 | 66 | 61 | 52.0% | 100.0% |
| MS | Pro | 51 | 30 | 21 | 58.8% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 51 | 31 | 20 | 60.8% | 100.0% |
| MS & 2.5 | Meta | 170 | 56 | 114 | 32.9% | 100.0% |
| MS & 2.5 | Temel motor | 170 | 56 | 114 | 32.9% | 100.0% |
| MS & 2.5 | Nesine | 170 | 57 | 113 | 33.5% | 100.0% |
| MS & 2.5 | İlk Motor | 118 | 39 | 79 | 33.1% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 118 | 40 | 78 | 33.9% | 100.0% |
| MS & KG | Meta | 208 | 60 | 148 | 28.8% | 100.0% |
| MS & KG | Temel motor | 208 | 60 | 148 | 28.8% | 100.0% |
| MS & KG | Nesine | 208 | 54 | 154 | 26.0% | 100.0% |
| İY | Meta | 132 | 59 | 73 | 44.7% | 100.0% |
| İY | Temel motor | 132 | 59 | 73 | 44.7% | 100.0% |
| İY | Nesine | 132 | 60 | 72 | 45.5% | 100.0% |
| İY | İlk Motor | 103 | 49 | 54 | 47.6% | 100.0% |
| İY | Temel motor (aynı maçlar) | 103 | 49 | 54 | 47.6% | 100.0% |
| İY 1.5 | Meta | 227 | 139 | 88 | 61.2% | 100.0% |
| İY 1.5 | Temel motor | 227 | 139 | 88 | 61.2% | 100.0% |
| İY 1.5 | Nesine | 227 | 140 | 87 | 61.7% | 100.0% |
| İY 1.5 | İlk Motor | 123 | 69 | 54 | 56.1% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 123 | 69 | 54 | 56.1% | 100.0% |
| İY KG | Meta | 143 | 112 | 31 | 78.3% | 100.0% |
| İY KG | Temel motor | 143 | 112 | 31 | 78.3% | 100.0% |
| İY KG | Nesine | 143 | 112 | 31 | 78.3% | 100.0% |
| İY KG | İlk Motor | 82 | 63 | 19 | 76.8% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 82 | 63 | 19 | 76.8% | 100.0% |
| İY/MS | Meta | 132 | 37 | 95 | 28.0% | 100.0% |
| İY/MS | Temel motor | 132 | 37 | 95 | 28.0% | 100.0% |
| İY/MS | Nesine | 132 | 37 | 95 | 28.0% | 100.0% |
| İY/MS | İlk Motor | 103 | 30 | 73 | 29.1% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 103 | 31 | 72 | 30.1% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
