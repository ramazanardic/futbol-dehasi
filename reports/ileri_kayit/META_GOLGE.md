# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7023 tekil maç-pazar kaydı · 4893 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 79 | meta | 0.4723 | 0.2957 | 0.1011 | — |
| 1.5 | deneysel | Hayır | 79 | motor | 0.4715 | 0.2951 | 0.1058 | — |
| 1.5 | deneysel | Hayır | 79 | nesine | 0.4487 | 0.2824 | 0.0844 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 297 | meta | 0.7018 | 0.5074 | 0.0683 | — |
| 2.5 | deneysel | Hayır | 297 | motor | 0.7019 | 0.5074 | 0.0684 | — |
| 2.5 | deneysel | Hayır | 297 | nesine | 0.7223 | 0.5228 | 0.0866 | — |
| 2.5 & KG | deneysel | Hayır | 184 | meta | 1.2353 | 0.6708 | 0.0293 | — |
| 2.5 & KG | deneysel | Hayır | 184 | motor | 1.2359 | 0.6709 | 0.0309 | — |
| 2.5 & KG | deneysel | Hayır | 184 | nesine | 1.2586 | 0.6803 | 0.0737 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 254 | meta | 1.0624 | 0.6402 | 0.0448 | — |
| 2Y | deneysel | Hayır | 254 | motor | 1.0626 | 0.6403 | 0.0449 | — |
| 2Y | deneysel | Hayır | 254 | nesine | 1.0702 | 0.6423 | 0.0436 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 212 | meta | 0.5643 | 0.3772 | 0.0466 | — |
| 2Y KG | deneysel | Hayır | 212 | motor | 0.5644 | 0.3772 | 0.0471 | — |
| 2Y KG | deneysel | Hayır | 212 | nesine | 0.5679 | 0.3786 | 0.0484 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 176 | meta | 0.6979 | 0.5032 | 0.0782 | — |
| 3.5 | deneysel | Hayır | 176 | motor | 0.6977 | 0.5030 | 0.0778 | — |
| 3.5 | deneysel | Hayır | 176 | nesine | 0.7319 | 0.5287 | 0.1331 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 7 | meta | 0.4573 | 0.2785 | 0.1081 | — |
| 4.5 | deneysel | Hayır | 7 | motor | 0.4563 | 0.2777 | 0.1058 | — |
| 4.5 | deneysel | Hayır | 7 | nesine | 0.4297 | 0.2602 | 0.1293 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 164 | meta | 0.6555 | 0.4641 | 0.0315 | — |
| Dep 1.5 | deneysel | Hayır | 164 | motor | 0.6555 | 0.4641 | 0.0388 | — |
| Dep 1.5 | deneysel | Hayır | 164 | nesine | 0.6619 | 0.4707 | 0.0930 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 181 | meta | 1.0700 | 0.6457 | 0.0111 | — |
| En Çok Gol Yarı | deneysel | Hayır | 181 | motor | 1.0700 | 0.6457 | 0.0112 | — |
| En Çok Gol Yarı | deneysel | Hayır | 181 | nesine | 1.0725 | 0.6467 | 0.0120 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 207 | meta | 0.6632 | 0.4710 | 0.0776 | — |
| Ev 1.5 | deneysel | Hayır | 207 | motor | 0.6631 | 0.4710 | 0.0775 | — |
| Ev 1.5 | deneysel | Hayır | 207 | nesine | 0.6654 | 0.4731 | 0.0339 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 185 | meta | 1.2398 | 0.6875 | 0.0508 | — |
| Gol Aralığı | deneysel | Hayır | 185 | motor | 1.2400 | 0.6876 | 0.0520 | — |
| Gol Aralığı | deneysel | Hayır | 185 | nesine | 1.2487 | 0.6921 | 0.0832 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 128 | meta | 0.9201 | 0.5366 | 0.0633 | — |
| Hnd(+1) | deneysel | Hayır | 128 | motor | 0.9203 | 0.5367 | 0.0641 | — |
| Hnd(+1) | deneysel | Hayır | 128 | nesine | 0.9540 | 0.5518 | 0.0953 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 164 | meta | 1.0056 | 0.5978 | 0.0424 | — |
| Hnd(-1) | deneysel | Hayır | 164 | motor | 1.0059 | 0.5979 | 0.0425 | — |
| Hnd(-1) | deneysel | Hayır | 164 | nesine | 1.0336 | 0.6102 | 0.0768 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 237 | meta | 0.6758 | 0.4829 | 0.0223 | — |
| KG | deneysel | Hayır | 237 | motor | 0.6758 | 0.4829 | 0.0248 | — |
| KG | deneysel | Hayır | 237 | nesine | 0.6841 | 0.4903 | 0.0380 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 248 | meta | 1.0053 | 0.6051 | 0.0390 | — |
| MS | deneysel | Hayır | 248 | motor | 1.0052 | 0.6051 | 0.0395 | — |
| MS | deneysel | Hayır | 248 | nesine | 1.0189 | 0.6133 | 0.0797 | — |
| MS | deneysel | Evet | 70 | meta | 0.9974 | 0.5955 | 0.0624 | — |
| MS | deneysel | Evet | 70 | motor | 0.9985 | 0.5967 | 0.1173 | — |
| MS | deneysel | Evet | 70 | nesine | 0.9978 | 0.5949 | 0.0993 | — |
| MS | deneysel | Evet | 70 | pro | 1.0054 | 0.6021 | 0.0771 | — |
| MS & 2.5 | deneysel | Hayır | 121 | meta | 1.6534 | 0.7783 | 0.0264 | — |
| MS & 2.5 | deneysel | Hayır | 121 | motor | 1.6535 | 0.7782 | 0.0394 | — |
| MS & 2.5 | deneysel | Hayır | 121 | nesine | 1.6587 | 0.7787 | 0.0224 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 184 | meta | 1.6360 | 0.7882 | 0.0326 | — |
| MS & KG | deneysel | Hayır | 184 | motor | 1.6358 | 0.7882 | 0.0332 | — |
| MS & KG | deneysel | Hayır | 184 | nesine | 1.6440 | 0.7915 | 0.0452 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 168 | meta | 1.0322 | 0.6260 | 0.0414 | — |
| İY | deneysel | Hayır | 168 | motor | 1.0320 | 0.6259 | 0.0415 | — |
| İY | deneysel | Hayır | 168 | nesine | 1.0295 | 0.6253 | 0.0255 | — |
| İY 1.5 | deneysel | Hayır | 215 | meta | 0.6885 | 0.4948 | 0.0757 | — |
| İY 1.5 | deneysel | Hayır | 215 | motor | 0.6883 | 0.4947 | 0.0793 | — |
| İY 1.5 | deneysel | Hayır | 215 | nesine | 0.7060 | 0.5092 | 0.0799 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 93 | meta | 0.6055 | 0.4125 | 0.0664 | — |
| İY KG | deneysel | Hayır | 93 | motor | 0.6053 | 0.4124 | 0.0653 | — |
| İY KG | deneysel | Hayır | 93 | nesine | 0.6884 | 0.4543 | 0.1705 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 168 | meta | 2.0093 | 0.8411 | 0.0593 | — |
| İY/MS | deneysel | Hayır | 168 | motor | 2.0097 | 0.8410 | 0.0590 | — |
| İY/MS | deneysel | Hayır | 168 | nesine | 2.0293 | 0.8461 | 0.0734 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 87 | 0.5735 | 0.5429 | 0.3793 | 0.3582 |
| 2.5 | 166 | 0.7386 | 0.6862 | 0.5358 | 0.4919 |
| 2.5 & KG | 163 | 1.2683 | 1.1994 | 0.6868 | 0.6542 |
| 2Y | 169 | 1.0747 | 1.0614 | 0.6546 | 0.6441 |
| 2Y KG | 150 | 0.5802 | 0.5698 | 0.3905 | 0.3821 |
| 3.5 | 157 | 0.7106 | 0.6729 | 0.5087 | 0.4802 |
| 4.5 | 60 | 0.6895 | 0.6456 | 0.4732 | 0.4484 |
| KG | 167 | 0.6890 | 0.6658 | 0.4947 | 0.4731 |
| MS | 165 | 1.0320 | 1.0053 | 0.6207 | 0.6047 |
| MS & 2.5 | 151 | 1.6887 | 1.6340 | 0.7991 | 0.7773 |
| İY | 136 | 1.0549 | 1.0381 | 0.6402 | 0.6280 |
| İY 1.5 | 157 | 0.7025 | 0.6874 | 0.5056 | 0.4943 |
| İY KG | 111 | 0.5814 | 0.5754 | 0.3904 | 0.3855 |
| İY/MS | 136 | 2.0254 | 1.9974 | 0.8504 | 0.8363 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 87/137 | 65/87 | 66/87 | 66/87 | 0.5735 / 0.5429 / 0.5649 | 0.3793 / 0.3582 / 0.3706 |
| 2.5 | 166/297 | 90/166 | 102/166 | 102/166 | 0.7386 / 0.6862 / 0.6979 | 0.5358 / 0.4919 / 0.5002 |
| 2.5 & KG | 163/251 | 71/163 | 79/163 | 78/163 | 1.2683 / 1.1994 / 1.2110 | 0.6868 / 0.6542 / 0.6580 |
| 2Y | 169/325 | 75/169 | 72/169 | 72/169 | 1.0747 / 1.0614 / 1.0632 | 0.6546 / 0.6441 / 0.6450 |
| 2Y KG | 150/266 | 111/150 | 111/150 | 111/150 | 0.5802 / 0.5698 / 0.5711 | 0.3905 / 0.3821 / 0.3820 |
| 3.5 | 157/248 | 91/157 | 95/157 | 94/157 | 0.7106 / 0.6729 / 0.6894 | 0.5087 / 0.4802 / 0.4940 |
| 4.5 | 60/94 | 41/60 | 41/60 | 41/60 | 0.6895 / 0.6456 / 0.7342 | 0.4732 / 0.4484 / 0.4936 |
| Dep 1.5 | 0/226 | — | — | — | — | — |
| En Çok Gol Yarı | 0/247 | — | — | — | — | — |
| Ev 1.5 | 0/261 | — | — | — | — | — |
| Gol Aralığı | 0/253 | — | — | — | — | — |
| Hnd(+1) | 0/181 | — | — | — | — | — |
| Hnd(-1) | 0/237 | — | — | — | — | — |
| KG | 167/313 | 96/167 | 102/167 | 101/167 | 0.6890 / 0.6658 / 0.6669 | 0.4947 / 0.4731 / 0.4741 |
| MS | 165/318 | 87/165 | 81/165 | 81/165 | 1.0320 / 1.0053 / 1.0067 | 0.6207 / 0.6047 / 0.6063 |
| MS & 2.5 | 151/207 | 49/151 | 48/151 | 49/151 | 1.6887 / 1.6340 / 1.6368 | 0.7991 / 0.7773 / 0.7793 |
| MS & KG | 0/251 | — | — | — | — | — |
| İY | 136/168 | 60/136 | 62/136 | 63/136 | 1.0549 / 1.0381 / 1.0353 | 0.6402 / 0.6280 / 0.6263 |
| İY 1.5 | 157/270 | 85/157 | 88/157 | 89/157 | 0.7025 / 0.6874 / 0.7026 | 0.5056 / 0.4943 / 0.5076 |
| İY KG | 111/175 | 83/111 | 83/111 | 83/111 | 0.5814 / 0.5754 / 0.6402 | 0.3904 / 0.3855 / 0.4166 |
| İY/MS | 136/168 | 35/136 | 38/136 | 38/136 | 2.0254 / 1.9974 / 2.0159 | 0.8504 / 0.8363 / 0.8393 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 87 | 65/87 | 66/87 | 66/87 |
| 2.5 | 166 | 90/166 | 102/166 | 102/166 |
| 2.5 & KG | 163 | 71/163 | 79/163 | 78/163 |
| 2Y | 169 | 75/169 | 72/169 | 72/169 |
| 2Y KG | 150 | 111/150 | 111/150 | 111/150 |
| 3.5 | 157 | 91/157 | 95/157 | 94/157 |
| 4.5 | 60 | 41/60 | 41/60 | 41/60 |
| KG | 167 | 96/167 | 102/167 | 101/167 |
| MS | 165 | 87/165 | 81/165 | 81/165 |
| MS & 2.5 | 151 | 49/151 | 48/151 | 49/151 |
| İY | 136 | 60/136 | 62/136 | 63/136 |
| İY 1.5 | 157 | 85/157 | 88/157 | 89/157 |
| İY KG | 111 | 83/111 | 83/111 | 83/111 |
| İY/MS | 136 | 35/136 | 38/136 | 38/136 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 72 | 84.7% | 0.0965 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6034 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 46 | 56.5% | 0.1434 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 18 | 66.7% | 0.0246 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 150 | 52.0% | 0.0682 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 83 | 61.4% | 0.0892 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 23 | 43.5% | 0.1393 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 87 | 48.3% | 0.0362 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 73 | 38.4% | 0.0309 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 8 | 50.0% | 0.3038 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 17 | 70.6% | 0.1963 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 56 | 57.1% | 0.0666 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 111 | 38.7% | 0.0301 |
| 2Y | deneysel | Hayır | 2.2–3 | 58 | 31.0% | 0.0576 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 180 | 77.2% | 0.0522 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 20 | 60.0% | 0.0564 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 12 | 58.3% | 0.1339 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 73 | 58.9% | 0.1404 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 27 | 70.4% | 0.0407 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 52 | 46.2% | 0.1468 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 24 | 66.7% | 0.1359 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 7 | 85.7% | 0.1081 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 55 | 76.4% | 0.0586 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 24 | 58.3% | 0.0658 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 57 | 47.4% | 0.1118 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 28 | 64.3% | 0.1257 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 54 | 51.9% | 0.0566 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 127 | 43.3% | 0.0178 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 42 | 71.4% | 0.0206 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 20 | 50.0% | 0.1501 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 87 | 65.5% | 0.1651 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 58 | 50.0% | 0.0268 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 103 | 38.8% | 0.0807 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 78 | 43.6% | 0.0196 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.1088 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 54 | 66.7% | 0.0956 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 18 | 66.7% | 0.0993 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 29 | 58.6% | 0.0446 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.0929 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.2397 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 27 | 63.0% | 0.1650 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 16 | 75.0% | 0.1162 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 46 | 54.3% | 0.0264 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 53 | 41.5% | 0.0889 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 22 | 54.5% | 0.1407 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 18 | 55.6% | 0.2176 |
| KG | deneysel | Hayır | 1.25–1.3 | 19 | 68.4% | 0.0513 |
| KG | deneysel | Hayır | 1.3–1.5 | 126 | 56.3% | 0.0441 |
| KG | deneysel | Hayır | 1.5–1.8 | 74 | 63.5% | 0.1067 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 32 | 71.9% | 0.0179 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 50 | 54.0% | 0.0469 |
| MS | deneysel | Hayır | 1.5–1.8 | 71 | 52.1% | 0.0628 |
| MS | deneysel | Hayır | 1.8–2.2 | 76 | 34.2% | 0.0766 |
| MS | deneysel | Hayır | 2.2–3 | 10 | 20.0% | 0.1623 |
| MS | deneysel | Evet | 1–1.25 | 7 | 71.4% | 0.2456 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 5 | 60.0% | 0.2716 |
| MS | deneysel | Evet | 1.5–1.8 | 20 | 50.0% | 0.0770 |
| MS | deneysel | Evet | 1.8–2.2 | 28 | 50.0% | 0.0807 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.0238 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 20 | 50.0% | 0.0913 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 56 | 33.9% | 0.0740 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 31 | 19.4% | 0.0486 |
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
| MS & KG | deneysel | Hayır | 2.2–3 | 77 | 26.0% | 0.0474 |
| MS & KG | deneysel | Hayır | 3–5 | 86 | 24.4% | 0.0119 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 33 | 54.5% | 0.1094 |
| İY | deneysel | Hayır | 1.8–2.2 | 119 | 39.5% | 0.0189 |
| İY | deneysel | Hayır | 2.2–3 | 11 | 36.4% | 0.0076 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 44 | 59.1% | 0.1008 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 51.9% | 0.1386 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 112 | 58.9% | 0.0441 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 32 | 62.5% | 0.0989 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 93 | 72.0% | 0.0664 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 17 | 47.1% | 0.1625 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 28 | 25.0% | 0.1334 |
| İY/MS | deneysel | Hayır | 2.2–3 | 72 | 29.2% | 0.0662 |
| İY/MS | deneysel | Hayır | 3–5 | 48 | 18.8% | 0.0776 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 137 | 103 | 34 | 75.2% | 100.0% |
| 1.5 | Temel motor | 137 | 103 | 34 | 75.2% | 100.0% |
| 1.5 | Nesine | 137 | 103 | 34 | 75.2% | 100.0% |
| 1.5 | İlk Motor | 87 | 65 | 22 | 74.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 87 | 66 | 21 | 75.9% | 100.0% |
| 2.5 | Meta | 297 | 167 | 130 | 56.2% | 100.0% |
| 2.5 | Temel motor | 297 | 167 | 130 | 56.2% | 100.0% |
| 2.5 | Nesine | 297 | 166 | 131 | 55.9% | 100.0% |
| 2.5 | İlk Motor | 166 | 90 | 76 | 54.2% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 166 | 102 | 64 | 61.4% | 100.0% |
| 2.5 & KG | Meta | 251 | 106 | 145 | 42.2% | 100.0% |
| 2.5 & KG | Temel motor | 251 | 106 | 145 | 42.2% | 100.0% |
| 2.5 & KG | Nesine | 251 | 105 | 146 | 41.8% | 100.0% |
| 2.5 & KG | İlk Motor | 163 | 71 | 92 | 43.6% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 163 | 79 | 84 | 48.5% | 100.0% |
| 2Y | Meta | 325 | 143 | 182 | 44.0% | 100.0% |
| 2Y | Temel motor | 325 | 143 | 182 | 44.0% | 100.0% |
| 2Y | Nesine | 325 | 145 | 180 | 44.6% | 100.0% |
| 2Y | İlk Motor | 169 | 75 | 94 | 44.4% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 169 | 72 | 97 | 42.6% | 100.0% |
| 2Y KG | Meta | 266 | 200 | 66 | 75.2% | 100.0% |
| 2Y KG | Temel motor | 266 | 200 | 66 | 75.2% | 100.0% |
| 2Y KG | Nesine | 266 | 200 | 66 | 75.2% | 100.0% |
| 2Y KG | İlk Motor | 150 | 111 | 39 | 74.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 150 | 111 | 39 | 74.0% | 100.0% |
| 3.5 | Meta | 248 | 156 | 92 | 62.9% | 100.0% |
| 3.5 | Temel motor | 248 | 156 | 92 | 62.9% | 100.0% |
| 3.5 | Nesine | 248 | 154 | 94 | 62.1% | 100.0% |
| 3.5 | İlk Motor | 157 | 91 | 66 | 58.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 157 | 95 | 62 | 60.5% | 100.0% |
| 4.5 | Meta | 94 | 67 | 27 | 71.3% | 100.0% |
| 4.5 | Temel motor | 94 | 67 | 27 | 71.3% | 100.0% |
| 4.5 | Nesine | 94 | 67 | 27 | 71.3% | 100.0% |
| 4.5 | İlk Motor | 60 | 41 | 19 | 68.3% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 60 | 41 | 19 | 68.3% | 100.0% |
| Dep 1.5 | Meta | 226 | 140 | 86 | 61.9% | 100.0% |
| Dep 1.5 | Temel motor | 226 | 140 | 86 | 61.9% | 100.0% |
| Dep 1.5 | Nesine | 226 | 135 | 91 | 59.7% | 100.0% |
| En Çok Gol Yarı | Meta | 247 | 112 | 135 | 45.3% | 100.0% |
| En Çok Gol Yarı | Temel motor | 247 | 112 | 135 | 45.3% | 100.0% |
| En Çok Gol Yarı | Nesine | 247 | 112 | 135 | 45.3% | 100.0% |
| Ev 1.5 | Meta | 261 | 164 | 97 | 62.8% | 100.0% |
| Ev 1.5 | Temel motor | 261 | 164 | 97 | 62.8% | 100.0% |
| Ev 1.5 | Nesine | 261 | 163 | 98 | 62.5% | 100.0% |
| Gol Aralığı | Meta | 253 | 104 | 149 | 41.1% | 100.0% |
| Gol Aralığı | Temel motor | 253 | 104 | 149 | 41.1% | 100.0% |
| Gol Aralığı | Nesine | 253 | 104 | 149 | 41.1% | 100.0% |
| Hnd(+1) | Meta | 181 | 112 | 69 | 61.9% | 100.0% |
| Hnd(+1) | Temel motor | 181 | 112 | 69 | 61.9% | 100.0% |
| Hnd(+1) | Nesine | 181 | 113 | 68 | 62.4% | 100.0% |
| Hnd(-1) | Meta | 237 | 129 | 108 | 54.4% | 100.0% |
| Hnd(-1) | Temel motor | 237 | 129 | 108 | 54.4% | 100.0% |
| Hnd(-1) | Nesine | 237 | 131 | 106 | 55.3% | 100.0% |
| KG | Meta | 313 | 187 | 126 | 59.7% | 100.0% |
| KG | Temel motor | 313 | 187 | 126 | 59.7% | 100.0% |
| KG | Nesine | 313 | 181 | 132 | 57.8% | 100.0% |
| KG | İlk Motor | 167 | 96 | 71 | 57.5% | 100.0% |
| KG | Temel motor (aynı maçlar) | 167 | 102 | 65 | 61.1% | 100.0% |
| MS | Meta | 318 | 157 | 161 | 49.4% | 100.0% |
| MS | Temel motor | 318 | 158 | 160 | 49.7% | 100.0% |
| MS | Nesine | 318 | 158 | 160 | 49.7% | 100.0% |
| MS | İlk Motor | 165 | 87 | 78 | 52.7% | 100.0% |
| MS | Temel motor (aynı maçlar) | 165 | 81 | 84 | 49.1% | 100.0% |
| MS | Pro | 70 | 38 | 32 | 54.3% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 70 | 38 | 32 | 54.3% | 100.0% |
| MS & 2.5 | Meta | 207 | 67 | 140 | 32.4% | 100.0% |
| MS & 2.5 | Temel motor | 207 | 67 | 140 | 32.4% | 100.0% |
| MS & 2.5 | Nesine | 207 | 68 | 139 | 32.9% | 100.0% |
| MS & 2.5 | İlk Motor | 151 | 49 | 102 | 32.5% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 151 | 48 | 103 | 31.8% | 100.0% |
| MS & KG | Meta | 251 | 71 | 180 | 28.3% | 100.0% |
| MS & KG | Temel motor | 251 | 71 | 180 | 28.3% | 100.0% |
| MS & KG | Nesine | 251 | 65 | 186 | 25.9% | 100.0% |
| İY | Meta | 168 | 73 | 95 | 43.5% | 100.0% |
| İY | Temel motor | 168 | 73 | 95 | 43.5% | 100.0% |
| İY | Nesine | 168 | 75 | 93 | 44.6% | 100.0% |
| İY | İlk Motor | 136 | 60 | 76 | 44.1% | 100.0% |
| İY | Temel motor (aynı maçlar) | 136 | 62 | 74 | 45.6% | 100.0% |
| İY 1.5 | Meta | 270 | 163 | 107 | 60.4% | 100.0% |
| İY 1.5 | Temel motor | 270 | 163 | 107 | 60.4% | 100.0% |
| İY 1.5 | Nesine | 270 | 164 | 106 | 60.7% | 100.0% |
| İY 1.5 | İlk Motor | 157 | 85 | 72 | 54.1% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 157 | 88 | 69 | 56.1% | 100.0% |
| İY KG | Meta | 175 | 134 | 41 | 76.6% | 100.0% |
| İY KG | Temel motor | 175 | 134 | 41 | 76.6% | 100.0% |
| İY KG | Nesine | 175 | 134 | 41 | 76.6% | 100.0% |
| İY KG | İlk Motor | 111 | 83 | 28 | 74.8% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 111 | 83 | 28 | 74.8% | 100.0% |
| İY/MS | Meta | 168 | 46 | 122 | 27.4% | 100.0% |
| İY/MS | Temel motor | 168 | 46 | 122 | 27.4% | 100.0% |
| İY/MS | Nesine | 168 | 46 | 122 | 27.4% | 100.0% |
| İY/MS | İlk Motor | 136 | 35 | 101 | 25.7% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 136 | 38 | 98 | 27.9% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
