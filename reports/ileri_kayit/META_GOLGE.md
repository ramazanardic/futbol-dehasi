# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5373 tekil maç-pazar kaydı · 4127 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 58 | meta | 0.4994 | 0.3190 | 0.0977 | — |
| 1.5 | deneysel | Hayır | 58 | motor | 0.4988 | 0.3186 | 0.0754 | — |
| 1.5 | deneysel | Hayır | 58 | nesine | 0.4944 | 0.3150 | 0.1329 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 253 | meta | 0.6936 | 0.4999 | 0.0618 | — |
| 2.5 | deneysel | Hayır | 253 | motor | 0.6936 | 0.4999 | 0.0618 | — |
| 2.5 | deneysel | Hayır | 253 | nesine | 0.7089 | 0.5118 | 0.0975 | — |
| 2.5 & KG | deneysel | Hayır | 146 | meta | 1.2440 | 0.6704 | 0.0206 | — |
| 2.5 & KG | deneysel | Hayır | 146 | motor | 1.2448 | 0.6704 | 0.0269 | — |
| 2.5 & KG | deneysel | Hayır | 146 | nesine | 1.2693 | 0.6784 | 0.0721 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 204 | meta | 1.0764 | 0.6494 | 0.0395 | — |
| 2Y | deneysel | Hayır | 204 | motor | 1.0768 | 0.6496 | 0.0336 | — |
| 2Y | deneysel | Hayır | 204 | nesine | 1.0885 | 0.6534 | 0.0338 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 173 | meta | 0.5586 | 0.3718 | 0.0450 | — |
| 2Y KG | deneysel | Hayır | 173 | motor | 0.5587 | 0.3719 | 0.0454 | — |
| 2Y KG | deneysel | Hayır | 173 | nesine | 0.5623 | 0.3734 | 0.0489 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 137 | meta | 0.6871 | 0.4938 | 0.0904 | — |
| 3.5 | deneysel | Hayır | 137 | motor | 0.6868 | 0.4935 | 0.0898 | — |
| 3.5 | deneysel | Hayır | 137 | nesine | 0.7133 | 0.5147 | 0.1366 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 77 | meta | 0.6377 | 0.4437 | 0.0976 | — |
| 4.5 | yetersiz_ornek | Hayır | 77 | motor | 0.6377 | 0.4437 | 0.0976 | — |
| 4.5 | yetersiz_ornek | Hayır | 77 | nesine | 0.7062 | 0.4819 | 0.1835 | — |
| Dep 1.5 | deneysel | Hayır | 127 | meta | 0.6548 | 0.4635 | 0.0520 | — |
| Dep 1.5 | deneysel | Hayır | 127 | motor | 0.6548 | 0.4635 | 0.0614 | — |
| Dep 1.5 | deneysel | Hayır | 127 | nesine | 0.6642 | 0.4727 | 0.1002 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 142 | meta | 1.0889 | 0.6580 | 0.0254 | — |
| En Çok Gol Yarı | deneysel | Hayır | 142 | motor | 1.0889 | 0.6580 | 0.0253 | — |
| En Çok Gol Yarı | deneysel | Hayır | 142 | nesine | 1.0967 | 0.6622 | 0.0399 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 170 | meta | 0.6574 | 0.4655 | 0.1011 | — |
| Ev 1.5 | deneysel | Hayır | 170 | motor | 0.6573 | 0.4655 | 0.1011 | — |
| Ev 1.5 | deneysel | Hayır | 170 | nesine | 0.6570 | 0.4655 | 0.0483 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 146 | meta | 1.2257 | 0.6808 | 0.0445 | — |
| Gol Aralığı | deneysel | Hayır | 146 | motor | 1.2258 | 0.6808 | 0.0457 | — |
| Gol Aralığı | deneysel | Hayır | 146 | nesine | 1.2321 | 0.6844 | 0.0797 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 97 | meta | 0.8934 | 0.5194 | 0.0656 | — |
| Hnd(+1) | deneysel | Hayır | 97 | motor | 0.8935 | 0.5195 | 0.0661 | — |
| Hnd(+1) | deneysel | Hayır | 97 | nesine | 0.9187 | 0.5324 | 0.0975 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 129 | meta | 1.0359 | 0.6198 | 0.0484 | — |
| Hnd(-1) | deneysel | Hayır | 129 | motor | 1.0362 | 0.6199 | 0.0483 | — |
| Hnd(-1) | deneysel | Hayır | 129 | nesine | 1.0709 | 0.6362 | 0.0948 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 193 | meta | 0.6763 | 0.4834 | 0.0236 | — |
| KG | deneysel | Hayır | 193 | motor | 0.6763 | 0.4834 | 0.0267 | — |
| KG | deneysel | Hayır | 193 | nesine | 0.6842 | 0.4904 | 0.0554 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 217 | meta | 1.0188 | 0.6156 | 0.0539 | — |
| MS | deneysel | Hayır | 217 | motor | 1.0188 | 0.6155 | 0.0544 | — |
| MS | deneysel | Hayır | 217 | nesine | 1.0385 | 0.6276 | 0.0946 | — |
| MS | deneysel | Evet | 52 | meta | 0.9844 | 0.5877 | 0.1159 | — |
| MS | deneysel | Evet | 52 | motor | 0.9858 | 0.5895 | 0.1500 | — |
| MS | deneysel | Evet | 52 | nesine | 0.9857 | 0.5874 | 0.1152 | — |
| MS | deneysel | Evet | 52 | pro | 0.9927 | 0.5931 | 0.1368 | — |
| MS & 2.5 | deneysel | Hayır | 88 | meta | 1.6333 | 0.7722 | 0.0941 | — |
| MS & 2.5 | deneysel | Hayır | 88 | motor | 1.6333 | 0.7722 | 0.0937 | — |
| MS & 2.5 | deneysel | Hayır | 88 | nesine | 1.6381 | 0.7724 | 0.0579 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 146 | meta | 1.6247 | 0.7876 | 0.0294 | — |
| MS & KG | deneysel | Hayır | 146 | motor | 1.6241 | 0.7877 | 0.0302 | — |
| MS & KG | deneysel | Hayır | 146 | nesine | 1.6345 | 0.7923 | 0.0571 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 135 | meta | 1.0251 | 0.6217 | 0.0458 | — |
| İY | deneysel | Hayır | 135 | motor | 1.0249 | 0.6216 | 0.0429 | — |
| İY | deneysel | Hayır | 135 | nesine | 1.0225 | 0.6213 | 0.0426 | — |
| İY 1.5 | deneysel | Hayır | 176 | meta | 0.6859 | 0.4921 | 0.0596 | — |
| İY 1.5 | deneysel | Hayır | 176 | motor | 0.6858 | 0.4920 | 0.0639 | — |
| İY 1.5 | deneysel | Hayır | 176 | nesine | 0.7042 | 0.5065 | 0.0666 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 62 | meta | 0.5773 | 0.3877 | 0.0425 | — |
| İY KG | deneysel | Hayır | 62 | motor | 0.5772 | 0.3876 | 0.0413 | — |
| İY KG | deneysel | Hayır | 62 | nesine | 0.6487 | 0.4233 | 0.1525 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 135 | meta | 2.0015 | 0.8403 | 0.0675 | — |
| İY/MS | deneysel | Hayır | 135 | motor | 2.0017 | 0.8403 | 0.0673 | — |
| İY/MS | deneysel | Hayır | 135 | nesine | 2.0232 | 0.8460 | 0.0728 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 71 | 0.6337 | 0.5929 | 0.4295 | 0.4023 |
| 2.5 | 133 | 0.7351 | 0.6767 | 0.5327 | 0.4829 |
| 2.5 & KG | 131 | 1.2592 | 1.1869 | 0.6781 | 0.6438 |
| 2Y | 134 | 1.0743 | 1.0627 | 0.6539 | 0.6452 |
| 2Y KG | 118 | 0.5858 | 0.5744 | 0.3955 | 0.3862 |
| 3.5 | 125 | 0.7103 | 0.6678 | 0.5062 | 0.4757 |
| 4.5 | 45 | 0.7533 | 0.7069 | 0.5258 | 0.5050 |
| KG | 134 | 0.6879 | 0.6636 | 0.4936 | 0.4710 |
| MS | 130 | 1.0123 | 0.9945 | 0.6081 | 0.5989 |
| MS & 2.5 | 120 | 1.6566 | 1.6055 | 0.7892 | 0.7696 |
| İY | 105 | 1.0176 | 1.0273 | 0.6159 | 0.6214 |
| İY 1.5 | 125 | 0.6981 | 0.6783 | 0.5007 | 0.4855 |
| İY KG | 83 | 0.5584 | 0.5478 | 0.3693 | 0.3608 |
| İY/MS | 105 | 1.9772 | 1.9703 | 0.8309 | 0.8305 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 71/116 | 50/71 | 51/71 | 51/71 | 0.6337 / 0.5929 / 0.6427 | 0.4295 / 0.4023 / 0.4301 |
| 2.5 | 133/253 | 70/133 | 83/133 | 83/133 | 0.7351 / 0.6767 / 0.6834 | 0.5327 / 0.4829 / 0.4871 |
| 2.5 & KG | 131/213 | 58/131 | 65/131 | 64/131 | 1.2592 / 1.1869 / 1.1947 | 0.6781 / 0.6438 / 0.6436 |
| 2Y | 134/275 | 61/134 | 60/134 | 61/134 | 1.0743 / 1.0627 / 1.0670 | 0.6539 / 0.6452 / 0.6476 |
| 2Y KG | 118/227 | 87/118 | 87/118 | 87/118 | 0.5858 / 0.5744 / 0.5832 | 0.3955 / 0.3862 / 0.3907 |
| 3.5 | 125/209 | 75/125 | 74/125 | 74/125 | 0.7103 / 0.6678 / 0.6824 | 0.5062 / 0.4757 / 0.4882 |
| 4.5 | 45/77 | 28/45 | 28/45 | 28/45 | 0.7533 / 0.7069 / 0.8290 | 0.5258 / 0.5050 / 0.5717 |
| Dep 1.5 | 0/189 | — | — | — | — | — |
| En Çok Gol Yarı | 0/208 | — | — | — | — | — |
| Ev 1.5 | 0/224 | — | — | — | — | — |
| Gol Aralığı | 0/214 | — | — | — | — | — |
| Hnd(+1) | 0/150 | — | — | — | — | — |
| Hnd(-1) | 0/202 | — | — | — | — | — |
| KG | 134/269 | 77/134 | 81/134 | 79/134 | 0.6879 / 0.6636 / 0.6616 | 0.4936 / 0.4710 / 0.4695 |
| MS | 130/269 | 72/130 | 67/130 | 67/130 | 1.0123 / 0.9945 / 0.9973 | 0.6081 / 0.5989 / 0.6015 |
| MS & 2.5 | 120/174 | 39/120 | 40/120 | 41/120 | 1.6566 / 1.6055 / 1.6067 | 0.7892 / 0.7696 / 0.7715 |
| MS & KG | 0/213 | — | — | — | — | — |
| İY | 105/135 | 50/105 | 50/105 | 50/105 | 1.0176 / 1.0273 / 1.0240 | 0.6159 / 0.6214 / 0.6197 |
| İY 1.5 | 125/231 | 70/125 | 71/125 | 72/125 | 0.6981 / 0.6783 / 0.6917 | 0.5007 / 0.4855 / 0.4970 |
| İY KG | 83/144 | 64/83 | 64/83 | 64/83 | 0.5584 / 0.5478 / 0.6011 | 0.3693 / 0.3608 / 0.3849 |
| İY/MS | 105/135 | 30/105 | 31/105 | 31/105 | 1.9772 / 1.9703 / 1.9899 | 0.8309 / 0.8305 / 0.8336 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 71 | 50/71 | 51/71 | 51/71 |
| 2.5 | 133 | 70/133 | 83/133 | 83/133 |
| 2.5 & KG | 131 | 58/131 | 65/131 | 64/131 |
| 2Y | 134 | 61/134 | 60/134 | 61/134 |
| 2Y KG | 118 | 87/118 | 87/118 | 87/118 |
| 3.5 | 125 | 75/125 | 74/125 | 74/125 |
| 4.5 | 45 | 28/45 | 28/45 | 28/45 |
| KG | 134 | 77/134 | 81/134 | 79/134 |
| MS | 130 | 72/130 | 67/130 | 67/130 |
| MS & 2.5 | 120 | 39/120 | 40/120 | 41/120 |
| İY | 105 | 50/105 | 50/105 | 50/105 |
| İY 1.5 | 125 | 70/125 | 71/125 | 72/125 |
| İY KG | 83 | 64/83 | 64/83 | 64/83 |
| İY/MS | 105 | 30/105 | 31/105 | 31/105 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 52 | 82.7% | 0.0770 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 3 | 0.0% | 0.5963 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 38 | 65.8% | 0.0527 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 14 | 64.3% | 0.0010 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 128 | 51.6% | 0.0733 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 73 | 61.6% | 0.0925 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 17 | 52.9% | 0.0462 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 68 | 48.5% | 0.0025 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 60 | 36.7% | 0.0460 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 7 | 42.9% | 0.3204 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 15 | 66.7% | 0.1719 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 44 | 54.5% | 0.0413 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 95 | 37.9% | 0.0386 |
| 2Y | deneysel | Hayır | 2.2–3 | 39 | 33.3% | 0.0329 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 153 | 77.1% | 0.0505 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 10 | 60.0% | 0.0581 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 10 | 60.0% | 0.0628 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 60 | 61.7% | 0.1100 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 23 | 69.6% | 0.0329 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 37 | 43.2% | 0.1767 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 17 | 52.9% | 0.0004 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 64 | 67.2% | 0.0929 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 46 | 73.9% | 0.0330 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 18 | 61.1% | 0.0401 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 43 | 46.5% | 0.1211 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 20 | 65.0% | 0.1328 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 44 | 50.0% | 0.0396 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 98 | 39.8% | 0.0546 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 37 | 75.7% | 0.0778 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 19 | 52.6% | 0.1233 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 66 | 63.6% | 0.2173 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 48 | 56.2% | 0.0360 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 87 | 40.2% | 0.0663 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 56 | 42.9% | 0.0145 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 3 | 33.3% | 0.0256 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 43 | 72.1% | 0.0977 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 12 | 58.3% | 0.0544 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 20 | 60.0% | 0.1101 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0659 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 7 | 42.9% | 0.3313 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 20 | 55.0% | 0.2208 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 12 | 75.0% | 0.1165 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 36 | 50.0% | 0.0690 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 43 | 44.2% | 0.0722 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 18 | 50.0% | 0.0967 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 13 | 61.5% | 0.1543 |
| KG | deneysel | Hayır | 1.25–1.3 | 16 | 62.5% | 0.0050 |
| KG | deneysel | Hayır | 1.3–1.5 | 101 | 57.4% | 0.0220 |
| KG | deneysel | Hayır | 1.5–1.8 | 63 | 60.3% | 0.0745 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 28 | 67.9% | 0.0465 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 44 | 54.5% | 0.0419 |
| MS | deneysel | Hayır | 1.5–1.8 | 62 | 48.4% | 0.0912 |
| MS | deneysel | Hayır | 1.8–2.2 | 65 | 33.8% | 0.0794 |
| MS | deneysel | Hayır | 2.2–3 | 9 | 22.2% | 0.1405 |
| MS | deneysel | Evet | 1–1.25 | 6 | 66.7% | 0.2329 |
| MS | deneysel | Evet | 1.25–1.3 | 2 | 100.0% | 0.3474 |
| MS | deneysel | Evet | 1.3–1.5 | 3 | 66.7% | 0.5035 |
| MS | deneysel | Evet | 1.5–1.8 | 17 | 52.9% | 0.0637 |
| MS | deneysel | Evet | 1.8–2.2 | 21 | 57.1% | 0.1579 |
| MS | deneysel | Evet | 2.2–3 | 3 | 33.3% | 0.0349 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 7 | 42.9% | 0.0478 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 16 | 50.0% | 0.0926 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 41 | 34.1% | 0.1448 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 21 | 23.8% | 0.0034 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5533 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0203 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 12 | 25.0% | 0.1408 |
| MS & KG | deneysel | Hayır | 2.2–3 | 62 | 25.8% | 0.0534 |
| MS & KG | deneysel | Hayır | 3–5 | 65 | 24.6% | 0.0143 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 28 | 53.6% | 0.1141 |
| İY | deneysel | Hayır | 1.8–2.2 | 94 | 39.4% | 0.0195 |
| İY | deneysel | Hayır | 2.2–3 | 8 | 50.0% | 0.1248 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 38 | 55.3% | 0.1356 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 24 | 54.2% | 0.1151 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 90 | 61.1% | 0.0074 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 24 | 62.5% | 0.1012 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 62 | 74.2% | 0.0425 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 14 | 42.9% | 0.2472 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 23 | 30.4% | 0.0826 |
| İY/MS | deneysel | Hayır | 2.2–3 | 60 | 25.0% | 0.0600 |
| İY/MS | deneysel | Hayır | 3–5 | 35 | 25.7% | 0.0248 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 116 | 85 | 31 | 73.3% | 100.0% |
| 1.5 | Temel motor | 116 | 85 | 31 | 73.3% | 100.0% |
| 1.5 | Nesine | 116 | 85 | 31 | 73.3% | 100.0% |
| 1.5 | İlk Motor | 71 | 50 | 21 | 70.4% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 71 | 51 | 20 | 71.8% | 100.0% |
| 2.5 | Meta | 253 | 145 | 108 | 57.3% | 100.0% |
| 2.5 | Temel motor | 253 | 145 | 108 | 57.3% | 100.0% |
| 2.5 | Nesine | 253 | 144 | 109 | 56.9% | 100.0% |
| 2.5 | İlk Motor | 133 | 70 | 63 | 52.6% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 133 | 83 | 50 | 62.4% | 100.0% |
| 2.5 & KG | Meta | 213 | 90 | 123 | 42.3% | 100.0% |
| 2.5 & KG | Temel motor | 213 | 90 | 123 | 42.3% | 100.0% |
| 2.5 & KG | Nesine | 213 | 89 | 124 | 41.8% | 100.0% |
| 2.5 & KG | İlk Motor | 131 | 58 | 73 | 44.3% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 131 | 65 | 66 | 49.6% | 100.0% |
| 2Y | Meta | 275 | 120 | 155 | 43.6% | 100.0% |
| 2Y | Temel motor | 275 | 120 | 155 | 43.6% | 100.0% |
| 2Y | Nesine | 275 | 123 | 152 | 44.7% | 100.0% |
| 2Y | İlk Motor | 134 | 61 | 73 | 45.5% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 134 | 60 | 74 | 44.8% | 100.0% |
| 2Y KG | Meta | 227 | 172 | 55 | 75.8% | 100.0% |
| 2Y KG | Temel motor | 227 | 172 | 55 | 75.8% | 100.0% |
| 2Y KG | Nesine | 227 | 172 | 55 | 75.8% | 100.0% |
| 2Y KG | İlk Motor | 118 | 87 | 31 | 73.7% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 118 | 87 | 31 | 73.7% | 100.0% |
| 3.5 | Meta | 209 | 132 | 77 | 63.2% | 100.0% |
| 3.5 | Temel motor | 209 | 132 | 77 | 63.2% | 100.0% |
| 3.5 | Nesine | 209 | 132 | 77 | 63.2% | 100.0% |
| 3.5 | İlk Motor | 125 | 75 | 50 | 60.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 125 | 74 | 51 | 59.2% | 100.0% |
| 4.5 | Meta | 77 | 52 | 25 | 67.5% | 100.0% |
| 4.5 | Temel motor | 77 | 52 | 25 | 67.5% | 100.0% |
| 4.5 | Nesine | 77 | 52 | 25 | 67.5% | 100.0% |
| 4.5 | İlk Motor | 45 | 28 | 17 | 62.2% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 45 | 28 | 17 | 62.2% | 100.0% |
| Dep 1.5 | Meta | 189 | 117 | 72 | 61.9% | 100.0% |
| Dep 1.5 | Temel motor | 189 | 117 | 72 | 61.9% | 100.0% |
| Dep 1.5 | Nesine | 189 | 113 | 76 | 59.8% | 100.0% |
| En Çok Gol Yarı | Meta | 208 | 90 | 118 | 43.3% | 100.0% |
| En Çok Gol Yarı | Temel motor | 208 | 90 | 118 | 43.3% | 100.0% |
| En Çok Gol Yarı | Nesine | 208 | 90 | 118 | 43.3% | 100.0% |
| Ev 1.5 | Meta | 224 | 145 | 79 | 64.7% | 100.0% |
| Ev 1.5 | Temel motor | 224 | 145 | 79 | 64.7% | 100.0% |
| Ev 1.5 | Nesine | 224 | 144 | 80 | 64.3% | 100.0% |
| Gol Aralığı | Meta | 214 | 89 | 125 | 41.6% | 100.0% |
| Gol Aralığı | Temel motor | 214 | 89 | 125 | 41.6% | 100.0% |
| Gol Aralığı | Nesine | 214 | 89 | 125 | 41.6% | 100.0% |
| Hnd(+1) | Meta | 150 | 94 | 56 | 62.7% | 100.0% |
| Hnd(+1) | Temel motor | 150 | 94 | 56 | 62.7% | 100.0% |
| Hnd(+1) | Nesine | 150 | 95 | 55 | 63.3% | 100.0% |
| Hnd(-1) | Meta | 202 | 107 | 95 | 53.0% | 100.0% |
| Hnd(-1) | Temel motor | 202 | 107 | 95 | 53.0% | 100.0% |
| Hnd(-1) | Nesine | 202 | 109 | 93 | 54.0% | 100.0% |
| KG | Meta | 269 | 160 | 109 | 59.5% | 100.0% |
| KG | Temel motor | 269 | 160 | 109 | 59.5% | 100.0% |
| KG | Nesine | 269 | 152 | 117 | 56.5% | 100.0% |
| KG | İlk Motor | 134 | 77 | 57 | 57.5% | 100.0% |
| KG | Temel motor (aynı maçlar) | 134 | 81 | 53 | 60.4% | 100.0% |
| MS | Meta | 269 | 132 | 137 | 49.1% | 100.0% |
| MS | Temel motor | 269 | 133 | 136 | 49.4% | 100.0% |
| MS | Nesine | 269 | 133 | 136 | 49.4% | 100.0% |
| MS | İlk Motor | 130 | 72 | 58 | 55.4% | 100.0% |
| MS | Temel motor (aynı maçlar) | 130 | 67 | 63 | 51.5% | 100.0% |
| MS | Pro | 52 | 30 | 22 | 57.7% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 52 | 31 | 21 | 59.6% | 100.0% |
| MS & 2.5 | Meta | 174 | 57 | 117 | 32.8% | 100.0% |
| MS & 2.5 | Temel motor | 174 | 57 | 117 | 32.8% | 100.0% |
| MS & 2.5 | Nesine | 174 | 58 | 116 | 33.3% | 100.0% |
| MS & 2.5 | İlk Motor | 120 | 39 | 81 | 32.5% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 120 | 40 | 80 | 33.3% | 100.0% |
| MS & KG | Meta | 213 | 60 | 153 | 28.2% | 100.0% |
| MS & KG | Temel motor | 213 | 60 | 153 | 28.2% | 100.0% |
| MS & KG | Nesine | 213 | 54 | 159 | 25.4% | 100.0% |
| İY | Meta | 135 | 60 | 75 | 44.4% | 100.0% |
| İY | Temel motor | 135 | 60 | 75 | 44.4% | 100.0% |
| İY | Nesine | 135 | 61 | 74 | 45.2% | 100.0% |
| İY | İlk Motor | 105 | 50 | 55 | 47.6% | 100.0% |
| İY | Temel motor (aynı maçlar) | 105 | 50 | 55 | 47.6% | 100.0% |
| İY 1.5 | Meta | 231 | 141 | 90 | 61.0% | 100.0% |
| İY 1.5 | Temel motor | 231 | 141 | 90 | 61.0% | 100.0% |
| İY 1.5 | Nesine | 231 | 142 | 89 | 61.5% | 100.0% |
| İY 1.5 | İlk Motor | 125 | 70 | 55 | 56.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 125 | 71 | 54 | 56.8% | 100.0% |
| İY KG | Meta | 144 | 113 | 31 | 78.5% | 100.0% |
| İY KG | Temel motor | 144 | 113 | 31 | 78.5% | 100.0% |
| İY KG | Nesine | 144 | 113 | 31 | 78.5% | 100.0% |
| İY KG | İlk Motor | 83 | 64 | 19 | 77.1% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 83 | 64 | 19 | 77.1% | 100.0% |
| İY/MS | Meta | 135 | 38 | 97 | 28.1% | 100.0% |
| İY/MS | Temel motor | 135 | 38 | 97 | 28.1% | 100.0% |
| İY/MS | Nesine | 135 | 38 | 97 | 28.1% | 100.0% |
| İY/MS | İlk Motor | 105 | 30 | 75 | 28.6% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 105 | 31 | 74 | 29.5% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
