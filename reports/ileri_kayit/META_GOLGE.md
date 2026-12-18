# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 1526 tekil maç-pazar kaydı · 1429 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 33 | meta | 0.7012 | 0.4987 | 0.2114 | — |
| 1.5 | yetersiz_ornek | Hayır | 33 | motor | 0.7012 | 0.4987 | 0.2114 | — |
| 1.5 | yetersiz_ornek | Hayır | 33 | nesine | 0.7962 | 0.5491 | 0.2027 | — |
| 2.5 | deneysel | Hayır | 99 | meta | 0.6998 | 0.5066 | 0.1072 | — |
| 2.5 | deneysel | Hayır | 99 | motor | 0.6997 | 0.5065 | 0.1072 | — |
| 2.5 | deneysel | Hayır | 99 | nesine | 0.7165 | 0.5208 | 0.1326 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 66 | meta | 1.2821 | 0.7166 | 0.1049 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 66 | motor | 1.2821 | 0.7166 | 0.1049 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 66 | nesine | 1.3133 | 0.7358 | 0.1591 | — |
| 2Y | deneysel | Hayır | 37 | meta | 1.0093 | 0.5990 | 0.2034 | — |
| 2Y | deneysel | Hayır | 37 | motor | 1.0098 | 0.5991 | 0.2034 | — |
| 2Y | deneysel | Hayır | 37 | nesine | 1.0273 | 0.5994 | 0.1674 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 33 | meta | 0.4484 | 0.2687 | 0.1539 | — |
| 2Y KG | deneysel | Hayır | 33 | motor | 0.4489 | 0.2691 | 0.1544 | — |
| 2Y KG | deneysel | Hayır | 33 | nesine | 0.4136 | 0.2399 | 0.0966 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | yetersiz_ornek | Hayır | 71 | meta | 0.5771 | 0.3885 | 0.1270 | — |
| 3.5 | yetersiz_ornek | Hayır | 71 | motor | 0.5771 | 0.3885 | 0.1270 | — |
| 3.5 | yetersiz_ornek | Hayır | 71 | nesine | 0.5489 | 0.3661 | 0.1075 | — |
| 4.5 | yetersiz_ornek | Hayır | 36 | meta | 0.6201 | 0.4279 | 0.1328 | — |
| 4.5 | yetersiz_ornek | Hayır | 36 | motor | 0.6201 | 0.4279 | 0.1328 | — |
| 4.5 | yetersiz_ornek | Hayır | 36 | nesine | 0.6817 | 0.4638 | 0.2013 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 61 | meta | 0.6498 | 0.4571 | 0.0529 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 61 | motor | 0.6498 | 0.4571 | 0.0529 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 61 | nesine | 0.6563 | 0.4580 | 0.0971 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 65 | meta | 1.0745 | 0.6510 | 0.0269 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 65 | motor | 1.0745 | 0.6510 | 0.0269 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 65 | nesine | 1.0763 | 0.6527 | 0.0396 | — |
| Ev 1.5 | deneysel | Hayır | 26 | meta | 0.5949 | 0.4075 | 0.2496 | — |
| Ev 1.5 | deneysel | Hayır | 26 | motor | 0.5950 | 0.4075 | 0.2496 | — |
| Ev 1.5 | deneysel | Hayır | 26 | nesine | 0.5699 | 0.3895 | 0.1355 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 67 | meta | 1.2905 | 0.7032 | 0.0227 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 67 | motor | 1.2905 | 0.7032 | 0.0227 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 67 | nesine | 1.3103 | 0.7101 | 0.0751 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 72 | meta | 0.9271 | 0.5494 | 0.0619 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 72 | motor | 0.9271 | 0.5494 | 0.0619 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 72 | nesine | 0.9200 | 0.5449 | 0.1068 | — |
| KG | deneysel | Hayır | 35 | meta | 0.7014 | 0.5080 | 0.0246 | — |
| KG | deneysel | Hayır | 35 | motor | 0.7015 | 0.5080 | 0.0248 | — |
| KG | deneysel | Hayır | 35 | nesine | 0.7141 | 0.5198 | 0.0811 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 96 | meta | 1.0191 | 0.6206 | 0.1080 | — |
| MS | deneysel | Hayır | 96 | motor | 1.0188 | 0.6204 | 0.1142 | — |
| MS | deneysel | Hayır | 96 | nesine | 1.0377 | 0.6355 | 0.1473 | — |
| MS | deneysel | Evet | 7 | meta | 0.9714 | 0.5746 | 0.2926 | — |
| MS | deneysel | Evet | 7 | motor | 0.9673 | 0.5712 | 0.4369 | — |
| MS | deneysel | Evet | 7 | nesine | 0.9418 | 0.5545 | 0.4253 | — |
| MS | deneysel | Evet | 7 | pro | 0.9970 | 0.5981 | 0.2388 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 51 | meta | 1.5709 | 0.7565 | 0.1572 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 51 | motor | 1.5709 | 0.7565 | 0.1572 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 51 | nesine | 1.5909 | 0.7675 | 0.1721 | — |
| MS & KG | yetersiz_ornek | Hayır | 66 | meta | 1.5798 | 0.7577 | 0.0162 | — |
| MS & KG | yetersiz_ornek | Hayır | 66 | motor | 1.5798 | 0.7577 | 0.0162 | — |
| MS & KG | yetersiz_ornek | Hayır | 66 | nesine | 1.9781 | 0.8631 | 0.0937 | — |
| İY | deneysel | Hayır | 31 | meta | 1.0522 | 0.6448 | 0.0636 | — |
| İY | deneysel | Hayır | 31 | motor | 1.0519 | 0.6448 | 0.0636 | — |
| İY | deneysel | Hayır | 31 | nesine | 1.0586 | 0.6548 | 0.1305 | — |
| İY 1.5 | deneysel | Hayır | 31 | meta | 0.6385 | 0.4454 | 0.1168 | — |
| İY 1.5 | deneysel | Hayır | 31 | motor | 0.6385 | 0.4455 | 0.1169 | — |
| İY 1.5 | deneysel | Hayır | 31 | nesine | 0.6285 | 0.4351 | 0.1454 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 52 | meta | 0.4788 | 0.3019 | 0.0824 | — |
| İY KG | yetersiz_ornek | Hayır | 52 | motor | 0.4788 | 0.3019 | 0.0824 | — |
| İY KG | yetersiz_ornek | Hayır | 52 | nesine | 0.4833 | 0.3041 | 0.0716 | — |
| İY/MS | deneysel | Hayır | 31 | meta | 2.0409 | 0.8569 | 0.1026 | — |
| İY/MS | deneysel | Hayır | 31 | motor | 2.0410 | 0.8565 | 0.1012 | — |
| İY/MS | deneysel | Hayır | 31 | nesine | 2.0500 | 0.8682 | 0.1352 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 13 | 0.8300 | 0.7976 | 0.5692 | 0.5816 |
| 2.5 | 29 | 0.7091 | 0.6932 | 0.5128 | 0.4994 |
| 2.5 & KG | 27 | 1.2365 | 1.2011 | 0.6710 | 0.6695 |
| 2Y | 29 | 1.1249 | 1.0825 | 0.7054 | 0.6672 |
| 2Y KG | 21 | 0.4857 | 0.4884 | 0.2969 | 0.3038 |
| 3.5 | 24 | 0.6566 | 0.6016 | 0.4517 | 0.4121 |
| 4.5 | 13 | 0.7630 | 0.7025 | 0.5293 | 0.5022 |
| KG | 30 | 0.6675 | 0.6755 | 0.4755 | 0.4821 |
| MS | 26 | 1.1673 | 1.0612 | 0.7169 | 0.6528 |
| MS & 2.5 | 20 | 1.5231 | 1.4937 | 0.7540 | 0.7344 |
| İY | 14 | 1.0986 | 1.1218 | 0.6820 | 0.6949 |
| İY 1.5 | 23 | 0.7133 | 0.6888 | 0.5138 | 0.4945 |
| İY KG | 16 | 0.4996 | 0.4967 | 0.3153 | 0.3146 |
| İY/MS | 14 | 1.9804 | 1.9121 | 0.8630 | 0.8434 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 13/33 | 8/13 | 7/13 | 7/13 | 0.8300 / 0.7976 / 0.9467 | 0.5692 / 0.5816 / 0.6586 |
| 2.5 | 29/99 | 17/29 | 17/29 | 17/29 | 0.7091 / 0.6932 / 0.7014 | 0.5128 / 0.4994 / 0.5056 |
| 2.5 & KG | 27/66 | 11/27 | 13/27 | 12/27 | 1.2365 / 1.2011 / 1.2045 | 0.6710 / 0.6695 / 0.6698 |
| 2Y | 29/108 | 10/29 | 11/29 | 10/29 | 1.1249 / 1.0825 / 1.0922 | 0.7054 / 0.6672 / 0.6753 |
| 2Y KG | 21/87 | 18/21 | 18/21 | 18/21 | 0.4857 / 0.4884 / 0.4627 | 0.2969 / 0.3038 / 0.2796 |
| 3.5 | 24/71 | 17/24 | 17/24 | 17/24 | 0.6566 / 0.6016 / 0.5780 | 0.4517 / 0.4121 / 0.3943 |
| 4.5 | 13/36 | 8/13 | 8/13 | 8/13 | 0.7630 / 0.7025 / 0.8483 | 0.5293 / 0.5022 / 0.5830 |
| Dep 1.5 | 0/61 | — | — | — | — | — |
| En Çok Gol Yarı | 0/65 | — | — | — | — | — |
| Ev 1.5 | 0/80 | — | — | — | — | — |
| Gol Aralığı | 0/67 | — | — | — | — | — |
| Hnd(+1) | 0/53 | — | — | — | — | — |
| Hnd(-1) | 0/72 | — | — | — | — | — |
| KG | 30/111 | 17/30 | 18/30 | 19/30 | 0.6675 / 0.6755 / 0.6701 | 0.4755 / 0.4821 / 0.4769 |
| MS | 26/103 | 14/26 | 11/26 | 11/26 | 1.1673 / 1.0612 / 1.0832 | 0.7169 / 0.6528 / 0.6707 |
| MS & 2.5 | 20/51 | 7/20 | 7/20 | 7/20 | 1.5231 / 1.4937 / 1.4906 | 0.7540 / 0.7344 / 0.7391 |
| MS & KG | 0/66 | — | — | — | — | — |
| İY | 14/31 | 5/14 | 5/14 | 4/14 | 1.0986 / 1.1218 / 1.1422 | 0.6820 / 0.6949 / 0.7157 |
| İY 1.5 | 23/86 | 13/23 | 13/23 | 13/23 | 0.7133 / 0.6888 / 0.7035 | 0.5138 / 0.4945 / 0.5063 |
| İY KG | 16/52 | 13/16 | 13/16 | 13/16 | 0.4996 / 0.4967 / 0.5163 | 0.3153 / 0.3146 / 0.3187 |
| İY/MS | 14/31 | 4/14 | 3/14 | 3/14 | 1.9804 / 1.9121 / 1.9106 | 0.8630 / 0.8434 / 0.8570 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 13 | 8/13 | 7/13 | 7/13 |
| 2.5 | 29 | 17/29 | 17/29 | 17/29 |
| 2.5 & KG | 27 | 11/27 | 13/27 | 12/27 |
| 2Y | 29 | 10/29 | 11/29 | 10/29 |
| 2Y KG | 21 | 18/21 | 18/21 | 18/21 |
| 3.5 | 24 | 17/24 | 17/24 | 17/24 |
| 4.5 | 13 | 8/13 | 8/13 | 8/13 |
| KG | 30 | 17/30 | 18/30 | 19/30 |
| MS | 26 | 14/26 | 11/26 | 11/26 |
| MS & 2.5 | 20 | 7/20 | 7/20 | 7/20 |
| İY | 14 | 5/14 | 5/14 | 4/14 |
| İY 1.5 | 23 | 13/23 | 13/23 | 13/23 |
| İY KG | 16 | 13/16 | 13/16 | 13/16 |
| İY/MS | 14 | 4/14 | 3/14 | 3/14 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 22 | 63.6% | 0.2313 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 28.6% | 0.3054 |
| 2.5 | deneysel | Hayır | 1–1.25 | 15 | 73.3% | 0.0720 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2390 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 61 | 49.2% | 0.1007 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 18 | 72.2% | 0.1966 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 21 | 28.6% | 0.1516 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 4 | 50.0% | 0.2552 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 6 | 100.0% | 0.3650 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 8 | 50.0% | 0.4046 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 14 | 28.6% | 0.1324 |
| 2Y | deneysel | Hayır | 2.2–3 | 4 | 0.0% | 0.3741 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 30 | 86.7% | 0.1356 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3362 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 15 | 86.7% | 0.1494 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 26 | 69.2% | 0.1527 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 13 | 76.9% | 0.0503 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 43 | 41.9% | 0.0365 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 5 | 100.0% | 0.2518 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1547 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 9 | 55.6% | 0.4199 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 7 | 85.7% | 0.3179 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 27 | 51.9% | 0.0506 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 12 | 41.7% | 0.0930 |
| KG | deneysel | Hayır | 1.25–1.3 | 3 | 33.3% | 0.2998 |
| KG | deneysel | Hayır | 1.3–1.5 | 18 | 50.0% | 0.0929 |
| KG | deneysel | Hayır | 1.5–1.8 | 14 | 64.3% | 0.1127 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 17 | 76.5% | 0.0350 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 12 | 33.3% | 0.2629 |
| MS | deneysel | Hayır | 1.5–1.8 | 29 | 48.3% | 0.1434 |
| MS | deneysel | Hayır | 1.8–2.2 | 28 | 32.1% | 0.0887 |
| MS | deneysel | Hayır | 2.2–3 | 4 | 0.0% | 0.3610 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 100.0% | 0.4305 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.4802 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.0510 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 24 | 25.0% | 0.1544 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 6 | 16.7% | 0.0819 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0518 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0682 |
| İY | deneysel | Hayır | 1.5–1.8 | 5 | 20.0% | 0.4769 |
| İY | deneysel | Hayır | 1.8–2.2 | 20 | 40.0% | 0.0383 |
| İY | deneysel | Hayır | 2.2–3 | 4 | 50.0% | 0.1222 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.6863 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1004 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 21 | 76.2% | 0.1665 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.0818 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 50 | 82.0% | 0.0799 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 4 | 25.0% | 0.4511 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 5 | 20.0% | 0.1873 |
| İY/MS | deneysel | Hayır | 2.2–3 | 14 | 35.7% | 0.0905 |
| İY/MS | deneysel | Hayır | 3–5 | 7 | 0.0% | 0.2428 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 33 | 20 | 13 | 60.6% | 100.0% |
| 1.5 | Temel motor | 33 | 20 | 13 | 60.6% | 100.0% |
| 1.5 | Nesine | 33 | 20 | 13 | 60.6% | 100.0% |
| 1.5 | İlk Motor | 13 | 8 | 5 | 61.5% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 13 | 7 | 6 | 53.8% | 100.0% |
| 2.5 | Meta | 99 | 56 | 43 | 56.6% | 100.0% |
| 2.5 | Temel motor | 99 | 56 | 43 | 56.6% | 100.0% |
| 2.5 | Nesine | 99 | 54 | 45 | 54.5% | 100.0% |
| 2.5 | İlk Motor | 29 | 17 | 12 | 58.6% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 29 | 17 | 12 | 58.6% | 100.0% |
| 2.5 & KG | Meta | 66 | 24 | 42 | 36.4% | 100.0% |
| 2.5 & KG | Temel motor | 66 | 24 | 42 | 36.4% | 100.0% |
| 2.5 & KG | Nesine | 66 | 23 | 43 | 34.8% | 100.0% |
| 2.5 & KG | İlk Motor | 27 | 11 | 16 | 40.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 27 | 13 | 14 | 48.1% | 100.0% |
| 2Y | Meta | 108 | 49 | 59 | 45.4% | 100.0% |
| 2Y | Temel motor | 108 | 49 | 59 | 45.4% | 100.0% |
| 2Y | Nesine | 108 | 49 | 59 | 45.4% | 100.0% |
| 2Y | İlk Motor | 29 | 10 | 19 | 34.5% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 29 | 11 | 18 | 37.9% | 100.0% |
| 2Y KG | Meta | 87 | 71 | 16 | 81.6% | 100.0% |
| 2Y KG | Temel motor | 87 | 71 | 16 | 81.6% | 100.0% |
| 2Y KG | Nesine | 87 | 71 | 16 | 81.6% | 100.0% |
| 2Y KG | İlk Motor | 21 | 18 | 3 | 85.7% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 21 | 18 | 3 | 85.7% | 100.0% |
| 3.5 | Meta | 71 | 53 | 18 | 74.6% | 100.0% |
| 3.5 | Temel motor | 71 | 53 | 18 | 74.6% | 100.0% |
| 3.5 | Nesine | 71 | 53 | 18 | 74.6% | 100.0% |
| 3.5 | İlk Motor | 24 | 17 | 7 | 70.8% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 24 | 17 | 7 | 70.8% | 100.0% |
| 4.5 | Meta | 36 | 25 | 11 | 69.4% | 100.0% |
| 4.5 | Temel motor | 36 | 25 | 11 | 69.4% | 100.0% |
| 4.5 | Nesine | 36 | 25 | 11 | 69.4% | 100.0% |
| 4.5 | İlk Motor | 13 | 8 | 5 | 61.5% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 13 | 8 | 5 | 61.5% | 100.0% |
| Dep 1.5 | Meta | 61 | 38 | 23 | 62.3% | 100.0% |
| Dep 1.5 | Temel motor | 61 | 38 | 23 | 62.3% | 100.0% |
| Dep 1.5 | Nesine | 61 | 38 | 23 | 62.3% | 100.0% |
| En Çok Gol Yarı | Meta | 65 | 28 | 37 | 43.1% | 100.0% |
| En Çok Gol Yarı | Temel motor | 65 | 28 | 37 | 43.1% | 100.0% |
| En Çok Gol Yarı | Nesine | 65 | 28 | 37 | 43.1% | 100.0% |
| Ev 1.5 | Meta | 80 | 58 | 22 | 72.5% | 100.0% |
| Ev 1.5 | Temel motor | 80 | 58 | 22 | 72.5% | 100.0% |
| Ev 1.5 | Nesine | 80 | 58 | 22 | 72.5% | 100.0% |
| Gol Aralığı | Meta | 67 | 28 | 39 | 41.8% | 100.0% |
| Gol Aralığı | Temel motor | 67 | 28 | 39 | 41.8% | 100.0% |
| Gol Aralığı | Nesine | 67 | 28 | 39 | 41.8% | 100.0% |
| Hnd(+1) | Meta | 53 | 33 | 20 | 62.3% | 100.0% |
| Hnd(+1) | Temel motor | 53 | 33 | 20 | 62.3% | 100.0% |
| Hnd(+1) | Nesine | 53 | 34 | 19 | 64.2% | 100.0% |
| Hnd(-1) | Meta | 72 | 41 | 31 | 56.9% | 100.0% |
| Hnd(-1) | Temel motor | 72 | 41 | 31 | 56.9% | 100.0% |
| Hnd(-1) | Nesine | 72 | 42 | 30 | 58.3% | 100.0% |
| KG | Meta | 111 | 65 | 46 | 58.6% | 100.0% |
| KG | Temel motor | 111 | 65 | 46 | 58.6% | 100.0% |
| KG | Nesine | 111 | 64 | 47 | 57.7% | 100.0% |
| KG | İlk Motor | 30 | 17 | 13 | 56.7% | 100.0% |
| KG | Temel motor (aynı maçlar) | 30 | 18 | 12 | 60.0% | 100.0% |
| MS | Meta | 103 | 45 | 58 | 43.7% | 100.0% |
| MS | Temel motor | 103 | 45 | 58 | 43.7% | 100.0% |
| MS | Nesine | 103 | 45 | 58 | 43.7% | 100.0% |
| MS | İlk Motor | 26 | 14 | 12 | 53.8% | 100.0% |
| MS | Temel motor (aynı maçlar) | 26 | 11 | 15 | 42.3% | 100.0% |
| MS | Pro | 7 | 4 | 3 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 7 | 3 | 4 | 42.9% | 100.0% |
| MS & 2.5 | Meta | 51 | 18 | 33 | 35.3% | 100.0% |
| MS & 2.5 | Temel motor | 51 | 18 | 33 | 35.3% | 100.0% |
| MS & 2.5 | Nesine | 51 | 18 | 33 | 35.3% | 100.0% |
| MS & 2.5 | İlk Motor | 20 | 7 | 13 | 35.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 20 | 7 | 13 | 35.0% | 100.0% |
| MS & KG | Meta | 66 | 22 | 44 | 33.3% | 100.0% |
| MS & KG | Temel motor | 66 | 22 | 44 | 33.3% | 100.0% |
| MS & KG | Nesine | 66 | 17 | 49 | 25.8% | 100.0% |
| İY | Meta | 31 | 12 | 19 | 38.7% | 100.0% |
| İY | Temel motor | 31 | 12 | 19 | 38.7% | 100.0% |
| İY | Nesine | 31 | 11 | 20 | 35.5% | 100.0% |
| İY | İlk Motor | 14 | 5 | 9 | 35.7% | 100.0% |
| İY | Temel motor (aynı maçlar) | 14 | 5 | 9 | 35.7% | 100.0% |
| İY 1.5 | Meta | 86 | 59 | 27 | 68.6% | 100.0% |
| İY 1.5 | Temel motor | 86 | 59 | 27 | 68.6% | 100.0% |
| İY 1.5 | Nesine | 86 | 59 | 27 | 68.6% | 100.0% |
| İY 1.5 | İlk Motor | 23 | 13 | 10 | 56.5% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 23 | 13 | 10 | 56.5% | 100.0% |
| İY KG | Meta | 52 | 42 | 10 | 80.8% | 100.0% |
| İY KG | Temel motor | 52 | 42 | 10 | 80.8% | 100.0% |
| İY KG | Nesine | 52 | 42 | 10 | 80.8% | 100.0% |
| İY KG | İlk Motor | 16 | 13 | 3 | 81.2% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 16 | 13 | 3 | 81.2% | 100.0% |
| İY/MS | Meta | 31 | 7 | 24 | 22.6% | 100.0% |
| İY/MS | Temel motor | 31 | 7 | 24 | 22.6% | 100.0% |
| İY/MS | Nesine | 31 | 7 | 24 | 22.6% | 100.0% |
| İY/MS | İlk Motor | 14 | 4 | 10 | 28.6% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 14 | 3 | 11 | 21.4% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
