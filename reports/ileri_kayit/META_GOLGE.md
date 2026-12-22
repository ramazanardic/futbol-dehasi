# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7803 tekil maç-pazar kaydı · 6321 sonuçlanan kayıt.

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
| 2.5 | deneysel | Hayır | 384 | meta | 0.6835 | 0.4894 | 0.0645 | — |
| 2.5 | deneysel | Hayır | 384 | motor | 0.6835 | 0.4894 | 0.0646 | — |
| 2.5 | deneysel | Hayır | 384 | nesine | 0.6961 | 0.4976 | 0.0714 | — |
| 2.5 & KG | deneysel | Hayır | 259 | meta | 1.1796 | 0.6448 | 0.0388 | — |
| 2.5 & KG | deneysel | Hayır | 259 | motor | 1.1794 | 0.6446 | 0.0390 | — |
| 2.5 & KG | deneysel | Hayır | 259 | nesine | 1.1863 | 0.6467 | 0.0171 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 347 | meta | 1.0483 | 0.6291 | 0.0249 | — |
| 2Y | deneysel | Hayır | 347 | motor | 1.0485 | 0.6291 | 0.0245 | — |
| 2Y | deneysel | Hayır | 347 | nesine | 1.0541 | 0.6301 | 0.0192 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 293 | meta | 0.5840 | 0.3958 | 0.0184 | — |
| 2Y KG | deneysel | Hayır | 293 | motor | 0.5840 | 0.3958 | 0.0185 | — |
| 2Y KG | deneysel | Hayır | 293 | nesine | 0.6000 | 0.4058 | 0.0742 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 254 | meta | 0.6727 | 0.4803 | 0.0661 | — |
| 3.5 | deneysel | Hayır | 254 | motor | 0.6724 | 0.4801 | 0.0660 | — |
| 3.5 | deneysel | Hayır | 254 | nesine | 0.6946 | 0.4980 | 0.1146 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 36 | meta | 0.6823 | 0.4843 | 0.1360 | — |
| 4.5 | deneysel | Hayır | 36 | motor | 0.6836 | 0.4853 | 0.1376 | — |
| 4.5 | deneysel | Hayır | 36 | nesine | 0.7672 | 0.5353 | 0.2434 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 230 | meta | 0.6450 | 0.4539 | 0.0154 | — |
| Dep 1.5 | deneysel | Hayır | 230 | motor | 0.6449 | 0.4539 | 0.0160 | — |
| Dep 1.5 | deneysel | Hayır | 230 | nesine | 0.6502 | 0.4586 | 0.0691 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 255 | meta | 1.0511 | 0.6334 | 0.0385 | — |
| En Çok Gol Yarı | deneysel | Hayır | 255 | motor | 1.0511 | 0.6333 | 0.0386 | — |
| En Çok Gol Yarı | deneysel | Hayır | 255 | nesine | 1.0501 | 0.6323 | 0.0165 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 283 | meta | 0.6552 | 0.4637 | 0.0731 | — |
| Ev 1.5 | deneysel | Hayır | 283 | motor | 0.6552 | 0.4636 | 0.0731 | — |
| Ev 1.5 | deneysel | Hayır | 283 | nesine | 0.6520 | 0.4615 | 0.0336 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 260 | meta | 1.2410 | 0.6880 | 0.0539 | — |
| Gol Aralığı | deneysel | Hayır | 260 | motor | 1.2411 | 0.6881 | 0.0553 | — |
| Gol Aralığı | deneysel | Hayır | 260 | nesine | 1.2470 | 0.6916 | 0.0807 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 171 | meta | 0.9186 | 0.5348 | 0.0609 | — |
| Hnd(+1) | deneysel | Hayır | 171 | motor | 0.9188 | 0.5349 | 0.0677 | — |
| Hnd(+1) | deneysel | Hayır | 171 | nesine | 0.9486 | 0.5485 | 0.0906 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 234 | meta | 0.9928 | 0.5888 | 0.0494 | — |
| Hnd(-1) | deneysel | Hayır | 234 | motor | 0.9928 | 0.5887 | 0.0494 | — |
| Hnd(-1) | deneysel | Hayır | 234 | nesine | 1.0151 | 0.5993 | 0.0763 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 329 | meta | 0.6673 | 0.4746 | 0.0342 | — |
| KG | deneysel | Hayır | 329 | motor | 0.6673 | 0.4745 | 0.0341 | — |
| KG | deneysel | Hayır | 329 | nesine | 0.6686 | 0.4757 | 0.0435 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 310 | meta | 0.9916 | 0.5953 | 0.0443 | — |
| MS | deneysel | Hayır | 310 | motor | 0.9914 | 0.5952 | 0.0463 | — |
| MS | deneysel | Hayır | 310 | nesine | 1.0003 | 0.6010 | 0.0734 | — |
| MS | deneysel | Evet | 100 | meta | 0.9819 | 0.5836 | 0.1007 | — |
| MS | deneysel | Evet | 100 | motor | 0.9818 | 0.5835 | 0.1097 | — |
| MS | deneysel | Evet | 100 | nesine | 0.9779 | 0.5800 | 0.0900 | — |
| MS | deneysel | Evet | 100 | pro | 0.9949 | 0.5942 | 0.0580 | — |
| MS & 2.5 | deneysel | Hayır | 186 | meta | 1.5729 | 0.7456 | 0.0684 | — |
| MS & 2.5 | deneysel | Hayır | 186 | motor | 1.5725 | 0.7455 | 0.0774 | — |
| MS & 2.5 | deneysel | Hayır | 186 | nesine | 1.5716 | 0.7435 | 0.0543 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 259 | meta | 1.5944 | 0.7687 | 0.0395 | — |
| MS & KG | deneysel | Hayır | 259 | motor | 1.5941 | 0.7687 | 0.0416 | — |
| MS & KG | deneysel | Hayır | 259 | nesine | 1.5962 | 0.7687 | 0.0273 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 217 | meta | 1.0237 | 0.6204 | 0.0420 | — |
| İY | deneysel | Hayır | 217 | motor | 1.0235 | 0.6203 | 0.0421 | — |
| İY | deneysel | Hayır | 217 | nesine | 1.0189 | 0.6185 | 0.0242 | — |
| İY 1.5 | deneysel | Hayır | 296 | meta | 0.6714 | 0.4787 | 0.0538 | — |
| İY 1.5 | deneysel | Hayır | 296 | motor | 0.6713 | 0.4786 | 0.0565 | — |
| İY 1.5 | deneysel | Hayır | 296 | nesine | 0.6810 | 0.4869 | 0.0620 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 131 | meta | 0.6020 | 0.4089 | 0.0642 | — |
| İY KG | deneysel | Hayır | 131 | motor | 0.6019 | 0.4089 | 0.0634 | — |
| İY KG | deneysel | Hayır | 131 | nesine | 0.6814 | 0.4482 | 0.1640 | — |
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
| 2.5 | 222/384 | 128/222 | 142/222 | 143/222 | 0.7137 / 0.6680 / 0.6741 | 0.5118 / 0.4740 / 0.4763 |
| 2.5 & KG | 218/326 | 104/218 | 110/218 | 110/218 | 1.2256 / 1.1666 / 1.1694 | 0.6653 / 0.6379 / 0.6372 |
| 2Y | 227/418 | 108/227 | 105/227 | 105/227 | 1.0530 / 1.0420 / 1.0422 | 0.6385 / 0.6289 / 0.6286 |
| 2Y KG | 203/347 | 147/203 | 146/203 | 146/203 | 0.5908 / 0.5821 / 0.5880 | 0.4013 / 0.3943 / 0.3983 |
| 3.5 | 212/326 | 128/212 | 129/212 | 129/212 | 0.6848 / 0.6528 / 0.6602 | 0.4872 / 0.4621 / 0.4695 |
| 4.5 | 86/123 | 54/86 | 57/86 | 57/86 | 0.7168 / 0.6680 / 0.7610 | 0.5030 / 0.4692 / 0.5186 |
| Dep 1.5 | 0/292 | — | — | — | — | — |
| En Çok Gol Yarı | 0/321 | — | — | — | — | — |
| Ev 1.5 | 0/337 | — | — | — | — | — |
| Gol Aralığı | 0/328 | — | — | — | — | — |
| Hnd(+1) | 0/224 | — | — | — | — | — |
| Hnd(-1) | 0/307 | — | — | — | — | — |
| KG | 223/405 | 135/223 | 140/223 | 139/223 | 0.6769 / 0.6578 / 0.6539 | 0.4831 / 0.4653 / 0.4618 |
| MS | 218/410 | 114/218 | 109/218 | 109/218 | 1.0242 / 0.9900 / 0.9894 | 0.6166 / 0.5935 / 0.5939 |
| MS & 2.5 | 203/272 | 72/203 | 72/203 | 73/203 | 1.6344 / 1.5761 / 1.5733 | 0.7747 / 0.7517 / 0.7511 |
| MS & KG | 0/326 | — | — | — | — | — |
| İY | 181/217 | 81/181 | 83/181 | 83/181 | 1.0408 / 1.0309 / 1.0262 | 0.6319 / 0.6238 / 0.6213 |
| İY 1.5 | 213/351 | 119/213 | 125/213 | 125/213 | 0.6884 / 0.6702 / 0.6777 | 0.4933 / 0.4780 / 0.4848 |
| İY KG | 145/213 | 109/145 | 109/145 | 109/145 | 0.5848 / 0.5708 / 0.6306 | 0.3927 / 0.3813 / 0.4097 |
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
| 2.5 | deneysel | Hayır | 1.3–1.5 | 185 | 56.8% | 0.0643 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 114 | 61.4% | 0.0886 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 32 | 53.1% | 0.0636 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 111 | 51.4% | 0.0268 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 114 | 45.6% | 0.0444 |
| 2.5 & KG | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3663 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 13 | 69.2% | 0.0912 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1731 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 27 | 66.7% | 0.1909 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 72 | 55.6% | 0.0477 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 153 | 42.5% | 0.0100 |
| 2Y | deneysel | Hayır | 2.2–3 | 76 | 34.2% | 0.0256 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 250 | 74.8% | 0.0248 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 24 | 54.2% | 0.1167 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0660 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 108 | 63.9% | 0.0950 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 35 | 71.4% | 0.0513 |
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
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 82 | 76.8% | 0.0566 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 33 | 63.6% | 0.0132 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 81 | 49.4% | 0.0935 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 34 | 61.8% | 0.0990 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 69 | 52.2% | 0.0588 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 186 | 47.3% | 0.0309 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 51 | 74.5% | 0.0329 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 28 | 64.3% | 0.0062 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 124 | 61.3% | 0.1285 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 80 | 56.2% | 0.0363 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 143 | 41.3% | 0.0569 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 110 | 39.1% | 0.0398 |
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
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 74 | 41.9% | 0.0538 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 34 | 38.2% | 0.1076 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 25 | 64.0% | 0.1320 |
| KG | deneysel | Hayır | 1.25–1.3 | 23 | 69.6% | 0.0599 |
| KG | deneysel | Hayır | 1.3–1.5 | 163 | 60.7% | 0.0269 |
| KG | deneysel | Hayır | 1.5–1.8 | 118 | 58.5% | 0.0584 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 42 | 76.2% | 0.0365 |
| MS | deneysel | Hayır | 1.25–1.3 | 11 | 45.5% | 0.1930 |
| MS | deneysel | Hayır | 1.3–1.5 | 58 | 56.9% | 0.0185 |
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
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 32 | 53.1% | 0.1188 |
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
| MS & KG | deneysel | Hayır | 2.2–3 | 105 | 32.4% | 0.0144 |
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
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 139 | 57.6% | 0.0594 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 49 | 61.2% | 0.0850 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 131 | 72.5% | 0.0642 |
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
| 2.5 | Meta | 384 | 231 | 153 | 60.2% | 100.0% |
| 2.5 | Temel motor | 384 | 231 | 153 | 60.2% | 100.0% |
| 2.5 | Nesine | 384 | 231 | 153 | 60.2% | 100.0% |
| 2.5 | İlk Motor | 222 | 128 | 94 | 57.7% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 222 | 142 | 80 | 64.0% | 100.0% |
| 2.5 & KG | Meta | 326 | 152 | 174 | 46.6% | 100.0% |
| 2.5 & KG | Temel motor | 326 | 152 | 174 | 46.6% | 100.0% |
| 2.5 & KG | Nesine | 326 | 151 | 175 | 46.3% | 100.0% |
| 2.5 & KG | İlk Motor | 218 | 104 | 114 | 47.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 218 | 110 | 108 | 50.5% | 100.0% |
| 2Y | Meta | 418 | 193 | 225 | 46.2% | 100.0% |
| 2Y | Temel motor | 418 | 193 | 225 | 46.2% | 100.0% |
| 2Y | Nesine | 418 | 194 | 224 | 46.4% | 100.0% |
| 2Y | İlk Motor | 227 | 108 | 119 | 47.6% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 227 | 105 | 122 | 46.3% | 100.0% |
| 2Y KG | Meta | 347 | 253 | 94 | 72.9% | 100.0% |
| 2Y KG | Temel motor | 347 | 253 | 94 | 72.9% | 100.0% |
| 2Y KG | Nesine | 347 | 253 | 94 | 72.9% | 100.0% |
| 2Y KG | İlk Motor | 203 | 147 | 56 | 72.4% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 203 | 146 | 57 | 71.9% | 100.0% |
| 3.5 | Meta | 326 | 204 | 122 | 62.6% | 100.0% |
| 3.5 | Temel motor | 326 | 204 | 122 | 62.6% | 100.0% |
| 3.5 | Nesine | 326 | 203 | 123 | 62.3% | 100.0% |
| 3.5 | İlk Motor | 212 | 128 | 84 | 60.4% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 212 | 129 | 83 | 60.8% | 100.0% |
| 4.5 | Meta | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | Temel motor | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | Nesine | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | İlk Motor | 86 | 54 | 32 | 62.8% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 86 | 57 | 29 | 66.3% | 100.0% |
| Dep 1.5 | Meta | 292 | 184 | 108 | 63.0% | 100.0% |
| Dep 1.5 | Temel motor | 292 | 184 | 108 | 63.0% | 100.0% |
| Dep 1.5 | Nesine | 292 | 179 | 113 | 61.3% | 100.0% |
| En Çok Gol Yarı | Meta | 321 | 153 | 168 | 47.7% | 100.0% |
| En Çok Gol Yarı | Temel motor | 321 | 153 | 168 | 47.7% | 100.0% |
| En Çok Gol Yarı | Nesine | 321 | 153 | 168 | 47.7% | 100.0% |
| Ev 1.5 | Meta | 337 | 215 | 122 | 63.8% | 100.0% |
| Ev 1.5 | Temel motor | 337 | 215 | 122 | 63.8% | 100.0% |
| Ev 1.5 | Nesine | 337 | 212 | 125 | 62.9% | 100.0% |
| Gol Aralığı | Meta | 328 | 132 | 196 | 40.2% | 100.0% |
| Gol Aralığı | Temel motor | 328 | 132 | 196 | 40.2% | 100.0% |
| Gol Aralığı | Nesine | 328 | 132 | 196 | 40.2% | 100.0% |
| Hnd(+1) | Meta | 224 | 137 | 87 | 61.2% | 100.0% |
| Hnd(+1) | Temel motor | 224 | 137 | 87 | 61.2% | 100.0% |
| Hnd(+1) | Nesine | 224 | 138 | 86 | 61.6% | 100.0% |
| Hnd(-1) | Meta | 307 | 165 | 142 | 53.7% | 100.0% |
| Hnd(-1) | Temel motor | 307 | 165 | 142 | 53.7% | 100.0% |
| Hnd(-1) | Nesine | 307 | 167 | 140 | 54.4% | 100.0% |
| KG | Meta | 405 | 246 | 159 | 60.7% | 100.0% |
| KG | Temel motor | 405 | 246 | 159 | 60.7% | 100.0% |
| KG | Nesine | 405 | 238 | 167 | 58.8% | 100.0% |
| KG | İlk Motor | 223 | 135 | 88 | 60.5% | 100.0% |
| KG | Temel motor (aynı maçlar) | 223 | 140 | 83 | 62.8% | 100.0% |
| MS | Meta | 410 | 207 | 203 | 50.5% | 100.0% |
| MS | Temel motor | 410 | 208 | 202 | 50.7% | 100.0% |
| MS | Nesine | 410 | 210 | 200 | 51.2% | 100.0% |
| MS | İlk Motor | 218 | 114 | 104 | 52.3% | 100.0% |
| MS | Temel motor (aynı maçlar) | 218 | 109 | 109 | 50.0% | 100.0% |
| MS | Pro | 100 | 54 | 46 | 54.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 100 | 53 | 47 | 53.0% | 100.0% |
| MS & 2.5 | Meta | 272 | 97 | 175 | 35.7% | 100.0% |
| MS & 2.5 | Temel motor | 272 | 97 | 175 | 35.7% | 100.0% |
| MS & 2.5 | Nesine | 272 | 98 | 174 | 36.0% | 100.0% |
| MS & 2.5 | İlk Motor | 203 | 72 | 131 | 35.5% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 203 | 72 | 131 | 35.5% | 100.0% |
| MS & KG | Meta | 326 | 106 | 220 | 32.5% | 100.0% |
| MS & KG | Temel motor | 326 | 106 | 220 | 32.5% | 100.0% |
| MS & KG | Nesine | 326 | 96 | 230 | 29.4% | 100.0% |
| İY | Meta | 217 | 97 | 120 | 44.7% | 100.0% |
| İY | Temel motor | 217 | 97 | 120 | 44.7% | 100.0% |
| İY | Nesine | 217 | 98 | 119 | 45.2% | 100.0% |
| İY | İlk Motor | 181 | 81 | 100 | 44.8% | 100.0% |
| İY | Temel motor (aynı maçlar) | 181 | 83 | 98 | 45.9% | 100.0% |
| İY 1.5 | Meta | 351 | 217 | 134 | 61.8% | 100.0% |
| İY 1.5 | Temel motor | 351 | 217 | 134 | 61.8% | 100.0% |
| İY 1.5 | Nesine | 351 | 217 | 134 | 61.8% | 100.0% |
| İY 1.5 | İlk Motor | 213 | 119 | 94 | 55.9% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 213 | 125 | 88 | 58.7% | 100.0% |
| İY KG | Meta | 213 | 162 | 51 | 76.1% | 100.0% |
| İY KG | Temel motor | 213 | 162 | 51 | 76.1% | 100.0% |
| İY KG | Nesine | 213 | 162 | 51 | 76.1% | 100.0% |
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
