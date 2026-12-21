# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7474 tekil maç-pazar kaydı · 6169 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 116 | meta | 0.5386 | 0.3553 | 0.0535 | — |
| 1.5 | deneysel | Hayır | 116 | motor | 0.5381 | 0.3549 | 0.0577 | — |
| 1.5 | deneysel | Hayır | 116 | nesine | 0.5538 | 0.3644 | 0.0793 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 372 | meta | 0.6838 | 0.4897 | 0.0616 | — |
| 2.5 | deneysel | Hayır | 372 | motor | 0.6838 | 0.4897 | 0.0617 | — |
| 2.5 | deneysel | Hayır | 372 | nesine | 0.6971 | 0.4985 | 0.0687 | — |
| 2.5 & KG | deneysel | Hayır | 254 | meta | 1.1837 | 0.6464 | 0.0372 | — |
| 2.5 & KG | deneysel | Hayır | 254 | motor | 1.1836 | 0.6462 | 0.0395 | — |
| 2.5 & KG | deneysel | Hayır | 254 | nesine | 1.1913 | 0.6484 | 0.0162 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 333 | meta | 1.0465 | 0.6285 | 0.0281 | — |
| 2Y | deneysel | Hayır | 333 | motor | 1.0467 | 0.6285 | 0.0277 | — |
| 2Y | deneysel | Hayır | 333 | nesine | 1.0523 | 0.6295 | 0.0229 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 281 | meta | 0.5814 | 0.3935 | 0.0214 | — |
| 2Y KG | deneysel | Hayır | 281 | motor | 0.5814 | 0.3935 | 0.0216 | — |
| 2Y KG | deneysel | Hayır | 281 | nesine | 0.5929 | 0.4011 | 0.0746 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 246 | meta | 0.6743 | 0.4819 | 0.0677 | — |
| 3.5 | deneysel | Hayır | 246 | motor | 0.6740 | 0.4817 | 0.0675 | — |
| 3.5 | deneysel | Hayır | 246 | nesine | 0.6962 | 0.4995 | 0.1164 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 36 | meta | 0.6823 | 0.4843 | 0.1360 | — |
| 4.5 | deneysel | Hayır | 36 | motor | 0.6836 | 0.4853 | 0.1376 | — |
| 4.5 | deneysel | Hayır | 36 | nesine | 0.7672 | 0.5353 | 0.2434 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 222 | meta | 0.6487 | 0.4576 | 0.0253 | — |
| Dep 1.5 | deneysel | Hayır | 222 | motor | 0.6486 | 0.4576 | 0.0252 | — |
| Dep 1.5 | deneysel | Hayır | 222 | nesine | 0.6557 | 0.4638 | 0.0791 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 250 | meta | 1.0489 | 0.6316 | 0.0441 | — |
| En Çok Gol Yarı | deneysel | Hayır | 250 | motor | 1.0488 | 0.6316 | 0.0442 | — |
| En Çok Gol Yarı | deneysel | Hayır | 250 | nesine | 1.0478 | 0.6304 | 0.0220 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 272 | meta | 0.6528 | 0.4612 | 0.0706 | — |
| Ev 1.5 | deneysel | Hayır | 272 | motor | 0.6528 | 0.4612 | 0.0706 | — |
| Ev 1.5 | deneysel | Hayır | 272 | nesine | 0.6495 | 0.4587 | 0.0252 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 255 | meta | 1.2396 | 0.6885 | 0.0576 | — |
| Gol Aralığı | deneysel | Hayır | 255 | motor | 1.2397 | 0.6886 | 0.0590 | — |
| Gol Aralığı | deneysel | Hayır | 255 | nesine | 1.2455 | 0.6923 | 0.0843 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 167 | meta | 0.9184 | 0.5346 | 0.0571 | — |
| Hnd(+1) | deneysel | Hayır | 167 | motor | 0.9186 | 0.5347 | 0.0641 | — |
| Hnd(+1) | deneysel | Hayır | 167 | nesine | 0.9489 | 0.5484 | 0.0901 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 225 | meta | 0.9881 | 0.5856 | 0.0549 | — |
| Hnd(-1) | deneysel | Hayır | 225 | motor | 0.9881 | 0.5856 | 0.0549 | — |
| Hnd(-1) | deneysel | Hayır | 225 | nesine | 1.0105 | 0.5960 | 0.0750 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 314 | meta | 0.6660 | 0.4733 | 0.0397 | — |
| KG | deneysel | Hayır | 314 | motor | 0.6660 | 0.4733 | 0.0395 | — |
| KG | deneysel | Hayır | 314 | nesine | 0.6669 | 0.4739 | 0.0315 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 296 | meta | 0.9912 | 0.5953 | 0.0434 | — |
| MS | deneysel | Hayır | 296 | motor | 0.9910 | 0.5952 | 0.0455 | — |
| MS | deneysel | Hayır | 296 | nesine | 1.0009 | 0.6014 | 0.0789 | — |
| MS | deneysel | Evet | 99 | meta | 0.9881 | 0.5880 | 0.0986 | — |
| MS | deneysel | Evet | 99 | motor | 0.9881 | 0.5880 | 0.1078 | — |
| MS | deneysel | Evet | 99 | nesine | 0.9853 | 0.5850 | 0.0887 | — |
| MS | deneysel | Evet | 99 | pro | 1.0004 | 0.5982 | 0.0549 | — |
| MS & 2.5 | deneysel | Hayır | 182 | meta | 1.5815 | 0.7490 | 0.0634 | — |
| MS & 2.5 | deneysel | Hayır | 182 | motor | 1.5811 | 0.7488 | 0.0727 | — |
| MS & 2.5 | deneysel | Hayır | 182 | nesine | 1.5811 | 0.7472 | 0.0493 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 254 | meta | 1.5913 | 0.7672 | 0.0413 | — |
| MS & KG | deneysel | Hayır | 254 | motor | 1.5910 | 0.7672 | 0.0435 | — |
| MS & KG | deneysel | Hayır | 254 | nesine | 1.5925 | 0.7669 | 0.0258 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 216 | meta | 1.0251 | 0.6213 | 0.0445 | — |
| İY | deneysel | Hayır | 216 | motor | 1.0250 | 0.6213 | 0.0446 | — |
| İY | deneysel | Hayır | 216 | nesine | 1.0208 | 0.6197 | 0.0234 | — |
| İY 1.5 | deneysel | Hayır | 284 | meta | 0.6720 | 0.4792 | 0.0509 | — |
| İY 1.5 | deneysel | Hayır | 284 | motor | 0.6719 | 0.4791 | 0.0537 | — |
| İY 1.5 | deneysel | Hayır | 284 | nesine | 0.6819 | 0.4874 | 0.0616 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 128 | meta | 0.6001 | 0.4073 | 0.0634 | — |
| İY KG | deneysel | Hayır | 128 | motor | 0.6000 | 0.4073 | 0.0626 | — |
| İY KG | deneysel | Hayır | 128 | nesine | 0.6784 | 0.4459 | 0.1630 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 216 | meta | 1.9695 | 0.8279 | 0.0457 | — |
| İY/MS | deneysel | Hayır | 216 | motor | 1.9695 | 0.8277 | 0.0505 | — |
| İY/MS | deneysel | Hayır | 216 | nesine | 1.9867 | 0.8314 | 0.0577 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 111 | 0.6242 | 0.5971 | 0.4244 | 0.4069 |
| 2.5 | 219 | 0.7159 | 0.6685 | 0.5138 | 0.4745 |
| 2.5 & KG | 215 | 1.2308 | 1.1701 | 0.6680 | 0.6395 |
| 2Y | 224 | 1.0480 | 1.0375 | 0.6358 | 0.6265 |
| 2Y KG | 200 | 0.5903 | 0.5799 | 0.4008 | 0.3925 |
| 3.5 | 209 | 0.6882 | 0.6528 | 0.4902 | 0.4621 |
| 4.5 | 86 | 0.7168 | 0.6680 | 0.5030 | 0.4692 |
| KG | 220 | 0.6776 | 0.6574 | 0.4837 | 0.4649 |
| MS | 215 | 1.0245 | 0.9903 | 0.6164 | 0.5936 |
| MS & 2.5 | 201 | 1.6403 | 1.5795 | 0.7772 | 0.7529 |
| İY | 180 | 1.0437 | 1.0327 | 0.6339 | 0.6250 |
| İY 1.5 | 210 | 0.6877 | 0.6682 | 0.4926 | 0.4760 |
| İY KG | 144 | 0.5874 | 0.5729 | 0.3949 | 0.3832 |
| İY/MS | 180 | 1.9985 | 1.9653 | 0.8393 | 0.8251 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 111/174 | 78/111 | 79/111 | 79/111 | 0.6242 / 0.5971 / 0.6523 | 0.4244 / 0.4069 / 0.4380 |
| 2.5 | 219/372 | 126/219 | 140/219 | 141/219 | 0.7159 / 0.6685 / 0.6749 | 0.5138 / 0.4745 / 0.4770 |
| 2.5 & KG | 215/321 | 101/215 | 109/215 | 109/215 | 1.2308 / 1.1701 / 1.1737 | 0.6680 / 0.6395 / 0.6391 |
| 2Y | 224/404 | 107/224 | 104/224 | 104/224 | 1.0480 / 1.0375 / 1.0372 | 0.6358 / 0.6265 / 0.6260 |
| 2Y KG | 200/335 | 145/200 | 144/200 | 144/200 | 0.5903 / 0.5799 / 0.5830 | 0.4008 / 0.3925 / 0.3954 |
| 3.5 | 209/318 | 126/209 | 127/209 | 127/209 | 0.6882 / 0.6528 / 0.6601 | 0.4902 / 0.4621 / 0.4695 |
| 4.5 | 86/123 | 54/86 | 57/86 | 57/86 | 0.7168 / 0.6680 / 0.7610 | 0.5030 / 0.4692 / 0.5186 |
| Dep 1.5 | 0/284 | — | — | — | — | — |
| En Çok Gol Yarı | 0/316 | — | — | — | — | — |
| Ev 1.5 | 0/326 | — | — | — | — | — |
| Gol Aralığı | 0/323 | — | — | — | — | — |
| Hnd(+1) | 0/220 | — | — | — | — | — |
| Hnd(-1) | 0/298 | — | — | — | — | — |
| KG | 220/390 | 133/220 | 139/220 | 138/220 | 0.6776 / 0.6574 / 0.6534 | 0.4837 / 0.4649 / 0.4613 |
| MS | 215/395 | 113/215 | 108/215 | 108/215 | 1.0245 / 0.9903 / 0.9898 | 0.6164 / 0.5936 / 0.5941 |
| MS & 2.5 | 201/268 | 71/201 | 71/201 | 72/201 | 1.6403 / 1.5795 / 1.5772 | 0.7772 / 0.7529 / 0.7526 |
| MS & KG | 0/321 | — | — | — | — | — |
| İY | 180/216 | 80/180 | 82/180 | 82/180 | 1.0437 / 1.0327 / 1.0285 | 0.6339 / 0.6250 / 0.6228 |
| İY 1.5 | 210/339 | 118/210 | 124/210 | 124/210 | 0.6877 / 0.6682 / 0.6751 | 0.4926 / 0.4760 / 0.4824 |
| İY KG | 144/210 | 108/144 | 108/144 | 108/144 | 0.5874 / 0.5729 / 0.6342 | 0.3949 / 0.3832 / 0.4123 |
| İY/MS | 180/216 | 49/180 | 52/180 | 53/180 | 1.9985 / 1.9653 / 1.9820 | 0.8393 / 0.8251 / 0.8271 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 111 | 78/111 | 79/111 | 79/111 |
| 2.5 | 219 | 126/219 | 140/219 | 141/219 |
| 2.5 & KG | 215 | 101/215 | 109/215 | 109/215 |
| 2Y | 224 | 107/224 | 104/224 | 104/224 |
| 2Y KG | 200 | 145/200 | 144/200 | 144/200 |
| 3.5 | 209 | 126/209 | 127/209 | 127/209 |
| 4.5 | 86 | 54/86 | 57/86 | 57/86 |
| KG | 220 | 133/220 | 139/220 | 138/220 |
| MS | 215 | 113/215 | 108/215 | 108/215 |
| MS & 2.5 | 201 | 71/201 | 71/201 | 72/201 |
| İY | 180 | 80/180 | 82/180 | 82/180 |
| İY 1.5 | 210 | 118/210 | 124/210 | 124/210 |
| İY KG | 144 | 108/144 | 108/144 | 108/144 |
| İY/MS | 180 | 49/180 | 52/180 | 53/180 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 107 | 78.5% | 0.0369 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1075 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 64 | 64.1% | 0.0725 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 20 | 70.0% | 0.0561 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 180 | 56.7% | 0.0584 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 108 | 61.1% | 0.0853 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 32 | 53.1% | 0.0636 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 109 | 51.4% | 0.0269 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 111 | 45.9% | 0.0453 |
| 2.5 & KG | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3663 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 13 | 69.2% | 0.0912 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1731 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 25 | 64.0% | 0.1763 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 68 | 57.4% | 0.0668 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 146 | 43.2% | 0.0159 |
| 2Y | deneysel | Hayır | 2.2–3 | 75 | 33.3% | 0.0346 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 238 | 75.2% | 0.0293 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 24 | 54.2% | 0.1167 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0660 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 105 | 63.8% | 0.0969 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 34 | 70.6% | 0.0427 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 68 | 47.1% | 0.1354 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 39 | 56.4% | 0.0327 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 34 | 64.7% | 0.1503 |
| 4.5 | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.5404 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 80 | 76.2% | 0.0497 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 31 | 61.3% | 0.0378 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 78 | 48.7% | 0.0992 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 33 | 60.6% | 0.0870 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 68 | 52.9% | 0.0663 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 182 | 47.8% | 0.0358 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 50 | 74.0% | 0.0296 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 28 | 64.3% | 0.0062 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 118 | 62.7% | 0.1236 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 76 | 56.6% | 0.0392 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 138 | 40.6% | 0.0638 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 110 | 39.1% | 0.0398 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 7 | 14.3% | 0.2152 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 71 | 69.0% | 0.0868 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 23 | 65.2% | 0.0698 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 39 | 56.4% | 0.0175 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 24 | 50.0% | 0.0444 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 10 | 40.0% | 0.1763 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 36 | 69.4% | 0.0974 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 22 | 77.3% | 0.1400 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 64 | 56.2% | 0.0189 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 71 | 40.8% | 0.0651 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 32 | 40.6% | 0.1159 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 25 | 64.0% | 0.1320 |
| KG | deneysel | Hayır | 1.25–1.3 | 23 | 69.6% | 0.0599 |
| KG | deneysel | Hayır | 1.3–1.5 | 157 | 60.5% | 0.0218 |
| KG | deneysel | Hayır | 1.5–1.8 | 109 | 60.6% | 0.0791 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 39 | 74.4% | 0.0190 |
| MS | deneysel | Hayır | 1.25–1.3 | 10 | 50.0% | 0.1487 |
| MS | deneysel | Hayır | 1.3–1.5 | 57 | 57.9% | 0.0086 |
| MS | deneysel | Hayır | 1.5–1.8 | 84 | 51.2% | 0.0868 |
| MS | deneysel | Hayır | 1.8–2.2 | 92 | 38.0% | 0.0389 |
| MS | deneysel | Hayır | 2.2–3 | 14 | 21.4% | 0.1479 |
| MS | deneysel | Evet | 1–1.25 | 11 | 81.8% | 0.2700 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 9 | 55.6% | 0.3830 |
| MS | deneysel | Evet | 1.5–1.8 | 26 | 57.7% | 0.1310 |
| MS | deneysel | Evet | 1.8–2.2 | 41 | 41.5% | 0.0749 |
| MS | deneysel | Evet | 2.2–3 | 8 | 12.5% | 0.2506 |
| MS & 2.5 | deneysel | Hayır | 1–1.25 | 3 | 66.7% | 0.2569 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3612 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 20 | 55.0% | 0.1268 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 30 | 50.0% | 0.0895 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 78 | 32.1% | 0.0854 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 45 | 26.7% | 0.0238 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3212 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.2177 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 11 | 54.5% | 0.0662 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 21 | 38.1% | 0.1499 |
| MS & KG | deneysel | Hayır | 2.2–3 | 103 | 33.0% | 0.0205 |
| MS & KG | deneysel | Hayır | 3–5 | 115 | 28.7% | 0.0546 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 45 | 55.6% | 0.1400 |
| İY | deneysel | Hayır | 1.8–2.2 | 148 | 39.9% | 0.0168 |
| İY | deneysel | Hayır | 2.2–3 | 17 | 41.2% | 0.0405 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 65 | 66.2% | 0.0312 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 38 | 57.9% | 0.0756 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 132 | 59.1% | 0.0409 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 49 | 61.2% | 0.0850 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 128 | 72.7% | 0.0634 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 23 | 56.5% | 0.0990 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 35 | 25.7% | 0.1288 |
| İY/MS | deneysel | Hayır | 2.2–3 | 91 | 30.8% | 0.0797 |
| İY/MS | deneysel | Hayır | 3–5 | 64 | 17.2% | 0.0841 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 174 | 126 | 48 | 72.4% | 100.0% |
| 1.5 | Temel motor | 174 | 126 | 48 | 72.4% | 100.0% |
| 1.5 | Nesine | 174 | 126 | 48 | 72.4% | 100.0% |
| 1.5 | İlk Motor | 111 | 78 | 33 | 70.3% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 111 | 79 | 32 | 71.2% | 100.0% |
| 2.5 | Meta | 372 | 223 | 149 | 59.9% | 100.0% |
| 2.5 | Temel motor | 372 | 223 | 149 | 59.9% | 100.0% |
| 2.5 | Nesine | 372 | 223 | 149 | 59.9% | 100.0% |
| 2.5 | İlk Motor | 219 | 126 | 93 | 57.5% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 219 | 140 | 79 | 63.9% | 100.0% |
| 2.5 & KG | Meta | 321 | 150 | 171 | 46.7% | 100.0% |
| 2.5 & KG | Temel motor | 321 | 150 | 171 | 46.7% | 100.0% |
| 2.5 & KG | Nesine | 321 | 149 | 172 | 46.4% | 100.0% |
| 2.5 & KG | İlk Motor | 215 | 101 | 114 | 47.0% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 215 | 109 | 106 | 50.7% | 100.0% |
| 2Y | Meta | 404 | 187 | 217 | 46.3% | 100.0% |
| 2Y | Temel motor | 404 | 187 | 217 | 46.3% | 100.0% |
| 2Y | Nesine | 404 | 188 | 216 | 46.5% | 100.0% |
| 2Y | İlk Motor | 224 | 107 | 117 | 47.8% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 224 | 104 | 120 | 46.4% | 100.0% |
| 2Y KG | Meta | 335 | 245 | 90 | 73.1% | 100.0% |
| 2Y KG | Temel motor | 335 | 245 | 90 | 73.1% | 100.0% |
| 2Y KG | Nesine | 335 | 245 | 90 | 73.1% | 100.0% |
| 2Y KG | İlk Motor | 200 | 145 | 55 | 72.5% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 200 | 144 | 56 | 72.0% | 100.0% |
| 3.5 | Meta | 318 | 199 | 119 | 62.6% | 100.0% |
| 3.5 | Temel motor | 318 | 199 | 119 | 62.6% | 100.0% |
| 3.5 | Nesine | 318 | 198 | 120 | 62.3% | 100.0% |
| 3.5 | İlk Motor | 209 | 126 | 83 | 60.3% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 209 | 127 | 82 | 60.8% | 100.0% |
| 4.5 | Meta | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | Temel motor | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | Nesine | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | İlk Motor | 86 | 54 | 32 | 62.8% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 86 | 57 | 29 | 66.3% | 100.0% |
| Dep 1.5 | Meta | 284 | 177 | 107 | 62.3% | 100.0% |
| Dep 1.5 | Temel motor | 284 | 177 | 107 | 62.3% | 100.0% |
| Dep 1.5 | Nesine | 284 | 172 | 112 | 60.6% | 100.0% |
| En Çok Gol Yarı | Meta | 316 | 152 | 164 | 48.1% | 100.0% |
| En Çok Gol Yarı | Temel motor | 316 | 152 | 164 | 48.1% | 100.0% |
| En Çok Gol Yarı | Nesine | 316 | 152 | 164 | 48.1% | 100.0% |
| Ev 1.5 | Meta | 326 | 210 | 116 | 64.4% | 100.0% |
| Ev 1.5 | Temel motor | 326 | 210 | 116 | 64.4% | 100.0% |
| Ev 1.5 | Nesine | 326 | 207 | 119 | 63.5% | 100.0% |
| Gol Aralığı | Meta | 323 | 129 | 194 | 39.9% | 100.0% |
| Gol Aralığı | Temel motor | 323 | 129 | 194 | 39.9% | 100.0% |
| Gol Aralığı | Nesine | 323 | 129 | 194 | 39.9% | 100.0% |
| Hnd(+1) | Meta | 220 | 135 | 85 | 61.4% | 100.0% |
| Hnd(+1) | Temel motor | 220 | 135 | 85 | 61.4% | 100.0% |
| Hnd(+1) | Nesine | 220 | 136 | 84 | 61.8% | 100.0% |
| Hnd(-1) | Meta | 298 | 161 | 137 | 54.0% | 100.0% |
| Hnd(-1) | Temel motor | 298 | 161 | 137 | 54.0% | 100.0% |
| Hnd(-1) | Nesine | 298 | 163 | 135 | 54.7% | 100.0% |
| KG | Meta | 390 | 239 | 151 | 61.3% | 100.0% |
| KG | Temel motor | 390 | 239 | 151 | 61.3% | 100.0% |
| KG | Nesine | 390 | 233 | 157 | 59.7% | 100.0% |
| KG | İlk Motor | 220 | 133 | 87 | 60.5% | 100.0% |
| KG | Temel motor (aynı maçlar) | 220 | 139 | 81 | 63.2% | 100.0% |
| MS | Meta | 395 | 199 | 196 | 50.4% | 100.0% |
| MS | Temel motor | 395 | 200 | 195 | 50.6% | 100.0% |
| MS | Nesine | 395 | 201 | 194 | 50.9% | 100.0% |
| MS | İlk Motor | 215 | 113 | 102 | 52.6% | 100.0% |
| MS | Temel motor (aynı maçlar) | 215 | 108 | 107 | 50.2% | 100.0% |
| MS | Pro | 99 | 53 | 46 | 53.5% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 99 | 52 | 47 | 52.5% | 100.0% |
| MS & 2.5 | Meta | 268 | 95 | 173 | 35.4% | 100.0% |
| MS & 2.5 | Temel motor | 268 | 95 | 173 | 35.4% | 100.0% |
| MS & 2.5 | Nesine | 268 | 96 | 172 | 35.8% | 100.0% |
| MS & 2.5 | İlk Motor | 201 | 71 | 130 | 35.3% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 201 | 71 | 130 | 35.3% | 100.0% |
| MS & KG | Meta | 321 | 106 | 215 | 33.0% | 100.0% |
| MS & KG | Temel motor | 321 | 106 | 215 | 33.0% | 100.0% |
| MS & KG | Nesine | 321 | 96 | 225 | 29.9% | 100.0% |
| İY | Meta | 216 | 96 | 120 | 44.4% | 100.0% |
| İY | Temel motor | 216 | 96 | 120 | 44.4% | 100.0% |
| İY | Nesine | 216 | 97 | 119 | 44.9% | 100.0% |
| İY | İlk Motor | 180 | 80 | 100 | 44.4% | 100.0% |
| İY | Temel motor (aynı maçlar) | 180 | 82 | 98 | 45.6% | 100.0% |
| İY 1.5 | Meta | 339 | 210 | 129 | 61.9% | 100.0% |
| İY 1.5 | Temel motor | 339 | 210 | 129 | 61.9% | 100.0% |
| İY 1.5 | Nesine | 339 | 210 | 129 | 61.9% | 100.0% |
| İY 1.5 | İlk Motor | 210 | 118 | 92 | 56.2% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 210 | 124 | 86 | 59.0% | 100.0% |
| İY KG | Meta | 210 | 160 | 50 | 76.2% | 100.0% |
| İY KG | Temel motor | 210 | 160 | 50 | 76.2% | 100.0% |
| İY KG | Nesine | 210 | 160 | 50 | 76.2% | 100.0% |
| İY KG | İlk Motor | 144 | 108 | 36 | 75.0% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 144 | 108 | 36 | 75.0% | 100.0% |
| İY/MS | Meta | 216 | 62 | 154 | 28.7% | 100.0% |
| İY/MS | Temel motor | 216 | 62 | 154 | 28.7% | 100.0% |
| İY/MS | Nesine | 216 | 63 | 153 | 29.2% | 100.0% |
| İY/MS | İlk Motor | 180 | 49 | 131 | 27.2% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 180 | 52 | 128 | 28.9% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
