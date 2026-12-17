# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 1482 tekil maç-pazar kaydı · 1046 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 26 | meta | 0.7173 | 0.5151 | 0.2489 | — |
| 1.5 | yetersiz_ornek | Hayır | 26 | motor | 0.7173 | 0.5151 | 0.2489 | — |
| 1.5 | yetersiz_ornek | Hayır | 26 | nesine | 0.8056 | 0.5653 | 0.2110 | — |
| 2.5 | deneysel | Hayır | 77 | meta | 0.6938 | 0.5007 | 0.1193 | — |
| 2.5 | deneysel | Hayır | 77 | motor | 0.6937 | 0.5006 | 0.1193 | — |
| 2.5 | deneysel | Hayır | 77 | nesine | 0.7090 | 0.5135 | 0.1611 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 46 | meta | 1.2235 | 0.6868 | 0.0658 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 46 | motor | 1.2235 | 0.6868 | 0.0658 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 46 | nesine | 1.2459 | 0.7026 | 0.1206 | — |
| 2Y | deneysel | Hayır | 14 | meta | 1.0871 | 0.6390 | 0.1883 | — |
| 2Y | deneysel | Hayır | 14 | motor | 1.0889 | 0.6394 | 0.1889 | — |
| 2Y | deneysel | Hayır | 14 | nesine | 1.1572 | 0.6500 | 0.2015 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 12 | meta | 0.4843 | 0.3034 | 0.0956 | — |
| 2Y KG | deneysel | Hayır | 12 | motor | 0.4846 | 0.3036 | 0.0961 | — |
| 2Y KG | deneysel | Hayır | 12 | nesine | 0.4839 | 0.2983 | 0.1962 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | yetersiz_ornek | Hayır | 50 | meta | 0.5765 | 0.3884 | 0.1178 | — |
| 3.5 | yetersiz_ornek | Hayır | 50 | motor | 0.5765 | 0.3884 | 0.1178 | — |
| 3.5 | yetersiz_ornek | Hayır | 50 | nesine | 0.5469 | 0.3652 | 0.1303 | — |
| 4.5 | yetersiz_ornek | Hayır | 22 | meta | 0.6412 | 0.4462 | 0.1547 | — |
| 4.5 | yetersiz_ornek | Hayır | 22 | motor | 0.6412 | 0.4462 | 0.1547 | — |
| 4.5 | yetersiz_ornek | Hayır | 22 | nesine | 0.7063 | 0.4832 | 0.2578 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 45 | meta | 0.6384 | 0.4460 | 0.0845 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 45 | motor | 0.6384 | 0.4460 | 0.0845 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 45 | nesine | 0.6407 | 0.4435 | 0.0490 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 45 | meta | 1.0624 | 0.6431 | 0.0142 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 45 | motor | 1.0624 | 0.6431 | 0.0142 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 45 | nesine | 1.0630 | 0.6444 | 0.0244 | — |
| Ev 1.5 | deneysel | Hayır | 9 | meta | 0.5735 | 0.3842 | 0.2948 | — |
| Ev 1.5 | deneysel | Hayır | 9 | motor | 0.5737 | 0.3844 | 0.2950 | — |
| Ev 1.5 | deneysel | Hayır | 9 | nesine | 0.5342 | 0.3514 | 0.2643 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 47 | meta | 1.3102 | 0.7182 | 0.0602 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 47 | motor | 1.3102 | 0.7182 | 0.0602 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 47 | nesine | 1.3352 | 0.7283 | 0.1027 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 40 | meta | 0.8896 | 0.5193 | 0.1154 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 40 | motor | 0.8896 | 0.5193 | 0.1154 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 40 | nesine | 0.8776 | 0.5110 | 0.1091 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 55 | meta | 0.9368 | 0.5553 | 0.0888 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 55 | motor | 0.9368 | 0.5553 | 0.0888 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 55 | nesine | 0.9286 | 0.5485 | 0.1647 | — |
| KG | deneysel | Hayır | 12 | meta | 0.6797 | 0.4869 | 0.1057 | — |
| KG | deneysel | Hayır | 12 | motor | 0.6797 | 0.4869 | 0.1056 | — |
| KG | deneysel | Hayır | 12 | nesine | 0.6950 | 0.5019 | 0.1506 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 77 | meta | 1.0352 | 0.6335 | 0.1040 | — |
| MS | deneysel | Hayır | 77 | motor | 1.0348 | 0.6333 | 0.1037 | — |
| MS | deneysel | Hayır | 77 | nesine | 1.0602 | 0.6518 | 0.1509 | — |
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
| 2.5 | 16/77 | 9/16 | 11/16 | 11/16 | 0.7123 / 0.6528 / 0.6388 | 0.5129 / 0.4602 / 0.4472 |
| 2.5 & KG | 15/46 | 7/15 | 9/15 | 8/15 | 1.2151 / 1.1321 / 1.1175 | 0.6514 / 0.6240 / 0.6104 |
| 2Y | 17/85 | 4/17 | 5/17 | 4/17 | 1.1945 / 1.1761 / 1.2013 | 0.7563 / 0.7304 / 0.7460 |
| 2Y KG | 10/66 | 9/10 | 9/10 | 9/10 | 0.4760 / 0.4505 / 0.3983 | 0.2813 / 0.2691 / 0.2290 |
| 3.5 | 12/50 | 9/12 | 9/12 | 9/12 | 0.6661 / 0.5968 / 0.5638 | 0.4499 / 0.4083 / 0.3839 |
| 4.5 | 4/22 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/45 | — | — | — | — | — |
| En Çok Gol Yarı | 0/45 | — | — | — | — | — |
| Ev 1.5 | 0/63 | — | — | — | — | — |
| Gol Aralığı | 0/47 | — | — | — | — | — |
| Hnd(+1) | 0/40 | — | — | — | — | — |
| Hnd(-1) | 0/55 | — | — | — | — | — |
| KG | 17/88 | 11/17 | 13/17 | 13/17 | 0.6326 / 0.6386 / 0.6144 | 0.4420 / 0.4456 / 0.4222 |
| MS | 16/84 | 7/16 | 4/16 | 4/16 | 1.2701 / 1.1979 / 1.2466 | 0.7825 / 0.7540 / 0.7878 |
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
| 2.5 | deneysel | Hayır | 1.3–1.5 | 46 | 52.2% | 0.1012 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 14 | 78.6% | 0.2618 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 29 | 44.8% | 0.1026 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 12 | 33.3% | 0.0760 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 2 | 50.0% | 0.1207 |
| 2Y | deneysel | Hayır | 1–1.25 | 2 | 50.0% | 0.2779 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 2 | 100.0% | 0.3856 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.5238 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 7 | 28.6% | 0.1256 |
| 2Y | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3973 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 11 | 81.8% | 0.0751 |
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
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 10 | 90.0% | 0.2526 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 17 | 52.9% | 0.0534 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 50.0% | 0.0268 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 50.0% | 0.0358 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 25 | 40.0% | 0.0543 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.2722 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3611 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4928 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 3 | 100.0% | 0.4632 |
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
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 10 | 70.0% | 0.1265 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 100.0% | 0.3745 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 15 | 60.0% | 0.1406 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 41.2% | 0.1073 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 8 | 62.5% | 0.2540 |
| KG | deneysel | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6083 |
| KG | deneysel | Hayır | 1.3–1.5 | 7 | 57.1% | 0.2231 |
| KG | deneysel | Hayır | 1.5–1.8 | 4 | 100.0% | 0.4852 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 13 | 69.2% | 0.0696 |
| MS | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1591 |
| MS | deneysel | Hayır | 1.3–1.5 | 9 | 22.2% | 0.3751 |
| MS | deneysel | Hayır | 1.5–1.8 | 24 | 50.0% | 0.1063 |
| MS | deneysel | Hayır | 1.8–2.2 | 23 | 30.4% | 0.1012 |
| MS | deneysel | Hayır | 2.2–3 | 4 | 0.0% | 0.3610 |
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
| 2.5 | Meta | 77 | 46 | 31 | 59.7% | 100.0% |
| 2.5 | Temel motor | 77 | 46 | 31 | 59.7% | 100.0% |
| 2.5 | Nesine | 77 | 44 | 33 | 57.1% | 100.0% |
| 2.5 | İlk Motor | 16 | 9 | 7 | 56.2% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 16 | 11 | 5 | 68.8% | 100.0% |
| 2.5 & KG | Meta | 46 | 19 | 27 | 41.3% | 100.0% |
| 2.5 & KG | Temel motor | 46 | 19 | 27 | 41.3% | 100.0% |
| 2.5 & KG | Nesine | 46 | 18 | 28 | 39.1% | 100.0% |
| 2.5 & KG | İlk Motor | 15 | 7 | 8 | 46.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 15 | 9 | 6 | 60.0% | 100.0% |
| 2Y | Meta | 85 | 38 | 47 | 44.7% | 100.0% |
| 2Y | Temel motor | 85 | 38 | 47 | 44.7% | 100.0% |
| 2Y | Nesine | 85 | 38 | 47 | 44.7% | 100.0% |
| 2Y | İlk Motor | 17 | 4 | 13 | 23.5% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 17 | 5 | 12 | 29.4% | 100.0% |
| 2Y KG | Meta | 66 | 52 | 14 | 78.8% | 100.0% |
| 2Y KG | Temel motor | 66 | 52 | 14 | 78.8% | 100.0% |
| 2Y KG | Nesine | 66 | 52 | 14 | 78.8% | 100.0% |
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
| Dep 1.5 | Meta | 45 | 29 | 16 | 64.4% | 100.0% |
| Dep 1.5 | Temel motor | 45 | 29 | 16 | 64.4% | 100.0% |
| Dep 1.5 | Nesine | 45 | 29 | 16 | 64.4% | 100.0% |
| En Çok Gol Yarı | Meta | 45 | 20 | 25 | 44.4% | 100.0% |
| En Çok Gol Yarı | Temel motor | 45 | 20 | 25 | 44.4% | 100.0% |
| En Çok Gol Yarı | Nesine | 45 | 20 | 25 | 44.4% | 100.0% |
| Ev 1.5 | Meta | 63 | 46 | 17 | 73.0% | 100.0% |
| Ev 1.5 | Temel motor | 63 | 46 | 17 | 73.0% | 100.0% |
| Ev 1.5 | Nesine | 63 | 46 | 17 | 73.0% | 100.0% |
| Gol Aralığı | Meta | 47 | 18 | 29 | 38.3% | 100.0% |
| Gol Aralığı | Temel motor | 47 | 18 | 29 | 38.3% | 100.0% |
| Gol Aralığı | Nesine | 47 | 18 | 29 | 38.3% | 100.0% |
| Hnd(+1) | Meta | 40 | 25 | 15 | 62.5% | 100.0% |
| Hnd(+1) | Temel motor | 40 | 25 | 15 | 62.5% | 100.0% |
| Hnd(+1) | Nesine | 40 | 26 | 14 | 65.0% | 100.0% |
| Hnd(-1) | Meta | 55 | 33 | 22 | 60.0% | 100.0% |
| Hnd(-1) | Temel motor | 55 | 33 | 22 | 60.0% | 100.0% |
| Hnd(-1) | Nesine | 55 | 34 | 21 | 61.8% | 100.0% |
| KG | Meta | 88 | 54 | 34 | 61.4% | 100.0% |
| KG | Temel motor | 88 | 54 | 34 | 61.4% | 100.0% |
| KG | Nesine | 88 | 52 | 36 | 59.1% | 100.0% |
| KG | İlk Motor | 17 | 11 | 6 | 64.7% | 100.0% |
| KG | Temel motor (aynı maçlar) | 17 | 13 | 4 | 76.5% | 100.0% |
| MS | Meta | 84 | 35 | 49 | 41.7% | 100.0% |
| MS | Temel motor | 84 | 35 | 49 | 41.7% | 100.0% |
| MS | Nesine | 84 | 35 | 49 | 41.7% | 100.0% |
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
