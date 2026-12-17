# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 1463 tekil maç-pazar kaydı · 1031 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 26 | meta | 0.7173 | 0.5151 | 0.2489 | — |
| 1.5 | yetersiz_ornek | Hayır | 26 | motor | 0.7173 | 0.5151 | 0.2489 | — |
| 1.5 | yetersiz_ornek | Hayır | 26 | nesine | 0.8056 | 0.5653 | 0.2110 | — |
| 2.5 | deneysel | Hayır | 75 | meta | 0.6961 | 0.5030 | 0.1104 | — |
| 2.5 | deneysel | Hayır | 75 | motor | 0.6960 | 0.5029 | 0.1104 | — |
| 2.5 | deneysel | Hayır | 75 | nesine | 0.7125 | 0.5169 | 0.1537 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 46 | meta | 1.2235 | 0.6868 | 0.0658 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 46 | motor | 1.2235 | 0.6868 | 0.0658 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 46 | nesine | 1.2459 | 0.7026 | 0.1206 | — |
| 2Y | deneysel | Hayır | 12 | meta | 1.0491 | 0.6123 | 0.1899 | — |
| 2Y | deneysel | Hayır | 12 | motor | 1.0510 | 0.6126 | 0.1905 | — |
| 2Y | deneysel | Hayır | 12 | nesine | 1.1128 | 0.6158 | 0.2051 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 10 | meta | 0.5249 | 0.3400 | 0.1228 | — |
| 2Y KG | deneysel | Hayır | 10 | motor | 0.5251 | 0.3401 | 0.1228 | — |
| 2Y KG | deneysel | Hayır | 10 | nesine | 0.5557 | 0.3523 | 0.2403 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | yetersiz_ornek | Hayır | 50 | meta | 0.5765 | 0.3884 | 0.1178 | — |
| 3.5 | yetersiz_ornek | Hayır | 50 | motor | 0.5765 | 0.3884 | 0.1178 | — |
| 3.5 | yetersiz_ornek | Hayır | 50 | nesine | 0.5469 | 0.3652 | 0.1303 | — |
| 4.5 | yetersiz_ornek | Hayır | 22 | meta | 0.6412 | 0.4462 | 0.1547 | — |
| 4.5 | yetersiz_ornek | Hayır | 22 | motor | 0.6412 | 0.4462 | 0.1547 | — |
| 4.5 | yetersiz_ornek | Hayır | 22 | nesine | 0.7063 | 0.4832 | 0.2578 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 44 | meta | 0.6429 | 0.4504 | 0.0783 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 44 | motor | 0.6429 | 0.4504 | 0.0783 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 44 | nesine | 0.6470 | 0.4494 | 0.0571 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 45 | meta | 1.0624 | 0.6431 | 0.0142 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 45 | motor | 1.0624 | 0.6431 | 0.0142 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 45 | nesine | 1.0630 | 0.6444 | 0.0244 | — |
| Ev 1.5 | deneysel | Hayır | 7 | meta | 0.5910 | 0.4018 | 0.3336 | — |
| Ev 1.5 | deneysel | Hayır | 7 | motor | 0.5911 | 0.4019 | 0.3337 | — |
| Ev 1.5 | deneysel | Hayır | 7 | nesine | 0.5484 | 0.3663 | 0.2951 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 47 | meta | 1.3102 | 0.7182 | 0.0602 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 47 | motor | 1.3102 | 0.7182 | 0.0602 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 47 | nesine | 1.3352 | 0.7283 | 0.1027 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 40 | meta | 0.8896 | 0.5193 | 0.1154 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 40 | motor | 0.8896 | 0.5193 | 0.1154 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 40 | nesine | 0.8776 | 0.5110 | 0.1091 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 53 | meta | 0.9510 | 0.5657 | 0.0946 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 53 | motor | 0.9510 | 0.5657 | 0.0946 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 53 | nesine | 0.9454 | 0.5605 | 0.1752 | — |
| KG | deneysel | Hayır | 10 | meta | 0.6832 | 0.4905 | 0.0300 | — |
| KG | deneysel | Hayır | 10 | motor | 0.6832 | 0.4905 | 0.0299 | — |
| KG | deneysel | Hayır | 10 | nesine | 0.6949 | 0.5018 | 0.1742 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 75 | meta | 1.0288 | 0.6292 | 0.1081 | — |
| MS | deneysel | Hayır | 75 | motor | 1.0284 | 0.6290 | 0.1082 | — |
| MS | deneysel | Hayır | 75 | nesine | 1.0526 | 0.6464 | 0.1425 | — |
| MS | deneysel | Evet | 7 | meta | 0.9714 | 0.5746 | 0.2926 | — |
| MS | deneysel | Evet | 7 | motor | 0.9673 | 0.5712 | 0.4369 | — |
| MS | deneysel | Evet | 7 | nesine | 0.9418 | 0.5545 | 0.4253 | — |
| MS | deneysel | Evet | 7 | pro | 0.9970 | 0.5981 | 0.2388 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 31 | meta | 1.6517 | 0.7825 | 0.1425 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 31 | motor | 1.6517 | 0.7825 | 0.1425 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 31 | nesine | 1.6861 | 0.7973 | 0.2577 | — |
| MS & KG | yetersiz_ornek | Hayır | 46 | meta | 1.5925 | 0.7656 | 0.0829 | — |
| MS & KG | yetersiz_ornek | Hayır | 46 | motor | 1.5925 | 0.7656 | 0.0829 | — |
| MS & KG | yetersiz_ornek | Hayır | 46 | nesine | 2.0154 | 0.8745 | 0.0925 | — |
| İY | deneysel | Hayır | 15 | meta | 1.0660 | 0.6469 | 0.1203 | — |
| İY | deneysel | Hayır | 15 | motor | 1.0660 | 0.6469 | 0.1204 | — |
| İY | deneysel | Hayır | 15 | nesine | 1.0774 | 0.6561 | 0.1125 | — |
| İY 1.5 | deneysel | Hayır | 9 | meta | 0.7187 | 0.5232 | 0.0860 | — |
| İY 1.5 | deneysel | Hayır | 9 | motor | 0.7187 | 0.5232 | 0.0860 | — |
| İY 1.5 | deneysel | Hayır | 9 | nesine | 0.7297 | 0.5303 | 0.1173 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 36 | meta | 0.5394 | 0.3571 | 0.0460 | — |
| İY KG | yetersiz_ornek | Hayır | 36 | motor | 0.5394 | 0.3571 | 0.0460 | — |
| İY KG | yetersiz_ornek | Hayır | 36 | nesine | 0.5730 | 0.3786 | 0.1304 | — |
| İY/MS | deneysel | Hayır | 15 | meta | 1.9938 | 0.8566 | 0.0939 | — |
| İY/MS | deneysel | Hayır | 15 | motor | 1.9928 | 0.8562 | 0.0920 | — |
| İY/MS | deneysel | Hayır | 15 | nesine | 2.0060 | 0.8658 | 0.2116 | — |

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
| 2.5 | 16/75 | 9/16 | 11/16 | 11/16 | 0.7123 / 0.6528 / 0.6388 | 0.5129 / 0.4602 / 0.4472 |
| 2.5 & KG | 15/46 | 7/15 | 9/15 | 8/15 | 1.2151 / 1.1321 / 1.1175 | 0.6514 / 0.6240 / 0.6104 |
| 2Y | 17/83 | 4/17 | 5/17 | 4/17 | 1.1945 / 1.1761 / 1.2013 | 0.7563 / 0.7304 / 0.7460 |
| 2Y KG | 10/64 | 9/10 | 9/10 | 9/10 | 0.4760 / 0.4505 / 0.3983 | 0.2813 / 0.2691 / 0.2290 |
| 3.5 | 12/50 | 9/12 | 9/12 | 9/12 | 0.6661 / 0.5968 / 0.5638 | 0.4499 / 0.4083 / 0.3839 |
| 4.5 | 4/22 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/44 | — | — | — | — | — |
| En Çok Gol Yarı | 0/45 | — | — | — | — | — |
| Ev 1.5 | 0/61 | — | — | — | — | — |
| Gol Aralığı | 0/47 | — | — | — | — | — |
| Hnd(+1) | 0/40 | — | — | — | — | — |
| Hnd(-1) | 0/53 | — | — | — | — | — |
| KG | 17/86 | 11/17 | 13/17 | 13/17 | 0.6326 / 0.6386 / 0.6144 | 0.4420 / 0.4456 / 0.4222 |
| MS | 16/82 | 7/16 | 4/16 | 4/16 | 1.2701 / 1.1979 / 1.2466 | 0.7825 / 0.7540 / 0.7878 |
| MS & 2.5 | 8/31 | 2/8 | 2/8 | 2/8 | 1.6848 / 1.7280 / 1.7222 | 0.8159 / 0.8108 / 0.8088 |
| MS & KG | 0/46 | — | — | — | — | — |
| İY | 5/15 | 1/5 | 2/5 | 1/5 | 1.1465 / 1.1988 / 1.2287 | 0.7241 / 0.7293 / 0.7489 |
| İY 1.5 | 11/64 | 5/11 | 5/11 | 5/11 | 0.8061 / 0.7449 / 0.7897 | 0.5987 / 0.5490 / 0.5869 |
| İY KG | 7/36 | 5/7 | 5/7 | 5/7 | 0.6203 / 0.6005 / 0.6553 | 0.4247 / 0.4097 / 0.4425 |
| İY/MS | 5/15 | 1/5 | 0/5 | 0/5 | 1.8744 / 1.9625 / 1.9268 | 0.8531 / 0.8702 / 0.8699 |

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
| 2.5 | deneysel | Hayır | 1–1.25 | 12 | 75.0% | 0.0737 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2390 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 44 | 50.0% | 0.0895 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 14 | 78.6% | 0.2618 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 29 | 44.8% | 0.1026 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 12 | 33.3% | 0.0760 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 2 | 50.0% | 0.1207 |
| 2Y | deneysel | Hayır | 1–1.25 | 2 | 50.0% | 0.2779 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 2 | 100.0% | 0.3856 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.5238 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 5 | 40.0% | 0.2632 |
| 2Y | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3973 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 9 | 77.8% | 0.1008 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3211 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 81.8% | 0.1469 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1465 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 75.0% | 0.1643 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.5358 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 13 | 61.5% | 0.1493 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3594 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 8 | 75.0% | 0.0453 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 9 | 88.9% | 0.2411 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 17 | 52.9% | 0.0534 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 50.0% | 0.0268 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 50.0% | 0.0358 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 25 | 40.0% | 0.0543 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.2722 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3641 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4928 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 2 | 100.0% | 0.4745 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 23 | 43.5% | 0.0337 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 18 | 33.3% | 0.1063 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 6 | 33.3% | 0.0232 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 7 | 71.4% | 0.2946 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 11 | 63.6% | 0.1403 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 14 | 50.0% | 0.1094 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 5 | 60.0% | 0.3484 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 9 | 66.7% | 0.1007 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 100.0% | 0.3745 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 15 | 60.0% | 0.1406 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 16 | 37.5% | 0.1447 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 8 | 62.5% | 0.2540 |
| KG | deneysel | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6083 |
| KG | deneysel | Hayır | 1.3–1.5 | 7 | 57.1% | 0.2231 |
| KG | deneysel | Hayır | 1.5–1.8 | 2 | 100.0% | 0.4862 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 13 | 69.2% | 0.0696 |
| MS | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1591 |
| MS | deneysel | Hayır | 1.3–1.5 | 9 | 22.2% | 0.3751 |
| MS | deneysel | Hayır | 1.5–1.8 | 23 | 52.2% | 0.1323 |
| MS | deneysel | Hayır | 1.8–2.2 | 23 | 30.4% | 0.1012 |
| MS | deneysel | Hayır | 2.2–3 | 3 | 0.0% | 0.3617 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 3 | 33.3% | 0.3877 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4365 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4694 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 66.7% | 0.2623 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 18 | 27.8% | 0.1485 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 4 | 25.0% | 0.0063 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5236 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4436 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 6 | 33.3% | 0.2416 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 15 | 26.7% | 0.0638 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 8 | 62.5% | 0.3060 |
| İY | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4666 |
| İY | deneysel | Hayır | 1.8–2.2 | 12 | 41.7% | 0.0079 |
| İY | deneysel | Hayır | 2.2–3 | 2 | 100.0% | 0.6214 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.6863 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3539 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 60.0% | 0.0990 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0265 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 34 | 76.5% | 0.0402 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 3 | 0.0% | 0.3860 |
| İY/MS | deneysel | Hayır | 2.2–3 | 7 | 42.9% | 0.1391 |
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
| 2.5 | Meta | 75 | 44 | 31 | 58.7% | 100.0% |
| 2.5 | Temel motor | 75 | 44 | 31 | 58.7% | 100.0% |
| 2.5 | Nesine | 75 | 42 | 33 | 56.0% | 100.0% |
| 2.5 | İlk Motor | 16 | 9 | 7 | 56.2% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 16 | 11 | 5 | 68.8% | 100.0% |
| 2.5 & KG | Meta | 46 | 19 | 27 | 41.3% | 100.0% |
| 2.5 & KG | Temel motor | 46 | 19 | 27 | 41.3% | 100.0% |
| 2.5 & KG | Nesine | 46 | 18 | 28 | 39.1% | 100.0% |
| 2.5 & KG | İlk Motor | 15 | 7 | 8 | 46.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 15 | 9 | 6 | 60.0% | 100.0% |
| 2Y | Meta | 83 | 38 | 45 | 45.8% | 100.0% |
| 2Y | Temel motor | 83 | 38 | 45 | 45.8% | 100.0% |
| 2Y | Nesine | 83 | 38 | 45 | 45.8% | 100.0% |
| 2Y | İlk Motor | 17 | 4 | 13 | 23.5% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 17 | 5 | 12 | 29.4% | 100.0% |
| 2Y KG | Meta | 64 | 50 | 14 | 78.1% | 100.0% |
| 2Y KG | Temel motor | 64 | 50 | 14 | 78.1% | 100.0% |
| 2Y KG | Nesine | 64 | 50 | 14 | 78.1% | 100.0% |
| 2Y KG | İlk Motor | 10 | 9 | 1 | 90.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 10 | 9 | 1 | 90.0% | 100.0% |
| 3.5 | Meta | 50 | 37 | 13 | 74.0% | 100.0% |
| 3.5 | Temel motor | 50 | 37 | 13 | 74.0% | 100.0% |
| 3.5 | Nesine | 50 | 37 | 13 | 74.0% | 100.0% |
| 3.5 | İlk Motor | 12 | 9 | 3 | 75.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 12 | 9 | 3 | 75.0% | 100.0% |
| 4.5 | Meta | 22 | 15 | 7 | 68.2% | 100.0% |
| 4.5 | Temel motor | 22 | 15 | 7 | 68.2% | 100.0% |
| 4.5 | Nesine | 22 | 15 | 7 | 68.2% | 100.0% |
| 4.5 | İlk Motor | 4 | 3 | 1 | 75.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 4 | 3 | 1 | 75.0% | 100.0% |
| Dep 1.5 | Meta | 44 | 28 | 16 | 63.6% | 100.0% |
| Dep 1.5 | Temel motor | 44 | 28 | 16 | 63.6% | 100.0% |
| Dep 1.5 | Nesine | 44 | 28 | 16 | 63.6% | 100.0% |
| En Çok Gol Yarı | Meta | 45 | 20 | 25 | 44.4% | 100.0% |
| En Çok Gol Yarı | Temel motor | 45 | 20 | 25 | 44.4% | 100.0% |
| En Çok Gol Yarı | Nesine | 45 | 20 | 25 | 44.4% | 100.0% |
| Ev 1.5 | Meta | 61 | 44 | 17 | 72.1% | 100.0% |
| Ev 1.5 | Temel motor | 61 | 44 | 17 | 72.1% | 100.0% |
| Ev 1.5 | Nesine | 61 | 44 | 17 | 72.1% | 100.0% |
| Gol Aralığı | Meta | 47 | 18 | 29 | 38.3% | 100.0% |
| Gol Aralığı | Temel motor | 47 | 18 | 29 | 38.3% | 100.0% |
| Gol Aralığı | Nesine | 47 | 18 | 29 | 38.3% | 100.0% |
| Hnd(+1) | Meta | 40 | 25 | 15 | 62.5% | 100.0% |
| Hnd(+1) | Temel motor | 40 | 25 | 15 | 62.5% | 100.0% |
| Hnd(+1) | Nesine | 40 | 26 | 14 | 65.0% | 100.0% |
| Hnd(-1) | Meta | 53 | 31 | 22 | 58.5% | 100.0% |
| Hnd(-1) | Temel motor | 53 | 31 | 22 | 58.5% | 100.0% |
| Hnd(-1) | Nesine | 53 | 32 | 21 | 60.4% | 100.0% |
| KG | Meta | 86 | 52 | 34 | 60.5% | 100.0% |
| KG | Temel motor | 86 | 52 | 34 | 60.5% | 100.0% |
| KG | Nesine | 86 | 51 | 35 | 59.3% | 100.0% |
| KG | İlk Motor | 17 | 11 | 6 | 64.7% | 100.0% |
| KG | Temel motor (aynı maçlar) | 17 | 13 | 4 | 76.5% | 100.0% |
| MS | Meta | 82 | 35 | 47 | 42.7% | 100.0% |
| MS | Temel motor | 82 | 35 | 47 | 42.7% | 100.0% |
| MS | Nesine | 82 | 35 | 47 | 42.7% | 100.0% |
| MS | İlk Motor | 16 | 7 | 9 | 43.8% | 100.0% |
| MS | Temel motor (aynı maçlar) | 16 | 4 | 12 | 25.0% | 100.0% |
| MS | Pro | 7 | 4 | 3 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 7 | 3 | 4 | 42.9% | 100.0% |
| MS & 2.5 | Meta | 31 | 11 | 20 | 35.5% | 100.0% |
| MS & 2.5 | Temel motor | 31 | 11 | 20 | 35.5% | 100.0% |
| MS & 2.5 | Nesine | 31 | 11 | 20 | 35.5% | 100.0% |
| MS & 2.5 | İlk Motor | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Meta | 46 | 15 | 31 | 32.6% | 100.0% |
| MS & KG | Temel motor | 46 | 15 | 31 | 32.6% | 100.0% |
| MS & KG | Nesine | 46 | 12 | 34 | 26.1% | 100.0% |
| İY | Meta | 15 | 7 | 8 | 46.7% | 100.0% |
| İY | Temel motor | 15 | 7 | 8 | 46.7% | 100.0% |
| İY | Nesine | 15 | 6 | 9 | 40.0% | 100.0% |
| İY | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| İY 1.5 | Meta | 64 | 42 | 22 | 65.6% | 100.0% |
| İY 1.5 | Temel motor | 64 | 42 | 22 | 65.6% | 100.0% |
| İY 1.5 | Nesine | 64 | 42 | 22 | 65.6% | 100.0% |
| İY 1.5 | İlk Motor | 11 | 5 | 6 | 45.5% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 11 | 5 | 6 | 45.5% | 100.0% |
| İY KG | Meta | 36 | 27 | 9 | 75.0% | 100.0% |
| İY KG | Temel motor | 36 | 27 | 9 | 75.0% | 100.0% |
| İY KG | Nesine | 36 | 27 | 9 | 75.0% | 100.0% |
| İY KG | İlk Motor | 7 | 5 | 2 | 71.4% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 7 | 5 | 2 | 71.4% | 100.0% |
| İY/MS | Meta | 15 | 3 | 12 | 20.0% | 100.0% |
| İY/MS | Temel motor | 15 | 3 | 12 | 20.0% | 100.0% |
| İY/MS | Nesine | 15 | 3 | 12 | 20.0% | 100.0% |
| İY/MS | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 5 | 0 | 5 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
