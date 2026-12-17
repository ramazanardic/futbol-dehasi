# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 1458 tekil maç-pazar kaydı · 999 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 26 | meta | 0.7173 | 0.5151 | 0.2489 | — |
| 1.5 | yetersiz_ornek | Hayır | 26 | motor | 0.7173 | 0.5151 | 0.2489 | — |
| 1.5 | yetersiz_ornek | Hayır | 26 | nesine | 0.8056 | 0.5653 | 0.2110 | — |
| 2.5 | deneysel | Hayır | 73 | meta | 0.6826 | 0.4907 | 0.1078 | — |
| 2.5 | deneysel | Hayır | 73 | motor | 0.6825 | 0.4906 | 0.1078 | — |
| 2.5 | deneysel | Hayır | 73 | nesine | 0.6912 | 0.4997 | 0.1374 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 44 | meta | 1.1949 | 0.6716 | 0.0713 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 44 | motor | 1.1949 | 0.6716 | 0.0713 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 44 | nesine | 1.2120 | 0.6851 | 0.1038 | — |
| 2Y | deneysel | Hayır | 10 | meta | 1.1060 | 0.6481 | 0.2887 | — |
| 2Y | deneysel | Hayır | 10 | motor | 1.1087 | 0.6487 | 0.2890 | — |
| 2Y | deneysel | Hayır | 10 | nesine | 1.1982 | 0.6601 | 0.2962 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 8 | meta | 0.5779 | 0.3879 | 0.1399 | — |
| 2Y KG | deneysel | Hayır | 8 | motor | 0.5780 | 0.3880 | 0.1398 | — |
| 2Y KG | deneysel | Hayır | 8 | nesine | 0.6363 | 0.4165 | 0.2816 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | yetersiz_ornek | Hayır | 48 | meta | 0.5729 | 0.3850 | 0.1263 | — |
| 3.5 | yetersiz_ornek | Hayır | 48 | motor | 0.5729 | 0.3850 | 0.1263 | — |
| 3.5 | yetersiz_ornek | Hayır | 48 | nesine | 0.5428 | 0.3615 | 0.1164 | — |
| 4.5 | yetersiz_ornek | Hayır | 20 | meta | 0.6703 | 0.4725 | 0.1622 | — |
| 4.5 | yetersiz_ornek | Hayır | 20 | motor | 0.6703 | 0.4725 | 0.1622 | — |
| 4.5 | yetersiz_ornek | Hayır | 20 | nesine | 0.7536 | 0.5212 | 0.2732 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 43 | meta | 0.6404 | 0.4479 | 0.0678 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 43 | motor | 0.6404 | 0.4479 | 0.0678 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 43 | nesine | 0.6452 | 0.4474 | 0.0704 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 43 | meta | 1.0621 | 0.6434 | 0.0168 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 43 | motor | 1.0621 | 0.6434 | 0.0168 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 43 | nesine | 1.0617 | 0.6441 | 0.0261 | — |
| Ev 1.5 | deneysel | Hayır | 6 | meta | 0.6025 | 0.4136 | 0.3215 | — |
| Ev 1.5 | deneysel | Hayır | 6 | motor | 0.6026 | 0.4137 | 0.3214 | — |
| Ev 1.5 | deneysel | Hayır | 6 | nesine | 0.5563 | 0.3756 | 0.4100 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 45 | meta | 1.2968 | 0.7156 | 0.0769 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 45 | motor | 1.2968 | 0.7156 | 0.0769 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 45 | nesine | 1.3209 | 0.7260 | 0.1174 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 39 | meta | 0.8970 | 0.5247 | 0.1067 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 39 | motor | 0.8970 | 0.5247 | 0.1067 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 39 | nesine | 0.8882 | 0.5189 | 0.1024 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 52 | meta | 0.9626 | 0.5741 | 0.1021 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 52 | motor | 0.9626 | 0.5741 | 0.1021 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 52 | nesine | 0.9590 | 0.5700 | 0.1745 | — |
| KG | deneysel | Hayır | 8 | meta | 0.7368 | 0.5430 | 0.0960 | — |
| KG | deneysel | Hayır | 8 | motor | 0.7369 | 0.5431 | 0.0960 | — |
| KG | deneysel | Hayır | 8 | nesine | 0.7664 | 0.5709 | 0.2110 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 74 | meta | 1.0242 | 0.6263 | 0.1157 | — |
| MS | deneysel | Hayır | 74 | motor | 1.0238 | 0.6261 | 0.1158 | — |
| MS | deneysel | Hayır | 74 | nesine | 1.0478 | 0.6434 | 0.1505 | — |
| MS | deneysel | Evet | 7 | meta | 0.9714 | 0.5746 | 0.2926 | — |
| MS | deneysel | Evet | 7 | motor | 0.9673 | 0.5712 | 0.4369 | — |
| MS | deneysel | Evet | 7 | nesine | 0.9418 | 0.5545 | 0.4253 | — |
| MS | deneysel | Evet | 7 | pro | 0.9970 | 0.5981 | 0.2388 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 29 | meta | 1.6470 | 0.7651 | 0.1345 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 29 | motor | 1.6470 | 0.7651 | 0.1345 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 29 | nesine | 1.6672 | 0.7704 | 0.2482 | — |
| MS & KG | yetersiz_ornek | Hayır | 44 | meta | 1.6170 | 0.7764 | 0.0833 | — |
| MS & KG | yetersiz_ornek | Hayır | 44 | motor | 1.6170 | 0.7764 | 0.0833 | — |
| MS & KG | yetersiz_ornek | Hayır | 44 | nesine | 1.9464 | 0.8587 | 0.0764 | — |
| İY | deneysel | Hayır | 14 | meta | 1.0685 | 0.6484 | 0.1556 | — |
| İY | deneysel | Hayır | 14 | motor | 1.0685 | 0.6484 | 0.1557 | — |
| İY | deneysel | Hayır | 14 | nesine | 1.0789 | 0.6567 | 0.0921 | — |
| İY 1.5 | deneysel | Hayır | 7 | meta | 0.7371 | 0.5408 | 0.1267 | — |
| İY 1.5 | deneysel | Hayır | 7 | motor | 0.7371 | 0.5408 | 0.1267 | — |
| İY 1.5 | deneysel | Hayır | 7 | nesine | 0.7562 | 0.5544 | 0.1959 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 35 | meta | 0.5461 | 0.3634 | 0.0398 | — |
| İY KG | yetersiz_ornek | Hayır | 35 | motor | 0.5461 | 0.3634 | 0.0398 | — |
| İY KG | yetersiz_ornek | Hayır | 35 | nesine | 0.5843 | 0.3879 | 0.1387 | — |
| İY/MS | deneysel | Hayır | 14 | meta | 1.9349 | 0.8435 | 0.0812 | — |
| İY/MS | deneysel | Hayır | 14 | motor | 1.9339 | 0.8430 | 0.0791 | — |
| İY/MS | deneysel | Hayır | 14 | nesine | 1.9415 | 0.8520 | 0.2067 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 9 | 0.8508 | 0.7356 | 0.5686 | 0.5317 |
| 2.5 | 16 | 0.7123 | 0.6528 | 0.5129 | 0.4602 |
| 2.5 & KG | 15 | 1.2151 | 1.1321 | 0.6514 | 0.6240 |
| 2Y | 17 | 1.1945 | 1.1761 | 0.7563 | 0.7304 |
| 2Y KG | 10 | 0.4760 | 0.4505 | 0.2813 | 0.2691 |
| 3.5 | 12 | 0.6661 | 0.5968 | 0.4499 | 0.4083 |
| 4.5 | 4 | 0.4360 | 0.5751 | 0.2825 | 0.3842 |
| KG | 17 | 0.6326 | 0.6386 | 0.4420 | 0.4456 |
| MS | 16 | 1.2701 | 1.1979 | 0.7825 | 0.7540 |
| MS & 2.5 | 8 | 1.6848 | 1.7280 | 0.8159 | 0.8108 |
| İY | 5 | 1.1465 | 1.1988 | 0.7241 | 0.7293 |
| İY 1.5 | 11 | 0.8061 | 0.7449 | 0.5987 | 0.5490 |
| İY KG | 7 | 0.6203 | 0.6005 | 0.4247 | 0.4097 |
| İY/MS | 5 | 1.8744 | 1.9625 | 0.8531 | 0.8702 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 9/26 | 6/9 | 5/9 | 5/9 | 0.8508 / 0.7356 / 0.8200 | 0.5686 / 0.5317 / 0.5825 |
| 2.5 | 16/73 | 9/16 | 11/16 | 11/16 | 0.7123 / 0.6528 / 0.6388 | 0.5129 / 0.4602 / 0.4472 |
| 2.5 & KG | 15/44 | 7/15 | 9/15 | 8/15 | 1.2151 / 1.1321 / 1.1175 | 0.6514 / 0.6240 / 0.6104 |
| 2Y | 17/81 | 4/17 | 5/17 | 4/17 | 1.1945 / 1.1761 / 1.2013 | 0.7563 / 0.7304 / 0.7460 |
| 2Y KG | 10/62 | 9/10 | 9/10 | 9/10 | 0.4760 / 0.4505 / 0.3983 | 0.2813 / 0.2691 / 0.2290 |
| 3.5 | 12/48 | 9/12 | 9/12 | 9/12 | 0.6661 / 0.5968 / 0.5638 | 0.4499 / 0.4083 / 0.3839 |
| 4.5 | 4/20 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/43 | — | — | — | — | — |
| En Çok Gol Yarı | 0/43 | — | — | — | — | — |
| Ev 1.5 | 0/60 | — | — | — | — | — |
| Gol Aralığı | 0/45 | — | — | — | — | — |
| Hnd(+1) | 0/39 | — | — | — | — | — |
| Hnd(-1) | 0/52 | — | — | — | — | — |
| KG | 17/84 | 11/17 | 13/17 | 13/17 | 0.6326 / 0.6386 / 0.6144 | 0.4420 / 0.4456 / 0.4222 |
| MS | 16/81 | 7/16 | 4/16 | 4/16 | 1.2701 / 1.1979 / 1.2466 | 0.7825 / 0.7540 / 0.7878 |
| MS & 2.5 | 8/29 | 2/8 | 2/8 | 2/8 | 1.6848 / 1.7280 / 1.7222 | 0.8159 / 0.8108 / 0.8088 |
| MS & KG | 0/44 | — | — | — | — | — |
| İY | 5/14 | 1/5 | 2/5 | 1/5 | 1.1465 / 1.1988 / 1.2287 | 0.7241 / 0.7293 / 0.7489 |
| İY 1.5 | 11/62 | 5/11 | 5/11 | 5/11 | 0.8061 / 0.7449 / 0.7897 | 0.5987 / 0.5490 / 0.5869 |
| İY KG | 7/35 | 5/7 | 5/7 | 5/7 | 0.6203 / 0.6005 / 0.6553 | 0.4247 / 0.4097 / 0.4425 |
| İY/MS | 5/14 | 1/5 | 0/5 | 0/5 | 1.8744 / 1.9625 / 1.9268 | 0.8531 / 0.8702 / 0.8699 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 9 | 6/9 | 5/9 | 5/9 |
| 2.5 | 16 | 9/16 | 11/16 | 11/16 |
| 2.5 & KG | 15 | 7/15 | 9/15 | 8/15 |
| 2Y | 17 | 4/17 | 5/17 | 4/17 |
| 2Y KG | 10 | 9/10 | 9/10 | 9/10 |
| 3.5 | 12 | 9/12 | 9/12 | 9/12 |
| 4.5 | 4 | 3/4 | 3/4 | 3/4 |
| KG | 17 | 11/17 | 13/17 | 13/17 |
| MS | 16 | 7/16 | 4/16 | 4/16 |
| MS & 2.5 | 8 | 2/8 | 2/8 | 2/8 |
| İY | 5 | 1/5 | 2/5 | 1/5 |
| İY 1.5 | 11 | 5/11 | 5/11 | 5/11 |
| İY KG | 7 | 5/7 | 5/7 | 5/7 |
| İY/MS | 5 | 1/5 | 0/5 | 0/5 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 15 | 60.0% | 0.3056 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 28.6% | 0.3054 |
| 2.5 | deneysel | Hayır | 1–1.25 | 11 | 81.8% | 0.0989 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2390 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 43 | 51.2% | 0.0774 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 14 | 78.6% | 0.2618 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 46.4% | 0.1247 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 11 | 36.4% | 0.0571 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 2 | 50.0% | 0.1207 |
| 2Y | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.7667 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 2 | 100.0% | 0.3856 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.5238 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 5 | 40.0% | 0.2632 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 8 | 75.0% | 0.1399 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 81.8% | 0.1469 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1465 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 30 | 76.7% | 0.1810 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.5358 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 58.3% | 0.1795 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3556 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 8 | 75.0% | 0.0453 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 9 | 88.9% | 0.2411 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 17 | 52.9% | 0.0534 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 55.6% | 0.0290 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 19 | 47.4% | 0.0103 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 24 | 41.7% | 0.0382 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.2722 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3641 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.5359 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 2 | 100.0% | 0.4745 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 23 | 43.5% | 0.0337 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 17 | 29.4% | 0.1455 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 5 | 40.0% | 0.0418 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 7 | 71.4% | 0.2946 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 60.0% | 0.1091 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 14 | 50.0% | 0.1094 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 5 | 60.0% | 0.3484 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.1499 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 100.0% | 0.3745 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 15 | 60.0% | 0.1406 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 16 | 37.5% | 0.1447 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 8 | 62.5% | 0.2540 |
| KG | deneysel | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6083 |
| KG | deneysel | Hayır | 1.3–1.5 | 5 | 40.0% | 0.1625 |
| KG | deneysel | Hayır | 1.5–1.8 | 2 | 100.0% | 0.4862 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 13 | 69.2% | 0.0696 |
| MS | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1591 |
| MS | deneysel | Hayır | 1.3–1.5 | 9 | 22.2% | 0.3751 |
| MS | deneysel | Hayır | 1.5–1.8 | 23 | 52.2% | 0.1323 |
| MS | deneysel | Hayır | 1.8–2.2 | 22 | 31.8% | 0.0853 |
| MS | deneysel | Hayır | 2.2–3 | 3 | 0.0% | 0.3617 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.4840 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4365 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4694 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 66.7% | 0.2623 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 17 | 29.4% | 0.1384 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 4 | 25.0% | 0.0063 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5236 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4436 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 6 | 33.3% | 0.2416 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 14 | 28.6% | 0.0865 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 7 | 57.1% | 0.2924 |
| İY | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4666 |
| İY | deneysel | Hayır | 1.8–2.2 | 11 | 45.5% | 0.0426 |
| İY | deneysel | Hayır | 2.2–3 | 2 | 100.0% | 0.6214 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.6863 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3539 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 4 | 50.0% | 0.0980 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4805 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 33 | 75.8% | 0.0334 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 3 | 0.0% | 0.3860 |
| İY/MS | deneysel | Hayır | 2.2–3 | 6 | 50.0% | 0.2077 |
| İY/MS | deneysel | Hayır | 3–5 | 5 | 0.0% | 0.2450 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 26 | 15 | 11 | 57.7% | 100.0% |
| 1.5 | Temel motor | 26 | 15 | 11 | 57.7% | 100.0% |
| 1.5 | Nesine | 26 | 15 | 11 | 57.7% | 100.0% |
| 1.5 | İlk Motor | 9 | 6 | 3 | 66.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 9 | 5 | 4 | 55.6% | 100.0% |
| 2.5 | Meta | 73 | 44 | 29 | 60.3% | 100.0% |
| 2.5 | Temel motor | 73 | 44 | 29 | 60.3% | 100.0% |
| 2.5 | Nesine | 73 | 42 | 31 | 57.5% | 100.0% |
| 2.5 | İlk Motor | 16 | 9 | 7 | 56.2% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 16 | 11 | 5 | 68.8% | 100.0% |
| 2.5 & KG | Meta | 44 | 19 | 25 | 43.2% | 100.0% |
| 2.5 & KG | Temel motor | 44 | 19 | 25 | 43.2% | 100.0% |
| 2.5 & KG | Nesine | 44 | 18 | 26 | 40.9% | 100.0% |
| 2.5 & KG | İlk Motor | 15 | 7 | 8 | 46.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 15 | 9 | 6 | 60.0% | 100.0% |
| 2Y | Meta | 81 | 37 | 44 | 45.7% | 100.0% |
| 2Y | Temel motor | 81 | 37 | 44 | 45.7% | 100.0% |
| 2Y | Nesine | 81 | 37 | 44 | 45.7% | 100.0% |
| 2Y | İlk Motor | 17 | 4 | 13 | 23.5% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 17 | 5 | 12 | 29.4% | 100.0% |
| 2Y KG | Meta | 62 | 48 | 14 | 77.4% | 100.0% |
| 2Y KG | Temel motor | 62 | 48 | 14 | 77.4% | 100.0% |
| 2Y KG | Nesine | 62 | 48 | 14 | 77.4% | 100.0% |
| 2Y KG | İlk Motor | 10 | 9 | 1 | 90.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 10 | 9 | 1 | 90.0% | 100.0% |
| 3.5 | Meta | 48 | 36 | 12 | 75.0% | 100.0% |
| 3.5 | Temel motor | 48 | 36 | 12 | 75.0% | 100.0% |
| 3.5 | Nesine | 48 | 36 | 12 | 75.0% | 100.0% |
| 3.5 | İlk Motor | 12 | 9 | 3 | 75.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 12 | 9 | 3 | 75.0% | 100.0% |
| 4.5 | Meta | 20 | 13 | 7 | 65.0% | 100.0% |
| 4.5 | Temel motor | 20 | 13 | 7 | 65.0% | 100.0% |
| 4.5 | Nesine | 20 | 13 | 7 | 65.0% | 100.0% |
| 4.5 | İlk Motor | 4 | 3 | 1 | 75.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 4 | 3 | 1 | 75.0% | 100.0% |
| Dep 1.5 | Meta | 43 | 28 | 15 | 65.1% | 100.0% |
| Dep 1.5 | Temel motor | 43 | 28 | 15 | 65.1% | 100.0% |
| Dep 1.5 | Nesine | 43 | 28 | 15 | 65.1% | 100.0% |
| En Çok Gol Yarı | Meta | 43 | 19 | 24 | 44.2% | 100.0% |
| En Çok Gol Yarı | Temel motor | 43 | 19 | 24 | 44.2% | 100.0% |
| En Çok Gol Yarı | Nesine | 43 | 19 | 24 | 44.2% | 100.0% |
| Ev 1.5 | Meta | 60 | 43 | 17 | 71.7% | 100.0% |
| Ev 1.5 | Temel motor | 60 | 43 | 17 | 71.7% | 100.0% |
| Ev 1.5 | Nesine | 60 | 43 | 17 | 71.7% | 100.0% |
| Gol Aralığı | Meta | 45 | 17 | 28 | 37.8% | 100.0% |
| Gol Aralığı | Temel motor | 45 | 17 | 28 | 37.8% | 100.0% |
| Gol Aralığı | Nesine | 45 | 17 | 28 | 37.8% | 100.0% |
| Hnd(+1) | Meta | 39 | 24 | 15 | 61.5% | 100.0% |
| Hnd(+1) | Temel motor | 39 | 24 | 15 | 61.5% | 100.0% |
| Hnd(+1) | Nesine | 39 | 25 | 14 | 64.1% | 100.0% |
| Hnd(-1) | Meta | 52 | 30 | 22 | 57.7% | 100.0% |
| Hnd(-1) | Temel motor | 52 | 30 | 22 | 57.7% | 100.0% |
| Hnd(-1) | Nesine | 52 | 31 | 21 | 59.6% | 100.0% |
| KG | Meta | 84 | 50 | 34 | 59.5% | 100.0% |
| KG | Temel motor | 84 | 50 | 34 | 59.5% | 100.0% |
| KG | Nesine | 84 | 49 | 35 | 58.3% | 100.0% |
| KG | İlk Motor | 17 | 11 | 6 | 64.7% | 100.0% |
| KG | Temel motor (aynı maçlar) | 17 | 13 | 4 | 76.5% | 100.0% |
| MS | Meta | 81 | 35 | 46 | 43.2% | 100.0% |
| MS | Temel motor | 81 | 35 | 46 | 43.2% | 100.0% |
| MS | Nesine | 81 | 35 | 46 | 43.2% | 100.0% |
| MS | İlk Motor | 16 | 7 | 9 | 43.8% | 100.0% |
| MS | Temel motor (aynı maçlar) | 16 | 4 | 12 | 25.0% | 100.0% |
| MS | Pro | 7 | 4 | 3 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 7 | 3 | 4 | 42.9% | 100.0% |
| MS & 2.5 | Meta | 29 | 11 | 18 | 37.9% | 100.0% |
| MS & 2.5 | Temel motor | 29 | 11 | 18 | 37.9% | 100.0% |
| MS & 2.5 | Nesine | 29 | 11 | 18 | 37.9% | 100.0% |
| MS & 2.5 | İlk Motor | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Meta | 44 | 14 | 30 | 31.8% | 100.0% |
| MS & KG | Temel motor | 44 | 14 | 30 | 31.8% | 100.0% |
| MS & KG | Nesine | 44 | 12 | 32 | 27.3% | 100.0% |
| İY | Meta | 14 | 7 | 7 | 50.0% | 100.0% |
| İY | Temel motor | 14 | 7 | 7 | 50.0% | 100.0% |
| İY | Nesine | 14 | 6 | 8 | 42.9% | 100.0% |
| İY | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| İY 1.5 | Meta | 62 | 41 | 21 | 66.1% | 100.0% |
| İY 1.5 | Temel motor | 62 | 41 | 21 | 66.1% | 100.0% |
| İY 1.5 | Nesine | 62 | 41 | 21 | 66.1% | 100.0% |
| İY 1.5 | İlk Motor | 11 | 5 | 6 | 45.5% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 11 | 5 | 6 | 45.5% | 100.0% |
| İY KG | Meta | 35 | 26 | 9 | 74.3% | 100.0% |
| İY KG | Temel motor | 35 | 26 | 9 | 74.3% | 100.0% |
| İY KG | Nesine | 35 | 26 | 9 | 74.3% | 100.0% |
| İY KG | İlk Motor | 7 | 5 | 2 | 71.4% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 7 | 5 | 2 | 71.4% | 100.0% |
| İY/MS | Meta | 14 | 3 | 11 | 21.4% | 100.0% |
| İY/MS | Temel motor | 14 | 3 | 11 | 21.4% | 100.0% |
| İY/MS | Nesine | 14 | 3 | 11 | 21.4% | 100.0% |
| İY/MS | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 5 | 0 | 5 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
