# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7058 tekil maç-pazar kaydı · 5284 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 92 | meta | 0.4926 | 0.3140 | 0.0790 | — |
| 1.5 | deneysel | Hayır | 92 | motor | 0.4919 | 0.3135 | 0.0829 | — |
| 1.5 | deneysel | Hayır | 92 | nesine | 0.4816 | 0.3083 | 0.0878 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 320 | meta | 0.6935 | 0.4994 | 0.0629 | — |
| 2.5 | deneysel | Hayır | 320 | motor | 0.6935 | 0.4995 | 0.0630 | — |
| 2.5 | deneysel | Hayır | 320 | nesine | 0.7103 | 0.5118 | 0.0785 | — |
| 2.5 & KG | deneysel | Hayır | 207 | meta | 1.2207 | 0.6640 | 0.0238 | — |
| 2.5 & KG | deneysel | Hayır | 207 | motor | 1.2211 | 0.6640 | 0.0290 | — |
| 2.5 & KG | deneysel | Hayır | 207 | nesine | 1.2390 | 0.6707 | 0.0554 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 278 | meta | 1.0611 | 0.6381 | 0.0496 | — |
| 2Y | deneysel | Hayır | 278 | motor | 1.0613 | 0.6382 | 0.0492 | — |
| 2Y | deneysel | Hayır | 278 | nesine | 1.0690 | 0.6399 | 0.0445 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 235 | meta | 0.5724 | 0.3846 | 0.0352 | — |
| 2Y KG | deneysel | Hayır | 235 | motor | 0.5725 | 0.3846 | 0.0358 | — |
| 2Y KG | deneysel | Hayır | 235 | nesine | 0.5813 | 0.3891 | 0.0591 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 199 | meta | 0.6885 | 0.4947 | 0.0747 | — |
| 3.5 | deneysel | Hayır | 199 | motor | 0.6883 | 0.4945 | 0.0744 | — |
| 3.5 | deneysel | Hayır | 199 | nesine | 0.7180 | 0.5171 | 0.1252 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 14 | meta | 0.6746 | 0.4754 | 0.0990 | — |
| 4.5 | deneysel | Hayır | 14 | motor | 0.6759 | 0.4763 | 0.1012 | — |
| 4.5 | deneysel | Hayır | 14 | nesine | 0.7708 | 0.5308 | 0.1776 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 179 | meta | 0.6542 | 0.4628 | 0.0295 | — |
| Dep 1.5 | deneysel | Hayır | 179 | motor | 0.6542 | 0.4627 | 0.0362 | — |
| Dep 1.5 | deneysel | Hayır | 179 | nesine | 0.6604 | 0.4689 | 0.0803 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 204 | meta | 1.0647 | 0.6422 | 0.0182 | — |
| En Çok Gol Yarı | deneysel | Hayır | 204 | motor | 1.0647 | 0.6422 | 0.0183 | — |
| En Çok Gol Yarı | deneysel | Hayır | 204 | nesine | 1.0664 | 0.6427 | 0.0047 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 226 | meta | 0.6615 | 0.4693 | 0.0668 | — |
| Ev 1.5 | deneysel | Hayır | 226 | motor | 0.6614 | 0.4693 | 0.0667 | — |
| Ev 1.5 | deneysel | Hayır | 226 | nesine | 0.6619 | 0.4699 | 0.0325 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 208 | meta | 1.2259 | 0.6825 | 0.0473 | — |
| Gol Aralığı | deneysel | Hayır | 208 | motor | 1.2258 | 0.6825 | 0.0487 | — |
| Gol Aralığı | deneysel | Hayır | 208 | nesine | 1.2316 | 0.6862 | 0.0760 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 141 | meta | 0.9123 | 0.5316 | 0.0599 | — |
| Hnd(+1) | deneysel | Hayır | 141 | motor | 0.9124 | 0.5317 | 0.0607 | — |
| Hnd(+1) | deneysel | Hayır | 141 | nesine | 0.9434 | 0.5457 | 0.0904 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 182 | meta | 0.9905 | 0.5872 | 0.0480 | — |
| Hnd(-1) | deneysel | Hayır | 182 | motor | 0.9906 | 0.5872 | 0.0480 | — |
| Hnd(-1) | deneysel | Hayır | 182 | nesine | 1.0143 | 0.5975 | 0.0626 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 260 | meta | 0.6724 | 0.4795 | 0.0170 | — |
| KG | deneysel | Hayır | 260 | motor | 0.6724 | 0.4795 | 0.0168 | — |
| KG | deneysel | Hayır | 260 | nesine | 0.6779 | 0.4846 | 0.0359 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 264 | meta | 1.0008 | 0.6020 | 0.0299 | — |
| MS | deneysel | Hayır | 264 | motor | 1.0006 | 0.6020 | 0.0305 | — |
| MS | deneysel | Hayır | 264 | nesine | 1.0144 | 0.6103 | 0.0756 | — |
| MS | deneysel | Evet | 76 | meta | 1.0101 | 0.6046 | 0.0710 | — |
| MS | deneysel | Evet | 76 | motor | 1.0122 | 0.6064 | 0.1087 | — |
| MS | deneysel | Evet | 76 | nesine | 1.0126 | 0.6055 | 0.1033 | — |
| MS | deneysel | Evet | 76 | pro | 1.0150 | 0.6089 | 0.0960 | — |
| MS & 2.5 | deneysel | Hayır | 139 | meta | 1.6478 | 0.7758 | 0.0474 | — |
| MS & 2.5 | deneysel | Hayır | 139 | motor | 1.6480 | 0.7758 | 0.0599 | — |
| MS & 2.5 | deneysel | Hayır | 139 | nesine | 1.6542 | 0.7760 | 0.0338 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 207 | meta | 1.6303 | 0.7859 | 0.0387 | — |
| MS & KG | deneysel | Hayır | 207 | motor | 1.6301 | 0.7859 | 0.0414 | — |
| MS & KG | deneysel | Hayır | 207 | nesine | 1.6377 | 0.7885 | 0.0458 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 182 | meta | 1.0378 | 0.6295 | 0.0532 | — |
| İY | deneysel | Hayır | 182 | motor | 1.0377 | 0.6294 | 0.0510 | — |
| İY | deneysel | Hayır | 182 | nesine | 1.0366 | 0.6297 | 0.0253 | — |
| İY 1.5 | deneysel | Hayır | 237 | meta | 0.6785 | 0.4852 | 0.0740 | — |
| İY 1.5 | deneysel | Hayır | 237 | motor | 0.6784 | 0.4851 | 0.0773 | — |
| İY 1.5 | deneysel | Hayır | 237 | nesine | 0.6920 | 0.4962 | 0.0808 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 101 | meta | 0.6056 | 0.4122 | 0.0613 | — |
| İY KG | deneysel | Hayır | 101 | motor | 0.6054 | 0.4120 | 0.0603 | — |
| İY KG | deneysel | Hayır | 101 | nesine | 0.6871 | 0.4528 | 0.1781 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 182 | meta | 2.0292 | 0.8451 | 0.0601 | — |
| İY/MS | deneysel | Hayır | 182 | motor | 2.0299 | 0.8451 | 0.0654 | — |
| İY/MS | deneysel | Hayır | 182 | nesine | 2.0544 | 0.8508 | 0.0753 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 95 | 0.5865 | 0.5559 | 0.3911 | 0.3700 |
| 2.5 | 180 | 0.7259 | 0.6794 | 0.5248 | 0.4855 |
| 2.5 & KG | 177 | 1.2601 | 1.1999 | 0.6811 | 0.6540 |
| 2Y | 184 | 1.0704 | 1.0578 | 0.6510 | 0.6414 |
| 2Y KG | 164 | 0.5698 | 0.5628 | 0.3814 | 0.3758 |
| 3.5 | 171 | 0.7011 | 0.6660 | 0.5005 | 0.4737 |
| 4.5 | 65 | 0.7003 | 0.6551 | 0.4844 | 0.4564 |
| KG | 181 | 0.6793 | 0.6606 | 0.4858 | 0.4681 |
| MS | 180 | 1.0334 | 1.0101 | 0.6227 | 0.6080 |
| MS & 2.5 | 164 | 1.6725 | 1.6301 | 0.7929 | 0.7754 |
| İY | 149 | 1.0566 | 1.0442 | 0.6409 | 0.6318 |
| İY 1.5 | 171 | 0.6993 | 0.6804 | 0.5030 | 0.4876 |
| İY KG | 119 | 0.5870 | 0.5775 | 0.3950 | 0.3870 |
| İY/MS | 149 | 2.0505 | 2.0277 | 0.8550 | 0.8430 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 95/150 | 70/95 | 71/95 | 71/95 | 0.5865 / 0.5559 / 0.5863 | 0.3911 / 0.3700 / 0.3872 |
| 2.5 | 180/320 | 99/180 | 111/180 | 112/180 | 0.7259 / 0.6794 / 0.6884 | 0.5248 / 0.4855 / 0.4916 |
| 2.5 & KG | 177/274 | 79/177 | 85/177 | 84/177 | 1.2601 / 1.1999 / 1.2114 | 0.6811 / 0.6540 / 0.6572 |
| 2Y | 184/349 | 83/184 | 78/184 | 79/184 | 1.0704 / 1.0578 / 1.0589 | 0.6510 / 0.6414 / 0.6419 |
| 2Y KG | 164/289 | 123/164 | 122/164 | 122/164 | 0.5698 / 0.5628 / 0.5593 | 0.3814 / 0.3758 / 0.3726 |
| 3.5 | 171/271 | 102/171 | 104/171 | 104/171 | 0.7011 / 0.6660 / 0.6797 | 0.5005 / 0.4737 / 0.4853 |
| 4.5 | 65/101 | 43/65 | 44/65 | 44/65 | 0.7003 / 0.6551 / 0.7503 | 0.4844 / 0.4564 / 0.5046 |
| Dep 1.5 | 0/241 | — | — | — | — | — |
| En Çok Gol Yarı | 0/270 | — | — | — | — | — |
| Ev 1.5 | 0/280 | — | — | — | — | — |
| Gol Aralığı | 0/276 | — | — | — | — | — |
| Hnd(+1) | 0/194 | — | — | — | — | — |
| Hnd(-1) | 0/255 | — | — | — | — | — |
| KG | 181/336 | 108/181 | 112/181 | 111/181 | 0.6793 / 0.6606 / 0.6591 | 0.4858 / 0.4681 / 0.4669 |
| MS | 180/340 | 94/180 | 87/180 | 87/180 | 1.0334 / 1.0101 / 1.0122 | 0.6227 / 0.6080 / 0.6101 |
| MS & 2.5 | 164/225 | 55/164 | 52/164 | 53/164 | 1.6725 / 1.6301 / 1.6319 | 0.7929 / 0.7754 / 0.7768 |
| MS & KG | 0/274 | — | — | — | — | — |
| İY | 149/182 | 65/149 | 67/149 | 68/149 | 1.0566 / 1.0442 / 1.0428 | 0.6409 / 0.6318 / 0.6309 |
| İY 1.5 | 171/292 | 93/171 | 99/171 | 100/171 | 0.6993 / 0.6804 / 0.6927 | 0.5030 / 0.4876 / 0.4983 |
| İY KG | 119/183 | 89/119 | 89/119 | 89/119 | 0.5870 / 0.5775 / 0.6424 | 0.3950 / 0.3870 / 0.4179 |
| İY/MS | 149/182 | 37/149 | 40/149 | 40/149 | 2.0505 / 2.0277 / 2.0525 | 0.8550 / 0.8430 / 0.8470 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 95 | 70/95 | 71/95 | 71/95 |
| 2.5 | 180 | 99/180 | 111/180 | 112/180 |
| 2.5 & KG | 177 | 79/177 | 85/177 | 84/177 |
| 2Y | 184 | 83/184 | 78/184 | 79/184 |
| 2Y KG | 164 | 123/164 | 122/164 | 122/164 |
| 3.5 | 171 | 102/171 | 104/171 | 104/171 |
| 4.5 | 65 | 43/65 | 44/65 | 44/65 |
| KG | 181 | 108/181 | 112/181 | 111/181 |
| MS | 180 | 94/180 | 87/180 | 87/180 |
| MS & 2.5 | 164 | 55/164 | 52/164 | 53/164 |
| İY | 149 | 65/149 | 67/149 | 68/149 |
| İY 1.5 | 171 | 93/171 | 99/171 | 100/171 |
| İY KG | 119 | 89/119 | 89/119 | 89/119 |
| İY/MS | 149 | 37/149 | 40/149 | 40/149 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 85 | 82.4% | 0.0733 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6034 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 51 | 60.8% | 0.0999 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 18 | 66.7% | 0.0246 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 156 | 53.2% | 0.0557 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 95 | 61.1% | 0.0838 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 26 | 50.0% | 0.0758 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 92 | 47.8% | 0.0375 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 88 | 40.9% | 0.0189 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 9 | 55.6% | 0.2415 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2713 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1945 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 58 | 58.6% | 0.0810 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 119 | 38.7% | 0.0303 |
| 2Y | deneysel | Hayır | 2.2–3 | 67 | 31.3% | 0.0547 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 200 | 76.5% | 0.0433 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 20 | 60.0% | 0.0564 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 15 | 53.3% | 0.0804 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 86 | 61.6% | 0.1123 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 30 | 70.0% | 0.0372 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 55 | 43.6% | 0.1718 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 28 | 64.3% | 0.1116 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 14 | 64.3% | 0.0990 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 59 | 76.3% | 0.0552 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 59.3% | 0.0578 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 63 | 49.2% | 0.0927 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 30 | 63.3% | 0.1147 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 60 | 53.3% | 0.0710 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 144 | 43.8% | 0.0122 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 43 | 72.1% | 0.0271 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 22 | 54.5% | 0.1031 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 97 | 64.9% | 0.1497 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 64 | 50.0% | 0.0259 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 117 | 40.2% | 0.0675 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 86 | 41.9% | 0.0252 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 5 | 20.0% | 0.1584 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 61 | 67.2% | 0.0830 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 19 | 63.2% | 0.0611 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 33 | 60.6% | 0.0464 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 19 | 57.9% | 0.1128 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.2397 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 30 | 66.7% | 0.1614 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 18 | 77.8% | 0.1439 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 51 | 54.9% | 0.0206 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 59 | 42.4% | 0.0764 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 24 | 50.0% | 0.1507 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 21 | 61.9% | 0.1416 |
| KG | deneysel | Hayır | 1.25–1.3 | 19 | 68.4% | 0.0513 |
| KG | deneysel | Hayır | 1.3–1.5 | 134 | 56.7% | 0.0440 |
| KG | deneysel | Hayır | 1.5–1.8 | 86 | 60.5% | 0.0773 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 36 | 72.2% | 0.0311 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 51 | 54.9% | 0.0387 |
| MS | deneysel | Hayır | 1.5–1.8 | 74 | 51.4% | 0.0553 |
| MS | deneysel | Hayır | 1.8–2.2 | 82 | 36.6% | 0.0523 |
| MS | deneysel | Hayır | 2.2–3 | 12 | 25.0% | 0.1116 |
| MS | deneysel | Evet | 1–1.25 | 7 | 71.4% | 0.2456 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 5 | 60.0% | 0.2716 |
| MS | deneysel | Evet | 1.5–1.8 | 21 | 47.6% | 0.0965 |
| MS | deneysel | Evet | 1.8–2.2 | 33 | 45.5% | 0.0364 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0933 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 23 | 52.2% | 0.1141 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 63 | 31.7% | 0.0891 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 37 | 21.6% | 0.0258 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.5406 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 7 | 42.9% | 0.0551 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 18 | 33.3% | 0.1548 |
| MS & KG | deneysel | Hayır | 2.2–3 | 82 | 25.6% | 0.0513 |
| MS & KG | deneysel | Hayır | 3–5 | 98 | 27.6% | 0.0434 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 35 | 54.3% | 0.1294 |
| İY | deneysel | Hayır | 1.8–2.2 | 129 | 38.0% | 0.0338 |
| İY | deneysel | Hayır | 2.2–3 | 13 | 46.2% | 0.0907 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 51 | 62.7% | 0.0638 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 31 | 58.1% | 0.0746 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 118 | 58.5% | 0.0548 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 37 | 67.6% | 0.1488 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 101 | 72.3% | 0.0613 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 18 | 50.0% | 0.1255 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 29 | 24.1% | 0.1425 |
| İY/MS | deneysel | Hayır | 2.2–3 | 77 | 28.6% | 0.0644 |
| İY/MS | deneysel | Hayır | 3–5 | 55 | 18.2% | 0.0787 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 150 | 112 | 38 | 74.7% | 100.0% |
| 1.5 | Temel motor | 150 | 112 | 38 | 74.7% | 100.0% |
| 1.5 | Nesine | 150 | 112 | 38 | 74.7% | 100.0% |
| 1.5 | İlk Motor | 95 | 70 | 25 | 73.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 95 | 71 | 24 | 74.7% | 100.0% |
| 2.5 | Meta | 320 | 184 | 136 | 57.5% | 100.0% |
| 2.5 | Temel motor | 320 | 184 | 136 | 57.5% | 100.0% |
| 2.5 | Nesine | 320 | 184 | 136 | 57.5% | 100.0% |
| 2.5 | İlk Motor | 180 | 99 | 81 | 55.0% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 180 | 111 | 69 | 61.7% | 100.0% |
| 2.5 & KG | Meta | 274 | 119 | 155 | 43.4% | 100.0% |
| 2.5 & KG | Temel motor | 274 | 119 | 155 | 43.4% | 100.0% |
| 2.5 & KG | Nesine | 274 | 118 | 156 | 43.1% | 100.0% |
| 2.5 & KG | İlk Motor | 177 | 79 | 98 | 44.6% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 177 | 85 | 92 | 48.0% | 100.0% |
| 2Y | Meta | 349 | 154 | 195 | 44.1% | 100.0% |
| 2Y | Temel motor | 349 | 154 | 195 | 44.1% | 100.0% |
| 2Y | Nesine | 349 | 157 | 192 | 45.0% | 100.0% |
| 2Y | İlk Motor | 184 | 83 | 101 | 45.1% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 184 | 78 | 106 | 42.4% | 100.0% |
| 2Y KG | Meta | 289 | 215 | 74 | 74.4% | 100.0% |
| 2Y KG | Temel motor | 289 | 215 | 74 | 74.4% | 100.0% |
| 2Y KG | Nesine | 289 | 215 | 74 | 74.4% | 100.0% |
| 2Y KG | İlk Motor | 164 | 123 | 41 | 75.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 164 | 122 | 42 | 74.4% | 100.0% |
| 3.5 | Meta | 271 | 170 | 101 | 62.7% | 100.0% |
| 3.5 | Temel motor | 271 | 170 | 101 | 62.7% | 100.0% |
| 3.5 | Nesine | 271 | 169 | 102 | 62.4% | 100.0% |
| 3.5 | İlk Motor | 171 | 102 | 69 | 59.6% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 171 | 104 | 67 | 60.8% | 100.0% |
| 4.5 | Meta | 101 | 70 | 31 | 69.3% | 100.0% |
| 4.5 | Temel motor | 101 | 70 | 31 | 69.3% | 100.0% |
| 4.5 | Nesine | 101 | 70 | 31 | 69.3% | 100.0% |
| 4.5 | İlk Motor | 65 | 43 | 22 | 66.2% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 65 | 44 | 21 | 67.7% | 100.0% |
| Dep 1.5 | Meta | 241 | 150 | 91 | 62.2% | 100.0% |
| Dep 1.5 | Temel motor | 241 | 150 | 91 | 62.2% | 100.0% |
| Dep 1.5 | Nesine | 241 | 145 | 96 | 60.2% | 100.0% |
| En Çok Gol Yarı | Meta | 270 | 124 | 146 | 45.9% | 100.0% |
| En Çok Gol Yarı | Temel motor | 270 | 124 | 146 | 45.9% | 100.0% |
| En Çok Gol Yarı | Nesine | 270 | 124 | 146 | 45.9% | 100.0% |
| Ev 1.5 | Meta | 280 | 176 | 104 | 62.9% | 100.0% |
| Ev 1.5 | Temel motor | 280 | 176 | 104 | 62.9% | 100.0% |
| Ev 1.5 | Nesine | 280 | 174 | 106 | 62.1% | 100.0% |
| Gol Aralığı | Meta | 276 | 113 | 163 | 40.9% | 100.0% |
| Gol Aralığı | Temel motor | 276 | 113 | 163 | 40.9% | 100.0% |
| Gol Aralığı | Nesine | 276 | 113 | 163 | 40.9% | 100.0% |
| Hnd(+1) | Meta | 194 | 121 | 73 | 62.4% | 100.0% |
| Hnd(+1) | Temel motor | 194 | 121 | 73 | 62.4% | 100.0% |
| Hnd(+1) | Nesine | 194 | 122 | 72 | 62.9% | 100.0% |
| Hnd(-1) | Meta | 255 | 140 | 115 | 54.9% | 100.0% |
| Hnd(-1) | Temel motor | 255 | 140 | 115 | 54.9% | 100.0% |
| Hnd(-1) | Nesine | 255 | 142 | 113 | 55.7% | 100.0% |
| KG | Meta | 336 | 200 | 136 | 59.5% | 100.0% |
| KG | Temel motor | 336 | 200 | 136 | 59.5% | 100.0% |
| KG | Nesine | 336 | 194 | 142 | 57.7% | 100.0% |
| KG | İlk Motor | 181 | 108 | 73 | 59.7% | 100.0% |
| KG | Temel motor (aynı maçlar) | 181 | 112 | 69 | 61.9% | 100.0% |
| MS | Meta | 340 | 168 | 172 | 49.4% | 100.0% |
| MS | Temel motor | 340 | 169 | 171 | 49.7% | 100.0% |
| MS | Nesine | 340 | 169 | 171 | 49.7% | 100.0% |
| MS | İlk Motor | 180 | 94 | 86 | 52.2% | 100.0% |
| MS | Temel motor (aynı maçlar) | 180 | 87 | 93 | 48.3% | 100.0% |
| MS | Pro | 76 | 41 | 35 | 53.9% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 76 | 39 | 37 | 51.3% | 100.0% |
| MS & 2.5 | Meta | 225 | 73 | 152 | 32.4% | 100.0% |
| MS & 2.5 | Temel motor | 225 | 73 | 152 | 32.4% | 100.0% |
| MS & 2.5 | Nesine | 225 | 74 | 151 | 32.9% | 100.0% |
| MS & 2.5 | İlk Motor | 164 | 55 | 109 | 33.5% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 164 | 52 | 112 | 31.7% | 100.0% |
| MS & KG | Meta | 274 | 80 | 194 | 29.2% | 100.0% |
| MS & KG | Temel motor | 274 | 80 | 194 | 29.2% | 100.0% |
| MS & KG | Nesine | 274 | 72 | 202 | 26.3% | 100.0% |
| İY | Meta | 182 | 78 | 104 | 42.9% | 100.0% |
| İY | Temel motor | 182 | 78 | 104 | 42.9% | 100.0% |
| İY | Nesine | 182 | 80 | 102 | 44.0% | 100.0% |
| İY | İlk Motor | 149 | 65 | 84 | 43.6% | 100.0% |
| İY | Temel motor (aynı maçlar) | 149 | 67 | 82 | 45.0% | 100.0% |
| İY 1.5 | Meta | 292 | 181 | 111 | 62.0% | 100.0% |
| İY 1.5 | Temel motor | 292 | 181 | 111 | 62.0% | 100.0% |
| İY 1.5 | Nesine | 292 | 182 | 110 | 62.3% | 100.0% |
| İY 1.5 | İlk Motor | 171 | 93 | 78 | 54.4% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 171 | 99 | 72 | 57.9% | 100.0% |
| İY KG | Meta | 183 | 140 | 43 | 76.5% | 100.0% |
| İY KG | Temel motor | 183 | 140 | 43 | 76.5% | 100.0% |
| İY KG | Nesine | 183 | 140 | 43 | 76.5% | 100.0% |
| İY KG | İlk Motor | 119 | 89 | 30 | 74.8% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 119 | 89 | 30 | 74.8% | 100.0% |
| İY/MS | Meta | 182 | 49 | 133 | 26.9% | 100.0% |
| İY/MS | Temel motor | 182 | 49 | 133 | 26.9% | 100.0% |
| İY/MS | Nesine | 182 | 49 | 133 | 26.9% | 100.0% |
| İY/MS | İlk Motor | 149 | 37 | 112 | 24.8% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 149 | 40 | 109 | 26.8% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
