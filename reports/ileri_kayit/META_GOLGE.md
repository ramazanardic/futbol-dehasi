# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 1482 tekil maç-pazar kaydı · 1071 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 26 | meta | 0.7173 | 0.5151 | 0.2489 | — |
| 1.5 | yetersiz_ornek | Hayır | 26 | motor | 0.7173 | 0.5151 | 0.2489 | — |
| 1.5 | yetersiz_ornek | Hayır | 26 | nesine | 0.8056 | 0.5653 | 0.2110 | — |
| 2.5 | deneysel | Hayır | 78 | meta | 0.6969 | 0.5037 | 0.1256 | — |
| 2.5 | deneysel | Hayır | 78 | motor | 0.6968 | 0.5037 | 0.1256 | — |
| 2.5 | deneysel | Hayır | 78 | nesine | 0.7130 | 0.5174 | 0.1672 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 47 | meta | 1.2445 | 0.6964 | 0.0646 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 47 | motor | 1.2445 | 0.6964 | 0.0646 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 47 | nesine | 1.2716 | 0.7138 | 0.1299 | — |
| 2Y | deneysel | Hayır | 16 | meta | 1.0725 | 0.6288 | 0.2148 | — |
| 2Y | deneysel | Hayır | 16 | motor | 1.0741 | 0.6291 | 0.2153 | — |
| 2Y | deneysel | Hayır | 16 | nesine | 1.1271 | 0.6346 | 0.2240 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 14 | meta | 0.4617 | 0.2823 | 0.1216 | — |
| 2Y KG | deneysel | Hayır | 14 | motor | 0.4620 | 0.2826 | 0.1220 | — |
| 2Y KG | deneysel | Hayır | 14 | nesine | 0.4459 | 0.2675 | 0.1773 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | yetersiz_ornek | Hayır | 52 | meta | 0.5735 | 0.3854 | 0.1284 | — |
| 3.5 | yetersiz_ornek | Hayır | 52 | motor | 0.5735 | 0.3854 | 0.1284 | — |
| 3.5 | yetersiz_ornek | Hayır | 52 | nesine | 0.5429 | 0.3610 | 0.1391 | — |
| 4.5 | yetersiz_ornek | Hayır | 22 | meta | 0.6412 | 0.4462 | 0.1547 | — |
| 4.5 | yetersiz_ornek | Hayır | 22 | motor | 0.6412 | 0.4462 | 0.1547 | — |
| 4.5 | yetersiz_ornek | Hayır | 22 | nesine | 0.7063 | 0.4832 | 0.2578 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 46 | meta | 0.6424 | 0.4500 | 0.0948 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 46 | motor | 0.6424 | 0.4500 | 0.0948 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 46 | nesine | 0.6449 | 0.4478 | 0.0599 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 46 | meta | 1.0699 | 0.6478 | 0.0235 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 46 | motor | 1.0699 | 0.6478 | 0.0235 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 46 | nesine | 1.0726 | 0.6505 | 0.0344 | — |
| Ev 1.5 | deneysel | Hayır | 10 | meta | 0.5603 | 0.3712 | 0.3010 | — |
| Ev 1.5 | deneysel | Hayır | 10 | motor | 0.5605 | 0.3715 | 0.3013 | — |
| Ev 1.5 | deneysel | Hayır | 10 | nesine | 0.5195 | 0.3369 | 0.2700 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 48 | meta | 1.2999 | 0.7122 | 0.0473 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 48 | motor | 1.2999 | 0.7122 | 0.0473 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 48 | nesine | 1.3231 | 0.7213 | 0.0895 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 41 | meta | 0.8855 | 0.5163 | 0.1251 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 41 | motor | 0.8855 | 0.5163 | 0.1251 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 41 | nesine | 0.8705 | 0.5059 | 0.0956 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 56 | meta | 0.9251 | 0.5470 | 0.0828 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 56 | motor | 0.9251 | 0.5470 | 0.0828 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 56 | nesine | 0.9145 | 0.5391 | 0.1594 | — |
| KG | deneysel | Hayır | 14 | meta | 0.6647 | 0.4721 | 0.1528 | — |
| KG | deneysel | Hayır | 14 | motor | 0.6647 | 0.4721 | 0.1527 | — |
| KG | deneysel | Hayır | 14 | nesine | 0.6689 | 0.4764 | 0.1210 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 79 | meta | 1.0306 | 0.6301 | 0.1050 | — |
| MS | deneysel | Hayır | 79 | motor | 1.0302 | 0.6299 | 0.1048 | — |
| MS | deneysel | Hayır | 79 | nesine | 1.0537 | 0.6476 | 0.1526 | — |
| MS | deneysel | Evet | 7 | meta | 0.9714 | 0.5746 | 0.2926 | — |
| MS | deneysel | Evet | 7 | motor | 0.9673 | 0.5712 | 0.4369 | — |
| MS | deneysel | Evet | 7 | nesine | 0.9418 | 0.5545 | 0.4253 | — |
| MS | deneysel | Evet | 7 | pro | 0.9970 | 0.5981 | 0.2388 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 32 | meta | 1.6573 | 0.7862 | 0.1493 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 32 | motor | 1.6573 | 0.7862 | 0.1493 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 32 | nesine | 1.6917 | 0.8010 | 0.2614 | — |
| MS & KG | yetersiz_ornek | Hayır | 47 | meta | 1.5939 | 0.7668 | 0.0752 | — |
| MS & KG | yetersiz_ornek | Hayır | 47 | motor | 1.5939 | 0.7668 | 0.0752 | — |
| MS & KG | yetersiz_ornek | Hayır | 47 | nesine | 2.0068 | 0.8731 | 0.0965 | — |
| İY | deneysel | Hayır | 16 | meta | 1.0585 | 0.6423 | 0.1510 | — |
| İY | deneysel | Hayır | 16 | motor | 1.0584 | 0.6423 | 0.1511 | — |
| İY | deneysel | Hayır | 16 | nesine | 1.0671 | 0.6498 | 0.1429 | — |
| İY 1.5 | deneysel | Hayır | 11 | meta | 0.6863 | 0.4915 | 0.1463 | — |
| İY 1.5 | deneysel | Hayır | 11 | motor | 0.6864 | 0.4915 | 0.1463 | — |
| İY 1.5 | deneysel | Hayır | 11 | nesine | 0.6870 | 0.4893 | 0.1495 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 37 | meta | 0.5326 | 0.3509 | 0.0516 | — |
| İY KG | yetersiz_ornek | Hayır | 37 | motor | 0.5326 | 0.3509 | 0.0516 | — |
| İY KG | yetersiz_ornek | Hayır | 37 | nesine | 0.5616 | 0.3695 | 0.1231 | — |
| İY/MS | deneysel | Hayır | 16 | meta | 2.0548 | 0.8705 | 0.1080 | — |
| İY/MS | deneysel | Hayır | 16 | motor | 2.0539 | 0.8700 | 0.1061 | — |
| İY/MS | deneysel | Hayır | 16 | nesine | 2.0676 | 0.8800 | 0.1769 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 9 | 0.8508 | 0.7356 | 0.5686 | 0.5317 |
| 2.5 | 17 | 0.7275 | 0.6693 | 0.5282 | 0.4764 |
| 2.5 & KG | 16 | 1.2844 | 1.1994 | 0.6824 | 0.6560 |
| 2Y | 18 | 1.2227 | 1.1934 | 0.7711 | 0.7400 |
| 2Y KG | 11 | 0.4646 | 0.4433 | 0.2716 | 0.2622 |
| 3.5 | 13 | 0.6540 | 0.5881 | 0.4398 | 0.3995 |
| 4.5 | 4 | 0.4360 | 0.5751 | 0.2825 | 0.3842 |
| KG | 18 | 0.6274 | 0.6304 | 0.4367 | 0.4376 |
| MS | 17 | 1.2867 | 1.2121 | 0.7970 | 0.7634 |
| MS & 2.5 | 9 | 1.7130 | 1.7394 | 0.8339 | 0.8205 |
| İY | 6 | 1.0847 | 1.1564 | 0.6786 | 0.7033 |
| İY 1.5 | 12 | 0.7864 | 0.7281 | 0.5803 | 0.5326 |
| İY KG | 8 | 0.5771 | 0.5617 | 0.3860 | 0.3743 |
| İY/MS | 6 | 2.0722 | 2.1305 | 0.8991 | 0.9047 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 9/26 | 6/9 | 5/9 | 5/9 | 0.8508 / 0.7356 / 0.8200 | 0.5686 / 0.5317 / 0.5825 |
| 2.5 | 17/78 | 9/17 | 11/17 | 11/17 | 0.7275 / 0.6693 / 0.6612 | 0.5282 / 0.4764 / 0.4689 |
| 2.5 & KG | 16/47 | 7/16 | 9/16 | 8/16 | 1.2844 / 1.1994 / 1.2008 | 0.6824 / 0.6560 / 0.6492 |
| 2Y | 18/87 | 4/18 | 5/18 | 4/18 | 1.2227 / 1.1934 / 1.2146 | 0.7711 / 0.7400 / 0.7535 |
| 2Y KG | 11/68 | 10/11 | 10/11 | 10/11 | 0.4646 / 0.4433 / 0.3891 | 0.2716 / 0.2622 / 0.2202 |
| 3.5 | 13/52 | 10/13 | 10/13 | 10/13 | 0.6540 / 0.5881 / 0.5526 | 0.4398 / 0.3995 / 0.3723 |
| 4.5 | 4/22 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/46 | — | — | — | — | — |
| En Çok Gol Yarı | 0/46 | — | — | — | — | — |
| Ev 1.5 | 0/64 | — | — | — | — | — |
| Gol Aralığı | 0/48 | — | — | — | — | — |
| Hnd(+1) | 0/41 | — | — | — | — | — |
| Hnd(-1) | 0/56 | — | — | — | — | — |
| KG | 18/90 | 12/18 | 14/18 | 14/18 | 0.6274 / 0.6304 / 0.6035 | 0.4367 / 0.4376 / 0.4118 |
| MS | 17/86 | 7/17 | 4/17 | 4/17 | 1.2867 / 1.2121 / 1.2617 | 0.7970 / 0.7634 / 0.7975 |
| MS & 2.5 | 9/32 | 2/9 | 2/9 | 2/9 | 1.7130 / 1.7394 / 1.7381 | 0.8339 / 0.8205 / 0.8209 |
| MS & KG | 0/47 | — | — | — | — | — |
| İY | 6/16 | 2/6 | 3/6 | 2/6 | 1.0847 / 1.1564 / 1.1761 | 0.6786 / 0.7033 / 0.7166 |
| İY 1.5 | 12/66 | 6/12 | 6/12 | 6/12 | 0.7864 / 0.7281 / 0.7624 | 0.5803 / 0.5326 / 0.5608 |
| İY KG | 8/37 | 6/8 | 6/8 | 6/8 | 0.5771 / 0.5617 / 0.5923 | 0.3860 / 0.3743 / 0.3922 |
| İY/MS | 6/16 | 1/6 | 0/6 | 0/6 | 2.0722 / 2.1305 / 2.1044 | 0.8991 / 0.9047 / 0.9070 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 9 | 6/9 | 5/9 | 5/9 |
| 2.5 | 17 | 9/17 | 11/17 | 11/17 |
| 2.5 & KG | 16 | 7/16 | 9/16 | 8/16 |
| 2Y | 18 | 4/18 | 5/18 | 4/18 |
| 2Y KG | 11 | 10/11 | 10/11 | 10/11 |
| 3.5 | 13 | 10/13 | 10/13 | 10/13 |
| 4.5 | 4 | 3/4 | 3/4 | 3/4 |
| KG | 18 | 12/18 | 14/18 | 14/18 |
| MS | 17 | 7/17 | 4/17 | 4/17 |
| MS & 2.5 | 9 | 2/9 | 2/9 | 2/9 |
| İY | 6 | 2/6 | 3/6 | 2/6 |
| İY 1.5 | 12 | 6/12 | 6/12 | 6/12 |
| İY KG | 8 | 6/8 | 6/8 | 6/8 |
| İY/MS | 6 | 1/6 | 0/6 | 0/6 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 15 | 60.0% | 0.3056 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 28.6% | 0.3054 |
| 2.5 | deneysel | Hayır | 1–1.25 | 12 | 75.0% | 0.0737 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2390 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 47 | 51.1% | 0.1120 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 14 | 78.6% | 0.2618 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 30 | 43.3% | 0.0824 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 12 | 33.3% | 0.0760 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 2 | 50.0% | 0.1207 |
| 2Y | deneysel | Hayır | 1–1.25 | 2 | 50.0% | 0.2779 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 3 | 100.0% | 0.3790 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.5238 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 8 | 25.0% | 0.1643 |
| 2Y | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3973 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 13 | 84.6% | 0.1062 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3211 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 81.8% | 0.1469 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1465 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 34 | 76.5% | 0.1778 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.5358 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 13 | 61.5% | 0.1493 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3594 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 8 | 75.0% | 0.0453 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 10 | 90.0% | 0.2526 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 18 | 50.0% | 0.0816 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 50.0% | 0.0268 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 21 | 47.6% | 0.0133 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 25 | 40.0% | 0.0543 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.2722 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3597 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4928 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 3 | 100.0% | 0.4632 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 23 | 43.5% | 0.0337 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 19 | 36.8% | 0.0714 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 6 | 33.3% | 0.0232 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 7 | 71.4% | 0.2946 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 11 | 63.6% | 0.1403 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0679 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 5 | 60.0% | 0.3484 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 11 | 72.7% | 0.0926 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 100.0% | 0.3745 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 15 | 60.0% | 0.1406 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 41.2% | 0.1073 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 8 | 62.5% | 0.2540 |
| KG | deneysel | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6083 |
| KG | deneysel | Hayır | 1.3–1.5 | 8 | 62.5% | 0.2437 |
| KG | deneysel | Hayır | 1.5–1.8 | 5 | 100.0% | 0.4846 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 14 | 71.4% | 0.0480 |
| MS | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1591 |
| MS | deneysel | Hayır | 1.3–1.5 | 9 | 22.2% | 0.3751 |
| MS | deneysel | Hayır | 1.5–1.8 | 25 | 48.0% | 0.1230 |
| MS | deneysel | Hayır | 1.8–2.2 | 23 | 30.4% | 0.1012 |
| MS | deneysel | Hayır | 2.2–3 | 4 | 0.0% | 0.3610 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 3 | 33.3% | 0.3877 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4365 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4694 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 66.7% | 0.2623 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 19 | 26.3% | 0.1597 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 4 | 25.0% | 0.0063 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5236 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4436 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.1675 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 15 | 26.7% | 0.0638 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 8 | 62.5% | 0.3060 |
| İY | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4666 |
| İY | deneysel | Hayır | 1.8–2.2 | 13 | 46.2% | 0.0544 |
| İY | deneysel | Hayır | 2.2–3 | 2 | 100.0% | 0.6214 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.6863 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3539 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1900 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0265 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 35 | 77.1% | 0.0462 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 3 | 0.0% | 0.3860 |
| İY/MS | deneysel | Hayır | 2.2–3 | 8 | 37.5% | 0.0818 |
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
| 2.5 | Meta | 78 | 46 | 32 | 59.0% | 100.0% |
| 2.5 | Temel motor | 78 | 46 | 32 | 59.0% | 100.0% |
| 2.5 | Nesine | 78 | 44 | 34 | 56.4% | 100.0% |
| 2.5 | İlk Motor | 17 | 9 | 8 | 52.9% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 17 | 11 | 6 | 64.7% | 100.0% |
| 2.5 & KG | Meta | 47 | 19 | 28 | 40.4% | 100.0% |
| 2.5 & KG | Temel motor | 47 | 19 | 28 | 40.4% | 100.0% |
| 2.5 & KG | Nesine | 47 | 18 | 29 | 38.3% | 100.0% |
| 2.5 & KG | İlk Motor | 16 | 7 | 9 | 43.8% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 16 | 9 | 7 | 56.2% | 100.0% |
| 2Y | Meta | 87 | 39 | 48 | 44.8% | 100.0% |
| 2Y | Temel motor | 87 | 39 | 48 | 44.8% | 100.0% |
| 2Y | Nesine | 87 | 39 | 48 | 44.8% | 100.0% |
| 2Y | İlk Motor | 18 | 4 | 14 | 22.2% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 18 | 5 | 13 | 27.8% | 100.0% |
| 2Y KG | Meta | 68 | 54 | 14 | 79.4% | 100.0% |
| 2Y KG | Temel motor | 68 | 54 | 14 | 79.4% | 100.0% |
| 2Y KG | Nesine | 68 | 54 | 14 | 79.4% | 100.0% |
| 2Y KG | İlk Motor | 11 | 10 | 1 | 90.9% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 11 | 10 | 1 | 90.9% | 100.0% |
| 3.5 | Meta | 52 | 39 | 13 | 75.0% | 100.0% |
| 3.5 | Temel motor | 52 | 39 | 13 | 75.0% | 100.0% |
| 3.5 | Nesine | 52 | 39 | 13 | 75.0% | 100.0% |
| 3.5 | İlk Motor | 13 | 10 | 3 | 76.9% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 13 | 10 | 3 | 76.9% | 100.0% |
| 4.5 | Meta | 22 | 15 | 7 | 68.2% | 100.0% |
| 4.5 | Temel motor | 22 | 15 | 7 | 68.2% | 100.0% |
| 4.5 | Nesine | 22 | 15 | 7 | 68.2% | 100.0% |
| 4.5 | İlk Motor | 4 | 3 | 1 | 75.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 4 | 3 | 1 | 75.0% | 100.0% |
| Dep 1.5 | Meta | 46 | 29 | 17 | 63.0% | 100.0% |
| Dep 1.5 | Temel motor | 46 | 29 | 17 | 63.0% | 100.0% |
| Dep 1.5 | Nesine | 46 | 29 | 17 | 63.0% | 100.0% |
| En Çok Gol Yarı | Meta | 46 | 20 | 26 | 43.5% | 100.0% |
| En Çok Gol Yarı | Temel motor | 46 | 20 | 26 | 43.5% | 100.0% |
| En Çok Gol Yarı | Nesine | 46 | 20 | 26 | 43.5% | 100.0% |
| Ev 1.5 | Meta | 64 | 47 | 17 | 73.4% | 100.0% |
| Ev 1.5 | Temel motor | 64 | 47 | 17 | 73.4% | 100.0% |
| Ev 1.5 | Nesine | 64 | 47 | 17 | 73.4% | 100.0% |
| Gol Aralığı | Meta | 48 | 19 | 29 | 39.6% | 100.0% |
| Gol Aralığı | Temel motor | 48 | 19 | 29 | 39.6% | 100.0% |
| Gol Aralığı | Nesine | 48 | 19 | 29 | 39.6% | 100.0% |
| Hnd(+1) | Meta | 41 | 26 | 15 | 63.4% | 100.0% |
| Hnd(+1) | Temel motor | 41 | 26 | 15 | 63.4% | 100.0% |
| Hnd(+1) | Nesine | 41 | 27 | 14 | 65.9% | 100.0% |
| Hnd(-1) | Meta | 56 | 34 | 22 | 60.7% | 100.0% |
| Hnd(-1) | Temel motor | 56 | 34 | 22 | 60.7% | 100.0% |
| Hnd(-1) | Nesine | 56 | 35 | 21 | 62.5% | 100.0% |
| KG | Meta | 90 | 56 | 34 | 62.2% | 100.0% |
| KG | Temel motor | 90 | 56 | 34 | 62.2% | 100.0% |
| KG | Nesine | 90 | 54 | 36 | 60.0% | 100.0% |
| KG | İlk Motor | 18 | 12 | 6 | 66.7% | 100.0% |
| KG | Temel motor (aynı maçlar) | 18 | 14 | 4 | 77.8% | 100.0% |
| MS | Meta | 86 | 36 | 50 | 41.9% | 100.0% |
| MS | Temel motor | 86 | 36 | 50 | 41.9% | 100.0% |
| MS | Nesine | 86 | 36 | 50 | 41.9% | 100.0% |
| MS | İlk Motor | 17 | 7 | 10 | 41.2% | 100.0% |
| MS | Temel motor (aynı maçlar) | 17 | 4 | 13 | 23.5% | 100.0% |
| MS | Pro | 7 | 4 | 3 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 7 | 3 | 4 | 42.9% | 100.0% |
| MS & 2.5 | Meta | 32 | 11 | 21 | 34.4% | 100.0% |
| MS & 2.5 | Temel motor | 32 | 11 | 21 | 34.4% | 100.0% |
| MS & 2.5 | Nesine | 32 | 11 | 21 | 34.4% | 100.0% |
| MS & 2.5 | İlk Motor | 9 | 2 | 7 | 22.2% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 9 | 2 | 7 | 22.2% | 100.0% |
| MS & KG | Meta | 47 | 15 | 32 | 31.9% | 100.0% |
| MS & KG | Temel motor | 47 | 15 | 32 | 31.9% | 100.0% |
| MS & KG | Nesine | 47 | 12 | 35 | 25.5% | 100.0% |
| İY | Meta | 16 | 8 | 8 | 50.0% | 100.0% |
| İY | Temel motor | 16 | 8 | 8 | 50.0% | 100.0% |
| İY | Nesine | 16 | 7 | 9 | 43.8% | 100.0% |
| İY | İlk Motor | 6 | 2 | 4 | 33.3% | 100.0% |
| İY | Temel motor (aynı maçlar) | 6 | 3 | 3 | 50.0% | 100.0% |
| İY 1.5 | Meta | 66 | 44 | 22 | 66.7% | 100.0% |
| İY 1.5 | Temel motor | 66 | 44 | 22 | 66.7% | 100.0% |
| İY 1.5 | Nesine | 66 | 44 | 22 | 66.7% | 100.0% |
| İY 1.5 | İlk Motor | 12 | 6 | 6 | 50.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 12 | 6 | 6 | 50.0% | 100.0% |
| İY KG | Meta | 37 | 28 | 9 | 75.7% | 100.0% |
| İY KG | Temel motor | 37 | 28 | 9 | 75.7% | 100.0% |
| İY KG | Nesine | 37 | 28 | 9 | 75.7% | 100.0% |
| İY KG | İlk Motor | 8 | 6 | 2 | 75.0% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 8 | 6 | 2 | 75.0% | 100.0% |
| İY/MS | Meta | 16 | 3 | 13 | 18.8% | 100.0% |
| İY/MS | Temel motor | 16 | 3 | 13 | 18.8% | 100.0% |
| İY/MS | Nesine | 16 | 3 | 13 | 18.8% | 100.0% |
| İY/MS | İlk Motor | 6 | 1 | 5 | 16.7% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 6 | 0 | 6 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
