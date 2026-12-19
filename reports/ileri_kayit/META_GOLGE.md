# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5369 tekil maç-pazar kaydı · 3857 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 51 | meta | 0.5225 | 0.3406 | 0.0726 | — |
| 1.5 | deneysel | Hayır | 51 | motor | 0.5221 | 0.3403 | 0.0559 | — |
| 1.5 | deneysel | Hayır | 51 | nesine | 0.5313 | 0.3460 | 0.1478 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 238 | meta | 0.6954 | 0.5016 | 0.0489 | — |
| 2.5 | deneysel | Hayır | 238 | motor | 0.6954 | 0.5016 | 0.0490 | — |
| 2.5 | deneysel | Hayır | 238 | nesine | 0.7114 | 0.5141 | 0.0916 | — |
| 2.5 & KG | deneysel | Hayır | 131 | meta | 1.2516 | 0.6762 | 0.0394 | — |
| 2.5 & KG | deneysel | Hayır | 131 | motor | 1.2524 | 0.6763 | 0.0462 | — |
| 2.5 & KG | deneysel | Hayır | 131 | nesine | 1.2786 | 0.6857 | 0.0874 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 188 | meta | 1.0630 | 0.6412 | 0.0656 | — |
| 2Y | deneysel | Hayır | 188 | motor | 1.0633 | 0.6413 | 0.0598 | — |
| 2Y | deneysel | Hayır | 188 | nesine | 1.0732 | 0.6442 | 0.0432 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 159 | meta | 0.5577 | 0.3709 | 0.0444 | — |
| 2Y KG | deneysel | Hayır | 159 | motor | 0.5578 | 0.3710 | 0.0449 | — |
| 2Y KG | deneysel | Hayır | 159 | nesine | 0.5603 | 0.3714 | 0.0523 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 124 | meta | 0.6902 | 0.4966 | 0.1040 | — |
| 3.5 | deneysel | Hayır | 124 | motor | 0.6899 | 0.4963 | 0.1034 | — |
| 3.5 | deneysel | Hayır | 124 | nesine | 0.7190 | 0.5194 | 0.1510 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 73 | meta | 0.6461 | 0.4509 | 0.1222 | — |
| 4.5 | yetersiz_ornek | Hayır | 73 | motor | 0.6461 | 0.4509 | 0.1222 | — |
| 4.5 | yetersiz_ornek | Hayır | 73 | nesine | 0.7194 | 0.4913 | 0.1906 | — |
| Dep 1.5 | deneysel | Hayır | 116 | meta | 0.6459 | 0.4549 | 0.0518 | — |
| Dep 1.5 | deneysel | Hayır | 116 | motor | 0.6458 | 0.4549 | 0.0621 | — |
| Dep 1.5 | deneysel | Hayır | 116 | nesine | 0.6514 | 0.4608 | 0.0845 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 127 | meta | 1.0787 | 0.6512 | 0.0073 | — |
| En Çok Gol Yarı | deneysel | Hayır | 127 | motor | 1.0788 | 0.6512 | 0.0071 | — |
| En Çok Gol Yarı | deneysel | Hayır | 127 | nesine | 1.0838 | 0.6536 | 0.0208 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 156 | meta | 0.6526 | 0.4614 | 0.1172 | — |
| Ev 1.5 | deneysel | Hayır | 156 | motor | 0.6526 | 0.4614 | 0.1171 | — |
| Ev 1.5 | deneysel | Hayır | 156 | nesine | 0.6498 | 0.4601 | 0.0515 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 131 | meta | 1.2475 | 0.6918 | 0.0724 | — |
| Gol Aralığı | deneysel | Hayır | 131 | motor | 1.2478 | 0.6919 | 0.0735 | — |
| Gol Aralığı | deneysel | Hayır | 131 | nesine | 1.2571 | 0.6970 | 0.1090 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 89 | meta | 0.8771 | 0.5087 | 0.0460 | — |
| Hnd(+1) | deneysel | Hayır | 89 | motor | 0.8773 | 0.5088 | 0.0465 | — |
| Hnd(+1) | deneysel | Hayır | 89 | nesine | 0.8960 | 0.5191 | 0.0998 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 115 | meta | 1.0345 | 0.6196 | 0.0586 | — |
| Hnd(-1) | deneysel | Hayır | 115 | motor | 1.0348 | 0.6197 | 0.0585 | — |
| Hnd(-1) | deneysel | Hayır | 115 | nesine | 1.0725 | 0.6370 | 0.0900 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 178 | meta | 0.6777 | 0.4847 | 0.0313 | — |
| KG | deneysel | Hayır | 178 | motor | 0.6777 | 0.4847 | 0.0347 | — |
| KG | deneysel | Hayır | 178 | nesine | 0.6863 | 0.4923 | 0.0500 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 205 | meta | 1.0174 | 0.6145 | 0.0542 | — |
| MS | deneysel | Hayır | 205 | motor | 1.0173 | 0.6145 | 0.0547 | — |
| MS | deneysel | Hayır | 205 | nesine | 1.0369 | 0.6265 | 0.0981 | — |
| MS | deneysel | Evet | 48 | meta | 0.9689 | 0.5758 | 0.1026 | — |
| MS | deneysel | Evet | 48 | motor | 0.9701 | 0.5771 | 0.1640 | — |
| MS | deneysel | Evet | 48 | nesine | 0.9583 | 0.5701 | 0.1308 | — |
| MS | deneysel | Evet | 48 | pro | 0.9766 | 0.5813 | 0.1209 | — |
| MS & 2.5 | deneysel | Hayır | 74 | meta | 1.6067 | 0.7586 | 0.1314 | — |
| MS & 2.5 | deneysel | Hayır | 74 | motor | 1.6064 | 0.7584 | 0.1309 | — |
| MS & 2.5 | deneysel | Hayır | 74 | nesine | 1.6071 | 0.7557 | 0.0916 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 131 | meta | 1.6190 | 0.7832 | 0.0198 | — |
| MS & KG | deneysel | Hayır | 131 | motor | 1.6184 | 0.7831 | 0.0205 | — |
| MS & KG | deneysel | Hayır | 131 | nesine | 1.6277 | 0.7866 | 0.0497 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 122 | meta | 1.0316 | 0.6263 | 0.0347 | — |
| İY | deneysel | Hayır | 122 | motor | 1.0314 | 0.6262 | 0.0315 | — |
| İY | deneysel | Hayır | 122 | nesine | 1.0299 | 0.6263 | 0.0576 | — |
| İY 1.5 | deneysel | Hayır | 162 | meta | 0.6783 | 0.4849 | 0.0436 | — |
| İY 1.5 | deneysel | Hayır | 162 | motor | 0.6782 | 0.4849 | 0.0484 | — |
| İY 1.5 | deneysel | Hayır | 162 | nesine | 0.6930 | 0.4970 | 0.0535 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 53 | meta | 0.5845 | 0.3939 | 0.0314 | — |
| İY KG | deneysel | Hayır | 53 | motor | 0.5842 | 0.3938 | 0.0301 | — |
| İY KG | deneysel | Hayır | 53 | nesine | 0.6643 | 0.4334 | 0.1527 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 122 | meta | 1.9766 | 0.8341 | 0.0636 | — |
| İY/MS | deneysel | Hayır | 122 | motor | 1.9765 | 0.8340 | 0.0634 | — |
| İY/MS | deneysel | Hayır | 122 | nesine | 1.9906 | 0.8385 | 0.0623 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 67 | 0.6605 | 0.6106 | 0.4512 | 0.4184 |
| 2.5 | 121 | 0.7282 | 0.6790 | 0.5275 | 0.4851 |
| 2.5 & KG | 119 | 1.2547 | 1.1915 | 0.6813 | 0.6501 |
| 2Y | 121 | 1.0369 | 1.0390 | 0.6330 | 0.6316 |
| 2Y KG | 106 | 0.5905 | 0.5794 | 0.3998 | 0.3906 |
| 3.5 | 113 | 0.7115 | 0.6743 | 0.5066 | 0.4817 |
| 4.5 | 41 | 0.7809 | 0.7285 | 0.5481 | 0.5238 |
| KG | 122 | 0.6914 | 0.6656 | 0.4967 | 0.4729 |
| MS | 117 | 0.9909 | 0.9788 | 0.5960 | 0.5872 |
| MS & 2.5 | 108 | 1.6125 | 1.5769 | 0.7667 | 0.7575 |
| İY | 93 | 1.0374 | 1.0355 | 0.6280 | 0.6273 |
| İY 1.5 | 113 | 0.6989 | 0.6762 | 0.5012 | 0.4835 |
| İY KG | 74 | 0.5576 | 0.5493 | 0.3689 | 0.3619 |
| İY/MS | 93 | 1.9298 | 1.9238 | 0.8207 | 0.8180 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 67/109 | 46/67 | 47/67 | 47/67 | 0.6605 / 0.6106 / 0.6698 | 0.4512 / 0.4184 / 0.4520 |
| 2.5 | 121/238 | 65/121 | 74/121 | 74/121 | 0.7282 / 0.6790 / 0.6868 | 0.5275 / 0.4851 / 0.4901 |
| 2.5 & KG | 119/198 | 53/119 | 57/119 | 56/119 | 1.2547 / 1.1915 / 1.2013 | 0.6813 / 0.6501 / 0.6518 |
| 2Y | 121/259 | 57/121 | 54/121 | 55/121 | 1.0369 / 1.0390 / 1.0393 | 0.6330 / 0.6316 / 0.6322 |
| 2Y KG | 106/213 | 78/106 | 78/106 | 78/106 | 0.5905 / 0.5794 / 0.5898 | 0.3998 / 0.3906 / 0.3960 |
| 3.5 | 113/196 | 68/113 | 65/113 | 65/113 | 0.7115 / 0.6743 / 0.6924 | 0.5066 / 0.4817 / 0.4967 |
| 4.5 | 41/73 | 25/41 | 25/41 | 25/41 | 0.7809 / 0.7285 / 0.8646 | 0.5481 / 0.5238 / 0.5973 |
| Dep 1.5 | 0/178 | — | — | — | — | — |
| En Çok Gol Yarı | 0/193 | — | — | — | — | — |
| Ev 1.5 | 0/210 | — | — | — | — | — |
| Gol Aralığı | 0/199 | — | — | — | — | — |
| Hnd(+1) | 0/142 | — | — | — | — | — |
| Hnd(-1) | 0/188 | — | — | — | — | — |
| KG | 122/254 | 70/122 | 74/122 | 73/122 | 0.6914 / 0.6656 / 0.6653 | 0.4967 / 0.4729 / 0.4729 |
| MS | 117/253 | 66/117 | 62/117 | 62/117 | 0.9909 / 0.9788 / 0.9745 | 0.5960 / 0.5872 / 0.5865 |
| MS & 2.5 | 108/160 | 37/108 | 38/108 | 39/108 | 1.6125 / 1.5769 / 1.5742 | 0.7667 / 0.7575 / 0.7573 |
| MS & KG | 0/198 | — | — | — | — | — |
| İY | 93/122 | 44/93 | 45/93 | 44/93 | 1.0374 / 1.0355 / 1.0337 | 0.6280 / 0.6273 / 0.6265 |
| İY 1.5 | 113/217 | 63/113 | 64/113 | 65/113 | 0.6989 / 0.6762 / 0.6897 | 0.5012 / 0.4835 / 0.4952 |
| İY KG | 74/135 | 57/74 | 57/74 | 57/74 | 0.5576 / 0.5493 / 0.6065 | 0.3689 / 0.3619 / 0.3874 |
| İY/MS | 93/122 | 27/93 | 29/93 | 29/93 | 1.9298 / 1.9238 / 1.9325 | 0.8207 / 0.8180 / 0.8187 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 67 | 46/67 | 47/67 | 47/67 |
| 2.5 | 121 | 65/121 | 74/121 | 74/121 |
| 2.5 & KG | 119 | 53/119 | 57/119 | 56/119 |
| 2Y | 121 | 57/121 | 54/121 | 55/121 |
| 2Y KG | 106 | 78/106 | 78/106 | 78/106 |
| 3.5 | 113 | 68/113 | 65/113 | 65/113 |
| 4.5 | 41 | 25/41 | 25/41 | 25/41 |
| KG | 122 | 70/122 | 74/122 | 73/122 |
| MS | 117 | 66/117 | 62/117 | 62/117 |
| MS & 2.5 | 108 | 37/108 | 38/108 | 39/108 |
| İY | 93 | 44/93 | 45/93 | 44/93 |
| İY 1.5 | 113 | 63/113 | 64/113 | 65/113 |
| İY KG | 74 | 57/74 | 57/74 | 57/74 |
| İY/MS | 93 | 27/93 | 29/93 | 29/93 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 46 | 80.4% | 0.0520 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3657 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 3 | 0.0% | 0.5963 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 35 | 65.7% | 0.0611 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 13 | 69.2% | 0.0487 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 121 | 50.4% | 0.0849 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 69 | 59.4% | 0.0705 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 16 | 50.0% | 0.0726 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 61 | 47.5% | 0.0133 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 53 | 34.0% | 0.0723 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 7 | 42.9% | 0.3204 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0043 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 14 | 71.4% | 0.2306 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 40 | 55.0% | 0.0466 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 88 | 38.6% | 0.0411 |
| 2Y | deneysel | Hayır | 2.2–3 | 36 | 30.6% | 0.0595 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 140 | 77.1% | 0.0513 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 10 | 60.0% | 0.0581 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 9 | 66.7% | 0.0514 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 56 | 60.7% | 0.1182 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 21 | 71.4% | 0.0519 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 33 | 42.4% | 0.1812 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 14 | 42.9% | 0.0985 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 60 | 66.7% | 0.1226 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 40 | 77.5% | 0.0687 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 18 | 61.1% | 0.0401 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 38 | 47.4% | 0.1138 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 20 | 65.0% | 0.1328 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 40 | 47.5% | 0.0145 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 87 | 43.7% | 0.0173 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 31 | 77.4% | 0.0622 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 18 | 55.6% | 0.0924 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 62 | 62.9% | 0.2203 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 45 | 60.0% | 0.0730 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 80 | 37.5% | 0.0933 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 49 | 40.8% | 0.0352 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 2 | 50.0% | 0.1445 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 39 | 74.4% | 0.0668 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 11 | 54.5% | 0.0802 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 18 | 61.1% | 0.1301 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 14 | 57.1% | 0.1027 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 7 | 42.9% | 0.3313 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 17 | 52.9% | 0.2462 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 12 | 75.0% | 0.1165 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 32 | 50.0% | 0.0678 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 36 | 44.4% | 0.0808 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 18 | 50.0% | 0.0967 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 12 | 58.3% | 0.1922 |
| KG | deneysel | Hayır | 1.25–1.3 | 16 | 62.5% | 0.0050 |
| KG | deneysel | Hayır | 1.3–1.5 | 94 | 56.4% | 0.0340 |
| KG | deneysel | Hayır | 1.5–1.8 | 56 | 64.3% | 0.1140 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 26 | 69.2% | 0.0525 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 42 | 54.8% | 0.0414 |
| MS | deneysel | Hayır | 1.5–1.8 | 58 | 46.6% | 0.1127 |
| MS | deneysel | Hayır | 1.8–2.2 | 61 | 36.1% | 0.0574 |
| MS | deneysel | Hayır | 2.2–3 | 9 | 22.2% | 0.1405 |
| MS | deneysel | Evet | 1–1.25 | 4 | 75.0% | 0.0786 |
| MS | deneysel | Evet | 1.25–1.3 | 2 | 100.0% | 0.3474 |
| MS | deneysel | Evet | 1.3–1.5 | 3 | 66.7% | 0.5035 |
| MS | deneysel | Evet | 1.5–1.8 | 16 | 56.2% | 0.1008 |
| MS | deneysel | Evet | 1.8–2.2 | 20 | 55.0% | 0.1384 |
| MS | deneysel | Evet | 2.2–3 | 3 | 33.3% | 0.0349 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4453 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1221 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 15 | 53.3% | 0.1246 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 35 | 34.3% | 0.2030 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 18 | 27.8% | 0.0373 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5533 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 4 | 75.0% | 0.2587 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 11 | 27.3% | 0.1211 |
| MS & KG | deneysel | Hayır | 2.2–3 | 57 | 28.1% | 0.0559 |
| MS & KG | deneysel | Hayır | 3–5 | 58 | 25.9% | 0.0281 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1036 |
| İY | deneysel | Hayır | 1.5–1.8 | 25 | 52.0% | 0.1120 |
| İY | deneysel | Hayır | 1.8–2.2 | 86 | 41.9% | 0.0061 |
| İY | deneysel | Hayır | 2.2–3 | 8 | 50.0% | 0.1248 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 34 | 58.8% | 0.0984 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 23 | 52.2% | 0.1339 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 84 | 61.9% | 0.0164 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 21 | 61.9% | 0.0957 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 53 | 73.6% | 0.0314 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 13 | 46.2% | 0.2306 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 21 | 33.3% | 0.0558 |
| İY/MS | deneysel | Hayır | 2.2–3 | 54 | 24.1% | 0.0585 |
| İY/MS | deneysel | Hayır | 3–5 | 33 | 27.3% | 0.0414 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 109 | 78 | 31 | 71.6% | 100.0% |
| 1.5 | Temel motor | 109 | 78 | 31 | 71.6% | 100.0% |
| 1.5 | Nesine | 109 | 78 | 31 | 71.6% | 100.0% |
| 1.5 | İlk Motor | 67 | 46 | 21 | 68.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 67 | 47 | 20 | 70.1% | 100.0% |
| 2.5 | Meta | 238 | 134 | 104 | 56.3% | 100.0% |
| 2.5 | Temel motor | 238 | 134 | 104 | 56.3% | 100.0% |
| 2.5 | Nesine | 238 | 133 | 105 | 55.9% | 100.0% |
| 2.5 | İlk Motor | 121 | 65 | 56 | 53.7% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 121 | 74 | 47 | 61.2% | 100.0% |
| 2.5 & KG | Meta | 198 | 81 | 117 | 40.9% | 100.0% |
| 2.5 & KG | Temel motor | 198 | 81 | 117 | 40.9% | 100.0% |
| 2.5 & KG | Nesine | 198 | 80 | 118 | 40.4% | 100.0% |
| 2.5 & KG | İlk Motor | 119 | 53 | 66 | 44.5% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 119 | 57 | 62 | 47.9% | 100.0% |
| 2Y | Meta | 259 | 114 | 145 | 44.0% | 100.0% |
| 2Y | Temel motor | 259 | 114 | 145 | 44.0% | 100.0% |
| 2Y | Nesine | 259 | 117 | 142 | 45.2% | 100.0% |
| 2Y | İlk Motor | 121 | 57 | 64 | 47.1% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 121 | 54 | 67 | 44.6% | 100.0% |
| 2Y KG | Meta | 213 | 162 | 51 | 76.1% | 100.0% |
| 2Y KG | Temel motor | 213 | 162 | 51 | 76.1% | 100.0% |
| 2Y KG | Nesine | 213 | 162 | 51 | 76.1% | 100.0% |
| 2Y KG | İlk Motor | 106 | 78 | 28 | 73.6% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 106 | 78 | 28 | 73.6% | 100.0% |
| 3.5 | Meta | 196 | 123 | 73 | 62.8% | 100.0% |
| 3.5 | Temel motor | 196 | 123 | 73 | 62.8% | 100.0% |
| 3.5 | Nesine | 196 | 123 | 73 | 62.8% | 100.0% |
| 3.5 | İlk Motor | 113 | 68 | 45 | 60.2% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 113 | 65 | 48 | 57.5% | 100.0% |
| 4.5 | Meta | 73 | 49 | 24 | 67.1% | 100.0% |
| 4.5 | Temel motor | 73 | 49 | 24 | 67.1% | 100.0% |
| 4.5 | Nesine | 73 | 49 | 24 | 67.1% | 100.0% |
| 4.5 | İlk Motor | 41 | 25 | 16 | 61.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 41 | 25 | 16 | 61.0% | 100.0% |
| Dep 1.5 | Meta | 178 | 112 | 66 | 62.9% | 100.0% |
| Dep 1.5 | Temel motor | 178 | 112 | 66 | 62.9% | 100.0% |
| Dep 1.5 | Nesine | 178 | 108 | 70 | 60.7% | 100.0% |
| En Çok Gol Yarı | Meta | 193 | 86 | 107 | 44.6% | 100.0% |
| En Çok Gol Yarı | Temel motor | 193 | 86 | 107 | 44.6% | 100.0% |
| En Çok Gol Yarı | Nesine | 193 | 86 | 107 | 44.6% | 100.0% |
| Ev 1.5 | Meta | 210 | 138 | 72 | 65.7% | 100.0% |
| Ev 1.5 | Temel motor | 210 | 138 | 72 | 65.7% | 100.0% |
| Ev 1.5 | Nesine | 210 | 136 | 74 | 64.8% | 100.0% |
| Gol Aralığı | Meta | 199 | 80 | 119 | 40.2% | 100.0% |
| Gol Aralığı | Temel motor | 199 | 80 | 119 | 40.2% | 100.0% |
| Gol Aralığı | Nesine | 199 | 80 | 119 | 40.2% | 100.0% |
| Hnd(+1) | Meta | 142 | 90 | 52 | 63.4% | 100.0% |
| Hnd(+1) | Temel motor | 142 | 90 | 52 | 63.4% | 100.0% |
| Hnd(+1) | Nesine | 142 | 91 | 51 | 64.1% | 100.0% |
| Hnd(-1) | Meta | 188 | 100 | 88 | 53.2% | 100.0% |
| Hnd(-1) | Temel motor | 188 | 100 | 88 | 53.2% | 100.0% |
| Hnd(-1) | Nesine | 188 | 102 | 86 | 54.3% | 100.0% |
| KG | Meta | 254 | 152 | 102 | 59.8% | 100.0% |
| KG | Temel motor | 254 | 152 | 102 | 59.8% | 100.0% |
| KG | Nesine | 254 | 145 | 109 | 57.1% | 100.0% |
| KG | İlk Motor | 122 | 70 | 52 | 57.4% | 100.0% |
| KG | Temel motor (aynı maçlar) | 122 | 74 | 48 | 60.7% | 100.0% |
| MS | Meta | 253 | 125 | 128 | 49.4% | 100.0% |
| MS | Temel motor | 253 | 126 | 127 | 49.8% | 100.0% |
| MS | Nesine | 253 | 126 | 127 | 49.8% | 100.0% |
| MS | İlk Motor | 117 | 66 | 51 | 56.4% | 100.0% |
| MS | Temel motor (aynı maçlar) | 117 | 62 | 55 | 53.0% | 100.0% |
| MS | Pro | 48 | 28 | 20 | 58.3% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 48 | 29 | 19 | 60.4% | 100.0% |
| MS & 2.5 | Meta | 160 | 54 | 106 | 33.8% | 100.0% |
| MS & 2.5 | Temel motor | 160 | 54 | 106 | 33.8% | 100.0% |
| MS & 2.5 | Nesine | 160 | 55 | 105 | 34.4% | 100.0% |
| MS & 2.5 | İlk Motor | 108 | 37 | 71 | 34.3% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 108 | 38 | 70 | 35.2% | 100.0% |
| MS & KG | Meta | 198 | 59 | 139 | 29.8% | 100.0% |
| MS & KG | Temel motor | 198 | 59 | 139 | 29.8% | 100.0% |
| MS & KG | Nesine | 198 | 52 | 146 | 26.3% | 100.0% |
| İY | Meta | 122 | 55 | 67 | 45.1% | 100.0% |
| İY | Temel motor | 122 | 55 | 67 | 45.1% | 100.0% |
| İY | Nesine | 122 | 55 | 67 | 45.1% | 100.0% |
| İY | İlk Motor | 93 | 44 | 49 | 47.3% | 100.0% |
| İY | Temel motor (aynı maçlar) | 93 | 45 | 48 | 48.4% | 100.0% |
| İY 1.5 | Meta | 217 | 134 | 83 | 61.8% | 100.0% |
| İY 1.5 | Temel motor | 217 | 134 | 83 | 61.8% | 100.0% |
| İY 1.5 | Nesine | 217 | 135 | 82 | 62.2% | 100.0% |
| İY 1.5 | İlk Motor | 113 | 63 | 50 | 55.8% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 113 | 64 | 49 | 56.6% | 100.0% |
| İY KG | Meta | 135 | 106 | 29 | 78.5% | 100.0% |
| İY KG | Temel motor | 135 | 106 | 29 | 78.5% | 100.0% |
| İY KG | Nesine | 135 | 106 | 29 | 78.5% | 100.0% |
| İY KG | İlk Motor | 74 | 57 | 17 | 77.0% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 74 | 57 | 17 | 77.0% | 100.0% |
| İY/MS | Meta | 122 | 35 | 87 | 28.7% | 100.0% |
| İY/MS | Temel motor | 122 | 35 | 87 | 28.7% | 100.0% |
| İY/MS | Nesine | 122 | 35 | 87 | 28.7% | 100.0% |
| İY/MS | İlk Motor | 93 | 27 | 66 | 29.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 93 | 29 | 64 | 31.2% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
