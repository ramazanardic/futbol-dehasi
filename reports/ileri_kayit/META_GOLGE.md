# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7474 tekil maç-pazar kaydı · 6109 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 115 | meta | 0.5410 | 0.3574 | 0.0519 | — |
| 1.5 | deneysel | Hayır | 115 | motor | 0.5404 | 0.3571 | 0.0562 | — |
| 1.5 | deneysel | Hayır | 115 | nesine | 0.5572 | 0.3672 | 0.0813 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 369 | meta | 0.6834 | 0.4894 | 0.0579 | — |
| 2.5 | deneysel | Hayır | 369 | motor | 0.6834 | 0.4894 | 0.0580 | — |
| 2.5 | deneysel | Hayır | 369 | nesine | 0.6968 | 0.4981 | 0.0672 | — |
| 2.5 & KG | deneysel | Hayır | 251 | meta | 1.1864 | 0.6474 | 0.0355 | — |
| 2.5 & KG | deneysel | Hayır | 251 | motor | 1.1863 | 0.6473 | 0.0378 | — |
| 2.5 & KG | deneysel | Hayır | 251 | nesine | 1.1947 | 0.6496 | 0.0181 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 330 | meta | 1.0466 | 0.6285 | 0.0243 | — |
| 2Y | deneysel | Hayır | 330 | motor | 1.0468 | 0.6285 | 0.0239 | — |
| 2Y | deneysel | Hayır | 330 | nesine | 1.0524 | 0.6295 | 0.0215 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 278 | meta | 0.5836 | 0.3956 | 0.0230 | — |
| 2Y KG | deneysel | Hayır | 278 | motor | 0.5836 | 0.3956 | 0.0231 | — |
| 2Y KG | deneysel | Hayır | 278 | nesine | 0.5962 | 0.4041 | 0.0781 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 243 | meta | 0.6736 | 0.4813 | 0.0687 | — |
| 3.5 | deneysel | Hayır | 243 | motor | 0.6734 | 0.4811 | 0.0686 | — |
| 3.5 | deneysel | Hayır | 243 | nesine | 0.6952 | 0.4988 | 0.1176 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 34 | meta | 0.7087 | 0.5077 | 0.1562 | — |
| 4.5 | deneysel | Hayır | 34 | motor | 0.7104 | 0.5090 | 0.1577 | — |
| 4.5 | deneysel | Hayır | 34 | nesine | 0.8061 | 0.5655 | 0.2637 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 219 | meta | 0.6474 | 0.4563 | 0.0233 | — |
| Dep 1.5 | deneysel | Hayır | 219 | motor | 0.6473 | 0.4563 | 0.0287 | — |
| Dep 1.5 | deneysel | Hayır | 219 | nesine | 0.6541 | 0.4621 | 0.0759 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 247 | meta | 1.0486 | 0.6313 | 0.0461 | — |
| En Çok Gol Yarı | deneysel | Hayır | 247 | motor | 1.0485 | 0.6313 | 0.0462 | — |
| En Çok Gol Yarı | deneysel | Hayır | 247 | nesine | 1.0474 | 0.6301 | 0.0240 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 269 | meta | 0.6530 | 0.4614 | 0.0733 | — |
| Ev 1.5 | deneysel | Hayır | 269 | motor | 0.6529 | 0.4613 | 0.0732 | — |
| Ev 1.5 | deneysel | Hayır | 269 | nesine | 0.6500 | 0.4592 | 0.0273 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 252 | meta | 1.2422 | 0.6899 | 0.0608 | — |
| Gol Aralığı | deneysel | Hayır | 252 | motor | 1.2423 | 0.6900 | 0.0622 | — |
| Gol Aralığı | deneysel | Hayır | 252 | nesine | 1.2483 | 0.6938 | 0.0876 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 164 | meta | 0.9095 | 0.5288 | 0.0592 | — |
| Hnd(+1) | deneysel | Hayır | 164 | motor | 0.9096 | 0.5288 | 0.0663 | — |
| Hnd(+1) | deneysel | Hayır | 164 | nesine | 0.9375 | 0.5411 | 0.0833 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 222 | meta | 0.9901 | 0.5871 | 0.0539 | — |
| Hnd(-1) | deneysel | Hayır | 222 | motor | 0.9901 | 0.5871 | 0.0539 | — |
| Hnd(-1) | deneysel | Hayır | 222 | nesine | 1.0130 | 0.5979 | 0.0742 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 311 | meta | 0.6657 | 0.4730 | 0.0395 | — |
| KG | deneysel | Hayır | 311 | motor | 0.6657 | 0.4730 | 0.0393 | — |
| KG | deneysel | Hayır | 311 | nesine | 0.6665 | 0.4736 | 0.0342 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 296 | meta | 0.9912 | 0.5953 | 0.0434 | — |
| MS | deneysel | Hayır | 296 | motor | 0.9910 | 0.5952 | 0.0455 | — |
| MS | deneysel | Hayır | 296 | nesine | 1.0009 | 0.6014 | 0.0789 | — |
| MS | deneysel | Evet | 96 | meta | 0.9880 | 0.5878 | 0.0879 | — |
| MS | deneysel | Evet | 96 | motor | 0.9880 | 0.5878 | 0.1049 | — |
| MS | deneysel | Evet | 96 | nesine | 0.9860 | 0.5853 | 0.0854 | — |
| MS | deneysel | Evet | 96 | pro | 1.0008 | 0.5983 | 0.0611 | — |
| MS & 2.5 | deneysel | Hayır | 179 | meta | 1.5798 | 0.7487 | 0.0619 | — |
| MS & 2.5 | deneysel | Hayır | 179 | motor | 1.5794 | 0.7485 | 0.0714 | — |
| MS & 2.5 | deneysel | Hayır | 179 | nesine | 1.5799 | 0.7471 | 0.0474 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 251 | meta | 1.5894 | 0.7666 | 0.0407 | — |
| MS & KG | deneysel | Hayır | 251 | motor | 1.5892 | 0.7666 | 0.0430 | — |
| MS & KG | deneysel | Hayır | 251 | nesine | 1.5910 | 0.7663 | 0.0271 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 213 | meta | 1.0203 | 0.6183 | 0.0396 | — |
| İY | deneysel | Hayır | 213 | motor | 1.0202 | 0.6183 | 0.0397 | — |
| İY | deneysel | Hayır | 213 | nesine | 1.0152 | 0.6163 | 0.0221 | — |
| İY 1.5 | deneysel | Hayır | 281 | meta | 0.6705 | 0.4778 | 0.0526 | — |
| İY 1.5 | deneysel | Hayır | 281 | motor | 0.6704 | 0.4777 | 0.0554 | — |
| İY 1.5 | deneysel | Hayır | 281 | nesine | 0.6798 | 0.4855 | 0.0589 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 125 | meta | 0.5975 | 0.4052 | 0.0625 | — |
| İY KG | deneysel | Hayır | 125 | motor | 0.5973 | 0.4051 | 0.0617 | — |
| İY KG | deneysel | Hayır | 125 | nesine | 0.6732 | 0.4428 | 0.1623 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 213 | meta | 1.9656 | 0.8269 | 0.0426 | — |
| İY/MS | deneysel | Hayır | 213 | motor | 1.9655 | 0.8267 | 0.0475 | — |
| İY/MS | deneysel | Hayır | 213 | nesine | 1.9823 | 0.8304 | 0.0592 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 110 | 0.6274 | 0.6001 | 0.4273 | 0.4095 |
| 2.5 | 216 | 0.7133 | 0.6677 | 0.5116 | 0.4736 |
| 2.5 & KG | 212 | 1.2319 | 1.1731 | 0.6678 | 0.6406 |
| 2Y | 221 | 1.0441 | 1.0375 | 0.6333 | 0.6265 |
| 2Y KG | 197 | 0.5925 | 0.5830 | 0.4029 | 0.3954 |
| 3.5 | 206 | 0.6856 | 0.6517 | 0.4877 | 0.4611 |
| 4.5 | 84 | 0.7250 | 0.6785 | 0.5101 | 0.4784 |
| KG | 217 | 0.6752 | 0.6569 | 0.4817 | 0.4644 |
| MS | 212 | 1.0227 | 0.9902 | 0.6150 | 0.5936 |
| MS & 2.5 | 198 | 1.6337 | 1.5779 | 0.7747 | 0.7527 |
| İY | 177 | 1.0422 | 1.0270 | 0.6330 | 0.6214 |
| İY 1.5 | 207 | 0.6873 | 0.6661 | 0.4922 | 0.4740 |
| İY KG | 141 | 0.5835 | 0.5700 | 0.3917 | 0.3807 |
| İY/MS | 177 | 1.9930 | 1.9604 | 0.8388 | 0.8238 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 110/173 | 77/110 | 78/110 | 78/110 | 0.6274 / 0.6001 / 0.6567 | 0.4273 / 0.4095 / 0.4416 |
| 2.5 | 216/369 | 124/216 | 138/216 | 139/216 | 0.7133 / 0.6677 / 0.6740 | 0.5116 / 0.4736 / 0.4761 |
| 2.5 & KG | 212/318 | 99/212 | 107/212 | 107/212 | 1.2319 / 1.1731 / 1.1774 | 0.6678 / 0.6406 / 0.6404 |
| 2Y | 221/401 | 107/221 | 103/221 | 103/221 | 1.0441 / 1.0375 / 1.0372 | 0.6333 / 0.6265 / 0.6260 |
| 2Y KG | 197/332 | 142/197 | 141/197 | 141/197 | 0.5925 / 0.5830 / 0.5875 | 0.4029 / 0.3954 / 0.3995 |
| 3.5 | 206/315 | 125/206 | 125/206 | 125/206 | 0.6856 / 0.6517 / 0.6583 | 0.4877 / 0.4611 / 0.4682 |
| 4.5 | 84/121 | 52/84 | 55/84 | 55/84 | 0.7250 / 0.6785 / 0.7766 | 0.5101 / 0.4784 / 0.5305 |
| Dep 1.5 | 0/281 | — | — | — | — | — |
| En Çok Gol Yarı | 0/313 | — | — | — | — | — |
| Ev 1.5 | 0/323 | — | — | — | — | — |
| Gol Aralığı | 0/320 | — | — | — | — | — |
| Hnd(+1) | 0/217 | — | — | — | — | — |
| Hnd(-1) | 0/295 | — | — | — | — | — |
| KG | 217/387 | 131/217 | 137/217 | 136/217 | 0.6752 / 0.6569 / 0.6526 | 0.4817 / 0.4644 / 0.4606 |
| MS | 212/392 | 112/212 | 107/212 | 107/212 | 1.0227 / 0.9902 / 0.9902 | 0.6150 / 0.5936 / 0.5943 |
| MS & 2.5 | 198/265 | 71/198 | 69/198 | 70/198 | 1.6337 / 1.5779 / 1.5761 | 0.7747 / 0.7527 / 0.7526 |
| MS & KG | 0/318 | — | — | — | — | — |
| İY | 177/213 | 79/177 | 82/177 | 82/177 | 1.0422 / 1.0270 / 1.0219 | 0.6330 / 0.6214 / 0.6187 |
| İY 1.5 | 207/336 | 116/207 | 123/207 | 123/207 | 0.6873 / 0.6661 / 0.6722 | 0.4922 / 0.4740 / 0.4796 |
| İY KG | 141/207 | 106/141 | 106/141 | 106/141 | 0.5835 / 0.5700 / 0.6286 | 0.3917 / 0.3807 / 0.4088 |
| İY/MS | 177/213 | 48/177 | 52/177 | 52/177 | 1.9930 / 1.9604 / 1.9765 | 0.8388 / 0.8238 / 0.8258 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 110 | 77/110 | 78/110 | 78/110 |
| 2.5 | 216 | 124/216 | 138/216 | 139/216 |
| 2.5 & KG | 212 | 99/212 | 107/212 | 107/212 |
| 2Y | 221 | 107/221 | 103/221 | 103/221 |
| 2Y KG | 197 | 142/197 | 141/197 | 141/197 |
| 3.5 | 206 | 125/206 | 125/206 | 125/206 |
| 4.5 | 84 | 52/84 | 55/84 | 55/84 |
| KG | 217 | 131/217 | 137/217 | 136/217 |
| MS | 212 | 112/212 | 107/212 | 107/212 |
| MS & 2.5 | 198 | 71/198 | 69/198 | 70/198 |
| İY | 177 | 79/177 | 82/177 | 82/177 |
| İY 1.5 | 207 | 116/207 | 123/207 | 123/207 |
| İY KG | 141 | 106/141 | 106/141 | 106/141 |
| İY/MS | 177 | 48/177 | 52/177 | 52/177 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 106 | 78.3% | 0.0350 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1075 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 64 | 64.1% | 0.0725 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 20 | 70.0% | 0.0561 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 178 | 56.7% | 0.0532 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 107 | 60.7% | 0.0816 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 32 | 53.1% | 0.0636 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 107 | 51.4% | 0.0341 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 110 | 45.5% | 0.0407 |
| 2.5 & KG | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3663 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 13 | 69.2% | 0.0912 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1731 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 25 | 64.0% | 0.1763 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 68 | 57.4% | 0.0668 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 144 | 43.1% | 0.0149 |
| 2Y | deneysel | Hayır | 2.2–3 | 74 | 33.8% | 0.0301 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 236 | 75.0% | 0.0270 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 23 | 52.2% | 0.1366 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0660 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 104 | 64.4% | 0.0910 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 34 | 70.6% | 0.0427 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 66 | 45.5% | 0.1511 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 39 | 56.4% | 0.0327 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 32 | 62.5% | 0.1726 |
| 4.5 | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.5404 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 80 | 76.2% | 0.0497 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 31 | 61.3% | 0.0378 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 75 | 49.3% | 0.0922 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 33 | 60.6% | 0.0870 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 68 | 52.9% | 0.0663 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 179 | 48.0% | 0.0384 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 50 | 74.0% | 0.0296 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 28 | 64.3% | 0.0062 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 117 | 62.4% | 0.1280 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 74 | 56.8% | 0.0415 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 137 | 40.9% | 0.0608 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 108 | 38.0% | 0.0508 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 7 | 14.3% | 0.2152 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 69 | 69.6% | 0.0826 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 22 | 68.2% | 0.1021 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 39 | 56.4% | 0.0175 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 24 | 50.0% | 0.0444 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 10 | 40.0% | 0.1763 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 36 | 69.4% | 0.0974 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 21 | 76.2% | 0.1296 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 63 | 55.6% | 0.0266 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 70 | 41.4% | 0.0589 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 32 | 40.6% | 0.1159 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 25 | 64.0% | 0.1320 |
| KG | deneysel | Hayır | 1.25–1.3 | 23 | 69.6% | 0.0599 |
| KG | deneysel | Hayır | 1.3–1.5 | 154 | 60.4% | 0.0261 |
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
| MS | deneysel | Evet | 1.5–1.8 | 25 | 56.0% | 0.1166 |
| MS | deneysel | Evet | 1.8–2.2 | 40 | 42.5% | 0.0652 |
| MS | deneysel | Evet | 2.2–3 | 7 | 14.3% | 0.2342 |
| MS & 2.5 | deneysel | Hayır | 1–1.25 | 3 | 66.7% | 0.2569 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3612 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 20 | 55.0% | 0.1268 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 30 | 50.0% | 0.0895 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 76 | 31.6% | 0.0919 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 44 | 25.0% | 0.0066 |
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
| MS & KG | deneysel | Hayır | 3–5 | 112 | 28.6% | 0.0537 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 45 | 55.6% | 0.1400 |
| İY | deneysel | Hayır | 1.8–2.2 | 146 | 40.4% | 0.0115 |
| İY | deneysel | Hayır | 2.2–3 | 16 | 43.8% | 0.0665 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 65 | 66.2% | 0.0312 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 37 | 59.5% | 0.0598 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 130 | 59.2% | 0.0489 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 49 | 61.2% | 0.0850 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 125 | 72.8% | 0.0625 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 23 | 56.5% | 0.0990 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 35 | 25.7% | 0.1288 |
| İY/MS | deneysel | Hayır | 2.2–3 | 89 | 31.5% | 0.0813 |
| İY/MS | deneysel | Hayır | 3–5 | 63 | 17.5% | 0.0822 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 173 | 125 | 48 | 72.3% | 100.0% |
| 1.5 | Temel motor | 173 | 125 | 48 | 72.3% | 100.0% |
| 1.5 | Nesine | 173 | 125 | 48 | 72.3% | 100.0% |
| 1.5 | İlk Motor | 110 | 77 | 33 | 70.0% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 110 | 78 | 32 | 70.9% | 100.0% |
| 2.5 | Meta | 369 | 221 | 148 | 59.9% | 100.0% |
| 2.5 | Temel motor | 369 | 221 | 148 | 59.9% | 100.0% |
| 2.5 | Nesine | 369 | 221 | 148 | 59.9% | 100.0% |
| 2.5 | İlk Motor | 216 | 124 | 92 | 57.4% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 216 | 138 | 78 | 63.9% | 100.0% |
| 2.5 & KG | Meta | 318 | 148 | 170 | 46.5% | 100.0% |
| 2.5 & KG | Temel motor | 318 | 148 | 170 | 46.5% | 100.0% |
| 2.5 & KG | Nesine | 318 | 147 | 171 | 46.2% | 100.0% |
| 2.5 & KG | İlk Motor | 212 | 99 | 113 | 46.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 212 | 107 | 105 | 50.5% | 100.0% |
| 2Y | Meta | 401 | 186 | 215 | 46.4% | 100.0% |
| 2Y | Temel motor | 401 | 186 | 215 | 46.4% | 100.0% |
| 2Y | Nesine | 401 | 187 | 214 | 46.6% | 100.0% |
| 2Y | İlk Motor | 221 | 107 | 114 | 48.4% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 221 | 103 | 118 | 46.6% | 100.0% |
| 2Y KG | Meta | 332 | 242 | 90 | 72.9% | 100.0% |
| 2Y KG | Temel motor | 332 | 242 | 90 | 72.9% | 100.0% |
| 2Y KG | Nesine | 332 | 242 | 90 | 72.9% | 100.0% |
| 2Y KG | İlk Motor | 197 | 142 | 55 | 72.1% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 197 | 141 | 56 | 71.6% | 100.0% |
| 3.5 | Meta | 315 | 197 | 118 | 62.5% | 100.0% |
| 3.5 | Temel motor | 315 | 197 | 118 | 62.5% | 100.0% |
| 3.5 | Nesine | 315 | 196 | 119 | 62.2% | 100.0% |
| 3.5 | İlk Motor | 206 | 125 | 81 | 60.7% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 206 | 125 | 81 | 60.7% | 100.0% |
| 4.5 | Meta | 121 | 82 | 39 | 67.8% | 100.0% |
| 4.5 | Temel motor | 121 | 82 | 39 | 67.8% | 100.0% |
| 4.5 | Nesine | 121 | 82 | 39 | 67.8% | 100.0% |
| 4.5 | İlk Motor | 84 | 52 | 32 | 61.9% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 84 | 55 | 29 | 65.5% | 100.0% |
| Dep 1.5 | Meta | 281 | 176 | 105 | 62.6% | 100.0% |
| Dep 1.5 | Temel motor | 281 | 176 | 105 | 62.6% | 100.0% |
| Dep 1.5 | Nesine | 281 | 171 | 110 | 60.9% | 100.0% |
| En Çok Gol Yarı | Meta | 313 | 151 | 162 | 48.2% | 100.0% |
| En Çok Gol Yarı | Temel motor | 313 | 151 | 162 | 48.2% | 100.0% |
| En Çok Gol Yarı | Nesine | 313 | 151 | 162 | 48.2% | 100.0% |
| Ev 1.5 | Meta | 323 | 208 | 115 | 64.4% | 100.0% |
| Ev 1.5 | Temel motor | 323 | 208 | 115 | 64.4% | 100.0% |
| Ev 1.5 | Nesine | 323 | 205 | 118 | 63.5% | 100.0% |
| Gol Aralığı | Meta | 320 | 127 | 193 | 39.7% | 100.0% |
| Gol Aralığı | Temel motor | 320 | 127 | 193 | 39.7% | 100.0% |
| Gol Aralığı | Nesine | 320 | 127 | 193 | 39.7% | 100.0% |
| Hnd(+1) | Meta | 217 | 134 | 83 | 61.8% | 100.0% |
| Hnd(+1) | Temel motor | 217 | 134 | 83 | 61.8% | 100.0% |
| Hnd(+1) | Nesine | 217 | 135 | 82 | 62.2% | 100.0% |
| Hnd(-1) | Meta | 295 | 159 | 136 | 53.9% | 100.0% |
| Hnd(-1) | Temel motor | 295 | 159 | 136 | 53.9% | 100.0% |
| Hnd(-1) | Nesine | 295 | 161 | 134 | 54.6% | 100.0% |
| KG | Meta | 387 | 237 | 150 | 61.2% | 100.0% |
| KG | Temel motor | 387 | 237 | 150 | 61.2% | 100.0% |
| KG | Nesine | 387 | 231 | 156 | 59.7% | 100.0% |
| KG | İlk Motor | 217 | 131 | 86 | 60.4% | 100.0% |
| KG | Temel motor (aynı maçlar) | 217 | 137 | 80 | 63.1% | 100.0% |
| MS | Meta | 392 | 198 | 194 | 50.5% | 100.0% |
| MS | Temel motor | 392 | 199 | 193 | 50.8% | 100.0% |
| MS | Nesine | 392 | 200 | 192 | 51.0% | 100.0% |
| MS | İlk Motor | 212 | 112 | 100 | 52.8% | 100.0% |
| MS | Temel motor (aynı maçlar) | 212 | 107 | 105 | 50.5% | 100.0% |
| MS | Pro | 96 | 52 | 44 | 54.2% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 96 | 51 | 45 | 53.1% | 100.0% |
| MS & 2.5 | Meta | 265 | 93 | 172 | 35.1% | 100.0% |
| MS & 2.5 | Temel motor | 265 | 93 | 172 | 35.1% | 100.0% |
| MS & 2.5 | Nesine | 265 | 94 | 171 | 35.5% | 100.0% |
| MS & 2.5 | İlk Motor | 198 | 71 | 127 | 35.9% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 198 | 69 | 129 | 34.8% | 100.0% |
| MS & KG | Meta | 318 | 105 | 213 | 33.0% | 100.0% |
| MS & KG | Temel motor | 318 | 105 | 213 | 33.0% | 100.0% |
| MS & KG | Nesine | 318 | 95 | 223 | 29.9% | 100.0% |
| İY | Meta | 213 | 96 | 117 | 45.1% | 100.0% |
| İY | Temel motor | 213 | 96 | 117 | 45.1% | 100.0% |
| İY | Nesine | 213 | 97 | 116 | 45.5% | 100.0% |
| İY | İlk Motor | 177 | 79 | 98 | 44.6% | 100.0% |
| İY | Temel motor (aynı maçlar) | 177 | 82 | 95 | 46.3% | 100.0% |
| İY 1.5 | Meta | 336 | 209 | 127 | 62.2% | 100.0% |
| İY 1.5 | Temel motor | 336 | 209 | 127 | 62.2% | 100.0% |
| İY 1.5 | Nesine | 336 | 209 | 127 | 62.2% | 100.0% |
| İY 1.5 | İlk Motor | 207 | 116 | 91 | 56.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 207 | 123 | 84 | 59.4% | 100.0% |
| İY KG | Meta | 207 | 158 | 49 | 76.3% | 100.0% |
| İY KG | Temel motor | 207 | 158 | 49 | 76.3% | 100.0% |
| İY KG | Nesine | 207 | 158 | 49 | 76.3% | 100.0% |
| İY KG | İlk Motor | 141 | 106 | 35 | 75.2% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 141 | 106 | 35 | 75.2% | 100.0% |
| İY/MS | Meta | 213 | 62 | 151 | 29.1% | 100.0% |
| İY/MS | Temel motor | 213 | 62 | 151 | 29.1% | 100.0% |
| İY/MS | Nesine | 213 | 62 | 151 | 29.1% | 100.0% |
| İY/MS | İlk Motor | 177 | 48 | 129 | 27.1% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 177 | 52 | 125 | 29.4% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
