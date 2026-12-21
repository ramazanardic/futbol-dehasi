# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7428 tekil maç-pazar kaydı · 5980 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 112 | meta | 0.5267 | 0.3448 | 0.0652 | — |
| 1.5 | deneysel | Hayır | 112 | motor | 0.5262 | 0.3444 | 0.0695 | — |
| 1.5 | deneysel | Hayır | 112 | nesine | 0.5328 | 0.3491 | 0.0687 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 361 | meta | 0.6848 | 0.4907 | 0.0602 | — |
| 2.5 | deneysel | Hayır | 361 | motor | 0.6849 | 0.4907 | 0.0604 | — |
| 2.5 | deneysel | Hayır | 361 | nesine | 0.6992 | 0.5001 | 0.0693 | — |
| 2.5 & KG | deneysel | Hayır | 244 | meta | 1.1901 | 0.6485 | 0.0360 | — |
| 2.5 & KG | deneysel | Hayır | 244 | motor | 1.1900 | 0.6483 | 0.0392 | — |
| 2.5 & KG | deneysel | Hayır | 244 | nesine | 1.1999 | 0.6512 | 0.0222 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 322 | meta | 1.0498 | 0.6306 | 0.0310 | — |
| 2Y | deneysel | Hayır | 322 | motor | 1.0500 | 0.6306 | 0.0306 | — |
| 2Y | deneysel | Hayır | 322 | nesine | 1.0562 | 0.6317 | 0.0280 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 273 | meta | 0.5817 | 0.3938 | 0.0229 | — |
| 2Y KG | deneysel | Hayır | 273 | motor | 0.5816 | 0.3938 | 0.0230 | — |
| 2Y KG | deneysel | Hayır | 273 | nesine | 0.5931 | 0.4015 | 0.0763 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 234 | meta | 0.6747 | 0.4824 | 0.0738 | — |
| 3.5 | deneysel | Hayır | 234 | motor | 0.6744 | 0.4822 | 0.0736 | — |
| 3.5 | deneysel | Hayır | 234 | nesine | 0.6969 | 0.5004 | 0.1233 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 30 | meta | 0.6966 | 0.4968 | 0.1707 | — |
| 4.5 | deneysel | Hayır | 30 | motor | 0.6981 | 0.4979 | 0.1723 | — |
| 4.5 | deneysel | Hayır | 30 | nesine | 0.7857 | 0.5509 | 0.2698 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 213 | meta | 0.6466 | 0.4554 | 0.0193 | — |
| Dep 1.5 | deneysel | Hayır | 213 | motor | 0.6466 | 0.4554 | 0.0249 | — |
| Dep 1.5 | deneysel | Hayır | 213 | nesine | 0.6545 | 0.4621 | 0.0728 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 240 | meta | 1.0497 | 0.6318 | 0.0483 | — |
| En Çok Gol Yarı | deneysel | Hayır | 240 | motor | 1.0497 | 0.6318 | 0.0484 | — |
| En Çok Gol Yarı | deneysel | Hayır | 240 | nesine | 1.0488 | 0.6305 | 0.0260 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 263 | meta | 0.6502 | 0.4587 | 0.0629 | — |
| Ev 1.5 | deneysel | Hayır | 263 | motor | 0.6501 | 0.4586 | 0.0628 | — |
| Ev 1.5 | deneysel | Hayır | 263 | nesine | 0.6467 | 0.4561 | 0.0215 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 245 | meta | 1.2265 | 0.6826 | 0.0503 | — |
| Gol Aralığı | deneysel | Hayır | 245 | motor | 1.2264 | 0.6826 | 0.0517 | — |
| Gol Aralığı | deneysel | Hayır | 245 | nesine | 1.2305 | 0.6857 | 0.0802 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 163 | meta | 0.9056 | 0.5260 | 0.0562 | — |
| Hnd(+1) | deneysel | Hayır | 163 | motor | 0.9057 | 0.5261 | 0.0634 | — |
| Hnd(+1) | deneysel | Hayır | 163 | nesine | 0.9330 | 0.5382 | 0.0806 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 216 | meta | 0.9913 | 0.5880 | 0.0526 | — |
| Hnd(-1) | deneysel | Hayır | 216 | motor | 0.9913 | 0.5880 | 0.0526 | — |
| Hnd(-1) | deneysel | Hayır | 216 | nesine | 1.0147 | 0.5991 | 0.0734 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 301 | meta | 0.6684 | 0.4756 | 0.0373 | — |
| KG | deneysel | Hayır | 301 | motor | 0.6684 | 0.4756 | 0.0371 | — |
| KG | deneysel | Hayır | 301 | nesine | 0.6708 | 0.4777 | 0.0320 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 286 | meta | 0.9983 | 0.6003 | 0.0446 | — |
| MS | deneysel | Hayır | 286 | motor | 0.9981 | 0.6002 | 0.0451 | — |
| MS | deneysel | Hayır | 286 | nesine | 1.0100 | 0.6076 | 0.0881 | — |
| MS | deneysel | Evet | 95 | meta | 0.9792 | 0.5820 | 0.0953 | — |
| MS | deneysel | Evet | 95 | motor | 0.9777 | 0.5813 | 0.1129 | — |
| MS | deneysel | Evet | 95 | nesine | 0.9737 | 0.5776 | 0.0939 | — |
| MS | deneysel | Evet | 95 | pro | 0.9965 | 0.5952 | 0.0666 | — |
| MS & 2.5 | deneysel | Hayır | 172 | meta | 1.5878 | 0.7531 | 0.0670 | — |
| MS & 2.5 | deneysel | Hayır | 172 | motor | 1.5874 | 0.7530 | 0.0769 | — |
| MS & 2.5 | deneysel | Hayır | 172 | nesine | 1.5888 | 0.7519 | 0.0552 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 244 | meta | 1.6000 | 0.7714 | 0.0421 | — |
| MS & KG | deneysel | Hayır | 244 | motor | 1.5998 | 0.7714 | 0.0420 | — |
| MS & KG | deneysel | Hayır | 244 | nesine | 1.6029 | 0.7717 | 0.0297 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 211 | meta | 1.0217 | 0.6190 | 0.0403 | — |
| İY | deneysel | Hayır | 211 | motor | 1.0215 | 0.6190 | 0.0404 | — |
| İY | deneysel | Hayır | 211 | nesine | 1.0165 | 0.6169 | 0.0209 | — |
| İY 1.5 | deneysel | Hayır | 273 | meta | 0.6709 | 0.4782 | 0.0563 | — |
| İY 1.5 | deneysel | Hayır | 273 | motor | 0.6708 | 0.4780 | 0.0591 | — |
| İY 1.5 | deneysel | Hayır | 273 | nesine | 0.6812 | 0.4867 | 0.0581 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 120 | meta | 0.5805 | 0.3901 | 0.0462 | — |
| İY KG | deneysel | Hayır | 120 | motor | 0.5803 | 0.3900 | 0.0454 | — |
| İY KG | deneysel | Hayır | 120 | nesine | 0.6435 | 0.4213 | 0.1489 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 211 | meta | 1.9661 | 0.8273 | 0.0439 | — |
| İY/MS | deneysel | Hayır | 211 | motor | 1.9661 | 0.8271 | 0.0488 | — |
| İY/MS | deneysel | Hayır | 211 | nesine | 1.9828 | 0.8308 | 0.0603 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 108 | 0.6168 | 0.5836 | 0.4172 | 0.3950 |
| 2.5 | 211 | 0.7209 | 0.6711 | 0.5183 | 0.4768 |
| 2.5 & KG | 207 | 1.2429 | 1.1798 | 0.6735 | 0.6439 |
| 2Y | 216 | 1.0490 | 1.0407 | 0.6373 | 0.6287 |
| 2Y KG | 194 | 0.5872 | 0.5780 | 0.3978 | 0.3907 |
| 3.5 | 201 | 0.6916 | 0.6531 | 0.4931 | 0.4625 |
| 4.5 | 81 | 0.7138 | 0.6674 | 0.4998 | 0.4683 |
| KG | 212 | 0.6776 | 0.6586 | 0.4841 | 0.4661 |
| MS | 209 | 1.0168 | 0.9868 | 0.6116 | 0.5917 |
| MS & 2.5 | 193 | 1.6388 | 1.5819 | 0.7791 | 0.7559 |
| İY | 176 | 1.0429 | 1.0273 | 0.6331 | 0.6213 |
| İY 1.5 | 202 | 0.6919 | 0.6672 | 0.4964 | 0.4750 |
| İY KG | 138 | 0.5725 | 0.5595 | 0.3818 | 0.3713 |
| İY/MS | 176 | 1.9868 | 1.9552 | 0.8369 | 0.8221 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 108/170 | 77/108 | 78/108 | 78/108 | 0.6168 / 0.5836 / 0.6291 | 0.4172 / 0.3950 / 0.4210 |
| 2.5 | 211/361 | 119/211 | 135/211 | 136/211 | 0.7209 / 0.6711 / 0.6786 | 0.5183 / 0.4768 / 0.4800 |
| 2.5 & KG | 207/311 | 95/207 | 104/207 | 103/207 | 1.2429 / 1.1798 / 1.1857 | 0.6735 / 0.6439 / 0.6445 |
| 2Y | 216/393 | 104/216 | 100/216 | 100/216 | 1.0490 / 1.0407 / 1.0405 | 0.6373 / 0.6287 / 0.6281 |
| 2Y KG | 194/327 | 141/194 | 140/194 | 140/194 | 0.5872 / 0.5780 / 0.5798 | 0.3978 / 0.3907 / 0.3928 |
| 3.5 | 201/306 | 121/201 | 122/201 | 122/201 | 0.6916 / 0.6531 / 0.6607 | 0.4931 / 0.4625 / 0.4703 |
| 4.5 | 81/117 | 52/81 | 54/81 | 54/81 | 0.7138 / 0.6674 / 0.7599 | 0.4998 / 0.4683 / 0.5173 |
| Dep 1.5 | 0/275 | — | — | — | — | — |
| En Çok Gol Yarı | 0/306 | — | — | — | — | — |
| Ev 1.5 | 0/317 | — | — | — | — | — |
| Gol Aralığı | 0/313 | — | — | — | — | — |
| Hnd(+1) | 0/216 | — | — | — | — | — |
| Hnd(-1) | 0/289 | — | — | — | — | — |
| KG | 212/377 | 127/212 | 134/212 | 133/212 | 0.6776 / 0.6586 / 0.6550 | 0.4841 / 0.4661 / 0.4629 |
| MS | 209/381 | 111/209 | 106/209 | 106/209 | 1.0168 / 0.9868 / 0.9864 | 0.6116 / 0.5917 / 0.5920 |
| MS & 2.5 | 193/258 | 69/193 | 67/193 | 68/193 | 1.6388 / 1.5819 / 1.5806 | 0.7791 / 0.7559 / 0.7560 |
| MS & KG | 0/311 | — | — | — | — | — |
| İY | 176/211 | 79/176 | 82/176 | 82/176 | 1.0429 / 1.0273 / 1.0221 | 0.6331 / 0.6213 / 0.6185 |
| İY 1.5 | 202/328 | 112/202 | 120/202 | 120/202 | 0.6919 / 0.6672 / 0.6740 | 0.4964 / 0.4750 / 0.4813 |
| İY KG | 138/202 | 105/138 | 105/138 | 105/138 | 0.5725 / 0.5595 / 0.6106 | 0.3818 / 0.3713 / 0.3953 |
| İY/MS | 176/211 | 48/176 | 52/176 | 52/176 | 1.9868 / 1.9552 / 1.9708 | 0.8369 / 0.8221 / 0.8238 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 108 | 77/108 | 78/108 | 78/108 |
| 2.5 | 211 | 119/211 | 135/211 | 136/211 |
| 2.5 & KG | 207 | 95/207 | 104/207 | 103/207 |
| 2Y | 216 | 104/216 | 100/216 | 100/216 |
| 2Y KG | 194 | 141/194 | 140/194 | 140/194 |
| 3.5 | 201 | 121/201 | 122/201 | 122/201 |
| 4.5 | 81 | 52/81 | 54/81 | 54/81 |
| KG | 212 | 127/212 | 134/212 | 133/212 |
| MS | 209 | 111/209 | 106/209 | 106/209 |
| MS & 2.5 | 193 | 69/193 | 67/193 | 68/193 |
| İY | 176 | 79/176 | 82/176 | 82/176 |
| İY 1.5 | 202 | 112/202 | 120/202 | 120/202 |
| İY KG | 138 | 105/138 | 105/138 | 105/138 |
| İY/MS | 176 | 48/176 | 52/176 | 52/176 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 103 | 79.6% | 0.0489 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1075 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 62 | 62.9% | 0.0832 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 20 | 70.0% | 0.0561 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 173 | 56.6% | 0.0510 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 106 | 61.3% | 0.0872 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 31 | 51.6% | 0.0588 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 106 | 51.9% | 0.0394 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 106 | 45.3% | 0.0388 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1540 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1731 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 23 | 65.2% | 0.1490 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 66 | 59.1% | 0.0842 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 143 | 42.7% | 0.0108 |
| 2Y | deneysel | Hayır | 2.2–3 | 73 | 34.2% | 0.0258 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 231 | 75.3% | 0.0299 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 23 | 52.2% | 0.1366 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0660 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 102 | 64.7% | 0.0888 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 33 | 69.7% | 0.0340 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 62 | 43.5% | 0.1719 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 37 | 56.8% | 0.0359 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 29 | 62.1% | 0.1617 |
| 4.5 | deneysel | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4334 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 79 | 75.9% | 0.0475 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 30 | 60.0% | 0.0502 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 71 | 50.7% | 0.0781 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 33 | 60.6% | 0.0870 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 66 | 54.5% | 0.0826 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 174 | 47.7% | 0.0353 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 50 | 74.0% | 0.0296 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 28 | 64.3% | 0.0062 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 112 | 63.4% | 0.1095 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 73 | 56.2% | 0.0359 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 135 | 41.5% | 0.0548 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 104 | 39.4% | 0.0429 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 6 | 16.7% | 0.1910 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 69 | 69.6% | 0.0826 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 22 | 68.2% | 0.1021 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 39 | 56.4% | 0.0175 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 23 | 52.2% | 0.0530 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 10 | 40.0% | 0.1763 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 36 | 69.4% | 0.0974 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 20 | 75.0% | 0.1176 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 62 | 54.8% | 0.0345 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 69 | 42.0% | 0.0530 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 29 | 41.4% | 0.0816 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 24 | 62.5% | 0.1513 |
| KG | deneysel | Hayır | 1.25–1.3 | 21 | 66.7% | 0.0313 |
| KG | deneysel | Hayır | 1.3–1.5 | 149 | 59.7% | 0.0368 |
| KG | deneysel | Hayır | 1.5–1.8 | 107 | 61.7% | 0.0902 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 37 | 73.0% | 0.0235 |
| MS | deneysel | Hayır | 1.25–1.3 | 10 | 50.0% | 0.1487 |
| MS | deneysel | Hayır | 1.3–1.5 | 54 | 55.6% | 0.0318 |
| MS | deneysel | Hayır | 1.5–1.8 | 81 | 51.9% | 0.0711 |
| MS | deneysel | Hayır | 1.8–2.2 | 91 | 38.5% | 0.0342 |
| MS | deneysel | Hayır | 2.2–3 | 13 | 23.1% | 0.1306 |
| MS | deneysel | Evet | 1–1.25 | 11 | 81.8% | 0.2700 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 8 | 62.5% | 0.3533 |
| MS | deneysel | Evet | 1.5–1.8 | 25 | 56.0% | 0.1166 |
| MS | deneysel | Evet | 1.8–2.2 | 40 | 42.5% | 0.0652 |
| MS | deneysel | Evet | 2.2–3 | 7 | 14.3% | 0.2342 |
| MS & 2.5 | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.7558 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3612 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.1451 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 28 | 53.6% | 0.1269 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 75 | 32.0% | 0.0888 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 44 | 25.0% | 0.0066 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3212 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.5406 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 8 | 50.0% | 0.0233 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 21 | 38.1% | 0.1499 |
| MS & KG | deneysel | Hayır | 2.2–3 | 101 | 33.7% | 0.0277 |
| MS & KG | deneysel | Hayır | 3–5 | 111 | 28.8% | 0.0566 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 44 | 56.8% | 0.1323 |
| İY | deneysel | Hayır | 1.8–2.2 | 145 | 40.0% | 0.0152 |
| İY | deneysel | Hayır | 2.2–3 | 16 | 43.8% | 0.0665 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 65 | 66.2% | 0.0312 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 34 | 58.8% | 0.0666 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 127 | 59.1% | 0.0541 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 47 | 61.7% | 0.0893 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 120 | 74.2% | 0.0462 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 23 | 56.5% | 0.0990 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 33 | 24.2% | 0.1425 |
| İY/MS | deneysel | Hayır | 2.2–3 | 89 | 31.5% | 0.0813 |
| İY/MS | deneysel | Hayır | 3–5 | 63 | 17.5% | 0.0822 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 170 | 124 | 46 | 72.9% | 100.0% |
| 1.5 | Temel motor | 170 | 124 | 46 | 72.9% | 100.0% |
| 1.5 | Nesine | 170 | 124 | 46 | 72.9% | 100.0% |
| 1.5 | İlk Motor | 108 | 77 | 31 | 71.3% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 108 | 78 | 30 | 72.2% | 100.0% |
| 2.5 | Meta | 361 | 216 | 145 | 59.8% | 100.0% |
| 2.5 | Temel motor | 361 | 216 | 145 | 59.8% | 100.0% |
| 2.5 | Nesine | 361 | 216 | 145 | 59.8% | 100.0% |
| 2.5 | İlk Motor | 211 | 119 | 92 | 56.4% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 211 | 135 | 76 | 64.0% | 100.0% |
| 2.5 & KG | Meta | 311 | 145 | 166 | 46.6% | 100.0% |
| 2.5 & KG | Temel motor | 311 | 145 | 166 | 46.6% | 100.0% |
| 2.5 & KG | Nesine | 311 | 143 | 168 | 46.0% | 100.0% |
| 2.5 & KG | İlk Motor | 207 | 95 | 112 | 45.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 207 | 104 | 103 | 50.2% | 100.0% |
| 2Y | Meta | 393 | 182 | 211 | 46.3% | 100.0% |
| 2Y | Temel motor | 393 | 182 | 211 | 46.3% | 100.0% |
| 2Y | Nesine | 393 | 183 | 210 | 46.6% | 100.0% |
| 2Y | İlk Motor | 216 | 104 | 112 | 48.1% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 216 | 100 | 116 | 46.3% | 100.0% |
| 2Y KG | Meta | 327 | 239 | 88 | 73.1% | 100.0% |
| 2Y KG | Temel motor | 327 | 239 | 88 | 73.1% | 100.0% |
| 2Y KG | Nesine | 327 | 239 | 88 | 73.1% | 100.0% |
| 2Y KG | İlk Motor | 194 | 141 | 53 | 72.7% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 194 | 140 | 54 | 72.2% | 100.0% |
| 3.5 | Meta | 306 | 191 | 115 | 62.4% | 100.0% |
| 3.5 | Temel motor | 306 | 191 | 115 | 62.4% | 100.0% |
| 3.5 | Nesine | 306 | 190 | 116 | 62.1% | 100.0% |
| 3.5 | İlk Motor | 201 | 121 | 80 | 60.2% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 201 | 122 | 79 | 60.7% | 100.0% |
| 4.5 | Meta | 117 | 80 | 37 | 68.4% | 100.0% |
| 4.5 | Temel motor | 117 | 80 | 37 | 68.4% | 100.0% |
| 4.5 | Nesine | 117 | 80 | 37 | 68.4% | 100.0% |
| 4.5 | İlk Motor | 81 | 52 | 29 | 64.2% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 81 | 54 | 27 | 66.7% | 100.0% |
| Dep 1.5 | Meta | 275 | 173 | 102 | 62.9% | 100.0% |
| Dep 1.5 | Temel motor | 275 | 173 | 102 | 62.9% | 100.0% |
| Dep 1.5 | Nesine | 275 | 168 | 107 | 61.1% | 100.0% |
| En Çok Gol Yarı | Meta | 306 | 148 | 158 | 48.4% | 100.0% |
| En Çok Gol Yarı | Temel motor | 306 | 148 | 158 | 48.4% | 100.0% |
| En Çok Gol Yarı | Nesine | 306 | 148 | 158 | 48.4% | 100.0% |
| Ev 1.5 | Meta | 317 | 205 | 112 | 64.7% | 100.0% |
| Ev 1.5 | Temel motor | 317 | 205 | 112 | 64.7% | 100.0% |
| Ev 1.5 | Nesine | 317 | 202 | 115 | 63.7% | 100.0% |
| Gol Aralığı | Meta | 313 | 127 | 186 | 40.6% | 100.0% |
| Gol Aralığı | Temel motor | 313 | 127 | 186 | 40.6% | 100.0% |
| Gol Aralığı | Nesine | 313 | 127 | 186 | 40.6% | 100.0% |
| Hnd(+1) | Meta | 216 | 134 | 82 | 62.0% | 100.0% |
| Hnd(+1) | Temel motor | 216 | 134 | 82 | 62.0% | 100.0% |
| Hnd(+1) | Nesine | 216 | 135 | 81 | 62.5% | 100.0% |
| Hnd(-1) | Meta | 289 | 156 | 133 | 54.0% | 100.0% |
| Hnd(-1) | Temel motor | 289 | 156 | 133 | 54.0% | 100.0% |
| Hnd(-1) | Nesine | 289 | 158 | 131 | 54.7% | 100.0% |
| KG | Meta | 377 | 230 | 147 | 61.0% | 100.0% |
| KG | Temel motor | 377 | 230 | 147 | 61.0% | 100.0% |
| KG | Nesine | 377 | 224 | 153 | 59.4% | 100.0% |
| KG | İlk Motor | 212 | 127 | 85 | 59.9% | 100.0% |
| KG | Temel motor (aynı maçlar) | 212 | 134 | 78 | 63.2% | 100.0% |
| MS | Meta | 381 | 192 | 189 | 50.4% | 100.0% |
| MS | Temel motor | 381 | 193 | 188 | 50.7% | 100.0% |
| MS | Nesine | 381 | 193 | 188 | 50.7% | 100.0% |
| MS | İlk Motor | 209 | 111 | 98 | 53.1% | 100.0% |
| MS | Temel motor (aynı maçlar) | 209 | 106 | 103 | 50.7% | 100.0% |
| MS | Pro | 95 | 52 | 43 | 54.7% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 95 | 51 | 44 | 53.7% | 100.0% |
| MS & 2.5 | Meta | 258 | 90 | 168 | 34.9% | 100.0% |
| MS & 2.5 | Temel motor | 258 | 90 | 168 | 34.9% | 100.0% |
| MS & 2.5 | Nesine | 258 | 91 | 167 | 35.3% | 100.0% |
| MS & 2.5 | İlk Motor | 193 | 69 | 124 | 35.8% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 193 | 67 | 126 | 34.7% | 100.0% |
| MS & KG | Meta | 311 | 102 | 209 | 32.8% | 100.0% |
| MS & KG | Temel motor | 311 | 102 | 209 | 32.8% | 100.0% |
| MS & KG | Nesine | 311 | 92 | 219 | 29.6% | 100.0% |
| İY | Meta | 211 | 95 | 116 | 45.0% | 100.0% |
| İY | Temel motor | 211 | 95 | 116 | 45.0% | 100.0% |
| İY | Nesine | 211 | 96 | 115 | 45.5% | 100.0% |
| İY | İlk Motor | 176 | 79 | 97 | 44.9% | 100.0% |
| İY | Temel motor (aynı maçlar) | 176 | 82 | 94 | 46.6% | 100.0% |
| İY 1.5 | Meta | 328 | 204 | 124 | 62.2% | 100.0% |
| İY 1.5 | Temel motor | 328 | 204 | 124 | 62.2% | 100.0% |
| İY 1.5 | Nesine | 328 | 204 | 124 | 62.2% | 100.0% |
| İY 1.5 | İlk Motor | 202 | 112 | 90 | 55.4% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 202 | 120 | 82 | 59.4% | 100.0% |
| İY KG | Meta | 202 | 156 | 46 | 77.2% | 100.0% |
| İY KG | Temel motor | 202 | 156 | 46 | 77.2% | 100.0% |
| İY KG | Nesine | 202 | 156 | 46 | 77.2% | 100.0% |
| İY KG | İlk Motor | 138 | 105 | 33 | 76.1% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 138 | 105 | 33 | 76.1% | 100.0% |
| İY/MS | Meta | 211 | 61 | 150 | 28.9% | 100.0% |
| İY/MS | Temel motor | 211 | 61 | 150 | 28.9% | 100.0% |
| İY/MS | Nesine | 211 | 61 | 150 | 28.9% | 100.0% |
| İY/MS | İlk Motor | 176 | 48 | 128 | 27.3% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 176 | 52 | 124 | 29.5% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
