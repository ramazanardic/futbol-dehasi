# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7086 tekil maç-pazar kaydı · 5860 sonuçlanan kayıt.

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
| 2.5 | deneysel | Hayır | 352 | meta | 0.6845 | 0.4906 | 0.0563 | — |
| 2.5 | deneysel | Hayır | 352 | motor | 0.6845 | 0.4906 | 0.0564 | — |
| 2.5 | deneysel | Hayır | 352 | nesine | 0.6978 | 0.5000 | 0.0674 | — |
| 2.5 & KG | deneysel | Hayır | 239 | meta | 1.1866 | 0.6461 | 0.0423 | — |
| 2.5 & KG | deneysel | Hayır | 239 | motor | 1.1865 | 0.6460 | 0.0456 | — |
| 2.5 & KG | deneysel | Hayır | 239 | nesine | 1.1961 | 0.6487 | 0.0251 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 312 | meta | 1.0513 | 0.6322 | 0.0390 | — |
| 2Y | deneysel | Hayır | 312 | motor | 1.0515 | 0.6322 | 0.0386 | — |
| 2Y | deneysel | Hayır | 312 | nesine | 1.0583 | 0.6337 | 0.0377 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 264 | meta | 0.5867 | 0.3984 | 0.0212 | — |
| 2Y KG | deneysel | Hayır | 264 | motor | 0.5866 | 0.3984 | 0.0213 | — |
| 2Y KG | deneysel | Hayır | 264 | nesine | 0.5996 | 0.4072 | 0.0802 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 229 | meta | 0.6755 | 0.4831 | 0.0705 | — |
| 3.5 | deneysel | Hayır | 229 | motor | 0.6753 | 0.4829 | 0.0703 | — |
| 3.5 | deneysel | Hayır | 229 | nesine | 0.6989 | 0.5019 | 0.1204 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 27 | meta | 0.7279 | 0.5258 | 0.1716 | — |
| 4.5 | deneysel | Hayır | 27 | motor | 0.7297 | 0.5272 | 0.1734 | — |
| 4.5 | deneysel | Hayır | 27 | nesine | 0.8351 | 0.5927 | 0.2828 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 207 | meta | 0.6543 | 0.4625 | 0.0222 | — |
| Dep 1.5 | deneysel | Hayır | 207 | motor | 0.6543 | 0.4625 | 0.0261 | — |
| Dep 1.5 | deneysel | Hayır | 207 | nesine | 0.6648 | 0.4710 | 0.0803 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 235 | meta | 1.0536 | 0.6344 | 0.0421 | — |
| En Çok Gol Yarı | deneysel | Hayır | 235 | motor | 1.0536 | 0.6344 | 0.0422 | — |
| En Çok Gol Yarı | deneysel | Hayır | 235 | nesine | 1.0532 | 0.6334 | 0.0197 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 256 | meta | 0.6481 | 0.4566 | 0.0582 | — |
| Ev 1.5 | deneysel | Hayır | 256 | motor | 0.6480 | 0.4566 | 0.0581 | — |
| Ev 1.5 | deneysel | Hayır | 256 | nesine | 0.6444 | 0.4539 | 0.0184 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 240 | meta | 1.2224 | 0.6814 | 0.0510 | — |
| Gol Aralığı | deneysel | Hayır | 240 | motor | 1.2223 | 0.6815 | 0.0523 | — |
| Gol Aralığı | deneysel | Hayır | 240 | nesine | 1.2262 | 0.6846 | 0.0791 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 159 | meta | 0.9171 | 0.5343 | 0.0486 | — |
| Hnd(+1) | deneysel | Hayır | 159 | motor | 0.9172 | 0.5344 | 0.0560 | — |
| Hnd(+1) | deneysel | Hayır | 159 | nesine | 0.9481 | 0.5487 | 0.0897 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 209 | meta | 0.9934 | 0.5897 | 0.0487 | — |
| Hnd(-1) | deneysel | Hayır | 209 | motor | 0.9935 | 0.5897 | 0.0488 | — |
| Hnd(-1) | deneysel | Hayır | 209 | nesine | 1.0192 | 0.6023 | 0.0758 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 292 | meta | 0.6683 | 0.4755 | 0.0380 | — |
| KG | deneysel | Hayır | 292 | motor | 0.6683 | 0.4755 | 0.0378 | — |
| KG | deneysel | Hayır | 292 | nesine | 0.6709 | 0.4777 | 0.0330 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 281 | meta | 0.9920 | 0.5955 | 0.0393 | — |
| MS | deneysel | Hayır | 281 | motor | 0.9918 | 0.5953 | 0.0398 | — |
| MS | deneysel | Hayır | 281 | nesine | 1.0026 | 0.6018 | 0.0830 | — |
| MS | deneysel | Evet | 92 | meta | 0.9786 | 0.5821 | 0.0980 | — |
| MS | deneysel | Evet | 92 | motor | 0.9774 | 0.5814 | 0.1215 | — |
| MS | deneysel | Evet | 92 | nesine | 0.9729 | 0.5775 | 0.1028 | — |
| MS | deneysel | Evet | 92 | pro | 0.9954 | 0.5949 | 0.0730 | — |
| MS & 2.5 | deneysel | Hayır | 167 | meta | 1.5904 | 0.7517 | 0.0652 | — |
| MS & 2.5 | deneysel | Hayır | 167 | motor | 1.5900 | 0.7515 | 0.0755 | — |
| MS & 2.5 | deneysel | Hayır | 167 | nesine | 1.5894 | 0.7490 | 0.0466 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 239 | meta | 1.6099 | 0.7751 | 0.0361 | — |
| MS & KG | deneysel | Hayır | 239 | motor | 1.6097 | 0.7751 | 0.0385 | — |
| MS & KG | deneysel | Hayır | 239 | nesine | 1.6138 | 0.7759 | 0.0309 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 208 | meta | 1.0220 | 0.6190 | 0.0442 | — |
| İY | deneysel | Hayır | 208 | motor | 1.0218 | 0.6190 | 0.0443 | — |
| İY | deneysel | Hayır | 208 | nesine | 1.0170 | 0.6169 | 0.0219 | — |
| İY 1.5 | deneysel | Hayır | 266 | meta | 0.6711 | 0.4783 | 0.0615 | — |
| İY 1.5 | deneysel | Hayır | 266 | motor | 0.6710 | 0.4782 | 0.0645 | — |
| İY 1.5 | deneysel | Hayır | 266 | nesine | 0.6817 | 0.4871 | 0.0618 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 117 | meta | 0.5803 | 0.3897 | 0.0451 | — |
| İY KG | deneysel | Hayır | 117 | motor | 0.5801 | 0.3895 | 0.0442 | — |
| İY KG | deneysel | Hayır | 117 | nesine | 0.6450 | 0.4212 | 0.1613 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 208 | meta | 1.9653 | 0.8264 | 0.0468 | — |
| İY/MS | deneysel | Hayır | 208 | motor | 1.9652 | 0.8261 | 0.0492 | — |
| İY/MS | deneysel | Hayır | 208 | nesine | 1.9817 | 0.8295 | 0.0613 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 106 | 0.6142 | 0.5766 | 0.4145 | 0.3890 |
| 2.5 | 205 | 0.7196 | 0.6686 | 0.5189 | 0.4749 |
| 2.5 & KG | 202 | 1.2386 | 1.1754 | 0.6715 | 0.6410 |
| 2Y | 209 | 1.0564 | 1.0461 | 0.6427 | 0.6332 |
| 2Y KG | 188 | 0.5897 | 0.5802 | 0.4004 | 0.3929 |
| 3.5 | 196 | 0.6907 | 0.6536 | 0.4919 | 0.4629 |
| 4.5 | 78 | 0.7224 | 0.6772 | 0.5064 | 0.4773 |
| KG | 206 | 0.6781 | 0.6584 | 0.4845 | 0.4659 |
| MS | 204 | 1.0149 | 0.9832 | 0.6098 | 0.5885 |
| MS & 2.5 | 188 | 1.6400 | 1.5841 | 0.7780 | 0.7546 |
| İY | 173 | 1.0449 | 1.0277 | 0.6343 | 0.6213 |
| İY 1.5 | 196 | 0.6940 | 0.6693 | 0.4982 | 0.4770 |
| İY KG | 135 | 0.5708 | 0.5589 | 0.3802 | 0.3705 |
| İY/MS | 173 | 1.9868 | 1.9540 | 0.8363 | 0.8209 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 106/168 | 76/106 | 77/106 | 77/106 | 0.6142 / 0.5766 / 0.6163 | 0.4145 / 0.3890 / 0.4124 |
| 2.5 | 205/352 | 114/205 | 131/205 | 132/205 | 0.7196 / 0.6686 / 0.6736 | 0.5189 / 0.4749 / 0.4775 |
| 2.5 & KG | 202/306 | 93/202 | 103/202 | 102/202 | 1.2386 / 1.1754 / 1.1809 | 0.6715 / 0.6410 / 0.6413 |
| 2Y | 209/383 | 99/209 | 94/209 | 94/209 | 1.0564 / 1.0461 / 1.0467 | 0.6427 / 0.6332 / 0.6332 |
| 2Y KG | 188/318 | 136/188 | 135/188 | 135/188 | 0.5897 / 0.5802 / 0.5814 | 0.4004 / 0.3929 / 0.3949 |
| 3.5 | 196/301 | 118/196 | 120/196 | 120/196 | 0.6907 / 0.6536 / 0.6621 | 0.4919 / 0.4629 / 0.4712 |
| 4.5 | 78/114 | 50/78 | 51/78 | 51/78 | 0.7224 / 0.6772 / 0.7760 | 0.5064 / 0.4773 / 0.5304 |
| Dep 1.5 | 0/269 | — | — | — | — | — |
| En Çok Gol Yarı | 0/301 | — | — | — | — | — |
| Ev 1.5 | 0/310 | — | — | — | — | — |
| Gol Aralığı | 0/308 | — | — | — | — | — |
| Hnd(+1) | 0/212 | — | — | — | — | — |
| Hnd(-1) | 0/282 | — | — | — | — | — |
| KG | 206/368 | 123/206 | 131/206 | 130/206 | 0.6781 / 0.6584 / 0.6549 | 0.4845 / 0.4659 / 0.4627 |
| MS | 204/373 | 110/204 | 105/204 | 105/204 | 1.0149 / 0.9832 / 0.9810 | 0.6098 / 0.5885 / 0.5877 |
| MS & 2.5 | 188/253 | 66/188 | 65/188 | 66/188 | 1.6400 / 1.5841 / 1.5808 | 0.7780 / 0.7546 / 0.7535 |
| MS & KG | 0/306 | — | — | — | — | — |
| İY | 173/208 | 77/173 | 81/173 | 81/173 | 1.0449 / 1.0277 / 1.0228 | 0.6343 / 0.6213 / 0.6186 |
| İY 1.5 | 196/321 | 108/196 | 116/196 | 117/196 | 0.6940 / 0.6693 / 0.6773 | 0.4982 / 0.4770 / 0.4842 |
| İY KG | 135/199 | 103/135 | 103/135 | 103/135 | 0.5708 / 0.5589 / 0.6112 | 0.3802 / 0.3705 / 0.3947 |
| İY/MS | 173/208 | 48/173 | 52/173 | 52/173 | 1.9868 / 1.9540 / 1.9693 | 0.8363 / 0.8209 / 0.8221 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 106 | 76/106 | 77/106 | 77/106 |
| 2.5 | 205 | 114/205 | 131/205 | 132/205 |
| 2.5 & KG | 202 | 93/202 | 103/202 | 102/202 |
| 2Y | 209 | 99/209 | 94/209 | 94/209 |
| 2Y KG | 188 | 136/188 | 135/188 | 135/188 |
| 3.5 | 196 | 118/196 | 120/196 | 120/196 |
| 4.5 | 78 | 50/78 | 51/78 | 51/78 |
| KG | 206 | 123/206 | 131/206 | 130/206 |
| MS | 204 | 110/204 | 105/204 | 105/204 |
| MS & 2.5 | 188 | 66/188 | 65/188 | 66/188 |
| İY | 173 | 77/173 | 81/173 | 81/173 |
| İY 1.5 | 196 | 108/196 | 116/196 | 117/196 |
| İY KG | 135 | 103/135 | 103/135 | 103/135 |
| İY/MS | 173 | 48/173 | 52/173 | 52/173 |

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
| 2.5 | deneysel | Hayır | 1–1.25 | 59 | 62.7% | 0.0780 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 20 | 70.0% | 0.0561 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 170 | 56.5% | 0.0502 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 103 | 60.2% | 0.0758 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 30 | 50.0% | 0.0750 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 104 | 52.9% | 0.0426 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 104 | 46.2% | 0.0473 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 10 | 60.0% | 0.1935 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2713 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 23 | 65.2% | 0.1490 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 64 | 59.4% | 0.0883 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 138 | 42.0% | 0.0173 |
| 2Y | deneysel | Hayır | 2.2–3 | 72 | 33.3% | 0.0352 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 223 | 74.9% | 0.0263 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 23 | 52.2% | 0.1366 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 18 | 55.6% | 0.0601 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 101 | 64.4% | 0.0920 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 32 | 68.8% | 0.0246 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 61 | 44.3% | 0.1645 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 35 | 60.0% | 0.0683 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 27 | 59.3% | 0.1716 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 75 | 74.7% | 0.0362 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 29 | 58.6% | 0.0636 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 71 | 50.7% | 0.0781 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 32 | 59.4% | 0.0745 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 65 | 53.8% | 0.0758 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 170 | 47.1% | 0.0293 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 50 | 74.0% | 0.0296 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 63.0% | 0.0201 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 108 | 64.8% | 0.1036 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 71 | 54.9% | 0.0237 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 134 | 41.0% | 0.0591 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 101 | 39.6% | 0.0348 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 5 | 20.0% | 0.1584 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 68 | 69.1% | 0.0790 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 20 | 65.0% | 0.0759 |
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
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 58 | 53.4% | 0.0341 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 68 | 41.2% | 0.0621 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 27 | 44.4% | 0.1185 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 23 | 60.9% | 0.1719 |
| KG | deneysel | Hayır | 1.25–1.3 | 21 | 66.7% | 0.0313 |
| KG | deneysel | Hayır | 1.3–1.5 | 148 | 60.1% | 0.0333 |
| KG | deneysel | Hayır | 1.5–1.8 | 100 | 62.0% | 0.0929 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 37 | 73.0% | 0.0235 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 53 | 56.6% | 0.0219 |
| MS | deneysel | Hayır | 1.5–1.8 | 80 | 52.5% | 0.0654 |
| MS | deneysel | Hayır | 1.8–2.2 | 89 | 39.3% | 0.0269 |
| MS | deneysel | Hayır | 2.2–3 | 13 | 23.1% | 0.1306 |
| MS | deneysel | Evet | 1–1.25 | 10 | 80.0% | 0.2645 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 8 | 62.5% | 0.3533 |
| MS | deneysel | Evet | 1.5–1.8 | 25 | 56.0% | 0.1166 |
| MS | deneysel | Evet | 1.8–2.2 | 39 | 43.6% | 0.0767 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3592 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.1451 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 27 | 55.6% | 0.1482 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 74 | 32.4% | 0.0938 |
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
| MS & KG | deneysel | Hayır | 1.5–1.8 | 7 | 42.9% | 0.0551 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 19 | 31.6% | 0.1673 |
| MS & KG | deneysel | Hayır | 2.2–3 | 101 | 33.7% | 0.0277 |
| MS & KG | deneysel | Hayır | 3–5 | 109 | 28.4% | 0.0526 |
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
| İY | deneysel | Hayır | 2.2–3 | 15 | 46.7% | 0.0949 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 63 | 65.1% | 0.0422 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 33 | 60.6% | 0.0490 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 125 | 59.2% | 0.0627 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 45 | 62.2% | 0.0946 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 117 | 74.4% | 0.0451 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 22 | 59.1% | 0.1238 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 33 | 24.2% | 0.1425 |
| İY/MS | deneysel | Hayır | 2.2–3 | 89 | 31.5% | 0.0813 |
| İY/MS | deneysel | Hayır | 3–5 | 61 | 18.0% | 0.0776 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 168 | 123 | 45 | 73.2% | 100.0% |
| 1.5 | Temel motor | 168 | 123 | 45 | 73.2% | 100.0% |
| 1.5 | Nesine | 168 | 123 | 45 | 73.2% | 100.0% |
| 1.5 | İlk Motor | 106 | 76 | 30 | 71.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 106 | 77 | 29 | 72.6% | 100.0% |
| 2.5 | Meta | 352 | 209 | 143 | 59.4% | 100.0% |
| 2.5 | Temel motor | 352 | 209 | 143 | 59.4% | 100.0% |
| 2.5 | Nesine | 352 | 209 | 143 | 59.4% | 100.0% |
| 2.5 | İlk Motor | 205 | 114 | 91 | 55.6% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 205 | 131 | 74 | 63.9% | 100.0% |
| 2.5 & KG | Meta | 306 | 144 | 162 | 47.1% | 100.0% |
| 2.5 & KG | Temel motor | 306 | 144 | 162 | 47.1% | 100.0% |
| 2.5 & KG | Nesine | 306 | 142 | 164 | 46.4% | 100.0% |
| 2.5 & KG | İlk Motor | 202 | 93 | 109 | 46.0% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 202 | 103 | 99 | 51.0% | 100.0% |
| 2Y | Meta | 383 | 175 | 208 | 45.7% | 100.0% |
| 2Y | Temel motor | 383 | 175 | 208 | 45.7% | 100.0% |
| 2Y | Nesine | 383 | 176 | 207 | 46.0% | 100.0% |
| 2Y | İlk Motor | 209 | 99 | 110 | 47.4% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 209 | 94 | 115 | 45.0% | 100.0% |
| 2Y KG | Meta | 318 | 231 | 87 | 72.6% | 100.0% |
| 2Y KG | Temel motor | 318 | 231 | 87 | 72.6% | 100.0% |
| 2Y KG | Nesine | 318 | 231 | 87 | 72.6% | 100.0% |
| 2Y KG | İlk Motor | 188 | 136 | 52 | 72.3% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 188 | 135 | 53 | 71.8% | 100.0% |
| 3.5 | Meta | 301 | 189 | 112 | 62.8% | 100.0% |
| 3.5 | Temel motor | 301 | 189 | 112 | 62.8% | 100.0% |
| 3.5 | Nesine | 301 | 188 | 113 | 62.5% | 100.0% |
| 3.5 | İlk Motor | 196 | 118 | 78 | 60.2% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 196 | 120 | 76 | 61.2% | 100.0% |
| 4.5 | Meta | 114 | 77 | 37 | 67.5% | 100.0% |
| 4.5 | Temel motor | 114 | 77 | 37 | 67.5% | 100.0% |
| 4.5 | Nesine | 114 | 77 | 37 | 67.5% | 100.0% |
| 4.5 | İlk Motor | 78 | 50 | 28 | 64.1% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 78 | 51 | 27 | 65.4% | 100.0% |
| Dep 1.5 | Meta | 269 | 167 | 102 | 62.1% | 100.0% |
| Dep 1.5 | Temel motor | 269 | 167 | 102 | 62.1% | 100.0% |
| Dep 1.5 | Nesine | 269 | 162 | 107 | 60.2% | 100.0% |
| En Çok Gol Yarı | Meta | 301 | 144 | 157 | 47.8% | 100.0% |
| En Çok Gol Yarı | Temel motor | 301 | 144 | 157 | 47.8% | 100.0% |
| En Çok Gol Yarı | Nesine | 301 | 144 | 157 | 47.8% | 100.0% |
| Ev 1.5 | Meta | 310 | 201 | 109 | 64.8% | 100.0% |
| Ev 1.5 | Temel motor | 310 | 201 | 109 | 64.8% | 100.0% |
| Ev 1.5 | Nesine | 310 | 198 | 112 | 63.9% | 100.0% |
| Gol Aralığı | Meta | 308 | 125 | 183 | 40.6% | 100.0% |
| Gol Aralığı | Temel motor | 308 | 125 | 183 | 40.6% | 100.0% |
| Gol Aralığı | Nesine | 308 | 125 | 183 | 40.6% | 100.0% |
| Hnd(+1) | Meta | 212 | 130 | 82 | 61.3% | 100.0% |
| Hnd(+1) | Temel motor | 212 | 130 | 82 | 61.3% | 100.0% |
| Hnd(+1) | Nesine | 212 | 131 | 81 | 61.8% | 100.0% |
| Hnd(-1) | Meta | 282 | 152 | 130 | 53.9% | 100.0% |
| Hnd(-1) | Temel motor | 282 | 152 | 130 | 53.9% | 100.0% |
| Hnd(-1) | Nesine | 282 | 154 | 128 | 54.6% | 100.0% |
| KG | Meta | 368 | 225 | 143 | 61.1% | 100.0% |
| KG | Temel motor | 368 | 225 | 143 | 61.1% | 100.0% |
| KG | Nesine | 368 | 219 | 149 | 59.5% | 100.0% |
| KG | İlk Motor | 206 | 123 | 83 | 59.7% | 100.0% |
| KG | Temel motor (aynı maçlar) | 206 | 131 | 75 | 63.6% | 100.0% |
| MS | Meta | 373 | 191 | 182 | 51.2% | 100.0% |
| MS | Temel motor | 373 | 192 | 181 | 51.5% | 100.0% |
| MS | Nesine | 373 | 192 | 181 | 51.5% | 100.0% |
| MS | İlk Motor | 204 | 110 | 94 | 53.9% | 100.0% |
| MS | Temel motor (aynı maçlar) | 204 | 105 | 99 | 51.5% | 100.0% |
| MS | Pro | 92 | 51 | 41 | 55.4% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 92 | 50 | 42 | 54.3% | 100.0% |
| MS & 2.5 | Meta | 253 | 88 | 165 | 34.8% | 100.0% |
| MS & 2.5 | Temel motor | 253 | 88 | 165 | 34.8% | 100.0% |
| MS & 2.5 | Nesine | 253 | 89 | 164 | 35.2% | 100.0% |
| MS & 2.5 | İlk Motor | 188 | 66 | 122 | 35.1% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 188 | 65 | 123 | 34.6% | 100.0% |
| MS & KG | Meta | 306 | 98 | 208 | 32.0% | 100.0% |
| MS & KG | Temel motor | 306 | 98 | 208 | 32.0% | 100.0% |
| MS & KG | Nesine | 306 | 89 | 217 | 29.1% | 100.0% |
| İY | Meta | 208 | 94 | 114 | 45.2% | 100.0% |
| İY | Temel motor | 208 | 94 | 114 | 45.2% | 100.0% |
| İY | Nesine | 208 | 95 | 113 | 45.7% | 100.0% |
| İY | İlk Motor | 173 | 77 | 96 | 44.5% | 100.0% |
| İY | Temel motor (aynı maçlar) | 173 | 81 | 92 | 46.8% | 100.0% |
| İY 1.5 | Meta | 321 | 200 | 121 | 62.3% | 100.0% |
| İY 1.5 | Temel motor | 321 | 200 | 121 | 62.3% | 100.0% |
| İY 1.5 | Nesine | 321 | 201 | 120 | 62.6% | 100.0% |
| İY 1.5 | İlk Motor | 196 | 108 | 88 | 55.1% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 196 | 116 | 80 | 59.2% | 100.0% |
| İY KG | Meta | 199 | 154 | 45 | 77.4% | 100.0% |
| İY KG | Temel motor | 199 | 154 | 45 | 77.4% | 100.0% |
| İY KG | Nesine | 199 | 154 | 45 | 77.4% | 100.0% |
| İY KG | İlk Motor | 135 | 103 | 32 | 76.3% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 135 | 103 | 32 | 76.3% | 100.0% |
| İY/MS | Meta | 208 | 61 | 147 | 29.3% | 100.0% |
| İY/MS | Temel motor | 208 | 61 | 147 | 29.3% | 100.0% |
| İY/MS | Nesine | 208 | 61 | 147 | 29.3% | 100.0% |
| İY/MS | İlk Motor | 173 | 48 | 125 | 27.7% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 173 | 52 | 121 | 30.1% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
