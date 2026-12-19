# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5149 tekil maç-pazar kaydı · 2223 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 57 | meta | 0.6287 | 0.4336 | 0.0749 | — |
| 1.5 | yetersiz_ornek | Hayır | 57 | motor | 0.6287 | 0.4336 | 0.0749 | — |
| 1.5 | yetersiz_ornek | Hayır | 57 | nesine | 0.6848 | 0.4622 | 0.1189 | — |
| 2.5 | deneysel | Hayır | 145 | meta | 0.7050 | 0.5110 | 0.0623 | — |
| 2.5 | deneysel | Hayır | 145 | motor | 0.7050 | 0.5110 | 0.0622 | — |
| 2.5 | deneysel | Hayır | 145 | nesine | 0.7235 | 0.5254 | 0.1093 | — |
| 2.5 & KG | deneysel | Hayır | 42 | meta | 1.2550 | 0.6904 | 0.1025 | — |
| 2.5 & KG | deneysel | Hayır | 42 | motor | 1.2551 | 0.6904 | 0.1030 | — |
| 2.5 & KG | deneysel | Hayır | 42 | nesine | 1.2829 | 0.7037 | 0.1648 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 87 | meta | 1.0275 | 0.6196 | 0.1511 | — |
| 2Y | deneysel | Hayır | 87 | motor | 1.0276 | 0.6197 | 0.1374 | — |
| 2Y | deneysel | Hayır | 87 | nesine | 1.0358 | 0.6207 | 0.0950 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 73 | meta | 0.5522 | 0.3653 | 0.0571 | — |
| 2Y KG | deneysel | Hayır | 73 | motor | 0.5523 | 0.3654 | 0.0575 | — |
| 2Y KG | deneysel | Hayır | 73 | nesine | 0.5555 | 0.3643 | 0.0832 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 40 | meta | 0.6570 | 0.4640 | 0.0872 | — |
| 3.5 | deneysel | Hayır | 40 | motor | 0.6569 | 0.4640 | 0.1022 | — |
| 3.5 | deneysel | Hayır | 40 | nesine | 0.6675 | 0.4700 | 0.1269 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 50 | meta | 0.6046 | 0.4146 | 0.1088 | — |
| 4.5 | yetersiz_ornek | Hayır | 50 | motor | 0.6046 | 0.4146 | 0.1088 | — |
| 4.5 | yetersiz_ornek | Hayır | 50 | nesine | 0.6414 | 0.4360 | 0.1630 | — |
| Dep 1.5 | deneysel | Hayır | 37 | meta | 0.6027 | 0.4133 | 0.1021 | — |
| Dep 1.5 | deneysel | Hayır | 37 | motor | 0.6026 | 0.4132 | 0.1018 | — |
| Dep 1.5 | deneysel | Hayır | 37 | nesine | 0.5833 | 0.3980 | 0.0811 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 41 | meta | 1.1012 | 0.6668 | 0.0641 | — |
| En Çok Gol Yarı | deneysel | Hayır | 41 | motor | 1.1012 | 0.6668 | 0.0639 | — |
| En Çok Gol Yarı | deneysel | Hayır | 41 | nesine | 1.1114 | 0.6725 | 0.0548 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 69 | meta | 0.6194 | 0.4306 | 0.1941 | — |
| Ev 1.5 | deneysel | Hayır | 69 | motor | 0.6195 | 0.4307 | 0.1941 | — |
| Ev 1.5 | deneysel | Hayır | 69 | nesine | 0.6017 | 0.4180 | 0.0783 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 42 | meta | 1.2742 | 0.6798 | 0.0298 | — |
| Gol Aralığı | deneysel | Hayır | 42 | motor | 1.2759 | 0.6800 | 0.0283 | — |
| Gol Aralığı | deneysel | Hayır | 42 | nesine | 1.2867 | 0.6787 | 0.0709 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 28 | meta | 0.8029 | 0.4529 | 0.2051 | — |
| Hnd(+1) | deneysel | Hayır | 28 | motor | 0.8038 | 0.4535 | 0.2056 | — |
| Hnd(+1) | deneysel | Hayır | 28 | nesine | 0.7832 | 0.4389 | 0.2561 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 37 | meta | 1.0566 | 0.6416 | 0.1312 | — |
| Hnd(-1) | deneysel | Hayır | 37 | motor | 1.0564 | 0.6415 | 0.1311 | — |
| Hnd(-1) | deneysel | Hayır | 37 | nesine | 1.0924 | 0.6657 | 0.2184 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 84 | meta | 0.6879 | 0.4948 | 0.0725 | — |
| KG | deneysel | Hayır | 84 | motor | 0.6879 | 0.4949 | 0.0796 | — |
| KG | deneysel | Hayır | 84 | nesine | 0.7030 | 0.5086 | 0.0668 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 144 | meta | 0.9939 | 0.6024 | 0.0671 | — |
| MS | deneysel | Hayır | 144 | motor | 0.9935 | 0.6022 | 0.0712 | — |
| MS | deneysel | Hayır | 144 | nesine | 1.0063 | 0.6127 | 0.1203 | — |
| MS | deneysel | Evet | 10 | meta | 0.9830 | 0.5868 | 0.1879 | — |
| MS | deneysel | Evet | 10 | motor | 0.9820 | 0.5883 | 0.2968 | — |
| MS | deneysel | Evet | 10 | nesine | 0.9801 | 0.5860 | 0.3084 | — |
| MS | deneysel | Evet | 10 | pro | 0.9971 | 0.5959 | 0.1380 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 84 | meta | 1.6119 | 0.7771 | 0.1507 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 84 | motor | 1.6119 | 0.7771 | 0.1507 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 84 | nesine | 1.6302 | 0.7866 | 0.1390 | — |
| MS & KG | deneysel | Hayır | 42 | meta | 1.6132 | 0.7840 | 0.0615 | — |
| MS & KG | deneysel | Hayır | 42 | motor | 1.6126 | 0.7839 | 0.0761 | — |
| MS & KG | deneysel | Hayır | 42 | nesine | 1.6217 | 0.7883 | 0.0825 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 60 | meta | 1.0263 | 0.6243 | 0.0467 | — |
| İY | deneysel | Hayır | 60 | motor | 1.0261 | 0.6243 | 0.0467 | — |
| İY | deneysel | Hayır | 60 | nesine | 1.0268 | 0.6279 | 0.0901 | — |
| İY 1.5 | deneysel | Hayır | 73 | meta | 0.6514 | 0.4593 | 0.0464 | — |
| İY 1.5 | deneysel | Hayır | 73 | motor | 0.6514 | 0.4593 | 0.0573 | — |
| İY 1.5 | deneysel | Hayır | 73 | nesine | 0.6501 | 0.4582 | 0.0769 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 80 | meta | 0.4875 | 0.3080 | 0.0534 | — |
| İY KG | yetersiz_ornek | Hayır | 80 | motor | 0.4875 | 0.3080 | 0.0534 | — |
| İY KG | yetersiz_ornek | Hayır | 80 | nesine | 0.5051 | 0.3135 | 0.0669 | — |
| İY/MS | deneysel | Hayır | 60 | meta | 1.9317 | 0.8159 | 0.0670 | — |
| İY/MS | deneysel | Hayır | 60 | motor | 1.9316 | 0.8158 | 0.0666 | — |
| İY/MS | deneysel | Hayır | 60 | nesine | 1.9399 | 0.8197 | 0.0511 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 26 | 0.7082 | 0.6691 | 0.4776 | 0.4690 |
| 2.5 | 56 | 0.7282 | 0.6882 | 0.5278 | 0.4937 |
| 2.5 & KG | 54 | 1.2057 | 1.1508 | 0.6648 | 0.6418 |
| 2Y | 56 | 1.0435 | 1.0262 | 0.6415 | 0.6252 |
| 2Y KG | 45 | 0.5895 | 0.5699 | 0.3947 | 0.3812 |
| 3.5 | 50 | 0.6735 | 0.6365 | 0.4753 | 0.4453 |
| 4.5 | 25 | 0.6384 | 0.6357 | 0.4318 | 0.4423 |
| KG | 57 | 0.6784 | 0.6685 | 0.4849 | 0.4758 |
| MS | 53 | 1.0334 | 0.9988 | 0.6293 | 0.6068 |
| MS & 2.5 | 46 | 1.6115 | 1.5734 | 0.7762 | 0.7672 |
| İY | 39 | 0.9782 | 1.0415 | 0.5903 | 0.6313 |
| İY 1.5 | 50 | 0.6434 | 0.6391 | 0.4505 | 0.4479 |
| İY KG | 35 | 0.4672 | 0.4616 | 0.2868 | 0.2812 |
| İY/MS | 39 | 1.8138 | 1.8393 | 0.7724 | 0.7900 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 26/57 | 18/26 | 17/26 | 17/26 | 0.7082 / 0.6691 / 0.7503 | 0.4776 / 0.4690 / 0.5125 |
| 2.5 | 56/145 | 31/56 | 34/56 | 34/56 | 0.7282 / 0.6882 / 0.6979 | 0.5278 / 0.4937 / 0.4996 |
| 2.5 & KG | 54/109 | 24/54 | 27/54 | 26/54 | 1.2057 / 1.1508 / 1.1490 | 0.6648 / 0.6418 / 0.6410 |
| 2Y | 56/158 | 25/56 | 24/56 | 24/56 | 1.0435 / 1.0262 / 1.0245 | 0.6415 / 0.6252 / 0.6252 |
| 2Y KG | 45/127 | 34/45 | 34/45 | 34/45 | 0.5895 / 0.5699 / 0.5688 | 0.3947 / 0.3812 / 0.3777 |
| 3.5 | 50/112 | 32/50 | 32/50 | 32/50 | 0.6735 / 0.6365 / 0.6315 | 0.4753 / 0.4453 / 0.4419 |
| 4.5 | 25/50 | 18/25 | 17/25 | 17/25 | 0.6384 / 0.6357 / 0.7045 | 0.4318 / 0.4423 / 0.4805 |
| Dep 1.5 | 0/99 | — | — | — | — | — |
| En Çok Gol Yarı | 0/107 | — | — | — | — | — |
| Ev 1.5 | 0/123 | — | — | — | — | — |
| Gol Aralığı | 0/110 | — | — | — | — | — |
| Hnd(+1) | 0/81 | — | — | — | — | — |
| Hnd(-1) | 0/110 | — | — | — | — | — |
| KG | 57/160 | 31/57 | 35/57 | 36/57 | 0.6784 / 0.6685 / 0.6660 | 0.4849 / 0.4758 / 0.4736 |
| MS | 53/154 | 29/53 | 26/53 | 26/53 | 1.0334 / 0.9988 / 1.0070 | 0.6293 / 0.6068 / 0.6153 |
| MS & 2.5 | 46/84 | 15/46 | 13/46 | 13/46 | 1.6115 / 1.5734 / 1.5772 | 0.7762 / 0.7672 / 0.7728 |
| MS & KG | 0/109 | — | — | — | — | — |
| İY | 39/60 | 19/39 | 20/39 | 18/39 | 0.9782 / 1.0415 / 1.0461 | 0.5903 / 0.6313 / 0.6364 |
| İY 1.5 | 50/128 | 31/50 | 31/50 | 32/50 | 0.6434 / 0.6391 / 0.6320 | 0.4505 / 0.4479 / 0.4423 |
| İY KG | 35/80 | 30/35 | 30/35 | 30/35 | 0.4672 / 0.4616 / 0.4653 | 0.2868 / 0.2812 / 0.2715 |
| İY/MS | 39/60 | 14/39 | 14/39 | 14/39 | 1.8138 / 1.8393 / 1.8405 | 0.7724 / 0.7900 / 0.7896 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 26 | 18/26 | 17/26 | 17/26 |
| 2.5 | 56 | 31/56 | 34/56 | 34/56 |
| 2.5 & KG | 54 | 24/54 | 27/54 | 26/54 |
| 2Y | 56 | 25/56 | 24/56 | 24/56 |
| 2Y KG | 45 | 34/45 | 34/45 | 34/45 |
| 3.5 | 50 | 32/50 | 32/50 | 32/50 |
| 4.5 | 25 | 18/25 | 17/25 | 17/25 |
| KG | 57 | 31/57 | 35/57 | 36/57 |
| MS | 53 | 29/53 | 26/53 | 26/53 |
| MS & 2.5 | 46 | 15/46 | 13/46 | 13/46 |
| İY | 39 | 19/39 | 20/39 | 18/39 |
| İY 1.5 | 50 | 31/50 | 31/50 | 32/50 |
| İY KG | 35 | 30/35 | 30/35 | 30/35 |
| İY/MS | 39 | 14/39 | 14/39 | 14/39 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 42 | 71.4% | 0.0640 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 26 | 65.4% | 0.0641 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 7 | 57.1% | 0.0740 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 78 | 50.0% | 0.0900 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 34 | 52.9% | 0.0052 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1842 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 16 | 43.8% | 0.0396 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 15 | 26.7% | 0.1471 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 6 | 50.0% | 0.2441 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 12 | 83.3% | 0.2711 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 18 | 50.0% | 0.2009 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 39 | 30.8% | 0.1078 |
| 2Y | deneysel | Hayır | 2.2–3 | 11 | 18.2% | 0.1815 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 61 | 77.0% | 0.0446 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1456 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1022 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 17 | 64.7% | 0.0842 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 8 | 87.5% | 0.2190 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 6 | 33.3% | 0.2534 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 9 | 44.4% | 0.0803 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 38 | 71.1% | 0.1111 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 12 | 91.7% | 0.2094 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 7 | 42.9% | 0.2222 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 13 | 76.9% | 0.1850 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.0828 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 15 | 46.7% | 0.0020 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 26 | 38.5% | 0.1022 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 13 | 92.3% | 0.1916 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 9 | 66.7% | 0.0236 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 25 | 60.0% | 0.2928 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 22 | 72.7% | 0.1982 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 24 | 45.8% | 0.0095 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 17 | 52.9% | 0.1076 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3499 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 12 | 75.0% | 0.2395 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3685 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 6 | 66.7% | 0.1081 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1334 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 2 | 0.0% | 0.4259 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 3 | 66.7% | 0.2035 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 5 | 60.0% | 0.0298 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 12 | 25.0% | 0.3110 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 12 | 58.3% | 0.1324 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 5 | 80.0% | 0.3899 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1470 |
| KG | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2272 |
| KG | deneysel | Hayır | 1.3–1.5 | 40 | 50.0% | 0.0835 |
| KG | deneysel | Hayır | 1.5–1.8 | 28 | 75.0% | 0.2209 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 24 | 75.0% | 0.0231 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 24 | 54.2% | 0.0675 |
| MS | deneysel | Hayır | 1.5–1.8 | 39 | 43.6% | 0.1136 |
| MS | deneysel | Hayır | 1.8–2.2 | 43 | 41.9% | 0.0282 |
| MS | deneysel | Hayır | 2.2–3 | 8 | 25.0% | 0.1140 |
| MS | deneysel | Evet | 1–1.25 | 1 | 0.0% | 0.6365 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 3 | 100.0% | 0.4800 |
| MS | deneysel | Evet | 1.8–2.2 | 5 | 20.0% | 0.2388 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 40 | 22.5% | 0.0963 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.5068 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 6 | 33.3% | 0.1527 |
| MS & KG | deneysel | Hayır | 2.2–3 | 18 | 27.8% | 0.1556 |
| MS & KG | deneysel | Hayır | 3–5 | 16 | 18.8% | 0.0397 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1036 |
| İY | deneysel | Hayır | 1.5–1.8 | 14 | 50.0% | 0.1122 |
| İY | deneysel | Hayır | 1.8–2.2 | 38 | 39.5% | 0.0147 |
| İY | deneysel | Hayır | 2.2–3 | 5 | 60.0% | 0.2264 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 13 | 61.5% | 0.1982 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 10 | 60.0% | 0.0523 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 36 | 69.4% | 0.0958 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 14 | 50.0% | 0.0208 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 78 | 82.1% | 0.0585 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 10 | 40.0% | 0.2624 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.0577 |
| İY/MS | deneysel | Hayır | 2.2–3 | 28 | 32.1% | 0.0804 |
| İY/MS | deneysel | Hayır | 3–5 | 12 | 25.0% | 0.1148 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 57 | 39 | 18 | 68.4% | 100.0% |
| 1.5 | Temel motor | 57 | 39 | 18 | 68.4% | 100.0% |
| 1.5 | Nesine | 57 | 39 | 18 | 68.4% | 100.0% |
| 1.5 | İlk Motor | 26 | 18 | 8 | 69.2% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 26 | 17 | 9 | 65.4% | 100.0% |
| 2.5 | Meta | 145 | 78 | 67 | 53.8% | 100.0% |
| 2.5 | Temel motor | 145 | 78 | 67 | 53.8% | 100.0% |
| 2.5 | Nesine | 145 | 77 | 68 | 53.1% | 100.0% |
| 2.5 | İlk Motor | 56 | 31 | 25 | 55.4% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 56 | 34 | 22 | 60.7% | 100.0% |
| 2.5 & KG | Meta | 109 | 41 | 68 | 37.6% | 100.0% |
| 2.5 & KG | Temel motor | 109 | 41 | 68 | 37.6% | 100.0% |
| 2.5 & KG | Nesine | 109 | 40 | 69 | 36.7% | 100.0% |
| 2.5 & KG | İlk Motor | 54 | 24 | 30 | 44.4% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 54 | 27 | 27 | 50.0% | 100.0% |
| 2Y | Meta | 158 | 69 | 89 | 43.7% | 100.0% |
| 2Y | Temel motor | 158 | 69 | 89 | 43.7% | 100.0% |
| 2Y | Nesine | 158 | 71 | 87 | 44.9% | 100.0% |
| 2Y | İlk Motor | 56 | 25 | 31 | 44.6% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 56 | 24 | 32 | 42.9% | 100.0% |
| 2Y KG | Meta | 127 | 98 | 29 | 77.2% | 100.0% |
| 2Y KG | Temel motor | 127 | 98 | 29 | 77.2% | 100.0% |
| 2Y KG | Nesine | 127 | 98 | 29 | 77.2% | 100.0% |
| 2Y KG | İlk Motor | 45 | 34 | 11 | 75.6% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 45 | 34 | 11 | 75.6% | 100.0% |
| 3.5 | Meta | 112 | 78 | 34 | 69.6% | 100.0% |
| 3.5 | Temel motor | 112 | 78 | 34 | 69.6% | 100.0% |
| 3.5 | Nesine | 112 | 78 | 34 | 69.6% | 100.0% |
| 3.5 | İlk Motor | 50 | 32 | 18 | 64.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 50 | 32 | 18 | 64.0% | 100.0% |
| 4.5 | Meta | 50 | 35 | 15 | 70.0% | 100.0% |
| 4.5 | Temel motor | 50 | 35 | 15 | 70.0% | 100.0% |
| 4.5 | Nesine | 50 | 35 | 15 | 70.0% | 100.0% |
| 4.5 | İlk Motor | 25 | 18 | 7 | 72.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 25 | 17 | 8 | 68.0% | 100.0% |
| Dep 1.5 | Meta | 99 | 66 | 33 | 66.7% | 100.0% |
| Dep 1.5 | Temel motor | 99 | 66 | 33 | 66.7% | 100.0% |
| Dep 1.5 | Nesine | 99 | 65 | 34 | 65.7% | 100.0% |
| En Çok Gol Yarı | Meta | 107 | 46 | 61 | 43.0% | 100.0% |
| En Çok Gol Yarı | Temel motor | 107 | 46 | 61 | 43.0% | 100.0% |
| En Çok Gol Yarı | Nesine | 107 | 46 | 61 | 43.0% | 100.0% |
| Ev 1.5 | Meta | 123 | 87 | 36 | 70.7% | 100.0% |
| Ev 1.5 | Temel motor | 123 | 87 | 36 | 70.7% | 100.0% |
| Ev 1.5 | Nesine | 123 | 85 | 38 | 69.1% | 100.0% |
| Gol Aralığı | Meta | 110 | 49 | 61 | 44.5% | 100.0% |
| Gol Aralığı | Temel motor | 110 | 49 | 61 | 44.5% | 100.0% |
| Gol Aralığı | Nesine | 110 | 49 | 61 | 44.5% | 100.0% |
| Hnd(+1) | Meta | 81 | 52 | 29 | 64.2% | 100.0% |
| Hnd(+1) | Temel motor | 81 | 52 | 29 | 64.2% | 100.0% |
| Hnd(+1) | Nesine | 81 | 53 | 28 | 65.4% | 100.0% |
| Hnd(-1) | Meta | 110 | 60 | 50 | 54.5% | 100.0% |
| Hnd(-1) | Temel motor | 110 | 60 | 50 | 54.5% | 100.0% |
| Hnd(-1) | Nesine | 110 | 61 | 49 | 55.5% | 100.0% |
| KG | Meta | 160 | 96 | 64 | 60.0% | 100.0% |
| KG | Temel motor | 160 | 96 | 64 | 60.0% | 100.0% |
| KG | Nesine | 160 | 92 | 68 | 57.5% | 100.0% |
| KG | İlk Motor | 57 | 31 | 26 | 54.4% | 100.0% |
| KG | Temel motor (aynı maçlar) | 57 | 35 | 22 | 61.4% | 100.0% |
| MS | Meta | 154 | 75 | 79 | 48.7% | 100.0% |
| MS | Temel motor | 154 | 75 | 79 | 48.7% | 100.0% |
| MS | Nesine | 154 | 75 | 79 | 48.7% | 100.0% |
| MS | İlk Motor | 53 | 29 | 24 | 54.7% | 100.0% |
| MS | Temel motor (aynı maçlar) | 53 | 26 | 27 | 49.1% | 100.0% |
| MS | Pro | 10 | 6 | 4 | 60.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 10 | 5 | 5 | 50.0% | 100.0% |
| MS & 2.5 | Meta | 84 | 25 | 59 | 29.8% | 100.0% |
| MS & 2.5 | Temel motor | 84 | 25 | 59 | 29.8% | 100.0% |
| MS & 2.5 | Nesine | 84 | 25 | 59 | 29.8% | 100.0% |
| MS & 2.5 | İlk Motor | 46 | 15 | 31 | 32.6% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 46 | 13 | 33 | 28.3% | 100.0% |
| MS & KG | Meta | 109 | 33 | 76 | 30.3% | 100.0% |
| MS & KG | Temel motor | 109 | 33 | 76 | 30.3% | 100.0% |
| MS & KG | Nesine | 109 | 27 | 82 | 24.8% | 100.0% |
| İY | Meta | 60 | 27 | 33 | 45.0% | 100.0% |
| İY | Temel motor | 60 | 27 | 33 | 45.0% | 100.0% |
| İY | Nesine | 60 | 26 | 34 | 43.3% | 100.0% |
| İY | İlk Motor | 39 | 19 | 20 | 48.7% | 100.0% |
| İY | Temel motor (aynı maçlar) | 39 | 20 | 19 | 51.3% | 100.0% |
| İY 1.5 | Meta | 128 | 83 | 45 | 64.8% | 100.0% |
| İY 1.5 | Temel motor | 128 | 83 | 45 | 64.8% | 100.0% |
| İY 1.5 | Nesine | 128 | 84 | 44 | 65.6% | 100.0% |
| İY 1.5 | İlk Motor | 50 | 31 | 19 | 62.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 50 | 31 | 19 | 62.0% | 100.0% |
| İY KG | Meta | 80 | 65 | 15 | 81.2% | 100.0% |
| İY KG | Temel motor | 80 | 65 | 15 | 81.2% | 100.0% |
| İY KG | Nesine | 80 | 65 | 15 | 81.2% | 100.0% |
| İY KG | İlk Motor | 35 | 30 | 5 | 85.7% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 35 | 30 | 5 | 85.7% | 100.0% |
| İY/MS | Meta | 60 | 20 | 40 | 33.3% | 100.0% |
| İY/MS | Temel motor | 60 | 20 | 40 | 33.3% | 100.0% |
| İY/MS | Nesine | 60 | 20 | 40 | 33.3% | 100.0% |
| İY/MS | İlk Motor | 39 | 14 | 25 | 35.9% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 39 | 14 | 25 | 35.9% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
