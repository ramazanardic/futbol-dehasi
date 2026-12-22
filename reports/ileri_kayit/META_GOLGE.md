# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7779 tekil maç-pazar kaydı · 6209 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 117 | meta | 0.5363 | 0.3532 | 0.0551 | — |
| 1.5 | deneysel | Hayır | 117 | motor | 0.5358 | 0.3528 | 0.0592 | — |
| 1.5 | deneysel | Hayır | 117 | nesine | 0.5504 | 0.3616 | 0.0774 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 375 | meta | 0.6835 | 0.4895 | 0.0598 | — |
| 2.5 | deneysel | Hayır | 375 | motor | 0.6835 | 0.4895 | 0.0599 | — |
| 2.5 | deneysel | Hayır | 375 | nesine | 0.6965 | 0.4979 | 0.0670 | — |
| 2.5 & KG | deneysel | Hayır | 255 | meta | 1.1832 | 0.6462 | 0.0386 | — |
| 2.5 & KG | deneysel | Hayır | 255 | motor | 1.1830 | 0.6460 | 0.0387 | — |
| 2.5 & KG | deneysel | Hayır | 255 | nesine | 1.1906 | 0.6482 | 0.0177 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 336 | meta | 1.0507 | 0.6310 | 0.0259 | — |
| 2Y | deneysel | Hayır | 336 | motor | 1.0509 | 0.6310 | 0.0255 | — |
| 2Y | deneysel | Hayır | 336 | nesine | 1.0567 | 0.6321 | 0.0188 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 283 | meta | 0.5866 | 0.3982 | 0.0209 | — |
| 2Y KG | deneysel | Hayır | 283 | motor | 0.5866 | 0.3982 | 0.0210 | — |
| 2Y KG | deneysel | Hayır | 283 | nesine | 0.6017 | 0.4079 | 0.0754 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 249 | meta | 0.6748 | 0.4823 | 0.0667 | — |
| 3.5 | deneysel | Hayır | 249 | motor | 0.6746 | 0.4821 | 0.0666 | — |
| 3.5 | deneysel | Hayır | 249 | nesine | 0.6972 | 0.5003 | 0.1150 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 36 | meta | 0.6823 | 0.4843 | 0.1360 | — |
| 4.5 | deneysel | Hayır | 36 | motor | 0.6836 | 0.4853 | 0.1376 | — |
| 4.5 | deneysel | Hayır | 36 | nesine | 0.7672 | 0.5353 | 0.2434 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 226 | meta | 0.6450 | 0.4540 | 0.0185 | — |
| Dep 1.5 | deneysel | Hayır | 226 | motor | 0.6449 | 0.4539 | 0.0185 | — |
| Dep 1.5 | deneysel | Hayır | 226 | nesine | 0.6505 | 0.4588 | 0.0724 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 251 | meta | 1.0496 | 0.6322 | 0.0421 | — |
| En Çok Gol Yarı | deneysel | Hayır | 251 | motor | 1.0495 | 0.6322 | 0.0422 | — |
| En Çok Gol Yarı | deneysel | Hayır | 251 | nesine | 1.0483 | 0.6309 | 0.0201 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 274 | meta | 0.6541 | 0.4624 | 0.0742 | — |
| Ev 1.5 | deneysel | Hayır | 274 | motor | 0.6541 | 0.4624 | 0.0742 | — |
| Ev 1.5 | deneysel | Hayır | 274 | nesine | 0.6508 | 0.4600 | 0.0291 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 256 | meta | 1.2459 | 0.6906 | 0.0592 | — |
| Gol Aralığı | deneysel | Hayır | 256 | motor | 1.2460 | 0.6907 | 0.0606 | — |
| Gol Aralığı | deneysel | Hayır | 256 | nesine | 1.2526 | 0.6945 | 0.0860 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 169 | meta | 0.9181 | 0.5343 | 0.0611 | — |
| Hnd(+1) | deneysel | Hayır | 169 | motor | 0.9183 | 0.5344 | 0.0681 | — |
| Hnd(+1) | deneysel | Hayır | 169 | nesine | 0.9481 | 0.5479 | 0.0903 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 227 | meta | 0.9858 | 0.5840 | 0.0499 | — |
| Hnd(-1) | deneysel | Hayır | 227 | motor | 0.9858 | 0.5840 | 0.0499 | — |
| Hnd(-1) | deneysel | Hayır | 227 | nesine | 1.0069 | 0.5935 | 0.0704 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 318 | meta | 0.6665 | 0.4738 | 0.0383 | — |
| KG | deneysel | Hayır | 318 | motor | 0.6665 | 0.4738 | 0.0381 | — |
| KG | deneysel | Hayır | 318 | nesine | 0.6673 | 0.4744 | 0.0307 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 299 | meta | 0.9945 | 0.5976 | 0.0445 | — |
| MS | deneysel | Hayır | 299 | motor | 0.9943 | 0.5975 | 0.0466 | — |
| MS | deneysel | Hayır | 299 | nesine | 1.0043 | 0.6038 | 0.0764 | — |
| MS | deneysel | Evet | 100 | meta | 0.9819 | 0.5836 | 0.1007 | — |
| MS | deneysel | Evet | 100 | motor | 0.9818 | 0.5835 | 0.1097 | — |
| MS | deneysel | Evet | 100 | nesine | 0.9779 | 0.5800 | 0.0900 | — |
| MS | deneysel | Evet | 100 | pro | 0.9949 | 0.5942 | 0.0580 | — |
| MS & 2.5 | deneysel | Hayır | 183 | meta | 1.5774 | 0.7472 | 0.0661 | — |
| MS & 2.5 | deneysel | Hayır | 183 | motor | 1.5770 | 0.7470 | 0.0754 | — |
| MS & 2.5 | deneysel | Hayır | 183 | nesine | 1.5765 | 0.7452 | 0.0519 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 255 | meta | 1.5902 | 0.7672 | 0.0394 | — |
| MS & KG | deneysel | Hayır | 255 | motor | 1.5900 | 0.7672 | 0.0416 | — |
| MS & KG | deneysel | Hayır | 255 | nesine | 1.5915 | 0.7670 | 0.0276 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 217 | meta | 1.0237 | 0.6204 | 0.0420 | — |
| İY | deneysel | Hayır | 217 | motor | 1.0235 | 0.6203 | 0.0421 | — |
| İY | deneysel | Hayır | 217 | nesine | 1.0189 | 0.6185 | 0.0242 | — |
| İY 1.5 | deneysel | Hayır | 286 | meta | 0.6730 | 0.4801 | 0.0544 | — |
| İY 1.5 | deneysel | Hayır | 286 | motor | 0.6729 | 0.4800 | 0.0571 | — |
| İY 1.5 | deneysel | Hayır | 286 | nesine | 0.6830 | 0.4884 | 0.0622 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 129 | meta | 0.5977 | 0.4052 | 0.0610 | — |
| İY KG | deneysel | Hayır | 129 | motor | 0.5976 | 0.4051 | 0.0602 | — |
| İY KG | deneysel | Hayır | 129 | nesine | 0.6744 | 0.4428 | 0.1606 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 217 | meta | 1.9642 | 0.8258 | 0.0429 | — |
| İY/MS | deneysel | Hayır | 217 | motor | 1.9642 | 0.8256 | 0.0477 | — |
| İY/MS | deneysel | Hayır | 217 | nesine | 1.9805 | 0.8288 | 0.0596 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 112 | 0.6198 | 0.5941 | 0.4209 | 0.4042 |
| 2.5 | 220 | 0.7144 | 0.6684 | 0.5124 | 0.4743 |
| 2.5 & KG | 216 | 1.2290 | 1.1694 | 0.6671 | 0.6393 |
| 2Y | 225 | 1.0538 | 1.0424 | 0.6388 | 0.6291 |
| 2Y KG | 201 | 0.5941 | 0.5845 | 0.4042 | 0.3966 |
| 3.5 | 210 | 0.6885 | 0.6555 | 0.4905 | 0.4646 |
| 4.5 | 86 | 0.7168 | 0.6680 | 0.5030 | 0.4692 |
| KG | 221 | 0.6777 | 0.6581 | 0.4838 | 0.4655 |
| MS | 216 | 1.0208 | 0.9873 | 0.6138 | 0.5915 |
| MS & 2.5 | 202 | 1.6347 | 1.5758 | 0.7744 | 0.7513 |
| İY | 181 | 1.0408 | 1.0309 | 0.6319 | 0.6238 |
| İY 1.5 | 211 | 0.6881 | 0.6701 | 0.4929 | 0.4778 |
| İY KG | 144 | 0.5874 | 0.5729 | 0.3949 | 0.3832 |
| İY/MS | 181 | 1.9907 | 1.9589 | 0.8360 | 0.8226 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 112/175 | 79/112 | 80/112 | 80/112 | 0.6198 / 0.5941 / 0.6478 | 0.4209 / 0.4042 / 0.4345 |
| 2.5 | 220/375 | 127/220 | 141/220 | 142/220 | 0.7144 / 0.6684 / 0.6746 | 0.5124 / 0.4743 / 0.4768 |
| 2.5 & KG | 216/322 | 102/216 | 109/216 | 109/216 | 1.2290 / 1.1694 / 1.1729 | 0.6671 / 0.6393 / 0.6389 |
| 2Y | 225/407 | 107/225 | 104/225 | 104/225 | 1.0538 / 1.0424 / 1.0425 | 0.6388 / 0.6291 / 0.6287 |
| 2Y KG | 201/337 | 145/201 | 144/201 | 144/201 | 0.5941 / 0.5845 / 0.5917 | 0.4042 / 0.3966 / 0.4015 |
| 3.5 | 210/321 | 126/210 | 127/210 | 127/210 | 0.6885 / 0.6555 / 0.6637 | 0.4905 / 0.4646 / 0.4728 |
| 4.5 | 86/123 | 54/86 | 57/86 | 57/86 | 0.7168 / 0.6680 / 0.7610 | 0.5030 / 0.4692 / 0.5186 |
| Dep 1.5 | 0/288 | — | — | — | — | — |
| En Çok Gol Yarı | 0/317 | — | — | — | — | — |
| Ev 1.5 | 0/328 | — | — | — | — | — |
| Gol Aralığı | 0/324 | — | — | — | — | — |
| Hnd(+1) | 0/222 | — | — | — | — | — |
| Hnd(-1) | 0/300 | — | — | — | — | — |
| KG | 221/394 | 133/221 | 139/221 | 138/221 | 0.6777 / 0.6581 / 0.6543 | 0.4838 / 0.4655 / 0.4622 |
| MS | 216/399 | 114/216 | 109/216 | 109/216 | 1.0208 / 0.9873 / 0.9864 | 0.6138 / 0.5915 / 0.5917 |
| MS & 2.5 | 202/269 | 72/202 | 72/202 | 73/202 | 1.6347 / 1.5758 / 1.5731 | 0.7744 / 0.7513 / 0.7507 |
| MS & KG | 0/322 | — | — | — | — | — |
| İY | 181/217 | 81/181 | 83/181 | 83/181 | 1.0408 / 1.0309 / 1.0262 | 0.6319 / 0.6238 / 0.6213 |
| İY 1.5 | 211/341 | 118/211 | 124/211 | 124/211 | 0.6881 / 0.6701 / 0.6774 | 0.4929 / 0.4778 / 0.4845 |
| İY KG | 144/211 | 108/144 | 108/144 | 108/144 | 0.5874 / 0.5729 / 0.6342 | 0.3949 / 0.3832 / 0.4123 |
| İY/MS | 181/217 | 50/181 | 53/181 | 54/181 | 1.9907 / 1.9589 / 1.9746 | 0.8360 / 0.8226 / 0.8240 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 112 | 79/112 | 80/112 | 80/112 |
| 2.5 | 220 | 127/220 | 141/220 | 142/220 |
| 2.5 & KG | 216 | 102/216 | 109/216 | 109/216 |
| 2Y | 225 | 107/225 | 104/225 | 104/225 |
| 2Y KG | 201 | 145/201 | 144/201 | 144/201 |
| 3.5 | 210 | 126/210 | 127/210 | 127/210 |
| 4.5 | 86 | 54/86 | 57/86 | 57/86 |
| KG | 221 | 133/221 | 139/221 | 138/221 |
| MS | 216 | 114/216 | 109/216 | 109/216 |
| MS & 2.5 | 202 | 72/202 | 72/202 | 73/202 |
| İY | 181 | 81/181 | 83/181 | 83/181 |
| İY 1.5 | 211 | 118/211 | 124/211 | 124/211 |
| İY KG | 144 | 108/144 | 108/144 | 108/144 |
| İY/MS | 181 | 50/181 | 53/181 | 54/181 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 108 | 78.7% | 0.0387 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1075 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 64 | 64.1% | 0.0725 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 21 | 71.4% | 0.0716 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 181 | 56.4% | 0.0550 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 109 | 61.5% | 0.0889 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 32 | 53.1% | 0.0636 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 109 | 51.4% | 0.0269 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 112 | 45.5% | 0.0435 |
| 2.5 & KG | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3663 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 13 | 69.2% | 0.0912 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1731 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 25 | 64.0% | 0.1763 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 70 | 55.7% | 0.0499 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 147 | 42.9% | 0.0131 |
| 2Y | deneysel | Hayır | 2.2–3 | 75 | 33.3% | 0.0346 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 240 | 74.6% | 0.0230 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 24 | 54.2% | 0.1167 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0660 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 106 | 63.2% | 0.1026 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 34 | 70.6% | 0.0427 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 70 | 48.6% | 0.1209 |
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
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 32 | 62.5% | 0.0250 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 79 | 49.4% | 0.0932 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 33 | 60.6% | 0.0870 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 68 | 52.9% | 0.0663 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 183 | 47.5% | 0.0331 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 50 | 74.0% | 0.0296 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 28 | 64.3% | 0.0062 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 119 | 62.2% | 0.1278 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 77 | 57.1% | 0.0450 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 139 | 40.3% | 0.0668 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 110 | 39.1% | 0.0398 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 7 | 14.3% | 0.2152 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 72 | 69.4% | 0.0906 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 23 | 65.2% | 0.0698 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 39 | 56.4% | 0.0175 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 24 | 50.0% | 0.0444 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 11 | 36.4% | 0.2002 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 36 | 69.4% | 0.0974 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 22 | 77.3% | 0.1400 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 65 | 56.9% | 0.0117 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 72 | 41.7% | 0.0562 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 32 | 40.6% | 0.1159 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 25 | 64.0% | 0.1320 |
| KG | deneysel | Hayır | 1.25–1.3 | 23 | 69.6% | 0.0599 |
| KG | deneysel | Hayır | 1.3–1.5 | 160 | 60.6% | 0.0240 |
| KG | deneysel | Hayır | 1.5–1.8 | 110 | 60.0% | 0.0734 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 39 | 74.4% | 0.0190 |
| MS | deneysel | Hayır | 1.25–1.3 | 10 | 50.0% | 0.1487 |
| MS | deneysel | Hayır | 1.3–1.5 | 58 | 56.9% | 0.0185 |
| MS | deneysel | Hayır | 1.5–1.8 | 84 | 51.2% | 0.0868 |
| MS | deneysel | Hayır | 1.8–2.2 | 93 | 37.6% | 0.0433 |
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
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 31 | 51.6% | 0.1048 |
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
| MS & KG | deneysel | Hayır | 1.8–2.2 | 22 | 36.4% | 0.1233 |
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
| İY | deneysel | Hayır | 1.5–1.8 | 46 | 56.5% | 0.1259 |
| İY | deneysel | Hayır | 1.8–2.2 | 148 | 39.9% | 0.0168 |
| İY | deneysel | Hayır | 2.2–3 | 17 | 41.2% | 0.0405 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 65 | 66.2% | 0.0312 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 38 | 57.9% | 0.0756 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 134 | 59.0% | 0.0484 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 49 | 61.2% | 0.0850 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 129 | 72.9% | 0.0610 |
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
| 1.5 | Meta | 175 | 127 | 48 | 72.6% | 100.0% |
| 1.5 | Temel motor | 175 | 127 | 48 | 72.6% | 100.0% |
| 1.5 | Nesine | 175 | 127 | 48 | 72.6% | 100.0% |
| 1.5 | İlk Motor | 112 | 79 | 33 | 70.5% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 112 | 80 | 32 | 71.4% | 100.0% |
| 2.5 | Meta | 375 | 225 | 150 | 60.0% | 100.0% |
| 2.5 | Temel motor | 375 | 225 | 150 | 60.0% | 100.0% |
| 2.5 | Nesine | 375 | 225 | 150 | 60.0% | 100.0% |
| 2.5 | İlk Motor | 220 | 127 | 93 | 57.7% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 220 | 141 | 79 | 64.1% | 100.0% |
| 2.5 & KG | Meta | 322 | 150 | 172 | 46.6% | 100.0% |
| 2.5 & KG | Temel motor | 322 | 150 | 172 | 46.6% | 100.0% |
| 2.5 & KG | Nesine | 322 | 149 | 173 | 46.3% | 100.0% |
| 2.5 & KG | İlk Motor | 216 | 102 | 114 | 47.2% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 216 | 109 | 107 | 50.5% | 100.0% |
| 2Y | Meta | 407 | 187 | 220 | 45.9% | 100.0% |
| 2Y | Temel motor | 407 | 187 | 220 | 45.9% | 100.0% |
| 2Y | Nesine | 407 | 188 | 219 | 46.2% | 100.0% |
| 2Y | İlk Motor | 225 | 107 | 118 | 47.6% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 225 | 104 | 121 | 46.2% | 100.0% |
| 2Y KG | Meta | 337 | 245 | 92 | 72.7% | 100.0% |
| 2Y KG | Temel motor | 337 | 245 | 92 | 72.7% | 100.0% |
| 2Y KG | Nesine | 337 | 245 | 92 | 72.7% | 100.0% |
| 2Y KG | İlk Motor | 201 | 145 | 56 | 72.1% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 201 | 144 | 57 | 71.6% | 100.0% |
| 3.5 | Meta | 321 | 201 | 120 | 62.6% | 100.0% |
| 3.5 | Temel motor | 321 | 201 | 120 | 62.6% | 100.0% |
| 3.5 | Nesine | 321 | 200 | 121 | 62.3% | 100.0% |
| 3.5 | İlk Motor | 210 | 126 | 84 | 60.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 210 | 127 | 83 | 60.5% | 100.0% |
| 4.5 | Meta | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | Temel motor | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | Nesine | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | İlk Motor | 86 | 54 | 32 | 62.8% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 86 | 57 | 29 | 66.3% | 100.0% |
| Dep 1.5 | Meta | 288 | 181 | 107 | 62.8% | 100.0% |
| Dep 1.5 | Temel motor | 288 | 181 | 107 | 62.8% | 100.0% |
| Dep 1.5 | Nesine | 288 | 176 | 112 | 61.1% | 100.0% |
| En Çok Gol Yarı | Meta | 317 | 152 | 165 | 47.9% | 100.0% |
| En Çok Gol Yarı | Temel motor | 317 | 152 | 165 | 47.9% | 100.0% |
| En Çok Gol Yarı | Nesine | 317 | 152 | 165 | 47.9% | 100.0% |
| Ev 1.5 | Meta | 328 | 211 | 117 | 64.3% | 100.0% |
| Ev 1.5 | Temel motor | 328 | 211 | 117 | 64.3% | 100.0% |
| Ev 1.5 | Nesine | 328 | 208 | 120 | 63.4% | 100.0% |
| Gol Aralığı | Meta | 324 | 129 | 195 | 39.8% | 100.0% |
| Gol Aralığı | Temel motor | 324 | 129 | 195 | 39.8% | 100.0% |
| Gol Aralığı | Nesine | 324 | 129 | 195 | 39.8% | 100.0% |
| Hnd(+1) | Meta | 222 | 136 | 86 | 61.3% | 100.0% |
| Hnd(+1) | Temel motor | 222 | 136 | 86 | 61.3% | 100.0% |
| Hnd(+1) | Nesine | 222 | 137 | 85 | 61.7% | 100.0% |
| Hnd(-1) | Meta | 300 | 163 | 137 | 54.3% | 100.0% |
| Hnd(-1) | Temel motor | 300 | 163 | 137 | 54.3% | 100.0% |
| Hnd(-1) | Nesine | 300 | 165 | 135 | 55.0% | 100.0% |
| KG | Meta | 394 | 241 | 153 | 61.2% | 100.0% |
| KG | Temel motor | 394 | 241 | 153 | 61.2% | 100.0% |
| KG | Nesine | 394 | 235 | 159 | 59.6% | 100.0% |
| KG | İlk Motor | 221 | 133 | 88 | 60.2% | 100.0% |
| KG | Temel motor (aynı maçlar) | 221 | 139 | 82 | 62.9% | 100.0% |
| MS | Meta | 399 | 200 | 199 | 50.1% | 100.0% |
| MS | Temel motor | 399 | 201 | 198 | 50.4% | 100.0% |
| MS | Nesine | 399 | 203 | 196 | 50.9% | 100.0% |
| MS | İlk Motor | 216 | 114 | 102 | 52.8% | 100.0% |
| MS | Temel motor (aynı maçlar) | 216 | 109 | 107 | 50.5% | 100.0% |
| MS | Pro | 100 | 54 | 46 | 54.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 100 | 53 | 47 | 53.0% | 100.0% |
| MS & 2.5 | Meta | 269 | 96 | 173 | 35.7% | 100.0% |
| MS & 2.5 | Temel motor | 269 | 96 | 173 | 35.7% | 100.0% |
| MS & 2.5 | Nesine | 269 | 97 | 172 | 36.1% | 100.0% |
| MS & 2.5 | İlk Motor | 202 | 72 | 130 | 35.6% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 202 | 72 | 130 | 35.6% | 100.0% |
| MS & KG | Meta | 322 | 106 | 216 | 32.9% | 100.0% |
| MS & KG | Temel motor | 322 | 106 | 216 | 32.9% | 100.0% |
| MS & KG | Nesine | 322 | 96 | 226 | 29.8% | 100.0% |
| İY | Meta | 217 | 97 | 120 | 44.7% | 100.0% |
| İY | Temel motor | 217 | 97 | 120 | 44.7% | 100.0% |
| İY | Nesine | 217 | 98 | 119 | 45.2% | 100.0% |
| İY | İlk Motor | 181 | 81 | 100 | 44.8% | 100.0% |
| İY | Temel motor (aynı maçlar) | 181 | 83 | 98 | 45.9% | 100.0% |
| İY 1.5 | Meta | 341 | 211 | 130 | 61.9% | 100.0% |
| İY 1.5 | Temel motor | 341 | 211 | 130 | 61.9% | 100.0% |
| İY 1.5 | Nesine | 341 | 211 | 130 | 61.9% | 100.0% |
| İY 1.5 | İlk Motor | 211 | 118 | 93 | 55.9% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 211 | 124 | 87 | 58.8% | 100.0% |
| İY KG | Meta | 211 | 161 | 50 | 76.3% | 100.0% |
| İY KG | Temel motor | 211 | 161 | 50 | 76.3% | 100.0% |
| İY KG | Nesine | 211 | 161 | 50 | 76.3% | 100.0% |
| İY KG | İlk Motor | 144 | 108 | 36 | 75.0% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 144 | 108 | 36 | 75.0% | 100.0% |
| İY/MS | Meta | 217 | 63 | 154 | 29.0% | 100.0% |
| İY/MS | Temel motor | 217 | 63 | 154 | 29.0% | 100.0% |
| İY/MS | Nesine | 217 | 64 | 153 | 29.5% | 100.0% |
| İY/MS | İlk Motor | 181 | 50 | 131 | 27.6% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 181 | 53 | 128 | 29.3% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
