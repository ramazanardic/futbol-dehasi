# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7879 tekil maç-pazar kaydı · 6463 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 121 | meta | 0.5403 | 0.3567 | 0.0426 | — |
| 1.5 | deneysel | Hayır | 121 | motor | 0.5398 | 0.3563 | 0.0466 | — |
| 1.5 | deneysel | Hayır | 121 | nesine | 0.5564 | 0.3661 | 0.0819 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 393 | meta | 0.6795 | 0.4858 | 0.0567 | — |
| 2.5 | deneysel | Hayır | 393 | motor | 0.6795 | 0.4857 | 0.0568 | — |
| 2.5 | deneysel | Hayır | 393 | nesine | 0.6907 | 0.4930 | 0.0705 | — |
| 2.5 & KG | deneysel | Hayır | 268 | meta | 1.1753 | 0.6421 | 0.0430 | — |
| 2.5 & KG | deneysel | Hayır | 268 | motor | 1.1751 | 0.6419 | 0.0431 | — |
| 2.5 & KG | deneysel | Hayır | 268 | nesine | 1.1820 | 0.6439 | 0.0188 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 356 | meta | 1.0462 | 0.6276 | 0.0301 | — |
| 2Y | deneysel | Hayır | 356 | motor | 1.0464 | 0.6276 | 0.0296 | — |
| 2Y | deneysel | Hayır | 356 | nesine | 1.0516 | 0.6283 | 0.0166 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 301 | meta | 0.5888 | 0.4004 | 0.0198 | — |
| 2Y KG | deneysel | Hayır | 301 | motor | 0.5888 | 0.4004 | 0.0199 | — |
| 2Y KG | deneysel | Hayır | 301 | nesine | 0.6068 | 0.4119 | 0.0792 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 262 | meta | 0.6730 | 0.4806 | 0.0633 | — |
| 3.5 | deneysel | Hayır | 262 | motor | 0.6728 | 0.4804 | 0.0632 | — |
| 3.5 | deneysel | Hayır | 262 | nesine | 0.6947 | 0.4980 | 0.1114 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 41 | meta | 0.6832 | 0.4851 | 0.1201 | — |
| 4.5 | deneysel | Hayır | 41 | motor | 0.6846 | 0.4861 | 0.1225 | — |
| 4.5 | deneysel | Hayır | 41 | nesine | 0.7750 | 0.5378 | 0.2606 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 236 | meta | 0.6448 | 0.4538 | 0.0145 | — |
| Dep 1.5 | deneysel | Hayır | 236 | motor | 0.6448 | 0.4537 | 0.0151 | — |
| Dep 1.5 | deneysel | Hayır | 236 | nesine | 0.6499 | 0.4583 | 0.0682 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 264 | meta | 1.0483 | 0.6314 | 0.0444 | — |
| En Çok Gol Yarı | deneysel | Hayır | 264 | motor | 1.0483 | 0.6314 | 0.0445 | — |
| En Çok Gol Yarı | deneysel | Hayır | 264 | nesine | 1.0470 | 0.6301 | 0.0223 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 290 | meta | 0.6532 | 0.4618 | 0.0654 | — |
| Ev 1.5 | deneysel | Hayır | 290 | motor | 0.6531 | 0.4617 | 0.0654 | — |
| Ev 1.5 | deneysel | Hayır | 290 | nesine | 0.6491 | 0.4590 | 0.0283 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 269 | meta | 1.2391 | 0.6868 | 0.0514 | — |
| Gol Aralığı | deneysel | Hayır | 269 | motor | 1.2391 | 0.6869 | 0.0528 | — |
| Gol Aralığı | deneysel | Hayır | 269 | nesine | 1.2447 | 0.6901 | 0.0762 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 174 | meta | 0.9219 | 0.5376 | 0.0649 | — |
| Hnd(+1) | deneysel | Hayır | 174 | motor | 0.9220 | 0.5377 | 0.0717 | — |
| Hnd(+1) | deneysel | Hayır | 174 | nesine | 0.9541 | 0.5525 | 0.0958 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 241 | meta | 0.9853 | 0.5835 | 0.0426 | — |
| Hnd(-1) | deneysel | Hayır | 241 | motor | 0.9853 | 0.5835 | 0.0426 | — |
| Hnd(-1) | deneysel | Hayır | 241 | nesine | 1.0041 | 0.5917 | 0.0679 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 338 | meta | 0.6661 | 0.4734 | 0.0352 | — |
| KG | deneysel | Hayır | 338 | motor | 0.6661 | 0.4734 | 0.0351 | — |
| KG | deneysel | Hayır | 338 | nesine | 0.6674 | 0.4745 | 0.0464 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 316 | meta | 0.9902 | 0.5943 | 0.0415 | — |
| MS | deneysel | Hayır | 316 | motor | 0.9899 | 0.5942 | 0.0435 | — |
| MS | deneysel | Hayır | 316 | nesine | 0.9983 | 0.5997 | 0.0708 | — |
| MS | deneysel | Evet | 101 | meta | 0.9851 | 0.5859 | 0.1040 | — |
| MS | deneysel | Evet | 101 | motor | 0.9852 | 0.5859 | 0.1132 | — |
| MS | deneysel | Evet | 101 | nesine | 0.9821 | 0.5829 | 0.0939 | — |
| MS | deneysel | Evet | 101 | pro | 0.9972 | 0.5957 | 0.0537 | — |
| MS & 2.5 | deneysel | Hayır | 192 | meta | 1.5699 | 0.7435 | 0.0744 | — |
| MS & 2.5 | deneysel | Hayır | 192 | motor | 1.5695 | 0.7434 | 0.0831 | — |
| MS & 2.5 | deneysel | Hayır | 192 | nesine | 1.5682 | 0.7411 | 0.0548 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 268 | meta | 1.5860 | 0.7661 | 0.0356 | — |
| MS & KG | deneysel | Hayır | 268 | motor | 1.5857 | 0.7661 | 0.0377 | — |
| MS & KG | deneysel | Hayır | 268 | nesine | 1.5872 | 0.7660 | 0.0301 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 219 | meta | 1.0257 | 0.6217 | 0.0453 | — |
| İY | deneysel | Hayır | 219 | motor | 1.0256 | 0.6216 | 0.0454 | — |
| İY | deneysel | Hayır | 219 | nesine | 1.0214 | 0.6200 | 0.0244 | — |
| İY 1.5 | deneysel | Hayır | 304 | meta | 0.6695 | 0.4768 | 0.0529 | — |
| İY 1.5 | deneysel | Hayır | 304 | motor | 0.6694 | 0.4767 | 0.0554 | — |
| İY 1.5 | deneysel | Hayır | 304 | nesine | 0.6782 | 0.4842 | 0.0651 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 139 | meta | 0.5833 | 0.3922 | 0.0466 | — |
| İY KG | deneysel | Hayır | 139 | motor | 0.5831 | 0.3921 | 0.0459 | — |
| İY KG | deneysel | Hayır | 139 | nesine | 0.6504 | 0.4246 | 0.1469 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 219 | meta | 1.9682 | 0.8272 | 0.0453 | — |
| İY/MS | deneysel | Hayır | 219 | motor | 1.9682 | 0.8270 | 0.0501 | — |
| İY/MS | deneysel | Hayır | 219 | nesine | 1.9850 | 0.8304 | 0.0621 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 113 | 0.6252 | 0.6013 | 0.4261 | 0.4106 |
| 2.5 | 223 | 0.7130 | 0.6689 | 0.5112 | 0.4749 |
| 2.5 & KG | 219 | 1.2290 | 1.1709 | 0.6671 | 0.6401 |
| 2Y | 228 | 1.0533 | 1.0432 | 0.6387 | 0.6296 |
| 2Y KG | 204 | 0.5892 | 0.5811 | 0.3999 | 0.3933 |
| 3.5 | 213 | 0.6827 | 0.6518 | 0.4853 | 0.4611 |
| 4.5 | 86 | 0.7168 | 0.6680 | 0.5030 | 0.4692 |
| KG | 224 | 0.6771 | 0.6571 | 0.4832 | 0.4646 |
| MS | 219 | 1.0251 | 0.9915 | 0.6172 | 0.5946 |
| MS & 2.5 | 204 | 1.6334 | 1.5769 | 0.7744 | 0.7521 |
| İY | 182 | 1.0423 | 1.0308 | 0.6329 | 0.6238 |
| İY 1.5 | 214 | 0.6868 | 0.6694 | 0.4917 | 0.4771 |
| İY KG | 146 | 0.5820 | 0.5687 | 0.3904 | 0.3794 |
| İY/MS | 182 | 1.9957 | 1.9634 | 0.8372 | 0.8238 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 113/179 | 79/113 | 80/113 | 80/113 | 0.6252 / 0.6013 / 0.6594 | 0.4261 / 0.4106 / 0.4437 |
| 2.5 | 223/393 | 129/223 | 142/223 | 143/223 | 0.7130 / 0.6689 / 0.6752 | 0.5112 / 0.4749 / 0.4774 |
| 2.5 & KG | 219/335 | 104/219 | 110/219 | 110/219 | 1.2290 / 1.1709 / 1.1747 | 0.6671 / 0.6401 / 0.6398 |
| 2Y | 228/427 | 108/228 | 105/228 | 105/228 | 1.0533 / 1.0432 / 1.0435 | 0.6387 / 0.6296 / 0.6295 |
| 2Y KG | 204/355 | 148/204 | 147/204 | 147/204 | 0.5892 / 0.5811 / 0.5865 | 0.3999 / 0.3933 / 0.3970 |
| 3.5 | 213/334 | 129/213 | 130/213 | 130/213 | 0.6827 / 0.6518 / 0.6588 | 0.4853 / 0.4611 / 0.4682 |
| 4.5 | 86/128 | 54/86 | 57/86 | 57/86 | 0.7168 / 0.6680 / 0.7610 | 0.5030 / 0.4692 / 0.5186 |
| Dep 1.5 | 0/298 | — | — | — | — | — |
| En Çok Gol Yarı | 0/330 | — | — | — | — | — |
| Ev 1.5 | 0/344 | — | — | — | — | — |
| Gol Aralığı | 0/337 | — | — | — | — | — |
| Hnd(+1) | 0/227 | — | — | — | — | — |
| Hnd(-1) | 0/314 | — | — | — | — | — |
| KG | 224/414 | 135/224 | 141/224 | 140/224 | 0.6771 / 0.6571 / 0.6529 | 0.4832 / 0.4646 / 0.4608 |
| MS | 219/417 | 114/219 | 109/219 | 109/219 | 1.0251 / 0.9915 / 0.9912 | 0.6172 / 0.5946 / 0.5952 |
| MS & 2.5 | 204/278 | 73/204 | 72/204 | 73/204 | 1.6334 / 1.5769 / 1.5742 | 0.7744 / 0.7521 / 0.7517 |
| MS & KG | 0/335 | — | — | — | — | — |
| İY | 182/219 | 81/182 | 83/182 | 83/182 | 1.0423 / 1.0308 / 1.0261 | 0.6329 / 0.6238 / 0.6213 |
| İY 1.5 | 214/359 | 120/214 | 126/214 | 126/214 | 0.6868 / 0.6694 / 0.6765 | 0.4917 / 0.4771 / 0.4837 |
| İY KG | 146/221 | 110/146 | 110/146 | 110/146 | 0.5820 / 0.5687 / 0.6273 | 0.3904 / 0.3794 / 0.4071 |
| İY/MS | 182/219 | 50/182 | 53/182 | 54/182 | 1.9957 / 1.9634 / 1.9798 | 0.8372 / 0.8238 / 0.8254 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 113 | 79/113 | 80/113 | 80/113 |
| 2.5 | 223 | 129/223 | 142/223 | 143/223 |
| 2.5 & KG | 219 | 104/219 | 110/219 | 110/219 |
| 2Y | 228 | 108/228 | 105/228 | 105/228 |
| 2Y KG | 204 | 148/204 | 147/204 | 147/204 |
| 3.5 | 213 | 129/213 | 130/213 | 130/213 |
| 4.5 | 86 | 54/86 | 57/86 | 57/86 |
| KG | 224 | 135/224 | 141/224 | 140/224 |
| MS | 219 | 114/219 | 109/219 | 109/219 |
| MS & 2.5 | 204 | 73/204 | 72/204 | 73/204 |
| İY | 182 | 81/182 | 83/182 | 83/182 |
| İY 1.5 | 214 | 120/214 | 126/214 | 126/214 |
| İY KG | 146 | 110/146 | 110/146 | 110/146 |
| İY/MS | 182 | 50/182 | 53/182 | 54/182 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 110 | 78.2% | 0.0333 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1561 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 6 | 16.7% | 0.4311 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 68 | 66.2% | 0.0614 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 21 | 71.4% | 0.0716 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 189 | 56.6% | 0.0528 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 115 | 61.7% | 0.0920 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 34 | 52.9% | 0.0560 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 116 | 51.7% | 0.0428 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 116 | 46.6% | 0.0533 |
| 2.5 & KG | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3663 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 14 | 71.4% | 0.1074 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 7 | 57.1% | 0.1035 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 27 | 66.7% | 0.1909 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 75 | 56.0% | 0.0525 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 157 | 42.0% | 0.0157 |
| 2Y | deneysel | Hayır | 2.2–3 | 76 | 34.2% | 0.0256 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 256 | 74.2% | 0.0195 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 26 | 53.8% | 0.1191 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0660 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 109 | 63.3% | 0.1005 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 37 | 73.0% | 0.0678 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 75 | 48.0% | 0.1249 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 41 | 56.1% | 0.0302 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 38 | 65.8% | 0.1495 |
| 4.5 | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.5657 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 85 | 76.5% | 0.0543 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 33 | 63.6% | 0.0132 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 84 | 50.0% | 0.0885 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 34 | 61.8% | 0.0990 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 74 | 51.4% | 0.0505 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 190 | 48.4% | 0.0420 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 53 | 75.5% | 0.0400 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 29 | 65.5% | 0.0067 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 126 | 61.1% | 0.1250 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 82 | 54.9% | 0.0229 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 146 | 41.8% | 0.0514 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 115 | 39.1% | 0.0388 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 8 | 12.5% | 0.2322 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 74 | 68.9% | 0.0947 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 23 | 65.2% | 0.0698 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 41 | 56.1% | 0.0184 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 24 | 50.0% | 0.0444 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 12 | 33.3% | 0.2176 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 36 | 69.4% | 0.0974 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 23 | 73.9% | 0.1067 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 70 | 58.6% | 0.0174 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 78 | 43.6% | 0.0362 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 34 | 38.2% | 0.1076 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 26 | 61.5% | 0.1509 |
| KG | deneysel | Hayır | 1.25–1.3 | 24 | 70.8% | 0.0723 |
| KG | deneysel | Hayır | 1.3–1.5 | 169 | 61.5% | 0.0319 |
| KG | deneysel | Hayır | 1.5–1.8 | 119 | 58.0% | 0.0536 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 43 | 76.7% | 0.0434 |
| MS | deneysel | Hayır | 1.25–1.3 | 11 | 45.5% | 0.1930 |
| MS | deneysel | Hayır | 1.3–1.5 | 60 | 58.3% | 0.0038 |
| MS | deneysel | Hayır | 1.5–1.8 | 91 | 49.5% | 0.0877 |
| MS | deneysel | Hayır | 1.8–2.2 | 96 | 38.5% | 0.0339 |
| MS | deneysel | Hayır | 2.2–3 | 15 | 20.0% | 0.1610 |
| MS | deneysel | Evet | 1–1.25 | 12 | 83.3% | 0.2732 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 9 | 55.6% | 0.3830 |
| MS | deneysel | Evet | 1.5–1.8 | 27 | 55.6% | 0.1425 |
| MS | deneysel | Evet | 1.8–2.2 | 41 | 41.5% | 0.0749 |
| MS | deneysel | Evet | 2.2–3 | 8 | 12.5% | 0.2506 |
| MS & 2.5 | deneysel | Hayır | 1–1.25 | 3 | 66.7% | 0.2569 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3612 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.3289 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 20 | 55.0% | 0.1268 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 34 | 50.0% | 0.0891 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 81 | 30.9% | 0.0863 |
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
| MS & KG | deneysel | Hayır | 1.5–1.8 | 13 | 53.8% | 0.0638 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 25 | 36.0% | 0.1630 |
| MS & KG | deneysel | Hayır | 2.2–3 | 108 | 32.4% | 0.0176 |
| MS & KG | deneysel | Hayır | 3–5 | 118 | 28.0% | 0.0470 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 46 | 56.5% | 0.1259 |
| İY | deneysel | Hayır | 1.8–2.2 | 150 | 39.3% | 0.0219 |
| İY | deneysel | Hayır | 2.2–3 | 17 | 41.2% | 0.0405 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 69 | 68.1% | 0.0144 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 40 | 60.0% | 0.0542 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 144 | 58.3% | 0.0539 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 51 | 62.7% | 0.1007 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 139 | 74.1% | 0.0466 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 24 | 58.3% | 0.1180 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 35 | 25.7% | 0.1288 |
| İY/MS | deneysel | Hayır | 2.2–3 | 93 | 30.1% | 0.0786 |
| İY/MS | deneysel | Hayır | 3–5 | 64 | 17.2% | 0.0841 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 179 | 130 | 49 | 72.6% | 100.0% |
| 1.5 | Temel motor | 179 | 130 | 49 | 72.6% | 100.0% |
| 1.5 | Nesine | 179 | 130 | 49 | 72.6% | 100.0% |
| 1.5 | İlk Motor | 113 | 79 | 34 | 69.9% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 113 | 80 | 33 | 70.8% | 100.0% |
| 2.5 | Meta | 393 | 238 | 155 | 60.6% | 100.0% |
| 2.5 | Temel motor | 393 | 238 | 155 | 60.6% | 100.0% |
| 2.5 | Nesine | 393 | 238 | 155 | 60.6% | 100.0% |
| 2.5 | İlk Motor | 223 | 129 | 94 | 57.8% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 223 | 142 | 81 | 63.7% | 100.0% |
| 2.5 & KG | Meta | 335 | 158 | 177 | 47.2% | 100.0% |
| 2.5 & KG | Temel motor | 335 | 158 | 177 | 47.2% | 100.0% |
| 2.5 & KG | Nesine | 335 | 157 | 178 | 46.9% | 100.0% |
| 2.5 & KG | İlk Motor | 219 | 104 | 115 | 47.5% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 219 | 110 | 109 | 50.2% | 100.0% |
| 2Y | Meta | 427 | 198 | 229 | 46.4% | 100.0% |
| 2Y | Temel motor | 427 | 198 | 229 | 46.4% | 100.0% |
| 2Y | Nesine | 427 | 199 | 228 | 46.6% | 100.0% |
| 2Y | İlk Motor | 228 | 108 | 120 | 47.4% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 228 | 105 | 123 | 46.1% | 100.0% |
| 2Y KG | Meta | 355 | 257 | 98 | 72.4% | 100.0% |
| 2Y KG | Temel motor | 355 | 257 | 98 | 72.4% | 100.0% |
| 2Y KG | Nesine | 355 | 257 | 98 | 72.4% | 100.0% |
| 2Y KG | İlk Motor | 204 | 148 | 56 | 72.5% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 204 | 147 | 57 | 72.1% | 100.0% |
| 3.5 | Meta | 334 | 209 | 125 | 62.6% | 100.0% |
| 3.5 | Temel motor | 334 | 209 | 125 | 62.6% | 100.0% |
| 3.5 | Nesine | 334 | 208 | 126 | 62.3% | 100.0% |
| 3.5 | İlk Motor | 213 | 129 | 84 | 60.6% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 213 | 130 | 83 | 61.0% | 100.0% |
| 4.5 | Meta | 128 | 87 | 41 | 68.0% | 100.0% |
| 4.5 | Temel motor | 128 | 87 | 41 | 68.0% | 100.0% |
| 4.5 | Nesine | 128 | 87 | 41 | 68.0% | 100.0% |
| 4.5 | İlk Motor | 86 | 54 | 32 | 62.8% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 86 | 57 | 29 | 66.3% | 100.0% |
| Dep 1.5 | Meta | 298 | 188 | 110 | 63.1% | 100.0% |
| Dep 1.5 | Temel motor | 298 | 188 | 110 | 63.1% | 100.0% |
| Dep 1.5 | Nesine | 298 | 183 | 115 | 61.4% | 100.0% |
| En Çok Gol Yarı | Meta | 330 | 159 | 171 | 48.2% | 100.0% |
| En Çok Gol Yarı | Temel motor | 330 | 159 | 171 | 48.2% | 100.0% |
| En Çok Gol Yarı | Nesine | 330 | 159 | 171 | 48.2% | 100.0% |
| Ev 1.5 | Meta | 344 | 219 | 125 | 63.7% | 100.0% |
| Ev 1.5 | Temel motor | 344 | 219 | 125 | 63.7% | 100.0% |
| Ev 1.5 | Nesine | 344 | 216 | 128 | 62.8% | 100.0% |
| Gol Aralığı | Meta | 337 | 136 | 201 | 40.4% | 100.0% |
| Gol Aralığı | Temel motor | 337 | 136 | 201 | 40.4% | 100.0% |
| Gol Aralığı | Nesine | 337 | 136 | 201 | 40.4% | 100.0% |
| Hnd(+1) | Meta | 227 | 138 | 89 | 60.8% | 100.0% |
| Hnd(+1) | Temel motor | 227 | 138 | 89 | 60.8% | 100.0% |
| Hnd(+1) | Nesine | 227 | 139 | 88 | 61.2% | 100.0% |
| Hnd(-1) | Meta | 314 | 171 | 143 | 54.5% | 100.0% |
| Hnd(-1) | Temel motor | 314 | 171 | 143 | 54.5% | 100.0% |
| Hnd(-1) | Nesine | 314 | 173 | 141 | 55.1% | 100.0% |
| KG | Meta | 414 | 252 | 162 | 60.9% | 100.0% |
| KG | Temel motor | 414 | 252 | 162 | 60.9% | 100.0% |
| KG | Nesine | 414 | 244 | 170 | 58.9% | 100.0% |
| KG | İlk Motor | 224 | 135 | 89 | 60.3% | 100.0% |
| KG | Temel motor (aynı maçlar) | 224 | 141 | 83 | 62.9% | 100.0% |
| MS | Meta | 417 | 210 | 207 | 50.4% | 100.0% |
| MS | Temel motor | 417 | 211 | 206 | 50.6% | 100.0% |
| MS | Nesine | 417 | 213 | 204 | 51.1% | 100.0% |
| MS | İlk Motor | 219 | 114 | 105 | 52.1% | 100.0% |
| MS | Temel motor (aynı maçlar) | 219 | 109 | 110 | 49.8% | 100.0% |
| MS | Pro | 101 | 54 | 47 | 53.5% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 101 | 53 | 48 | 52.5% | 100.0% |
| MS & 2.5 | Meta | 278 | 99 | 179 | 35.6% | 100.0% |
| MS & 2.5 | Temel motor | 278 | 99 | 179 | 35.6% | 100.0% |
| MS & 2.5 | Nesine | 278 | 100 | 178 | 36.0% | 100.0% |
| MS & 2.5 | İlk Motor | 204 | 73 | 131 | 35.8% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 204 | 72 | 132 | 35.3% | 100.0% |
| MS & KG | Meta | 335 | 109 | 226 | 32.5% | 100.0% |
| MS & KG | Temel motor | 335 | 109 | 226 | 32.5% | 100.0% |
| MS & KG | Nesine | 335 | 99 | 236 | 29.6% | 100.0% |
| İY | Meta | 219 | 97 | 122 | 44.3% | 100.0% |
| İY | Temel motor | 219 | 97 | 122 | 44.3% | 100.0% |
| İY | Nesine | 219 | 98 | 121 | 44.7% | 100.0% |
| İY | İlk Motor | 182 | 81 | 101 | 44.5% | 100.0% |
| İY | Temel motor (aynı maçlar) | 182 | 83 | 99 | 45.6% | 100.0% |
| İY 1.5 | Meta | 359 | 224 | 135 | 62.4% | 100.0% |
| İY 1.5 | Temel motor | 359 | 224 | 135 | 62.4% | 100.0% |
| İY 1.5 | Nesine | 359 | 224 | 135 | 62.4% | 100.0% |
| İY 1.5 | İlk Motor | 214 | 120 | 94 | 56.1% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 214 | 126 | 88 | 58.9% | 100.0% |
| İY KG | Meta | 221 | 170 | 51 | 76.9% | 100.0% |
| İY KG | Temel motor | 221 | 170 | 51 | 76.9% | 100.0% |
| İY KG | Nesine | 221 | 170 | 51 | 76.9% | 100.0% |
| İY KG | İlk Motor | 146 | 110 | 36 | 75.3% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 146 | 110 | 36 | 75.3% | 100.0% |
| İY/MS | Meta | 219 | 63 | 156 | 28.8% | 100.0% |
| İY/MS | Temel motor | 219 | 63 | 156 | 28.8% | 100.0% |
| İY/MS | Nesine | 219 | 64 | 155 | 29.2% | 100.0% |
| İY/MS | İlk Motor | 182 | 50 | 132 | 27.5% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 182 | 53 | 129 | 29.1% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
