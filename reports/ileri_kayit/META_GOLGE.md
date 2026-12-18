# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 2491 tekil maç-pazar kaydı · 1562 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 39 | meta | 0.6660 | 0.4677 | 0.1441 | — |
| 1.5 | yetersiz_ornek | Hayır | 39 | motor | 0.6660 | 0.4677 | 0.1441 | — |
| 1.5 | yetersiz_ornek | Hayır | 39 | nesine | 0.7374 | 0.5051 | 0.1571 | — |
| 2.5 | deneysel | Hayır | 109 | meta | 0.7030 | 0.5094 | 0.1004 | — |
| 2.5 | deneysel | Hayır | 109 | motor | 0.7029 | 0.5093 | 0.1004 | — |
| 2.5 | deneysel | Hayır | 109 | nesine | 0.7224 | 0.5248 | 0.1186 | — |
| 2.5 & KG | deneysel | Hayır | 6 | meta | 1.2860 | 0.7149 | 0.1841 | — |
| 2.5 & KG | deneysel | Hayır | 6 | motor | 1.2859 | 0.7148 | 0.1842 | — |
| 2.5 & KG | deneysel | Hayır | 6 | nesine | 1.3630 | 0.7522 | 0.5084 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 48 | meta | 1.0146 | 0.6079 | 0.1900 | — |
| 2Y | deneysel | Hayır | 48 | motor | 1.0149 | 0.6080 | 0.1650 | — |
| 2Y | deneysel | Hayır | 48 | nesine | 1.0315 | 0.6103 | 0.0772 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 40 | meta | 0.5152 | 0.3317 | 0.0761 | — |
| 2Y KG | deneysel | Hayır | 40 | motor | 0.5155 | 0.3319 | 0.0766 | — |
| 2Y KG | deneysel | Hayır | 40 | nesine | 0.5082 | 0.3251 | 0.0705 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 4 | meta | 0.6517 | 0.4646 | 0.4517 | — |
| 3.5 | deneysel | Hayır | 4 | motor | 0.6514 | 0.4643 | 0.4517 | — |
| 3.5 | deneysel | Hayır | 4 | nesine | 0.6228 | 0.4466 | 0.4203 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 36 | meta | 0.6201 | 0.4279 | 0.1328 | — |
| 4.5 | yetersiz_ornek | Hayır | 36 | motor | 0.6201 | 0.4279 | 0.1328 | — |
| 4.5 | yetersiz_ornek | Hayır | 36 | nesine | 0.6817 | 0.4638 | 0.2013 | — |
| Dep 1.5 | deneysel | Hayır | 3 | meta | 0.4350 | 0.2505 | 0.3513 | — |
| Dep 1.5 | deneysel | Hayır | 3 | motor | 0.4346 | 0.2500 | 0.3510 | — |
| Dep 1.5 | deneysel | Hayır | 3 | nesine | 0.3541 | 0.1825 | 0.2951 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 6 | meta | 1.0714 | 0.6471 | 0.1237 | — |
| En Çok Gol Yarı | deneysel | Hayır | 6 | motor | 1.0715 | 0.6471 | 0.1236 | — |
| En Çok Gol Yarı | deneysel | Hayır | 6 | nesine | 1.0708 | 0.6471 | 0.0595 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 35 | meta | 0.6238 | 0.4348 | 0.1695 | — |
| Ev 1.5 | deneysel | Hayır | 35 | motor | 0.6237 | 0.4348 | 0.1694 | — |
| Ev 1.5 | deneysel | Hayır | 35 | nesine | 0.6066 | 0.4230 | 0.1257 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 6 | meta | 1.1083 | 0.6394 | 0.1268 | — |
| Gol Aralığı | deneysel | Hayır | 6 | motor | 1.1078 | 0.6395 | 0.1284 | — |
| Gol Aralığı | deneysel | Hayır | 6 | nesine | 1.1047 | 0.6405 | 0.4880 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 10 | meta | 1.3558 | 0.8560 | 0.3976 | — |
| Hnd(-1) | deneysel | Hayır | 10 | motor | 1.3550 | 0.8555 | 0.3973 | — |
| Hnd(-1) | deneysel | Hayır | 10 | nesine | 1.4755 | 0.9436 | 0.4518 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 46 | meta | 0.7068 | 0.5132 | 0.0737 | — |
| KG | deneysel | Hayır | 46 | motor | 0.7068 | 0.5132 | 0.0738 | — |
| KG | deneysel | Hayır | 46 | nesine | 0.7280 | 0.5325 | 0.1003 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 107 | meta | 1.0004 | 0.6083 | 0.1196 | — |
| MS | deneysel | Hayır | 107 | motor | 1.0001 | 0.6081 | 0.1198 | — |
| MS | deneysel | Hayır | 107 | nesine | 1.0185 | 0.6219 | 0.1584 | — |
| MS | deneysel | Evet | 7 | meta | 0.9714 | 0.5746 | 0.2926 | — |
| MS | deneysel | Evet | 7 | motor | 0.9673 | 0.5712 | 0.4369 | — |
| MS | deneysel | Evet | 7 | nesine | 0.9418 | 0.5545 | 0.4253 | — |
| MS | deneysel | Evet | 7 | pro | 0.9970 | 0.5981 | 0.2388 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 55 | meta | 1.5647 | 0.7574 | 0.1431 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 55 | motor | 1.5647 | 0.7574 | 0.1431 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 55 | nesine | 1.5854 | 0.7685 | 0.1688 | — |
| MS & KG | deneysel | Hayır | 6 | meta | 1.6794 | 0.8302 | 0.5761 | — |
| MS & KG | deneysel | Hayır | 6 | motor | 1.6792 | 0.8308 | 0.5768 | — |
| MS & KG | deneysel | Hayır | 6 | nesine | 1.7606 | 0.8596 | 0.4760 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 33 | meta | 1.0476 | 0.6451 | 0.0676 | — |
| İY | deneysel | Hayır | 33 | motor | 1.0473 | 0.6450 | 0.0679 | — |
| İY | deneysel | Hayır | 33 | nesine | 1.0531 | 0.6553 | 0.1268 | — |
| İY 1.5 | deneysel | Hayır | 39 | meta | 0.6412 | 0.4482 | 0.0909 | — |
| İY 1.5 | deneysel | Hayır | 39 | motor | 0.6413 | 0.4482 | 0.0911 | — |
| İY 1.5 | deneysel | Hayır | 39 | nesine | 0.6349 | 0.4411 | 0.1787 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 56 | meta | 0.4626 | 0.2874 | 0.0924 | — |
| İY KG | yetersiz_ornek | Hayır | 56 | motor | 0.4626 | 0.2874 | 0.0924 | — |
| İY KG | yetersiz_ornek | Hayır | 56 | nesine | 0.4570 | 0.2842 | 0.0587 | — |
| İY/MS | deneysel | Hayır | 33 | meta | 2.0332 | 0.8633 | 0.1228 | — |
| İY/MS | deneysel | Hayır | 33 | motor | 2.0330 | 0.8629 | 0.1214 | — |
| İY/MS | deneysel | Hayır | 33 | nesine | 2.0483 | 0.8780 | 0.1564 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 15 | 0.7710 | 0.7258 | 0.5211 | 0.5179 |
| 2.5 | 31 | 0.7167 | 0.6912 | 0.5202 | 0.4975 |
| 2.5 & KG | 29 | 1.2294 | 1.1822 | 0.6722 | 0.6605 |
| 2Y | 31 | 1.1168 | 1.0672 | 0.6992 | 0.6561 |
| 2Y KG | 23 | 0.5330 | 0.5164 | 0.3364 | 0.3299 |
| 3.5 | 26 | 0.6241 | 0.5831 | 0.4239 | 0.3945 |
| 4.5 | 13 | 0.7630 | 0.7025 | 0.5293 | 0.5022 |
| KG | 32 | 0.6789 | 0.6775 | 0.4868 | 0.4842 |
| MS | 28 | 1.1409 | 1.0315 | 0.6982 | 0.6305 |
| MS & 2.5 | 22 | 1.5291 | 1.4796 | 0.7570 | 0.7274 |
| İY | 15 | 1.0765 | 1.1102 | 0.6672 | 0.6882 |
| İY 1.5 | 25 | 0.6823 | 0.6686 | 0.4852 | 0.4750 |
| İY KG | 17 | 0.4779 | 0.4810 | 0.2986 | 0.3010 |
| İY/MS | 15 | 1.9581 | 1.8987 | 0.8602 | 0.8434 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 15/39 | 10/15 | 9/15 | 9/15 | 0.7710 / 0.7258 / 0.8381 | 0.5211 / 0.5179 / 0.5749 |
| 2.5 | 31/109 | 18/31 | 18/31 | 18/31 | 0.7167 / 0.6912 / 0.6982 | 0.5202 / 0.4975 / 0.5025 |
| 2.5 & KG | 29/73 | 12/29 | 14/29 | 13/29 | 1.2294 / 1.1822 / 1.1822 | 0.6722 / 0.6605 / 0.6597 |
| 2Y | 31/119 | 11/31 | 13/31 | 12/31 | 1.1168 / 1.0672 / 1.0752 | 0.6992 / 0.6561 / 0.6630 |
| 2Y KG | 23/94 | 19/23 | 19/23 | 19/23 | 0.5330 / 0.5164 / 0.5029 | 0.3364 / 0.3299 / 0.3149 |
| 3.5 | 26/76 | 19/26 | 19/26 | 19/26 | 0.6241 / 0.5831 / 0.5552 | 0.4239 / 0.3945 / 0.3732 |
| 4.5 | 13/36 | 8/13 | 8/13 | 8/13 | 0.7630 / 0.7025 / 0.8483 | 0.5293 / 0.5022 / 0.5830 |
| Dep 1.5 | 0/65 | — | — | — | — | — |
| En Çok Gol Yarı | 0/72 | — | — | — | — | — |
| Ev 1.5 | 0/89 | — | — | — | — | — |
| Gol Aralığı | 0/74 | — | — | — | — | — |
| Hnd(+1) | 0/53 | — | — | — | — | — |
| Hnd(-1) | 0/83 | — | — | — | — | — |
| KG | 32/122 | 17/32 | 19/32 | 20/32 | 0.6789 / 0.6775 / 0.6729 | 0.4868 / 0.4842 / 0.4797 |
| MS | 28/114 | 16/28 | 13/28 | 13/28 | 1.1409 / 1.0315 / 1.0483 | 0.6982 / 0.6305 / 0.6444 |
| MS & 2.5 | 22/55 | 7/22 | 8/22 | 8/22 | 1.5291 / 1.4796 / 1.4759 | 0.7570 / 0.7274 / 0.7311 |
| MS & KG | 0/73 | — | — | — | — | — |
| İY | 15/33 | 6/15 | 5/15 | 4/15 | 1.0765 / 1.1102 / 1.1271 | 0.6672 / 0.6882 / 0.7065 |
| İY 1.5 | 25/94 | 15/25 | 15/25 | 15/25 | 0.6823 / 0.6686 / 0.6763 | 0.4852 / 0.4750 / 0.4808 |
| İY KG | 17/56 | 14/17 | 14/17 | 14/17 | 0.4779 / 0.4810 / 0.4918 | 0.2986 / 0.3010 / 0.3011 |
| İY/MS | 15/33 | 4/15 | 3/15 | 3/15 | 1.9581 / 1.8987 / 1.8980 | 0.8602 / 0.8434 / 0.8577 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 15 | 10/15 | 9/15 | 9/15 |
| 2.5 | 31 | 18/31 | 18/31 | 18/31 |
| 2.5 & KG | 29 | 12/29 | 14/29 | 13/29 |
| 2Y | 31 | 11/31 | 13/31 | 12/31 |
| 2Y KG | 23 | 19/23 | 19/23 | 19/23 |
| 3.5 | 26 | 19/26 | 19/26 | 19/26 |
| 4.5 | 13 | 8/13 | 8/13 | 8/13 |
| KG | 32 | 17/32 | 19/32 | 20/32 |
| MS | 28 | 16/28 | 13/28 | 13/28 |
| MS & 2.5 | 22 | 7/22 | 8/22 | 8/22 |
| İY | 15 | 6/15 | 5/15 | 4/15 |
| İY 1.5 | 25 | 15/25 | 15/25 | 15/25 |
| İY KG | 17 | 14/17 | 14/17 | 14/17 |
| İY/MS | 15 | 4/15 | 3/15 | 3/15 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 25 | 68.0% | 0.1756 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 33.3% | 0.2608 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 18 | 66.7% | 0.0813 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2390 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 63 | 50.8% | 0.1090 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 23 | 60.9% | 0.0850 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 2 | 0.0% | 0.5540 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 2 | 100.0% | 0.4987 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 2 | 0.0% | 0.4132 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 4 | 50.0% | 0.2552 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 8 | 75.0% | 0.4179 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.2621 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 19 | 42.1% | 0.0378 |
| 2Y | deneysel | Hayır | 2.2–3 | 5 | 20.0% | 0.1701 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 37 | 78.4% | 0.0550 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3362 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 2 | 100.0% | 0.2860 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6589 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5758 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 26 | 69.2% | 0.1527 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 2 | 100.0% | 0.3214 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4112 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 1 | 100.0% | 0.5493 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 5 | 40.0% | 0.2583 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 6 | 100.0% | 0.2662 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 6 | 66.7% | 0.0224 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 12 | 58.3% | 0.3392 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 11 | 63.6% | 0.0977 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 6 | 33.3% | 0.1268 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.5509 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 4 | 0.0% | 0.4529 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 1 | 100.0% | 0.5899 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.6230 |
| KG | deneysel | Hayır | 1.25–1.3 | 4 | 25.0% | 0.3801 |
| KG | deneysel | Hayır | 1.3–1.5 | 25 | 52.0% | 0.0633 |
| KG | deneysel | Hayır | 1.5–1.8 | 16 | 68.8% | 0.1581 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 19 | 73.7% | 0.0855 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 16 | 43.8% | 0.1592 |
| MS | deneysel | Hayır | 1.5–1.8 | 31 | 51.6% | 0.1687 |
| MS | deneysel | Hayır | 1.8–2.2 | 31 | 38.7% | 0.0644 |
| MS | deneysel | Hayır | 2.2–3 | 4 | 0.0% | 0.3610 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 100.0% | 0.4305 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 33.3% | 0.4762 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.0510 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 27 | 25.9% | 0.1149 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 6 | 16.7% | 0.0819 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.5045 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.3929 |
| MS & KG | deneysel | Hayır | 2.2–3 | 2 | 50.0% | 0.5136 |
| MS & KG | deneysel | Hayır | 3–5 | 2 | 100.0% | 0.7660 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0682 |
| İY | deneysel | Hayır | 1.5–1.8 | 6 | 16.7% | 0.3237 |
| İY | deneysel | Hayır | 1.8–2.2 | 21 | 38.1% | 0.0296 |
| İY | deneysel | Hayır | 2.2–3 | 4 | 50.0% | 0.1222 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 5 | 40.0% | 0.2666 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1004 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 25 | 76.0% | 0.1627 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.0818 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 54 | 83.3% | 0.0905 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 5 | 20.0% | 0.2642 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 6 | 16.7% | 0.2168 |
| İY/MS | deneysel | Hayır | 2.2–3 | 14 | 35.7% | 0.0905 |
| İY/MS | deneysel | Hayır | 3–5 | 7 | 0.0% | 0.2428 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 39 | 25 | 14 | 64.1% | 100.0% |
| 1.5 | Temel motor | 39 | 25 | 14 | 64.1% | 100.0% |
| 1.5 | Nesine | 39 | 25 | 14 | 64.1% | 100.0% |
| 1.5 | İlk Motor | 15 | 10 | 5 | 66.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 15 | 9 | 6 | 60.0% | 100.0% |
| 2.5 | Meta | 109 | 60 | 49 | 55.0% | 100.0% |
| 2.5 | Temel motor | 109 | 60 | 49 | 55.0% | 100.0% |
| 2.5 | Nesine | 109 | 59 | 50 | 54.1% | 100.0% |
| 2.5 | İlk Motor | 31 | 18 | 13 | 58.1% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 31 | 18 | 13 | 58.1% | 100.0% |
| 2.5 & KG | Meta | 73 | 27 | 46 | 37.0% | 100.0% |
| 2.5 & KG | Temel motor | 73 | 27 | 46 | 37.0% | 100.0% |
| 2.5 & KG | Nesine | 73 | 26 | 47 | 35.6% | 100.0% |
| 2.5 & KG | İlk Motor | 29 | 12 | 17 | 41.4% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 29 | 14 | 15 | 48.3% | 100.0% |
| 2Y | Meta | 119 | 55 | 64 | 46.2% | 100.0% |
| 2Y | Temel motor | 119 | 55 | 64 | 46.2% | 100.0% |
| 2Y | Nesine | 119 | 55 | 64 | 46.2% | 100.0% |
| 2Y | İlk Motor | 31 | 11 | 20 | 35.5% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 31 | 13 | 18 | 41.9% | 100.0% |
| 2Y KG | Meta | 94 | 74 | 20 | 78.7% | 100.0% |
| 2Y KG | Temel motor | 94 | 74 | 20 | 78.7% | 100.0% |
| 2Y KG | Nesine | 94 | 74 | 20 | 78.7% | 100.0% |
| 2Y KG | İlk Motor | 23 | 19 | 4 | 82.6% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 23 | 19 | 4 | 82.6% | 100.0% |
| 3.5 | Meta | 76 | 56 | 20 | 73.7% | 100.0% |
| 3.5 | Temel motor | 76 | 56 | 20 | 73.7% | 100.0% |
| 3.5 | Nesine | 76 | 56 | 20 | 73.7% | 100.0% |
| 3.5 | İlk Motor | 26 | 19 | 7 | 73.1% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 26 | 19 | 7 | 73.1% | 100.0% |
| 4.5 | Meta | 36 | 25 | 11 | 69.4% | 100.0% |
| 4.5 | Temel motor | 36 | 25 | 11 | 69.4% | 100.0% |
| 4.5 | Nesine | 36 | 25 | 11 | 69.4% | 100.0% |
| 4.5 | İlk Motor | 13 | 8 | 5 | 61.5% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 13 | 8 | 5 | 61.5% | 100.0% |
| Dep 1.5 | Meta | 65 | 42 | 23 | 64.6% | 100.0% |
| Dep 1.5 | Temel motor | 65 | 42 | 23 | 64.6% | 100.0% |
| Dep 1.5 | Nesine | 65 | 42 | 23 | 64.6% | 100.0% |
| En Çok Gol Yarı | Meta | 72 | 32 | 40 | 44.4% | 100.0% |
| En Çok Gol Yarı | Temel motor | 72 | 32 | 40 | 44.4% | 100.0% |
| En Çok Gol Yarı | Nesine | 72 | 32 | 40 | 44.4% | 100.0% |
| Ev 1.5 | Meta | 89 | 62 | 27 | 69.7% | 100.0% |
| Ev 1.5 | Temel motor | 89 | 62 | 27 | 69.7% | 100.0% |
| Ev 1.5 | Nesine | 89 | 62 | 27 | 69.7% | 100.0% |
| Gol Aralığı | Meta | 74 | 31 | 43 | 41.9% | 100.0% |
| Gol Aralığı | Temel motor | 74 | 31 | 43 | 41.9% | 100.0% |
| Gol Aralığı | Nesine | 74 | 31 | 43 | 41.9% | 100.0% |
| Hnd(+1) | Meta | 53 | 33 | 20 | 62.3% | 100.0% |
| Hnd(+1) | Temel motor | 53 | 33 | 20 | 62.3% | 100.0% |
| Hnd(+1) | Nesine | 53 | 34 | 19 | 64.2% | 100.0% |
| Hnd(-1) | Meta | 83 | 42 | 41 | 50.6% | 100.0% |
| Hnd(-1) | Temel motor | 83 | 42 | 41 | 50.6% | 100.0% |
| Hnd(-1) | Nesine | 83 | 43 | 40 | 51.8% | 100.0% |
| KG | Meta | 122 | 71 | 51 | 58.2% | 100.0% |
| KG | Temel motor | 122 | 71 | 51 | 58.2% | 100.0% |
| KG | Nesine | 122 | 69 | 53 | 56.6% | 100.0% |
| KG | İlk Motor | 32 | 17 | 15 | 53.1% | 100.0% |
| KG | Temel motor (aynı maçlar) | 32 | 19 | 13 | 59.4% | 100.0% |
| MS | Meta | 114 | 54 | 60 | 47.4% | 100.0% |
| MS | Temel motor | 114 | 54 | 60 | 47.4% | 100.0% |
| MS | Nesine | 114 | 54 | 60 | 47.4% | 100.0% |
| MS | İlk Motor | 28 | 16 | 12 | 57.1% | 100.0% |
| MS | Temel motor (aynı maçlar) | 28 | 13 | 15 | 46.4% | 100.0% |
| MS | Pro | 7 | 4 | 3 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 7 | 3 | 4 | 42.9% | 100.0% |
| MS & 2.5 | Meta | 55 | 19 | 36 | 34.5% | 100.0% |
| MS & 2.5 | Temel motor | 55 | 19 | 36 | 34.5% | 100.0% |
| MS & 2.5 | Nesine | 55 | 19 | 36 | 34.5% | 100.0% |
| MS & 2.5 | İlk Motor | 22 | 7 | 15 | 31.8% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 22 | 8 | 14 | 36.4% | 100.0% |
| MS & KG | Meta | 73 | 25 | 48 | 34.2% | 100.0% |
| MS & KG | Temel motor | 73 | 25 | 48 | 34.2% | 100.0% |
| MS & KG | Nesine | 73 | 20 | 53 | 27.4% | 100.0% |
| İY | Meta | 33 | 12 | 21 | 36.4% | 100.0% |
| İY | Temel motor | 33 | 12 | 21 | 36.4% | 100.0% |
| İY | Nesine | 33 | 11 | 22 | 33.3% | 100.0% |
| İY | İlk Motor | 15 | 6 | 9 | 40.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 15 | 5 | 10 | 33.3% | 100.0% |
| İY 1.5 | Meta | 94 | 64 | 30 | 68.1% | 100.0% |
| İY 1.5 | Temel motor | 94 | 64 | 30 | 68.1% | 100.0% |
| İY 1.5 | Nesine | 94 | 64 | 30 | 68.1% | 100.0% |
| İY 1.5 | İlk Motor | 25 | 15 | 10 | 60.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 25 | 15 | 10 | 60.0% | 100.0% |
| İY KG | Meta | 56 | 46 | 10 | 82.1% | 100.0% |
| İY KG | Temel motor | 56 | 46 | 10 | 82.1% | 100.0% |
| İY KG | Nesine | 56 | 46 | 10 | 82.1% | 100.0% |
| İY KG | İlk Motor | 17 | 14 | 3 | 82.4% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 17 | 14 | 3 | 82.4% | 100.0% |
| İY/MS | Meta | 33 | 7 | 26 | 21.2% | 100.0% |
| İY/MS | Temel motor | 33 | 7 | 26 | 21.2% | 100.0% |
| İY/MS | Nesine | 33 | 7 | 26 | 21.2% | 100.0% |
| İY/MS | İlk Motor | 15 | 4 | 11 | 26.7% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 15 | 3 | 12 | 20.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
