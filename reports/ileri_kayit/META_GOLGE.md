# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7803 tekil maç-pazar kaydı · 6337 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 119 | meta | 0.5426 | 0.3588 | 0.0449 | — |
| 1.5 | deneysel | Hayır | 119 | motor | 0.5421 | 0.3585 | 0.0489 | — |
| 1.5 | deneysel | Hayır | 119 | nesine | 0.5605 | 0.3693 | 0.0809 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 385 | meta | 0.6840 | 0.4900 | 0.0628 | — |
| 2.5 | deneysel | Hayır | 385 | motor | 0.6840 | 0.4900 | 0.0629 | — |
| 2.5 | deneysel | Hayır | 385 | nesine | 0.6968 | 0.4983 | 0.0728 | — |
| 2.5 & KG | deneysel | Hayır | 260 | meta | 1.1797 | 0.6451 | 0.0368 | — |
| 2.5 & KG | deneysel | Hayır | 260 | motor | 1.1795 | 0.6450 | 0.0370 | — |
| 2.5 & KG | deneysel | Hayır | 260 | nesine | 1.1863 | 0.6471 | 0.0190 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 348 | meta | 1.0475 | 0.6286 | 0.0264 | — |
| 2Y | deneysel | Hayır | 348 | motor | 1.0476 | 0.6286 | 0.0259 | — |
| 2Y | deneysel | Hayır | 348 | nesine | 1.0532 | 0.6294 | 0.0185 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 294 | meta | 0.5832 | 0.3951 | 0.0173 | — |
| 2Y KG | deneysel | Hayır | 294 | motor | 0.5832 | 0.3951 | 0.0175 | — |
| 2Y KG | deneysel | Hayır | 294 | nesine | 0.5988 | 0.4047 | 0.0732 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 255 | meta | 0.6718 | 0.4795 | 0.0644 | — |
| 3.5 | deneysel | Hayır | 255 | motor | 0.6716 | 0.4793 | 0.0643 | — |
| 3.5 | deneysel | Hayır | 255 | nesine | 0.6933 | 0.4969 | 0.1129 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 36 | meta | 0.6823 | 0.4843 | 0.1360 | — |
| 4.5 | deneysel | Hayır | 36 | motor | 0.6836 | 0.4853 | 0.1376 | — |
| 4.5 | deneysel | Hayır | 36 | nesine | 0.7672 | 0.5353 | 0.2434 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 231 | meta | 0.6438 | 0.4528 | 0.0140 | — |
| Dep 1.5 | deneysel | Hayır | 231 | motor | 0.6437 | 0.4528 | 0.0146 | — |
| Dep 1.5 | deneysel | Hayır | 231 | nesine | 0.6485 | 0.4570 | 0.0678 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 256 | meta | 1.0525 | 0.6343 | 0.0366 | — |
| En Çok Gol Yarı | deneysel | Hayır | 256 | motor | 1.0525 | 0.6342 | 0.0367 | — |
| En Çok Gol Yarı | deneysel | Hayır | 256 | nesine | 1.0518 | 0.6334 | 0.0146 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 284 | meta | 0.6548 | 0.4632 | 0.0743 | — |
| Ev 1.5 | deneysel | Hayır | 284 | motor | 0.6547 | 0.4632 | 0.0743 | — |
| Ev 1.5 | deneysel | Hayır | 284 | nesine | 0.6515 | 0.4609 | 0.0321 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 261 | meta | 1.2393 | 0.6870 | 0.0516 | — |
| Gol Aralığı | deneysel | Hayır | 261 | motor | 1.2394 | 0.6870 | 0.0530 | — |
| Gol Aralığı | deneysel | Hayır | 261 | nesine | 1.2450 | 0.6904 | 0.0784 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 171 | meta | 0.9186 | 0.5348 | 0.0609 | — |
| Hnd(+1) | deneysel | Hayır | 171 | motor | 0.9188 | 0.5349 | 0.0677 | — |
| Hnd(+1) | deneysel | Hayır | 171 | nesine | 0.9486 | 0.5485 | 0.0906 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 235 | meta | 0.9934 | 0.5893 | 0.0510 | — |
| Hnd(-1) | deneysel | Hayır | 235 | motor | 0.9934 | 0.5892 | 0.0511 | — |
| Hnd(-1) | deneysel | Hayır | 235 | nesine | 1.0155 | 0.5997 | 0.0779 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 330 | meta | 0.6679 | 0.4752 | 0.0323 | — |
| KG | deneysel | Hayır | 330 | motor | 0.6679 | 0.4752 | 0.0322 | — |
| KG | deneysel | Hayır | 330 | nesine | 0.6694 | 0.4765 | 0.0416 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 311 | meta | 0.9903 | 0.5943 | 0.0427 | — |
| MS | deneysel | Hayır | 311 | motor | 0.9900 | 0.5942 | 0.0447 | — |
| MS | deneysel | Hayır | 311 | nesine | 0.9986 | 0.5998 | 0.0719 | — |
| MS | deneysel | Evet | 100 | meta | 0.9819 | 0.5836 | 0.1007 | — |
| MS | deneysel | Evet | 100 | motor | 0.9818 | 0.5835 | 0.1097 | — |
| MS | deneysel | Evet | 100 | nesine | 0.9779 | 0.5800 | 0.0900 | — |
| MS | deneysel | Evet | 100 | pro | 0.9949 | 0.5942 | 0.0580 | — |
| MS & 2.5 | deneysel | Hayır | 187 | meta | 1.5737 | 0.7463 | 0.0701 | — |
| MS & 2.5 | deneysel | Hayır | 187 | motor | 1.5733 | 0.7462 | 0.0791 | — |
| MS & 2.5 | deneysel | Hayır | 187 | nesine | 1.5725 | 0.7444 | 0.0517 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 260 | meta | 1.5931 | 0.7683 | 0.0382 | — |
| MS & KG | deneysel | Hayır | 260 | motor | 1.5929 | 0.7682 | 0.0404 | — |
| MS & KG | deneysel | Hayır | 260 | nesine | 1.5948 | 0.7682 | 0.0283 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 217 | meta | 1.0237 | 0.6204 | 0.0420 | — |
| İY | deneysel | Hayır | 217 | motor | 1.0235 | 0.6203 | 0.0421 | — |
| İY | deneysel | Hayır | 217 | nesine | 1.0189 | 0.6185 | 0.0242 | — |
| İY 1.5 | deneysel | Hayır | 297 | meta | 0.6709 | 0.4782 | 0.0523 | — |
| İY 1.5 | deneysel | Hayır | 297 | motor | 0.6708 | 0.4781 | 0.0549 | — |
| İY 1.5 | deneysel | Hayır | 297 | nesine | 0.6802 | 0.4861 | 0.0606 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 132 | meta | 0.5994 | 0.4066 | 0.0619 | — |
| İY KG | deneysel | Hayır | 132 | motor | 0.5993 | 0.4066 | 0.0612 | — |
| İY KG | deneysel | Hayır | 132 | nesine | 0.6771 | 0.4449 | 0.1619 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 217 | meta | 1.9642 | 0.8258 | 0.0429 | — |
| İY/MS | deneysel | Hayır | 217 | motor | 1.9642 | 0.8256 | 0.0477 | — |
| İY/MS | deneysel | Hayır | 217 | nesine | 1.9805 | 0.8288 | 0.0596 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 113 | 0.6252 | 0.6013 | 0.4261 | 0.4106 |
| 2.5 | 222 | 0.7137 | 0.6680 | 0.5118 | 0.4740 |
| 2.5 & KG | 218 | 1.2256 | 1.1666 | 0.6653 | 0.6379 |
| 2Y | 227 | 1.0530 | 1.0420 | 0.6385 | 0.6289 |
| 2Y KG | 203 | 0.5908 | 0.5821 | 0.4013 | 0.3943 |
| 3.5 | 212 | 0.6848 | 0.6528 | 0.4872 | 0.4621 |
| 4.5 | 86 | 0.7168 | 0.6680 | 0.5030 | 0.4692 |
| KG | 223 | 0.6769 | 0.6578 | 0.4831 | 0.4653 |
| MS | 218 | 1.0242 | 0.9900 | 0.6166 | 0.5935 |
| MS & 2.5 | 203 | 1.6344 | 1.5761 | 0.7747 | 0.7517 |
| İY | 181 | 1.0408 | 1.0309 | 0.6319 | 0.6238 |
| İY 1.5 | 213 | 0.6884 | 0.6702 | 0.4933 | 0.4780 |
| İY KG | 145 | 0.5848 | 0.5708 | 0.3927 | 0.3813 |
| İY/MS | 181 | 1.9907 | 1.9589 | 0.8360 | 0.8226 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 113/177 | 79/113 | 80/113 | 80/113 | 0.6252 / 0.6013 / 0.6594 | 0.4261 / 0.4106 / 0.4437 |
| 2.5 | 222/385 | 128/222 | 142/222 | 143/222 | 0.7137 / 0.6680 / 0.6741 | 0.5118 / 0.4740 / 0.4763 |
| 2.5 & KG | 218/327 | 104/218 | 110/218 | 110/218 | 1.2256 / 1.1666 / 1.1694 | 0.6653 / 0.6379 / 0.6372 |
| 2Y | 227/419 | 108/227 | 105/227 | 105/227 | 1.0530 / 1.0420 / 1.0422 | 0.6385 / 0.6289 / 0.6286 |
| 2Y KG | 203/348 | 147/203 | 146/203 | 146/203 | 0.5908 / 0.5821 / 0.5880 | 0.4013 / 0.3943 / 0.3983 |
| 3.5 | 212/327 | 128/212 | 129/212 | 129/212 | 0.6848 / 0.6528 / 0.6602 | 0.4872 / 0.4621 / 0.4695 |
| 4.5 | 86/123 | 54/86 | 57/86 | 57/86 | 0.7168 / 0.6680 / 0.7610 | 0.5030 / 0.4692 / 0.5186 |
| Dep 1.5 | 0/293 | — | — | — | — | — |
| En Çok Gol Yarı | 0/322 | — | — | — | — | — |
| Ev 1.5 | 0/338 | — | — | — | — | — |
| Gol Aralığı | 0/329 | — | — | — | — | — |
| Hnd(+1) | 0/224 | — | — | — | — | — |
| Hnd(-1) | 0/308 | — | — | — | — | — |
| KG | 223/406 | 135/223 | 140/223 | 139/223 | 0.6769 / 0.6578 / 0.6539 | 0.4831 / 0.4653 / 0.4618 |
| MS | 218/411 | 114/218 | 109/218 | 109/218 | 1.0242 / 0.9900 / 0.9894 | 0.6166 / 0.5935 / 0.5939 |
| MS & 2.5 | 203/273 | 72/203 | 72/203 | 73/203 | 1.6344 / 1.5761 / 1.5733 | 0.7747 / 0.7517 / 0.7511 |
| MS & KG | 0/327 | — | — | — | — | — |
| İY | 181/217 | 81/181 | 83/181 | 83/181 | 1.0408 / 1.0309 / 1.0262 | 0.6319 / 0.6238 / 0.6213 |
| İY 1.5 | 213/352 | 119/213 | 125/213 | 125/213 | 0.6884 / 0.6702 / 0.6777 | 0.4933 / 0.4780 / 0.4848 |
| İY KG | 145/214 | 109/145 | 109/145 | 109/145 | 0.5848 / 0.5708 / 0.6306 | 0.3927 / 0.3813 / 0.4097 |
| İY/MS | 181/217 | 50/181 | 53/181 | 54/181 | 1.9907 / 1.9589 / 1.9746 | 0.8360 / 0.8226 / 0.8240 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 113 | 79/113 | 80/113 | 80/113 |
| 2.5 | 222 | 128/222 | 142/222 | 143/222 |
| 2.5 & KG | 218 | 104/218 | 110/218 | 110/218 |
| 2Y | 227 | 108/227 | 105/227 | 105/227 |
| 2Y KG | 203 | 147/203 | 146/203 | 146/203 |
| 3.5 | 212 | 128/212 | 129/212 | 129/212 |
| 4.5 | 86 | 54/86 | 57/86 | 57/86 |
| KG | 223 | 135/223 | 140/223 | 139/223 |
| MS | 218 | 114/218 | 109/218 | 109/218 |
| MS & 2.5 | 203 | 72/203 | 72/203 | 73/203 |
| İY | 181 | 81/181 | 83/181 | 83/181 |
| İY 1.5 | 213 | 119/213 | 125/213 | 125/213 |
| İY KG | 145 | 109/145 | 109/145 | 109/145 |
| İY/MS | 181 | 50/181 | 53/181 | 54/181 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 109 | 78.0% | 0.0315 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1561 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 64 | 64.1% | 0.0725 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 21 | 71.4% | 0.0716 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 186 | 56.5% | 0.0607 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 114 | 61.4% | 0.0886 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 32 | 53.1% | 0.0636 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 112 | 50.9% | 0.0272 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 114 | 45.6% | 0.0444 |
| 2.5 & KG | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3663 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 13 | 69.2% | 0.0912 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1731 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 27 | 66.7% | 0.1909 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 73 | 56.2% | 0.0544 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 153 | 42.5% | 0.0100 |
| 2Y | deneysel | Hayır | 2.2–3 | 76 | 34.2% | 0.0256 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 251 | 74.9% | 0.0259 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 24 | 54.2% | 0.1167 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0660 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 108 | 63.9% | 0.0950 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 36 | 72.2% | 0.0600 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 72 | 47.2% | 0.1333 |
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
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 83 | 77.1% | 0.0597 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 33 | 63.6% | 0.0132 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 81 | 49.4% | 0.0935 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 34 | 61.8% | 0.0990 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 70 | 51.4% | 0.0515 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 186 | 47.3% | 0.0309 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 51 | 74.5% | 0.0329 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 28 | 64.3% | 0.0062 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 125 | 61.6% | 0.1308 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 80 | 56.2% | 0.0363 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 143 | 41.3% | 0.0569 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 111 | 39.6% | 0.0345 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 7 | 14.3% | 0.2152 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 72 | 69.4% | 0.0906 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 23 | 65.2% | 0.0698 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 41 | 56.1% | 0.0184 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 24 | 50.0% | 0.0444 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 11 | 36.4% | 0.2002 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 36 | 69.4% | 0.0974 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 23 | 73.9% | 0.1067 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 67 | 56.7% | 0.0132 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 75 | 41.3% | 0.0589 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 34 | 38.2% | 0.1076 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 25 | 64.0% | 0.1320 |
| KG | deneysel | Hayır | 1.25–1.3 | 23 | 69.6% | 0.0599 |
| KG | deneysel | Hayır | 1.3–1.5 | 164 | 60.4% | 0.0303 |
| KG | deneysel | Hayır | 1.5–1.8 | 118 | 58.5% | 0.0584 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 42 | 76.2% | 0.0365 |
| MS | deneysel | Hayır | 1.25–1.3 | 11 | 45.5% | 0.1930 |
| MS | deneysel | Hayır | 1.3–1.5 | 59 | 57.6% | 0.0108 |
| MS | deneysel | Hayır | 1.5–1.8 | 88 | 51.1% | 0.0841 |
| MS | deneysel | Hayır | 1.8–2.2 | 96 | 38.5% | 0.0339 |
| MS | deneysel | Hayır | 2.2–3 | 15 | 20.0% | 0.1610 |
| MS | deneysel | Evet | 1–1.25 | 12 | 83.3% | 0.2732 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 9 | 55.6% | 0.3830 |
| MS | deneysel | Evet | 1.5–1.8 | 26 | 57.7% | 0.1310 |
| MS | deneysel | Evet | 1.8–2.2 | 41 | 41.5% | 0.0749 |
| MS | deneysel | Evet | 2.2–3 | 8 | 12.5% | 0.2506 |
| MS & 2.5 | deneysel | Hayır | 1–1.25 | 3 | 66.7% | 0.2569 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3612 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 20 | 55.0% | 0.1268 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 33 | 51.5% | 0.1034 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 79 | 31.6% | 0.0884 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 46 | 26.1% | 0.0177 |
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
| MS & KG | deneysel | Hayır | 1.8–2.2 | 23 | 34.8% | 0.1348 |
| MS & KG | deneysel | Hayır | 2.2–3 | 106 | 32.1% | 0.0115 |
| MS & KG | deneysel | Hayır | 3–5 | 116 | 28.4% | 0.0521 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 46 | 56.5% | 0.1259 |
| İY | deneysel | Hayır | 1.8–2.2 | 148 | 39.9% | 0.0168 |
| İY | deneysel | Hayır | 2.2–3 | 17 | 41.2% | 0.0405 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 69 | 68.1% | 0.0144 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 39 | 59.0% | 0.0646 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 140 | 57.9% | 0.0561 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 49 | 61.2% | 0.0850 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 132 | 72.7% | 0.0619 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 24 | 58.3% | 0.1180 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 35 | 25.7% | 0.1288 |
| İY/MS | deneysel | Hayır | 2.2–3 | 91 | 30.8% | 0.0797 |
| İY/MS | deneysel | Hayır | 3–5 | 64 | 17.2% | 0.0841 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 177 | 128 | 49 | 72.3% | 100.0% |
| 1.5 | Temel motor | 177 | 128 | 49 | 72.3% | 100.0% |
| 1.5 | Nesine | 177 | 128 | 49 | 72.3% | 100.0% |
| 1.5 | İlk Motor | 113 | 79 | 34 | 69.9% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 113 | 80 | 33 | 70.8% | 100.0% |
| 2.5 | Meta | 385 | 231 | 154 | 60.0% | 100.0% |
| 2.5 | Temel motor | 385 | 231 | 154 | 60.0% | 100.0% |
| 2.5 | Nesine | 385 | 231 | 154 | 60.0% | 100.0% |
| 2.5 | İlk Motor | 222 | 128 | 94 | 57.7% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 222 | 142 | 80 | 64.0% | 100.0% |
| 2.5 & KG | Meta | 327 | 152 | 175 | 46.5% | 100.0% |
| 2.5 & KG | Temel motor | 327 | 152 | 175 | 46.5% | 100.0% |
| 2.5 & KG | Nesine | 327 | 151 | 176 | 46.2% | 100.0% |
| 2.5 & KG | İlk Motor | 218 | 104 | 114 | 47.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 218 | 110 | 108 | 50.5% | 100.0% |
| 2Y | Meta | 419 | 194 | 225 | 46.3% | 100.0% |
| 2Y | Temel motor | 419 | 194 | 225 | 46.3% | 100.0% |
| 2Y | Nesine | 419 | 195 | 224 | 46.5% | 100.0% |
| 2Y | İlk Motor | 227 | 108 | 119 | 47.6% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 227 | 105 | 122 | 46.3% | 100.0% |
| 2Y KG | Meta | 348 | 254 | 94 | 73.0% | 100.0% |
| 2Y KG | Temel motor | 348 | 254 | 94 | 73.0% | 100.0% |
| 2Y KG | Nesine | 348 | 254 | 94 | 73.0% | 100.0% |
| 2Y KG | İlk Motor | 203 | 147 | 56 | 72.4% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 203 | 146 | 57 | 71.9% | 100.0% |
| 3.5 | Meta | 327 | 205 | 122 | 62.7% | 100.0% |
| 3.5 | Temel motor | 327 | 205 | 122 | 62.7% | 100.0% |
| 3.5 | Nesine | 327 | 204 | 123 | 62.4% | 100.0% |
| 3.5 | İlk Motor | 212 | 128 | 84 | 60.4% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 212 | 129 | 83 | 60.8% | 100.0% |
| 4.5 | Meta | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | Temel motor | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | Nesine | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | İlk Motor | 86 | 54 | 32 | 62.8% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 86 | 57 | 29 | 66.3% | 100.0% |
| Dep 1.5 | Meta | 293 | 185 | 108 | 63.1% | 100.0% |
| Dep 1.5 | Temel motor | 293 | 185 | 108 | 63.1% | 100.0% |
| Dep 1.5 | Nesine | 293 | 180 | 113 | 61.4% | 100.0% |
| En Çok Gol Yarı | Meta | 322 | 153 | 169 | 47.5% | 100.0% |
| En Çok Gol Yarı | Temel motor | 322 | 153 | 169 | 47.5% | 100.0% |
| En Çok Gol Yarı | Nesine | 322 | 153 | 169 | 47.5% | 100.0% |
| Ev 1.5 | Meta | 338 | 216 | 122 | 63.9% | 100.0% |
| Ev 1.5 | Temel motor | 338 | 216 | 122 | 63.9% | 100.0% |
| Ev 1.5 | Nesine | 338 | 213 | 125 | 63.0% | 100.0% |
| Gol Aralığı | Meta | 329 | 133 | 196 | 40.4% | 100.0% |
| Gol Aralığı | Temel motor | 329 | 133 | 196 | 40.4% | 100.0% |
| Gol Aralığı | Nesine | 329 | 133 | 196 | 40.4% | 100.0% |
| Hnd(+1) | Meta | 224 | 137 | 87 | 61.2% | 100.0% |
| Hnd(+1) | Temel motor | 224 | 137 | 87 | 61.2% | 100.0% |
| Hnd(+1) | Nesine | 224 | 138 | 86 | 61.6% | 100.0% |
| Hnd(-1) | Meta | 308 | 165 | 143 | 53.6% | 100.0% |
| Hnd(-1) | Temel motor | 308 | 165 | 143 | 53.6% | 100.0% |
| Hnd(-1) | Nesine | 308 | 167 | 141 | 54.2% | 100.0% |
| KG | Meta | 406 | 246 | 160 | 60.6% | 100.0% |
| KG | Temel motor | 406 | 246 | 160 | 60.6% | 100.0% |
| KG | Nesine | 406 | 238 | 168 | 58.6% | 100.0% |
| KG | İlk Motor | 223 | 135 | 88 | 60.5% | 100.0% |
| KG | Temel motor (aynı maçlar) | 223 | 140 | 83 | 62.8% | 100.0% |
| MS | Meta | 411 | 208 | 203 | 50.6% | 100.0% |
| MS | Temel motor | 411 | 209 | 202 | 50.9% | 100.0% |
| MS | Nesine | 411 | 211 | 200 | 51.3% | 100.0% |
| MS | İlk Motor | 218 | 114 | 104 | 52.3% | 100.0% |
| MS | Temel motor (aynı maçlar) | 218 | 109 | 109 | 50.0% | 100.0% |
| MS | Pro | 100 | 54 | 46 | 54.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 100 | 53 | 47 | 53.0% | 100.0% |
| MS & 2.5 | Meta | 273 | 97 | 176 | 35.5% | 100.0% |
| MS & 2.5 | Temel motor | 273 | 97 | 176 | 35.5% | 100.0% |
| MS & 2.5 | Nesine | 273 | 98 | 175 | 35.9% | 100.0% |
| MS & 2.5 | İlk Motor | 203 | 72 | 131 | 35.5% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 203 | 72 | 131 | 35.5% | 100.0% |
| MS & KG | Meta | 327 | 106 | 221 | 32.4% | 100.0% |
| MS & KG | Temel motor | 327 | 106 | 221 | 32.4% | 100.0% |
| MS & KG | Nesine | 327 | 96 | 231 | 29.4% | 100.0% |
| İY | Meta | 217 | 97 | 120 | 44.7% | 100.0% |
| İY | Temel motor | 217 | 97 | 120 | 44.7% | 100.0% |
| İY | Nesine | 217 | 98 | 119 | 45.2% | 100.0% |
| İY | İlk Motor | 181 | 81 | 100 | 44.8% | 100.0% |
| İY | Temel motor (aynı maçlar) | 181 | 83 | 98 | 45.9% | 100.0% |
| İY 1.5 | Meta | 352 | 218 | 134 | 61.9% | 100.0% |
| İY 1.5 | Temel motor | 352 | 218 | 134 | 61.9% | 100.0% |
| İY 1.5 | Nesine | 352 | 218 | 134 | 61.9% | 100.0% |
| İY 1.5 | İlk Motor | 213 | 119 | 94 | 55.9% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 213 | 125 | 88 | 58.7% | 100.0% |
| İY KG | Meta | 214 | 163 | 51 | 76.2% | 100.0% |
| İY KG | Temel motor | 214 | 163 | 51 | 76.2% | 100.0% |
| İY KG | Nesine | 214 | 163 | 51 | 76.2% | 100.0% |
| İY KG | İlk Motor | 145 | 109 | 36 | 75.2% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 145 | 109 | 36 | 75.2% | 100.0% |
| İY/MS | Meta | 217 | 63 | 154 | 29.0% | 100.0% |
| İY/MS | Temel motor | 217 | 63 | 154 | 29.0% | 100.0% |
| İY/MS | Nesine | 217 | 64 | 153 | 29.5% | 100.0% |
| İY/MS | İlk Motor | 181 | 50 | 131 | 27.6% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 181 | 53 | 128 | 29.3% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
