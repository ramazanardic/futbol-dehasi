# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 8040 tekil maç-pazar kaydı · 7419 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 153 | meta | 0.5730 | 0.3858 | 0.0314 | — |
| 1.5 | deneysel | Hayır | 153 | motor | 0.5728 | 0.3856 | 0.0343 | — |
| 1.5 | deneysel | Hayır | 153 | nesine | 0.6136 | 0.4080 | 0.1113 | — |
| 1.5 | yetersiz_ornek | Hayır | 64 | meta | 0.6480 | 0.4509 | 0.1054 | — |
| 1.5 | yetersiz_ornek | Hayır | 64 | motor | 0.6480 | 0.4509 | 0.1054 | — |
| 1.5 | yetersiz_ornek | Hayır | 64 | nesine | 0.7152 | 0.4861 | 0.1329 | — |
| 2.5 | deneysel | Hayır | 456 | meta | 0.6818 | 0.4880 | 0.0497 | — |
| 2.5 | deneysel | Hayır | 456 | motor | 0.6818 | 0.4880 | 0.0498 | — |
| 2.5 | deneysel | Hayır | 456 | nesine | 0.6938 | 0.4963 | 0.0560 | — |
| 2.5 & KG | deneysel | Hayır | 323 | meta | 1.1853 | 0.6490 | 0.0265 | — |
| 2.5 & KG | deneysel | Hayır | 323 | motor | 1.1852 | 0.6489 | 0.0264 | — |
| 2.5 & KG | deneysel | Hayır | 323 | nesine | 1.1930 | 0.6519 | 0.0294 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 429 | meta | 1.0472 | 0.6297 | 0.0239 | — |
| 2Y | deneysel | Hayır | 429 | motor | 1.0473 | 0.6297 | 0.0214 | — |
| 2Y | deneysel | Hayır | 429 | nesine | 1.0519 | 0.6307 | 0.0225 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 362 | meta | 0.5889 | 0.4001 | 0.0115 | — |
| 2Y KG | deneysel | Hayır | 362 | motor | 0.5889 | 0.4001 | 0.0116 | — |
| 2Y KG | deneysel | Hayır | 362 | nesine | 0.6110 | 0.4135 | 0.0815 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 319 | meta | 0.6447 | 0.4542 | 0.0384 | — |
| 3.5 | deneysel | Hayır | 319 | motor | 0.6445 | 0.4540 | 0.0383 | — |
| 3.5 | deneysel | Hayır | 319 | nesine | 0.6564 | 0.4647 | 0.0904 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 43 | meta | 0.6689 | 0.4717 | 0.1136 | — |
| 4.5 | deneysel | Hayır | 43 | motor | 0.6701 | 0.4725 | 0.1151 | — |
| 4.5 | deneysel | Hayır | 43 | nesine | 0.7520 | 0.5183 | 0.2598 | — |
| 4.5 | yetersiz_ornek | Hayır | 93 | meta | 0.6141 | 0.4218 | 0.0641 | — |
| 4.5 | yetersiz_ornek | Hayır | 93 | motor | 0.6141 | 0.4218 | 0.0641 | — |
| 4.5 | yetersiz_ornek | Hayır | 93 | nesine | 0.6725 | 0.4529 | 0.1488 | — |
| Dep 1.5 | deneysel | Hayır | 283 | meta | 0.6414 | 0.4505 | 0.0134 | — |
| Dep 1.5 | deneysel | Hayır | 283 | motor | 0.6414 | 0.4504 | 0.0176 | — |
| Dep 1.5 | deneysel | Hayır | 283 | nesine | 0.6432 | 0.4522 | 0.0516 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 315 | meta | 1.0502 | 0.6329 | 0.0382 | — |
| En Çok Gol Yarı | deneysel | Hayır | 315 | motor | 1.0502 | 0.6329 | 0.0383 | — |
| En Çok Gol Yarı | deneysel | Hayır | 315 | nesine | 1.0492 | 0.6320 | 0.0158 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 342 | meta | 0.6496 | 0.4584 | 0.0442 | — |
| Ev 1.5 | deneysel | Hayır | 342 | motor | 0.6495 | 0.4583 | 0.0442 | — |
| Ev 1.5 | deneysel | Hayır | 342 | nesine | 0.6442 | 0.4546 | 0.0227 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 324 | meta | 1.2256 | 0.6788 | 0.0343 | — |
| Gol Aralığı | deneysel | Hayır | 324 | motor | 1.2256 | 0.6788 | 0.0357 | — |
| Gol Aralığı | deneysel | Hayır | 324 | nesine | 1.2305 | 0.6812 | 0.0598 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 204 | meta | 0.9197 | 0.5366 | 0.0572 | — |
| Hnd(+1) | deneysel | Hayır | 204 | motor | 0.9199 | 0.5367 | 0.0580 | — |
| Hnd(+1) | deneysel | Hayır | 204 | nesine | 0.9472 | 0.5484 | 0.0768 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 280 | meta | 0.9926 | 0.5898 | 0.0494 | — |
| Hnd(-1) | deneysel | Hayır | 280 | motor | 0.9927 | 0.5898 | 0.0494 | — |
| Hnd(-1) | deneysel | Hayır | 280 | nesine | 1.0127 | 0.5991 | 0.0715 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 404 | meta | 0.6731 | 0.4802 | 0.0115 | — |
| KG | deneysel | Hayır | 404 | motor | 0.6731 | 0.4802 | 0.0114 | — |
| KG | deneysel | Hayır | 404 | nesine | 0.6767 | 0.4832 | 0.0487 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 389 | meta | 0.9980 | 0.5992 | 0.0467 | — |
| MS | deneysel | Hayır | 389 | motor | 0.9978 | 0.5991 | 0.0432 | — |
| MS | deneysel | Hayır | 389 | nesine | 1.0077 | 0.6050 | 0.0662 | — |
| MS | deneysel | Evet | 103 | meta | 0.9851 | 0.5856 | 0.1105 | — |
| MS | deneysel | Evet | 103 | motor | 0.9849 | 0.5855 | 0.1196 | — |
| MS | deneysel | Evet | 103 | nesine | 0.9815 | 0.5823 | 0.1005 | — |
| MS | deneysel | Evet | 103 | pro | 0.9978 | 0.5956 | 0.0523 | — |
| MS & 2.5 | deneysel | Hayır | 216 | meta | 1.5826 | 0.7517 | 0.0760 | — |
| MS & 2.5 | deneysel | Hayır | 216 | motor | 1.5822 | 0.7516 | 0.0837 | — |
| MS & 2.5 | deneysel | Hayır | 216 | nesine | 1.5812 | 0.7508 | 0.0442 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 90 | meta | 1.6033 | 0.7732 | 0.1507 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 90 | motor | 1.6033 | 0.7732 | 0.1507 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 90 | nesine | 1.6191 | 0.7818 | 0.1412 | — |
| MS & KG | deneysel | Hayır | 323 | meta | 1.6032 | 0.7726 | 0.0265 | — |
| MS & KG | deneysel | Hayır | 323 | motor | 1.6029 | 0.7725 | 0.0282 | — |
| MS & KG | deneysel | Hayır | 323 | nesine | 1.6037 | 0.7727 | 0.0453 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 231 | meta | 1.0261 | 0.6221 | 0.0294 | — |
| İY | deneysel | Hayır | 231 | motor | 1.0260 | 0.6220 | 0.0295 | — |
| İY | deneysel | Hayır | 231 | nesine | 1.0217 | 0.6205 | 0.0196 | — |
| İY 1.5 | deneysel | Hayır | 359 | meta | 0.6623 | 0.4699 | 0.0406 | — |
| İY 1.5 | deneysel | Hayır | 359 | motor | 0.6622 | 0.4698 | 0.0428 | — |
| İY 1.5 | deneysel | Hayır | 359 | nesine | 0.6686 | 0.4752 | 0.0552 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 158 | meta | 0.5903 | 0.3986 | 0.0489 | — |
| İY KG | deneysel | Hayır | 158 | motor | 0.5902 | 0.3985 | 0.0482 | — |
| İY KG | deneysel | Hayır | 158 | nesine | 0.6627 | 0.4336 | 0.1472 | — |
| İY KG | yetersiz_ornek | Hayır | 87 | meta | 0.4830 | 0.3041 | 0.0556 | — |
| İY KG | yetersiz_ornek | Hayır | 87 | motor | 0.4830 | 0.3041 | 0.0556 | — |
| İY KG | yetersiz_ornek | Hayır | 87 | nesine | 0.4985 | 0.3085 | 0.0641 | — |
| İY/MS | deneysel | Hayır | 231 | meta | 1.9650 | 0.8275 | 0.0457 | — |
| İY/MS | deneysel | Hayır | 231 | motor | 1.9649 | 0.8273 | 0.0503 | — |
| İY/MS | deneysel | Hayır | 231 | nesine | 1.9805 | 0.8309 | 0.0591 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 121 | 0.6143 | 0.5894 | 0.4157 | 0.3999 |
| 2.5 | 234 | 0.7091 | 0.6681 | 0.5078 | 0.4743 |
| 2.5 & KG | 230 | 1.2276 | 1.1748 | 0.6655 | 0.6413 |
| 2Y | 239 | 1.0584 | 1.0439 | 0.6423 | 0.6303 |
| 2Y KG | 215 | 0.5927 | 0.5860 | 0.4031 | 0.3979 |
| 3.5 | 224 | 0.6774 | 0.6496 | 0.4804 | 0.4589 |
| 4.5 | 89 | 0.7093 | 0.6632 | 0.4973 | 0.4653 |
| KG | 235 | 0.6746 | 0.6575 | 0.4809 | 0.4650 |
| MS | 230 | 1.0364 | 0.9967 | 0.6247 | 0.5981 |
| MS & 2.5 | 215 | 1.6475 | 1.5882 | 0.7798 | 0.7565 |
| İY | 191 | 1.0463 | 1.0307 | 0.6348 | 0.6235 |
| İY 1.5 | 225 | 0.6852 | 0.6695 | 0.4903 | 0.4772 |
| İY KG | 153 | 0.5945 | 0.5839 | 0.4021 | 0.3932 |
| İY/MS | 191 | 2.0039 | 1.9648 | 0.8403 | 0.8246 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 121/217 | 86/121 | 87/121 | 87/121 | 0.6143 / 0.5894 / 0.6419 | 0.4157 / 0.3999 / 0.4293 |
| 2.5 | 234/456 | 138/234 | 150/234 | 150/234 | 0.7091 / 0.6681 / 0.6744 | 0.5078 / 0.4743 / 0.4770 |
| 2.5 & KG | 230/390 | 110/230 | 116/230 | 115/230 | 1.2276 / 1.1748 / 1.1798 | 0.6655 / 0.6413 / 0.6415 |
| 2Y | 239/500 | 111/239 | 110/239 | 110/239 | 1.0584 / 1.0439 / 1.0436 | 0.6423 / 0.6303 / 0.6298 |
| 2Y KG | 215/416 | 155/215 | 154/215 | 154/215 | 0.5927 / 0.5860 / 0.5941 | 0.4031 / 0.3979 / 0.4034 |
| 3.5 | 224/391 | 138/224 | 138/224 | 138/224 | 0.6774 / 0.6496 / 0.6567 | 0.4804 / 0.4589 / 0.4659 |
| 4.5 | 89/136 | 56/89 | 59/89 | 59/89 | 0.7093 / 0.6632 / 0.7523 | 0.4973 / 0.4653 / 0.5130 |
| Dep 1.5 | 0/345 | — | — | — | — | — |
| En Çok Gol Yarı | 0/381 | — | — | — | — | — |
| Ev 1.5 | 0/396 | — | — | — | — | — |
| Gol Aralığı | 0/392 | — | — | — | — | — |
| Hnd(+1) | 0/257 | — | — | — | — | — |
| Hnd(-1) | 0/353 | — | — | — | — | — |
| KG | 235/480 | 142/235 | 147/235 | 146/235 | 0.6746 / 0.6575 / 0.6533 | 0.4809 / 0.4650 / 0.4613 |
| MS | 230/492 | 117/230 | 113/230 | 114/230 | 1.0364 / 0.9967 / 0.9961 | 0.6247 / 0.5981 / 0.5985 |
| MS & 2.5 | 215/306 | 75/215 | 75/215 | 76/215 | 1.6475 / 1.5882 / 1.5860 | 0.7798 / 0.7565 / 0.7563 |
| MS & KG | 0/390 | — | — | — | — | — |
| İY | 191/231 | 85/191 | 89/191 | 89/191 | 1.0463 / 1.0307 / 1.0254 | 0.6348 / 0.6235 / 0.6206 |
| İY 1.5 | 225/414 | 128/225 | 133/225 | 133/225 | 0.6852 / 0.6695 / 0.6770 | 0.4903 / 0.4772 / 0.4841 |
| İY KG | 153/245 | 113/153 | 113/153 | 113/153 | 0.5945 / 0.5839 / 0.6507 | 0.4021 / 0.3932 / 0.4260 |
| İY/MS | 191/231 | 52/191 | 55/191 | 57/191 | 2.0039 / 1.9648 / 1.9796 | 0.8403 / 0.8246 / 0.8258 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 121 | 86/121 | 87/121 | 87/121 |
| 2.5 | 234 | 138/234 | 150/234 | 150/234 |
| 2.5 & KG | 230 | 110/230 | 116/230 | 115/230 |
| 2Y | 239 | 111/239 | 110/239 | 110/239 |
| 2Y KG | 215 | 155/215 | 154/215 | 154/215 |
| 3.5 | 224 | 138/224 | 138/224 | 138/224 |
| 4.5 | 89 | 56/89 | 59/89 | 59/89 |
| KG | 235 | 142/235 | 147/235 | 146/235 |
| MS | 230 | 117/230 | 113/230 | 114/230 |
| MS & 2.5 | 215 | 75/215 | 75/215 | 76/215 |
| İY | 191 | 85/191 | 89/191 | 89/191 |
| İY 1.5 | 225 | 128/225 | 133/225 | 133/225 |
| İY KG | 153 | 113/153 | 113/153 | 113/153 |
| İY/MS | 191 | 52/191 | 55/191 | 57/191 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 141 | 75.2% | 0.0167 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 6 | 66.7% | 0.0233 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 6 | 16.7% | 0.4311 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 48 | 68.8% | 0.0997 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 11 | 45.5% | 0.1466 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 71 | 64.8% | 0.0756 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 24 | 70.8% | 0.0665 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 219 | 55.3% | 0.0331 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 142 | 62.7% | 0.1013 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3722 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 36 | 50.0% | 0.0737 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 136 | 51.5% | 0.0290 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 147 | 42.9% | 0.0251 |
| 2.5 & KG | deneysel | Hayır | 2.2–3 | 2 | 50.0% | 0.1366 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 14 | 71.4% | 0.1074 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 8 | 50.0% | 0.1734 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 36 | 66.7% | 0.1649 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 84 | 54.8% | 0.0415 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 190 | 42.1% | 0.0145 |
| 2Y | deneysel | Hayır | 2.2–3 | 97 | 39.2% | 0.0252 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 311 | 74.0% | 0.0155 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 28 | 53.6% | 0.1221 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 23 | 65.2% | 0.0518 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 145 | 69.7% | 0.0338 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 45 | 73.3% | 0.0722 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 83 | 47.0% | 0.1350 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 46 | 54.3% | 0.0136 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 40 | 67.5% | 0.1429 |
| 4.5 | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.5657 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 78 | 70.5% | 0.0598 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 71.4% | 0.0694 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 99 | 78.8% | 0.0823 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 36 | 61.1% | 0.0380 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 108 | 50.9% | 0.0775 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 40 | 65.0% | 0.1299 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 83 | 53.0% | 0.0672 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 232 | 47.0% | 0.0278 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 62 | 75.8% | 0.0468 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 34 | 67.6% | 0.0305 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 143 | 61.5% | 0.0934 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 103 | 52.4% | 0.0010 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 191 | 44.5% | 0.0240 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 124 | 39.5% | 0.0415 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 9 | 11.1% | 0.2462 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 77 | 68.8% | 0.1093 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 29 | 65.5% | 0.0617 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 51 | 60.8% | 0.0377 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 31 | 51.6% | 0.0934 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 16 | 37.5% | 0.1688 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 40 | 65.0% | 0.0815 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 29 | 75.9% | 0.1275 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 86 | 57.0% | 0.0261 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 90 | 43.3% | 0.0388 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 35 | 37.1% | 0.0929 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 30 | 60.0% | 0.1504 |
| KG | deneysel | Hayır | 1.25–1.3 | 26 | 69.2% | 0.0549 |
| KG | deneysel | Hayır | 1.3–1.5 | 209 | 59.3% | 0.0340 |
| KG | deneysel | Hayır | 1.5–1.8 | 139 | 54.7% | 0.0220 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 55 | 76.4% | 0.0356 |
| MS | deneysel | Hayır | 1.25–1.3 | 11 | 45.5% | 0.1930 |
| MS | deneysel | Hayır | 1.3–1.5 | 68 | 57.4% | 0.0181 |
| MS | deneysel | Hayır | 1.5–1.8 | 111 | 48.6% | 0.1136 |
| MS | deneysel | Hayır | 1.8–2.2 | 125 | 36.0% | 0.0567 |
| MS | deneysel | Hayır | 2.2–3 | 19 | 26.3% | 0.0989 |
| MS | deneysel | Evet | 1–1.25 | 12 | 83.3% | 0.2732 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 9 | 55.6% | 0.3830 |
| MS | deneysel | Evet | 1.5–1.8 | 28 | 57.1% | 0.1533 |
| MS | deneysel | Evet | 1.8–2.2 | 42 | 40.5% | 0.0834 |
| MS | deneysel | Evet | 2.2–3 | 8 | 12.5% | 0.2506 |
| MS & 2.5 | deneysel | Hayır | 1–1.25 | 3 | 66.7% | 0.2569 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3612 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.3680 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 23 | 52.2% | 0.1268 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 35 | 48.6% | 0.0734 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 99 | 31.3% | 0.1095 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 47 | 25.5% | 0.0115 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 50.0% | 0.2742 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 44 | 20.5% | 0.1147 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 12 | 25.0% | 0.0058 |
| MS & KG | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3212 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.2177 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0584 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 29 | 31.0% | 0.1374 |
| MS & KG | deneysel | Hayır | 2.2–3 | 126 | 33.3% | 0.0252 |
| MS & KG | deneysel | Hayır | 3–5 | 149 | 24.8% | 0.0170 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1422 |
| İY | deneysel | Hayır | 1.5–1.8 | 46 | 56.5% | 0.1259 |
| İY | deneysel | Hayır | 1.8–2.2 | 159 | 40.9% | 0.0073 |
| İY | deneysel | Hayır | 2.2–3 | 19 | 42.1% | 0.0502 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 83 | 69.9% | 0.0089 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 59 | 62.7% | 0.0240 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 162 | 58.6% | 0.0439 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 55 | 63.6% | 0.1105 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 158 | 73.4% | 0.0489 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 85 | 82.4% | 0.0603 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 4 | 25.0% | 0.3032 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 24 | 58.3% | 0.1180 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 37 | 27.0% | 0.1139 |
| İY/MS | deneysel | Hayır | 2.2–3 | 98 | 29.6% | 0.0832 |
| İY/MS | deneysel | Hayır | 3–5 | 68 | 17.6% | 0.0787 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 217 | 154 | 63 | 71.0% | 100.0% |
| 1.5 | Temel motor | 217 | 154 | 63 | 71.0% | 100.0% |
| 1.5 | Nesine | 217 | 154 | 63 | 71.0% | 100.0% |
| 1.5 | İlk Motor | 121 | 86 | 35 | 71.1% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 121 | 87 | 34 | 71.9% | 100.0% |
| 2.5 | Meta | 456 | 273 | 183 | 59.9% | 100.0% |
| 2.5 | Temel motor | 456 | 273 | 183 | 59.9% | 100.0% |
| 2.5 | Nesine | 456 | 270 | 186 | 59.2% | 100.0% |
| 2.5 | İlk Motor | 234 | 138 | 96 | 59.0% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 234 | 150 | 84 | 64.1% | 100.0% |
| 2.5 & KG | Meta | 390 | 179 | 211 | 45.9% | 100.0% |
| 2.5 & KG | Temel motor | 390 | 179 | 211 | 45.9% | 100.0% |
| 2.5 & KG | Nesine | 390 | 178 | 212 | 45.6% | 100.0% |
| 2.5 & KG | İlk Motor | 230 | 110 | 120 | 47.8% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 230 | 116 | 114 | 50.4% | 100.0% |
| 2Y | Meta | 500 | 234 | 266 | 46.8% | 100.0% |
| 2Y | Temel motor | 500 | 234 | 266 | 46.8% | 100.0% |
| 2Y | Nesine | 500 | 233 | 267 | 46.6% | 100.0% |
| 2Y | İlk Motor | 239 | 111 | 128 | 46.4% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 239 | 110 | 129 | 46.0% | 100.0% |
| 2Y KG | Meta | 416 | 302 | 114 | 72.6% | 100.0% |
| 2Y KG | Temel motor | 416 | 302 | 114 | 72.6% | 100.0% |
| 2Y KG | Nesine | 416 | 302 | 114 | 72.6% | 100.0% |
| 2Y KG | İlk Motor | 215 | 155 | 60 | 72.1% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 215 | 154 | 61 | 71.6% | 100.0% |
| 3.5 | Meta | 391 | 252 | 139 | 64.5% | 100.0% |
| 3.5 | Temel motor | 391 | 252 | 139 | 64.5% | 100.0% |
| 3.5 | Nesine | 391 | 251 | 140 | 64.2% | 100.0% |
| 3.5 | İlk Motor | 224 | 138 | 86 | 61.6% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 224 | 138 | 86 | 61.6% | 100.0% |
| 4.5 | Meta | 136 | 93 | 43 | 68.4% | 100.0% |
| 4.5 | Temel motor | 136 | 93 | 43 | 68.4% | 100.0% |
| 4.5 | Nesine | 136 | 93 | 43 | 68.4% | 100.0% |
| 4.5 | İlk Motor | 89 | 56 | 33 | 62.9% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 89 | 59 | 30 | 66.3% | 100.0% |
| Dep 1.5 | Meta | 345 | 220 | 125 | 63.8% | 100.0% |
| Dep 1.5 | Temel motor | 345 | 220 | 125 | 63.8% | 100.0% |
| Dep 1.5 | Nesine | 345 | 215 | 130 | 62.3% | 100.0% |
| En Çok Gol Yarı | Meta | 381 | 182 | 199 | 47.8% | 100.0% |
| En Çok Gol Yarı | Temel motor | 381 | 182 | 199 | 47.8% | 100.0% |
| En Çok Gol Yarı | Nesine | 381 | 182 | 199 | 47.8% | 100.0% |
| Ev 1.5 | Meta | 396 | 250 | 146 | 63.1% | 100.0% |
| Ev 1.5 | Temel motor | 396 | 250 | 146 | 63.1% | 100.0% |
| Ev 1.5 | Nesine | 396 | 248 | 148 | 62.6% | 100.0% |
| Gol Aralığı | Meta | 392 | 164 | 228 | 41.8% | 100.0% |
| Gol Aralığı | Temel motor | 392 | 164 | 228 | 41.8% | 100.0% |
| Gol Aralığı | Nesine | 392 | 164 | 228 | 41.8% | 100.0% |
| Hnd(+1) | Meta | 257 | 158 | 99 | 61.5% | 100.0% |
| Hnd(+1) | Temel motor | 257 | 158 | 99 | 61.5% | 100.0% |
| Hnd(+1) | Nesine | 257 | 159 | 98 | 61.9% | 100.0% |
| Hnd(-1) | Meta | 353 | 190 | 163 | 53.8% | 100.0% |
| Hnd(-1) | Temel motor | 353 | 190 | 163 | 53.8% | 100.0% |
| Hnd(-1) | Nesine | 353 | 192 | 161 | 54.4% | 100.0% |
| KG | Meta | 480 | 282 | 198 | 58.8% | 100.0% |
| KG | Temel motor | 480 | 282 | 198 | 58.8% | 100.0% |
| KG | Nesine | 480 | 277 | 203 | 57.7% | 100.0% |
| KG | İlk Motor | 235 | 142 | 93 | 60.4% | 100.0% |
| KG | Temel motor (aynı maçlar) | 235 | 147 | 88 | 62.6% | 100.0% |
| MS | Meta | 492 | 243 | 249 | 49.4% | 100.0% |
| MS | Temel motor | 492 | 244 | 248 | 49.6% | 100.0% |
| MS | Nesine | 492 | 246 | 246 | 50.0% | 100.0% |
| MS | İlk Motor | 230 | 117 | 113 | 50.9% | 100.0% |
| MS | Temel motor (aynı maçlar) | 230 | 113 | 117 | 49.1% | 100.0% |
| MS | Pro | 103 | 55 | 48 | 53.4% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 103 | 54 | 49 | 52.4% | 100.0% |
| MS & 2.5 | Meta | 306 | 108 | 198 | 35.3% | 100.0% |
| MS & 2.5 | Temel motor | 306 | 108 | 198 | 35.3% | 100.0% |
| MS & 2.5 | Nesine | 306 | 109 | 197 | 35.6% | 100.0% |
| MS & 2.5 | İlk Motor | 215 | 75 | 140 | 34.9% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 215 | 75 | 140 | 34.9% | 100.0% |
| MS & KG | Meta | 390 | 121 | 269 | 31.0% | 100.0% |
| MS & KG | Temel motor | 390 | 121 | 269 | 31.0% | 100.0% |
| MS & KG | Nesine | 390 | 110 | 280 | 28.2% | 100.0% |
| İY | Meta | 231 | 104 | 127 | 45.0% | 100.0% |
| İY | Temel motor | 231 | 104 | 127 | 45.0% | 100.0% |
| İY | Nesine | 231 | 105 | 126 | 45.5% | 100.0% |
| İY | İlk Motor | 191 | 85 | 106 | 44.5% | 100.0% |
| İY | Temel motor (aynı maçlar) | 191 | 89 | 102 | 46.6% | 100.0% |
| İY 1.5 | Meta | 414 | 262 | 152 | 63.3% | 100.0% |
| İY 1.5 | Temel motor | 414 | 262 | 152 | 63.3% | 100.0% |
| İY 1.5 | Nesine | 414 | 262 | 152 | 63.3% | 100.0% |
| İY 1.5 | İlk Motor | 225 | 128 | 97 | 56.9% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 225 | 133 | 92 | 59.1% | 100.0% |
| İY KG | Meta | 245 | 187 | 58 | 76.3% | 100.0% |
| İY KG | Temel motor | 245 | 187 | 58 | 76.3% | 100.0% |
| İY KG | Nesine | 245 | 187 | 58 | 76.3% | 100.0% |
| İY KG | İlk Motor | 153 | 113 | 40 | 73.9% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 153 | 113 | 40 | 73.9% | 100.0% |
| İY/MS | Meta | 231 | 66 | 165 | 28.6% | 100.0% |
| İY/MS | Temel motor | 231 | 66 | 165 | 28.6% | 100.0% |
| İY/MS | Nesine | 231 | 68 | 163 | 29.4% | 100.0% |
| İY/MS | İlk Motor | 191 | 52 | 139 | 27.2% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 191 | 55 | 136 | 28.8% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
